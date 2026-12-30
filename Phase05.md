# Phase 05 · Vom Brot zum Pokal

## 1 · Bestand

Die Burg behält ihren Grundriss, die vorhandenen Bewohner und die Ausstattung. Die Rätsel nutzen unter anderem die Küchenschublade, den Backofen, die 20 Gedecke, den Sekretär, die Windrose und die 42 Gefäße der Schatzkammer. Im regulären Spiel beginnt dieser Abschnitt nach dem Sichern der Winde.

## 2 · Neue Funktionen

- Rätsel 5 verbindet Speiseaufzug, Nachrichten für Lina und ein gestempeltes Brot. Ein zusätzliches Gedeck lockt Konrad aus dem Arbeitszimmer. Der Zuruf lässt sich nach seiner Rückkehr wiederholen.
- Rätsel 6 führt über Adelheids Kontrollgang zu Messingfuß und Stickerei. Die Tanzplatten verlangen Fuß und Schwalbe. Man kann die Platten betreten oder im Stand auslösen. Hinter dem Fächer steckt die Einladung.
- Rätsel 7 verbindet Hörrohr, Kessel und Protokoll. Brutus verlässt den Durchgang. Das Siegel gibt die Plätze an der Tafel frei. Die Wasserprobe führt zum Wachsverschluss und zum Messingzylinder.

## 3 · Erweiterungen und Fehlerbehebungen

Beim sitzenden Torwärter war die Kopfdrehung stark begrenzt. Er richtet Kopf und Schultern zum Spieler im Zimmer oder vor der offenen Tür aus, atmet, verlagert sein Gewicht und bewegt die Hand mit dem Apfel. Beim Aufstehen geht er in den bisherigen Gang über. [Blick zur Tür](Windows/Phase05/BlickTuer.png) · [Blick zum Regal](Windows/Phase05/BlickRegal.png)

Der Pflücker lässt sich nach dem Absenken der Brücke über die ganze Stablänge greifen. Erst bei freier Haltung wechselt der Besitz. Eine blockierte Aufnahme lässt den Stab verfügbar. Die alte Barriere der hochgestellten Brücke entfällt bei offener Brücke. Handwechsel, Inventar und Y bleiben möglich.

Sieben neue Debug-Einstiege und Prüfpunkte im Format 24 sichern auch Rätselzwischenstände. Die Fundstellen sind in 14 [Zimmerplänen](Konstruktionspläne/Zimmer/index.html) mit P gekennzeichnet.

## 4 · Dateien

- Quest/feast.h, bridge.h, entry.h, rooms.h, patrol.h, debug_checkpoint.h, debug_panel.py und main.cpp steuern Ablauf, Figuren und Eingaben. AndroidManifest.xml setzt die Version.
- Quest/room_animation.h, entry_pose.h, entry_text.py, entry_sound.h und room_sound.h steuern Bewegung, Hinweise und Ton. cup_locations.inc und die Bereichslisten entstehen aus dem Weltexport.
- Spielwelt/feast.py, world.py, treasury.py, bedroom.py, kitchen.py, residents.py, hearth.py und paintings.py ergänzen die gemeinsame Welt.
- Quest/route_test.cpp sowie Windows/game.cpp, spiel.py, build.cmd, feast_test.cpp, phase03_test.py und phase05_test.py ergänzen Simulation und Prüfungen.
- Zimmer/plaene.py, Einzelpläne, Storybook, Klangkonzept, Umsetzung, Quest/README und beide Agentendateien dokumentieren den Stand.

## 5 · Klang

Linas Zeichen besteht aus zwei Schlägen und einem längeren Kratzen. Konrads Feder verstummt beim Weggehen. Zählen, Tanzplatten, Rohr, Hund und Wasser haben eigene Geräusche. Dialoge bleiben Texteinblendungen. Keine neue Musik oder Sprachausgabe. Die fünf Stereoaufnahmen [Klopfen](Windows/Phase05/Klopfen.wav), [Konrad](Windows/Phase05/Konrad.wav), [Tanz](Windows/Phase05/Tanz.wav), [Rohr](Windows/Phase05/Rohr.wav) und [Wasser](Windows/Phase05/Wasser.wav) enthalten Signal ohne digitale Übersteuerung. Die Hörprüfung in VR bleibt offen.

## 6 · Tests

Der [Buildlauf](Windows/Phase05/Build.txt) prüft 24 Aufnahmen am Boden mit echten Szenenkollisionen. Finn und Oskar greifen links und rechts an drei Stellen vor und nach Emmas Durchgang. Die längere Eingabesimulation prüft erst Oskar rechts, dann Finn links bis zur erneuten Ablenkung und zum Wiedersehen im Hof.

Der C++-Test setzt die Figuren an begehbare Stellen und führt die Aktionen bis zum Zylinder aus. Er prüft Speichern und Laden, den fehlenden Fuß, einen Fehltritt, die drei Gefäße und erneute Zurufe. Der Windows-Test prüft die sieben Einstiege, Y beim Vorhang, die Tanzfolge zu Fuß, das Protokoll, Siegel und Wasser. Die Torzimmerbilder verwenden vorgegebene Kamerapositionen.

## 7 · Build und Gerät

30.12.2026 · Quest/Burg-am-Graben.apk 0.24, Versionscode 24, Signatur v3 geprüft. SHA-256 `67058D8D2A1725C0AADFC28256872525C253E7C7381927002B1EA3EDD6540BE6`. Der anschließende Windows-Abgleich von Welt, Texturen, Shadern und gemeinsamen Quellen war erfolgreich (9c434b36b8f7). 0.24 wurde am 30.12.2026 auf die Quest 2 übertragen. Die installierte Prüfsumme stimmt überein. OpenXR meldete VISIBLE und FOCUSED.

## 8 · Grenzen der aktuellen Umsetzung

Die Prüfungen verbinden automatisierte Abläufe und einzelne Einstiege. Ein durchgehender VR-Durchlauf steht aus. Werkzeug am Aufzug, Brotfüllung und Wachs werden in einzelnen Griffschritten ausgeführt. Brutus bewegt sich vereinfacht zum Buch. Griffwinkel, Reichweite, Blickkontakt in unterschiedlichen Spielerhöhen sowie Ortung und Lautstärke auf der Quest sind offen.

## 9 · Persönlicher Test

Linken Stick 0,65 Sekunden drücken, loslassen, Seite vier mit dem Stick wählen und mit A bestätigen. Die sieben neuen Einstiege entsprechen unter Windows Strg+F1 bis Strg+F7.

1. **Brotprüfung und Apfeldieb.** Im Torzimmer von der Tür zum Regal und zurück gehen. Auf Kopf, Schultern und Apfelhand achten. Draußen mit beiden Männern am Stab greifen. Am Baum leicht aufwärts zielen, erneut greifen, den Ast abwarten und zugreifen.
2. **Speiseaufzug.** Messer nehmen und Schublade schließen. Am Gemüseregal auf Linas Zeichen achten. Die Kordel vom Ballsaalvorhang bei T1 anbringen.
3. **21. Gast.** Im regulären Ablauf Becher aus der Lesestube sowie Brett und Brötchen aus der Bäckerei zum Kaminende der Festtafel bringen. Vom Kaminzimmer aus Konrad rufen. Am freien Sekretär schreiben. Am Aufzug Stempel holen, Kohle aus der Schmiede nehmen. Laib kneten, stempeln, backen, abkühlen lassen und am Tisch füllen. Über den Aufzug senden und die Schwalbe abholen.
4. **Weiße Fahne.** Laken aus dem Gästezimmer am Fenster anbringen. Hinter dem Bettvorhang rufen. Mit Y wechseln und während Adelheids Kontrollgang im Ankleidezimmer den Fuß lösen. Stickerei an Hockern und Spiegel vergleichen.
5. **Tanz.** Zum beschädigten Kamin schauen. Mitte aktivieren, links, zweimal vor, rechts. Am mittleren hofseitigen Porträt die Einladung nehmen.
6. **Hörrohr.** Auf dem Absatz von T1 hören, umstellen und diktieren. Prüfen, ob Brutus den Weg zur Schatzkammer freigibt. Im dritten Fach von unten Prankenfuß und Schwalbe auf den langen Regalen sowie den Axtpokal auf dem kurzen Regal suchen.
7. **Siegel.** Auf der Außenwandseite vom Kamin aus das fünfte Gedeck prüfen. Siegel einsetzen und die drei Pokale auf den Plätzen in der Mitte abstellen.
8. **Wasserprobe.** Mit dem Krug aus dem Gästezimmer alle drei füllen. Kurz warten, Axtpokal prüfen, am Waschbecken leeren und den Verschluss am Kamin erwärmen. Zylinder entnehmen.

## 10 · Nächster Abschnitt

Nach der persönlichen Prüfung und ausdrücklicher Freigabe folgt Phase 06 mit dem Tauchgang im Brunnen.
