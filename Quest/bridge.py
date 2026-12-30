"""Movable bridge, apple tree, picker and cooperative poses for the first puzzle."""
from math import sin, cos, tau, pi
from random import Random
from PIL import Image, ImageDraw, ImageFont

DECK, FITTINGS, CABLES, APPLES, SHAFT, HOOK, FINN, EMMA = range(17,25)

def make_bridge(box,tube,quad,height):
    rng=Random(87)
    # Local +Z points from the hinge to the lip. The ironwork faces the bank when raised.
    # Match the grain to the length of each board. Roll the two tread edges.
    for i in range(20):
        z=.1+i*.2
        u,v=rng.random(),(i%6+.08)/6
        shade=rng.uniform(.83,1.09)
        profile=[(-.098,-.15),(-.098,-.012),(-.088,-.002),(.088,-.002),(.098,-.012),(.098,-.15)]
        for j,(a,h) in enumerate(profile):
            b,k=profile[(j+1)%6]
            quad(DECK,(-1.5,h,z+a),(1.5,h,z+a),(1.5,k,z+b),(-1.5,k,z+b),
                 1.53,.14 if j in (2,5) else .055,shade if j!=5 else shade*.83,u,v)
        for x in (-1.5,1.5):
            quad(DECK,(x,-.15,z-.098),(x,-.15,z+.098),(x,-.009,z+.098),(x,-.009,z-.098),.1,.08,shade*.7,u,v)
    for side in (-1,1):
        for x in (side*1.28,side*.54):
            box(DECK,x,-.217,2,.19,.16,4,.72)
            box(FITTINGS,x,-.305,2,.109,.024,4,1.23)
            for i in range(10):
                z=.1+i*.4
                tube(FITTINGS,(x,-.315,z),(x,-.343,z),.035,.004,1.98,6)
                tube(FITTINGS,(x,-.004,z),(x,.005,z),.024,.012,1.5,6)
        for z in (.14,3.86):
            box(FITTINGS,side*.91,-.324,z,.97,.019,.106,1.48)
        box(FITTINGS,side*1.43,-.071,3.88,.124,.165,.205,1.6)
        for a,b in ((.27,1.97),(3.73,2.03)):
            x,X=side*1.19,side*.63
            quad(FITTINGS,(x-.057,-.159,a),(x+.057,-.159,a),(X+.057,-.159,b),(X-.057,-.159,b),.08,1,1.44)
        # Z is the fraction along the rope, resolved in the vertex shader.
        tube(CABLES,(side*1.43,0,0),(side*1.43,0,1),.033,.033,1,8)
        # Forged eyes riveted to the two inner straps.
        x=side*.54
        for z in (1.8,2.2):
            box(FITTINGS,x,-.328,z,.14,.026,.26,1.22)
            for d in (-1,1):
                tube(FITTINGS,(x,-.34,z+d*.103),(x,-.36,z+d*.103),.021,.009,1.55,8)
            tube(FITTINGS,(x,-.34,z+.072),(x,-.42,z+.072),.026,.018,1.43,10)
            def eye(a):
                return x+.072*sin(a),-.42,z+.072*cos(a)
            for j in range(20):
                tube(FITTINGS,eye(tau*j/20),eye(tau*(j+1)/20),.014,.014,1.54,8)
    # Red fruit on staggered branches of the second tree.
    def apple(x,y,z,r):
        for j in range(4):
            start=-pi/2+j*pi/4
            end=start+pi/4
            tube(APPLES,(x,y+r*sin(start),z),(x,y+r*sin(end),z),
                 max(.003,r*cos(start)),max(.003,r*cos(end)),rng.uniform(.91,1.12),8)
        tube(5,(x,y+r*.8,z),(x+.018,y+r*1.48,z),.008,.005)
    base=height(22,21)
    crown=Random(311)
    for i in range(10):
        a=i*2.39996+crown.uniform(-.14,.14)
        radius=crown.uniform(2.1,2.65)-.055*i
        x,z=22+sin(a)*radius,21+cos(a)*radius
        y=base+3.46+.178*i+rng.uniform(-.08,.08)
        tube(5,(22,base+2.25+.135*i,21),(x,y,z),.075,.018)
        for j in range(3):
            offset=(j-1)*crown.uniform(.34,.61)
            radial=crown.uniform(-.4,.21)
            px=x+offset*cos(a)+radial*sin(a)
            pz=z-offset*sin(a)+radial*cos(a)
            py=y-rng.uniform(.14,.43)
            r=crown.uniform(.076,.097)
            tube(5,(x,y,z),(px+.018,py+r*1.48,pz),.019,.005)
            apple(px,py,pz,r)
            quad(8,(px-.45,py+.12,pz),(px+.45,py+.12,pz),(px+.38,py+.96,pz+.31),
                 (px-.52,py+.96,pz+.31),.8,.61,1.19,.018,.027)
    for i in range(14):
        x,z=22+rng.uniform(-2.2,1.5),21+rng.uniform(-2,2)
        apple(x,height(x,z)+.079,z,.09)
    from picker import shaft
    shaft(tube,SHAFT,HOOK)
    # Single forged hook with a socket over the end of the wooden shaft.
    tube(HOOK,(0,0,.325),(0,0,.185),.031,.03,1.34,14)
    tube(HOOK,(0,0,.185),(0,0,.116),.03,.018,1.52,14)
    crook=[(0,0,.116),(0,.004,.094),(0,.016,.075),(0,.037,.064),(0,.055,.055)]
    for k in range(1,16):
        a=pi*.25+k*pi/14
        crook.append((0,.078*sin(a),.078*cos(a)))
    crook.append((0,-.093,-.012))
    # Shared cross sections keep the forged bend closed at every angle.
    previous=None
    for j,(_,y,z) in enumerate(crook):
        _,ay,az=crook[max(0,j-1)]
        _,by,bz=crook[min(len(crook)-1,j+1)]
        length=((by-ay)**2+(bz-az)**2)**.5
        r=.018-.00042*j if j<len(crook)-1 else .0008
        ring=[(r*cos(tau*k/12),y+r*sin(tau*k/12)*(bz-az)/length,
               z-r*sin(tau*k/12)*(by-ay)/length) for k in range(12)]
        if previous:
            for k in range(12):
                quad(HOOK,previous[k-1],previous[k],ring[k],ring[k-1],.04,.04,1.65)
        previous=ring
    make_hints()

def make_hints():
    hints=[
        ('VERSTAUT','Mit links oder rechts greifen'),
        ('APFELPFLÜCKER','Mit links oder rechts greifen'),
        ('FIGUR WECHSELN','Y am linken Controller'),
        ('EMMA','Rechten Stick zum Kriechen drücken'),
        ('FINN','Y für die nächste Figur'),
        ('EMMA','Y für die nächste Figur'),
        ('OSKAR','Y für die nächste Figur'),
    ]
    panel=Image.new('RGBA',(1024,192*len(hints)))
    draw=ImageDraw.Draw(panel)
    for index,(title,body) in enumerate(hints):
        y=index*192
        draw.rounded_rectangle((8,y+8,1016,y+184),24,fill='#1d211e',outline='#cfae73',width=3)
        draw.text((512,y+49),title,anchor='mm',font=ImageFont.truetype('georgiab.ttf',34),fill='#f0cb89')
        draw.text((512,y+119),body,anchor='mm',font=ImageFont.truetype('georgia.ttf',51),fill='#fff8e6')
    panel.save('assets/aufgabe.png')
