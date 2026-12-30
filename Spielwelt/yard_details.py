"""Fixed hand-forged yard fittings and dry debris seated on individual paving stones."""
from random import Random
from math import sin,cos,tau,hypot
from finishes import WALNUT,STRAW,OLIVE
from food import forms

def scatter(q,tiles):
    rng=Random(1701)
    rand=rng.uniform
    # Stable bedding, well splash marks, gate traffic and sheltered wall edges.
    patches=[(5.18,-2.16,.52,1.26,146),(4.36,-3.96,.81,.62,78),
             (3.65,-1.19,.71,.46,24),(-1.03,.62,.34,.5,20),(.85,-.91,.54,.42,18),
             (-.45,4.87,.69,.76,36),(2.09,2.52,.83,.41,14),(-3.52,-2.1,.71,.42,12)]
    for i in range(4):
        for a in [-4.94,-1.87,.65,4.85]:
            x,z=a+rand(-.43,.43),5.41
            for _ in range(i):x,z=z,-x
            patches.append((x,z,.56 if i%2==0 else .32,.32 if i%2==0 else .56,rand(14,32)))
    for n,(cx,cz,rx,rz,count) in enumerate(patches):
        for j in range(int(count)):
            x=cx+rx*rng.gauss(0,.61);z=cz+rz*rng.gauss(0,.61)
            if max(abs(x),abs(z))>5.64 or hypot(x,z)<.94:continue
            y=next((y for a,b,c,d,y in tiles if a<x<b and c<z<d),None)
            if y is None:continue
            y+=rand(.0017,.004)
            t=rand(0,tau)
            if rng.random() < (.72 if n<3 else .18):
                # Bent stems with a pale broken end, no alpha cards.
                l=rand(.055,.175);w=rand(.003,.008)
                def end(k,h,offset):return x+k*l*cos(t)-offset*sin(t),y+h,z+k*l*sin(t)+offset*cos(t)
                q(STRAW,end(-.53,0,-w),end(-.53,0,w),end(0,.009,w),end(0,.009,-w),.1,.01,rand(1.05,1.68))
                q(STRAW,end(0,.009,-w),end(0,.009,w),end(.57,.002,w*2),end(.57,.002,w),.1,.01,rand(.78,1.44))
                if n<2 and j%3==0:
                    for k in range(4):
                        t+=rand(-.39,.39)
                        offset=rand(-.034,.034)
                        q(STRAW,end(-.55,.002+k*.001,offset),end(-.55,.002+k*.001,offset+.009),
                          end(.64,.013+k*.002,offset+.012),end(.64,.013+k*.002,offset),.1,.01,rand(1.05,1.55))
                continue
            pebble=rng.random()<.25
            size=rand(.015,.056) if pebble else rand(.022,.151)
            h=size*rand(.39,.98) if pebble else rand(.002,.006)
            m=3 if pebble else rng.choice([WALNUT,3,OLIVE])
            shade=rand(.64,1.42) if pebble else rand(.29,.64)
            ring=[]
            for i in range(6):
                a=t+i*tau/6
                r=rand(.34,1.27)*size
                ring.append((x+r*cos(a),y-.001,z+r*sin(a)*(.77 if pebble else .46)))
            top=(x+size*.19,y+h,z)
            for i,b in enumerate(ring):
                q(m,ring[i-1],b,top,top,.09,.07,shade*(1+.14*sin(i)))

def fittings(wing,box,tube,q):
    rod,profile,_=forms(tube,q)
    iron,wood=10,4
    def hoop(x,y,z,r,thick,side=False):
        def p(i):
            a=i*tau/14
            return x+(0 if side else r*sin(a)),y+r*cos(a),z+(r*sin(a) if side else 0)
        for i in range(14):tube(iron,p(i),p(i+1),thick,thick,3.54,7)
    def plate(x,y,h):
        box(iron,x,y,5.785,.143,h,.084,2.07)
        for v in (y-h*.37,y+h*.37):
            rod(iron,(x,v,5.749),(x,v,5.711),.028,4.07,6)
    mounts=[(-4.81,-2.08,2.06,4.84),(-4.66,-1.58,1.1,4.69),(-4.92,-1.65,1.54,4.72),(-5.06,-.21,1.82,4.85)]
    for i,x in enumerate(mounts[wing]):
        y=2.61 if wing==1 else 2.45
        if wing==1:box(wood,x,2.673,5.793,.193,.379,.165,.92)
        plate(x,y-.067,.373)
        rod(iron,(x,y,5.773),(x,y,5.32),.025,2.85)
        rod(iron,(x,y-.191,5.75),(x,y,5.414),.018,3.08)
        hoop(x,y-.05,5.35,.055,.012,True)
        if i!=(wing+1)%4:continue
        # Lantern with a wire bail, horn panes and a vented cap.
        z=5.35
        hoop(x,y-.176,z,.085,.009)
        profile(iron,x,z,[(y-.59,.001),(y-.585,.126),(y-.536,.12),(y-.53,.094)],2.93,8)
        profile(STRAW,x,z,[(y-.535,.095),(y-.32,.095)],1.74,8)
        for j in range(8):
            u,v=x+.097*cos(j*tau/8),z+.097*sin(j*tau/8)
            rod(iron,(u,y-.542,v),(u,y-.314,v),.009,2.3,6)
        profile(iron,x,z,[(y-.32,.13),(y-.299,.13),(y-.259,.046),(y-.234,.043),(y-.23,.001)],3.16,8)
    for x in (-2.82,2.82):
        if wing==3 and x<0:continue
        plate(x,3.52,.94)
        for sign in (-1,1):
            rod(iron,(x,3.51,5.73),(x+sign*.243,3.76,5.73),.035,2.49)
            rod(iron,(x+sign*.243,3.76,5.78),(x+sign*.243,3.76,5.686),.055,3.37,7)
        rod(iron,(x,3.48,5.73),(x,3.48,5.56),.052,3.32)
        hoop(x,3.36,5.57,.132,.026)
    if wing not in (2,3):return
    x=0 if wing==2 else -2.78
    # Projecting oak jib and a braced hand winch below.
    box(wood,x,3.92,5.29,.194,.205,1.11,1.07)
    box(wood,x,3.56,5.68,.204,.933,.157,.82)
    rod(wood,(x,3.12,5.65),(x,3.88,4.91),.089,1.04,8)
    for z in (4.84,5.54):box(iron,x,3.92,z,.213,.221,.08,2.18)
    for side in (-1,1):
        u=x+side*.095
        box(iron,u,3.591,4.84,.041,.53,.092,2.4)
        plate(x+side*.31,1.28,.65)
        box(wood,x+side*.31,1.26,5.54,.106,.157,.48,.96)
        rod(iron,(x+side*.31,1.02,5.731),(x+side*.31,1.244,5.37),.031,2.83)
    rod(wood,(x-.081,3.416,4.84),(x+.081,3.416,4.84),.176,1.26,20)
    rod(iron,(x-.152,3.416,4.84),(x+.152,3.416,4.84),.044,3.9)
    rod(wood,(x-.388,1.308,5.415),(x+.483,1.308,5.415),.115,1.22,16)
    for i in range(13):
        u=x-.234+.036*i
        rod(STRAW,(u,1.308,5.415),(u+.033,1.308,5.415),.145,1.01+.12*(i%2),14)
    rod(iron,(x+.459,1.308,5.415),(x+.459,1.113,5.163),.033,3.42)
    rod(wood,(x+.446,1.113,5.163),(x+.633,1.113,5.163),.043,1.35)
    rod(STRAW,(x,1.31,5.27),(x,3.447,5.026),.019,1.57)
    for i in range(12):
        def p(j):return x,3.416+.189*sin(j*tau/24),4.84+.189*cos(j*tau/24)
        tube(STRAW,p(i),p(i+1),.019,.019,1.54,7)
    rod(STRAW,(x,3.416,4.651),(x,2.67,4.651),.019,1.57)
    hoop(x,2.596,4.651,.078,.018)
