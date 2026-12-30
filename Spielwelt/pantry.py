"""R4. Shelves and provisions in east wing coordinates."""
import masonry
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,tau,pi
from random import Random

def pantry(room,box,tube,q):
    tile,stone,oak,bark,leaf,iron,red=1,3,4,5,7,10,20
    rng=Random(419)
    rand=rng.uniform
    from food import forms
    rod,profile,oval=forms(tube,q)
    rail,*shelves=room['furniture']
    z=9.8-rail['y']
    box(WALNUT,room['left']-rail['x'],2.27,z,rail['w'],.15,.135,1.14)
    for pos in room['court']:
        x=room['left']-pos
        for side in (-1,1):box(masonry.WINDOW,x+side*.298,1.37,6.046,.09,1.216,.149,1.11)
        for y in (.73,2):box(masonry.WINDOW,x,y,6.06,.78,.115,.26,1.41)
        for y in (1.14,1.61):box(iron,x,y,6.04,.52,.027,.039,2.3)
        box(oak,x,1.37,6.05,.037,1.2,.06,1.13)
    for i,pos in enumerate(rail['hooks']):
        x=room['left']-pos
        box(iron,x,2.26,z,.045,.18,.145,2.1)
        path=[(x,2.2,z),(x,2.07,z)]
        for j in range(1,10):
            a=pi+j*pi/8
            path.append((x+.05+.05*cos(a),2.07+.05*sin(a),z))
        for a,b in zip(path,path[1:]):rod(iron,a,b,.012,2.7,7)
        x+=.05
        for sign in (-1,1):rod(bark,(x,2.025,z),(x+sign*.029,1.92,z),.006,2.2)
        if i<2:
            h=1.92
            profile(stone,x,z,[(h-.1,.027),(h+.015,.026),(h+.043,.042),(h+.059,.001)],1.56)
            shape=[(0,.044),(.12,.06),(.24,.124),(.34,.155),(.46,.13),(.53,.055),(.54,.001)]
            profile(tile,x,z,[(h-d*(.81 if i else 1.17),r*(.78 if i else 1)) for d,r in shape],1.65 if i else .99,18,.82)
            for y in (1.884,1.897,1.91):rod(bark,(x,y,z),(x,y+.01,z),.054,2.5)
        elif i==4:
            for sign in (-1,1):rod(bark,(x,1.92,z),(x+sign*.119,1.83,z),.005,2.3)
            path=[(x-.119,1.83,z)]+[(x-.119*cos(j*pi/14),1.55-.119*sin(j*pi/14),z) for j in range(15)]+[(x+.119,1.83,z)]
            for a,b in zip(path,path[1:]):rod(tile,a,b,.041,1.32,12)
        else:
            for side in (-1,1):
                u=x+side*.06
                n=1 if i==3 else 3 if i==2 else 4
                length=rand(.49,.74)/n
                rod(bark,(x,1.93,z),(u,1.86,z),.005,2)
                rod(bark,(u,1.86,z),(u,1.86-n*length,z),.005,2)
                for k in range(n):
                    h=1.86-k*length
                    r=.047 if n==1 else .038
                    profile(tile,u,z,[(h,.003),(h-.025,r),(h-length+.038,r),(h-length+.01,.004)],rand(.86,1.43),12)
    for kind,item in enumerate(shelves):
        if item['name'].startswith('Maisregal'):kind=1
        x=room['left']-item['x'];z=9.8-item['y']
        def pt(u,h,v):return (x-v,h,z+u) if kind==1 else (x+u,h,z+v)
        def plank(u,h,v,w,H,d,t=1,m=WALNUT):
            box(m,*pt(u,h,v),d if kind==1 else w,H,w if kind==1 else d,t)
        w=max(item['w'],item['d'])
        for side in (-1,1):
            for v in (-.17,.17):plank(side*(w/2-.044),1,v,.079,2,.079,.77)
        for j in range(5):plank(0,.15+j*.45,0,w,.063,.425,1.22)
        for j in range(4):
            h=.183+j*.45
            count=5 if kind==0 else 1 if kind==1 else 3
            width=(w-.19)/count
            for k in range(count):
                u=width*(k-(count-1)/2)
                if kind==0:
                    X,_,Z=pt(u,h,0)
                    r=rand(.155,.184)
                    H=rand(.265,.33)
                    if (j+k)%3==0:
                        profile(LINEN,X,Z,[(h,r*.77),(h+.07,r),(h+.21,r*.79),(h+.24,r*.9),(h+.25,r*.78)],1.2,14)
                        profile(STRAW,X,Z,[(h+.24,r*.8),(h+.275,.001)],1.85,14)
                        for _ in range(32):
                            a=rand(0,tau);d=rand(.01,r*.72)
                            Y=h+.275-d*.24
                            profile(STRAW,X+d*cos(a),Z+d*sin(a),[(Y-.009,.013),(Y+.013,.001)],rand(1.7,2.65),5)
                        continue
                    profile(LINEN,X,Z,[(h,r*.77),(h+.065,r),(h+H*.71,r*.94),(h+H,.048),(h+H+.052,.09),(h+H+.047,.001)],rand(.91,1.45),14)
                    rod(iron,(X,h+H-.007,Z),(X,h+H+.012,Z),.056,2.3)
                    continue
                for sign in (-1,1):
                    for y in (.044,.139):plank(u,h+y,.18*sign,width-.02,.085,.023,1.55)
                    plank(u+sign*(width/2-.026),h+.095,0,.03,.19,.34,1.25)
                plank(u,h+.108,0,width-.05,.137,.33,.79,bark)
                if kind==1:
                    for m in range(7):
                        a=u+(m-3)*.103
                        p=pt(a,h+.176,-.138);b=pt(a+rand(-.04,.04),h+rand(.248,.343),.116)
                        tube(STRAW,p,b,.051,.033,rand(1.65,2.1),9)
                        for l in range(7):
                            t=l/7
                            c=tuple(A+(B-A)*t for A,B in zip(p,b))
                            rod(STRAW,c,(c[0]+.022,c[1]+.009,c[2]),.054-.018*t,rand(1.39,1.92),9)
                        tube(bark,b,pt(a,h+.31,.16),.033,.004,2.37,8)
                else:
                    mat,tone=[(leaf,1.58),(tile,1.23),(bark,2.67)][k]
                    for _ in range(54):
                        X,Y,Z=pt(u+rand(-.276,.276),h+rand(.17,.193),rand(-.135,.135))
                        profile(mat,X,Z,[(Y-.017,.001),(Y,.026),(Y+.018,.001)],tone*rand(.8,1.2),6)
