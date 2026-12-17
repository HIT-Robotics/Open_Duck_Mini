<img width="211" height="187" alt="Fuesse" src="https://github.com/user-attachments/assets/7bcc46c0-c734-4fac-bbc7-79b3a5972f63" />
<img width="553" height="737" alt="Duck" src="https://github.com/user-attachments/assets/a46bd3d6-2306-4bbe-8ebc-8c0ce97b195e" />
<img width="191" height="215" alt="Eigenkonstruktion2" src="https://github.com/user-attachments/assets/f84f599f-8e56-4d87-b79a-ccf4c6137884" />
<img width="537" height="491" alt="Eigenkonstruktion1" src="https://github.com/user-attachments/assets/d59c4bed-d213-4eb9-8556-c0a0af85abf9" />
<img width="193" height="257" alt="Rumpf2" src="https://github.com/user-attachments/assets/9d80369c-8093-4ee8-be5b-0cd407b319ce" />
<img width="184" height="189" alt="Rumpf1" src="https://github.com/user-attachments/assets/80cd4b4b-d108-425b-9853-a755b6e25a55" />

# Mechanischer Aufbau des Open Duck Mini v2

## Mechanischer Zusammenbau

Der mechanische Zusammenbau begann mit der Montage der Füße. Dazu wurden die Taster in die vorgesehenen Aufnahmen eingesetzt und so positioniert, dass sie beim Aufsetzen des jeweiligen Fußes zuverlässig betätigt werden.

![Füße bei der Tastermontage](Fuesse.jpg)

Anschließend wurden die Kniegelenke montiert und die Gewindeeinsätze in die 3D-gedruckten Verbindungsstreben eingeschmolzen. Die Temperatur des Lötkolbens lag dabei im empfohlenen Bereich von 200 bis 250 °C. Bei den ersten Versuchen erleichterte eine Temperatur am unteren Ende dieses Bereichs die Kontrolle der Einsetztiefe. Danach wurden Hüfte und Körper zusammengebaut. Die in der Hüfte eingesetzten Lager ermöglichen eine reibungsarme Drehbewegung der Beine.

![Beine und Hüfte während der Montage](Rumpf1.jpg)

Beim Einbau der Motoren zeigte sich, dass einzelne elektrische Anschlüsse nach der Montage nicht mehr zugänglich waren. Deshalb mussten bereits montierte Bauteile teilweise wieder demontiert werden. Bei der erneuten Montage wurden die Motoren bereits während des Zusammenbaus anhand des Schaltplans verkabelt.

![Grundgerüst](Rumpf2.jpg)

Nach der Montage des Halses und der Adapterplatte für den Kopf wurden die Ohren mit den zugehörigen Servomotoren sowie die Augen eingesetzt. Die Beinabdeckungen und die übrige Körperverkleidung wurden nach dem Einbau der Elektronik angebracht. Abschließend wurde der Kopf vollständig montiert.

## Schwierigkeiten und konstruktive Anpassungen

Mit fortschreitender Montage waren einzelne Bauteile und Schraubentypen in der Anleitung nicht mehr eindeutig zugeordnet. Auch bei den Antriebs- und Lagerscheiben blieb teilweise offen, ob eine Schraub- oder Steckverbindung vorgesehen war. Zur Identifikation der Bauteile wurden die verfügbaren 3D-Darstellungen herangezogen. Die Auswahl der Verbindungselemente erfolgte teilweise anhand der konstruktiven Gegebenheiten.

Beim Einbau des Ein-/Ausschalters stimmte dessen Lochbild nicht mit den Befestigungspunkten am Gehäuse überein. Zudem war die Gehäuseaussparung für den verwendeten Schalter zu groß. Um ihn dennoch am Gehäuse befestigen zu können, wurde in Autodesk Inventor eine Adapterplatte konstruiert.

| Gehäuseaussparung für den Schalter | Schalter mit montierter Adapterplatte |
| --- | --- |
| ![Gehäuseaussparung für den Ein-/Ausschalter](bilder/schalter-gehaeuse.jpg)  | ![Ein-/Ausschalter mit Adapterplatte](bilder/schalter-adapterplatte.jpg) |

Die untere Kopfabdeckung, die zur Fixierung der innenliegenden Kabel dient, ließ sich zunächst nur unter Spannung montieren. Durch Feilen und Schleifen wurde sie so angepasst, dass eine spannungsfreie Montage möglich war. Bei den Augenabdeckungen wurde der zu große Außendurchmesser durch Abschleifen an die Aufnahmen angepasst. Einige Schrauben zur Befestigung der 3D-gedruckten Teile an den Motorscheiben waren zu lang. Die überstehende Länge wurde mit Unterlegscheiben ausgeglichen.

## Wartungs- und Montageständer

Ergänzend wurde ein Ständer anhand verfügbarer Konstruktionsdateien im 3D-Druck gefertigt und mit Schrauben und Gewindeeinsätzen montiert. Der Ständer dient zur Aufbewahrung des Roboters und als Halterung bei Wartungsarbeiten. Zwei Positionierungsstifte sorgen dafür, dass der Roboter auf dem Ständer eindeutig ausgerichtet werden kann.
