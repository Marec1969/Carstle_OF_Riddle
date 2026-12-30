from pathlib import Path
from textwrap import wrap
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parent
rooms = {
7: ('OP','Stall',[
('OP-Bett mit Lina','Lina liegt im Patientenhemd auf bernsteinfarbenen Polstern. Zwei Gurte halten sie fest.'),
('Kopfbügel','Hinter dem Kopfbügel steht der Scannerbogen. Zwei Kabel führen zur Maschine.'),
('Messgerät','Der Monitor am Kopfende zeigt die Signale an.'),
('OP-Leuchte','Sechs Lichtfelder über dem Bett.'),
('Wandmonitor','Zweite Anzeige neben dem Bett.'),
('Durchgang','Der Weg von T4 zum Kontrollraum bleibt neben dem Bett frei.')]),
6: ('Zugangsraum','Waffenkammer',[
('Versteckte Bodenluke','Die verschlossene Luke im Boden der Waffenkammer liegt über dem freien Raummittelpunkt. Ihr Schlüssel liegt oben in T2.'),
('Stahltür zu T4','Die Sicherheitstür zur Burg ist mit einem Codeschloss gesichert. Das Schattenrätsel soll den Code liefern.'),
('Stahltür zum Elektroniklabor','Diese Sicherheitstür hat ein Schlüsselschloss. Der Schlüssel liegt am Brunnengrund.'),
('Wandkerzen','Brennende Kerzen in Wandhaltern geben warmes Licht. Der Raum bleibt ansonsten leer.')]),
5: ('Elektroniklabor','Bäckerei',[
('Elektronik-Arbeitsplatz','Helle, antistatische Arbeitsfläche mit integrierten Anschlüssen und bündigen Schubladen.'),
('Platinen','Mehrere bestückte Leiterplatten liegen lose auf der Arbeitsfläche.'),
('Lötstation','Station mit Lötkolben in einer Ablage und Messanzeigen über der Werkbank.'),
('Radioanlagen','Digitale Funkgeräte mit Displays und Bedienelementen an der gegenüberliegenden Wand.'),
('Künstliches Licht','Flächenleuchten und LED-Lichtbänder beleuchten den sauberen, fugenlosen Boden. Glatte Paneele verdecken das Mauerwerk bis in die Laibung zu R6.')]),
8: ('Computerkontrollraum','Schmiede',[
('Monitorwände','Hochauflösende, schmal gerahmte Displays bilden an drei Wänden zusammenhängende Bildflächen.'),
('Computer','Bündig eingebaute Rechner mit verdeckter Verkabelung sitzen entlang der Seitenwände.'),
('Bedienkonsole','Die zentrale Konsole ist auf die vordere Monitorwand ausgerichtet.'),
('Außerirdischer','Der Außerirdische sitzt vor der Konsole und blickt zum Eingang.'),
('Künstliches Licht','Indirekte LED-Linien und blendfreie Deckenfelder beleuchten die glatten Paneele und den makellos sauberen, fugenlosen Boden.')])}

ink='#304650'
steel='#8399a4'
light='#f9ffff'
blue='#49cee0'
wood='#99613e'
gold='#f4bb4a'

def box(x,y,w,h,c,r=0,stroke=ink,sw=1.6):
    draw.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>')

def dot(x,y,r,c,stroke=ink):
    draw.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="1.5"/>')

def path(d,c=ink,w=2):
    draw.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')

def label(x,y,t,size=17,c=ink,anchor='start',weight=400):
    draw.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>')

def pin(x,y,i):
    dot(x,y,13,accent,'white')
    label(x,y+5,i,14,'white','middle',700)

def door(x,code=False):
    box(x-6,155,12,90,steel)
    path(f'M{x} 157v86',light,1)
    box(x-10,161,20,22,ink,2)
    if code:
        for i in range(3):
            for j in range(3):
                dot(x-5+i*5,167+j*5,1.4,blue,'none')
    else:
        dot(x,170,4,gold,'none')
        path(f'M{x} 170v8',gold,3)

def candles(points):
    for x,y in points:
        dot(x,y,26,'#ffe5a0','none')
        dot(x,y,12,wood)
        dot(x,y,8,gold)
        dot(x,y,4,'#ffffe3','none')

def op():
    box(85,177,86,208,steel,8)
    box(90,182,76,198,'#f5c27b',6)
    box(78,373,100,8,steel,4)
    dot(128,334,14,wood)
    box(100,205,56,112,'#e3eff7',15)
    for y in (220,288):
        box(83,y-4,90,9,ink)
        for x in (83,168):box(x,y-5,6,11,'#cc5342')
    box(95,386,66,46,ink,6)
    for x in (116,140):
        path(f'M{x} 334 Q{x+(x-128)*2} 359 {x} 398',ink,3)
        dot(x,334,4,blue)
    dot(128,274,32,'none',blue)
    box(1,224,11,102,ink)
    for i,pt in enumerate([(130,187),(161,340),(128,409),(184,269),(32,277),(243,219)],1):
        pin(*pt,i)

def access():
    door(-10,True)
    door(530)
    candles([(100,21),(420,21),(100,379),(420,379)])
    draw.append('<rect x="210" y="150" width="100" height="100" fill="#fff3db" stroke="#984a22" stroke-width="3" stroke-dasharray="10 5"/>')
    label(260,228,'Luke EG',15,accent,'middle',600)
    for i,p in enumerate([(260,189),(23,200),(497,200),(139,24)],1):
        pin(*p,i)
    label(22,140,'T4',15,accent)
    label(498,140,'Labor',15,accent,'end')

def lab():
    box(6,66,85,382,light,6)
    for y in (105,161,207):
        box(21,y,53,35,'#147769',3)
        for k in range(3):
            box(26+k*16,y+8,9,17,ink)
            dot(30+k*16,y+29,2,gold,'none')
    box(17,310,55,49,ink,5)
    box(23,316,43,14,blue,2)
    dot(31,344,6,steel)
    path('M51 354Q77 410 42 423L38 410')
    box(25,371,39,34,steel,4)
    path('M37 408L55 361',ink,6)
    path('M55 361L60 348',steel,3)
    for y in (85,188,291):
        box(325,y,70,95,ink,4)
        box(334,y+9,27,75,'#17576c',2)
        for j in range(6):
            path(f'M339 {y+20+j*10}h{7+(j*7)%12}',blue,3)
        for j in range(3):
            dot(378,y+21+j*26,8,steel)
    draw.append('</g>')
    for i,p in enumerate([(49,82),(110,179),(111,336),(304,231),(239,443)],1):
        pin(520-p[1],p[0],i)

def control():
    for x in (47,125,203,281):
        box(x,6,73,23,ink,3)
        box(x+3,19,67,7,blue,1)
    for x in (6,369):
        for y in (49,127,205):
            box(x,y,25,73,ink,3)
            box(x+(15 if x==6 else 3),y+3,7,67,blue,1)
        for y in (312,388):
            box(x if x==6 else 334,y,60,70,ink,4)
            for k in range(5):
                box((x if x==6 else 334)+6,y+6+12*k,48,9,steel)
                dot((x if x==6 else 334)+12,y+10+12*k,2,blue,'none')
    box(90,148,220,72,ink,14)
    for x in (102,171,240):
        box(x,158,58,27,'#27879e',4)
        path(f'M{x+7} 171h42',blue,3)
    box(164,191,72,19,steel,3)
    box(156,247,88,92,ink,20)
    box(164,250,72,16,steel,6)
    dot(200,280,29,'#97c19e')
    for x in (188,212):
        dot(x,296,6,ink)
    for i,p in enumerate([(200,52),(87,343),(200,126),(263,282),(239,443)],1):
        pin(*p,i)

for n,(name,above,items) in sorted(rooms.items()):
    modern=n!=6
    accent='#006c83' if modern else '#90461f'
    w,h=(400,520) if n>=7 else (520,400)
    floor='#e8f4fa' if modern else '#eee4cf'
    draw=[f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1260 891" font-family="Segoe UI, sans-serif"><title>{name} · Keller unter R{n}</title>']
    box(0,0,1260,891,'#f6fbfe' if modern else '#faf8f1',0,'none')
    label(48,46,f'BURG FALKENSTEIN    /    UG     •     UNTER R{n}   –   {above.upper()}',15,accent,weight=700)
    label(46,102,name,42,ink,weight=600)
    label(1210,94,'Einzelplan    /    1 : 25 auf A3',18,ink,'end')
    path('M48 128H1210 M756 161V795 M48 829H1210','#b3c5c6',1)
    draw.append(f'<g transform="translate({394-w*.6} {475-h*.6}) scale(1.2)">')
    box(-18,-18,w+36,h+36,ink)
    box(0,0,w,h,floor)
    if n>=7:
        for y in ([0,h] if n==7 else [h]):
            box(155,y-19,90,38,floor,0,'none')
        for x in (132,258):
            box(x,69,9,382,light,4,'#a1dfed',2)
        label(200,490,'T4' if n==7 else 'OP',14,accent,'middle')
        if n==7:
            label(200,30,'Computerkontrollraum',14,accent,'middle')
    else:
        for x in ([-10,530] if n==6 else [-10]):
            box(x-10,155,20,90,floor,0,'none')
    if n==5:
        door(-10)
        draw.append('<g transform="translate(520 0) rotate(90)">')
        for x in (132,258):box(x,69,9,382,light,4,'#a1dfed',2)
        lab()
    else:{6:access,7:op,8:control}[n]()
    draw.append('</g>')
    label(796,176,'AUSSTATTUNG UND ZUGÄNGE',15,accent,weight=700)
    y=219
    for i,(title,desc) in enumerate(items,1):
        pin(809,y-6,i)
        label(836,y,title,19,ink,weight=650)
        for line in wrap(desc,45):
            y+=22
            label(836,y,line,16)
        y+=43
    assert y-43 < 825, (n,y)
    label(48,865,'Lichte Maße   4,00 × 5,20 m     /     20,8 m²     •     Möblierung schematisch',16)
    label(1210,865,'QUEST 2    /    UG',14,accent,'end',650)
    svg='\n'.join(draw+['</svg>'])
    ET.fromstring(svg)
    base=root/f'R{n}-UG'
    base.with_suffix('.svg').write_text(svg,encoding='utf-8')
    md=f'# {name} · unter R{n} ({above})\n\n[Einzelplan]({base.name}.svg) · [Kellergrundriss](../../2D-Pläne/Burggrundriss-04-UG-Kellergeschoss.svg) · [Storybook](../../Storybook.md)\n\nQuest-Entwicklungsstand · 20,8 m²\n'
    if modern:
        md+='\nModernste Technik, makellos saubere Oberflächen und ausschließlich künstliche Beleuchtung. Keine sichtbaren Burgmauern, historischen Beschläge oder mittelalterlichen Materialien.\n'
    for title,desc in items:
        md+=f'\n## {title}\n\n{desc}\n'
    base.with_suffix('.md').write_text(md,encoding='utf-8')
