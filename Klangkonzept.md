# Castle of Riddles – Klangkonzept und Aufgabenliste

**Zielplattform:** Meta Quest 2 · **Schauplatz:** Burg Falkenstein · **Bezug:** Storybook.md, Rätsel 1–20 einschließlich 9a

Wir stehen am Graben. Wind streift durch den Apfelbaum. Zwischen zwei Vogelrufen hören wir für einen Augenblick ein tiefes, gleichmäßiges Brummen. Es kommt aus Richtung des hinteren Turms. Dann klappert die Zugbrücke und wir vergessen es wieder.

Stunden später öffnet sich die Stahltür zu T4. Noch bevor wir das Triebwerk sehen, hören wir dasselbe Brummen. Diesmal stehen wir direkt davor.

**Das ist der Leitgedanke für den Ton der Burg.** Geräusche dürfen etwas erzählen, lange bevor die Freunde verstehen, was sie gehört haben.

## So arbeiten wir die Liste ab

Jedes Kästchen steht für eine Aufgabe. Bei hörbaren Änderungen erst abhaken, wenn die Szene auf der Quest 2 geprüft wurde. Die Tabellen nennen die vorgesehenen Klänge und die Bedingungen für die Abnahme. Alle Zeitangaben für neue Klänge sind Startwerte für Hörtests.

| Reihenfolge | Arbeitspaket | Fertig, wenn … |
|---|---|---|
| 1 | Bestand und Lautstärken | Finn ist am Graben verständlich und der Stall im Hof auffindbar. |
| 2 | Brücke, Tor und Hof | Wir hören, warum die Brücke klemmt und wann das Gatter sicher hält. |
| 3 | Bewohner und Räume | Wir unterscheiden Personen, Räume und Entfernungen ohne Sichtkontakt. |
| 4 | Rätsel und Keller | Jeder wichtige Zustand ist hörbar und zusätzlich sichtbar oder fühlbar. |
| 5 | Musik und seltene Ereignisse | Die Burg bleibt auch nach längerem Erkunden abwechslungsreich und ruhig. |
| 6 | Gesamtdurchlauf | Alle Hörtests sind dokumentiert, auch nach Figurenwechsel und Laden. |

### Fortschritt

- [ ] Bestand und Lautstärken geprüft
- [ ] Einstieg bis zur Winde abgenommen
- [ ] Räume und Bewohner geprüft
- [ ] Alle 21 Rätsel mit und ohne Ton abgenommen
- [ ] Musik und seltene Ereignisse abgestimmt
- [ ] Gesamtdurchlauf auf der Quest 2 dokumentiert

## 1 · Vorhandene Technik und Mischung

Im Projekt sind bereits Wind, drei Vogelrufe, Schnauben, Atemgeräusche und Wiehern angelegt. Die Standuhr erzeugt Tickgeräusche, Klicken und Glockenschläge. Am 30.12.2026 wurde der gemeinsame Mixer aufgezeichnet und in Ausschnitten abgehört. Der persönliche Hörtest auf Quest 2 steht aus.

**Phase 01 · APK 0.20 · 68d0ae908774** – Unveränderte Stereoausgabe mit 48 kHz, 16 Bit. Spitzenwerte in PCM-Einheiten bei maximal 32767. Die Werte hängen von Position, Blickrichtung und Ereigniszeit ab.

| Aufnahme | Spitze | Beobachtung |
|---|---:|---|
| [Apfelbaum](Windows/Phase01/Apfelbaum.wav) | 5194 | Wind und Vogelrufe. Finn hat am Einstieg ausschließlich Text. |
| [Hof](Windows/Phase01/Hof.wav) und [Stall](Windows/Phase01/Stall.wav) | 7583 / 15006 | Pferde aus Stallrichtung, näher deutlich stärker. Bei Drehung wechseln die Kanäle. |
| [Bibliothek](Windows/Phase01/Bibliothek.wav) | 1 | Minimaler Rest vom Wechsel, danach digitale Stille. Kein eigener Grundklang. |
| [Uhr](Windows/Phase01/Uhr.wav), [Klick](Windows/Phase01/Klick.wav), [Schlagfolge](Windows/Phase01/Zwoelf.wav) | 3518 / 6209 / 9314 | Sekundentakt und zwölf Einsätze mit etwa 1,25 s Abstand. Der Test verbindet sieben Schläge vor und fünf nach dem Laden. |

Zwölf simulierte Minuten ergaben 21 Atemereignisse und Wiehern bei Sekunde 183, 507 und 709. Die kurzen Aufnahmen decken diese späten Ereignisse nicht ab. Je 600 Sekunden Offline-Mischung im Hof und in der Bibliothek ergaben Spitzen von 7972 und 0. Keine Übersteuerung gemessen. Türdämpfung, getrennte Regler und T4 fehlen noch (Phase 02), ebenso Brücke, Gatter und Winden (Phase 03). Die Sprachdateien bleiben inaktiv. Musik ist im getesteten Ablauf nicht eingebunden.

| Im Projekt | Wofür nachsehen |
|---|---|
| `Quest/ambience.h` | Gemeinsamer Stereomixer, Tierstimmen, Wind und Uhr. Bestehende Mono-Clips verwenden 24 kHz und 16-Bit-PCM. |
| `Quest/study_clock.h` | Zustand der Standuhr und Schlagfolge |
| `Quest/main.cpp` | Native Audioausgabe über AAudio mit 48 kHz und zwei Kanälen |
| `Quest/Dialog/` | Vorhandene Sprachdateien und Dialogsteuerung |
| `Quest/README.md`, Abschnitt „Außengeräusche“ | Bisherige Zeiten und Hörbereiche |

**Gestalterische Gewichtung:** etwa 60 % Raumklang, 25 % Bewohner und einzelne Ereignisse, 15 % Musik. Diese Zahlen beschreiben die gewünschte Wirkung. Lautstärken werden nach Gehör abgestimmt.

- [x] Ausgangszustand am Apfelbaum, im Hof, am Stall und neben der Standuhr aufnehmen oder protokollieren.
- [ ] Gesamtlautstärke und getrennte Regler für Umgebung, Bewohner und Ereignisse, Sprache, Rätselgeräusche und Musik vorsehen. Einstellungen dauerhaft speichern.
- [ ] Während eines Satzes Musik und unwichtige Hintergrundgeräusche sanft absenken. Wichtige Warnungen und mechanische Rückmeldungen verständlich lassen.
- [ ] Geräusche an ihren Quellen verankern. Beim Kopfdrehen bleibt die Quelle am Ort. Eine geschlossene Tür macht sie leiser und dumpfer. Beim Öffnen verändert sich der Klang stufenlos.
- [ ] Beim Wechsel zwischen Emma, Finn und Oskar die Hörposition wechseln. Bereits laufende Sätze, Uhrschläge und Maschinen behalten ihren Fortschritt.
- [ ] Untertitel und sichtbare Reaktionen für spielentscheidende Hinweise vorsehen. Alle Rätsel müssen auch mit ausgeschaltetem Ton lösbar bleiben.

## 2 · Der erste spielbare Hörtest

**Strecke:** Apfelbaum → Brückenufer → Fallgatter → Hof → Stall → Torzimmer → Windenraum.

- [ ] **Apfelbaum.** Blätter über dem Kopf, Wasser am Graben, Finns erster Satz vor uns. Das erste Brummen aus T4 erst in einer Sprachpause einblenden.
- [ ] **Brücke.** Beim erfolglosen Ziehen erst Seilspannung, dann ein harter Anschlag rechts hinter dem Fenster. Beim nächsten Zug muss dieselbe Stelle wieder zu orten sein.
- [ ] **Steinwurf.** Fehlwurf auf Holz poltert. Ein Treffer auf dem Bremshebel klingt hell, die Winde läuft kurz nach und das Seil wird sichtbar locker.
- [ ] **Fallgatter.** Bei einseitigem Anheben schabt Metall. Bei gemeinsamem Heben laufen beide Ketten. Nach Emmas Durchschlüpfen fällt das Gatter schwer und kurz nachhallend ins Schloss.
- [ ] **Apfeldieb.** Erst Hufe auf Stroh, dann auf Pflaster. Am Brunnen trifft der Eimer hörbar den Stein. Der Torwärter erhebt sich knarrend aus dem Sessel und geht zum Stall.
- [ ] **Dosen.** Körner rascheln. Der Schlüssel schlägt beim Schütteln gegen Blech. Das Geräusch folgt der Hand und verstummt beim Stillhalten.
- [ ] **Windenraum.** Linke Kette und rechte Seiltrommel unterscheidbar machen. Ein einzelnes sattes Einrasten bestätigt die Sperre. Beim Loslassen der Kurbel bleibt das Gatter oben.

**Abnahme:** Eine Person, die die Lösung nicht kennt, soll vom Ufer aus auf das richtige Fenster zeigen können. Im Torzimmer soll sie allein am Klang erkennen, ob der Torwärter gerade geht oder zurückkommt.

## 3 · Klang der Räume

Eine ruhige Grundstimmung pro Bereich genügt. Einzelne Gegenstände klingen erst, wenn sie sich bewegen oder benutzt werden. Geräusche aus Nachbarräumen dürfen durch eine offene Tür wandern.

| Prüfen | Ort | Klang und räumliche Besonderheit |
|---|---|---|
| [ ] | Außenweg und Graben | Wind, einzelne Vögel, Frösche am Wasser, Apfelzweige. Im Hof klingt der Wind gedämpfter. |
| [ ] | Hof und Brunnen | Huftritte und Schritte auf Granit, Tauben auf dem Dach, Tropfen und tiefer Schachthall direkt am Brunnenrand. |
| [ ] | R1 und R2 | Sessel, Messer auf Holz, Blechdosen. Nebenan Holzknarzen, Ketten und unterschiedlich belastete Winden. |
| [ ] | R3 und R4 | Feuer und Kessel in der Küche. Hinter dem Durchgang rascheln Säcke und Hülsenfrüchte rollen über Holz. |
| [ ] | R5 und R6 | Steinofen, Brotschaufel, Schaben der Bretter. Nebenan leise Metallbewegungen bei Berührung der Rüstungen. |
| [ ] | R7 und R8 | Pferde, Heu und Hufe. Daneben Glut und Blasebalg. Beide Räume bleiben zum Hof akustisch offen. |
| [ ] | T1, T3 und T2 | Schritte im Treppenschacht wandern in der Höhe. Die zwei Holzstege in T2 knarren anders als die Steinstufen. Die Mitte bleibt ein offener Schacht. |
| [ ] | Schlafzimmer und Ankleidezimmer | Gedämpfte Dielen, Bettvorhang, Kleiderstoff, Riegel der Kleiderstange. Schritte auf dem Steg vor der Tür hörbar machen. |
| [ ] | Lesestube und Bibliothek | Sesselpolster, Umblättern, schwerer Buchrücken am Regal. Genug Ruhe für entfernte Schritte lassen. |
| [ ] | Kaminzimmer und Arbeitszimmer | Lokales Feuer, Schreibfeder, Papier, Pendel. Das Kratzen der Feder hört auf, sobald Konrad aufsteht. |
| [ ] | Prunkwaffen und Gästezimmer | Heller Nachhall vor den Vitrinen, gedämpftes Zimmer nebenan, Wasser im Krug und flatterndes Laken am Fenster. |
| [ ] | Ballsaal und Rittersaal | Schritte auf Marmor mit längerem Nachhall, leises Gleiten der Platten. Im Rittersaal Stühle, Teller und die unterschiedlichen Pokale. |
| [ ] | Burgkapelle | Ruhiger Raum mit nachklingenden Schritten. Register, Luft und Orgelpfeifen reagieren nur auf echte Bedienung. |
| [ ] | Schatzkammer und Alchemistenkammer | Münzen, verschiedene Metallgefäße, Tropfen auf Glas, Kessel und Brutus. Stimmen durch das Hörrohr hörbar verfärben. |
| [ ] | R6-UG und R5-UG | Erst einzelne Kerzen, schwerer Stahlriegel und Luftzug. Im Elektroniklabor Lüfter, Funkimpulse und Linas Zeichen am Blechvogel. |
| [ ] | T4 | Tiefes Brummen aus dem Triebwerk, einzelne Druckgeräusche, Leiter und Sitzschlitten im hohen Schacht. |
| [ ] | R7-UG und R8-UG | An der Schwelle endet der Steinhall. Im OP leise Lüfter, Linas Atem und Gurtschnallen, nebenan Relais, Rollen des Pilotensitzes und ein trockener Konsolenklang. |

## 4 · Bewohner und akustische Ereignisse

### Wer ist da?

| Figur | Woran wir sie erkennen | Wann der Klang eine Bedeutung hat |
|---|---|---|
| Alter Torwärter | Räuspern, Sessel, schwere Schritte | Verlässt er das Zimmer, wandern die Schritte wirklich zum Pferd. Schnarchen nur bei tatsächlichem Schlaf. |
| Konrad | Feder, leises Zählen, kurzes Seufzen | Das Zählen wechselt vom Sekretär an die Rittertafel. So hört man, ob das Arbeitszimmer frei ist. |
| Adelheid | Schlüsselbund am Gürtel, gleichmäßiger Schritt | Klirren folgt ihrem Weg. Vor dem Betreten eines Raumes muss eine faire Warnung hörbar und sichtbar sein. |
| Mortimer und Brutus | Tropfenzählen, Niesen, Schnauben und Krallen auf Holz | Der Hund läuft auf Mortimers Befehl zum Buch. Erst dann ist der Durchgang frei. |
| Sir Theobald | Verschlafene Stimme mit kurzem, luftigem Nachhall | Erst nach Schlag zwölf zieht seine Stimme durch die Burg. Sein Rundgang folgt einer tatsächlichen Position. |
| Lina | Zwei kurze Schläge, Pause, langer Kratzer | Dasselbe Zeichen kommt aus dem Speiseaufzug und später vom Blechvogel. |
| Außerirdischer | Kurzes fragendes Murmeln, drehender Stuhl | Auf die Kapselprüfung folgen sein Blick, die Drehung und das Einrasten der Rollen. |

### Seltene Ereignisse

- [ ] Pro Bereich mehrere Varianten vorbereiten. Für einen ersten Test alle 45–120 Sekunden höchstens ein passendes Ereignis in Hörweite zulassen. Auch längere Ruhe ist erwünscht.
- [ ] Hof und Außenweg mit auffliegenden Tauben, einem Ast im Wind oder einem einzelnen Froschruf beleben.
- [ ] Innenräume mit einer Maus hinter der Wand, einem knackenden Holzscheit oder raschelnden Vorhängen beleben. Die Quelle muss zum Raum passen.
- [ ] Für die Pferde zunächst die bestehenden Abstände behalten. Erstes Schnauben nach etwa sechs Sekunden in Hörweite, weitere Atemgeräusche nach 20–45 Sekunden, Wiehern nach drei bis sechs Minuten.
- [ ] Während wichtiger Dialoge, Linas Klopfzeichen, der zwölf Uhrschläge und der Signalprüfung keine zufälligen Ereignisse beginnen. Verpasste Ereignisse verwerfen.
- [ ] Eine beiläufige Bemerkung derselben Figur frühestens nach fünf Minuten zulassen. Dieselbe Textzeile möglichst nur einmal pro Durchlauf spielen.

**Keine falschen Hinweise.** Adelheids Schlüsselbund, die vier Prüfantworten, Linas Klopfzeichen, das Einrasten von Schlössern und die Standuhr bleiben echten Spielereignissen vorbehalten. Ein weit entfernter Glockenschlag darf nicht mit der Geisterstunde verwechselt werden. Bei einer zufälligen Kulissenaktion reagiert die Spielwelt konsistent.

### Kurze Sprechtexte zur Auswahl

| Figur | Anlass | Text |
|---|---|---|
| Torwärter | Das Pferd rüttelt am Riegel. | „Du kannst mich ruhig so anschauen. Der letzte Apfel gehört mir.“ |
| Konrad | Er zählt erneut. | „Achtzehn, neunzehn … Wer hat denn jetzt schon wieder den Tisch gedeckt?“ |
| Adelheid | Sie bemerkt das Laken. | „Konrad! Wir ergeben uns schon wieder!“ |
| Mortimer | Eine Flüssigkeit verfärbt sich. | „Nein, nein, nein … das hätte eigentlich blau werden müssen.“ |
| Sir Theobald | Er spukt am helllichten Tag. | „Früher hatten die Menschen wenigstens noch Angst vor mir.“ |

## 5 · Akustische Abnahme aller 21 Pflichträtsel

Je Zeile zuerst mit Ton prüfen, danach stumm. Die letzte Spalte beschreibt, woran die Lösung auch ohne Ton erkennbar ist.

| Test | Nr. | Hörbares Ergebnis | Zweiter Hinweis |
|---|---|---|---|
| [ ] | 1 | Bremshebel schlägt um, Winde läuft nach. | Hebel kippt, Seil hängt durch. |
| [ ] | 2 | Schleifen geht in gleichmäßigen Kettenlauf über. | Das Gatter hebt sich gerade. |
| [ ] | 3 | Eimer scheppert, die Schritte entfernen sich, Schlüssel klirrt. | Sessel leer, Dose lässt sich öffnen. |
| [ ] | 4 | Die Sperre der linken Winde rastet ein. | Die Kurbel bleibt stehen. |
| [ ] | 5 | Konrads Feder verstummt. Lina antwortet mit ihrem Klopfzeichen. | Der Sessel ist leer, der Aufzug bewegt sich und bringt die Schwalbe zurück. |
| [ ] | 6 | Adelheids Schritte entfernen sich. Die Tanzplatten klicken nacheinander. | Die Kleiderstange ist entriegelt, der Fächer schwenkt zur Seite. |
| [ ] | 7 | Brutus läuft zum Buch. Im hohlen Pokal gluckert es. | Der Durchgang ist frei, der Wasserstand sinkt. |
| [ ] | 8 | Unter Wasser werden Hofgeräusche dumpf. Zweimaliges Klopfen löst den Aufstieg aus. | Der leuchtende Fisch zeigt Luft an. Das Seil strafft sich. |
| [ ] | 9 | Drei Güsse, dann zerbricht der Tontopf und die Ranke wächst hörbar aufwärts. | Erde wölbt sich, Blätter öffnen sich, Ranke erreicht die Luke. |
| [ ] | 9a | Genau zwölf einzelne Schläge. Theobald beschwert sich danach. | Beide Zeiger oben, Glockenhammer bewegt sich zwölfmal, die Hand gibt den Schlüssel frei. |
| [ ] | 10 | Drei Stifte klicken, ein Holzteil gleitet heraus. | Der Registergriff liegt frei. |
| [ ] | 11 | Luft entweicht in der Backstube. Nach der Reparatur seufzt die Rüstung. | Mehl zeigt die undichte Stelle, die Bodenplatte hebt sich. |
| [ ] | 12 | Erster Stift an der Prüfscheibe rastet ein. | Vogelschatten und Ausschläge am Funkgerät. |
| [ ] | 13 | Blechstreifen und weitere Riegel reagieren einzeln. | Vier Stifte bewegen sich, Ösen werden frei. |
| [ ] | 14 | T4-Tür, Umschalter und Gurtverschlüsse klingen unterscheidbar. | Die Flugkurve wird flach. Bügel und Gurte öffnen sich. |
| [ ] | 15 | Vier räumlich getrennte Prüfantworten, zunächst fehlt die Kapsel. | Zahlenscheiben und Stationsanzeigen bleiben ablesbar. |
| [ ] | 16 | Kurze technische Impulse bestätigen die geprüften Module. | Die beiden Linien decken sich, die Tür wird freigegeben. |
| [ ] | 17 | Weiche rastet ein und die Plattform fährt vor. | Die Stellung der Schiene und die Anzeige stimmen überein. |
| [ ] | 18 | Rollen und Bügel rasten ein, das Fahrgeräusch wandert nach oben. | Sitz und Luke sind auf der Kamera zu sehen. |
| [ ] | 19 | Gegenüberliegende Dachriegel lösen sich paarweise. Der Kurs wird bestätigt. | Freier Himmel und vollständige Marslandung in der Vorschau. |
| [ ] | 20 | Haltearme lösen sich, das Brummen geht in den Start über und entfernt sich. | Drei Kamerabilder zeigen den Aufstieg und den leeren Ständer. |

## 6 · Musik und die Spur zu T4

### Ein Geräusch, das die Handlung verbindet

- [ ] **Am Graben** ein kurzes tiefes Brummen mit einem feinen metallischen Oberton aus Richtung T4 hörbar machen. Der Oberton muss auch auf den eingebauten Quest-Lautsprechern erkennbar sein.
- [ ] **Im Hof** dasselbe Geräusch gedämpft wiederkehren lassen. Es bleibt beim Drehen des Kopfes am Turm. Zwischen zwei Vorkommen dürfen mehrere Minuten liegen.
- [ ] **Vor der Stahltür** den Oberton deutlicher werden lassen. Beim Öffnen räumlich bis zum Triebwerk überblenden. Die Musik bleibt für diese Entdeckung still.
- [ ] **Beim Start** den vertrauten Klang in das Triebwerksgeräusch überführen. Nach dem Abheben verschwindet er dauerhaft aus T4, auch wenn der Spielstand neu geladen wird.
- [ ] **Auf dem Rückweg** wieder Wind, Wasser und Pferde hören. Dem fehlenden Brummen einige Sekunden Raum lassen, bevor das Abschlussthema beginnt.

### Musikalische Einsätze

Nur eigens komponierte Musik verwenden. Die Stücke sollen einzeln einsetzbar sein. Als Ausgangspunkt höchstens ein bis zwei Minuten Musik am Stück, danach drei bis fünf Minuten Pause. Kurze Einsätze an wichtigen Stellen dürfen diesen Rhythmus unterbrechen.

| Prüfen | Szene | Besetzung und Einsatz |
|---|---|---|
| [ ] | Ankunft | Ein schlichtes, märchenhaftes Thema für Laute und Holzflöte. Vor Finns Satz ausblenden. |
| [ ] | Erkundung | Wenige Harfen- oder Lautentöne, gelegentlich leise Streicher oder Drehleier. Kein Neustart an jeder Tür. |
| [ ] | Eine Entdeckung | Ein kurzer, leiser musikalischer Gedanke nach der mechanischen Reaktion. Nur bei größeren Entdeckungen. |
| [ ] | Adelheid | Gezupfte tiefe Streicher erst bei tatsächlicher Verfolgung. Das Schlüsselklirren bleibt klar hörbar. |
| [ ] | Wunderbohne | Ein aufsteigender Harfenlauf folgt dem Wachstum. Das Brechen des Topfes kommt zuerst. |
| [ ] | Geisterstunde | Die zwölf Schläge bleiben frei. Nach Theobalds Beschwerde antwortet eine kurze, verspielte Holzbläserfigur. |
| [ ] | OP | Lange Pausen für Linas Stimme und die Signale der Maschine. |
| [ ] | Labor | Eine elektronische Klangfarbe übernimmt das vertraute Thema. Während der Signalprüfung vollständig ausblenden. |
| [ ] | Start und Heimkehr | Erst nach der Startfreigabe darf das Ensemble größer werden. An der Brücke kehrt das Anfangsthema in ruhiger Form zurück. |

## 7 · Technische Abnahme

- [ ] Alle Dateien lokal in den Quest-Build aufnehmen. Neue Klangquellen und Zustände in den gemeinsamen Spielquellen pflegen. Die Windows-Vorschau verwendet dieselben Daten.
- [ ] Lauteste Kombinationen prüfen, besonders Gatter, Uhr, Dialog und Raketenstart. Kein Übersteuern, kein erschreckender Lautstärkesprung beim Wechsel der Figur.
- [ ] Bei gleichzeitigem Betrieb von Hof, Uhr und Dialog unwichtige ferne Geräusche zuerst reduzieren. Prüfen, ob Bildrate und Ton auf dem Gerät stabil bleiben.
- [ ] Beim siebten Glockenschlag speichern, laden und bis zwölf weiterzählen. Vor dem letzten Schlag darf der Falltürschlüssel nicht frei sein.
- [ ] Adelheids Weg mit offenen und geschlossenen Türen prüfen. Blickwechsel, Standortwechsel und Rauswurf dürfen weder falsche Schritte noch doppelte Stimmen auslösen.
- [ ] Mindestens zehn Minuten im Hof und zehn Minuten in der Bibliothek bleiben. Auffällige Wiederholungen und zu aufdringliche Geräusche notieren.
- [ ] Einen Durchlauf ohne Musik und einen ohne Ton prüfen. Spielentscheidende Geräusche dürfen keine einzelne Gruppe von Spielern ausschließen.
- [ ] Nach Audioänderungen zuerst den nativen Quest-Build erstellen, dann die Windows-Vorschau und den Abgleich der gemeinsamen Spieldaten durchführen. Das persönliche Urteil auf der Quest 2 getrennt dokumentieren.

### Hörprotokoll

**Technische Vorprüfung 0.21** – [Bericht und Aufnahmen](Phase02.md). Getrennte gespeicherte Pegel, ortsabhängige Quellen, Schritte, Türfilter, Absenkung und T4-Grundgeräusch sind in der gemeinsamen Mischung aktiv. Die Uhr hat weiterhin nur zwei Zeiger. Finn bleibt Text. Sprache und Musik sind als Eingänge vorbereitet und mit neutralen Testwerten überprüft. Die Hörkästchen bleiben bis zum Gerätetest offen. Die Aussagen über fehlende Funktionen in Kapitel 1 beziehen sich auf den Ausgangsstand 0.20.

| Datum / Build | Gerät und Ausgabe | Raum / Rätsel | Beobachtung | Änderung und Nachtest |
|---|---|---|---|---|
| 30.12.2026 · 0.20 | Gemeinsamer Mixer, Windows-Aufzeichnung | Einstieg, Hof, Stall, Bibliothek, Uhr | [Messprotokoll](Windows/Phase01/Pruefung.txt), sieben WAV-Dateien in Kapitel 1 | Keine Mischung geändert. Beide Quest-Ausgänge offen. |
| 30.12.2026 · 0.25 | Stereomischung | [Luftprobe, Schacht und Kupferschläge](Phase06.md) | Signale und Spitzen geprüft. Während des Tauchgangs bleibt Musik aus. | Dämpfung und Erkennbarkeit der Schläge in VR offen |
| 30.12.2026 · 0.24 | Stereomischung | [Aufzug, Konrad, Tanz, Rohr und Wasser](Phase05.md) | Signal und Spitzen in fünf Testmitschnitten geprüft | Linas Klopfzeichen, Ortung und Klicks auf der Brille prüfen |
| 30.12.2026 · 0.23 | Stereomischung | [Adelheid und Brutus](Phase04.md) | Schlüsselereignisse an tatsächlicher Position, Hund bei Annäherung. | Ortung in VR und Türdämpfung prüfen |
| 30.12.2026 · 0.22 | Stereomischung ohne Musik | [Sieben Ausschnitte](Phase03.md) | Spitzen von 4098 bis 10570 bei 16 Bit. Holz, Metall, Körner und Schlüssel getrennt hörbar. | Ortung, Hufe und Handbewegung auf Quest offen |
| 30.12.2026 · 0.21 | Stereoausgabe des gemeinsamen Mixers | R1, Stall, Kamin, Uhr, T4 | Türfilter und Drehung messbar, zwölf Schläge, keine Übersteuerung in den Stichproben | [Prüfung](Phase02.md) in der Quest offen |
| | Quest 2 · eingebaute Lautsprecher | Graben bis Windenraum | | |
| | Quest 2 · Kopfhörer | Adelheid und Standuhr | | |
| | Quest 2 · eingebaute Lautsprecher | T4 und Start | | |

**Stand 0.22** – Der Testlauf enthält keine Musik. Für einen späteren kurzen Einsatz sind die ersten 0,55 Sekunden reserviert. Bis Sekunde 0,65 ausblenden, damit Finns erste Texteinblendung ab 0,75 frei bleibt. Die Häkchen im Hörtest warten auf die persönliche Prüfung.

**Erster Umsetzungsschritt:** Den Weg vom Apfelbaum bis zur gesicherten Winde ohne Musik fertig vertonen. Erst wenn die Richtung der Bremse, die Bewegung des Torwärters und das Einrasten des Gatters eindeutig sind, die erste Musikfassung dazumischen.


### Hörprüfung 0.27 · Speiseaufzug und Hörrohr

Beim ersten Schließen der Schublade drei Schläge und die Antwort am Regal unterscheiden. Zwei kurze Schläge, die Erwiderung und das Zeichen mit Pause und langem Kratzen müssen räumlich zuzuordnen sein. Am Hörrohr dürfen die Krallen erst zu Mortimers Befehl einsetzen. Dialoge bleiben Texteinblendungen. Lokale Tonproben liegen in Windows/Phase05. Die Prüfung mit den Lautsprechern der Quest 2 steht aus.
