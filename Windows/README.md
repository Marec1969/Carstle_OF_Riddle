# Burg Falkenstein auf Windows

Mit [Start.cmd](Start.cmd) startet die Fensterversion auf diesem PC im Innenhof. Der Spielbereich nutzt unmittelbar die Pixel des Fensters oberhalb der 108 Pixel hohen Tastaturleiste. Das Fenster lässt sich am Rand anpassen. Es gibt keinen nachträglichen Skalierungsschritt.

| Eingabe | Aktion |
|---|---|
| Linke Maustaste halten und ziehen | Virtuellen Stick auslenken. Loslassen bringt ihn in die Mitte. |
| F1 | Zwischen Gehen und Blickrichtung wechseln |
| WASD und Pfeiltasten | Gehen und umsehen, auch gleichzeitig |
| Q / E | Links / rechts greifen. Zum Einhaken gedrückt halten. |
| R / T | Hände heben / senken |
| Leertaste | Bei gehaltenem Griff den Stab zurückziehen |
| X / B | Inventar links / rechts |
| Y / C / V | Figur wechseln / Kriechen umschalten / Finns Satz wiederholen |
| 1 bis 4 | Spielbeginn, Baum, Ufer mit Inventar, Ufer mit Stab |
| 5 bis 8 | Eingehakt, Brücke unten, Fallgatter, Innenhof |
| F5 / F9 | Lokalen PC-Prüfpunkt setzen / laden |
| Esc | Fenster schließen |

Die Hände folgen Blickrichtung und Tasten. Die Simulation deckt keine unabhängige räumliche Handverfolgung ab. Man kann um den Brunnen herumgehen. Eimer und Kurbel sind zunächst fest modelliert.

## Torzimmer und Zugbrückenraum

Mit 8 im Hof oder mit 9 direkt im Zugbrückenraum starten. Auf eine Tür oder Dose schauen und F drücken. Die passende Dose gibt den Schlüssel direkt ins Inventar. Am Eingang von R2 ist links die Gatterwinde und rechts die Brückenwinde. Zur Winde schauen, mit F den Hebel umlegen und J zum Heben oder K zum Senken halten. Loslassen hält die Position. Beim Weggehen rastet die Sperre ein. Der Antrieb stoppt, wenn eine Figur im Weg steht. F5 und F9 erhalten beide Stellungen. Die Winden sind über die PC-Tasten bedienbar, die Hände greifen die Kurbel noch nicht räumlich.

## Burgküche

Taste **0** startet direkt in der Küche. Alternativ im Hof die Tür der Burgküche anvisieren und F drücken. Vor dem Arbeitstisch auf die linke oder rechte Schublade schauen und mit F öffnen oder schließen. Für den Blick hinein die Pfeiltaste nach unten verwenden. F5 und F9 erhalten die Schubladenstellungen. Die Werkzeuge und Vorräte sind noch nicht einzeln greifbar. Der seitliche Durchgang führt in die Speisekammer. **F2** oder `python spiel.py --vorrat` startet direkt vor den sechs Deckenhaken. Korn, Mais und Hülsenfrüchte lagern in vier Regalen. Die Vorräte sind fest eingebaut.

## Entwicklung

## Verbindlicher Build

Vom Projektstamm zuerst `python Quest/build.py` ausführen. Die Quest erzeugt die gemeinsame Welt und baut und signiert die APK. Erst danach mit `Windows/build.cmd` die PC-Debuganzeige aktualisieren. Das Programm übernimmt die Spieldaten aus der APK. Die Übersetzung der GLSL-Syntax von ES auf Desktop-GL erfolgt in `verify.py`. Der C++-Adapter bindet die Spiellogik und Animationsdaten direkt aus Quest ein. Bei abweichenden Assets oder veralteter APK bricht die Vorschau ab.

Die Anzeige benötigt Python 3.11 mit NumPy, Pillow, ModernGL und GLFW sowie die vorhandene lokale OpenGL-Umgebung unter `%LOCALAPPDATA%/BurgVR`.

## Bäckerei

**F3** oder `python spiel.py --baeckerei` startet in R5. Vom Hof aus die Tür gegenüber dem Tor auf der Seite der Burgküche mit **F** öffnen. Am Knettisch die Arbeitsfläche anvisieren und zweimal **F** drücken, zuerst zum Kneten und dann zum Formen. Vor dem Ofen die Öffnung anvisieren und mit **F** den Laib einschießen. Nach acht Sekunden mit **F** wieder herausholen. Der Laib landet auf dem Tisch. Dort startet **F** eine neue Portion. F5 und F9 erhalten den Backfortschritt. Die Schaufel wird automatisch geführt. Regalwaren sind Dekoration. Der Seitengang führt nach R6. Die Turmtür führt zum Absatz von T3.

## Waffenkammer

**F4** oder `python spiel.py --waffen` startet vor den drei Plattenrüstungen in R6. Die Hoftür lässt sich von beiden Seiten mit **F** öffnen. Zwischen den Schwertständern führt der offene Durchgang zur Bäckerei. F5 und F9 erhalten den Türzustand. Die Rüstungen und Waffen sind fest aufgestellt.

## Stall

**F6** oder `python spiel.py --stall` startet im Hof mit Blick auf R7. Der Stall lässt sich ohne Tastendruck über seine offene Vorderseite betreten. Die beiden Pferde heben und senken unabhängig voneinander den Kopf, schauen leicht zur Seite, kauen mit Pausen und schlagen gelegentlich mit dem Schweif. Der Trog bleibt fest. Der Seitengang zur Schmiede ist noch geschlossen.

## Schlafzimmer R1-1

Das Schlafzimmer liegt im ersten Obergeschoss auf +2,80 m. Im Quest-Debugmenü den linken Stick gedrückt halten, „Schlafzimmer“ auswählen und mit A bestätigen. In der Windows-Debuganzeige startet F7 denselben Prüfpunkt. Die Turmtür führt zum Absatz von T1. Der Durchgang nach R2-1 ist offen. Der polierte Spiegel hat keine Live-Spiegelung. Die Möbel sind statisch. Die Prüfung in der Brille steht aus.

## Ankleidezimmer R2-1

Im Quest-Debugmenü „Schlafzimmer“ wählen und durch den Seitengang rechts vom Bett gehen. F8 ruft in der Windows-Anzeige den Quest-Prüfpunkt für R2-1 direkt auf. Beide Räume liegen auf +2,80 m. Die Kleider, Anzüge und Hocker sind vorerst fest platziert. Der große Spiegel ist stilisiert und zeigt keine Live-Spiegelung. Ein Gerätetest steht aus.

## Lesestube R3-1

F10 oder `python spiel.py --lesestube` öffnet den Quest-Prüfpunkt im Obergeschoss. Die Gegenstände sind fest platziert.

## Türen zu den Treppenabsätzen

Vor der Tür zum Treppenturm auf das Holzblatt blicken und eine Griff-Taste drücken. Unter Windows übernimmt F diese Eingabe. In T1 führen Türen vom Torzimmer, von der Schmiede, vom Schlafzimmer, vom Gästezimmer, vom Ballsaal und von der Alchemistenkammer auf den jeweiligen Absatz, in T3 von der Speisekammer, der Bäckerei, der Bibliothek, dem Kaminzimmer, dem Rittersaal und der Burgkapelle. Die beiden schmalen Flügel schwenken weit zur Turmwand und bleiben offen. Der Debug-Prüfpunkt speichert den Öffnungsstand.

T1 und T3 sind vom Erdgeschoss bis ins zweite Obergeschoss durchgehend begehbar. Im Geländerdurchlass auf den flachen Antritt gehen. Mit Blick zur Mittelsäule führen die Stufen rechts hinauf und links hinunter. Pro Geschoss eine volle Runde mit 16 Stufen und 2,80 m Höhenunterschied gehen. Auf dem Zwischenabsatz kann man aussteigen oder weiterlaufen. Gehen, Anhalten und Umkehren müssen jederzeit möglich sein. Die Blickrichtung bleibt frei. Die Grifftaste (Windows F) öffnet nur die Tür. Der Debug-Prüfpunkt speichert auch die Position auf der Treppe.

## Hofausstattung

Die beiden Handwinden mit Lastenrollen sind statische Einbauten. Sie haben keine Verbindung zu den Winden im Zugbrückenraum. Vier Laternen hängen an den sechzehn schmiedeeisernen Haken.

## Bibliothek R4-1

F11 oder `python spiel.py --bibliothek` startet in R4-1. Der Durchgang zur Lesestube ist offen. F öffnet die Tür zum Absatz von T3.

## Kaminzimmer R5-1

F12 oder `python spiel.py --kaminzimmer` öffnet den Quest-Prüfpunkt vor dem Kamin. F öffnet die Turmtür links zum Absatz von T3.

Bibliothek und Kaminzimmer sind über den gemeinsamen Treppenabsatz von T3 verbunden. Zum Öffnen vom Absatz aus außerhalb des Schwenkbereichs stehen und die Tür anvisieren.

## Arbeitszimmer R6-1

P oder `python spiel.py --arbeitszimmer` öffnet den Quest-Prüfpunkt im Arbeitszimmer. Links geht es ins Kaminzimmer.

## Waffenkammer R7-1 · Prunkwaffen

U oder `python spiel.py --prunkwaffen` öffnet den Quest-Prüfpunkt der Ausstellung in R7-1. F4 führt zur Waffenkammer im Erdgeschoss.

## Gästezimmer R8-1

G oder `python spiel.py --gaestezimmer` öffnet den Quest-Prüfpunkt im Gästezimmer. Schrank oder Waschtisch aus der Nähe anvisieren und F drücken, um die gefaltete Wäsche umzuräumen. F öffnet auch die Tür zum Absatz von T1.

## Ballsaal R1-2 und R2-2

H oder `python spiel.py --ballsaal` ruft den Quest-Prüfpunkt am Saaleingang auf. Vom Schlafzimmer über T1 eine Runde hinaufgehen und die Tür zum Ballsaal mit F öffnen.

## Rittersaal R3-2 und R4-2

N oder `python spiel.py --rittersaal` öffnet den Quest-Prüfpunkt am Saaleingang. Von der Bibliothek über T3 eine Runde hinaufgehen und die Tür zum Rittersaal öffnen.

## Burgkapelle R5-2 und R6-2

L oder `python spiel.py --kapelle` startet am Kapelleneingang. Vom Kaminzimmer über T3 eine Runde hinaufgehen und die Tür zur Kapelle öffnen. Die Kanzel ist von der Altarseite aus zugänglich. Die Orgel hat noch keine Klangfunktion.

## Schatzkammer R7-2

M oder `python spiel.py --schatzkammer` öffnet den Quest-Prüfpunkt im Eingang von R7-2. Vom Gästezimmer über T1 eine Runde hinaufgehen. Durch die Alchemistenkammer gelangt man zur Schatzkammer. Die Krone und die Münzen bleiben in ihren Behältern.

## Alchemistenkammer R8-2

I oder `python spiel.py --alchemie` startet am Eingang von T1. Geradeaus geht es zur Schatzkammer. F öffnet die Turmtür. Geräte und Gefäße sind noch nicht bedienbar.

## Schmiede R8

O oder `python spiel.py --schmiede` startet im Hof mit Blick auf die offene Schmiede. Einfach hineinlaufen. F öffnet die seitliche Turmtür T1.

## Außengeräusche

Wind und einzelne Vogelrufe begleiten den Weg zur Burg und sind im Hof gedämpft zu hören. Die Pferde klingen aus dem offenen Stall R7. Nach etwa sechs Sekunden im Hörbereich schnaubt eines der Tiere zum ersten Mal. Weitere Atemgeräusche folgen in unregelmäßigen Abständen von etwa 20 bis 45 Sekunden. Ein Wiehern ist nur alle drei bis sechs Minuten im Hörbereich zu erwarten. Blickrichtung und Entfernung beeinflussen die Stereowiedergabe. Die Dateien liegen lokal in der Quest-APK. Beide Plattformen verwenden denselben Mixer aus `Quest/ambience.h`.

## Kellergeschoss 0.33

Umschalt+5 öffnet das Elektroniklabor, Umschalt+6 den Zugangsraum, Umschalt+7 den OP mit Lina und Umschalt+8 den Kontrollraum. Der Test `python Windows/op_test.py` prüft die Liege, den Weg in den Kontrollraum und die Lage des Hemdsaums im Quest-Modell. [OP-Ansicht](OP/Lina-OP.png).
