"""R4-1. Bound volumes in three oak cases, in local upper-floor metres."""
from random import Random
from finishes import WALNUT,STRAW,LINEN,OLIVE

def library(room,box,q):
    rng=Random(4141)
    rand=rng.uniform
    palette=[(20,.44),(20,.72),(WALNUT,.69),(WALNUT,1.14),
             (OLIVE,.64),(OLIVE,.43),(10,2.38),(10,3.54),(1,1.12),(LINEN,.98)]
    for item in room['furniture']:
        x,z=room['left']-item['x'],9.8-item['y']
        side=item['face']=='right'
        width=max(item['w'],item['d'])
        def point(u,y,v):
            if side:return x-v,y,z-u
            if item['face']=='outer':return x-u,y,z+v
            return x+u,y,z-v
        def block(m,u,y,v,w,h,d,t):
            box(m,*point(u,y,v),d if side else w,h,w if side else d,t)
        def strip(m,u,y,v,w,h,t):
            q(m,point(u-w/2,y,v),point(u+w/2,y,v),
              point(u+w/2,y+h,v),point(u-w/2,y+h,v),.06,.04,t)
        block(WALNUT,0,1.08,-.185,width,2.08,.044,.63)
        for s in (-1,1):
            u=s*(width-.073)/2
            block(4,u,1.08,0,.072,2.08,.4,.92)
            block(WALNUT,u,1.07,.2,.047,1.94,.027,1.32)
            for y in (.16,1.99):block(4,u,y,.197,.09,.072,.036,1.24)
        for y,h,d,t in [(.062,.12,.43,.83),(2.09,.064,.412,1.05),(2.15,.059,.43,1.22)]:
            block(4,0,y,0,width,h,d,t)
        for row in range(5):
            floor=.142+row*.39
            block(4,0,floor-.018,.008,width-.142,.036,.381,1.04)
            block(WALNUT,0,floor-.017,.202,width-.145,.024,.014,1.11)
            u=-width/2+.088
            limit=width/2-.086
            while limit-u>.046:
                w=min(rand(.046,.104),limit-u)
                h=rand(.189,.34)
                front=rand(.101,.189)
                d=rand(.155,min(.238,front+.144))
                m,t=rng.choice(palette)
                t*=rand(.89,1.09)
                mid=u+w/2
                block(m,mid,floor+h/2,front-d/2,w,h,d,t)
                # Recessed parchment edge and raised leather spine.
                a,b=u+.005,u+w-.005
                top=floor+h+.001
                q(LINEN,point(a,top,front-.013),point(b,top,front-.013),
                  point(b,top,front-d+.004),point(a,top,front-d+.004),.05,.16,rand(.97,1.42))
                # Faceted convex binding with a narrow highlight along the shoulder.
                curve=[(-.5,0),(-.32,.006),(.16,.008),(.36,.005),(.5,0)]
                for ((l,a),(r,b)),tone in zip(zip(curve,curve[1:]),(.81,1.04,1.19,.87)):
                    q(m,point(mid+l*w,floor,front+a),point(mid+r*w,floor,front+b),
                      point(mid+r*w,floor+h,front+b),point(mid+l*w,floor+h,front+a),.04,.21,t*tone)
                trim=STRAW if rng.random()<.54 else WALNUT
                for frac in ((.1,.84) if h<.26 else (.09,.28,.74,.87)):
                    strip(trim,mid,floor+h*frac,front+.009,w*.86,.007,1.53 if trim==STRAW else .76)
                if rng.random()<.49:
                    strip(WALNUT,mid,floor+h*.46,front+.009,w*.8,.047,.52)
                    for dy in (.006,.033):strip(STRAW,mid,floor+h*.46+dy,front+.011,w*.55,.004,1.66)
                u+=w+rand(.001,.006)
                if rng.random()<.081:u+=rand(.039,.125)
