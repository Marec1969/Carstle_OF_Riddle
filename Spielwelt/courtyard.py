"""A01 courtyard in metres. The roof ridge follows Z."""
import masonry
from math import sin, cos, pi, tau, dist
from random import Random

STONE, TILE, WOOD, CORD, WATER, IRON = 3, 1, 4, 5, 9, 10
rng=Random(882)
rand=rng.uniform

def block(q,pts,back,tone,edge=.013,material=STONE):
    # Four receding, individually cut arrises and deep mortar returns.
    def mix(p,b,t):return tuple(x+(y-x)*t for x,y in zip(p,b))
    w,h=dist(pts[0],pts[1]),dist(pts[0],pts[3])
    edge=min(edge,w*.17,h*.17)
    face=[]; rim=[]
    for i,p in enumerate(pts):
        a,b=pts[i^1],pts[3-i]
        d=edge*rand(.75,1.22)
        face.append(tuple(x+d*((y-x)/w+(z-x)/h) for x,y,z in zip(p,a,b)))
        rim.append(mix(p,back[i],d/dist(p,back[i])))
    u,v=rand(0,1),rand(0,1)
    q(material,*face,w/2.5,h/2.5,tone,u,v)
    for i in range(4):
        j=(i+1)%4
        span=dist(pts[i],pts[j])/2.5
        q(material,face[i],face[j],rim[j],rim[i],span,edge/2,tone*.88,u,v)
        q(material,rim[i],rim[j],back[j],back[i],span,dist(rim[i],back[i])/2.5,tone*.62,u,v)

def panel(q,point,a,b,y,Y,depth,tone,material=STONE):
    def layer(t):return [point(x,h,t) for x,h in [(a,y),(b,y),(b,Y),(a,Y)]]
    q(STONE,*layer(-.002),(b-a)/3,(Y-y)/3,.41)
    block(q,layer(depth),layer(-.005),tone,material=material)

def wall(box,tube,q,wing,rooms):
    # The two western bays share the room plan's full-width courtyard openings.
    west=[]
    if wing==1:
        start=-5.84
        for a,b in sorted((r['left']-r['width'],r['left']) for r in rooms.values()
                          if r['wing']==wing and not r['floor'] and r.get('openCourt')):
            west.append((start,a))
            start=b
        west.append((start,5.84))
    def plane(x,y,d):return x,y,5.84-d
    box(STONE,0,-.114,5.86,11.8,.17,.22,.46)
    for j in range(30):
        lo=j*.28
        for a,b in (west if wing==1 and j<9 else [(-5.84,2.49),(3.81,5.84)] if wing==3 and j<8 else [(-5.84,-3.81),(-2.49,2.49),(3.81,5.84)] if wing==2 and j<8 else [(-5.84,-3.81),(-2.49,-1.5),(1.5,2.49),(3.81,5.84)] if not wing and j<8 else [(-5.84,-1.5),(1.5,5.84)] if not wing and j<10 else [(-5.84,5.84)]):
            box(STONE,(a+b)/2,lo+.14,5.92,b-a,.28,.14,.45)
            while a<b-.01:
                end=a+rand(.4,.86)
                if end>b-.28:end=b
                panel(q,plane,a+.005,end-.005,lo+.005,lo+.275,
                      rand(.033,.056)+(.042 if j<2 and abs(a)<2.2 else 0),rand(.9,1.17))
                a=end

def vault(box,q):
    for s in (-1,1):box(STONE,s*1.52,-.082,8,.16,.17,4.55,.46)
    # Axial courses with staggered joints, set behind the outer arch.
    for sign in (-1,1):
        for j in range(4):
            z=5.75
            while z<10.22:
                end=z+rand(.42,.86)
                if end>10:end=10.22
                panel(q,lambda a,y,d:(sign*(1.535-d),y,a),z+.004,end-.004,j*.25+.004,
                      (j+1)*.25-.004,rand(.04,.06),rand(.83,1.08))
                z=end
            panel(q,lambda x,y,d:(sign*x,y,5.81-d),1.46,1.82,j*.25,(j+1)*.25-.009,.21,1.24,masonry.PORTAL)
    for i in range(19):
        a,b=i*pi/19,(i+1)*pi/19
        def arch(t,r,z):return r*cos(t),1+r*sin(t),z
        def arc(r,start,end):return [arch(t,r,z) for t,z in [(a,start),(b,start),(b,end),(a,end)]]
        q(STONE,*arc(1.54,5.75,10.26),.11,2,.42)
        z=5.76
        while z<10.24:
            end=z+rand(.44,.8)
            if end>10.01:end=10.25
            panel(q,lambda t,v,d:arch(t,1.53-d,v),a+.003,b-.003,z+.005,end-.005,
                  rand(.035,.052),rand(.85,1.12))
            z=end
        x,y,_=arch(a,1.5,0); X,Y,_=arch(b,1.5,0)
        q(STONE,(x,y,5.79),(X,Y,5.79),(X,2.81,5.79),(x,2.81,5.79),.13,.53,.78)
        key=i==9
        panel(q,lambda t,r,d:arch(t,r,5.82-d),a+.003,b-.003,1.46,1.95 if key else 1.81,
              .29 if key else .22,1.35 if key else rand(1.03,1.22),masonry.PORTAL)
    box(STONE,0,-.074,8,3.05,.10,4.52,.46)
    for j in range(10):
        for i in range(5):
            panel(q,lambda x,z,d:(x,d-.045,z),i*.6-1.495,i*.6-.905,
                  5.805+j*.44,6.235+j*.44,.039,rand(.87,1.17),masonry.GRANITE)

def paving(box,q):
    tiles=[]
    # Small setts on recessed mortar. Deterministic rows stop at the well opening.
    pick=Random(6217).uniform
    for a,b,z,Z in [(-5.85,5.85,-5.85,-.54),(-5.85,5.85,.54,5.8),
                    (-5.85,-.54,-.54,.54),(.54,5.85,-.54,.54)]:
        box(STONE,(a+b)/2,-.086,(z+Z)/2,b-a,.128,Z-z,.38)
        n=round((Z-z)/.179)
        for j in range(n):
            x=a
            while x<b-.001:
                end=x+pick(.157,.199)*(.58 if x==a and j%2 else 1)
                if end>b-.109:end=b
                lo=z+j*(Z-z)/n
                hi=z+(j+1)*(Z-z)/n
                y=pick(-.009,-.002)
                u,v=pick(.02,.81),pick(.02,.81)
                shade=pick(.82,1.29)
                cx,cz=(x+end)/2,(lo+hi)/2
                rx,rz=(end-x)/2-.003,(hi-lo)/2-.003
                cap=[];foot=[]
                for dx,dz in [(-.78,-1),(.78,-1),(1,-.78),(1,.78),(.78,1),(-.78,1),(-1,.78),(-1,-.78)]:
                    k=pick(.969,1.016)
                    cap.append((cx+dx*(rx-.007)*k,y,cz+dz*(rz-.007)*k))
                    foot.append((cx+dx*rx,-.023,cz+dz*rz))
                for i in range(8):
                    q(masonry.GRANITE,cap[i-1],cap[i],foot[i],foot[i-1],.044,.009,shade*pick(.62,.95),u,v)
                for i in range(0,8,2):
                    q(masonry.GRANITE,(cx,y+.004,cz),cap[i-2],cap[i-1],cap[i],.047,.048,shade,u,v)
                tiles.append((x+.014,end-.014,lo+.014,hi-.014,y+.003))
                x=end

    from yard_details import scatter
    scatter(q,tiles)

def well(box,tube,q,part):
    def cylinder(m,a,b,r,t=1,n=14):
        tube(m,a,b,r,r,t,n)
        tube(m,a,tuple(x+(x-y)*.001 for x,y in zip(a,b)),r,.001,t,n)
        tube(m,b,tuple(y+(y-x)*.001 for x,y in zip(a,b)),r,.001,t,n)
    def ring(r,y,a):return r*sin(a),y,r*cos(a)
    for j in range(-6,5):
        cap=j==4
        y,Y=j*.175,(j+1)*.175
        for k in range(14):
            a=(k+.5*(j%2))*tau/14
            b=a+tau/14
            r=.8 if cap else rand(.735,.757)
            shade=rand(1.13,1.34) if cap else rand(.88,1.15)*max(.28,1+j*.16)
            if cap:
                # One full-depth coping stone. No side panels intersect its bevels.
                def course(h,inner,outer,margin):
                    return [ring(rad,h,t) for t,rad in ((a+margin,inner),(b-margin,inner),
                                                        (b-margin,outer),(a+margin,outer))]
                top=course(Y-.005,.506,.784,.024)
                upper=course(Y-.021,.49,.8,.006)
                lower=course(y+.017,.49,.8,.006)
                base=course(y+.005,.502,.788,.021)
                # Retain the seeded variation of the following stones and roof.
                for _ in range(12):rng.random()
                u,v=rand(0,1),rand(0,1)
                q(STONE,*top,.14,.12,shade,u,v)
                q(STONE,*base,.14,.12,.73)
                for start,end,tone in [(top,upper,.88),(upper,lower,1),(lower,base,.75)]:
                    for i in range(4):
                        n=(i+1)%4
                        q(STONE,start[i],start[n],end[n],end[i],.14,.07,shade*tone,u,v)
                # Mortar is inset from all exposed planes, including the radial joints.
                for h in (y+.009,Y-.023):
                    q(STONE,*course(h,.52,.77,0),.14,.12,.41)
                for rad in (.52,.77):
                    q(STONE,ring(rad,y+.009,a),ring(rad,y+.009,b),
                      ring(rad,Y-.023,b),ring(rad,Y-.023,a),.14,.07,.41)
                continue
            for radius,bed in [(r,.69),(.49,.54)]:
                if radius==r and j<0:continue
                panel(q,lambda t,h,d:ring(bed+d,h,t),a+.006,b-.006,y+.005,Y-.005,
                      radius-bed,shade)
                q(STONE,ring(bed,y,a),ring(bed,y,b),ring(bed,Y,b),ring(bed,Y,a),.17,.09,.38)
    q(WATER,(-.53,-.94,-.53),(.53,-.94,-.53),(.53,-.94,.53),(-.53,-.94,.53))
    for s in (-1,1):
        x=s*.834
        box(WOOD,x,1.21,0,.177,2.44,.197,1.02,1.75)
        for y in (.16,.35,1.48,1.78,2.23):
            box(IRON,x,y,0,.192,.069,.213,1.75)
            for z in (-.11,.11):
                tube(IRON,(x,y,z),(x,y,z*1.14),.021,.009,2,8)
        box(WOOD,x,2.385,0,.164,.16,1.98,1.12)
        for sign in (-1,1):
            tube(WOOD,(x,1.91,0),(x,2.36,sign*.59),.078,.074,1.43,8)
            tube(WOOD,(s*1.18,2.17,sign*.89),(0,2.99,sign*.89),.093,.093,1.35,8)
        box(WOOD,s*1.15,2.156,0,.104,.125,1.96,1.24)
        for row in range(8):
            a=row/8;b=(row+1)/8
            def board(t,z):return (s*t*1.19,3-.82*t,z)
            q(WOOD,board(a,-.98),board(a,.98),board(b,.98),board(b,-.98),1,.7,.78+.07*(row%3))
            q(WOOD,board(b,-.98),board(b,.98),(b*s*1.19,3.04-.82*b,.98),
              (b*s*1.19,3.04-.82*b,-.98),1,.05,.6)
        for j in range(7):
            for i in range(11):
                a=j/7; b=(j+1)/7
                z=-1+i*2/11; Z=z+2/11-.003
                def tile(u,v,h):return s*u*1.2,3.042-.82*u+h,v
                tone=rand(.96,1.25)
                q(TILE,tile(a,z,0),tile(a,Z,0),tile(b,Z,.025),tile(b,z,.025),.13,.12,tone,i*.13,j*.12)
                q(TILE,tile(b,z,.025),tile(b,Z,.025),tile(b,Z,-.009),tile(b,z,-.009),.13,.02,tone*.63)
                for v in (z,Z):
                    q(TILE,tile(a,v,0),tile(b,v,.025),tile(b,v,-.009),tile(a,v,-.009),.1,.02,.72)
    for j in range(10):
        cylinder(TILE,(0,3.05,-1+j*.2),(0,3.05,-.804+j*.2),.079,1.15)
    # Oaken windlass with iron ferrules and a continuous coil of hemp.
    cylinder(WOOD,(-.964,1.63,0),(.966,1.63,0),.097,1.25,24)
    for x in (-.96,-.7,-.31,.31,.7,.96):
        cylinder(IRON,(x-.026,1.63,0),(x+.026,1.63,0),.109,1.92,20)
    for i in range(241):
        a=tau*i/15
        point=(-.16+i*.32/240,1.63+.106*sin(a),.106*cos(a))
        if i:tube(CORD,prev,point,.011,.011,2.4,6)
        prev=point
    with part('questDiveLine',(.16,1.63,.106)):
        cylinder(CORD,prev,(.16,1.195,.106),.013,2.6)
    with part('questDiveCrank',(1,1.63,0)):
        cylinder(IRON,(.93,1.63,0),(1.055,1.63,0),.047,2)
        cylinder(IRON,(1.039,1.63,0),(1.039,1.347,.215),.035,2.1,8)
        cylinder(IRON,(1.01,1.347,.215),(1.34,1.347,.215),.024,2)
        cylinder(WOOD,(1.088,1.347,.215),(1.316,1.347,.215),.048,1.34,18)
        for x in (1.087,1.319):cylinder(IRON,(x-.012,1.347,.215),(x+.012,1.347,.215),.052,2)
    with part('questBucket',(.16,1.195,.106)):
        def bucket(t,y,r):return .16+r*cos(t),y,.106+r*sin(t)
        for i in range(16):
            a=i*tau/16;b=a+tau/16-.013
            for d in (0,-.017):
                q(WOOD,bucket(a,.615,.134+d),bucket(b,.615,.134+d),bucket(b,1,.181+d),
                  bucket(a,1,.181+d),.062,.45,rand(1.12,1.7) if not d else .72,i/16)
            q(WOOD,bucket(a,1,.181),bucket(b,1,.181),bucket(b,1,.164),bucket(a,1,.164),.06,.02,1.72)
        cylinder(WOOD,(.16,.61,.106),(.16,.625,.106),.134,.73)
        for y in (.66,.89,.957):
            r=.14+.122*(y-.615)
            tube(IRON,(.16,y-.018,.106),(.16,y+.018,.106),r,r+.004,1.94,16)
        # Incised horse, hauling line and inverted pail on the inner stave.
        def mark(x,y):
            r=.162+.122*(y-1)
            return .16+r*sin(x),y,.106-r*cos(x)
        for path in [[(-.61,.948),(-.28,.948),(-.21,.973),(-.14,.962)],
                     [(-.59,.949),(-.63,.917)],[(-.31,.949),(-.27,.915)],
                     [(-.16,.954),(.36,.978),(.36,.96)],
                     [(.23,.936),(.28,.96),(.44,.96),(.49,.936),(.23,.936)],
                     [(.31,.936),(.31,.921)],[(.42,.936),(.42,.921)]]:
            for a,b in zip(path,path[1:]):cylinder(IRON,mark(*a),mark(*b),.0018,.64,5)
        for i in range(21):
            a=i*pi/20
            point=(.16+.189*cos(a),.95+.243*sin(a),.106)
            if i:tube(IRON,prev,point,.011,.011,2.45,8)
            prev=point
        for s in (-1,1):
            cylinder(IRON,(.16+s*.165,.95,.106),(.16+s*.202,.95,.106),.026,2.2)
