#!/usr/bin/env python3
"""Compare original and learned policy in MJX training physics, without learning."""
import argparse
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys


def summarize(rows):
    import numpy as np
    moving=[r for r in rows if r['phase']=='forward']
    if len(moving)<2:
        return {'valid':False,'reason':'Vorwaertsphase nicht erreicht'}
    a,b=moving[0],moving[-1]
    yaw=a['yaw_rad'];dx=b['x_world_m']-a['x_world_m'];dy=b['y_world_m']-a['y_world_m']
    angles=np.unwrap([r['yaw_rad'] for r in moving])
    steady=[r for r in moving if r['t']>=a['t']+2]
    return dict(valid=True,duration_s=b['t']-a['t'],
                forward_m=math.cos(yaw)*dx+math.sin(yaw)*dy,
                lateral_m=-math.sin(yaw)*dx+math.cos(yaw)*dy,
                heading_change_deg=math.degrees(float(angles[-1]-angles[0])),
                steady_vx_m_s=float(np.mean([r['vx_local'] for r in steady])) if steady else None,
                steady_vy_m_s=float(np.mean([r['vy_local'] for r in steady])) if steady else None,
                max_tilt_deg=max(max(abs(r['roll_deg']),abs(r['pitch_deg'])) for r in moving),
                forward_reward_sum=float(sum(r['reward'] for r in moving)))
#test

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run-dir',type=Path,required=True)
    args=parser.parse_args()
    repo=Path(__file__).resolve().parent
    trial=args.run_dir.expanduser().resolve()
    paths={'original':repo/'models/BEST_WALK_ONNX_2.onnx',
           'trained':trial/'step_00032768.onnx'}
    source=repo/'policy2_nachtrainieren.py'
    for p in [source,trial/'konfiguration.json',*paths.values()]:
        if not p.is_file():parser.error('Datei fehlt: '+str(p))
    config=json.loads((trial/'konfiguration.json').read_text())
    if config.get('training_variant')!='straight-v2':
        parser.error('Diese Diagnose erwartet den zweiten Versuch straight-v2.')
    if hashlib.sha256(paths['original'].read_bytes()).hexdigest()!='3c606f9381a1710cc8fecdb7442787dcbfce3ee9bc02a6f1224774ab2b3a1067':
        parser.error('Original Policy 2 hat einen anderen Hash.')
    sys.path.insert(0,str(repo))
    spec=importlib.util.spec_from_file_location('policy2_training_for_diagnosis',source)
    training=importlib.util.module_from_spec(spec);spec.loader.exec_module(training)
    import jax
    import jax.numpy as jp
    import numpy as np
    import onnxruntime as ort
    import mujoco
    print('JAX-Geraete:',jax.devices(),flush=True)
    env=training.make_environment()
    step=jax.jit(env.step)
    out=repo/'policy2_finetuning'/('diagnose-mjx-'+datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
    out.mkdir(parents=True)
    report={'backend':'MJX training environment, no learning',
            'trainer_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'sequence':'5 s neutral, 15 s forward +0.15, 3 s neutral',
            'timing':'native training observation/step timing; same sequence, not asserted identical to native MuJoCo physics',
            'results':{}}
    dt=float(env.dt)
    for label,path in paths.items():
        print('\nMODELL:',label,flush=True)
        state=env.reset(jax.random.PRNGKey(0))
        session=ort.InferenceSession(str(path),providers=['CPUExecutionProvider'])
        rows=[];done=False;previous_phase=None
        q=int(env._floating_base_qpos_addr)
        for i in range(round(23.0/dt)):
            time_s=i*dt
            phase='settle' if time_s<5 else 'forward' if time_s<20 else 'stop'
            if phase!=previous_phase:
                print(f'[{label}] {phase} t={time_s:.2f}s',flush=True)
                previous_phase=phase
            command=jp.array([.15 if phase=='forward' else 0.,0.,0.,0.,0.,0.,0.])
            # Set the scheduled input in info AND actor/critic observations.
            # Do not call _get_obs twice or advance noise/action histories here.
            info=dict(state.info);info['command']=command
            obs=dict(state.obs);actor_obs=obs['state'].at[6:13].set(command)
            obs['state']=actor_obs
            obs['privileged_state']=obs['privileged_state'].at[:101].set(actor_obs)
            state=state.replace(info=info,obs=obs)
            action=session.run(None,{'obs':np.asarray(actor_obs,dtype=np.float32)[None,:]})[0][0]
            if action.shape!=(14,) or not np.isfinite(action).all():
                raise ValueError('Ungueltige Policy-Aktion')
            state=step(state,jp.asarray(action))
            jax.block_until_ready(state.reward)
            qpos=np.asarray(state.data.qpos)
            quat=np.array(qpos[q+3:q+7],dtype=np.float64)
            rot=np.empty(9);mujoco.mju_quat2Mat(rot,quat);rot=rot.reshape(3,3)
            yaw=math.atan2(rot[1,0],rot[0,0])
            roll=math.atan2(rot[2,1],rot[2,2])
            pitch=math.atan2(-rot[2,0],math.hypot(rot[0,0],rot[1,0]))
            vel=np.asarray(env.get_local_linvel(state.data))
            row=dict(t=(i+1)*dt,phase=phase,x_world_m=float(qpos[q]),
                     y_world_m=float(qpos[q+1]),z_world_m=float(qpos[q+2]),
                     yaw_rad=yaw,roll_deg=math.degrees(roll),pitch_deg=math.degrees(pitch),
                     vx_local=float(vel[0]),vy_local=float(vel[1]),reward=float(state.reward))
            if not all(math.isfinite(v) for v in row.values() if isinstance(v,float)):
                raise ValueError('Nicht endlicher Simulationszustand')
            rows.append(row)
            done=bool(state.done)
            if done or abs(roll)>math.radians(60) or abs(pitch)>math.radians(60):
                done=True
                print(f'[{label}] Episode vorzeitig beendet bei t={(i+1)*dt:.2f}s',flush=True)
                break
        with (out/(label+'.csv')).open('x',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
        result=summarize(rows)
        result.update(complete=not done and len(rows)==round(23/dt),episode_ended=done,
                      reached_time_s=rows[-1]['t'],model_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        report['results'][label]=result
        (out/'diagnose.json').write_text(json.dumps(report,indent=2)+'\n')
        print(label,json.dumps(result,indent=2),flush=True)
    print('DIAGNOSE ABGESCHLOSSEN:',out,flush=True)
    print('Bitte diagnose.json senden. Keine Gewichte geaendert.')


if __name__=='__main__':main()
