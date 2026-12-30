"""Development UI. Images are packaged from the build cache only."""
from PIL import Image, ImageDraw, ImageFont

def panels(folder):
    dark='#142225'
    gold='#ecc17a'
    white='#fff6df'
    def font(n,bold=False):
        return ImageFont.truetype('segoeuib.ttf' if bold else 'segoeui.ttf',n)
    def panel(h):
        image=Image.new('RGBA',(1024,h))
        draw=ImageDraw.Draw(image)
        draw.rounded_rectangle((5,5,1018,h-6),26,fill=dark,outline='#c09351',width=4)
        return image,draw
    rows=[('Spielstand laden','Platz 1'),
          ('Neu starten','Oskar · Zufahrt'),
          ('Apfelbaum','Oskar · vor dem Aufheben'),
          ('Ufer','Pflücker im Inventar'),
          ('Ufer','Pflücker rechts'),
          ('Gemeinsam ziehen','Bremse gelöst · beide bereit'),
          ('Brücke unten','Oskar · vor dem Tor'),
          ('Fallgatter','Emma · vor dem Anheben'),
          ('Innenhof','Emma · hinter dem Tor'),
          ('Schlafzimmer','R1-1 · Obergeschoss'),
          ('Ankleidezimmer','R2-1 · Obergeschoss'),
          ('Lesestube','R3-1 · Obergeschoss'),
          ('Bibliothek','R4-1 · Obergeschoss'),
          ('Kaminzimmer','R5-1 · Obergeschoss'),
          ('Arbeitszimmer','R6-1 · Aufziehschlüssel'),
          ('Prunkwaffen','R7-1 · Obergeschoss'),
          ('Gästezimmer','R8-1 · Obergeschoss'),
          ('Ballsaal','R1-2 / R2-2 · 2. Obergeschoss'),
          ('Rittersaal','R3-2 / R4-2 · 2. Obergeschoss'),
          ('Burgkapelle','R5-2 / R6-2 · 2. Obergeschoss'),
          ('Schatzkammer','R7-2 · 2. Obergeschoss'),
          ('Alchemistenkammer','R8-2 · 2. Obergeschoss'),
          ('Schmiede','R8 · Offene Hofseite'),
          ('Zugangsraum','UG · Schlüssel und Code'),
          ('Elektroniklabor','UG · R5'),
          ('OP','UG · R7 mit Lina'),
          ('Computerkontrollraum','UG · Konsole'),
          ('Bodenluke','R6 · Schlüssel und Code'),
          ('Ufersteine','Erster Zug blockiert'),
          ('Apfeldieb','Emma · Apfel am Stall'),
          ('Kontrollgang','Adelheid am Stall'),
          ('Brutus','Durchgang R8-2'),
          ('Brotprüfung','Torwärter · ohne Siegel'),
          ('Speiseaufzug','Küche · nach der Winde'),
          ('21. Gast','Gedeck liegt bereit'),
          ('Weiße Fahne','Laken hängt · Vorhang'),
          ('Tanz','Schwalbe und Fuß'),
          ('Hörrohr','T1 · vor der Kammer'),
          ('Siegel','Tafel · Einladung'),
          ('Wasserprobe','Drei Pokale und Krug'),
          ('Kupferglocke','Alchemistenkammer'),
          ('Luftprobe','Schmiede · Schlauch bereit'),
          ('Tauchgang','Hof · freie Rollenwahl'),
          ('Felsvorsprung','Unter Wasser'),
          ('Rückkehr','Schlüssel geborgen'),
          ('Pflücker · Finn','Ufer · vor dem Greifen'),
          ('Pflücker · Oskar','Ufer · vor dem Greifen')]
    pages=('menu','upper','treasury','patrol','dive')
    for mask in range(8):
        image,d=panel(840)
        d.text((54,52),'Spielmenü',font=font(46,True),anchor='lm',fill=white)
        d.text((966,54),'ENTWICKLUNG',font=font(27,True),anchor='rm',fill=gold)
        items=[('Weiterspielen','B · zurück zum Spiel'),('Neu starten','Von vorn · Spielstände bleiben'),
               ('Startpunkt wählen','Pflücker · Seite 5'),('Ton einstellen','Lautstärke')]
        for i in range(3):
            used=bool(mask&(1<<i))
            items += [(f'Platz {i+1} laden','Gespeichert' if used else 'Leer'),
                      (f'Platz {i+1} speichern','Überschreiben' if used else 'Neuer Spielstand')]
        for j,(title,info) in enumerate(items):
            y=135+j*70
            d.line((44,y-35,978,y-35),fill='#384749',width=2)
            d.text((62,y),title,font=font(35,True),anchor='lm',fill=white)
            d.text((964,y),info,font=font(29),anchor='rm',fill=gold if j<4 else '#dbdfd9')
        d.text((512,813),'Linker Stick ↑ ↓   wählen      A   bestätigen      B   zurück',font=font(26,True),anchor='mm',fill=white)
        image.resize((768,630),Image.Resampling.LANCZOS).save(folder/f'dev_home{mask}.png')
    for page,key in enumerate(pages):
        image,d=panel(840)
        d.text((54,52),'Entwicklung',font=font(46,True),anchor='lm',fill=white)
        d.text((966,54),f'STARTPUNKT   {page+1}/{len(pages)}',font=font(27,True),anchor='rm',fill=gold)
        for j,(title,info) in enumerate(rows[page*10:page*10+10]):
            y=135+j*70
            d.line((44,y-35,978,y-35),fill='#384749',width=2)
            d.text((62,y),title,font=font(34,True),anchor='lm',fill=white)
            d.text((964,y),info,font=font(30),anchor='rm',fill='#dbdfd9')
        d.text((512,813),'↑ ↓   wählen      ← →   Seite      A   starten      B   zurück',font=font(25,True),fill=gold,anchor='mm')
        image.save(folder/f'dev_{key}.png')
    for i,title in enumerate(('Gesamtlautstärke','Umgebung','Bewohner und Ereignisse','Sprache','Rätsel','Musik')):
        image,d=panel(840)
        d.text((54,52),title,font=font(43,True),anchor='lm',fill=white)
        d.text((966,54),f'TON   {i+1}/6',font=font(27,True),anchor='rm',fill=gold)
        for j,value in enumerate((100,90,75,60,50,40,30,20,10,0)):
            y=135+j*70
            d.text((65,y),f'{value} %',font=font(32),anchor='lm',fill=white)
            d.rounded_rectangle((236,y-8,946,y+8),8,fill='#384749')
            if value:d.rounded_rectangle((236,y-8,236+7.1*value,y+8),8,fill=gold)
        d.text((512,813),'← →   Gruppe       ↑ ↓   Pegel       A / B   übernehmen',font=font(25,True),fill=gold,anchor='mm')
        image.resize((512,420),Image.Resampling.LANCZOS).save(folder/f'dev_sound{i}.png')
    for key,title,line in [
        ('saved','PRÜFPUNKT GESPEICHERT','A öffnet die Spielstände'),
        ('loaded','PRÜFPUNKT GELADEN','A öffnet das Spielmenü'),
        ('error','SPEICHERN FEHLGESCHLAGEN','Prüfpunkt nicht ersetzt'),
        ('missing','KEIN LADBARER PRÜFPUNKT','A öffnet die Spielstände'),
        ('help','ENTWICKLUNG  ·  LINKER STICK','A öffnet das Spielmenü')]:
        image,d=panel(204)
        d.text((512,61),title,font=font(34,True),anchor='mm',fill=gold)
        d.text((512,137),line,font=font(40),anchor='mm',fill=white)
        image.save(folder/('dev_'+key+'.png'))
