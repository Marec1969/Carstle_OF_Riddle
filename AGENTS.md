# Castle of Riddles · Verbindliche Konstruktionsgrundlage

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

Mortimer fand den verletzten Außerirdischen vor der Burg und schmuggelte ihn auf dem Karren hinein. Sein Klarwein vernebelt Adelheid und Konrad die Erinnerung. Die Hinweise gehören zu Rätsel 5 bis 7. Das Geständnis im Pokal lässt sich im Inventar erneut lesen. [Prüfstand](Storycheck.md).

R5-UG unter der Bäckerei ist das Elektroniklabor mit Brunnenschlüssel. R7-UG unter dem Stall heißt OP. Im OP trägt Lina ein dünnes, blickdichtes Patientenhemd statt ihrer Burgkleidung. Sie liegt mit zwei Gurten und angeschlossenem Kopfbügel auf der gepolsterten Liege und atmet. Gesicht und Kopf bleiben erhalten. Die Zöpfe liegen hinter den Ohren im Polster und halten das Gesicht frei. Im OP gelten die auf Nutzerwunsch feineren Konturen an Schultern, Armen, Unterschenkeln und Füßen. Die übrigen Figuren bleiben unverändert. Der Weg von T4 zum Kontrollraum bleibt frei. Windows prüft Labor und OP mit Umschalt+5 und Umschalt+7. Die Befreiung und die neuen Kelleraufgaben im Storybook bleiben für spätere Phasen offen. Keine Freigabe für Phase 07. Gerätetest offen.

## Oberste verbindliche Vorgabe · Ausschließlich für Meta Quest 2 entwickeln

**Die native Meta Quest 2 ist die einzige Zielplattform für das Spiel. Diese Vorgabe ist zwingend und gilt für jeden Arbeitsschritt.** Windows ist ausschließlich ein Debug- und Anzeigewerkzeug für den Quest-2-Stand. Jede Änderung an Grafik, Geometrie, Materialien, Beleuchtung, Figuren, Räumen, Animationen, Kollisionen, Inventar, Aufgaben und Spielmechanik entsteht zuerst für die Quest 2. Gemeinsame Quellen sind Bestandteil des nativen Quest-Builds.

- Windows übernimmt die vom Quest-Build erzeugten Spieldaten unmittelbar und unverändert. Kein eigener Weltexport, keine abweichenden Assets, keine Windows-exklusive Spiellogik und keine Nachentwicklung für Quest im Anschluss.
- Erlaubte Unterschiede sind ausschließlich die technische Desktop-Ausgabe, die Simulation der Quest-Eingaben, Debug-Einstiege und Diagnoseanzeigen. Keine Änderungen an Quest-Shadern, Renderverfahren oder Controllerverhalten für Windows.
- Bei jeder Änderung zuerst den nativen Quest-Build erstellen. Prüfe den vollständigen Inhalt der Weltdatei in der APK gegen die Windows-Vorschau sowie die Verwendung gemeinsamer Spielquellen. Bei Abweichungen die Vorschau stoppen und die Ursache beheben. Eine reine Prüfung von Shadern, Texturen oder Figuren reicht nicht aus.
- Ohne angeschlossene Brille bleibt die Quest 2 das Entwicklungsziel. Einen fehlenden Gerätetest ausdrücklich benennen. Eine erfolgreiche Windows-Prüfung ersetzt keinen Gerätetest.


Lies zu Beginn jeder Projektarbeit diese Datei und für alle Arbeiten an Grafik, VR, Laufzeit oder Spielmechanik zusätzlich [Quest/AGENTS.md](Quest/AGENTS.md). Beide Dateien gehören zum Projekt. Bei einem Wechsel der Engine oder des Projektordners die Vorgaben mitnehmen und die Verweise aktualisieren.

**Freier Figurenwechsel ab 0.20.** Y am linken Controller wechselt jederzeit zwischen Oskar, Finn und Emma, auch mitten in einer Aufgabe. Alle drei können grundsätzlich jede Aufgabe übernehmen. Nur ausdrücklich vom Nutzer benannte Kraftaufgaben dürfen bestimmte Figuren voraussetzen. Am Fallgatter stemmen Finn und Oskar gemeinsam die Querstrebe hoch, während Emma hindurchkriecht. Inventar und Rätselstand beim Wechsel erhalten.

## Verbindlicher Phasenablauf und Bestandsschutz · 30.12.2026

Vor Projektarbeit beide Agentendateien, [Storybook](Storybook.md), [Klangkonzept](Klangkonzept.md) und [Umsetzung](Umsetzung.md) vollständig lesen. Innerhalb der beauftragten Phase eigenständig arbeiten. Jede nächste Phase erfordert die ausdrückliche Freigabe des Nutzers.

Die geprüfte 3D-Welt einschließlich Raumgeometrie, Figuren, Kleidung, Tiere, Ausstattung, Materialien, Licht, Proportionen, Animationen und Interaktionen ist verbindlich. Vorhandenes wiederverwenden, vor neuen Modellen Bestand prüfen, keine Detailreduktion. Gestalterische Änderungen an freigegebenen Modellen und grundlegende Architektur- oder Engineänderungen vorher abstimmen.

**Stand 0.32** – Quest 2 aktualisiert, Prüfsumme und VR-Start bestätigt. Schlüssel am Ring greifen, Drehung des Handgelenks mitführen. R2 per Schlosskontakt oder aus der Nähe mit Griff bzw. Abzug öffnen. Persönliche Prüfung offen.

**Seit 0.31** – Äpfel im Obstgarten einschließlich Fallobst, Hand und Inventar mit rund 7–9 cm Durchmesser. Fruchtgröße und Greiftoleranz getrennt behandeln. In 0.32 auf der Quest enthalten.

**Inventar ab 0.30** – Alle tragbaren Gegenstände mit X oder B durchblättern und per Griff auswählen. Quest/inventory.py enthält stabile Kennungen, Quest/bag.h leitet die Verfügbarkeit aus dem bestehenden Spielstand ab. Neue Funde mit Auswahl, Einsatz, Verbrauch und Speicherstand testen. 0.30 installiert und mit VR-Fokus gestartet. Persönliche Prüfung des geladenen Stands offen.

**Fenster ab 0.29** – Klare Sicht in die Spielwelt auf beiden Seiten erhalten. Bei Änderungen an Räumen und Fassaden die Öffnungen aus den Plandaten durch alle Wandschichten führen. Das Fenster vor der Bremse bleibt offen. Durchsicht mit `python Windows/windows_test.py` und `python Windows/glass_views.py` prüfen. In 0.30 auf der Quest 2 enthalten.

**Rätsel 3 ab 0.28** – Fallobst ist eine gleichwertige Alternative zum Pflücken. Bei Änderungen am Baum die Greifziele aus den tatsächlichen Fruchtpositionen erzeugen. Beide Wege bis zur Übergabe und Ablenkung testen. Zusätzlich `python Windows/phase03_test.py --bilder --ton --fallobst` ausführen. Version 0.28 auf der Quest 2 installiert. Prüfsumme und VR-Start bestätigt. Persönliche Prüfung offen.

**Storybook-Abgleich ab 0.27** – Für jedes Rätsel nacheinander Bewegungen, beteiligte Figuren, Gegenstände, Geräusche, Originaltexte und Auslöser aus dem Storybook prüfen. Die Lösbarkeit allein genügt nicht für die Abnahme. [Prüfprotokoll](Storycheck.md) mit offenen Bewegungen fortführen. Nach dem Quest- und Windows-Abgleich zusätzlich `python Windows/story_test.py` und `python Windows/debug26_test.py --bilder` vom Projektstamm aus ausführen. 0.27 wurde auf der Quest 2 geprüft und durch 0.28 ersetzt. Persönliche Prüfung offen.

[Phase 01](Phase01.md) technisch geprüft. Gatterfall nach Emmas Durchgang und Windensicherung getrennt testen. Nach Quest-Build, Windows-Build und Abgleich den Test `python Windows/phase01_test.py --bilder` vom Projektstamm aus ausführen. Debug-Rechte und reguläre Rätselstände getrennt ausweisen. Die persönliche Prüfung von 0.20 ergab vier Beanstandungen. Nach deren technischer Korrektur ist Phase 02 bedingt freigegeben und in 0.21 eingebaut. Standuhr ausschließlich mit Stunden- und Minutenzeiger, getrennt stellbar. Lautstärken unabhängig vom Prüfpunkt speichern. Details in Phase02.md im Projektstamm. Phase 03 wurde freigegeben und ist in 0.22 technisch getestet. Nach dem Abgleich zusätzlich `python Windows/phase03_test.py --bilder --ton` ausführen. Die reguläre Route muss auch nach Fehlwurf und verpasster Ablenkung funktionieren. Phase 04 ist freigegeben. Installiert ist 0.32. Die Rückmeldungen zum Torzimmer sind in 0.23 nachgearbeitet. Nach dem Build zusätzlich `python Windows/phase04_test.py --bilder --ton` ausführen. In R1 müssen Deckel auch bei durchsuchten Dosen wieder mittig schließen und Möbelbeine innerhalb der Platten enden. Siehe Phase04.md im Projektstamm. Keine automatische Übertragung auf die Quest. Phase 05 ist freigegeben und in 0.24 lokal umgesetzt. Nach dem Abgleich zusätzlich `python Windows/phase05_test.py --bilder --ton` ausführen. In R1 Blickkontakt und Apfelhand im Sitzen prüfen. Für beide Männer beide Hände entlang des ganzen Pflückers testen. Testweg in Phase05.md im Projektstamm. 0.24 wurde auf der Quest 2 installiert und gestartet. Phase 06 ist freigegeben und in 0.25 lokal umgesetzt. Siehe Phase06.md im Projektstamm. Nach dem Abgleich zusätzlich `python Windows/phase06_test.py --bilder --ton` ausführen. Beim Wechsel mit Y bleiben Tauch-, Pump- und Führungsaufgabe erhalten. Eine Unterbrechung im Schacht muss zum sicheren Aufstieg führen. VR-Prüfung von 0.25 offen. Phase 07 benötigt eine eigene Freigabe. In 0.26 öffnet A das Debug-Menü und bestätigt die Auswahl. Keine Textwiederholung auf A. Das Menü erscheint beim App-Start. Drei manuelle Speicherplätze und Neustart ohne Löschen, alter Prüfpunkt auf Platz 1. Für den Pflückertest „Pflücker · Finn“ und „Pflücker · Oskar“ verwenden. „Apfeldieb“ beginnt nach der Übergabe. Gerätetest für 0.26 offen.

## Verbindlicher Materialkontrast in allen Räumen und im Hof

**Verbindlich für alle Bestandsräume, neuen Räume und den Hof.** Vier getrennte Materialfarben verwenden. Kühles, unregelmäßiges Bruchsteinmauerwerk, helle honigfarbene Fenstergewände und rötliche Sandsteingewände an Türen müssen auch im Schatten unterscheidbar bleiben. Besonders der Boden braucht eine eigenständige Farbe, Körnung und Fugenzeichnung passend zur Raumnutzung. Kein Wandmaterial für Bodenplatten. Innerhalb jeder Steinart dezente natürliche Unterschiede, ruhige Fernwirkung und plausible Abnutzung vorsehen. Bei jeder Änderung im Türdurchblick, aus dem Raum und in Bodennähe prüfen.

- Die Hofpflasterung besteht aus kleinen, annähernd quadratischen, dunklen Granit-Katzenköpfen mit abgenutzten Kanten und zurückliegenden Fugen. Keine großformatigen Wandsteine als Hofboden.
- Türen und Fenster erhalten farblich getrennte, warme Sandsteingewände. Laibungen, Stürze und Fensterbänke müssen vor dem kühleren Mauerwerk erkennbar bleiben. Türblätter, Rahmenholz und Beschläge bleiben eigenständige Materialien.
- Für jeden Raum einen zur Nutzung passenden Boden in den Raumdaten festlegen. Holzart, Verlegemuster, Terrakotta, Naturstein und deren Helligkeit gezielt variieren. Möbel, Stoffe, Metall und Lichtpunkte müssen sich auch im Schatten von Wand und Boden abheben. Keine pauschale Aufhellung oder Übersättigung.
- Bei jeder Raumänderung und rückwirkend bei Bestandsräumen die Gesamtansicht, die Übergänge und die Nahwirkung prüfen. Gleiche Quest-Materialien und Geometrie in der Windows-Anzeige verwenden.


## Verbindlicher Abgleich von Plan und Spiel

Änderungen in beiden Richtungen im selben Arbeitsschritt umsetzen. Wer einen Grundriss oder Zimmerplan ändert, übernimmt die Änderung auch in die Spielwelt. Wer im Spiel Räume, Maße, Türen, Fenster, Möbel, Behälter oder Fundorte ändert, führt die passenden Pläne nach. Das gilt auch für Entfernungen und Verschiebungen. Bei Änderungen an Rätseln oder Zugängen auch das Storybook abgleichen. Der Plan dokumentiert den Ausgangszustand, nicht jeden laufenden Spielzug.

Für die 21 Räume die Raumkennungen und Maße in `Konstruktionspläne/Zimmer/raeume.json` pflegen. Direkte Änderungen an SVGs vor einer Neugenerierung in die Quelle übertragen. Einzelpläne und Übersicht mit `plaene.py` erneuern. Betroffene Geschosspläne samt Detailansichten und PNGs ebenfalls aktualisieren. Geometrie, Kollisionen und Interaktionen anpassen, dann Pläne und Spielansichten vergleichen. Die Windows-Vorschau nutzt die gemeinsame Spielwelt. Quest-Renderer, Shader und Controller bleiben bei PC-Arbeiten unangetastet. Noch nicht spielbare Teile und ausstehende Quest-Prüfungen im Projektstand benennen.

## Windows und Quest strikt trennen

Die PC-Anzeige darf keine Quest-Dateien erzeugen oder zurückschreiben. Der Build erfolgt vom Projektstamm mit `python Quest/build.py`. Erst nach erfolgreichem signiertem Quest-Build folgt `Windows/build.cmd`. Die Vorschau liest ihre Assets aus `Quest/Burg-am-Graben.apk` und verwendet die C++-Quellen der Quest direkt. `Windows/verify.py` prüft die komplette Weltdatei, die Assets und den Quellstand. Keine PC-spezifischen Szenen, Materialdaten, Mechaniken oder Ersatzmodelle. Bei fehlender Übereinstimmung den Quest-Build aktualisieren. Kein automatischer Geräte-Upload.

## Zusammenarbeit

Setze besprochene Aufgaben eigenständig um. Führe die nötigen Projektänderungen, Builds und Tests einschließlich der Prüfung auf der angeschlossenen Quest direkt durch. Berichte über Ergebnisse und offene Punkte. Kläre grundlegende Richtungswechsel wie einen Enginewechsel weiterhin gemeinsam.

## Ziel und Umfang

Entwickle ein eigenständiges, atmosphärisches 3D-Rätseladventure in der Ich-Perspektive. Es läuft nativ auf der Meta Quest 2, ohne PC oder Netzwerk. Der Spieler erlebt Burg Falkenstein aus den Augen der übernommenen Figur und benutzt seine Hände zum Untersuchen, Greifen und Kombinieren. Im Mittelpunkt stehen die Rettung Linas, statische Rätsel, Schlüssel und kombinierbare Gegenstände.

**Beschlossene Richtung:** Den gesamten bestehenden Prototyp einschließlich Außenwelt, Figuren, Händen, Einstiegsszene und Zugbrückenrätsel gestalterisch und technisch überarbeiten. Wende denselben Maßstab auf alle späteren Räume, Gegenstände und Figuren an. Erhalte die spielbaren Abläufe und den vereinbarten Maßstab bei der Überarbeitung.

*The House of Da Vinci VR* von Blue Brain Games ist die Qualitätsreferenz für Atmosphäre, Materialien, Licht, räumliche Tiefe und gut lesbare mechanische Rätsel. Entwickle eigene Figuren, Architektur, Szenen und Mechaniken. Ziel ist eine historisch glaubwürdige, realistische und leicht stilisierte Welt. Menschen, Hände, Gebäude, Vegetation und Horizont müssen dieselbe Lichtstimmung, Farbgebung und Detailwirkung haben.

## Freigegebene Figuren

Der Nutzer hat in Version 0.15 Gesichter und Proportionen ausdrücklich freigegeben. Gesichter, Köpfe, Haare, Körper, Körperproportionen und Kleidung einschließlich Ärmeln und Manschetten unverändert lassen. Das gilt auch bei Änderungen an gemeinsamen Modellen, Materialien und Animationen. Die freigegebene Form hat Vorrang vor früheren allgemeinen Überarbeitungszielen. Neben den Händen wurde auf ausdrücklichen Wunsch nur Oskars Kopf in 0.19 neu gestaltet. Seine Beurteilung in der Brille steht aus.

## Aktuelle Konzeptphase

**Visuelle Qualität vor maximaler Bildrate.** Bevorzuge bei der Grafikabstimmung überzeugende Gesichter, natürliche Bewegung, hochwertige Oberflächen und ein ruhiges, scharfes Bild. Gelegentliche Einbrüche der Bildrate sind akzeptabel. Prüfe den Eindruck in der Brille und halte anhaltendes Ruckeln und Flimmern als Fehler fest.

**Grafik und Detailreichtum haben Vorrang.** Gestalte jeden Raum, jede Figur, jedes Tier und jeden Gegenstand mit möglichst vielen glaubwürdigen, aus der Spielperspektive erkennbaren Details. Arbeite auch Rückseiten, Kanten, Verbindungen, Oberflächen und Gebrauchsspuren aus. Prüfe Nahaufnahmen und mehrere Blickwinkel im Spiel. Erhalte ein ruhiges, scharfes Bild ohne Kantenflimmern. Optimiere zuerst verdeckte und unsichtbare Geometrie. Gelegentliche Einbußen bei der Bildrate sind zugunsten der sichtbaren Qualität akzeptabel.

**Materialkontrast in Innenräumen.** Prüfe bei jedem Raum und bei Überarbeitungen auch die bereits eingerichteten Nachbarräume. Gegenstände sollen sich durch natürliche Eigenfarben, Helligkeit, Maserung, Glanz und Gebrauchsspuren deutlich vom Stein abheben. Variiere Holzarten, Stoffe, Metall, Keramik und Vorräte passend zur Raumfunktion. Das Mauerwerk bleibt ein ruhiger Hintergrund. Vermeide gleichförmige Grautöne, auffällige Rätselmarkierungen und künstliche Übersättigung. Vergleiche Spielbilder vom Eingang und aus der Nähe.

**Spuren des täglichen Lebens und Kerzenlicht.** Prüfe neue und bereits eingerichtete Räume aus der Nähe und vom Eingang. Platziere Kerzen mit passenden Haltern, Tropfschalen, Dochten und Wachsresten an glaubwürdigen Arbeitsstellen und Wänden. Halte Flammen von brennbaren Vorräten fern. Nutze im Stall eine geschützte, unbeleuchtete Laterne. Ergänze zur Nutzung passende Alltagsgegenstände, loses Heu und Stroh, Mehlstaub auf Backflächen, Staub an Rändern und feine Spinnweben in ungestörten Ecken. Halte Laufwege, Griffe, Sichtachsen und bewegliche Teile frei. Vermeide gleichförmig verteilten Schmutz und flimmernde Kleinteile. Dokumentiere die Ausstattung in den Raumdaten und die Lichtstellen im Zimmerplan.

**Rätsel dezent in die Welt einbauen.** Gegenstände und Beschläge haben einen glaubwürdigen Alltagszweck. Form, Gebrauchsspuren und mechanische Reaktion lassen die Lösung entdecken. Keine goldenen Zielringe, Leuchtmarkierungen, automatischen Lösungstexte oder Siegesmeldungen. Der Widerhaken des Obstpflückers dient zum Herunterziehen von Ästen und passt mit etwas Geschick in die kleinen Eisenösen der Zugbrücke.

**Die Spielmechanik hat Vorrang.** Prüfe am Weg vom Start über den Apfelbaum bis zum Tor, ob der Spieler sich gut orientieren, Gegenstände handhaben und das Zugbrückenrätsel lösen kann. Prüfe dabei, ob Grafik, Hände und Figuren zusammenpassen und ob Finn und Emma glaubwürdig gehen, stehen bleiben und beim Ziehen mithelfen. Inventar und Fortbewegung gehören bereits in diese Phase.

*The House of Da Vinci VR* dient auch als Bedienvorbild. Übernimm für Burg Falkenstein das Prinzip, Gegenstände an einer Hand durchzuschalten, mit der anderen zu greifen und mit beiden Händen zu untersuchen oder zu kombinieren. Erprobe markierte Teleportziele und schrittweises Drehen. Vergleiche die Teleportation mit dem vorhandenen freien Gehen auf derselben Strecke. Die endgültige Wahl der Bewegungsart bleibt bis zum Praxistest offen. Die [Quest-Prüfkriterien](Quest/AGENTS.md#spielmechanik-in-der-konzeptphase) konkretisieren die Übernahme.

## Reihenfolge der gestalterischen Überarbeitung

1. **Testbereich bauen.** Die torseitige Fassade mit Rundbogen, Fallgatter, Zugbrücke, Ufer und einem Stück Zufahrt exemplarisch ausarbeiten. Bestehende Maße und die Bedienbarkeit des Rätsels berücksichtigen.
2. **Licht und Atmosphäre abstimmen.** Spätnachmittag, warme tief stehende Sonne, lange Schatten, kühlere Schattenbereiche, leichter Dunst am Graben, einzelne beleuchtete Fenster und Fackeln am Eingang.
3. **Finn als vollständige 3D-Figur entwickeln.** Die bisherigen Bilder als Vorlage für Gesicht, Kleidung, Silhouette und Farben nutzen. Finn muss aus allen Richtungen glaubwürdig aussehen.
4. **Finn beleben.** Zuerst Atmung, Blinzeln, Gewichtsverlagerung, Blickkontakt, Kopfbewegungen und Sprechen. Danach Fortbewegung und glaubwürdige Handkontakte beim gemeinsamen Ziehen ausarbeiten.
5. **Gemeinsam auf Quest 2 prüfen.** Testbereich, Finn, Hände und Interaktion zusammen nativ testen. Technische Messwerte und den visuellen Eindruck des Nutzers getrennt festhalten. Vor der Übertragung den Qualitätsstand mit ihm abstimmen.
6. **Auf das gesamte Spiel übertragen.** Emma, Oskar, weitere Figuren, restliche Burg, Gelände, Einstieg und erstes Rätsel auf den abgestimmten Stand bringen. Diesen Standard für Innenräume, OP und weitere Aufgaben fortführen.

Die gestalterischen Schritte begleiten die Erprobung der Spielmechanik. Nutze dafür zunächst den bestehenden Testbereich und das erste Rätsel. Weitere Spielinhalte folgen später.

## Projektgedächtnis

- [Storybook.md](Storybook.md) enthält Figuren, Handlung, Perspektive und Rätsel. Der spätere Beschluss für bewegliche 3D-Figuren präzisiert die frühe Beschreibung „weitgehend statisch“. Verwende ruhige, natürliche Bewegungen.
- [2D-Pläne](2D-Pläne/) und [Konstruktionspläne](Konstruktionspläne/) bestimmen Abmessungen, Raumfunktionen und Lageplan A01. Der aktuelle Spielzustand ergibt sich aus dem Storybook, etwa der anfangs hochgeklappten Zugbrücke.
- [Quest/README.md](Quest/README.md) beschreibt den bisherigen Build und die Bedienung. Die Browsermodelle sind Entwurfsstände. Die native Quest-Fassung ist der Maßstab für die Beurteilung.
- Halte nach abgeschlossenen Arbeitsschritten den Stand unten knapp aktuell. Übernimm bestätigte dauerhafte Entscheidungen in die zuständige Agentendatei. Kennzeichne offene Vorschläge und noch ausstehende Gerätetests.

- Erdgeschoss EG 04 hat sechs Hoftüren und einen über die gesamte Breite offenen Stall R7 gemäß [Grundriss](2D-Pläne/Burggrundriss-04-0-Erdgeschoss.svg). R4 (Speisekammer) behält beide Hoffenster und ist nur von innen zugänglich. Die Windows-Szene zeigt an R4 zwei Hoffenster und keine Tür.

## Stand beim letzten Abschluss

[21 Zimmerpläne](Konstruktionspläne/Zimmer/index.html) mit Möbel- und Fundortebenen. Torzimmer und Zugbrückenraum sind auf Windows begehbar. F öffnet Türen und Dosen und bedient Hebel. J und K heben und senken unabhängig links das Fallgatter und rechts die Zugbrücke. Testeinstieg 9. Die [Burgküche R3](Konstruktionspläne/Zimmer/R3.md) öffnet mit Taste 0. Kamin ohne Schornstein, großer Kessel, Zutatenregale, Tisch mit zwei bedienbaren Schubladen und Innenzugang zu R4. Zutaten und Werkzeuge sind Ausstattung. Die [Speisekammer R4](Konstruktionspläne/Zimmer/R4.md) ist unter Windows über R3 oder mit F2 erreichbar. Sechs Deckenhaken und vier Regale sind eingerichtet. Die Vorräte sind noch nicht greifbar.

[Bäckerei R5](Konstruktionspläne/Zimmer/R5.md) unter Windows über die Hoftür oder F3 betreten. F bedient Knettisch und Steinofen. Der Debug-Prüfpunkt enthält die Backphase. Die Turmtür führt zum Absatz von T3. Die [Waffenkammer R6](Konstruktionspläne/Zimmer/R6.md) ist durch den offenen Seitengang von R5, über ihre Hoftür oder per F4 erreichbar. Drei Rüstungen und acht Waffenständer sind fest aufgestellt. Quest-Gerätetest steht aus.

[Stall R7](Konstruktionspläne/Zimmer/R7.md) mit F6 vom Hof aus prüfen. Die beiden Pferde heben und senken unabhängig voneinander den Kopf, schauen leicht zur Seite, kauen mit Pausen und schlagen gelegentlich mit dem Schweif. Der Trog bleibt fest. Der seitliche Zugang zur Schmiede R8 bleibt vorerst geschlossen. R1 bis R7 wurden unter Windows auf Materialkontrast, Kerzenhalter und Gebrauchsspuren geprüft. Die Lichtstellen stehen in den Raumdaten und Zimmerplänen. Quest-Gerätetest steht aus.

Die [Windows-Fassung](Windows/README.md) startet im Innenhof mit Gewölbe und überdachtem Brunnen. F1 wechselt den Maus-Stick, die Leiste unter dem Bild zeigt die Belegung. Eimer und Kurbel sind statisch. Die signierte Quest-APK enthält den Hof und R1 bis R7. Der Gerätetest steht aus.

Version 0.20 bringt den freien Y-Wechsel und den freien Ablageplatz rechts vom Apfelbaum. [Quest-Ansichten](Quest/Messungen/Wechsel20.png). Der persönliche Test steht aus. Version 0.19 enthält [Oskars neuen Kopf](Quest/Figuren/Oskar19.png). Der Vergleich mit 0.18 bestätigt unveränderte Geometrie außerhalb seines Kopfes. Die Entwicklungsfassung läuft mit [Debug-Menü](Quest/README.md#debug-modus-ab-018). Linken Stick kurz drücken setzt den Prüfpunkt, halten öffnet die Startauswahl. Der Punkt übersteht Updates. Keine Veröffentlichung und kein reguläres Spielstandsystem vorgesehen. Debug-Funktionen bei einem späteren Release entfernen. Der Stab prüft feste Szenenflächen und blockiert die Stickbewegung in Hindernisse. Die Grifftaste der gewünschten Hand wechselt die Hand direkt oder holt den Stab aus dem Inventar. 32 simulierte Einhakversuche mit Szenengeometrie bestanden. Persönlicher Test steht aus. Neue [Handmodelle und Griffe](Quest/Messungen/Haende16.png) sind noch in der Brille zu beurteilen. Vergleich der übrigen Figuren mit 0.15 bestanden. Beim Tragen stoppt der Pflücker an den Körpern der Begleiter. Finn und Emma ziehen bis zur deutlich abgesenkten Brücke mit. [Quest-Aufnahmen der Zugbewegung](Quest/Messungen/Zug15.png). Am Fallgatter kann der Spieler Emma übernehmen. Finn und Oskar heben gemeinsam das Fallgatter, Emma kriecht in den Innenhof. Finns Nasenprofil wurde neu modelliert und Emmas Kopf um vier Prozent vergrößert. Die [Nahansichten](Quest/Figuren/Profil14.png) zeigen beide Seiten. Die übrigen Gesichter und Proportionen sind freigegeben. Finn und Emma haben kürzere Hälse, vorne offene Schulterumhänge und flache Ausschnitte. Emmas Haar verschwindet im Nacken unter der Kapuze. Am Apfelbaum hängen die gleichen 30 Äpfel höher in der Krone. Der Pflücker hat nur einen geschmiedeten Haken. Einhaken mit gehaltenem Griff ist möglich. Oskars Hände nutzen die Zeigerichtung der Controller. Der Pflücker greift an vier kleinen Eisenösen, der Zugweg beträgt insgesamt etwa 48 cm. Finns Satz erscheint bis auf Weiteres nur als Text. A wiederholt die Einblendung. Beide Hände und alle Ösen sind simuliert geprüft. Persönlicher Eindruck von Handhaltung, Einhaken und Zug in der Brille steht aus. Emma ist im Spiel, Lina als separates 3D-Modell vorbereitet. Einen Enginewechsel weiter gesondert besprechen.

## Schlafzimmer R1-1

Das Schlafzimmer liegt im ersten Obergeschoss auf +2,80 m. Im Quest-Debugmenü den linken Stick gedrückt halten, „Schlafzimmer“ auswählen und mit A bestätigen. In der Windows-Debuganzeige startet F7 denselben Prüfpunkt. Die Turmtür führt zum Absatz von T1. Der Durchgang nach R2-1 ist offen. Der polierte Spiegel hat keine Live-Spiegelung. Die Möbel sind statisch. Die Prüfung in der Brille steht aus.

## Ankleidezimmer R2-1

Im Quest-Debugmenü „Schlafzimmer“ wählen und durch den Seitengang rechts vom Bett gehen. F8 ruft in der Windows-Anzeige den Quest-Prüfpunkt für R2-1 direkt auf. Beide Räume liegen auf +2,80 m. Die Kleider, Anzüge und Hocker sind vorerst fest platziert. Der große Spiegel ist stilisiert und zeigt keine Live-Spiegelung. Ein Gerätetest steht aus.

## Lesestube R3-1

Der [Zimmerplan](Konstruktionspläne/Zimmer/R3-1.svg) und die Quest-Szene verwenden dieselben Möbelpositionen, Lichtpunkte und Bildstandorte. Der Prüfpunkt liegt auf Seite 2 des Quest-Debugmenüs, unter Windows auf F10. Die Ausstattung ist statisch. Der Zugang zur Bibliothek R4-1 ist offen. Die Prüfung auf der Quest 2 steht aus.

## Verbindliche Türen zu den Wendeltreppen

Jeder direkt an einen Wendeltreppenturm angrenzende Raum erhält auf seinem Geschoss eine eigene bedienbare Tür zum Treppenabsatz. Das gilt auch rückwirkend für Bestandsräume. T1 verbindet die Seiten von R1 und R8, T3 die von R4 und R5, einschließlich der darüberliegenden Räume und Säle. Auch die Speisekammer hat eine Turmtür. Ihr Hofzugang entfällt weiterhin. Ein offener Hofzugang ersetzt keine Turmtür.

Die Einträge T1 und T3 unter `passages` in `Konstruktionspläne/Zimmer/raeume.json` bestimmen die Lage. In Einzelplänen Türblatt, Öffnungsbogen und Ziel einzeichnen. In der Quest-Spielwelt eine lichte Breite von 0,90 m, freie Anlaufwege und einen freien Schwenkbereich im Turm vorsehen. Kollision, Bedienung und Prüfpunkt nach Änderungen an Raum oder Einrichtung prüfen. Windows übernimmt alles aus dem Quest-Build.

Ausgebaut und bedienbar sind die Türen in R1, R4, R5, R1-1, R4-1, R5-1, R8-1, R1-2/R2-2, R3-2/R4-2, R5-2/R6-2, R8-2 und R8. Die schmalen Doppelflügel öffnen zur Turmwand.

Die beiden Türflügel von T1 zum Torzimmer R1 öffnen auch durch den Spieler hindurch vollständig. Die geschlossene Tür sperrt den Durchgang weiterhin. T1 endet im Erdgeschoss mit einem geschlossenen Schieferboden bis zur Mittelsäule. Es gibt dort keinen Abgang. T1 und T3 sind vom Erdgeschoss bis ins zweite Obergeschoss durchgehend begehbar. Im Geländerdurchlass auf den flachen Antritt gehen. Mit Blick zur Mittelsäule führen die Stufen rechts hinauf und links hinunter. Pro Geschoss eine volle Runde mit 16 Stufen und 2,80 m Höhenunterschied gehen. Auf dem Zwischenabsatz kann man aussteigen oder weiterlaufen. Gehen, Anhalten und Umkehren müssen jederzeit möglich sein. Die Blickrichtung bleibt frei. Die Grifftaste (Windows F) öffnet nur die Tür. Der Debug-Prüfpunkt speichert auch die Position auf der Treppe.

## Innenhof und Gebrauchsspuren

Die vier Hofseiten tragen zusammen 16 Laternenaufhängungen, vier davon mit Laternen, dazu geschmiedete Lastanker und zwei Handwinden mit Auslegern und Seilrollen. Stroh liegt vor allem am Stall, Steinchen und Erde liegen an Wandfüßen, am Tor und rund um den Brunnen. Beim weiteren Ausbau lokale Gebrauchsspuren mit festem Zufallsstartwert setzen. Türen und Wege bleiben frei. Die Winden sind feste Kulisse mit Kollision. Prüfung auf der Quest 2 steht aus.

## Bibliothek R4-1

Der [Zimmerplan](Konstruktionspläne/Zimmer/R4-1.svg) enthält drei Bücherregale und drei Wandleuchter. Die Raummitte bleibt frei. Die Bücher sind statisch. Über den Durchgang erreicht man R3-1, über die Turmtür den Absatz T3. Debugmenü Seite 2, Windows F11. Die Prüfung in der Brille steht aus.

## Kaminzimmer R5-1

Der [Zimmerplan](Konstruktionspläne/Zimmer/R5-1.svg) enthält den offenen Kamin, zwei Samtsessel, den begehbaren Wollteppich, drei Wandteppiche und zwei Kerzen. Die Tür zu T3 ist bedienbar. Der Durchgang nach R6-1 ist offen. Debugmenü Seite 2, Windows F12. Die Prüfung in der Brille steht aus.

Bibliothek und Kaminzimmer sind über den gemeinsamen Treppenabsatz von T3 verbunden. Zum Öffnen vom Absatz aus außerhalb des Schwenkbereichs stehen und die Tür anvisieren.

## Stand Materialüberarbeitung

Der Bodenbelag der eingerichteten Räume ist in `Konstruktionspläne/Zimmer/raeume.json` unter `floorFinish` festgelegt. `Spielwelt/floors.py` setzt Format, Verlegerichtung, Fugen und Material um. Die Turmtüren sind zweiflügelig. Nach Änderungen den Weg vom Hof durch die Turmtüren und den Geschosswechsel auf beiden Seiten von T3 sowie in T1 erneut testen. Die Sichtprüfung in der Brille steht aus.

## Arbeitszimmer R6-1

Der [Zimmerplan](Konstruktionspläne/Zimmer/R6-1.svg) enthält den Sekretär, einen Ledersessel und die Anrichte mit Whisky, zwei Gläsern, Aschenbecher und Zigarren. Der Durchgang zu R5-1 ist offen. Die Gegenstände sind fest platziert. Debugmenü Seite 2, Windows P. Gerätetest steht aus.

## Waffenkammer R7-1 · Prunkwaffen

[R7-1](Konstruktionspläne/Zimmer/R7-1.svg) dient ausschließlich der Ausstellung von Schmuckwaffen. Die beiden polierten Rüstungen, zwei Schwertvitrinen und vier Gemälde gehören zu diesem Raum. Der Kronleuchter hängt über dem Mittelgang. Gebrauchswaffen bleiben in R6. Debugmenü „Prunkwaffen“, Windows U. Der Zugang zu R8-1 ist offen. Der Test in der Brille steht aus.

## Gästezimmer R8-1

Der [Zimmerplan](Konstruktionspläne/Zimmer/R8-1.svg) enthält Doppelbett, Waschplatz und Schrank. Die frische Wäsche wechselt zwischen Schrank und unterer Waschtischablage. Der Prüfpunkt speichert den Ablageort. Der Durchgang zur Ausstellung R7-1 und die Turmtür T1 sind begehbar. Debugmenü Seite 2, Windows G. Gerätetest steht aus.

## Ballsaal R1-2 und R2-2

Der [Saalplan](Konstruktionspläne/Zimmer/R1-2-R2-2.svg) und die Quest-Welt bilden einen offenen Raum auf +5,60 m. Die marmorne Tanzfläche zwischen den Kaminen und der Hofwand bleibt frei. T1 ist bis zum Ballsaal begehbar. Debugmenü Seite 2, Windows H. Gerätetest steht aus.

## Rittersaal R3-2 und R4-2

Der [Saalplan](Konstruktionspläne/Zimmer/R3-2-R4-2.svg) enthält die acht Meter lange Tafel, 20 Holzstühle, Gedecke, fünf Leuchter und den offenen Kamin. Beide Längsgänge und die Stirnseiten frei halten. T3 führt von der Bibliothek in den Rittersaal. Debugmenü Seite 2, Windows N. Gerätetest steht aus.

## Burgkapelle R5-2 und R6-2

Die [Kapelle](Konstruktionspläne/Zimmer/R5-2-R6-2.svg) bleibt schlicht und funktional. Mittelgang, Zugang zur Kanzel und Tür zum gemeinsamen Absatz mit dem Rittersaal frei halten. Die Orgel ist ein stilles Modell. Debugmenü Seite 2, Windows L. Gerätetest steht aus.

## Schatzkammer R7-2

Die [Schatzkammer](Konstruktionspläne/Zimmer/R7-2.svg) enthält zwei offene Goldtruhen, drei Regale und die frei umgehbare Kronenvitrine. Münzen und Krone sind statisch. R8-2 verbindet T1 mit der Schatzkammer. Die früher geplanten Reliquien, Geheimfächer und Schlösser bleiben offen. Debugmenü Seite 3, Windows M. Gerätetest steht aus.

## Alchemistenkammer R8-2

Der [Zimmerplan](Konstruktionspläne/Zimmer/R8-2.svg) enthält die offene Feuerstelle mit Kessel, die Arbeitsbank und zwei Apothekerregale. Den Mittelgang zwischen T1 und R7-2 frei halten. Das Feuer ist animiert. Geräte und Gefäße sind statisch. Frühere Ideen für Waagen, Destillierkolben, Kräuter und Rezeptbücher bleiben offen. Debugmenü Seite 3, Windows I. Gerätetest steht aus.

## Schmiede R8

**Stall R7 und Schmiede R8 bleiben über die gesamte Hofbreite von jeweils 5,20 m offen.** In den Raumdaten gilt `openCourt: true`, `door: null`, `court: []`. Keine Hofmauer, Tür, Fenster oder unsichtbare Kollision vor den beiden Räumen. [Schmiedeplan](Konstruktionspläne/Zimmer/R8.svg) und Spielwelt gemeinsam pflegen. Die seitliche Tür zum Treppenturm T1 ist bedienbar. Die Verbindung zum Stall bleibt geschlossen. Debugmenü Seite 3, Windows O. Gerätetest steht aus.

## Lichte Raumtiefe aller 21 Räume

Die Raumtiefe beträgt 4,00 m zwischen den lokalen Wandflächen bei 6,00 und 10,00 m. Außen- und Hofmauer sind je 20 cm stark. Außenkante, Hof, Tür- und Fensterachsen, Treppen, Trennwände und Möbelstandorte bleiben unverändert. Stall und Schmiede bleiben hofseitig offen. Für die Einrichtung gilt weiterhin die feste Bezugslinie bei 9,80 m. Die y-Werte der Möbel, Fundorte und Leuchten in `raeume.json` beginnen 20 cm vor der neuen Außenwandinnenseite. Bei Planänderungen diese Bezugslinie und den Abstand zur Wand auseinanderhalten.

## Turm T2

Im Erdgeschoss aus R2 erreichbar. Auf +2,80 m verbinden zwei schmale Schiebetüren und ein Steg Lesestube und Ankleidezimmer. Auf +5,60 m verbindet ein offener Steg Rittersaal und Ballsaal. Beide 0,90 m breiten Wege bleiben auf ihrer Ebene. Details in T2-Stege.svg. Der Durchgang vor der Brückenwinde bleibt offen. Der Turm hat weder Wendeltreppe noch Zwischenböden. Den Blick vom Boden durch die offene Luke in die Dachkammer freihalten. Maße aus `R2.shaft` in `raeume.json`, Zeichnung in `Konstruktionspläne/Zimmer/T2.svg`. Der Weg zur Dachkammer bleibt dem Wunderbohnenrätsel vorbehalten. Die beiden Stege sind im Quest-Build umgesetzt, der Gerätetest steht aus.

## Kellergeschoss · Entwicklungsstand

Vier Kellerräume und der noch leere T4 sind über die Quest-Debugpunkte auf Seite 3 prüfbar. Die Startpunkte geben die nötigen Zugangsrechte vor. Die Rätsel um die Schlüssel, den Türcode und Linas Befreiung sind noch nicht spielbar. [Bedienung](Quest/README.md) und [Einzelpläne](2D-Pläne/Keller-Raumplaene.pdf). Gerätetest steht aus.

## Standuhr · Arbeitszimmer R6-1

Spielzeit, Pendel, Uhrtür, Zeiger, Aufzug und zwölf Glockenschläge laufen über StudyClock. Der zwölfte Schlag setzt ghostHour. Der Debugpunkt Arbeitszimmer enthält den Aufziehschlüssel. Die reguläre Beschaffung des Schlüssels, Konrads Reaktion und Theobalds Rundgang stehen noch aus. Quest-Gerätetest offen.

## Burgbewohner · Grafikstand

Spielwelt/residents.py erzeugt die sechs Modelle für die Quest-Welt. Torwärter im Sessel in R1, Adelheid im Ballsaal, Konrad am Sekretär, Mortimer in R8-2, Theobald über dem Schlüssel in T2 und der Pilot im Kontrollraum. Der Ballsaal ist eine Prüfposition. Quest/room_animation.h animiert die Bewohner und Lina mit ruhiger Atmung, Gewichtsverlagerung und begrenzter Blickfolge. Theobald schwebt. Bei allen Figuren Lebenszeichen auch in Ruhe erhalten. Windows übernimmt dieselbe Logik und die Geometrie aus der Quest-APK. Prüfung über python Windows/bewohner_test.py --preview. Stehende Bewohner gehen in ihren Räumen mit wechselndem Standbein, Wendeschritten und Pausen. Quest/resident_walk.h steuert Adelheid im Ballsaal und Mortimer in R8-2. Lina bleibt auf der Liege. Test über python Windows/gehen_test.py --preview. Raumübergreifende Kontrollgänge, Auslöser und Rätselreaktionen stehen aus. Auf Nutzerwunsch wurde Linas Haut abgestimmt und ihr Kleid mit blaugrünen Falten, gemustertem Oberteil und besticktem Saum versehen. Die Freigabe der Überarbeitung durch den Nutzer ist offen.

Nach dem Quest-Build und dem Abgleich über Windows/build.cmd erzeugt python Windows/figurenansicht.py N die im Storybook verlinkten Rundumansichten aus der APK. N läuft von 0 bis 6 in der oben genannten Reihenfolge, Lina zuletzt. Die 24 Drehansichten und fünf Zusatzansichten verwenden die Quest-Geometrie und die Spielshader. Die freigestellten Modelle blenden vorhandenes Mobiliar aus. Gerätetest mit Speicher- und Laufzeitmessung offen.
