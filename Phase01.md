# Phase 01 · Bestandsprüfung am 30.12.2026

**Technisch geprüft · persönliche Quest-Abnahme offen.** [15 Spielansichten](Windows/Phase01/Uebersicht.jpg) · [Testlauf](Windows/Phase01/Pruefung.txt) · [Build und Regressionstests](Windows/Phase01/Build.txt)

Die ersten beiden Bildreihen zeigen den Lauf mit regulären Eingaben vom Spielbeginn bis zu Emmas Blick zurück. Danach folgen T2 von unten, beide Stege, Arbeitszimmer, Luke, Zugangsraum, Elektroniklabor, OP und Kontrolle. Die Bilder stammen aus der Windows-Vorschau mit den APK-Daten.

## 1 · Vorhandene Funktionen und Abgleich mit dem Storybook

| Bereich | Geprüfter Bestand | Fehlende Handlung und zuständige Phase |
|---|---|---|
| 1 · Brücke | Oskar nimmt den Pflücker auf, verstaut ihn, greift rechts, hakt ein und zieht mit den Freunden. Unterbrechen und weiterziehen funktioniert. | Schon der erste Zug bewegt die Brücke. Phase 03 benötigt den blockierten Versuch, Emmas Beobachtung, Steinwurf mit Wiederholung und gelöste Bremse. |
| 2 · Gatter | Finn und Oskar heben gemeinsam auf rund 98 cm. Emma kommt stehend nicht durch, kriechend schon. | Phase 03 ergänzt einseitiges Verkanten und akustische Rückmeldung. |
| 3 · Torzimmer | R2 ist verschlossen. Die mittlere Dose in R1 gibt direkt den Schlüssel frei. | Phase 03 bindet die Suche an Torwärter, Apfel und Ablenkung. |
| 4 · Winden | Die Antriebe sind getrennt. Loslassen hält sofort an. Der Durchgang wird überwacht. | Phase 03 ergänzt Rücklauf, Abfangen, bewusstes Einrasten und Zusammenkunft am Brunnen. |
| Figuren und Inventar | Y wechselt die drei Figuren auch während des Ziehens. Der Pflücker kann ins Inventar. In Obergeschossen, Keller und auf Treppen übernimmt die gewählte Figur aktuell dieselbe Position. | Phasen 03–04 benötigen weitere Gegenstände, unabhängige Positionen, fortbestehende Handlungen, sichere Rückgabe und Wiederaufnahme nach Rauswurf. |
| T2 | Eintritt aus R2, freie Sicht nach oben, zwei begehbare Stege ohne Treppe, Türen im 1. OG. | Phase 04 ergänzt Adelheids Route. Phase 07 ergänzt Ranke, Dachkammerzugang und regulären Schlüsselgewinn. |
| 9a · Uhr | Öffnen, Aufziehen, Zeiger verstellen, Pendel, zwölf Schläge und gespeicherter Zustand einschließlich ghostHour funktionieren. | Phase 07 ergänzt Schlüsselfund, Ablenkung Konrads und Theobalds Reaktion. |
| Keller | Luke, Abstieg, Stahltüren, Zelle, Labor und Kontrolle sind vorhanden. | Reguläre Freigaben fehlen. Phasen 06–08 liefern Brunnenschlüssel, T2-Schlüssel und Falltürmechanik. Phasen 09–11 verbinden Lina, Schatten, T4 und Start. |

## 2 · Neu implementiert

Der wiederholbare Test durchläuft den Einstieg über die Spielsteuerung ohne Positionssprünge oder Testinventar nach dem Start. Erst danach liest er die Rechte der Debug-Punkte aus, besucht T2 und zeichnet den Mixer auf. Er speichert in einem temporären Verzeichnis. Die persönliche F5-Datei bleibt erhalten. Keine neuen Rätsel vorgezogen.

## 3 · Korrekturen

Die beiden Helfer standen bei z = 10,55 m, zwei Zentimeter innerhalb des Sicherheitsbereichs. Dadurch blockierten sie selbst den Gatterfall und die anschließende Raumfreigabe. Nur beim ersten Loslassen sind die tatsächlich haltenden Helfer außerhalb des Kriechwegs ausgenommen. Nach Emmas Durchgang sinkt das Gatter vollständig, beide treten zurück. Die Windensicherung greift am selben Ort weiterhin. Die Windows-Vorschau zeigt Finns Text nun wie die Quest ab 0,75 s für fünf Sekunden, auch bei Wiederholung.

## 4 · Geänderte Dateien

- Quest/bridge.h und Quest/route_test.cpp für Freigabe und Gegenprobe.
- Windows/game.cpp und Windows/spiel.py für die Textzeit in der Vorschau. Windows/phase01_test.py und Windows/Phase01/ für Prüfung und Belege.
- AGENTS.md, Quest/AGENTS.md, Umsetzung.md, Klangkonzept.md und dieser Bericht.
- APK und abgeleitete Vorschau neu gebaut. Keine gestalterischen Änderungen, keine geänderten Raummaße, Pläne, Storyvorgaben, Shader oder Modelle.

## 5 · Ton und Musik

Keine neuen Klänge oder Musik. Finns „Kommt, lasst uns Lina retten.“ erscheint ausschließlich als Text. Die vorhandenen Sprachdateien sind im Spiel inaktiv. Die sieben vorhandenen Monoaufnahmen für Wind, drei Vogelrufe und drei Pferdelaute speisen den gemeinsamen Stereomixer. Die Uhr erzeugt ihre Signale im Programm. Hörproben und Messwerte stehen im [Klangkonzept](Klangkonzept.md). Interaktionen bis zur Winde, Stimmen, Raumdämpfung, T4 und Musik sind noch offen.

## 6 · Ausgeführte Tests

- [x] Regulärer Lauf bis zum Hof mit Handwechsel, Teilzug, erneutem Zug, zweimal Y, blockiertem Gehen, Kriechen, Fall und Rückzug. Zusätzlich getrennte Winden- und Raumtests.
- [x] 96 Versuche für Inventar, Handwechsel und Einhaken, Hindernisse, Figurenwechsel in fünf Zuständen, Sicherheitsbereich nach Loslassen, T1/T3, beide Stege in beiden Richtungen, Geländer, Türen, Keller und Wiederaufnahme.
- [x] 14 Startzustände auf Zugangsrechte geprüft. Nach Schlag sieben gespeichert, Hof geladen und Uhr wiederhergestellt. Es folgten genau die Schläge acht bis zwölf. Zwölf Einsätze auch im Tonsignal nachgewiesen.
- [x] 15 Vorschauansichten gesichtet, Mischerausschnitte abgehört, Stereo, Pegel und Ereigniszeiten geprüft. Je 600 Sekunden Hof und Bibliothek beschleunigt berechnet. Kein zehnminütiger subjektiver Hörtest.
- [ ] Persönliche Prüfung mit Quest-Controllern, Lautsprechern und Kopfhörern.

Wiederholen im Projektstamm mit Python ab 3.11 und der eingerichteten Windows-Umgebung.

```powershell
python Quest/build.py
Windows/build.cmd
python Windows/verify.py
python Windows/ambience_test.py
python Windows/phase01_test.py --bilder
```

## 7 · Build

Quest 2, native arm64-Entwicklungsfassung 0.20 (20), Paket de.castleofriddles.aussen. [Signierte APK](Quest/Burg-am-Graben.apk) mit geprüfter Signatur. Windows-Vorschau gebaut und gerendert. Vollständiger Abgleich von Welt, Texturen, Shadern und Quellen erfolgreich, Kennung 68d0ae908774.

SHA-256 der APK `18E09B38A96B1FAFA6D7CCC8D298810FDF9161029F838FD6B6568378D9F5F397`.

## 8 · Offene Punkte

Beim ersten Test zeigte ADB kein Gerät. Am 30.12.2026 um 16:36 Uhr wurde die APK auf der Quest 2 als Update installiert. SHA-256 auf dem Gerät stimmt mit dem Build überein. OpenXR erreichte VISIBLE und FOCUSED. Laufzeit unter Last, Bildruhe, echte Reichweiten, Komfort, Blickrichtung und Ton über die Quest-Ausgänge sind persönlich noch zu prüfen. Der gefundene Gatterfehler ist im technischen Nachtest behoben. Die oben beschriebenen Lücken erlauben derzeit Abkürzungen oder erfordern Debug-Rechte. Ein regulärer Durchlauf aller 21 Pflichträtsel ist noch nicht möglich.

## 9 · Persönlich testen

Auf der Quest den linken Stick mindestens 0,65 Sekunden drücken, mit dem Stick wählen und mit A bestätigen. Ein kurzer Druck ersetzt den eigenen Prüfpunkt. Auf Windows [Start.cmd](Windows/Start.cmd) öffnen und für den regulären Einstieg **1** wählen. F5 ersetzt den Prüfpunkt, F9 lädt ihn.

| Szene | Windows | Test und mitgebrachte Rechte |
|---|---|---|
| Spielbeginn | 1 | Keine Schlüssel. Zum Baum rechts, Pflücker mit Q aufnehmen, X verstauen, E rechts greifen, Öse anvisieren, mit Leertaste ziehen. Von Oskar zweimal Y zu Emma, mit C kriechen. Auf Quest den rechten Stick zum Kriechen drücken. Hinter dem Gatter zurückblicken. |
| Hof und Stall | 8 und F6 | Wind, Vögel und gelegentlich Pferde. Im Hof den Kopf drehen. 8 startet nach dem Gatterfall ohne Schlüssel. |
| T2 unten | 9 | R2 mit Windenschlüssel und geöffnetem Zugang. Seitlich in T2 gehen und hochblicken. Kein eigener T2-Startpunkt. |
| T2 oben | F10 ↔ F8 und H ↔ N | Lesestube ↔ Ankleide mit Schiebetüren, Ballsaal ↔ Rittersaal offen. F zum Bedienen. Keine Testschlüssel. |
| Arbeitszimmer | P | Aufziehschlüssel, 11:50 Uhr. Nah herangehen, F öffnen, F aufziehen, mit J vor und K zurück. Bei zwölf stoppen. Quest über Griffe bedienen. |
| Waffenkammer | F4 und Umschalt+4 | F4 ohne Kellerrechte gegen die verschlossene Luke testen. Umschalt+4 startet an der Luke mit allen drei Kellerrechten. |
| Untergeschoss | Umschalt+6 / +5 / +7 / +8 | Zugangsraum, Elektroniklabor, OP, Kontrolle. Wie an der Luke sind Lukenschlüssel, T4-Codewissen und Laborschlüssel gesetzt. Stahltüren mit F bedienen. Kein Uhren- oder Windenschlüssel. |

Die Raumstarts setzen den Einstieg bereits voraus. Diese Rechte belegen keine regulär gelösten Rätsel.

## 10 · Übergabe

Die Geräteprüfung von 0.20 ergab Rückmeldungen zu Brunnen, Türen, Standuhr und Adelheid. Nach technischer Korrektur begann Phase 02 mit bedingter Freigabe. [Nachtest und Stand 0.21](Phase02.md). Die verlinkte APK im Projektstamm unter Quest wird mit jedem Build aktualisiert. Die Prüfsumme in Abschnitt 7 gilt nur für die damalige 0.20.
