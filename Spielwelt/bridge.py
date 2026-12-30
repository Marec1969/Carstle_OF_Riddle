"""Movable bridge, apple tree, picker and cooperative poses for the first puzzle."""
from math import sin, cos, tau, pi
from random import Random
from PIL import Image, ImageDraw, ImageFont

DECK, FITTINGS, CABLES, APPLES, SHAFT, HOOK, FINN, EMMA = range(17,25)

def make_bridge(box,tube,quad,height,part):
    from pathlib import Path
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
        for i in range(16):tube(CABLES,(side*1.43,0,i/16),(side*1.43,0,(i+1)/16),.033,.033,1,8)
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
    # Round shoulders, recessed calyx and stalk. Keep the four old colour
    # draws per fruit so the scatter and the existing branch positions stay fixed.
    def apple(x,y,z,r):
        shade,phase,blush,tilt=[rng.random() for _ in range(4)]
        profile=[(0,-.81),(.17,-.9),(.34,-.92),(.53,-.85),(.73,-.69),
                 (.88,-.47),(.97,-.22),(1,.04),(.98,.29),(.91,.52),
                 (.79,.72),(.62,.85),(.44,.91),(.28,.89),(.14,.81),(0,.70)]
        sides=20
        rings=[]
        for j,(radius,h) in enumerate(profile):
            a,k=profile[max(0,j-1)]
            b,l=profile[min(j+1,len(profile)-1)]
            length=((l-k)**2+(b-a)**2)**.5
            nr,ny=((l-k)/length,(a-b)/length) if radius else (0,1 if h>0 else -1)
            ring=[]
            for i in range(sides):
                t=tau*i/sides
                ripple=cos(5*t+phase*tau)
                rho=radius*(1+.012*ripple+.01*sin(2*t+tilt))
                top=h+.038*ripple*radius*h**4
                point=(x+r*rho*cos(t),y+r*top,z+r*rho*sin(t))
                normal=(nr*cos(t),ny,nr*sin(t))
                tone=(.82+.13*shade+.09*radius*cos(t+blush*tau))*(.6+.4*min(1,radius*3.1))
                ring.append((point,normal,tone))
            rings.append(ring)
        for low,high in zip(rings,rings[1:]):
            for i in range(sides):
                k=(i+1)%sides
                points,normals,tones=zip(low[i],high[i],high[k],low[k])
                quad(APPLES,*points,smooth=normals,tones=tones)
        tube(5,(x,y+r*.68,z),(x+r*.21,y+r*1.41,z),.0025,.0018,.81,7)
    base=height(22,21)
    crown=Random(311)
    apples=[]
    for i in range(10):
        a=i*2.39996+crown.uniform(-.14,.14)
        radius=crown.uniform(2.1,2.65)-.055*i
        x,z=22+sin(a)*radius,21+cos(a)*radius
        y=base+3.46+.178*i+rng.uniform(-.08,.08)
        with part('questBranch'+str(i),(22,base+2.25,21)):
            tube(5,(22,base+2.25+.135*i,21),(x,y,z),.075,.018)
            for j in range(3):
                offset=(j-1)*crown.uniform(.34,.61)
                radial=crown.uniform(-.4,.21)
                px=x+offset*cos(a)+radial*sin(a)
                pz=z-offset*sin(a)+radial*cos(a)
                py=y-rng.uniform(.14,.43)
                r=crown.uniform(.036,.043)
                tube(5,(x,y,z),(px+r*.21,py+r*1.41,pz),.009,.002)
                if j==1:
                    apples.append((px,py,pz,r,rng.getstate()))
                    for _ in range(4):rng.random()
                else:apple(px,py,pz,r)
                quad(8,(px-.45,py+.12,pz),(px+.45,py+.12,pz),(px+.38,py+.96,pz+.31),
                     (px-.52,py+.96,pz+.31),.8,.61,1.19,.018,.027)
    fallen=[]
    for i in range(14):
        x,z=22+rng.uniform(-2.2,1.5),21+rng.uniform(-2,2)
        r=.039+.003*sin(i*2.4)
        y=height(x,z)+r*.94
        fallen.append('{%.6ff,%.6ff,%.6ff}'%(x,y,z))
        with part('questFruit'+chr(65+i),(x,y,z)):apple(x,y,z,r)
    targets=[]
    for i,(x,y,z,r,state) in enumerate(apples):
        rng.setstate(state)
        with part('questFruit'+str(i),(x,y,z)):apple(x,y,z,r)
        targets.append('{%.6ff,%.6ff,%.6ff}'%(x,y,z))
    (Path(__file__).resolve().parents[1]/'Quest'/'orchard.inc').write_text(','.join(targets+fallen),encoding='ascii')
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
