"""R2 windlasses. Gate shaft along Z, bridge shaft along X."""
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,tau

def windlass(box,tube,q,part,x,z,gate,brake=None):
    if gate:
        mechanism(box,tube,q,part,x,z,True)
        return
    # Quarter turn about the drum: old crank direction -Z becomes +X.
    def turn(p):return x-p[2],p[1],z+p[0]
    def timber(m,u,h,v,w,t,d,*args):box(m,x-v,h,z+u,d,t,w,*args)
    def shaft(m,a,b,*args):tube(m,turn(a),turn(b),*args)
    def face(m,a,b,c,d,*args):q(m,turn(a),turn(b),turn(c),turn(d),*args)
    mechanism(timber,shaft,face,lambda name,p:part(name,turn(p)),0,0,False)
    bridge_brake(box,tube,q,part,x,z,brake)
    for i in (-1,1):
        a=x+i*.22
        b=z+.154
        # Both ropes leave the same tangent of the winding drum. Each
        # guide is carried between cheeks suspended from the ceiling.
        def line(m,p,r,radius,k):tube(m,p,r,radius,radius,k,14)
        line(5,(a,1.27,b),(a,2.17,b),.019,2.45)
        for side in (-1,1):
            box(10,a+side*.061,2.424,b+.084,.018,.59,.071,2.3)
        line(10,(a-.09,2.17,b+.084),(a+.09,2.17,b+.084),.024,3.2)
        for j in range(3):
            u=a+(j-1)*.03
            line(10,(u-.015,2.17,b+.084),(u+.015,2.17,b+.084),.069 if j==1 else .099,2.15)
        def wrap(t):return a,2.17+.084*sin(t),b+.084*(1-cos(t))
        for j in range(8):line(5,wrap(j*tau/32),wrap((j+1)*tau/32),.018,2.48)
        line(5,wrap(tau/4),(a,2.254,10.08),.018,2.48)
        line(10,(a,2.254,9.94),(a,2.254,10.03),.065,1.79)
        line(5,(a,2.254,10.08),(a,3.05,10.08),.018,2.31)
        line(5,(a,3.05,10.08),(i*1.43,3.05,10.08),.018,2.31)
        line(5,(i*1.43,3.05,10.08),(i*1.43,3.05,10.4),.018,2.31)

def bridge_brake(box,tube,q,part,x,z,b):
    # A single forged pawl on the window-side upright. The short heel
    # bears on the ratchet teeth, the grip clears the crank when tipped.
    iron=10
    px,y,pz=x+.58,b['pivotHeight'],z+b['offsetZ']
    cx,cy= x+b['offsetX'],b['height']
    def rod(m,a,c,r,k,n=12):
        tube(m,a,c,r,r,k,n)
        tube(m,c,(c[0]+.001,c[1],c[2]),r,.001,k,n)
    box(iron,x+.471,y,pz-.062,.153,.211,.157,2.35)
    for h in (y-.074,y+.074):
        rod(iron,(x+.51,h,pz-.087),(x+.563,h,pz-.087),.018,3.35,6)
    rod(iron,(x+.43,y,pz),(px+.115,y,pz),.029,3.3)
    with part('questBrake',(px,y,pz)):
        rod(iron,(px-.027,y,pz),(px+.081,y,pz),.054,2.38)
        rod(iron,(px+.081,y,pz),(px+.103,y,pz),.035,3.86,8)
        rod(iron,(px,y,pz),(px,y-.022,pz-.088),.021,3.1)
        box(iron,px,y-.028,pz-.093,.048,.045,.031,3.25)
        # Bent iron shank and a turned hardwood grip with two ferrules.
        r,h=b['width']/2,b['sizeY']/2
        rod(iron,(px+.048,y,pz),(cx,y+.017,pz),.026,2.9)
        rod(iron,(cx,y+.017,pz),(cx,cy-h+.025,pz),.026,2.9)
        rings=[(-1,.52),(-.91,.87),(-.67,.88),(-.52,.74),(.27,.75),
               (.62,.93),(.8,1),(.89,.97),(.97,.71),(1,.001)]
        for (u,a),(v,d) in zip(rings,rings[1:]):
            band=u in (-.91,.8)
            tube(iron if band else 1,(cx,cy+h*u,pz),(cx,cy+h*v,pz),
                 r*a,r*d,3.54 if band else 2.15,14)
        rod(iron,(cx,cy-h*.78,pz-r*.94),(cx,cy-h*.78,pz+r*.94),.009,3.9,8)

def mechanism(box,tube,q,part,x,z,gate):
    oak,rope,iron=4,5,10
    sign=1 if gate else -1
    tag='g' if gate else 'b'
    def rod(mat,a,b,r,t=1,n=12):
        tube(mat,a,b,r,r,t,n)
        for u,v in ((a,b),(b,a)):
            tube(mat,u,tuple(i+.001*(i-j) for i,j in zip(u,v)),r,.0001,t,n)
    def gear(y,r,teeth):
        # Concentric rim, six radial spokes and tapered tooth flanks.
        a=z-.58
        def xy(rad,t,depth):return x+rad*cos(t),y+rad*sin(t),a+depth
        for k in range(teeth):
            points=[(r-.014,(k-.5)/teeth),(r-.014,(k-.25)/teeth),
                    (r+.013,(k-.19)/teeth),(r+.013,(k+.19)/teeth),
                    (r-.014,(k+.25)/teeth),(r-.014,(k+.5)/teeth)]
            for (p,t),(P,T) in zip(points,points[1:]):
                q(iron,xy(p,t*tau,-.03),xy(P,T*tau,-.03),xy(P,T*tau,.03),xy(p,t*tau,.03),.02,.04,2.57)
                for d in (-.03,.03):
                    q(iron,xy(p,t*tau,d),xy(P,T*tau,d),xy(r-.052,T*tau,d),xy(r-.052,t*tau,d),.03,.03,3.55 if gate else 3.13)
        tube(iron,(x,y,a-.03),(x,y,a+.03),r-.052,r-.052,1.64,teeth*3)
        for j in range(6):
            t=tau*j/6
            rod(iron,(x,y,a),xy(r-.038,t,0),.021,3.09,8)
            rod(iron,xy(r-.034,t,-.03),xy(r-.034,t,-.039),.011,5.1,8)
        rod(iron,(x,y,a-.074),(x,y,a+.12),.049,2.12)
    for dz in (-.46,.46):
        box(WALNUT,x,.105,z+dz,.89,.21,.17,1.05)
        for s in (-1,1):
            box(WALNUT,x+s*.234,.83,z+dz,.124,1.59,.131,1.05)
            for h in (.28,1.45):
                box(iron,x+s*.234,h,z+dz,.132,.066,.148,1.7)
                rod(iron,(x+s*.234,h,z+dz-.07),(x+s*.234,h,z+dz-.094),.016,2)
        box(WALNUT,x,1.52,z+dz,.68,.13,.145,.92)
        box(WALNUT,x,1.09,z+dz,.5,.61,.09,.81)
        for side in (-1,1):
            for h in (.48,1.28):
                box(1,x+side*.234,h,z+dz,.129,.034,.136,1.14)
    for s in (-1,1):box(WALNUT,x+s*.23,.21,z,.116,.147,1.27,.85)
    with part(tag+'drum',(x,1.27,z)):
        gear(1.27,.26,24)
        rod(1,(x,1.27,z-.627),(x,1.27,z-.593),.066,1.79,18)
        rod(iron,(x,1.27,z-.652),(x,1.27,z-.626),.032,4.27,6)
        rod(oak,(x,1.27,z-.42),(x,1.27,z+.42),.134,1.12,24)
        for k in (-1,1):
            rod(iron,(x,1.27,z+k*.34),(x,1.27,z+k*.385),.211,1.8,24)
        for j in range(21):
            a=z-.32+j*.031
            tube(1,(x,1.27,a),(x,1.27,a+.03),.158,.158,1.68,24)
    with part(tag+'crank',(x,.88,z)):
        gear(.88,.13,12)
        rod(iron,(x,.88,z-.65),(x,.88,z-.716),.044,2.25)
        rod(iron,(x,.88,z-.70),(x+sign*.206,.795,z-.70),.028,2.3,8)
        rod(WALNUT,(x+sign*.206,.795,z-.70),(x+sign*.206,.795,z-.89),.038,1.87)
        rod(iron,(x+sign*.206,.795,z-.88),(x+sign*.206,.795,z-.91),.043,2.1)
    if not gate:return
    with part(tag+'lever',(x-sign*.31,1.47,z-.575)):
        rod(iron,(x-sign*.31,1.47,z-.575),(x-sign*.36,1.86,z-.575),.019,2.13)
        rod(1,(x-sign*.36,1.82,z-.575),(x-sign*.373,1.95,z-.575),.042,1.47)
    for i in (-1,1):
        a=x+i*.152
        b=z+i*.22
        if gate:
            # Alternating links run from the drum up to the guide sheaves.
            def link(h,k,t):
                return (a+(.026 if k%2 else .009)*cos(t),h+.041*sin(t),b+(.009 if k%2 else .026)*cos(t))
            for k in range(16):
                for j in range(10):
                    h=1.27+k*.06
                    tube(iron,link(h,k,j*tau/10),link(h,k,(j+1)*tau/10),.007,.007,2.37,6)
            rod(iron,(a,2.175,b-.044),(a,2.175,b+.044),.096,1.95)
            rod(iron,(a,2.25,b),(1.44,2.25,b),.021,1.88)
