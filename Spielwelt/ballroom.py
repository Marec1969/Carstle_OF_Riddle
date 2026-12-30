"""R1-2 / R2-2. Long gallery in local metres above the second landing."""
from math import sin,cos,tau,pi
from random import Random
from finishes import LINEN as white, STRAW as gold, WALNUT as oak
from masonry import WINDOW as trim, IVORY, VERDE
from food import forms
from paintings import gallery
from daily import daily
from hearth import hearth

def ballroom(room,box,tube,q,part,level):
    rod,profile,oval=forms(tube,q)
    rand=Random(1287).uniform
    iron=10
    # Marble slabs with individual veins, dark perimeter and an inlaid compass.
    box(iron,0,-.074,8,10.81,.128,4.01,1.81)
    for i in range(18):
        for j in range(6):
            x,z=(i-8.5)*.6,8+(j-2.5)*room['depth']/6
            rim=i in (0,17) or j in (0,5)
            m,k=(VERDE,rand(.91,1.19)) if rim else (IVORY,rand(.94,1.11))
            box(m,x,-.013,z,.595,.026,room['depth']/6-.005,k)
            for _ in range(3):
                v=rand(-.19,.19)
                slope=rand(-.31,.31)
                for n in range(6):
                    a=x-.291+n*.097
                    b=max(-.28,min(.28,v+slope*.19+rand(-.047,.047)))
                    w=rand(.004,.016)
                    q(m,(a,.001,z+v),(a,.001,z+v+.004),(a+.097,.001,z+b+w),(a+.097,.001,z+b),.03,.01,k*(1.19 if rim else rand(.84,1.08)))
                    v=b
    for s in (-1,1):
        for a in (1.24,1.33):
            box(gold,0,.002,8+s*a,7.2+2*a,.004,.021,1.49)
            box(gold,s*(3.6+a),.002,8,.021,.004,2*a,1.49)
    def p(i,r,h):return r*cos(i*tau/64),h,8+r*sin(i*tau/64)
    for i in range(64):
        for r,R,m,t in [(0,.9,iron,2.38),(.9,.939,gold,1.37),(.939,.978,iron,2.21),(.978,.995,gold,1.46)]:
            q(m,p(i,r,.004),p(i+1,r,.004),p(i+1,R,.004),p(i,R,.004),.03,.01,t)
    for i in range(0,64,4):
        for s in (-1,1):
            q(gold if s==1 else white,p(i,0,.006),p(i+s*2,.294,.006),p(i,.86 if i%8==0 else .58,.006),p(i,0,.006),.04,.04,1.46)
    hall_shell(room,box,tube,q,True)
    for i,item in enumerate(room['furniture']):
        hearth(dict(room,furniture=[item]),box,tube,q,part,level,i)
    gallery(room,box,q)
    daily('R1-2',room,box,tube,q)
    lamp=room['chandelier']
    cx,cz=room['left']-lamp['x'],9.8-lamp['y']
    profile(gold,cx,cz,[(2.004,.005),(2.076,.086),(2.127,.113),(2.194,.047),(2.28,.092),(2.399,.031),(2.53,.057),(2.623,.037),(2.69,.183)],1.51,20)
    # Scalloped bead chains hang from every second arm of the outer crown.
    for i in range(12):
        def link(t):
            a=(i+t)*tau/12
            return cx+.99*cos(a),2.13-.113*sin(pi*t),cz+.99*sin(a)
        for j in range(8):
            tube(gold,link(j/8),link((j+1)/8),.007,.007,1.63,6)
            if j%2:oval(white,*link(j/8),.015,.021,1.98)
    for n,r,h in [(lamp['count'],lamp['r'],2.116),(lamp['inner'],lamp['r']*.55,2.307)]:
        def point(i,a,y):return cx+a*cos(tau*i/n),y,cz+a*sin(tau*i/n)
        for i in range(n):
            for dh in (0,.056):
                tube(gold,point(i,r-.075,h+dh),point(i+1,r-.075,h+dh),.018,.018,1.62,8)
            if i%3==0:
                tube(gold,point(i,.043,2.59),point(i,r-.075,h+.06),.013,.013,1.63,7)
                tube(gold,point(i,.048,h+.062),point(i,r-.075,h),.019,.019,1.28,7)
            tube(gold,point(i,r-.123,h-.028),point(i,r,h+.072),.019,.025,1.48,8)
            x,_,z=point(i,r,h)
            profile(gold,x,z,[(h+.036,.02),(h+.07,.067),(h+.082,.066),(h+.089,.031)],1.74,10)
            profile(white,x,z,[(h+.089,.025),(h+.208,.023),(h+.21,.002)],1.89,10)
            profile(1,x,z,[(h+.211,.003),(h+.24,.019),(h+.296,.001)],5.66,8)
            u,_,v=point(i,r-.075,h)
            profile(white,u,v,[(h-.103,.001),(h-.056,.029),(h-.013,.004)],2.14,6)

def hall_shell(room,box,tube,q,curtains):
    rod,_,oval=forms(tube,q)
    iron,red=10,20
    plain=room['name']=='Burgkapelle'
    box(oak,0,2.746,8,10.86,.098,4.02,.71)
    box(3,-5.431 if room["passages"][0] not in (None,"T2") else 5.431,1.35,8,.18,2.7,4,.94)
    for i in range(10):
        x=(i-4.5)*1.17
        box(oak,x,2.636,8,.096,.135,4,1.18)
        if not plain:box(gold,x,2.564,8,.018,.012,3.95,1.27)
    for z in (() if plain else (6.34,7.42,8.58,9.66)):
        box(oak,0,2.643,z,10.75,.104,.082,1.37)
    for s in (-1,1):
        def wall(d):return 8+s*(room['depth']/2-d)
        box(3,0,1.35,wall(-.046),10.8,2.7,.092,1.19)
        for h,a,b,m,k in [(.33,.66,.077,oak,1.03),(.108,.118,.141,oak,1.32),(.68,.083,.138,oak,1.21),(.724,.014,.143,gold,1.31),(2.53,.145,.158,oak,1.19),(2.456,.029,.152,gold,1.44)]:
            if plain and m==gold:continue
            box(m,0,h,wall(.031),10.79,a,b,k)
        for i in range(19):box(oak,(i-9)*.58,.389,wall(.077),.033,.49,.038,1.47)
        for t in room['outer' if s>0 else 'court']:
            x=room['left']-t
            for a in (-1,1):
                box(trim,x+a*.295,1.47,wall(.084),.084,1.42,.09,1.26)
                box(trim,x,1.47+a*.698,wall(.09),.72,.079,.17,1.42)
                for j in range(-2,3):
                    h=1.47+j*.231
                    rod(iron,(x-.25,h-.123*a,wall(.105)),(x+.25,h+.123*a,wall(.105)),.006,1.45,5)
            box(oak,x,1.47,wall(.13),.028,1.33,.047,1.44)
            if not curtains:continue
            rod(gold,(x-.578,2.346,wall(.194)),(x+.578,2.346,wall(.194)),.021,1.6)
            for side in (-1,1):
                oval(gold,x+side*.584,2.346,wall(.194),.042,.044,1.85)
                # Folds narrow at the tie and flare towards the hem.
                def fold(i,j,d=0):
                    u=i/16
                    h=(.13,.166,.74,1.04,1.102,1.54,2.31)[j]
                    b=(.322,.32,.213,.124,.127,.235,.429)[j]
                    a=(.407,.408,.411,.421,.421,.371,.298)[j]
                    return x+side*(a+b*(u-.5)),h,wall(.198+.119*b*cos(u*tau*4)+d)
                for i in range(16):
                    for j in range(6):
                        band=j in (0,3)
                        q(gold if band else red,fold(i,j),fold(i+1,j),fold(i+1,j+1),fold(i,j+1),.04,.06,1.53 if band else .94+.44*cos((i+.5)*pi/2))
                a=x+side*.368
                rod(gold,(a,1.077,wall(.23)),(a-side*.065,.909,wall(.246)),.009,1.61)
                tube(gold,(a-side*.065,.914,wall(.246)),(a-side*.065,.813,wall(.246)),.014,.042,1.51)
            for i in range(24):
                def swag(j,h):
                    u=j/24
                    return x+(u-.5)*1.07,2.343-h*(.09+.209*sin(pi*u)),wall(.261+.014*cos(u*8*tau))
                for a,b,m in [(0,.9,red),(.9,1,gold)]:
                    q(m,swag(i,a),swag(i+1,a),swag(i+1,b),swag(i,b),.03,.06,1.1+.26*cos(i*pi/3))
