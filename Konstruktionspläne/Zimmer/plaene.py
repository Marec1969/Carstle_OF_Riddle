"""Generate individual room sheets from the same metres used in Spielwelt."""
import json,html
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parent
rooms=json.loads((root/'raeume.json').read_text('utf8'))
floors=['Erdgeschoss','1. Obergeschoss','2. Obergeschoss']
ink='#243e40';teal='#216864';gold='#92502a';paper='#faf8f1'
phase5={
  "R3": [
    "Messer und Speiseaufzug",
    "Das Küchenmesser liegt in der Schublade auf der Seite zum Vorratsregal. Die bewegliche Gemüseablage verdeckt den Aufzug. Am Brett finden sich Schale, Stempel und später Linas Antwort.",
    [
      3.04,
      1.89
    ],
    [
      4.91,
      0.73
    ]
  ],
  "R5": [
    "Holzbrett, Brötchen und Brot",
    "Brett und fertiges Brötchen kommen aus dem Gebäckregal. Auf dem Knettisch wird der Laib gestempelt und nach dem Backen gefüllt.",
    [
      0.25,
      2.92
    ],
    [
      3.76,
      2.71
    ]
  ],
  "R8": [
    "Zeichenkohle im Trog",
    "Ein Stück Zeichenkohle aus dem Holzkohletrog dient Lina zum Antworten.",
    [
      4.04,
      0.59
    ]
  ],
  "R3-1": [
    "Becher für den zusätzlichen Gast",
    "Im unteren Fach des Spirituosenregals steht ein einzelner Becher.",
    [
      3.65,
      0.36
    ]
  ],
  "R5-1": [
    "Zuruf und Wachs am Kamin",
    "Der Zuruf erfolgt am Übergang zum Arbeitszimmer. Am offenen Feuer wird der Verschluss des Axtpokals erwärmt.",
    [
      2.6,
      0.61
    ]
  ],
  "R6-1": [
    "Briefbogen, Feder und Tinte",
    "Konrad bewacht den Sekretär und die Standuhr. Der Brief an Lina wird am Sekretär geschrieben.",
    [
      2.49,
      0.78
    ]
  ],
  "R1-1": [
    "Versteck hinter dem Vorhang",
    "Ein Freund wartet auf der zum Ankleidezimmer gewandten Seite des Himmelbetts auf Adelheids Kontrollgang.",
    [
      3.65,
      1.29
    ]
  ],
  "R2-1": [
    "Riegel, Messingfuß und Stickerei",
    "An der Kleiderstange löst sich der Fuß. Zwei Samthocker und der große Spiegel dienen zum Lesen des Tanzplans.",
    [
      2.15,
      0.49
    ],
    [
      4.88,
      1.8
    ]
  ],
  "R8-1": [
    "Laken am Fenster und Wasserkrug",
    "Das Laken aus dem Schrank wird neben dem Bett eingeklemmt. Der gefüllte Wasserkrug und das Becken am Waschtisch gehören zur Wasserprobe.",
    [
      3.65,
      0.12
    ],
    [
      0.93,
      0.63
    ]
  ],
  "R7-1": [
    "Pokale auf den Königsporträts",
    "Das Schwertporträt zeigt den silbernen Prankenfuß. Das Axtporträt zeigt die goldenen Henkel.",
    [
      0.25,
      1.08
    ],
    [
      0.25,
      2.52
    ]
  ],
  "R1-2-R2-2": [
    "Kordel, Windrose und Einladung",
    "Der Vorhang auf der Seite von T1 trägt die Kordel. Die Windrose sitzt im Saalzentrum. Das mittlere hofseitige Bild der Tänzerin verbirgt die Einladung.",
    [
      0.68,
      3.54
    ],
    [
      5.4,
      1.8
    ],
    [
      5.4,
      3.53
    ]
  ],
  "R3-2-R4-2": [
    "21. Gedeck, Siegel und drei Pokale",
    "Das zusätzliche Gedeck steht am Kaminende abseits des Läufers. Das Siegel passt bei der Gastgeberin am fünften Platz der Außenwandseite. Die Pokale stehen in der Tischmitte.",
    [
      2.04,
      1.8
    ],
    [
      5.5,
      1.52
    ],
    [
      5.5,
      1.8
    ]
  ],
  "R8-2": [
    "Hörrohr und Protokoll",
    "Das Hörrohr verbindet den Absatz von T1 mit dem Kessel. Brutus wechselt vom Durchgang zum Protokollbuch, sobald Mortimer ihn ruft.",
    [
      2.6,
      0.68
    ],
    [
      2.54,
      1.64
    ]
  ],
  "R7-2": [
    "Drei Pokale unter 42 Gefäßen",
    "Im dritten Fach von unten stehen auf den beiden langen Regalen der Prankenfuß und der Schwalbenpokal. Das kurze Regal trägt den Axtpokal.",
    [
      2.59,
      0.39
    ],
    [
      2.78,
      3.21
    ],
    [
      0.34,
      2
    ]
  ]
}
dive_points={
    'R7': [('Zuggeschirr bei den Heuballen',4.56,.68),('Riegel der Seitenpforte',2.60,2.184)],
    'R8': [('Blasebalg für die Luftleitung',1.05,.72),('Eisengewicht mit Öse',rooms['R8']['weight']['x'],rooms['R8']['weight']['y'])],
    'R8-2': [('Kupferglocke hinter der Tür',4.88,2.62),('Schlauch mit Fischzeichen',5.01,2.97)]
}
links=[]
for key,r in rooms.items():
    bridge=rooms['R2']['shaft']['walkway']
    level=r['floor']; w=r['width']; d=r['depth']
    s=min(114,754/(w+.8),791/(w+1.8),824/(w+2.0)) if any(a in ('T1','T3') for a in r['passages']) else min(114,754/(w+.8))
    X=448-w*s/2;Y=431-d*s/2
    # Fixed setting-out line for furnishings at wing coordinate 9.80 m.
    datum=431-1.8*s
    wall=(4.4-d)/2
    data=[]
    add=data.append
    def text(x,y,label,size=16,color=ink,weight=400,anchor='start'):
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(label)}</text>')
    def line(path,color=teal,sw=1.3):
        add(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{sw}"/>')
    def rect(x,y,a,b,color):
        add(f'<rect x="{x}" y="{y}" width="{a}" height="{b}" fill="{color}"/>')
    def m(v):return f'{v:.2f}'.replace('.',',')
    label=key.replace('-R',' + R')
    name=r['name']
    add(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="420mm" height="297mm" viewBox="0 0 1260 891"><title>{label} · {name}</title><style>text{{font-family:Segoe UI,Arial,sans-serif}}</style>')
    def layer(id,title):
        add(f'<g id="{id}" inkscape:groupmode="layer" inkscape:label="{title}">')
    layer('sheet','Planrahmen')
    rect(0,0,1260,891,paper)
    text(44,40,'BURG FALKENSTEIN     /     '+floors[level].upper(),15,teal,650)
    text(42,95,name,43,ink,600)
    text(1215,91,label,32,teal,600,'end')
    line('M42 121H1218 M856 146V770 M42 790H1218','#91a79c')
    text(451,151,'A U S S E N S E I T E',13,teal,600,'middle')
    text(451,752,'I N N E N H O F' if not level else 'H O F S E I T E',13,teal,600,'middle')
    add('</g>')
    layer('walls','Mauerwerk und Öffnungen')
    add(f'<g transform="translate({X} {Y}) scale({s})">')
    rect(-.4,-wall,w+.8,d+2*wall,'#374e4f')
    rect(0,0,w,d,'#eee4cf')
    for y,centers in [(-wall/2,r['outer']),(d+wall/2,r['court'])]:
        for x in centers:
            rect(x-.25,y-wall/2-.001,.5,wall+.002,'#d4f1f3')
            line(f'M{x-.25} {y-.042}h.5 M{x-.25} {y+.042}h.5','#226174',.02)
    for i,adj in enumerate(r['passages']):
        if adj=='T2' and level:
            y=10-(bridge['z'] if i else -bridge['x'])
            x=w if i else -.401
            rect(x,y-.45,.401,.9,'#d7ad78')
            if level==1:line(f'M{x+.2} {y-.45}v.9',gold,.062)
            text(x+.2,y+.06,'T2',.15,ink,650,'middle')
        elif adj=='T2':
            shaft=r['shaft']
            y=8+d/2-shaft['entryZ']-shaft['width']/2
            rect(w,y,.401,shaft['width'],'#eee4cf')
            line(f'M{w+.12} {y+.45}h.57m-.16 -.13l.16 .13-.16 .13',teal,.027)
            text(w+.93,y+.51,'T2',.18,teal,650,'middle')
        elif adj:rect(w if i else -.401,d/2-.45,.401,.9,'#eee4cf')
        if {key,adj}=={'R7','R8'}:
            line(f'M{w+.2 if i else -.2} {d/2-.45}v.9',gold,.095)
        if adj in ('T1','T3'):
            for edge in (-1,1):
                add(f'<g transform="translate({w+.278 if i else -.278} {d/2+.44*edge}) scale({1 if i else -1} {edge})">')
                line('M0 0L.213 .385',gold,.039)
                line('M0 -.44A.44 .44 0 0 1 .213 .385',gold,.015)
                add('</g>')
    if r.get('openCourt'):
        rect(0,d-.002,w,wall+.005,'#eee4cf')
    if r['door'] is not None:
        x=r['door']
        assert .66<=x<=w-.66
        rect(x-.66,d-.002,1.32,wall+.005,'#eee4cf')
        add(f'<g transform="translate({x} {d}) scale({1 if r["hinge"]=="links" else -1} -1)">')
        line('M-.66 0V1.32',gold,.039)
        line('M.66 0A1.32 1.32 0 0 1 -.66 1.32',gold,.014)
        add('</g>')
    add('</g></g>')
    layer('grid','Raster 0,50 m')
    for k in range(1,int(w*2)+1):
        if k/2<w:line(f'M{X+k*s/2} {Y}v{d*s}','#d7cdb9',.7)
    for k in range(1,8):line(f'M{X} {Y+k*s/2}h{w*s}','#d7cdb9',.7)
    add('</g>')
    if 'rug' in r:
        layer('textiles','Teppiche')
        rug=r['rug']
        for k,color in [(0,'#883c3b'),(.065,'#d7ad62'),(.09,'#b87366')]:
            rect(X+(rug['x']-rug['w']/2+k)*s,datum+(rug['y']-rug['d']/2+k)*s,(rug['w']-2*k)*s,(rug['d']-2*k)*s,color)
        text(X+rug['x']*s,datum+rug['y']*s,'Wollteppich',16,paper,600,'middle')
        for art in r['hangings']:
            u=(art['offset']-art['w']/2)*s
            start=f'M{X+u} {Y+d*s-5} h' if art['wall']=='court' else f'M{X+6 if art["wall"]=="left" else X+w*s-6} {datum+u} v'
            line(start+str(art['w']*s),'#883c3b',9)
        line('M203 758h37','#883c3b',9)
        text(247,763,'Wandteppich',16)
        add('</g>')
    layer('furniture','Möbel')
    for i,item in enumerate(r['furniture'],1):
        x=X+item['x']*s;y=datum+item['y']*s;a=item['w']*s;b=item['d']*s
        assert X<=x-a/2<x+a/2<=X+w*s and Y<=y-b/2<y+b/2<=Y+d*s
        add(f'<g id="M{i}"><rect x="{x-a/2}" y="{y-b/2}" width="{a}" height="{b}" rx="3" stroke="#92502a" stroke-width="2" fill="#d7ae7b"/>')
        if item['name']=='Regal':
            for j in r["doses"]:add(f'<circle cx="{x}" cy="{datum+j*s}" r="13" fill="#f3dcc0" stroke="{gold}" stroke-width="2"/>')
            text(x-25,y-48,'01',14,gold,650,'end')
        else:
            for hook in item.get('hooks',[]):
                add(f'<circle cx="{x+(hook-item["x"])*s}" cy="{y}" r="6" fill="{ink}"/>')
            if key=='R8-2':
                if i==1:
                    add(f'<circle cx="{x}" cy="{y}" r="{.39*s}" fill="#716a61" stroke="{ink}" stroke-width="3"/>')
                    x-=a*.34
                if i==2:y+=b*.27
                if i>=3:y+=b*.24
            if key=='R7-2':
                if i<=2:line(f'M{x-a*.46} {y-b*.35}h{a*.92}',gold,5)
                if i==6:rect(x-a*.44,y-b*.43,a*.88,b*.86,'#e1ece6')
                if i in (1,2,6):x-=a*.29
            if key=='R5-2-R6-2' and i==2:
                line(f'M{x+a/2} {y-b/2+5}v{b-10}',paper,6)
                line(f'M{x-a/2+5} {y-b/2}v{b}',gold,5)
            if key=='R8-1' and i==1:
                for k in (-1,1):
                    rect(x+a*(.203*k-.182),y-b*.414,a*.364,b*.183,'#faf4e5')
                rect(x-a*.45,y+b*.214,a*.9,b*.205,'#637548')
            if key=='R6-1':
                if i==1:
                    line(f'M{x-a*.46} {y-b*.24}h{a*.92}',gold,5)
                    for k in (-1,1):line(f'M{x+k*a*.25} {y-b*.23}v{b*.69}',gold,2)
                if i==2:line(f'M{x-a*.4} {y-b*.34}v{b*.73}h{a*.8}v{-b*.73}',gold,7)
                if i==3:line(f'M{x-a*.4} {y-b*.48}v{b*.96}',gold,3)
                if i==4:
                    line(f'M{x-a*.37} {y+b*.46}h{a*.74}',gold,4)
                    line(f'M{x-a*.37} {y+b*.46}v{a*.74}',gold,2)
                    add(f'<path d="M{x+a*.37} {y+b*.46}a{a*.74} {a*.74} 0 0 1 {-a*.74} {a*.74}" fill="none" stroke="{gold}" stroke-dasharray="4 4"/>')
            if key=='R5-1' and i>1:
                angle=33 if i==2 else -33
                add(f'<g transform="translate({x} {y}) rotate({angle})">')
                line(f'M{-a*.326} {-b*.26} V{b*.317} H{a*.326} V{-b*.26}',gold,7)
                add('</g>')
            if 'face' in item and key=='R4-1':
                if item['face']=='right':line(f'M{x+a*.41} {y-b*.44}v{b*.88}',gold,3)
                else:line(f'M{x-a*.47} {y+b*(.41 if item["face"]=="court" else -.41)}h{a*.94}',gold,3)
            if 'racks' in item:
                for offset in (-.26,.26):
                    line(f'M{x-a*.32} {y+b*offset} h{a*.64}',gold,3)
            if key=='R8' and item['name']=='Amboss':
                add(f'<circle cx="{x-item["stockOffset"]*s}" cy="{y}" r="{b/2}" fill="#b7814c" stroke="{ink}" stroke-width="2"/>')
                line(f'M{x-.40*s} {y}h{.64*s}l{.226*s} {-.047*s}',ink,5)
            if item['name']=='Holzverschlag':
                gate=r['sideGate']
                gx=X+gate['x']*s
                gy=datum+gate['y']*s
                radius=gate['span']*s
                line(f'M{gx} {gy}v{radius}',teal,6)
                line(f'M{gx} {gy+radius}A{radius} {radius} 0 0 0 {gx+radius} {gy}',teal,1.8)
                line(f'M{gx} {gy}h{radius}',teal,2.6)
                add(f'<circle cx="{gx}" cy="{gy}" r="5" fill="{ink}"/>')
                text(gx+radius*.53,gy-10,'Seitenpforte',13,teal,600,'middle')
                for offset in r['horses']:
                    u=X+s*offset
                    add(f'<ellipse cx="{u}" cy="{y}" rx="{s*.34}" ry="{s*.82}" fill="#b88352" stroke="{ink}"/>')
                    add(f'<ellipse cx="{u}" cy="{y+s*.91}" rx="{s*.16}" ry="{s*.29}" fill="#8c5937"/>')
            if item['name']=='Dreigeteilter Trog':
                for offset in (-1,1):line(f'M{x+a*offset/6} {y-b/2} v{b}',ink,2)
            if item['name']=='Arbeitstisch':
                add(f'<circle cx="{x-.486*s}" cy="{y}" r="{.215*s}" fill="#9e6843" stroke="{ink}"/>')
            if item['name']=='Tisch':
                line(f'M{x-.145*s} {y-b/2} v{b} M{x+.145*s} {y-b/2} v{b}', '#982e34',3)
            if item['name']=='Lehnsessel' or item['name'].startswith('Stuhl '):
                edge=-1 if item['name']=='Lehnsessel' else 1
                line(f'M{x-a*.42} {y+b*.39*edge} h{a*.84}', '#843334',8)
                for side in (-1,1):line(f'M{x+side*a*.4} {y+b*.39*edge} v{-b*.73*edge}',gold,5)
            if item['name']=='Beistelltisch':
                add(f'<circle cx="{x}" cy="{y}" r="{a*.49}" fill="#c08a50" stroke="{gold}"/>')
            if item['name']=='Samthocker':
                add(f'<circle cx="{x}" cy="{y}" r="{a*.49}" fill="#b95e59" stroke="#743535" stroke-width="2"/>')
            if item['name']=='Standspiegel':
                line(f'M{x-a*.31} {y-b*.43} v{b*.86}',teal,5)
            if item['name'] in ('Kleiderstange','Anzugstange'):
                for j in range(item['slots']):
                    u=x+(j-(item['slots']-1)/2)*(a-.16*s)/item['slots']
                    line(f'M{u-14} {y-11} l14 -8 l14 8',ink,2)
            if item['name']=='Doppelhimmelbett':
                for side in (-1,1):
                    add(f'<rect x="{x+side*a*.22-a*.178}" y="{y-b*.39}" width="{a*.356}" height="{b*.19}" rx="9" fill="#fff5df" stroke="{gold}"/>')
                    for end in (-1,1):add(f'<circle cx="{x+side*(a/2-9)}" cy="{y+end*(b/2-9)}" r="7" fill="{ink}"/>')
                line(f'M{x-a*.44} {y+b*.28}h{a*.88}', '#8d362c',9)
            if item['name']=='Frisierkommode':
                line(f'M{x-a*.22} {y+b*.34}h{a*.44}',teal,5)
            if item['name']=='Waschbecken':
                add(f'<ellipse cx="{x-9}" cy="{y}" rx="{s*.205}" ry="{s*.18}" stroke="{teal}" fill="#b9dada"/>')
            if item['name']=='Steinbackofen':
                line(f'M{x-a*.24} {y+b*.46} h{a*.48}',ink,6)
                line(f'M{x-a*.31} {y+b*.39} v{-b*.48} q{a*.31} {-b*.54} {a*.62} 0 v{b*.48}',gold,2)
            if item['name']=='Kamin mit Kessel':
                add(f'<circle cx="{x}" cy="{y}" r="34" fill="#efe2c8" stroke="{ink}" stroke-width="4"/>')
            if item['name']=='Arbeitstisch':
                line(f'M{x-a/2} {y+10}h{a} M{x} {y+10}v{b/2-10}',gold,2)
            if item['name']=='Stuhl':
                line(f'M{x+(-1 if i==3 else 1)*(a/2-6)} {y-b/2+3}v{b-6}',gold,5)
            if item['name']=='Brückenwinde':
                brake=item['brake']
                for k in (-1,1):
                    line(f'M{x+k*.46*s} {y-b/2}v{b}',gold,6)
                    line(f'M{x+k*.22*s} {y-.154*s}V{Y-27}',gold,2.4)
                line(f'M{x-.58*s} {y-.26*s}v{.52*s} M{x-.58*s} {y}h{-.12*s}v{.20*s}h{-.21*s}',ink,4)
                line(f'M{x-brake["offsetX"]*s} {y-brake["offsetZ"]*s}h{brake["width"]*s/2}h{-brake["width"]*s}',ink,7)
                text(x,Y-37,'Seile',13,teal,600,'middle')
            if item['name']=='Gatterwinde':
                for offset in (-.38,.38):line(f'M{x-a*.5} {y+b*offset}h{a}',gold,6)
                line(f'M{x} {y+b/2}v12h25v13',ink,4)
                for k in (-1,1):line(f'M{x-11} {y+k*14}H{X-47}',ink,2.4)
                text(X-95,y+4,'Ketten zum Tor',13,teal,600,'end')
            text(x+(s*.4 if key=='R3-2-R4-2' and i==1 else 0),y+5+(21 if key=='R8' and item['name']=='Amboss' else 25 if key=='R8-1' and i==3 else -22 if key=='R8-1' and i==2 else 0),f'{i:02}',16,ink,650,'middle')
        add('</g>')
    add('</g>')
    if r.get('pews'):
        layer('pews','Kirchenbänke')
        for seat in r['pews']:
            u=X+seat['x']*s
            v=datum+seat['y']*s
            a,b=seat['w']*s,seat['d']*s
            rect(u-a/2,v-b/2,a,b,'#c49970')
            line(f'M{u-a/2+2} {v-b/2}v{b}',gold,4)
        add('</g>')
    if r.get('chairs'):
        layer('chairs','Holzstühle und Gedecke')
        for seat in r['chairs']:
            u=X+seat['x']*s
            v=datum+seat['y']*s
            side=1 if seat['y']>1.8 else -1
            rect(u-seat['w']*s/2,v-seat['d']*s/2,seat['w']*s,seat['d']*s,'#bb895a')
            line(f'M{u-.21*s} {v+side*.19*s}h{.42*s}',ink,3)
            add(f'<circle cx="{u}" cy="{v-side*.41*s}" r="{.125*s}" fill="#fdf5db" stroke="{gold}"/>')
        add('</g>')
    if 'chandelier' in r:
        from math import tau,cos,sin
        layer('chandelier','Kronleuchter')
        lamp=r['chandelier']
        u=X+lamp['x']*s;v=datum+lamp['y']*s;rad=lamp['r']*s
        add(f'<circle cx="{u}" cy="{v}" r="{rad}" fill="none" stroke="{gold}" stroke-width="2" stroke-dasharray="6 4"/>')
        for k in range(lamp['count']):
            t=tau*k/lamp['count']
            add(f'<circle cx="{u+rad*cos(t)}" cy="{v+rad*sin(t)}" r="5" fill="#ffe1a0" stroke="{gold}"/>')
        if lamp.get('inner'):
            for k in range(lamp['inner']):
                t=tau*k/lamp['inner']
                add(f'<circle cx="{u+.55*rad*cos(t)}" cy="{v+.55*rad*sin(t)}" r="3" fill="{gold}"/>')
        text(u,v+5,'Kronleuchter',14,gold,650,'middle')
        add('</g>')
    if r.get('paintings'):
        layer('pictures','Wandgemälde')
        for art in r['paintings']:
            u=(art['offset']-art['width']/2)*s
            start=f'M{X+4} {datum+u} v' if art['wall']=='left' else f'M{X+w*s-4} {datum+u} v' if art['wall']=='right' else f'M{X+u} {Y+4 if art["wall"]=="outer" else Y+d*s-4} h'
            line(start+str(art['width']*s),teal,7)
        line('M217 758h37',teal,7)
        text(264,763,'Wandgemälde',16)
        add('</g>')
    layer('items','Fundorte')
    for j,item in enumerate(r['items'],1):
        x=X+item['x']*s;y=datum+item['y']*s
        add(f'<circle id="F{j}" cx="{x}" cy="{y}" r="13" fill="#982e34"/>')
        text(x,y+4,f'F{j}',12,'#fff',700,'middle')
    add('</g>')
    if r.get('lights'):
        layer('lights','Kerzen und Laternen')
        for lamp in r['lights']:
            u=X+lamp['x']*s;v=datum+lamp['y']*s
            if lamp['mount']=='Nachtschrank':v-=19
            add(f'<g><title>{lamp["mount"]}</title><circle cx="{u}" cy="{v}" r="8" fill="#ffe1a0" stroke="{gold}" stroke-width="2"/><circle cx="{u}" cy="{v}" r="3" fill="{ink}"/></g>')
        add('</g>')
    layer('notes','Maße und Legende')
    dim=X-(s if r['passages'][0] in ('T1','T3') else 58)
    line(f'M{X} 687v12h{w*s}v-12 M{dim} {Y}h-9v{d*s}h9')
    text(448,718,m(w)+' m',14,teal,600,'middle')
    add(f'<g transform="translate({dim-16} 431) rotate(-90)">')
    text(0,0,m(d)+' m',14,teal,600,'middle')
    add('</g>')
    text(885,167,'RAUMDATEN',15,teal,650)
    text(885,202,r['use'],17)
    text(885,234,m(w)+' × '+m(d)+' m innen',18,ink,600)
    text(885,262,'Fußboden  '+['±0,00','+2,80','+5,60'][level]+' m  ·  Außen/Hof '+m(wall)+' m',14)
    if r.get('floorFinish'):text(885,279,r['floorFinish'],14,gold,600)
    line('M885 287H1216','#c8d0c8')
    text(885,316,'ZUGÄNGE',15,teal,650)
    text(885,347,'Zum Hof offen  ·  5,20 m' if r.get('openCourt') else 'Hoftür  1,32 m'+('  ·  verschlossen' if key=='R2' else '') if r['door'] else 'Kein Zugang vom Hof' if not level else 'Zugang im Geschoss',16)
    for j,adj in enumerate(r['passages']):
        if adj:text(885,376+j*25,['Links','Rechts'][j]+'   ·   '+('Schiebetür T2' if adj=='T2' and level==1 else 'Steg T2' if adj=='T2' and level else 'Turmtür '+adj if adj in ('T1','T3') else adj)+'   /   0,90 m'+(' · geschlossen' if {key,adj}=={'R7','R8'} else ''),16)
    line('M885 424H1216','#c8d0c8')
    text(885,457,'MÖBEL UND EINBAUTEN',15,teal,650)
    if not r['furniture']:text(885,491,'Noch nicht festgelegt',16)
    spacing=min(28,154//max(1,len(r['furniture'])))
    for i,item in enumerate(r['furniture'],1):
        text(885,466+i*spacing,f'{i:02}',15,gold,650)
        text(920,466+i*spacing,item['name']+(' mit drei Dosen' if item['name']=='Regal' else ''),16)
        text(1215,466+i*spacing,m(item['w'])+' × '+m(item['d']),14,teal,400,'end')
    line('M885 631H1216','#c8d0c8')
    if key=='R2':
        text(885,569,'Je eine Kurbel, ein Hebel und Zahnräder',15)
        text(885,596,'Beide Winden heben und senken getrennt.',15)
    if r.get('pews'):
        text(885,613,'6 Bankreihen · Mittelgang 0,92 m',16)
    if key=='R3-2-R4-2':
        text(885,565,'20 Holzstühle mit Gedecken',16)
        text(885,592,'Gekreuzte Schwerter über dem Kamin',16)
    if key=='R1-2-R2-2':
        text(885,565,'Marmorboden · freie Tanzfläche',16)
        text(885,592,'Acht Fenster mit roten Samtvorhängen',16)
    text(885,659,'FUNDORTE',15,teal,650)
    if key in phase5:
        for j,(px,py) in enumerate(phase5[key][2:],1):
            cx,cy=X+px*s,datum+py*s
            add(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{teal}" stroke="{paper}" stroke-width="2"/>')
            text(cx,cy+4,'P'+str(j),12,paper,650,'middle')
        text(885,804,'P · '+phase5[key][0],14,teal,600)
    if key in dive_points:
        for j,(label8,px,py) in enumerate(dive_points[key],1):
            cx,cy=X+px*s,datum+py*s
            add(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#204b83" stroke="{paper}" stroke-width="2"/>')
            text(cx,cy+4,'T'+str(j),12,paper,650,'middle')
        text(885,858,'T · '+{'R7':'Geschirr und Pferch','R8':'Blasebalg und Gewicht','R8-2':'Glocke und Schlauch'}[key],14,'#204b83',600)
    if not r['items'] and key not in phase5:text(885,699,'Noch nicht festgelegt',16)
    for j,item in enumerate(r['items'],1):
        text(885,659+j*24,'F'+str(j),15,'#982e34',700)
        text(920,659+j*24,item['name'],15,ink,600)
        if len(r['items'])==1:text(920,711,item['container'],16)
    if key=='R8-2':
        text(885,748,'Brutus bewacht den Weg zur Schatzkammer.',15,teal,600)
    if key in ('R1','R2','R7'):
        text(885,748,{'R1':'Dosen erst bei abwesendem Torwärter',
                      'R2':'Bremse am Brückenrad · Sperre am Gatterrad',
                      'R7':'Riegel und Halfter am Pferch'}[key],15,teal,600)
    if r.get('lights'):
        add(f'<circle cx="55" cy="758" r="8" fill="#ffe1a0" stroke="{gold}" stroke-width="2"/><circle cx="55" cy="758" r="3" fill="{ink}"/>')
        text(72,763,'Laterne, erloschen' if key=='R7' else 'Kerze mit Halter',16)
    text(44,832,'Raster 0,50 m   ·   Maße in Metern   ·   Blick vom Innenhof zur Außenwand',16)
    text(1215,832,'EINRICHTUNGSENTWURF' if r['furniture'] else 'RAUMPLAN',14,teal,650,'end')
    text(44,860,'Fenster 0,50 m   ·   Die Lage der Öffnungen folgt dem jeweiligen Geschossplan.',14,teal)
    add('</g></svg>')
    svg='\n'.join(data)
    ET.fromstring(svg)
    filename=key+'.svg'
    (root/filename).write_text(svg,encoding='utf8')
    links.append((level,label,name,filename))
assert len(links)==21
page=['<!doctype html><html lang="de"><meta charset="utf-8"><title>Burg Falkenstein · Zimmerpläne</title><style>body{margin:0 auto;padding:36px 5%;max-width:1250px;background:#faf8f1;color:#243e40;font:16px Segoe UI,sans-serif}h1{font-weight:500}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(265px,1fr));gap:16px}a{color:#216864;text-decoration:none;padding:12px;border:1px solid #c8d0c8;background:white}a:hover{border-color:#92502a}details{padding:16px 0;max-width:760px;line-height:1.55}summary{cursor:pointer;color:#216864;font-weight:600}img{width:100%;display:block;margin-bottom:8px}</style><h1>Burg Falkenstein · Zimmerpläne</h1><p>21 Räume auf drei Geschossen. Ein Klick öffnet den maßstäblichen Einzelplan.</p>']
page.append('<a href="Brunnen.svg">Hofbrunnen · Schacht und Tauchgang</a>')
for i,f in enumerate(floors):
    page.append(f'<h2>{f}</h2><section>')
    for level,key,name,file in links:
        if level==i:page.append(f'<a href="{file}"><img alt="" src="{file}">{key} · {name}</a>')
    if i==0:page.append('<a href="T2-Stege.svg"><img src="T2-Stege.svg" alt="Stege">T2 · Verbindungen im 1. und 2. OG</a>');page.append('<a href="T2.svg"><img src="T2.svg" alt="Turmschnitt">T2 · Schacht und Dachkammer</a>')
    page.append('</section>')
    for code,room in rooms.items():
        if room['floor']!=i or not room.get('description'):continue
        paragraphs=dict(room['description'])
        if code in dive_points:
            paragraphs['Tauchgang im Hofbrunnen']=' · '.join(f'T{j} {label8} ({m(x)} / {m(y)} m)' for j,(label8,x,y) in enumerate(dive_points[code],1))
        if code in phase5:
            title,desc,*points=phase5[code]
            coords=' · '.join(f'P{j} ({m(x)} / {m(y)} m)' for j,(x,y) in enumerate(points,1))
            paragraphs['Rätsel 5–7 · '+title]=desc+' '+coords
        if code=='R8-2':
            paragraphs['Wachhund']='Brutus liegt vor dem Durchgang zur Schatzkammer bei x = 8,00 m und z = 0,69 m. Er hebt den Kopf und knurrt bei Annäherung.'
        if code=='R1':
            paragraphs['Schlüsselsuche']='Erst wenn der Torwärter zum Pferd geht, kann Emma die Dosen schütteln und öffnen. In der mittleren Dose liegt der Schlüssel für R2. Nach der Rückkehr des Torwärters lässt sich die Ablenkung wiederholen.'
        if code=='R2':
            paragraphs['Bremse und Sperre']='Der Stein fliegt durch das offene Fenster und kippt den kurzen Bremshebel direkt am Zahnrad der quer stehenden Brückenwinde. Die linke Kurbel hebt das Fallgatter. Oben muss die Sperre einrasten. Rechts bewegt die Seiltrommel die Brücke unabhängig davon.'
        if code=='R7':
            paragraphs['Seitenpforte']='Der Riegel sitzt am vorderen Pfosten neben dem Halfter. Der 1,49 m breite Flügel öffnet um 90 Grad zum Heu hin. Das braune Pferd geht durch den Gang an den Strohballen vorbei zum Hof. Vorderwand und Trog bleiben fest.'
        if room.get('floorFinish'):paragraphs['Bodenbelag']=room['floorFinish']+'.'
        for tower in room['passages']:
            if tower in ('T1','T3'):
                paragraphs['Turmtür']=f'Eine 0,90 m breite zweiflügelige Holztür öffnet sich zum Absatz der Wendeltreppe in {tower}.'
        title=code+' · '+room['name']
        page.append(f'<details><summary>{html.escape(title)} · Raumbeschreibung</summary>')
        md=[f'# {title}',f'[Zimmerplan]({code}.svg) · [Storybook](../../Storybook.md)']
        if 'T2' in room['passages']:md.append('[T2 · Grundriss und Schnitt](T2.svg) · [Stege](T2-Stege.svg)')
        for heading,body in paragraphs.items():
            md.extend(['## '+heading,body])
            page.append(f'<h3>{html.escape(heading)}</h3><p>{html.escape(body)}</p>')
        page.append('</details>')
        (root/(code+'.md')).write_text(chr(10).join(line+chr(10) for line in md),encoding='utf8')
(root/'index.html').write_text('\n'.join(page)+'</html>',encoding='utf8')

# T2 has no intermediate floors. The section follows the centre of the shaft.
tower=rooms['R2']['shaft']
radius=tower['radius']
hatch=tower['hatch']
deck=tower['deck']
base=793
top=base-36*deck
data=[]
add=data.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1260 891"><title>Turm T2 · Grundriss und Schnitt</title><style>text{{font-family:Segoe UI,Arial,sans-serif}}</style>')
rect(0,0,1260,891,paper)
text(44,40,'BURG FALKENSTEIN     /     TURM T2',15,teal,650)
text(42,95,'Schacht und Dachkammer',42,ink,600)
line('M42 121H1218 M685 150V826','#91a79c')
text(45,170,'ERDGESCHOSS    /    ZUGANG AUS R2',16,teal,650)
cx,cy,k=377,434,84
for radiusM,c in [(2.6,ink),(radius,'#eee4cf')]:
    add(f'<circle cx="{cx}" cy="{cy}" r="{radiusM*k}" fill="{c}"/>')
mid=cy+(8-tower['entryZ'])*k
rect(53,mid-k*tower['width']/2,205,k*tower['width'],'#eee4cf')
text(67,mid+5,'R2',17,ink,650)
line(f'M105 {mid}h103m-10 -7l10 7-10 7',gold,2)
text(94,mid+62,'0,90 m',15,teal)
text(cx,cy-5,'T2',32,ink,600,'middle')
text(cx,cy+23,'Ø '+m(2*radius)+' m',17,teal,500,'middle')
add(f'<rect x="{cx-k*hatch/2}" y="{cy-k*hatch/2}" width="{k*hatch}" height="{k*hatch}" fill="none" stroke="{gold}" stroke-width="2" stroke-dasharray="7 5"/>')
text(54,718,'Gestrichelt ist die Bodenluke der Dachkammer dargestellt.',17,gold)
text(54,754,'Der Zugang liegt rechts vor der Brückenwinde.',17)
text(54,788,'Zwei seitliche Stege lassen die Schachtmitte frei.',17)
for level,hall in [(2.8,'Lesestube ↔ Ankleidezimmer'),(5.6,'Rittersaal ↔ Ballsaal')]:
    y=base-level*36
    rect(915-1.85*36,y,.9*36,5,gold)
    line(f'M{915-1.85*36} {y}v-37h32.4v37',gold,2)
    text(1010,y-16,'+'+m(level)+' m',16,teal,650)
    text(1010,y+6,hall,14,ink)

text(721,152,'SCHNITT    /    TURMMITTE',16,teal,650)
for s in (-1,1):
    rect(915-2.6*36 if s<0 else 915+radius*36,top,(2.6-radius)*36,base-top,ink)
    rect(915-radius*36 if s<0 else 915+hatch*18,top,(radius-hatch/2)*36,8,gold)
rect(915-2.6*36,base,5.2*36,10,ink)
line(f'M812 {top}L915 {base-17.4*36}L1018 {top}',gold,7)
line(f'M915 {base-21}V{top+80} M915 {top+24}V{top-7}m-5 7 5-7 5 7',teal,2)
for y,caption in [(base,'±0,00 m'),(top,'+'+m(deck)+' m'),(base-17.4*36,'+17,40 m')]:
    line(f'M1016 {y}h33')
    text(1060,y+6,caption,16,teal,600)
text(915,top-22,'Dachkammer',15,ink,600,'middle')
text(915,top+42,'Offene Luke',15,gold,650,'middle')
text(915,top+65,m(hatch)+' × '+m(hatch)+' m',15,gold,600,'middle')
add('</svg>')
svg=''.join(data)
ET.fromstring(svg)
(root/'T2.svg').write_text(svg,encoding='utf8')

# North-east corner in the same orientation as the floor plans.
data=[]
add=data.append
add('<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1260 891"><title>T2 · Stege</title><style>text{font-family:Segoe UI,Arial,sans-serif}</style>')
rect(0,0,1260,891,paper)
text(45,50,'BURG FALKENSTEIN    /    DETAIL T2',16,teal,650)
text(42,104,'Stege durch den Turm',42,ink,600)
line('M42 135H1218 M630 169V735','#a9b8af')
u,v=bridge['x']+8,bridge['z']-8
for level in (1,2):
    cx,cy=370+590*(level-1),428
    text(cx-286,185,f'{level}. OBERGESCHOSS    /    +{m(level*2.8)} m',17,teal,650)
    add(f'<g transform="translate({cx} {cy}) scale(75)">')
    for radiusM,c in [(2.6,ink),(2.2,'#dce8e4')]:
        add(f'<circle r="{radiusM}" fill="{c}"/>')
    rect(-3.71,-1.96,1.11,1.55,'#eee4cf')
    rect(-2.04,2.6,1.28,.6,'#eee4cf')
    path=f'M-2.61 {-v}H{-u}V2.61'
    line(path,gold,.94)
    line(path,'#dfb786',.9)
    line(f'M-2.61 {-v+.45}H{-u+.45}V2.61',ink,.04)
    if level==1:
        line(f'M-2.54 {-v-.45}v.90 M{-u-.45} 2.54h.9',gold,.095)
    add(f'<rect x="-.75" y="-.75" width="1.5" height="1.5" fill="none" stroke="{teal}" stroke-width=".02" stroke-dasharray=".07 .04"/>')
    add('</g>')
    text(cx,cy-5,'Freier',16,teal,600,'middle')
    text(cx,cy+17,'Schacht',16,teal,600,'middle')
    text(cx-239,cy-88,'R2-1' if level==1 else 'R2-2',16,ink,600,'middle')
    text(cx-105,cy+224,'R3-1' if level==1 else 'R3-2',16,ink,600,'middle')
    text(cx-280,699,'Ankleidezimmer ↔ Lesestube' if level==1 else 'Ballsaal ↔ Rittersaal',24,ink,600)
    text(cx-280,732,'Zwei seitlich öffnende Holztüren' if level==1 else 'Beide Durchgänge offen',17,gold)
line('M42 768H1218','#a9b8af')
text(45,807,'Stegbreite 0,90 m    ·    Durchgangshöhe 2,10 m    ·    Geländer zur Schachtseite    ·    Keine Treppe zwischen den Ebenen',18,teal,600)
text(45,845,'Die gestrichelte Kontur zeigt die 1,50 m breite Dachluke über dem Schacht. Der Zugang im Erdgeschoss bleibt unverändert.',17,ink)
add('</svg>')
(root/'T2-Stege.svg').write_text(''.join(data),encoding='utf8')
