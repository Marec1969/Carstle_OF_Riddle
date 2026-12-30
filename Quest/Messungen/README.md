# Quest 2 · Vergleich der Renderverfahren am 30.12.2026

Die fünf Läufe enthalten jeweils drei Durchgänge durch sechs Ansichten. Die Reihenfolge wechselt vorwärts, rückwärts, vorwärts. Jede Ansicht bekommt zwölf Bilder zum Aufwärmen. Danach misst der Test 48 Stereopaare mit derselben kleinen seitlichen Kamerabewegung. Pro Variante sind das 864 Messungen. Gerät und Grafiktreiber sind für alle Varianten gleich. GPU-Takt und Temperatur wurden nicht fixiert.

## Ergebnisse auf der Quest ohne VR-Ausgabe

Alle Zeiten in Millisekunden pro Stereopaar einschließlich CPU-Arbeit und Warten auf die GPU mit `glFinish`. Das 95. Perzentil ist die Zeit, innerhalb derer 95 Prozent der Messungen abgeschlossen waren. Die Ergebnisse eignen sich zum Vergleichen der Varianten. Sie lassen sich wegen der Synchronisation, der fehlenden VR-Ausgabe und der unterschiedlichen Taktregelung nicht direkt in OpenXR-Bildraten umrechnen.

| Änderung gegenüber der vorherigen Zeile | Median | 95. Perzentil |
|---|---:|---:|
| [A · Renderer 0.7](A07.csv) | 18,35 | 23,69 |
| [B · Materialspezifische Shader erweitert, Gesichts- und Lichtberechnung begrenzt](BShader.csv) | 15,49 | 20,01 |
| [C · Kompaktere Geometrie, gemeinsame Geländepunkte](CMesh.csv) | 15,50 | 19,96 |
| [D · Texturfilter an Weg und Holz, weichere Schatten am Graben](DFilter.csv) | 15,66 | 20,94 |
| [E · Kameradaten beim Zeichnen setzen, unsichtbare Figuren überspringen](ECamera.csv) | 15,61 | 21,05 |

| Blickwinkel | A Median | E Median | E 95. Perzentil |
|---|---:|---:|---:|
| Start | 16,42 | 15,75 | 20,00 |
| Wald | 10,26 | 10,13 | 11,08 |
| Apfelbaum | 17,97 | 13,57 | 16,91 |
| Ufer | 18,61 | 15,97 | 20,09 |
| Gemeinsames Ziehen | 19,34 | 17,23 | 21,64 |
| Tor | 20,87 | 13,39 | 16,57 |

Die größte Zeitersparnis brachte B. Mit C sinkt die Zahl gespeicherter Eckpunkte von 352.928 auf 288.068. Der Vertexpuffer schrumpft um 4.639.504 Byte. Die Positionen bleiben in voller Genauigkeit. D kostet vor allem am Ufer etwas Zeit, verbessert aber die sichtbare Schattenkante. Die sechs aufgenommenen Bilder des linken Auges aus D und E waren bytegleich. Die kleinen Zeitunterschiede zwischen diesen Läufen sind kein belastbarer Geschwindigkeitsgewinn. E spart wiederholte Treiberabfragen und behält deshalb den Vorzug. Das gemeinsame Ziehen ist der erste Kandidat für weitere Lasttests.

[Gerätebilder vor der Filteränderung](CMesh.png) · [Gerätebilder danach](DFilter.png)

Oben von links nach rechts sind Start, Wald und Apfelbaum zu sehen, unten Ufer, Ziehen und Tor. Die Bilder stammen aus dem Test ohne Headset-Ausgabe. Für eine Beurteilung von Flimmern in Bewegung ist eine Sichtprüfung in der Brille erforderlich.

## OpenXR-Spieltest mit 0.8

Im [120-Sekunden-Protokoll](OpenXR08_120s.csv) von 10:25:05 bis 10:27:04 Uhr auf der Quest 2 lag die Ausgabe im Mittel bei 71,79 von 72 Bildern/s. VrApi meldete 48 wiederverwendete Bilder. Die App-Zeit betrug im Mittel 10,10 ms, das 95. Perzentil der Sekundenwerte 12,72 ms und der höchste Sekundenwert 14,04 ms. Über einzelne Bildspitzen geben diese aggregierten Werte keine Auskunft. Beide Augen wurden mit 1440 × 1584 und vierfacher Kantenglättung gerendert.

Der Spielprozess meldete das Aufnehmen um 10:25:46, das Einhaken um 10:26:04, den Beginn der Absenkung um 10:26:06 und die Freigabe um 10:26:09. Von 10:26:10 bis 10:26:17 entfielen 35 der 48 wiederverwendeten Bilder auf nur acht Sekunden. Die niedrigste Ausgabe war 66 Bilder/s. Die Blickrichtung wurde dabei nicht protokolliert. Der zeitliche Zusammenhang belegt noch keine Ursache. Für den nächsten Vergleich die abgesenkte Brücke vom Ufer und direkt auf den Bohlen mit beiden Begleitern und sichtbaren Händen ergänzen.

Die kürzeren CSV-Dateien zur VR-Ausgabe sind überlappende Ausschnitte derselben Sitzung. Die Minute aus 0.7 ohne kontrollierte Blickrichtung ist kein direkter Vergleich. Persönliche Sichtprüfung und Dauertest bei erwärmtem Gerät stehen aus.

## Wiederholen

1. Im Ordner Quest mit `python world.py` die passenden Spieldaten erzeugen. Android SDK, NDK, OpenXR-Header und Python wie im [Build](../README.md) verwenden.
2. Spiel schließen, eine Quest per ADB verbinden und `python benchmark.py Vergleich01` starten. Ein eigener temporärer Geräteordner enthält nur den Test und die Assets. Das Skript entfernt ihn danach. Es schreibt die Messungen nach Messungen/Vergleich01.csv und sechs rohe RGBA-Bilder mit je 1440 × 1584 Pixeln nach %LOCALAPPDATA%/BurgVR/Vergleich01.rgba. Die frühesten Läufe A und B haben keine Bildaufzeichnung. Die aktuelle Version reproduziert die Methode mit dem jeweils aktuellen Code.
3. Separat die passende APK starten. Für eine Minute ohne Unterbrechung spielen, danach `python metrics.py Spiel01 60` aufrufen. Das Skript liest nur die vorhandenen Sekundenprotokolle des aktuellen Spielprozesses. Für den Langzeittest wiederholt protokollieren. Blickrichtung, Controlleraktivität, sichtbares Flimmern und Testdauer separat festhalten.
4. Zum Vergleich die Sicht auf den Ring, das gemeinsame Ziehen, das Ufer und die Baumkrone jeweils wiederholen. Auf die vom System erneut verwendeten Bilder und die schlechtesten Abschnitte achten. Messungen mit Start oder Fokuswechsel separat betrachten.

## Technische Quellen und Entscheidungen

- [Meta zu mobilen Grafikchips](https://developers.meta.com/vr/documentation/unity/gpu-improved-algorithms/) und [Khronos zur direkten MSAA-Ausgabe](https://registry.khronos.org/OpenGL/extensions/EXT/EXT_multisampled_render_to_texture.txt) begründen die Beibehaltung von vierfacher Kantenglättung ohne zusätzlichen Kopierdurchgang.
- [Android zu Vertexdaten](https://developer.android.com/games/optimize/vertex-data-management) und [Texturfiltern](https://developer.android.com/games/optimize/textures) stützen die kompakteren Attribute und den gezielten Einsatz der anisotropen Filterung.
- [Meta zu VrApi-Messwerten](https://developers.meta.com/vr/blog/ovr-metrics-tool-vrapi-what-do-these-metrics-mean/) erläutert den Unterschied zwischen Bildrate und wiederverwendeten Bildern. [Reduzierte Randauflösung](https://developers.meta.com/vr/essentials/fixed-foveated-rendering/) bleibt eine Option für einen separaten Vergleich. Sie wurde wegen der Priorität der Kantenschärfe nicht aktiviert.
