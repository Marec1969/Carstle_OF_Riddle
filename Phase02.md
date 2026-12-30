# Phase 02 · Raumklang und Nachprüfung der Rückmeldungen

30.12.2026 · Entwicklungsstand 0.21 (21) · 2c4985dac67d · [Buildprotokoll](Windows/Phase02/Build.txt) · [Messwerte](Windows/Phase02/Pruefung.txt)

Die persönliche Prüfung von 0.20 ergab vier Beanstandungen. Nach der technischen Korrektur hat die bedingte Freigabe den Beginn von Phase 02 ermöglicht. Die visuelle und akustische Abnahme von 0.21 ist offen.

## 1 · Bestand

Die sieben Aufnahmen der Außenwelt, die Standuhr, der Stereomixer mit 48 kHz, AAudio, die Debug-Punkte und die Spielwelt sind weiter in Gebrauch. Keine Sprachwiedergabe. Finns Begrüßung bleibt Text.

## 2 · Neue Funktionen

- Sechs gespeicherte Pegel für Gesamt, Umgebung, Bewohner und Ereignisse, Sprache, Rätsel und Musik. Die Einstellungen liegen getrennt vom Spielprüfpunkt. Die beiden unbesetzten Kanäle sind mit neutralen Testwerten geprüft.
- Geräuschquellen im Raum, richtungsabhängige Wiedergabe, gleitende Übergänge, Dämpfung und Höhenfilterung abhängig von der Öffnung. Das ist eine Näherung anhand von Raum und Türzustand. Die Berechnung verfolgt keine Schallwege durch beliebig viele Räume.
- Schritte nach Laufstrecke und Boden mit unterschiedlichem Nachhall. Ein Wechsel der Spielfigur oder ein großer Positionssprung erzeugt keinen Schritt. Die laufende Mischung folgt der aktiven Perspektive.
- Hintergrund wird während der Begrüßung und bei Rätselrückmeldungen abgesenkt. Die Uhr und die übrigen bestehenden visuellen Hinweise bleiben erhalten.

## 3 · Erweiterungen und Fehlerkorrekturen

| Meldung | Umsetzung und technischer Befund |
|---|---|
| Brunnen | Überlagerte Deck- und Seitenflächen durch jeweils einen durchgehenden, abgeschrägten Stein ersetzt. Mörtel liegt zurück. [Hofansicht](Windows/Phase01/Kontrolle0.png) |
| Türen | Die angrenzenden Räume der Obergeschosse teilen sich jetzt eine durchgehende Laibung. Mauerwerk an Küche und Treppentürmen zurückgesetzt und die inneren Rahmen an T2 und Hof freigestellt. Durchgänge und Kollisionsgrenzen bleiben erhalten. [Kontrollansichten](Windows/Phase01/Pruefbilder.png) |
| Standuhr | Schon vor der Änderung bewegten sich beide Zeiger in der Vorschau. Die Begrenzung auf 40 ms pro Bild konnte die Uhr auf der Quest bei niedriger Bildrate verlangsamen. Das Uhrwerk berücksichtigt nun aktive Bildabstände bis 250 ms. Die Spielphysik behält ihre Begrenzung. Stunden und Minuten lassen sich getrennt stellen. **Kein Sekundenzeiger.** |
| Adelheid | Die Textur des Dreiviertelporträts lag versetzt über der Nase und zog einen Streifen über die Wange. Die unverdeckte Gesichtsseite ist jetzt beidseitig an Nasenrücken, Spitze und Lippen ausgerichtet. Geometrie, Kleidung und andere Personen sind unverändert. [Vorher](Windows/Phase01/AdelheidVorher.png) · [Nachher](Windows/Phase01/AdelheidNachher.png) · [Rundumansicht](Quest/Figuren/Adelheid-3D.html) |

## 4 · Dateien

- Spielwelt/ mit courtyard.py, bedroom.py, kitchen.py, towers.py, shaft.py, world.py und residents.py. Adelheids Rundumansichten und die abgeleiteten Weltdaten wurden neu erzeugt.
- Quest/ mit opening.h, main.cpp, study_clock.h, rooms.h, checkpoint_test.cpp, ambience.h, room_sound.h, sound_levels.h, debug_panel.py, build.py, AndroidManifest.xml und README.md.
- Windows/ mit game.cpp, spiel.py, build.cmd, ambience_test.py, winden_test.py, uhr_test.py, raumklang_test.cpp, phase01_test.py und phase02_test.py sowie Prüfdateien in Phase01 und Phase02.
- Beide AGENTS-Dateien, Umsetzung, Klangkonzept, Phasenberichte. Story und Maßpläne bleiben gültig. Keine Shaderänderung.

## 5 · Klangproben

[Zum Brunnen](Windows/Phase02/ZumBrunnen.wav) · [T4 isoliert im Hof](Windows/Phase02/T4-Hof.wav) · [Kamin](Windows/Phase02/Kamin.wav) · [OP](Windows/Phase02/OP.wav) · [Labor](Windows/Phase02/Labor.wav) · [Uhr im Arbeitszimmer](Windows/Phase02/Uhr.wav)

Die zusätzlichen Geräusche entstehen prozedural. Dazu gehören auch Blätter, Wasser, Frösche, Tauben, Kessel, Federkratzen und Luftzug. Der gleiche Motor mit 74 Hz und einem metallischen Anteil bei 223 Hz klingt am Graben, im Hof und in T4 mit unterschiedlicher Stärke. Noch keine Musik oder neuen Dialoge.

## 6 · Tests

- [x] Ursprünglichen und korrigierten Zeitlauf im Vertexpuffer geprüft. Der Minutenzeiger dreht sich in fünf simulierten Minuten um 30°, der Stundenzeiger um 2,5°. [Start](Windows/Phase01/UhrStart.png) · [nach fünf Minuten](Windows/Phase01/UhrFuenf.png)
- [x] 64,62 s Uhrfortschritt beim Weg vom Arbeitszimmer zum Kamin und zurück einschließlich einer Minute Aufenthalt. Stunden vor und zurück ohne Minutenverlust. 1200 simulierte Bilder zu 50 ms ergeben 60 Sekunden. Glockenfolge und Laden nach Schlag sieben bestanden.
- [x] R1 mit geschlossener, halb und ganz geöffneter Tür. Effektivpegel 72,7 / 98,1 / 183,9 PCM-Einheiten. Das Verhältnis der Signaländerung zum Pegel stieg von 0,231 auf 0,339. Am Kamin wechselte der stärkere Kanal beim Umdrehen von rechts nach links.
- [x] T4 im Hof isoliert gemessen, während des Hinweises ausgeblendet. Schritte, Priorisierung, Stummstellung, alle Pegel nach Prozessneustart und Tonauswahl in der Vorschau geprüft. 12 simulierte Minuten mit 21 Atemereignissen und dreimal Wiehern. Hof und Bibliothek jeweils zehn Minuten offline ohne Übersteuerung.
- [x] Normale Route, Inventar, Gatter, Winden, Treppen, Stege, Keller und Prüfpunkte erneut getestet. Aufnahmen ausschnittweise abgehört. Für den isolierten Uhrentest wurden Feder und Feuer stummgeschaltet.
- [ ] Persönliche Sicht-, Controller- und Hörprüfung mit der neuen APK. Komfort, Aussetzer und Laufzeit auf dem Gerät messen.

Nach dem Standardbuild aus dem Projektstamm zusätzlich ausführen.

```powershell
python Windows/uhr_test.py
python Windows/ambience_test.py
python Windows/phase01_test.py --bilder
python Windows/phase02_test.py
```

## 7 · Build und Installation

Signierte Quest-APK und Windows-Abgleich erfolgreich. Das Update wurde installiert, die Datei auf der Quest hat dieselbe SHA-256-Prüfsumme wie [die lokale APK](Quest/Burg-am-Graben.apk).

`6A01B975BF4F779BE7F892FD16F535A5705E393FE13BD0EC136ED4045D6548BD`

Beim Start meldete das Quest-System einen offenen Ausschalt-Dialog. Die Startanforderung wurde vorgemerkt. Ein aktiver VR-Lauf dieser Fassung konnte noch nicht bestätigt werden.

## 8 · Grenzen

Flimmerfreiheit in Bewegung und Wirkung der neuen Klänge über die Quest-Lautsprecher sind persönlich zu beurteilen. Die Raumgrundgeräusche sind eine erste Mischung. Einzelgeräusche noch fehlender Interaktionen, Bewohneraktionen und Rätsel folgen mit den jeweiligen Funktionen. Die Lautstärkeseiten liegen aktuell im Entwicklungsmenü.

## 9 · Selbst prüfen

1. Ausschalt-Dialog in der Brille abbrechen. Falls der Start nicht automatisch fortgesetzt wird, „Burg am Graben“ unter unbekannten Quellen öffnen.
2. Linken Stick mindestens 0,65 s drücken, loslassen und im Menü nach rechts bewegen. Links/rechts wechselt die Gruppe, hoch/runter den Pegel. A oder B übernimmt und speichert. Windows verwendet Umschalt+F1, Pfeiltasten und Enter.
3. Innenhof wählen. Langsam um den Brunnen gehen, am Rand vorbeischauen, zum Stall drehen. Vom Ankleidezimmer oder von der Lesestube aus die Durchgänge aus schrägem Winkel überprüfen.
4. Arbeitszimmer wählen, nahe an die Uhr treten und eine seitliche Grifftaste kurz drücken. Beide seitlichen Griffe ziehen das Schlagwerk auf. Ein seitlicher Griff stellt Minuten, eine Zeigefingertaste Stunden. Rechts vor, links zurück. Windows P, F, J/K und Umschalt+J/K. Eine Minute abwarten und die nächste Teilung überprüfen.
5. Ballsaal für Adelheid, Kaminzimmer für die Richtung des Feuers, Hof und Graben für das leise periodische Brummen. Einmal mit Kopfhörern und einmal über die eingebauten Lautsprecher hören.

## 10 · Nächste Phase

Phase 03 wurde ausdrücklich gestartet. [Stand 0.22](Phase03.md). Die persönliche Hörprüfung bleibt offen.
