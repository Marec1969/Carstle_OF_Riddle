# Quest 2 · Gestaltung und technische Umsetzung

## Stand 0.38 · Schmiede R8

Der Ambossfuß liegt auf der 82 cm breiten Holzunterlage mit zwei Eisenreifen und vier Fußklammern. Zangen und Hämmer hängen in einzelnen Haltern an der Stallwand. Über den Wagenrädern hängen drei Ketten mit ineinandergreifenden Gliedern. Das Eisengewicht steht vom Hof aus links vorne unter den Werkzeugen. Fundort, Greifziel und Kollision aus den R8-Raumdaten übernehmen. Die Turmtür bleibt frei. Nach dem APK-Abgleich `python Windows/schmiede_test.py` ausführen. Gerätetest offen.

## Stand 0.37 · Apfelpflücker

Vom Hakenursprung bis zum Stielende sind es 5,05 m. Die Hand sitzt beim Aufnehmen 55 cm vor dem Ende mittig auf der Wicklung. Beim Einhaken näher an den Graben treten. Maße zentral in `Quest/picker.py`, Ausgabe für die gemeinsame Spiellogik über `Quest/layout.h`. Nach APK-Abgleich `python Windows/pfluecker_test.py` ausführen. Gerätetest offen.

## Stand 0.36 · Seitliche Stallpforte R7

Vorderwand und dreigeteilter Trog sind fest montiert. Das braune Pferd mit Blesse steht rechts an der Seitenpforte, das dunklere links. Die erloschene Laterne sitzt auf dem linken Eckpfosten. Der Flügel öffnet zum Heu hin, der Weg am Stroh vorbei führt in den Hof. Im Prüfpunkt „Apfeldieb“ am seitlichen Riegel zweimal greifen und mit dem Apfel zurücktreten. Auch beim Anspannen für den Brunnen den Seitenausgang verwenden. Nach APK-Abgleich `python Windows/stalltor_test.py` ausführen. Gerätetest offen.

## Stand 0.35 · Torwärter

Beim Aufstehen streckt der Torwärter die Beine und nimmt die Hand vom Mund. Die Tunika fällt von den Oberschenkeln, der Gürtelriemen hängt nach unten. Die Polster bleiben am Sessel. Beim Gehen die Seitenansichten, den Bodenkontakt und die Rückkehr zum Sitzplatz mit `python Windows/torwart_test.py` prüfen. Quest-2-Gerätetest offen.

## Stand 0.34 · Brückenwinde in R2

Die Brückenwinde steht quer zum offenen Fenster. Ihr kurzer Bremshebel mit Holzgriff sitzt unmittelbar am Zahnrad. Keine Verlängerung zur Fensterbank. Der Stein muss beide Fensterkanten passieren und den Griff treffen. Lage und Maße des Griffs stammen aus den Raumdaten. Nach dem vollständigen APK-Abgleich mit `python Windows/bremse_test.py` Fehlwurf, Treffer und Ansichten prüfen. Gerätetest offen.

## Stand 0.33 · OP und Elektroniklabor

R5-UG unter der Bäckerei ist das Elektroniklabor mit Brunnenschlüssel. R7-UG unter dem Stall heißt OP. Im OP trägt Lina ein dünnes, blickdichtes Patientenhemd statt ihrer Burgkleidung. Sie liegt mit zwei Gurten und angeschlossenem Kopfbügel auf der gepolsterten Liege und atmet. Gesicht und Kopf bleiben erhalten. Die Zöpfe liegen hinter den Ohren im Polster und halten das Gesicht frei. Im OP gelten die auf Nutzerwunsch feineren Konturen an Schultern, Armen, Unterschenkeln und Füßen. Die übrigen Figuren bleiben unverändert. Der Weg von T4 zum Kontrollraum bleibt frei. Windows prüft Labor und OP mit Umschalt+5 und Umschalt+7. Die Befreiung und die neuen Kelleraufgaben im Storybook bleiben für spätere Phasen offen. Keine Freigabe für Phase 07. Gerätetest offen.

## Oberste verbindliche Vorgabe · Ausschließlich für Meta Quest 2 entwickeln

**Die native Meta Quest 2 ist die einzige Zielplattform für das Spiel. Diese Vorgabe ist zwingend und gilt für jeden Arbeitsschritt.** Windows ist ausschließlich ein Debug- und Anzeigewerkzeug für den Quest-2-Stand. Jede Änderung an Grafik, Geometrie, Materialien, Beleuchtung, Figuren, Räumen, Animationen, Kollisionen, Inventar, Aufgaben und Spielmechanik entsteht zuerst für die Quest 2. Gemeinsame Quellen sind Bestandteil des nativen Quest-Builds.

- Windows übernimmt die vom Quest-Build erzeugten Spieldaten unmittelbar und unverändert. Kein eigener Weltexport, keine abweichenden Assets, keine Windows-exklusive Spiellogik und keine Nachentwicklung für Quest im Anschluss.
- Erlaubte Unterschiede sind ausschließlich die technische Desktop-Ausgabe, die Simulation der Quest-Eingaben, Debug-Einstiege und Diagnoseanzeigen. Keine Änderungen an Quest-Shadern, Renderverfahren oder Controllerverhalten für Windows.
- Bei jeder Änderung zuerst den nativen Quest-Build erstellen. Prüfe den vollständigen Inhalt der Weltdatei in der APK gegen die Windows-Vorschau sowie die Verwendung gemeinsamer Spielquellen. Bei Abweichungen die Vorschau stoppen und die Ursache beheben. Eine reine Prüfung von Shadern, Texturen oder Figuren reicht nicht aus.
- Ohne angeschlossene Brille bleibt die Quest 2 das Entwicklungsziel. Einen fehlenden Gerätetest ausdrücklich benennen. Eine erfolgreiche Windows-Prüfung ersetzt keinen Gerätetest.


Diese Vorgaben ergänzen die [zentrale Konstruktionsgrundlage](../AGENTS.md). Setze die vereinbarten Arbeiten eigenständig um und prüfe sie möglichst direkt auf der Quest 2.

**Freier Figurenwechsel ab 0.20.** Y am linken Controller wechselt jederzeit zwischen Oskar, Finn und Emma, auch mitten in einer Aufgabe. Alle drei können grundsätzlich jede Aufgabe übernehmen. Nur ausdrücklich vom Nutzer benannte Kraftaufgaben dürfen bestimmte Figuren voraussetzen. Am Fallgatter stemmen Finn und Oskar gemeinsam die Querstrebe hoch, während Emma hindurchkriecht. Inventar und Rätselstand beim Wechsel erhalten.

## Verbindlicher Phasenablauf und Bestandsschutz · 30.12.2026

Vor Projektarbeit beide Agentendateien, [Storybook](../Storybook.md), [Klangkonzept](../Klangkonzept.md) und [Umsetzung](../Umsetzung.md) vollständig lesen. Innerhalb der beauftragten Phase eigenständig arbeiten. Jede nächste Phase erfordert die ausdrückliche Freigabe des Nutzers.

Die geprüfte 3D-Welt einschließlich Raumgeometrie, Figuren, Kleidung, Tiere, Ausstattung, Materialien, Licht, Proportionen, Animationen und Interaktionen ist verbindlich. Vorhandenes wiederverwenden, vor neuen Modellen Bestand prüfen, keine Detailreduktion. Gestalterische Änderungen an freigegebenen Modellen und grundlegende Architektur- oder Engineänderungen vorher abstimmen.

**Stand 0.32** – Quest 2 aktualisiert, Prüfsumme und VR-Start bestätigt. Schlüssel am Ring greifen, Drehung des Handgelenks mitführen. R2 per Schlosskontakt oder aus der Nähe mit Griff bzw. Abzug öffnen. Persönliche Prüfung offen.

**Seit 0.31** – Äpfel im Obstgarten einschließlich Fallobst, Hand und Inventar mit rund 7–9 cm Durchmesser. Fruchtgröße und Greiftoleranz getrennt behandeln. In 0.32 auf der Quest enthalten.

**Inventar ab 0.30** – Alle tragbaren Gegenstände mit X oder B durchblättern und per Griff auswählen. Quest/inventory.py enthält stabile Kennungen, Quest/bag.h leitet die Verfügbarkeit aus dem bestehenden Spielstand ab. Neue Funde mit Auswahl, Einsatz, Verbrauch und Speicherstand testen. 0.30 installiert und mit VR-Fokus gestartet. Persönliche Prüfung des geladenen Stands offen.

**Fenster ab 0.29** – Klare Sicht in die Spielwelt auf beiden Seiten erhalten. Bei Änderungen an Räumen und Fassaden die Öffnungen aus den Plandaten durch alle Wandschichten führen. Das Fenster vor der Bremse bleibt offen. Durchsicht mit `python Windows/windows_test.py` und `python Windows/glass_views.py` prüfen. In 0.30 auf der Quest 2 enthalten.

**Rätsel 3 ab 0.28** – Fallobst ist eine gleichwertige Alternative zum Pflücken. Bei Änderungen am Baum die Greifziele aus den tatsächlichen Fruchtpositionen erzeugen. Beide Wege bis zur Übergabe und Ablenkung testen. Zusätzlich `python Windows/phase03_test.py --bilder --ton --fallobst` ausführen. Version 0.28 auf der Quest 2 installiert. Prüfsumme und VR-Start bestätigt. Persönliche Prüfung offen.

**Storybook-Abgleich ab 0.27** – Für jedes Rätsel nacheinander Bewegungen, beteiligte Figuren, Gegenstände, Geräusche, Originaltexte und Auslöser aus dem Storybook prüfen. Die Lösbarkeit allein genügt nicht für die Abnahme. [Prüfprotokoll](../Storycheck.md) mit offenen Bewegungen fortführen. Nach dem Quest- und Windows-Abgleich zusätzlich `python Windows/story_test.py` und `python Windows/debug26_test.py --bilder` vom Projektstamm aus ausführen. 0.27 wurde auf der Quest 2 geprüft und durch 0.28 ersetzt. Persönliche Prüfung offen.

[Phase 01](../Phase01.md) technisch geprüft. Gatterfall nach Emmas Durchgang und Windensicherung getrennt testen. Nach Quest-Build, Windows-Build und Abgleich den Test `python Windows/phase01_test.py --bilder` vom Projektstamm aus ausführen. Debug-Rechte und reguläre Rätselstände getrennt ausweisen. Die persönliche Prüfung von 0.20 ergab vier Beanstandungen. Nach deren technischer Korrektur ist Phase 02 bedingt freigegeben und in 0.21 eingebaut. Standuhr ausschließlich mit Stunden- und Minutenzeiger, getrennt stellbar. Lautstärken unabhängig vom Prüfpunkt speichern. Details in Phase02.md im Projektstamm. Phase 03 wurde freigegeben und ist in 0.22 technisch getestet. Nach dem Abgleich zusätzlich `python Windows/phase03_test.py --bilder --ton` ausführen. Die reguläre Route muss auch nach Fehlwurf und verpasster Ablenkung funktionieren. Phase 04 ist freigegeben. Installiert ist 0.32. Die Rückmeldungen zum Torzimmer sind in 0.23 nachgearbeitet. Nach dem Build zusätzlich `python Windows/phase04_test.py --bilder --ton` ausführen. In R1 müssen Deckel auch bei durchsuchten Dosen wieder mittig schließen und Möbelbeine innerhalb der Platten enden. Siehe Phase04.md im Projektstamm. Keine automatische Übertragung auf die Quest. Phase 05 ist freigegeben und in 0.24 lokal umgesetzt. Nach dem Abgleich zusätzlich `python Windows/phase05_test.py --bilder --ton` ausführen. In R1 Blickkontakt und Apfelhand im Sitzen prüfen. Für beide Männer beide Hände entlang des ganzen Pflückers testen. Testweg in Phase05.md im Projektstamm. 0.24 wurde auf der Quest 2 installiert und gestartet. Phase 06 ist freigegeben und in 0.25 lokal umgesetzt. Siehe Phase06.md im Projektstamm. Nach dem Abgleich zusätzlich `python Windows/phase06_test.py --bilder --ton` ausführen. Beim Wechsel mit Y bleiben Tauch-, Pump- und Führungsaufgabe erhalten. Eine Unterbrechung im Schacht muss zum sicheren Aufstieg führen. VR-Prüfung von 0.25 offen. Phase 07 benötigt eine eigene Freigabe. In 0.26 öffnet A das Debug-Menü und bestätigt die Auswahl. Keine Textwiederholung auf A. Das Menü erscheint beim App-Start. Drei manuelle Speicherplätze und Neustart ohne Löschen, alter Prüfpunkt auf Platz 1. Für den Pflückertest „Pflücker · Finn“ und „Pflücker · Oskar“ verwenden. „Apfeldieb“ beginnt nach der Übergabe. Gerätetest für 0.26 offen.

## Verbindlicher Abgleich von Plan und Spiel

Änderungen in beiden Richtungen im selben Arbeitsschritt umsetzen. Wer einen Grundriss oder Zimmerplan ändert, übernimmt die Änderung auch in die Spielwelt. Wer im Spiel Räume, Maße, Türen, Fenster, Möbel, Behälter oder Fundorte ändert, führt die passenden Pläne nach. Das gilt auch für Entfernungen und Verschiebungen. Bei Änderungen an Rätseln oder Zugängen auch das Storybook abgleichen. Der Plan dokumentiert den Ausgangszustand, nicht jeden laufenden Spielzug.

Für die 21 Räume die Raumkennungen und Maße in `Konstruktionspläne/Zimmer/raeume.json` pflegen. Direkte Änderungen an SVGs vor einer Neugenerierung in die Quelle übertragen. Einzelpläne und Übersicht mit `plaene.py` erneuern. Betroffene Geschosspläne samt Detailansichten und PNGs ebenfalls aktualisieren. Geometrie, Kollisionen und Interaktionen anpassen, dann Pläne und Spielansichten vergleichen. Die Windows-Vorschau nutzt die gemeinsame Spielwelt. Quest-Renderer, Shader und Controller bleiben bei PC-Arbeiten unangetastet. Noch nicht spielbare Teile und ausstehende Quest-Prüfungen im Projektstand benennen.

## Windows und Quest strikt trennen

Die PC-Anzeige darf keine Quest-Dateien erzeugen oder zurückschreiben. Der Build erfolgt vom Projektstamm mit `python Quest/build.py`. Erst nach erfolgreichem signiertem Quest-Build folgt `Windows/build.cmd`. Die Vorschau liest ihre Assets aus `Quest/Burg-am-Graben.apk` und verwendet die C++-Quellen der Quest direkt. `Windows/verify.py` prüft die komplette Weltdatei, die Assets und den Quellstand. Keine PC-spezifischen Szenen, Materialdaten, Mechaniken oder Ersatzmodelle. Bei fehlender Übereinstimmung den Quest-Build aktualisieren. Kein automatischer Geräte-Upload.

## Debug-Modus während der Entwicklung

Der normale Entwicklungsbuild enthält drei manuelle Speicherplätze und feste Einstiege mit passender Ausrüstung. Bei Aktualisierungen per `adb install -r` Paketname, Signaturschlüssel und App-Daten erhalten. Kein automatisches Überschreiben des manuellen Punkts. Neue Abschnitte mit prüfbaren Einstiegen ergänzen und bei neuen Items das versionierte Prüfpunktformat fortführen. Für einen späteren Release sämtliche Debug-Einstiege, UI, Dateioperationen und Controllerbelegungen ausschließen. [Bedienung](README.md#debug-modus-ab-018).

## Spielmechanik in der Konzeptphase

Bedienvorbild ist *The House of Da Vinci VR*. Die [Beschreibung der Inventarsteuerung](https://gbatemp.net/review/the-house-of-da-vinci-vr.2621/), das [Entwicklerinterview zum beidhändigen Bedienen](https://dialognews.ca/2024/12/03/virtualrealities-the-house-of-da-vinci-vr/) und der [Praxistest zur Fortbewegung](https://www.uploadvr.com/the-house-of-da-vinci-vr-review/) bilden die Grundlage. Die folgenden Punkte sind Prüfziele für Burg Falkenstein. Version 0.6 bietet freies Gehen, 30°-Drehschritte und versuchsweise markierte Teleportziele sowie ein Inventar für den Pflücker. Mehrere Gegenstände und Kombinationen stehen noch aus. Vorrang haben die Bewegungen der Begleiter und die Bedienbarkeit des Rätsels.

- **Verdeckte Rätsel.** In Stereo prüfen, ob Beschläge wie natürliche Bauteile wirken. Keine farbliche Hervorhebung der Lösung, kein automatisches Zielen, keine vorwegnehmenden Einblendungen. Der Asthaken des Pflückers muss an einer kleinen Öse auf den genieteten Laschen greifen. Ein Fehlversuch daneben bleibt ohne Wirkung. Bei Kontakt mit Stein, Holz, Gelände oder Figuren die Stickbewegung in das Hindernis stoppen und den Rückweg freihalten. Direkten Handwechsel und Entnahme per seitlicher Grifftaste beider Hände prüfen. Die Brücke soll sichtbar auf den Zug reagieren. Kurze Teilzüge und Umgreifen müssen möglich sein.
- **Inventar.** Einen Gegenstand aufnehmen, verstauen und nach einem Ortswechsel wiederfinden. Per Taste die Gegenstände an einer Hand durchschalten, mit der anderen herausnehmen, drehen, untersuchen, kombinieren und einsetzen. Beide Handverteilungen prüfen. Beim Loslassen, Umgreifen und Abbrechen dürfen Gegenstände weder verloren gehen noch doppelt erscheinen.
- **Fortbewegung als Oskar.** Mit dem Stick ein erreichbares Ziel markieren und dorthin teleportieren. Schrittweises Drehen beibehalten. Freies Gehen und Teleportation auf dem Weg zum Apfelbaum und zurück zur Brücke vergleichen. Im Sitzen und Stehen prüfen, ob der Pflücker erreichbar ist und der Spieler am Ufer passend zum Einhaken und Ziehen steht. Keine Bewegungsart darf den gesperrten Graben oder das geschlossene Fallgatter umgehen.
- **Bewegung der Begleiter.** Beobachte, wie die beiden jeweils anderen Figuren zum Stab gehen, sich ausrichten, gemeinsam ziehen und anschließend den Weg freigeben. Prüfe Kollisionen des gesamten Pflückers einschließlich Haken und hinterem Ende mit beiden Figuren auch bei schnellen Schwenks. Die Begleiter behalten den Griff, bis die Brücke deutlich abgesenkt ist. Prüfe Fußkontakt am Hang, Schrittlänge, Blickrichtung und Handkontakt. Achte beim Vorbeigehen auf Größenverhältnisse, Beleuchtung und darauf, dass die Figuren den Blick auf die Beschläge frei lassen.

## Maßstab und Gestaltung

- Arbeite in Metern und prüfe die Wirkung aus Augenhöhe in Stereo. Beurteile Oberflächen aus normaler Entfernung und direkt vor den Augen. Prüfe auch seitliche Kopfbewegungen, Umrisse und Perspektivwechsel.
- Gestalte Mauerwerk mit unterschiedlichen Steinformaten, Fugen, Alterung, Feuchtigkeit am Sockel und begrenzter Wiederholung. Modelliere tiefe Fensterlaibungen, Rahmen, Gitter, Gewölbe, Dachkanten, Firste und Anschlüsse dort, wo sie Silhouette oder Tiefe beeinflussen.
- Gib Holz, Stein, Eisen, Stoff und Leder unterscheidbare Oberflächen. Nutze Texturen für feine Strukturen und Materialvariation. Modellierte Kanten und Beschläge sollen beim Näherkommen räumlich wirken. An Griffen, Scharnieren und beweglichen Teilen darf die Abnutzung ihre Funktion verraten.
- Forme natürliche Hangübergänge, Ufer, Felsen und abwechslungsreiche Vegetation. Halte den Nahbereich räumlich und die Ferne farblich abgestimmt. Verwende einheitliches Licht und Dunst bis zum Horizont. Führe die Wasseroberfläche mit dezenten Wellen, passenden Reflexionen und glaubwürdigen Uferkontakten aus.
- Berechne die indirekte Beleuchtung und statische Schatten der festen Architektur vorab, etwa mit Lightmaps. Plane bewegliche Brücke, Figuren und Gegenstände separat ein. Prüfe Kontakt- und Bewegungsschatten, Glanzlichter und Lichtwechsel. Vermeide fest eingebrannte Schatten beweglicher Objekte. Nutze dynamische Effekte gezielt nach Messung auf dem Gerät.

## Figuren und Hände

**Verbindliche Freigabe ab 0.15.** Gesichter, Kopfform, Haare, Körper, Proportionen und Kleidung beibehalten. Bei Handarbeiten nur Handgelenke 4 und 10 sowie die Spielerhände bearbeiten. Den restlichen Figurenbestand einschließlich Ärmel und Manschetten gegen den freigegebenen Stand prüfen. Ausnahme in 0.19 auf Nutzerwunsch war nur Oskars Kopf. Den neuen Stand bis zur persönlichen Beurteilung beibehalten.

- Ersetze die zur Kamera gedrehten Reliefbilder und abrupt wechselnden Posen durch rundum modellierte Figuren mit animierbarem Skelett. Nutze die bestehenden Figurenbilder als visuelle Referenz. Stimme Proportionen, Stoffe, Haare, Haut und Beleuchtung mit der Umgebung ab.
- Beginne mit Finn. Entwickle wiederverwendbare Bewegungen für ruhigen Stand, Atmung, Blinzeln, Blickkontakt, Kopfbewegung, Gewichtswechsel, Sprechen, Gehen, Laufen, Greifen und Ziehen. Stimme Mundbewegungen auf den gesprochenen Text ab.
- Vergleiche bei beiden Touch-Controllern die sichtbare Hand mit der eigenen Haltung in Ruhe, beim Drehen und am Werkzeug. Finger locker krümmen und beim Greifen an den Gegenstand anpassen. Gib Oskar anatomisch plausible, bewegliche Hände oder Handschuhe. Prüfe linke und rechte Hand, die Fingerstellung beim Greifen sowie den Kontakt zum Stab. Beim gemeinsamen Ziehen sollen die Hände aller drei Freunde am Stab bleiben und die Füße auf dem Boden stehen.

## Leistungsbudget

Die sichtbare Qualität hat bei der Grafikabstimmung Vorrang. 72 Bilder pro Sekunde auf der Quest 2 und rund 13,9 ms pro Bild dienen als Richtwerte. Akzeptiere gelegentliche Unterschreitungen der Zielbildrate zugunsten besserer Gesichter, Materialien und Bildruhe. Prüfe wiederholte Aussetzer und den Sehkomfort weiterhin in der Brille. Nutze folgende Entfernungen als Ausgangswerte für Detailstufen und passe Übergänge anhand von Gerätetests an.

**Grafik und Detailreichtum haben Vorrang.** Gestalte jeden Raum, jede Figur, jedes Tier und jeden Gegenstand mit möglichst vielen glaubwürdigen, aus der Spielperspektive erkennbaren Details. Arbeite auch Rückseiten, Kanten, Verbindungen, Oberflächen und Gebrauchsspuren aus. Prüfe Nahaufnahmen und mehrere Blickwinkel im Spiel. Erhalte ein ruhiges, scharfes Bild ohne Kantenflimmern. Optimiere zuerst verdeckte und unsichtbare Geometrie. Gelegentliche Einbußen bei der Bildrate sind zugunsten der sichtbaren Qualität akzeptabel.

**Materialkontrast in Innenräumen.** Prüfe bei jedem Raum und bei Überarbeitungen auch die bereits eingerichteten Nachbarräume. Gegenstände sollen sich durch natürliche Eigenfarben, Helligkeit, Maserung, Glanz und Gebrauchsspuren deutlich vom Stein abheben. Variiere Holzarten, Stoffe, Metall, Keramik und Vorräte passend zur Raumfunktion. Das Mauerwerk bleibt ein ruhiger Hintergrund. Vermeide gleichförmige Grautöne, auffällige Rätselmarkierungen und künstliche Übersättigung. Vergleiche Spielbilder vom Eingang und aus der Nähe.

**Spuren des täglichen Lebens und Kerzenlicht.** Prüfe neue und bereits eingerichtete Räume aus der Nähe und vom Eingang. Platziere Kerzen mit passenden Haltern, Tropfschalen, Dochten und Wachsresten an glaubwürdigen Arbeitsstellen und Wänden. Halte Flammen von brennbaren Vorräten fern. Nutze im Stall eine geschützte, unbeleuchtete Laterne. Ergänze zur Nutzung passende Alltagsgegenstände, loses Heu und Stroh, Mehlstaub auf Backflächen, Staub an Rändern und feine Spinnweben in ungestörten Ecken. Halte Laufwege, Griffe, Sichtachsen und bewegliche Teile frei. Vermeide gleichförmig verteilten Schmutz und flimmernde Kleinteile. Dokumentiere die Ausstattung in den Raumdaten und die Lichtstellen im Zimmerplan.

| Entfernung | Schwerpunkt |
|---|---|
| 0–3 m | Höchste Detailstufe für Gesichter, Hände, Schlüssel, Werkzeuge und Rätsel |
| 3–10 m | Hohe Detailstufe für Figuren, Möbel, Türen und Mauerwerk |
| 10–30 m | Mittlere Detailstufe für Gebäude, Bäume und Gelände |
| Über 30 m | Vereinfachte Wälder, Hügel und Silhouetten |

Vermeide sichtbare Sprünge zwischen Detailstufen. Blende verdeckte Räume und Objekte aus, bündele wiederholte Geometrie und begrenze aufwendige transparente Flächen. Prüfe zuerst, was tatsächlich Rechenzeit kostet. Schütze die Lesbarkeit der Rätsel und die Schärfe naher Gegenstände. Spacewarp ist eine zu bewertende Option. Bei Verwendung echte Anwendungsbilder und ergänzte Bilder getrennt ausweisen.

## Prüfung der überarbeiteten Fassung

Bildruhe ist ein eigenes Prüfkriterium. In 0.6 meldete der Nutzer flimmernde Kanten und Übergänge in der gesamten Landschaft. Prüfe bei ruhigem Kopf und bei langsamer seitlicher Bewegung besonders Zinnen und Dachkanten, Fenster, Gitter, Seile, Gras, Blätter und den Übergang zwischen Ufer und Wasser. Halte den persönlichen Eindruck von Schärfe und Flimmern getrennt von den Messwerten der Bildausgabe fest.

1. Teste den Start als Oskar vor Finn und Emma, Finns Satz „Kommt, lasst uns Lina retten.“, als reine Texteinblendung und das Spielmenü per A-Taste. Bis zur erneuten Entscheidung bleibt die Sprachausgabe aus.
2. Kontrolliere den Blick vom Weg zur Burg, den Blick zurück in die Landschaft, das seitliche Vorbeigehen an Finn, den Rundweg und Nahansichten an Tor und Brücke. Achte auf schwebende Gegenstände, Durchdringungen und wechselnde Schatten.
3. Prüfe das erste Rätsel mit beiden Händen. Die Brücke beginnt oben. Pflücker unter dem Apfelbaum aufnehmen, einhaken, loslassen, neu greifen, gemeinsam ziehen und erst nach vollständiger Absenkung überqueren. Y vor und nach dem Aufnehmen, beim Teilzug, während des Absenkens, unter dem Tor und im Hof prüfen. Den Pflücker auf der freien Wiese rechts vom Baum mit beiden Händen testen. Das Fallgatter hebt sich erst, wenn Finn und Oskar beide greifen. Emma kann nur in Kriechhaltung passieren. Prüfe auch das Aufrichten im Torgang und die geschlossenen Hofgrenzen.
4. Vergleiche Bildrate, Bildzeiten, Auflösung und Aussetzer mit der Ausgangsfassung unter vergleichbaren Bedingungen. Prüfe auch den anspruchsvollsten Blickwinkel und längeren Betrieb. Dokumentiere Version, Messdauer und offene Punkte. Unterscheide Simulation, Bildschirmvorschau, native Messung und persönliche Sichtprüfung in der Brille.

## Materialkontrast und Treppentürme

Die Regeln zu Materialkontrast und Wendeltreppen in der übergeordneten AGENTS.md gelten für jedes Geschoss und alle Bestandsräume. Die Spielwelt erzeugt das Hofpflaster, Sandsteingewände und die Raumfußböden aus gemeinsamen Quellen. T1 und T3 sind vom Erdgeschoss bis ins zweite Obergeschoss durchgehend begehbar. Im Geländerdurchlass auf den flachen Antritt gehen. Mit Blick zur Mittelsäule führen die Stufen rechts hinauf und links hinunter. Pro Geschoss eine volle Runde mit 16 Stufen und 2,80 m Höhenunterschied gehen. Auf dem Zwischenabsatz kann man aussteigen oder weiterlaufen. Gehen, Anhalten und Umkehren müssen jederzeit möglich sein. Die Blickrichtung bleibt frei. Die Grifftaste (Windows F) öffnet nur die Tür. Der Debug-Prüfpunkt speichert auch die Position auf der Treppe. Die beiden Türflügel müssen im geöffneten Zustand die Laufwege auf dem Absatz freigeben. T1 und T3 in beiden Richtungen prüfen.

## Materialkontrast in der Quest-Szene

**Verbindlich für alle Bestandsräume, neuen Räume und den Hof.** Vier getrennte Materialfarben verwenden. Kühles, unregelmäßiges Bruchsteinmauerwerk, helle honigfarbene Fenstergewände und rötliche Sandsteingewände an Türen müssen auch im Schatten unterscheidbar bleiben. Besonders der Boden braucht eine eigenständige Farbe, Körnung und Fugenzeichnung passend zur Raumnutzung. Kein Wandmaterial für Bodenplatten. Innerhalb jeder Steinart dezente natürliche Unterschiede, ruhige Fernwirkung und plausible Abnutzung vorsehen. Bei jeder Änderung im Türdurchblick, aus dem Raum und in Bodennähe prüfen.

## Lichte Raumtiefe aller 21 Räume

Die Raumtiefe beträgt 4,00 m zwischen den lokalen Wandflächen bei 6,00 und 10,00 m. Außen- und Hofmauer sind je 20 cm stark. Außenkante, Hof, Tür- und Fensterachsen, Treppen, Trennwände und Möbelstandorte bleiben unverändert. Stall und Schmiede bleiben hofseitig offen. Für die Einrichtung gilt weiterhin die feste Bezugslinie bei 9,80 m. Die y-Werte der Möbel, Fundorte und Leuchten in `raeume.json` beginnen 20 cm vor der neuen Außenwandinnenseite. Bei Planänderungen diese Bezugslinie und den Abstand zur Wand auseinanderhalten.

## Turm T2

Im Erdgeschoss aus R2 erreichbar. Auf +2,80 m verbinden zwei schmale Schiebetüren und ein Steg Lesestube und Ankleidezimmer. Auf +5,60 m verbindet ein offener Steg Rittersaal und Ballsaal. Beide 0,90 m breiten Wege bleiben auf ihrer Ebene. Details in T2-Stege.svg. Der Durchgang vor der Brückenwinde bleibt offen. Der Turm hat weder Wendeltreppe noch Zwischenböden. Den Blick vom Boden durch die offene Luke in die Dachkammer freihalten. Maße aus `R2.shaft` in `raeume.json`, Zeichnung in `Konstruktionspläne/Zimmer/T2.svg`. Der Weg zur Dachkammer bleibt dem Wunderbohnenrätsel vorbehalten. Die beiden Stege sind im Quest-Build umgesetzt, der Gerätetest steht aus.

## Keller · R5 bis R8 im UG

Die Geometrie in Spielwelt/cellar.py, die Einzelpläne in Konstruktionspläne/Zimmer/keller.py und die Kollisionsflächen in BridgePuzzle::inCellar gemeinsam pflegen. Stahltüren aus dem Zugangsraum führen per Codeschloss zu T4 und per Schlüsselschloss zum Elektroniklabor. Den Schlüssel der Bodenluke in T2 davon getrennt halten. Die Technikräume unter Bäckerei, Stall und Schmiede sind vollständig modern. Dort ausschließlich künstliches Licht, makellos saubere Böden, glatte Verkleidungen und keinerlei historische Bauteile oder Alltagsspuren zeigen.

## Standuhr · Arbeitszimmer R6-1

Spielzeit, Pendel, Uhrtür, Zeiger, Aufzug und zwölf Glockenschläge laufen über StudyClock. Der zwölfte Schlag setzt ghostHour. Der Debugpunkt Arbeitszimmer enthält den Aufziehschlüssel. Die reguläre Beschaffung des Schlüssels, Konrads Reaktion und Theobalds Rundgang stehen noch aus. Quest-Gerätetest offen.

## Burgbewohner · Grafikstand

Spielwelt/residents.py erzeugt die sechs Modelle für die Quest-Welt. Torwärter im Sessel in R1, Adelheid im Ballsaal, Konrad am Sekretär, Mortimer in R8-2, Theobald über dem Schlüssel in T2 und der Pilot im Kontrollraum. Der Ballsaal ist eine Prüfposition. Quest/room_animation.h animiert die Bewohner und Lina mit ruhiger Atmung, Gewichtsverlagerung und begrenzter Blickfolge. Theobald schwebt. Bei allen Figuren Lebenszeichen auch in Ruhe erhalten. Windows übernimmt dieselbe Logik und die Geometrie aus der Quest-APK. Prüfung über python Windows/bewohner_test.py --preview. Stehende Bewohner gehen in ihren Räumen mit wechselndem Standbein, Wendeschritten und Pausen. Quest/resident_walk.h steuert Adelheid im Ballsaal und Mortimer in R8-2. Lina bleibt auf der Liege. Test über python Windows/gehen_test.py --preview. Raumübergreifende Kontrollgänge, Auslöser und Rätselreaktionen stehen aus. Auf Nutzerwunsch wurde Linas Haut abgestimmt und ihr Kleid mit blaugrünen Falten, gemustertem Oberteil und besticktem Saum versehen. Die Freigabe der Überarbeitung durch den Nutzer ist offen.

Nach dem Quest-Build und dem Abgleich über Windows/build.cmd erzeugt python Windows/figurenansicht.py N die im Storybook verlinkten Rundumansichten aus der APK. N läuft von 0 bis 6 in der oben genannten Reihenfolge, Lina zuletzt. Die 24 Drehansichten und fünf Zusatzansichten verwenden die Quest-Geometrie und die Spielshader. Die freigestellten Modelle blenden vorhandenes Mobiliar aus. Gerätetest mit Speicher- und Laufzeitmessung offen.
