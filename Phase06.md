# Phase 06 · Der Schlüssel auf dem Brunnengrund

## 1 · Bestand

Der vorhandene Hofbrunnen hat bereits eine Öffnung im Granitpflaster. Unter dem alten Mauerwerk führt der Schacht bis auf −4,55 m. Dach, Einfassung, Winde und Schöpfeimer bleiben erhalten. Die drei Freunde, der Apfeldieb, der Pferch und der Blasebalg übernehmen neue Aufgaben. Der Zugang zur Alchemistenkammer nutzt den Ruf durchs Hörrohr aus Rätsel 7. Der Tauchgang verlangt kein gelöstes Festmahl.

## 2 · Neue Funktionen

Glocke, Schlauch, vier Luftstöße, Auftriebsprobe, Gewicht, Geschirr und Sitzgurt bilden die Ausrüstung. Ein Fisch zeigt den Luftvorrat. Jede Figur kann tauchen. Die nächste in der Y-Reihenfolge pumpt, die dritte führt das Zugpferd. Während des Tauchgangs bleiben die Aufgaben an die Figuren gebunden. Der Gurt fährt 4,60 m. Jederzeit kann der Taucher mit zwei Schlägen zurückkehren. Bei Entdeckung holt die Mannschaft den Taucher zuerst hoch.

Am Grund liegen eine rostige Scheibe und unter dem Stein der Schlüssel. Nach dem Aufwirbeln des Schlamms lässt sich der Ring greifen, quer drehen und herausziehen. Der Fund setzt nur das Recht für die Labortür. Luke und Codeschloss behalten eigene Voraussetzungen.

## 3 · Erweiterungen

Die Kurbel rechts am Pfosten senkt den Schöpfeimer und holt ihn nach dem Füllen wieder hoch. Beim Umbau der Winde steht der Schöpfeimer neben dem Brunnen. Nach dem Aufstieg kann man die Ausrüstung abbauen und erneut Wasser holen. Der Pferch öffnet sich beim Herausführen. Seil, Sitzgurt, Pferd und Blasebalg bewegen sich abhängig vom Tauchzustand. Die Kamerahöhe richtet sich im Gurt nach der Figur. Für diesen Abschnitt bleiben Blick und Y frei, während die Figuren an ihren Arbeitsplätzen bleiben.

## 4 · Dateien

- Quest/dive.h, bridge.h, entry.h, rooms.h, patrol.h und motion.h enthalten Ablauf, Rollenzuweisung, Sichtprüfung und Haltung.
- Quest/entry_pose.h, room_animation.h, main.cpp, entry_text.py, ambience.h und entry_sound.h enthalten Darstellung, Hinweise und Ton.
- Quest/debug_checkpoint.h, debug_panel.py, build.py und AndroidManifest.xml ergänzen fünf Einstiege, Format 25 und den neuen Build. Die bisherigen Leser bleiben erhalten.
- Spielwelt/dive.py, courtyard.py, smithy.py und world.py erzeugen den Schacht und die beweglichen Teile im Quest-Export. Die Bereichslisten werden mitgeneriert.
- Quest/checkpoint_test.cpp, Windows/dive_test.cpp, phase06_test.py, game.cpp, spiel.py und build.cmd prüfen und simulieren diesen Stand.
- [Schachtschnitt](Konstruktionspläne/Zimmer/Brunnen.svg) und [Zimmerpläne](Konstruktionspläne/Zimmer/index.html) mit T1/T2 als Fundmarken in [Stall](Konstruktionspläne/Zimmer/R7.svg), [Schmiede](Konstruktionspläne/Zimmer/R8.svg) und [Alchemistenkammer](Konstruktionspläne/Zimmer/R8-2.svg). Ergänzt sind auch Storybook, Umsetzung, Klangkonzept, Quest/README und beide Agentendateien.

## 5 · Klang

Beim Eintauchen werden Hof und Bewohner allmählich leiser und dumpfer. Das Pumpen und die beiden Kupferschläge bleiben hörbar. Die Mischung folgt bei Y dem Standort der übernommenen Figur. [Luftprobe](Windows/Phase06/Luft.wav), [Schacht](Windows/Phase06/Schacht.wav) und [Klopfen](Windows/Phase06/Klopfen.wav) zeigen Signal ohne digitale Übersteuerung. Während der Suche und bis zum Auftauchen bleibt die Musik aus. Die Hinweise erscheinen als Text. Hörprüfung in VR offen.

## 6 · Tests

Der [Buildlauf](Windows/Phase06/Build.txt) prüft alle fünf Einstiege. Der C++-Test setzt die Gruppe an begehbare Stellen und führt die Aktionen über die Spielsteuerung aus. Er prüft das Schöpfen vor und nach dem Tauchgang, alle drei Taucher, Y, Speichern und Laden, den zu frühen Griff, ein verpasstes Klopfsignal, einen Abbruch und die Labortür. Für den Störfall startet Adelheid auf ihrem Hofweg in Sichtweite des Pferdeführers. Die Sichtprüfung muss den Helfer erkennen, während die Bewegungssperre im Gurt aktiv bleibt.

Die Eingabesimulation prüft das Umkehren der Glocke, den Schlauch, vier Pumpstöße, Abstieg, Rollenwechsel, Laden, Schlüsselfund, Klopfen, vorzeitigen Aufstieg und Rückkehr. [Vergleichsbilder](Windows/Phase06/Bilder.jpg) zeigen die Ausrüstung und den Vorsprung vor und nach der Suche.

## 7 · Build und Gerät

**Nachtrag 0.26** – Die aktuelle APK enthält auch die [Menü- und Griffkorrekturen](Quest/README.md). Mit A und „Startpunkt wählen“ die fünfte Seite öffnen. [Menübeispiel mit einem belegten Platz](Windows/Debug26/home1.png) · [Startpunkte](Windows/Debug26/dive.png). Signatur v3 geprüft, Quellenabgleich e9f765cf29e8. SHA-256 `B9155B5A1628209384DDEFE953A774B9B432B76D843F887D3481BA564ADEABB9`. Der folgende Eintrag dokumentiert den Vorgänger.

30.12.2026 · Quest/Burg-am-Graben.apk 0.25, Code 25, Signatur v3 geprüft. SHA-256 `C879F42AA9903A294720F6E1B1FA6DB27B5524488A006F4283BEDE76DEBDD305`. Der Abgleich von Welt, Texturen, Shadern und Quellen war erfolgreich (8fc372f24adc). Die letzte Übertragung auf die Quest 2 war Version 0.24. OpenXR meldete dort VISIBLE und FOCUSED.

## 8 · Grenzen der aktuellen Umsetzung

Getestet sind die einzelnen Spielabschnitte und die zusammenhängende Zustandsfolge mit gesetzten Ausgangspositionen. Die persönliche Prüfung der gesamten Laufstrecke und des Sitzkomforts in VR steht aus. Der Einstieg setzt die Helfer an ihre Stationen. Pumpe und Pferd laufen anschließend synchron zur Aufgabe. Umstecken, Drehen und Klopfen sind geführte Griffaktionen. Die Hand muss dabei keine reale Drehbewegung ausführen. Schlamm, Luftzufuhr und Auftrieb sind animiert. Die abschließende Apfelgabe wird am Pferch mit Text und Ton dargestellt. Die Übergabe aus der Hand ist noch nicht animiert.

## 9 · Persönlicher Test

Linken Stick mindestens 0,65 Sekunden drücken und loslassen. Im Entwicklungsmenü auf Seite fünf mit A starten. Unter Windows gelten Strg+F8 bis Strg+F12.

1. **Kupferglocke.** Hinter der Tür den großen Eimer zweimal greifen. Den Schlauch darüber nehmen. Im normalen Spiel zuvor am Absatz von T1 den sprechenden Kessel verwenden.
2. **Luftprobe.** Viermal den Blasebalg bedienen. Am Brunnen mittig die leere Glocke ausprobieren. Das Gewicht links vorne in der Schmiede unter den Werkzeugen und das Geschirr bei den Heuballen holen. Am Pferch das Pferd ausrüsten. Am Brunnen den Gurt einhängen.
3. **Tauchgang.** Mit Y den Taucher wählen. Von der Torseite zur Mitte schauen und zweimal greifen. Beim Abstieg mit Y zu den Helfern und zurück wechseln. Beim ersten Versuch seitlich schauen und zweimal innerhalb von 1,6 Sekunden greifen. Nach dem Auftauchen wieder einsteigen.
4. **Felsvorsprung.** Zum Stein schauen und greifen. Nach dem Absinken des Schlamms dreimal greifen. Mit zwei weiteren Griffen das Aufstiegssignal geben.
5. **Rückkehr.** Mit dem geborgenen Schlüssel zweimal klopfen. Am Brunnen den Eimer einhängen. An der Kurbel ablassen, auf das schlaffe Seil warten und wieder greifen. Im Stall nach dem zurückgekehrten Pferd sehen.

## 10 · Nächster Abschnitt

Nach Prüfung und gesonderter Freigabe folgt Phase 07 mit Wunderbohne und Geisterstunde. Die Wasserprobe dieser Phase endet beim vollen Schöpfeimer.
