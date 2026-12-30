"""Stable save IDs shared by Quest hand meshes, input and captions. Append only."""
items=[
 ('Empty','Hände frei'),('IronKey','Eiserner Schlüssel'),('Pole','Apfelpflücker'),
 ('Apple','Apfel'),('Knife','Messer'),('Board','Holzbrett'),('Roll','Brötchen'),
 ('Mug','Becher'),('Cord','Vorhangkordel'),('Letter','Brief an Lina'),
 ('Stamp','Brotstempel'),('Charcoal','Zeichenkohle'),('Bread','Brot'),
 ('Reply','Linas Antwort'),('Swallow','Schwalbe'),('Sheet','Weißes Laken'),
 ('Foot','Messingfuß'),('DancePlan','Tanzplan'),('Invite','Einladung mit Siegel'),
 ('Silver','Silberpokal'),('BirdCup','Schwalbenpokal'),('Gold','Goldpokal'),
 ('Jug','Wasserkrug'),('Cylinder','Messinghülse'),('Confession','Geständnis'),
 ('Bell','Kupferglocke'),('Hose','Luftschlauch'),('Weight','Eisengewicht'),
 ('Harness','Pferdegeschirr'),('HatchKey','Schlüssel zur Bodenluke'),('DungeonKey','Schlüssel zum Elektroniklabor')]
labels=['Inventar   ·   '+label+'     X / B weiter     Griff wählen' for _,label in items]
labels+=['Inventar leer','Das passt hier nicht. X oder B öffnet das Inventar.']

labels += ['Am Zugbrückenraum den Schlüssel ans Schloss führen.',
           'Schlüssel ans Schloss führen oder Abzug drücken.',
           'Die Tür ist verschlossen. Der Schlüssel fehlt.',
           'Zugbrückenraum aufgeschlossen.']
