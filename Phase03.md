# Phase 03 · Vom Apfelbaum bis zum Brunnen

30.12.2026 · Quest 2 · 0.22 (22) · Quellenstand 79774a1ecf17

[APK](Quest/Burg-am-Graben.apk) · [Buildprotokoll](Windows/Phase03/Build.txt) · [Bilder aus dem Test](Windows/Phase03/Bilder.jpg)

## 1 · Ausgangslage

Pflücker, Inventar, Figurenwechsel, Helfer, Gatter, Torzimmer mit Dosen, Stall, Brunnen und beide Winden gab es bereits. Die Brücke gab beim ersten Zug nach und die mittlere Dose erlaubte die Schlüsselnahme vor der Ablenkung.

## 2 · Neue Spielmechanik

- **Brücke** – Der erste Zug spannt das Seil und bewegt den Bremshebel am Zahnrad der Brückenwinde. Ein Stein kann den Hebel umlegen. Fehlwürfe lassen sich wiederholen. Erst mit lockeren Seilen lässt sich die Brücke herunterziehen.
- **Fallgatter** – Einseitiges Anheben verkantet das Gatter. Finn und Oskar heben es zusammen an. Hinter Emma fällt es zurück.
- **Torwärter** – Finn oder Oskar holen den Apfel und reichen ihn durch die Stäbe. Emma lockt das Pferd aus dem Verschlag zum Eimer. Der Torwärter steht auf und geht über den Stall zum Brunnen. Ohne Schlüssel endet die Ablenkung nach 50 Sekunden. Sobald beide zurück sind, lässt sich ein neuer Apfel holen.
- **Winden** – Die mittlere Dose liefert den Schlüssel für R2. Die Gatterwinde läuft beim Loslassen zurück, bis die Sperre oben einrastet. Dann folgen die Männer zum Brunnen. Die Brückenwinde bleibt separat bedienbar.

## 3 · Erweiterungen

Die vorhandenen Modelle bewegen sich mit dem Rätselzustand. Die Prüfpunkte enthalten jetzt unter anderem Bremse, Apfelbesitz, Pferd, Torwärter, Dosenwahl und Sperre. Zwei zusätzliche Einstiege verkürzen die Nachprüfung. Die Raumpläne für [R1](Konstruktionspläne/Zimmer/R1.md), [R2](Konstruktionspläne/Zimmer/R2.md) und [R7](Konstruktionspläne/Zimmer/R7.md) beschreiben die neuen Interaktionen.

## 4 · Dateien

- Quest/ – entry.h, entry_pose.h, entry_sound.h, entry_text.py, bridge.h, rooms.h, room_animation.h, debug_checkpoint.h, debug_panel.py, route_test.cpp, AndroidManifest.xml, ambience.h, main.cpp, build.py und erzeugte Ressourcen.
- Spielwelt/ – entry_props.py, world.py, rooms.py, gate.py, bridge.py, stable.py, courtyard.py und residents.py.
- Windows/ – game.cpp, spiel.py, phase01_test.py, phase03_test.py, winden_test.py, abgeglichene Vorschau und Prüfmaterial.
- Dokumentation – beide AGENTS.md, Quest/README.md, Storybook.md, Umsetzung.md, Klangkonzept.md, Phase02.md, dieser Bericht sowie Konstruktionspläne/Zimmer/plaene.py mit erzeugten Plänen und Beschreibungen.

## 5 · Ton

Die gemeinsame Laufzeit erzeugt die Geräusche räumlich. Die folgenden Ausschnitte stammen aus dem Testlauf mit 48 kHz Stereo. Die Zahlen sind Spitzenwerte bei 16 Bit.

| Probe | Spitze | Hörmerkmal |
|---|---:|---|
| [Stein](Windows/Phase03/Stein.wav) | 4819 | Aufprall und heller Hebeltreffer |
| [Gatter](Windows/Phase03/Gatter.wav) | 4098 | Metall und Ketten |
| [Ast](Windows/Phase03/Ast.wav) | 5871 | Laub beim Pflücken |
| [Pferch](Windows/Phase03/Pferch.wav) | 8060 | Riegel und Huftritt auf Stroh |
| [Brunnen](Windows/Phase03/Brunnen.wav) | 10570 | Pflaster, Eimer, Sessel und Schritte |
| [Dose](Windows/Phase03/Dose.wav) | 7949 | Rascheln und Schlüsselklirren |
| [Winde](Windows/Phase03/Winde.wav) | 8752 | Kettenlauf und Sperre |

Keine Musik oder Sprachausgabe. Für den späteren musikalischen Auftakt sind 0 bis 0,55 Sekunden vorgesehen, Ausblenden bis 0,65 Sekunden. Finns Text erscheint ab 0,75 Sekunden.

## 6 · Tests

Nach dem Quest-Build und Windows-Abgleich läuft `python Windows/phase03_test.py --bilder --ton` mit regulären Eingaben vom Spielbeginn bis zur Wiedervereinigung. Der Test verfehlt das Fenster absichtlich, prüft die verschlossene Tür und die bewachten Dosen, lässt den Torwärter zurückkehren und wiederholt die Ablenkung. Danach folgen eine leere Dose, Schlüssel, Rücklauf, Abfangen, Sperre und Treffen. Prüfstände werden zwischendurch gespeichert und wieder geladen. Die zusätzliche Außenansicht am Brunnen dient nur der Bildkontrolle.

Bestanden sind auch die bisherigen Tests für Route, Kollision, Prüfpunkte, Winden, Raumklang, Standuhr, Umgebung, Phase 01 und Phase 02. Kein Übersteuern in den sieben Ausschnitten. Die simulierten Eingaben ersetzen keine Prüfung mit realen Händen.

## 7 · Build

Quest-APK erfolgreich gebaut und Signatur v3 geprüft. SHA-256 `7AA9BD0CA8C820BFB343EA9D64EA5A6A5115475C08218CB164F8B9759B8872FA`. Windows wurde anschließend aus dem Quest-Stand erstellt. Der Abgleich von Welt, Texturen, Shadern und Quellen war erfolgreich. Nachtrag vom 30.12.2026 – 0.22 wurde auf Wunsch auf der Quest 2 installiert. Die SHA-256-Prüfsumme auf der Brille stimmte überein. OpenXR meldete VISIBLE und FOCUSED. Die gemeldeten Grafikfehler in R1 sind in [0.23](Phase04.md) nachgearbeitet.

## 8 · Offene Punkte

Der Wurf gleicht den Höhenverlust teilweise aus. Die seitliche Ausrichtung bleibt beim Spieler. Das Pferd folgt der Lockbewegung auf einem festgelegten Weg. Übergabe, Dosenschütteln und Öffnen sind Griffaktionen. Freies physisches Schütteln und einzelne Gesten der Erzählung wie der Türstoß mit dem Fuß sind nicht nachgebildet. Auf Quest bleiben Zielgefühl, Kontakt von Haken, Händen und Hufen, Laufbewegung, Klangrichtung, Bildruhe und Leistung zu beurteilen.

## 9 · Persönlicher Test

1. **Start** – Den Pflücker rechts vom Baum greifen, zur Brücke bringen, einhaken und mit beiden Helfern ziehen. Nach dem Anschlag vom Ufer aus links zum Fenster gehen. Der Pflücker wird verstaut. Stein greifen, durch das offene Fenster auf den Holzgriff zielen und loslassen. Zurück an der Brücke den Pflücker greifen, einhaken und erneut ziehen.
2. **Gatter** – Mit Y zu Emma wechseln. Wenn beide Männer heben, den rechten Stick drücken und unter dem Gatter durchgehen. Die verschlossene Tür und die Dosen ausprobieren. Emma innen direkt vor dem Gitter abstellen.
3. **Apfel** – Mit Y nach draußen wechseln. Den Pflücker am Brückenufer aufnehmen. Am Baum auf den Ast zielen, greifen, kurz warten und den Apfel greifen. Am Gitter durchreichen und mit Y zurück zu Emma wechseln.
4. **Stall** – Rechts neben dem festen Trog in den Gang gehen. Am seitlichen Riegel einmal den Apfel zeigen und beim zweiten Griff die Pforte zum Heu hin aufschwenken. Mit einigen Schritten Abstand langsam zum Brunnen gehen. Bleibt das Pferd zurück, wieder annähern. Am Brunnen den Apfel per Griff in den Eimer legen. Sobald der Torwärter draußen ist, in R1 eine Dose greifen. Der erste Griff schüttelt sie, der zweite öffnet sie.
5. **R2** – Mit Schlüssel öffnen und die linke Kurbel ansehen. Rechts halten, kurz loslassen und wieder greifen. Ganz oben rechts weiter halten und links dazugreifen. Beide loslassen und am Brunnen nach Finn und Oskar sehen.

**Direkteinstieg** – Den linken Stick mindestens 0,65 Sekunden drücken, loslassen und im Entwicklungsmenü „Ufersteine“ oder „Apfeldieb“ mit A wählen. Unter Windows öffnen Umschalt+1 und Umschalt+3 diese Szenen. Q/E simulieren die Hände, F bedient Raumaktionen, J/K bewegen die Winde, F sichert sie oben. F5 und F9 speichern und laden einen Prüfpunkt.

## 10 · Danach

Phase 04 wurde ausdrücklich freigegeben. Die erneute Sichtkontrolle des Torzimmers in 0.23 steht aus.
