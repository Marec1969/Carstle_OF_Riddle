# Phase 04 · Bewohner, Figurenwechsel und Rauswurf

30.12.2026 · 0.23 (23) · 3a6780948798 · [Quest-APK](Quest/Burg-am-Graben.apk) · [Prüfprotokoll](Windows/Phase04/Build.txt)

## Nacharbeit im Torzimmer

[Vorher](Windows/Phase04/Vorher.jpg) · [Nachher](Windows/Phase04/Nachher.jpg) · [Regal seitlich](Windows/Phase04/Seite.png) · [Tisch](Windows/Phase04/Tisch.png) · [Stuhl](Windows/Phase04/Stuhl.png)

Bei jeder durchsuchten Dose blieb der Deckel 14 cm seitlich, 8,3 cm nach hinten und 2,6 cm nach oben versetzt. Der Fehler war in der Kontrollszene an der mittleren Dose sichtbar. Alle drei Deckel heben sich jetzt kurz senkrecht und setzen sich nach 0,86 Sekunden wieder mittig auf den Rand. Beim Greifen bewegen sich Dose und Deckel gemeinsam. Die Information „durchsucht“ bleibt erhalten.

Die Oberseiten der Beine endeten in derselben Ebene wie die Platten. Die Beine enden jetzt 58 mm unter der Oberfläche innerhalb der 70 mm starken Bretter. Doppelte Streifen des Tischläufers sind entfernt. Vier Ansichten aus der Windows-Vorschau zeigen die Korrektur. Den Eindruck bei Kopfbewegungen auf Quest bitte noch prüfen.

## 1 · Bestand

Es gab Y, zwei Begleiter, ansprechbare Raumobjekte, animierte Bewohner, die Winden, die Backfolge und Prüfpunkte. In Keller, Obergeschossen und Treppenhaus wechselte zuvor nur die aktive Rolle.

## 2 · Neue Funktionen

- Eigene Geschoss- und Treppenstände für Finn, Emma und Oskar. Die Position eines wartenden Freundes bleibt beim Wechsel erhalten. In Gefahr können freie Begleiter ausweichen.
- Adelheid beginnt nach dem Sichern der Winde einen Rundgang durch Ballsaal, T2, Rittersaal, T3, Bäckerei, Hof, Stall, Schmiede, Torzimmer, T1, Schlafzimmer, Ankleidezimmer und Lesestube. Ihr Weg umfasst beide Stege. Sie öffnet die benötigten Türen und lässt sie offen.
- Sichtkontakt führt nach Vorwarnung zum Ruf „He! Ihr da!“. Die erkannte Figur bleibt über Y und Laden hinweg das Ziel. Deckung unterbricht die Entdeckung. Nach 2,65 Sekunden ununterbrochener Entdeckung steht die Gruppe vor der Brücke. Sie behält die Schlüssel, Rätselstände und offenen Wege. Adelheid setzt oben neu an.
- [Brutus](Windows/Phase04/Brutus.png) wacht vor der Schatzkammer. Er atmet, dreht den Kopf und knurrt bei Annäherung. Der Torwärter prüft das Siegel eines Brots. Der ungestempelte Laib bleibt bei der Gruppe.

## 3 · Erweiterungen

Konrad steht zeitweise auf und geht im Arbeitszimmer. Das Federkratzen pausiert. Mortimers vorhandener Gang bleibt erhalten und wird durch die Wache am Durchgang ergänzt. Die Backzeit läuft auch auf anderen Geschossen weiter. Prüfpunkte im Format 23 enthalten die Rollenorte, den Rundgang, Entdeckung und Brotstatus. Die Leser für ältere Formate bleiben erhalten. Ein aus der Hand verlorener Uferstein lässt sich neu aufnehmen.

## 4 · Dateien

- Quest/ – patrol.h, bridge.h, motion.h, entry.h, entry_pose.h, entry_sound.h, entry_text.py, ambience.h, room_sound.h, room_animation.h, rooms.h, debug_checkpoint.h, debug_panel.py, main.cpp, build.py, AndroidManifest.xml und erzeugte Ressourcen.
- Spielwelt/ – residents.py, rooms.py und world.py.
- Windows/ – game.cpp, spiel.py, build.cmd, patrol_test.cpp, phase04_test.py und Aufnahmen in Phase04/.
- Beide AGENTS.md, Storybook.md, Umsetzung.md, Klangkonzept.md, Quest/README.md, Phase03.md, dieser Bericht und der Plangenerator mit den erzeugten Beschreibungen für R8-2.

## 5 · Klang

[Adelheid](Windows/Phase04/Adelheid.wav) und [Brutus](Windows/Phase04/Brutus.wav) sind Mitschnitte der gemeinsamen Stereomischung. Schritte, Schlüsselbund, Stegknarren und Knurren werden aus Spielereignissen ausgelöst. Die Spitzenwerte betragen 3869 und 3221 bei 16 Bit. Dialoge bleiben Texteinblendungen. Keine Musik hinzugefügt.

## 6 · Tests

Der automatische Rundgang prüfte alle 55 Wegabschnitte einschließlich der Wendeltreppen und beider Stege. Kein gesperrter Wegpunkt. Bei 189 Schlüsselereignissen stimmte die Quelle mit Adelheids Position überein. Geschlossene Tür, offene Tür, Wand, Geschoss, Deckung, Schlüsselbesitz, Backzeit, Steinverlust, Brot mit und ohne Stempel, Hund, Figurenwechsel während der Entdeckung, Speichern, Laden und Wiedereintritt wurden geprüft. Die positive Brotprüfung verwendet einen vorbereiteten Testzustand.

Der Eingabetest `python Windows/phase04_test.py --bilder --ton` prüft zusätzlich die reale Eingabeschleife der Vorschau. Die Vergleichsbilder im Torzimmer verwenden feste Kamerawinkel. [Rauswurf](Windows/Phase04/Draussen.png) · [Wiedereintritt](Windows/Phase04/Zurueck.png).

## 7 · Build und Gerät

Die Quest-APK wurde mit v3 signiert. SHA-256 `8939BABFA08AC4AD9856593013A78A187684999B3F7191B80C845AF577BC81D0`. Windows wurde danach gebaut. Welt, Texturen, Shader und Quellen stimmen mit der APK überein. 0.23 wurde auf ausdrücklichen Wunsch installiert. Die Prüfsumme der installierten APK stimmt überein. OpenXR meldete VISIBLE und FOCUSED.

## 8 · Grenzen der aktuellen Umsetzung

Der Rauswurf versetzt die Gruppe direkt vor die Brücke. Eine animierte Begleitung zum Tor gibt es noch nicht. Die Sichtprüfung verwendet die begehbaren Grundrisse und kann niedrige Möbel zu stark als Deckung werten. Bei Geräuschen wird Adelheid aufmerksamer und beschleunigt auf ihrer Route. Sie sucht noch keinen freien Weg zur Quelle. Begleiter versuchen auszuweichen, eine sichere Deckung ist nicht garantiert. Konrads Weg ist lokal. Der Transport durch den Brotschacht, das Stempeln und der Befehl für Brutus gehören zu den späteren Rätseln. Der physische Test mit Quest-Controllern und die Prüfung auf Flimmern in Bewegung stehen aus.

## 9 · Persönlicher Test

Den linken Stick mindestens 0,65 Sekunden drücken, loslassen und auf Seite vier mit A wählen.

- **Kontrollgang** – Kurz stehen bleiben und nach der Warnung Y drücken. Nach dem Rauswurf geradeaus über die Brücke in den Hof gehen. Beim zweiten Versuch rechtzeitig hinter der Mauer verschwinden.
- **Brutus** – Am Boden vor dem Durchgang nachsehen und langsam auf den Hund zugehen.
- **Brotprüfung** – Zum Torwärter schauen und greifen. Anschließend die Deckel frontal und seitlich, Tisch und Sitz aus der Nähe und im Vorbeigehen prüfen.
- **Treppen** – Auf halber Höhe dreimal Y drücken und dieselbe Stufe kontrollieren. Auch mit dazwischen gespeichertem Prüfpunkt wiederholen.

Unter Windows entsprechen die drei neuen Einstiege Umschalt+F6, Umschalt+F7 und Umschalt+F8.

## 10 · Nächster Abschnitt

Phase 05 mit den Rätseln 5 bis 7 wurde freigegeben.
