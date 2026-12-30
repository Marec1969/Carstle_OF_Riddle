# Castle of Riddles · Umsetzung in 12 Phasen

**Einstieg für die nächste Arbeitssitzung**  
Die erste offene Phase auswählen. Ihre Aufgaben von oben nach unten bearbeiten. Bereits vorhandene Funktionen zuerst prüfen und nur die Lücken ergänzen. Am Ende jeder Sitzung unten den nächsten konkreten Schritt eintragen.

| Dokument | Wofür es maßgeblich ist |
|---|---|
| [Storybook](Storybook.md) | Handlung, Bewohner, Räume, Gegenstände und Abhängigkeiten aller 21 Pflichträtsel |
| [Klangkonzept](Klangkonzept.md) | Raumklang, Sprache, Rätselgeräusche, Musik und Hörtests |
| Umsetzung.md | Reihenfolge der Entwicklung, offene Aufgaben und Abnahme |

Die Phasen ordnen die Entwicklung. Im Spiel bleiben die Wege über Brunnen, Wunderbohne und Bauplan frei kombinierbar. Alle 21 Rätsel einschließlich 9a bleiben erforderlich.

## Fortschritt auf einen Blick

Die zwölf Kästchen hier markieren jeweils eine vollständig abgenommene Phase. Die einzelnen Arbeitsschritte stehen weiter unten.

- [ ] 01 · Vorhandenes Spiel und Ton prüfen
- [ ] 02 · Räumlichen Klang und Lautstärken einrichten
- [ ] 03 · Rätsel 1–4 · Vom Apfelbaum in den Hof
- [ ] 04 · Bewohner, Figurenwechsel und Rauswurf
- [ ] 05 · Rätsel 5–7 · Vom Brot zum Pokal
- [ ] 06 · Rätsel 8 · Tauchgang im Brunnen
- [ ] 07 · Rätsel 9 und 9a · Wunderbohne und Geisterstunde
- [ ] 08 · Rätsel 10–11 · Bauplan, Orgel und Falltür
- [ ] 09 · Rätsel 12–14 · Lina und die vier Schatten
- [ ] 10 · Rätsel 15–16 · Raketenturm und Elektroniklabor
- [ ] 11 · Rätsel 17–20 · Pilotensitz, Marskurs und Start
- [ ] 12 · Musik, Mischung und vollständiger Spieldurchlauf

## Was bei jeder Phase gilt

1. Vor dem Programmieren die Projektvorgaben in `AGENTS.md` und `Quest/AGENTS.md` sowie die zugehörigen Abschnitte beider Konzepte lesen. Bei geänderten Räumen Spielwelt und Pläne gemeinsam aktualisieren.
2. Zu jeder Handlung gleich die Figurenreaktion, Animation, Kollision, Geräuschquelle und einen sichtbaren oder fühlbaren Hinweis umsetzen. Die passende Zeile in Kapitel 5 des Klangkonzepts mitprüfen.
3. Musik schon beim Entwickeln der Szene einplanen. Den Auslöser, die Pause und das Ende festlegen. Erst die Verständlichkeit ohne Musik prüfen, dann mit Musik gegenhören.
4. Pro Rätsel Erfolg, Fehlversuch, erneuten Versuch, Figurenwechsel und Wiederaufnahme am Prüfpunkt testen. Kontrollieren, dass das nächste Schloss oder Hindernis ohne das nötige Ergebnis gesperrt bleibt.
5. Nach Spieländerungen vom Projektstamm aus zuerst `python Quest/build.py` ausführen. Nach erfolgreichem signiertem Build folgen `Windows/build.cmd` und `python Windows/verify.py`. Bei Abweichungen die Vorschau stoppen und die Ursache beheben.
6. Umsetzung und Geräteprüfung getrennt abhaken. Fehlende Quest-2-Tests im Protokoll festhalten. Solange eine Geräteprüfung offen ist, bleibt der Phasenabschluss offen. Unabhängige Arbeiten innerhalb der Phase dürfen weiterlaufen. Die nächste Phase braucht eine ausdrückliche Freigabe.
7. Geprüfte Tonaufgaben im Klangkonzept abhaken und Änderungen am Spielablauf im Storybook nachführen. Hier den Fortschritt und die nächste Aufgabe festhalten.

## Phase 01 · Vorhandenes Spiel und Ton prüfen

**Grundlage:** Storybook, Abschnitt „Spielverlauf und Umsetzung“ · Klangkonzept 1 und 7

- [x] Den normalen Einstieg bis zum Hof spielen. In einer zweiten Runde die Prüfpunkte für Arbeitszimmer, T2 und Keller aufrufen. Mitgebrachte Testschlüssel und Zugangsrechte gesondert notieren.
- [x] Vorhandene Brückenmechanik, Fallgatter, Winden, Figurenwechsel, Standuhr und beide T2-Stege mit dem Storybook vergleichen.
- [x] Finns Begrüßung sowie Wind, Vögel, Pferde und Standuhr im bestehenden Mixer prüfen. Festhalten, welche Quellen hörbar sind und wo sie fehlen.
- [x] Für jedes noch fehlende Element die zuständige Phase unten ergänzen. Den Stand der Quest-Version im Protokoll erfassen.

- [x] Rückmeldungen zu 0.20 aufgenommen und Korrekturen an Brunnen, Laibungen, Uhr und Adelheid technisch geprüft.
- [ ] Sichtprüfung und Bedienung der Korrekturen auf der Quest 2 mit 0.21 nachholen.

[Technischer Bericht mit Eingaben und Nachweisen](Phase01.md) · 30.12.2026 · APK 0.20 · 68d0ae908774. Der erste Lauf verwendet reguläre Eingaben im bestehenden Prototyp. Die spätere Story-Sperre der Brücke fehlt noch.

**Abnahme:** Für den ersten Ausbau ist bekannt, welche Funktionen erhalten bleiben, welche ergänzt werden und welche bisher nur über das Debug-Menü erreichbar sind.

## Phase 02 · Räumlichen Klang und Lautstärken einrichten

**Grundlage:** Klangkonzept 1–3 und 6

- [x] Die Aufnahmen aus Phase 01 als Vergleich nutzen. Schritte nach Untergrund und Türdämpfung prüfen. Finn bleibt bis zur Freigabe der Sprache beim Text.
- [x] Die vorhandene Audiowiedergabe um getrennte Regler für Umgebung, Bewohner und Ereignisse, Sprache, Rätsel sowie Musik ergänzen. Gesamtlautstärke und Einstellungen speichern.
- [x] Richtungs- und Entfernungswirkung, Türdämpfung und sanfte Raumwechsel an Hof, Stall, Kaminzimmer und Arbeitszimmer erproben.
- [x] Die Grundgeräusche der übrigen vorhandenen Räume anhand der Raumliste in Kapitel 3 ergänzen. Stille Räume bewusst ruhig lassen.
- [x] Absenkung bei Untertitel, Sprachsignal und Uhrereignissen technisch prüfen. Finn bleibt Text und die Uhr behält ihre sichtbaren Zeiger und das Gewicht.
- [ ] Priorisierung mit späteren gesprochenen Sätzen sowie Verständlichkeit ohne Ton persönlich prüfen.
- [x] Das charakteristische Brummen von T4 am Graben und im Hof platzieren. Denselben Klang für die spätere Enthüllung aufbewahren.

- [ ] [Gerätetest 0.21](Phase02.md) mit beiden Audioausgängen durchführen. Die technischen Häkchen beziehen sich auf die erste Grundmischung. Einzelaktionen und spätere Bewohnergeräusche bleiben den Rätselphasen zugeordnet.

**Abnahme:** Beim Kopfdrehen bleibt der Stall am richtigen Ort. Eine geschlossene Tür dämpft die Quelle. Die Regler bleiben nach dem Neustart erhalten.

## Phase 03 · Rätsel 1–4 · Vom Apfelbaum in den Hof

**Grundlage:** Storybook 1–4 · Klangkonzept 2, 4 und 5

- [x] Ersten Zug ohne gelöste Bremse blockieren, einseitiges Anheben verkanten lassen und die mittlere Dose erst nach Ablenkung zugänglich machen. Rücklauf, Abfangen und manuelles Einrasten der Gatterwinde mit anschließendem Treffen am Brunnen prüfen.
- [x] **1 · Zugbrücke.** Steine, Werfen, Bremse, Haken und gemeinsames Ziehen verbinden. Holztreffer und Metalltreffer unterscheidbar machen.
- [x] **2 · Fallgatter.** Finn und Oskar heben gemeinsam. Emma kriecht hindurch. Kettenlauf und Aufschlag folgen der Bewegung.
- [x] **3 · Torwärter.** Die belebte Sitzpose des Torwärters um Aufstehen und Gehen ergänzen. Apfelübergabe, Pferch, Eimer, Ablenkung und Dosensuche umsetzen. Schritte, Hufe und Schlüsselklirren räumlich prüfen.
- [x] **4 · Winden.** Windenschlüssel, getrennte Antriebe und Sperre prüfen. Nach dem Einrasten können alle drei in den Hof.
- [x] Den Einstieg ohne Musik testen. Zeitfenster für das spätere Hauptthema vor Finns erstem Satz festlegen.

- [ ] [Persönliche Prüfung 0.22](Phase03.md) mit Controllern, insbesondere Zielhilfe, Handkontakte, Schütteln, Hufe und Richtung des Torwärters.

- [ ] Für später · Rätsel 1 · Beim Zielen mit einem Uferstein auf die Bremse ein kleines, dezentes Fadenkreuz einblenden. Es zeigt unter Berücksichtigung der Flugbahn den voraussichtlichen Auftreffpunkt auf Höhe des Fensters. Beim Loslassen ausblenden. Im Debug-Einstieg „Ufersteine“ mit Treffern und Fehlwürfen prüfen.

**Abnahme:** Vom regulären Start aus erreichen alle drei den Hof. Ein Fehlwurf und ein misslungener Ablenkungsversuch lassen sich wiederholen.

## Phase 04 · Bewohner, Figurenwechsel und Rauswurf

**Grundlage:** Storybook, Abschnitte „Begegnungen nach Rätsel“ und „Wenn Adelheid die Freunde erwischt“ · Klangkonzept 4

- [x] Den bisherigen Positionswechsel in Obergeschossen, auf Treppen und im Keller durch getrennte Figurenstände absichern. Angefangene Tätigkeiten, Inventar und verlorene Gegenstände auch beim Laden testen.
- [ ] Die Blickreaktionen von Konrad, Adelheid und Mortimer um Laufwege ergänzen. Brutus einrichten. Den Torwärter für die Brotprüfung ergänzen.
- [x] Adelheids Rundgang über T1, T3 und beide T2-Stege umsetzen. Ihren Schlüsselbund an ihre tatsächliche Position binden. Sichtschutz, Vorwarnung und Deckung testen.
- [x] Rauswurf vor die Brücke, sicheren Abbruch laufender Bewegungen und ungehinderten Wiedereintritt umsetzen. Inventar und gelöste Aufgaben erhalten.
- [ ] Begleiter halten ihre Aufgaben beim Figurenwechsel. Bewohner kehren nach Ablenkungen zurück, ohne jemanden einzuschließen.

- [ ] [0.23 persönlich prüfen](Phase04.md). Torzimmer, Sichtschutz, Ausweichen und die Laufwege in VR prüfen. Mortimers Ablenkung und Brutus am Protokoll gehören zum Test von 0.24.

**Abnahme:** Eine geschlossene Tür schützt vor Blicken. Nach einem Rauswurf bleibt der Weg offen. Adelheids Schlüsselbund ist niemals als zufälliges Geräusch zu hören.

## Phase 05 · Rätsel 5–7 · Vom Brot zum Pokal

- [x] **5 · Konrad.** Das 21. Gedeck lockt ihn vom Sekretär weg. Federkratzen endet, Zählen beginnt im Rittersaal. Die Ablenkung ist für 9a und 10 wieder nutzbar.
- [x] **5 · Lina.** Speiseaufzug reparieren, Brot backen, Nachricht verbergen und die Messingschwalbe empfangen. Linas Klopfzeichen einführen.
- [x] **6 · Adelheid.** Laken, Zuruf, Kleiderstange, Messingfuß und Spiegel verbinden. Tanzplatten entriegeln, Einladung mit Siegel erhalten. Das Klicken bleibt hörbar.
- [x] **7 · Mortimer und Brutus.** Hörrohr und sprechenden Kessel umsetzen. Auch beim ersten Besuch für 8 oder 9 muss die Ablenkung funktionieren.
- [x] **7 · Festtafel.** Pokale zuordnen, Wasserprobe und Wachsverschluss lösen. Der Messingzylinder bleibt für den Sekretär verfügbar.

- [ ] [0.24 auf der Quest 2 prüfen](Phase05.md). Torwärter, Pflücker, Handreichweite, Tanz im Stand und Klopfzeichen prüfen.

**Abnahme:** Der Weg vom Brot bis zum Zylinder funktioniert. Wer die Tanzschritte kennt, braucht trotzdem Schwalbe und Messingfuß. Das zusätzliche Gedeck blockiert keinen Pokal.

## Phase 06 · Rätsel 8 · Tauchgang im Brunnen

- [x] **8 · Ausrüstung.** Taucherglocke, Schlauch, Blasebalg, Gewicht, Geschirr und Brunnenwinde als zusammengehörige Spielobjekte einrichten.
- [x] Aufgaben zwischen den drei Freunden verteilen. Pferd und Sitzgurt beim Abstieg und Aufstieg synchronisieren.
- [x] Unterwasserklang, leuchtenden Fisch und doppeltes Klopfsignal umsetzen. Schlüssel unter dem Vorsprung greifbar machen.
- [x] Pferd zurückbringen und den Schöpfeimer wieder einhängen. Unterbrechung durch Adelheid mit sicherer Rückkehr prüfen.

- [ ] [0.25 persönlich in VR prüfen](Phase06.md). Blickhöhe, Schachtfahrt, Griffreichweite, Luft und Kupferschläge kontrollieren.

**Abnahme:** Der Brunnenschlüssel öffnet ausschließlich die Labortür. Wasser für die Wunderbohne lässt sich vor und nach dem Tauchgang schöpfen.

## Phase 07 · Rätsel 9 und 9a · Wunderbohne und Geisterstunde

- [ ] Testrechte aus dem Arbeitszimmer und der Kellerluke im regulären Spiel ausschließen. Nach Laden während der zwölf Schläge Theobalds Reaktion genau einmal auslösen.
- [ ] **9 · Pflanzen.** Blumentopf, Erde, besondere Bohne und drei Kellen Wasser verbinden. Pro Guss eine eigene Wachstumsstufe mit Bewegung und Klang auslösen.
- [ ] **9 · Klettern.** Ranke durch die freie Mitte von T2 führen. Beide Stege bleiben frei. Die Dachkammer ist nur über die Ranke erreichbar.
- [ ] **9a · Sir Theobald.** Den Wächter und den regulären Fund des Aufziehschlüssels umsetzen. Konrad ablenken. Die vorhandene Standuhr und ihren Zustand `ghostHour` verwenden.
- [ ] **9a · Schlagfolge.** Nach Schlag sieben speichern und laden. Genau fünf weitere Schläge müssen folgen. Erst dann verlässt Theobald den Schlüssel und beschwert sich.
- [ ] Musikeinsätze für Wachstum und Gespenst markieren. Die zwölf Glockenschläge und Theobalds Satz bleiben frei.

**Abnahme:** Der Falltürschlüssel lässt sich ohne Testinventar holen. Ein Freund darf oben warten. Auch nach einem Rauswurf bleibt die Ranke zugänglich.

## Phase 08 · Rätsel 10–11 · Bauplan, Orgel und Falltür

- [ ] Mit F4 ohne Vorgaben beginnen. Gegenprobe mit den drei Kellerrechten von Umschalt+4 getrennt halten. Für das reguläre Spiel müssen Abdeckung, Luke, Elektroniklabor und T4 jeweils die eigenen Voraussetzungen prüfen.
- [ ] **10 · Bauplan.** Sekretär mit dem Zylinder öffnen, Bilder und Buch untersuchen, Plan ausrichten und Registergriff freigeben.
- [ ] **11 · Orgel.** Griff einsetzen, Leck mit Mehl finden, Leitung schließen und klemmende Zunge ölen. Luftzug und Pfeifen an der tatsächlichen Stelle hörbar machen.
- [ ] **11 · Abstieg.** Orgel, Visier und Abdeckung gemeinsam bedienen. Mit dem T2-Schlüssel die Falltür in R6 öffnen. Unten mit dem Brunnenschlüssel R5-UG betreten.
- [ ] Beide Reihenfolgen prüfen. Zuerst tauchen und dann klettern. Danach zuerst klettern und den Brunnenschlüssel später nachholen.

**Abnahme:** Ohne Registergriff bleibt die Abdeckung geschlossen. Die Schlüssel sind nicht austauschbar. Vom Zugangsraum ist ein Rückweg in die Burg möglich.

## Phase 09 · Rätsel 12–14 · Lina und die vier Schatten

- [ ] **12 · Vogel.** Linas Antwort über den Blechvogel zeigen. Prüflampe und Scheibe ausrichten, bis der erste Stift die weiteren Rastungen freigibt.
- [ ] **13 · Schatten.** Blechstreifen, Scheibe und Ösen verbinden. Vier vollständige Tiere lösen vier mechanische Riegel.
- [ ] **14 · Befreiung.** Mit Lochkarte und erstem Code T4 öffnen. Im OP auf den Pilotensitz umschalten, Kopfbügel und beide Gurte lösen. Erst dann die Kapselprüfung freigeben.
- [ ] Linas Klopfzeichen wiedererkennbar machen. Die Musik vor dem Öffnen von T4 ausblenden. Das Brummen vom Graben wird am Triebwerk eindeutig erkennbar.

**Abnahme:** Eine bekannte Zahlenfolge allein öffnet T4 nicht. Alle drei Rätsel sind ab der Labortür ohne Rückkehr ins Obergeschoss lösbar.

## Phase 10 · Rätsel 15–16 · Raketenturm und Elektroniklabor

- [ ] T4 mit Ständer, Triebwerk, Rakete, Leiter, Kapsel, Schienen und klappbarem Dach ausstatten. Freie Sicht und sichere Bewegungswege prüfen.
- [ ] **15 · Prüfstationen.** Vier Stationen, Sicherungsstift und zweiten Zugangscode für das Modulfach im Elektroniklabor umsetzen. Ohne Kapselantwort bleibt die Eingabe gesperrt.
- [ ] **16 · Elektronik.** Vier Signale speichern, Module zuordnen, Platine wenden, Lötstellen prüfen und Fehler einzeln korrigieren lassen.
- [ ] Den Wechsel vom steinernen Turm zum OP hörbar machen. Signale auch als Linien anzeigen. Musik während der Prüfung pausieren.

**Abnahme:** Erst die funktionierende Platine öffnet den Computerraum und aktiviert den Sitztransport. Der Sicherungsstift bleibt für die Weiche verfügbar.

## Phase 11 · Rätsel 17–20 · Pilotensitz, Marskurs und Start

- [ ] **17 · Transportweg.** Platte, Weiche und Führungsschienen einrichten. Zusammen mit der Kapselluke in beliebiger Reihenfolge vorbereiten.
- [ ] **18 · Pilotensitz.** Den Außerirdischen auf das Prüfsignal reagieren lassen. Sitz einrasten, Bügel schließen und ihn in die Kapsel bringen. Fahrgeräusch folgt dem Sitz.
- [ ] **19 · Dach und Kurs.** Dachriegel lösen, Turmspitze wegklappen, Sprengladung deaktivieren, Rückflug löschen und sichere Marslandung simulieren. Beide Teilaufgaben in umgekehrter Reihenfolge prüfen.
- [ ] **20 · Start.** Alle 20 vorherigen Ergebnisse und Sicherheitsbedingungen aus dem Storybook prüfen. Die Anzeige zeigt eine fehlende Bedingung verständlich an. Kurs bestätigen, Haltearme lösen und Start auslösen.
- [ ] Den Start über drei Kameras verfolgen. Nach dem Abheben verschwindet das Brummen aus T4 dauerhaft. Alle vier Freunde verlassen die Burg.

**Abnahme:** Ein Start mit unvollständiger Vorbereitung bleibt gesperrt. Die fehlende Aufgabe lässt sich nachholen. Der Turm bleibt stehen und das Spiel endet zu viert an der Brücke.

## Phase 12 · Musik, Mischung und vollständiger Spieldurchlauf

**Grundlage:** Klangkonzept 4–7 einschließlich Hörprotokoll

- [ ] Ein eigenes Hauptthema für Ankunft und Heimkehr komponieren. Eine ruhige Erkundungsfassung mit langen Pausen ergänzen.
- [ ] Kurze Einsätze für Entdeckung, Verfolgung, Wachstum und Theobald an die vorbereiteten Ereignisse binden. Bei Raumwechseln keine ständigen Neustarts.
- [ ] Keller, Labor und Raketenstart musikalisch verbinden. Die Enthüllung des Triebwerks und die Elektronikprüfung bleiben frei von Musik.
- [ ] Seltene Ereignisse und Selbstgespräche dosieren. Zehn Minuten im Hof und zehn Minuten in der Bibliothek auf Wiederholungen und falsche Warnungen achten.
- [ ] Alle 21 Zeilen in Kapitel 5 des Klangkonzepts mit und ohne Ton prüfen. Einen weiteren Durchlauf ohne Musik bewerten.
- [ ] Alle 21 Pflichtbedingungen einzeln auf Umgehung testen. Vom Graben bis zum Ende ohne Debug-Rechte spielen und den Lauf mit anderer Rätselreihenfolge wiederholen.
- [ ] Auf Quest 2 mit eingebauten Lautsprechern und Kopfhörern prüfen. Verständlichkeit, Bildrate, Tonaussetzer und Spielzeit protokollieren. Die angestrebten zwei Stunden mit einem ersten unvorbereiteten Spieldurchlauf vergleichen.

**Abnahme:** Die Geschichte lässt sich vollständig und ohne Hilfseingriffe spielen. Kein Pflichträtsel ist überspringbar. Sprache, Warnungen und Rätsel bleiben auch im Finale verständlich.

## Übergabe nach jeder Sitzung

**Nächster Schritt** – Auf der Quest 2 läuft 0.32. Prüfsumme und VR-Start bestätigt. Beim Neustart beginnen und den [Storybook-Abgleich](Storycheck.md) in Rätselreihenfolge fortsetzen. Bewegungen und Lesbarkeit persönlich prüfen. Phase 07 benötigt eine eigene Freigabe.

| Datum / Build | Phase und Aufgabe | Was funktioniert? | Offener Test oder Fehler | Nächster Schritt |
|---|---|---|---|---|
| 30.12.2026 · 0.32 | Schlüssel und Tür R2 | Kontakt, Griff, Abzug und Durchgang lokal geprüft. Quest-Update und VR-Start bestätigt | Handhabung auf Quest offen | [Vergleich](Windows/Phase03/Schluesselvergleich.jpg) |
| 30.12.2026 · 0.31 | Apfelgröße und Rundung | 44 Früchte vermessen, Griff, Ernte, Fallobst und Übergabe lokal geprüft | VR-Test offen | [Vergleich](Windows/Phase03/Apfelvergleich.jpg) |
| 30.12.2026 · 0.30 | Inventar | 30 Gegenstände, beide Hände, Schlüssel und Tür, Übernahme von 0.28 lokal getestet. Installation und VR-Start bestätigt | Persönlicher Spielstand offen | [Bedienung](Quest/README.md) |
| 30.12.2026 · 0.29 | Durchsicht und Glas | 112 Öffnungen, 111 Scheiben, freie Wurfbahn und Rätsel 1–4 lokal geprüft | Persönlicher VR-Test offen | [Ansichten](Windows/Fenster/Bilder.jpg) |
| 30.12.2026 · 0.28 | Fallobst und Pflücker | Beide Wege bis zur Ablenkung lokal geprüft. Quest-Update, Prüfsumme und VR-Start bestätigt | Handhabung auf Quest offen | [Bilder](Windows/Phase03/Aepfel.jpg) |
| 30.12.2026 · 0.27 | Rätsel 1–8 | Textfolge, Auslöser und Szenen lokal geprüft | Einzelne Gesten und VR-Prüfung offen | [Prüfprotokoll](Storycheck.md) |
| 30.12.2026 · 0.26 | Menü und Pflücker | Neustart, drei Plätze, Griff und Abzug lokal geprüft | Bedienung auf Quest offen | [Testweg](Quest/README.md#debug-modus-ab-018) |
| 30.12.2026 · 0.25 | 06 · Rätsel 8 | Rollenwechsel, Adelheid, Aufstieg und Wasser lokal geprüft | VR-Prüfung offen | [Testweg](Phase06.md) |
| 30.12.2026 · 0.24 | 05 · Rätsel 5–7, Torwärter und Pflücker | Bis zum Messingzylinder geprüft, 0.24 installiert und gestartet | Persönliche Prüfung offen | [Testweg](Phase05.md) |
| 30.12.2026 · 0.23 | 04 · Bewohner und R1 | Rundgang, Wechsel, Rauswurf, Rückweg und R1-Vergleich geprüft | 0.23 installiert, Rückmeldungen zu Torwärter und Pflücker in 0.24 bearbeitet | [Testweg](Phase04.md) |
| 30.12.2026 · 0.22 | 03 · Rätsel 1–4 | Route mit Fehlwurf, Zeitüberschreitung und Rücklauf geprüft, APK und Vorschau abgeglichen | Installation, Prüfsumme und VR-Start bestätigt, Rückmeldung zu R1 | [Testweg](Phase03.md) |
| 30.12.2026 · 0.21 | 01 Nacharbeit und 02 | Korrekturen, Hörproben, Einstellungen, Installation und Prüfsumme bestätigt | VR-Start durch Systemdialog zurückgestellt | [Nachtest](Phase02.md) |
| 30.12.2026 · 0.20 | 01 · Bestand | Gatter korrigiert, Lauf bis Hof, Prüfpunkte, Ton, Signatur und Windows-Abgleich bestanden | APK auf Quest 2 installiert, Prüfsumme und VR-Start bestätigt. Persönliche Abnahme offen | [Persönliche Tests](Phase01.md) |

**Beispiel für einen Arbeitsauftrag**

> Arbeite die erste offene Phase aus Umsetzung.md ab. Berücksichtige Storybook.md und Klangkonzept.md gemeinsam. Prüfe den vorhandenen Stand, setze die offenen Punkte um und aktualisiere die Checklisten. Halte ausstehende Gerätetests und den nächsten Arbeitsschritt fest.
