# Castle of Riddles · Sprache und Spracheinstellungen

Zehn Sprechrollen verwenden neun gespeicherte Grundstimmen. Die ausgewählte WAV-Datei jeder Rolle ist das Hörmuster für neue Dialoge. Die Zuordnung gilt für die Produktion. Das Spiel lädt diese Sammlung noch nicht.

## Besetzung

| Rolle | Aktuelle Hörprobe | Spielweise |
|---|---|---|
| [Finn](Finn/Spracheinstellung.md) | [„Lass uns Lina retten!“](Finn/Sprache.wav) | Jung, nah und entschlossen. Den ganzen Gedanken in einem Atemzug an einen Freund richten. |
| [Oskar](Oskar/Spracheinstellung.md) | [„Uns fehlt die Burg darüber.“](Oskar/Sprache.wav) | Ruhiger junger Bariton, trockener Witz, gelassene Beobachtungen. |
| [Emma](Emma/Spracheinstellung.md) | [„Finn, wir brauchen noch mal den Pflücker.“](Emma/Sprache.wav) | Jung, hell, zupackend. Kurzer Impuls, dann flüssig weiter. |
| [Lina](Lina/Spracheinstellung.md) | [„Ich kann ihn nicht mehr lange im Kreis fliegen lassen.“](Lina/Sprache.wav) | Weich und persönlich, etwas erschöpft und trotzdem gut verständlich. |
| [Torwärter](Torwaerter/Spracheinstellung.md) | [„Finger weg von meinen Dosen!“](Torwaerter/Sprache.wav) | Alt, tief und etwas kratzig. Kurze bestimmende Warnung mit trockenem Nachdruck. |
| [Freiherr Konrad](Konrad/Spracheinstellung.md) | [„Wer speist denn hier ohne Stuhl?“](Konrad/Sprache.wav) | Kultivierter Bassbariton, pedantisch, ernsthafte Verwunderung. |
| [Freifrau Adelheid](Adelheid/Spracheinstellung.md) | [„Konrad? Hast du für dieses Jahr einen neuen Turm bestellt?“](Adelheid/Sprache.wav) | Klare, tragende Stimme. Vornehm, bestimmt und trocken ironisch. |
| [Magister Mortimer](Mortimer/Spracheinstellung.md) | [„Seit sieben Jahren bringe ich diesem Kessel das Sprechen bei.“](Mortimer/Sprache.wav) | Quirliger, exzentrischer Tenor. Temperamentvoll und leicht verzweifelt. |
| [Sir Theobald](Theobald/Spracheinstellung.md) | [„Ich kann ja nicht einmal meinen eigenen Schatten erschrecken.“](Theobald/Sprache.wav) | Sehr hohe, federleichte Kopfstimme. Jung, liebenswert, leicht gekränkt und verspielt. |
| [Außerirdischer](Alien/Spracheinstellung.md) | [„Krrá vek! Die Rakete … schiri tak … stellt jedes Mal eine andere Frage.“](Alien/Sprache.wav) | Bewusst fremdartiger Rhythmus, abrupte Tonhöhenwechsel, kurze erfundene Silben. |

## Einen neuen Satz produzieren

1. In [Stimmen.json](Stimmen.json) die Rolle auswählen. Den Wortlaut aus dem aktuellen Projekt-Storybook übernehmen. Eine eigene Zeile pro Figur, Szene und Variante anlegen.
2. Die gespeicherte Stimme über ihre ID im zugehörigen Sound-Arbeitsbereich abrufen. Ist sie nicht verfügbar, die Neubesetzung vorher abstimmen. Ein Textprofil allein liefert keine identische Stimme.
3. Für Sound `extend_audio` die gleiche `voice_id` verwenden. Die Spielanweisung aus `regie_neuer_satz` für die Szene anpassen. Sprache `de`, ausschließlich den gewünschten Text in `transcript`, Sprechzeit und Ende neu festlegen. Jede Rolle einzeln trocken aufnehmen.
4. Rohaufnahme anhören. Wörter, Namen, S-Laute und vollständige Endsilben prüfen. Erst dann eine Kopie schneiden. Die Zeiten der alten Probe niemals auf neue Sätze übertragen.
5. Aus diesem Ordner beispielsweise `python stimmfilter.py Theobald Eingang.wav Ausgang.wav` ausführen. Erforderlich sind Python, numpy, scipy und soundfile. Die Eingabe ist eine Aufnahme mit 48 kHz. Die Ausgabe braucht einen neuen Dateinamen. Der Filter erzeugt keine Sprache. Er setzt Pegel und Randblenden und wendet bei Torwaerter, Theobald und Alien die Rollenbearbeitung an.
6. Bearbeitete Zeile direkt neben dem Hörmuster abspielen. Lautheit angleichen und den gesamten Satz bis zum letzten Wort prüfen. Bei Alien die Tonhöhenbewegung für längere Sätze nach Gehör anpassen. Bei Theobald später im Spiel keinen zweiten starken Hall hinzufügen.
7. Erst nach Freigabe mit Untertiteln, Spielauslöser und räumlicher Wiedergabe in die Quest-Fassung übernehmen. Der Ordner Sprache bleibt Produktionsmaterial. Für die Wiedergabe werden nur die fertigen Sprachdateien benötigt.

## Grenzen und Entscheidungen

- Die Stimm-IDs wurden im aktuellen Arbeitsbereich erfolgreich abgefragt. Sie verweisen auf gespeicherte Stimmen. Ein kopierter Ordner enthält kein offline ausführbares Sprachmodell.
- Theobald und der Torwärter teilen eine Grundstimme. Die hohe verspielte Kopfstimme beziehungsweise der tiefe raue Vortrag müssen schon bei der Aufnahme entstehen.
- Finn spricht im ausgewählten Muster „Lass uns Lina retten!“ ohne „Kommt“. Die alte Dialogdatei im Spiel bleibt bis zur Integration unverändert.
- Der Torwärter verwendet die korrigierte Fassung „Dosen“. „Fräulein“ ist nur in der Rohaufnahme enthalten. Für neue Sätze gilt die inhaltliche Vorgabe der jeweiligen Szene.
- Stimmfarbe und Regie sind wiederverwendbar. Betonung, Sprechtempo und Aussprache können bei jeder Erzeugung schwanken. Vor einer Serienproduktion je Rolle mindestens einen weiteren Satz im Dialog prüfen.
- Die IDs sind arbeitsbereichsbezogen. Vor einer externen Veröffentlichung der Produktionsdateien prüfen, welche Informationen mitgegeben werden sollen.
