# Zimmerpläne für Burg Falkenstein

[Alle 21 Pläne ansehen](index.html)

Jedes SVG enthält eigene Ebenen für Mauerwerk, Raster, Möbel, Fundorte und Beschriftung. Die drei großen Säle im zweiten Obergeschoss belegen je zwei Raumnummern. Die Maße stehen in Metern. Mit Blick vom Hof zur Außenwand liegt der Nullpunkt an der linken inneren Ecke der Außenwand. X wächst nach rechts, Y zum Hof. Möbelkoordinaten bezeichnen den Mittelpunkt.

Die Raumdaten stehen in `raeume.json`. `python plaene.py` erzeugt die Einzelpläne und die Übersicht. Manuelle SVG-Änderungen vor dem nächsten Lauf in die Raumdaten übernehmen. Das Windows-Build erzeugt daraus auch die Szene. Die Zuordnung neuer Möbeltypen und Gegenstände zur 3D-Geometrie erfolgt in `Spielwelt/rooms.py`. Der Abgleich mit den Geschossplänen und den Spielregeln bleibt ein eigener Prüfschritt.

## Raumbeschreibungen

- [R1 · Torzimmer](R1.md) mit kleinem Regal und Dosen, Tisch, zwei Stühlen, Arbeitsplatte und dem Schlüssel zum Zugbrückenraum.

- [R2 · Zugbrückenraum](R2.md) mit getrennten Winden für Fallgatter und Zugbrücke.

- [R3 · Burgküche](R3.md) mit offenem Kamin, Kessel, Vorräten und Küchenwerkzeugen.
- [R4 · Speisekammer](R4.md) mit sechs Deckenhaken und vier Vorratsregalen.
- [R5 · Bäckerei](R5.md) mit Steinbackofen, Knettisch, Backbrettern und zwei Regalen.
- [R6 · Waffenkammer](R6.md) mit drei Plattenrüstungen und acht Waffenständern.
- [R7 · Stall](R7.md) mit offener Front, zwei Pferden, Trog und Ballen.
- [R1-1 · Schlafzimmer](R1-1.md) mit Doppelhimmelbett, zwei Nachtschränken, Frisierkommode und Waschbecken.
- [R2-1 · Ankleidezimmer](R2-1.md) mit Standspiegel, zwei Samthockern, vier Kleidern und drei Anzügen.
- [R3-1 · Lesestube](R3-1.md) mit Lehnsessel, Beistelltisch, zwei Stühlen, Spirituosenregal und drei Gemälden.
- [R4-1 · Bibliothek](R4-1.md) mit drei Bücherregalen, Dielenboden und drei Wandleuchtern.
- [R5-1 · Kaminzimmer](R5-1.md) mit offenem Kamin, zwei Samtsesseln, Wollteppich und Wandteppichen.
- [R6-1 · Arbeitszimmer](R6-1.md) mit Sekretär, Ledersessel und kleiner Anrichte.
- [R7-1 · Waffenkammer](R7-1.md) mit Prunkrüstungen, zwei Schwertvitrinen, Kronleuchter und vier Gemälden.
- [R8-1 · Gästezimmer](R8-1.md) mit Doppelbett, Waschtisch, Wasserkrug und Wäscheschrank.

Die Beschreibungen werden aus dem Feld `description` in `raeume.json` erzeugt. Die [Übersicht](index.html) zeigt sie zum Aufklappen unter dem jeweiligen Geschoss. Für Räume ohne bestätigte Einrichtung bleiben die Ebenen frei.

## Wendeltreppen und Hof

Die beiden Türbögen je Zugang an T1 und T3 zeigen den Schwenkbereich der schmalen Flügel im Turm. Auf jedem der drei Geschosse führen vier Türen von den angrenzenden Räumen zu den Treppenabsätzen. Im Erdgeschossplan markieren kleine Kreise die Laternenhaken, gefüllte Kreise die vorhandenen Laternen und braune Trommeln die zwei Lastenwinden.

## Boden- und Wandmaterialien

Im Hof liegen dunkle, leicht gewölbte Granit-Katzenköpfe in versetzten Reihen. Helle Sandsteineinfassungen heben Türen und Fenster vom Mauerwerk ab. Die Raumpläne nennen unter den Raumdaten den Belag aus `floorFinish`. Derselbe Wert steuert im Quest-Build Verlegemuster, Farbton und Format.
