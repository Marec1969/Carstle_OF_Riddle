"""A01 north elevation. The portal plane is z=10.2, the axle is z=12.6."""
from math import cos, sin, pi, sqrt, hypot
from random import Random

STONE, ROOF, WOOD, ROCK, IRON = 3, 1, 4, 6, 10

def facade(box, tube, quad):
    rng = Random(402)
    rand = rng.uniform

    # A recessed mortar bed and pitched edges keep the joints visible in stereo.
    def ashlar(points, z, back, tone, bevel=.016):
        cx, cy = (sum(axis)/4 for axis in zip(*points))
        face = [(x+bevel*(1 if x<cx else -1), y+bevel*(1 if y<cy else -1), z)
                for x,y in points]
        rim = [(x,y,z-bevel) for x,y in points]
        width = hypot(*[b-a for a,b in zip(points[0],points[1])])
        height = hypot(*[b-a for a,b in zip(points[0],points[3])])
        u,v = rand(0,1),rand(0,1)
        quad(STONE,*face,width/2.5,height/2.5,tone,u,v)
        for i in range(4):
            j=(i+1)%4
            span=(height if i%2 else width)/4
            quad(STONE,face[i],face[j],rim[j],rim[i],span,bevel/3,tone*.94,u,v)
            if back<z-bevel:
                quad(STONE,rim[i],rim[j],(*points[j],back),(*points[i],back),
                     span,(z-back)/4,tone*.72,u,v)

    def course(left,right,bottom,top,front,back,tone):
        ashlar([(left,bottom),(right,bottom),(right,top),(left,top)],front,back,tone)

    def wall(left,right,lo,hi):
        if right-left<.01:return
        quad(STONE,(left,lo,10.15),(right,lo,10.15),(right,hi,10.15),(left,hi,10.15),
             (right-left)/4,(hi-lo)/4,.51,left/4,-hi/4)
        x=left
        while x<right:
            end=x+rand(.39,.91)
            if end>right-.28:end=right
            foot=lo<.55
            course(x+.004,end-.004,lo+.005,hi-.005,10.2+rand(-.014,.016)+(.075 if foot else 0),
                   10.145,rand(.87,1.14)*(.82 if foot else 1))
            x=end

    for floor in range(3):
        base=floor*2.8
        windows=[-3.65,3.65] if floor==0 else [-4.35,-1.25,1.25,4.35]
        for row in range(10):
            lo=base+.28*row
            for left,right in ([(-7,-1.5),(1.5,7)] if floor==0 else [(-7,7)]):
                for x in windows:
                    if 3<=row<7 and left<x<right:
                        wall(left,x-.3,lo,lo+.28)
                        left=x+.3
                wall(left,right,lo,lo+.28)
        for x in windows:
            y=base+1.4
            box(IRON,x,y,9.75,.65,1.16,.06,.24)
            if (floor,x) in ((0,-3.65),(1,1.25),(2,-1.25)):
                quad(24,(x-.29,y-.56,9.81),(x+.29,y-.56,9.81),
                     (x+.29,y+.56,9.81),(x-.29,y+.56,9.81))
            for s in (-1,1):
                box(STONE,x+s*.33,y,9.98,.09,1.12,.52,.73)
                for j in range(3):
                    a=x+s*.38
                    course(a-.083,a+.083,y-.56+j*.374,y-.194+j*.374,10.29,10.12,1.19)
                box(STONE,x,y+s*.61,10.03,1.07,.145,.69,1.2)
                box(WOOD,x+s*.256,y,9.88,.06,1.06,.12,.68)
                box(IRON,x+s*.142,y,10.017,.026,1.08,.031,1.48)
                box(IRON,x,y+s*.23,10.035,.6,.033,.033,1.55)
            box(WOOD,x,y,9.9,.052,1.08,.1,.86)
    for y in (3.08,5.6,8.22):
        box(STONE,0,y,10.24,14,.11,.21,1.14)
        box(STONE,0,y-.09,10.20,14,.073,.15,.83)
    for i in range(-10,11):
        x=i*.61
        box(WOOD,x,8.23,10.35,.105,.22,.46,.66)
        tube(WOOD,(x,8,10.19),(x,8.29,10.51),.079,.075,.74,5)
    box(WOOD,0,8.36,10.47,14,.14,.21,.76)
    tube(ROOF,(-7,10.8,8),(7,10.8,8),.129,.129,1.12,10)

    def arch(r,t):
        return r*cos(t),1+r*sin(t)
    # Continue the limestone courses into the spandrels behind the arch ring.
    for j in range(6):
        lo=1.12+.28*j
        x=sqrt(max(0,1.79**2-(lo-1)**2))
        if x<1.46:
            for side in (-1,1):
                left,right=sorted((side*x,side*1.5))
                wall(left,right,lo,lo+.28)
    for i in range(19):
        a,b=i*pi/19,(i+1)*pi/19
        x,y=arch(1.5,a)
        X,Y=arch(1.5,b)
        quad(STONE,(X,Y,10.135),(x,y,10.135),(x,2.8,10.135),(X,2.8,10.135),
             (x-X)/3.7,(2.8-y)/3.7,.85,X/3.7)
        quad(STONE,(x,y,10.25),(X,Y,10.25),(X,Y,8.1),(x,y,8.1),.065,.6,.62,i*.065)
        key=i==9
        r=1.96 if key else rand(1.825,1.855)
        # Leave narrow radial mortar joints.
        a+=.003
        b-=.003
        ashlar([arch(1.5,a),arch(1.5,b),arch(r,b),arch(r,a)],
               10.48 if key else rand(10.36,10.395),10.14,1.38 if key else rand(1.09,1.28),.012)
    for s in (-1,1):
        for j in range(4):
            x=s*1.68
            course(x-.18,x+.18,j*.25,j*.25+.242,10.39,10.12,1.21)
        box(STONE,s*1.71,.985,10.24,.46,.105,.49,1.25)
        box(STONE,s*1.55,.49,9.16,.1,1.1,2.16,.65)
        box(IRON,s*1.46,.75,9.88,.074,1.53,.15,1.4)
        # Forged sconces and two nested flame cones.
        x=s*2.34
        box(IRON,x,1.57,10.28,.19,.44,.17,1.51)
        tube(IRON,(x,1.41,10.31),(x,1.58,10.69),.042,.035,1.7)
        tube(WOOD,(x,1.39,10.61),(x,1.96,10.84),.045,.067,.69)
        for j in range(3):
            tube(IRON,(x,1.81+j*.06,10.79+j*.02),(x,1.86+j*.06,10.81+j*.02),.085,.102,1.64,10)
        for j in (-1,0,1):
            tube(23,(x+j*.046,1.98,10.84),(x+j*.084,2.39-.14*abs(j),10.85),.072,.002,1,7)
        # Sheave cheeks at the fixed cable anchor.
        for dx in (-.09,.09):
            box(IRON,s*1.43+dx,3.05,10.37,.066,.38,.38,1.34)
        tube(IRON,(s*1.43-.09,3.05,10.4),(s*1.43+.09,3.05,10.4),.132,.132,1.92,12)
        tube(IRON,(s*1.43-.14,3.05,10.4),(s*1.43+.14,3.05,10.4),.042,.042,2,8)
    # Open vaulted passage into the 11.6 m courtyard.
    for i in range(19):
        x,y=arch(1.5,i*pi/19)
        X,Y=arch(1.5,(i+1)*pi/19)
        quad(STONE,(x,y,8.1),(X,Y,8.1),(X,Y,5.75),(x,y,5.75),.065,.65,.64,i*.065)
        quad(STONE,(X,Y,5.76),(x,y,5.76),(x,2.81,5.76),(X,2.81,5.76),.08,.38,.86,i*.08)
    for side in (-1,1):
        box(STONE,side*1.56,.475,6.93,.12,1.055,2.35,.69)
    box(STONE,0,-.08,7.99,3.18,.14,4.4,.88)
    for side in (-1,1):
        for j in range(8):
            box(STONE,side*1.485,.073,6.035+.51*j,.084,.19,.503,.86+.04*(j%3))
    # Materials 26 and 27 share a moving origin. Keep the lintel static.
    for i in range(-5,6):
        x=i*.268
        h=1+sqrt(2.25-x*x)+.07
        box(26,x,(h+.19)/2,9.93,.126,h-.19,.15,.62)
        tube(27,(x,.018,9.93),(x,.25,9.93),.009,.105,1.61,4)
    for j in range(7):
        y=.28+j*.349
        w=2*sqrt(2.25-max(y-1,0)**2)
        box(27,0,y,10.03,w,.089,.056,1.45)
        for i in range(-5,6):
            if abs(i*.268)<w/2:
                tube(27,(i*.268,y,10.055),(i*.268,y,10.086),.033,.004,1.97,6)

    # Paved apron and two bearing blocks outside the tread.
    box(ROCK,0,-.32,11.4,3,.62,2.4,.74)
    for row in range(8):
        for i in range(5):
            box(STONE,(i-2)*.6,-.048,10.35+row*.3,.591,.09,.293,rand(.78,1.04))
    for s in (-1,1):
        box(STONE,s*1.61,-.23,12.46,.21,.57,.53,.91)
        box(IRON,s*1.61,.045,12.6,.18,.16,.27,1.36)
        tube(IRON,(s*1.49,0,12.6),(s*1.735,0,12.6),.085,.085,1.85,12)


def approach(box,tube,quad,height,road):
    rand=Random(620).uniform

    def boulder(x,y,z,r,h):
        # Shared irregular rings, tapered at the waterline and flattened on top.
        ring=[]
        for i in range(7):
            a=2*pi*(i+rand(-.16,.16))/7
            ring.append((cos(a)*r*rand(.83,1.14),sin(a)*r*rand(.52,.87)))
        tone=rand(.72,1.1)
        last=None
        for level,scale in ((-.2,.88),(.53,1),(.89,.68),(1,.12)):
            row=[(x+dx*scale+level*.14*r,y+h*(level+rand(-.06,.06)),z+dz*scale) for dx,dz in ring]
            if last:
                for i in range(7):
                    quad(ROCK,last[i-1],last[i],row[i],row[i-1],r*.54,h*.33,tone,i*.17,level*.27)
            last=row
        for i in range(7):
            p=(x+.14*r,y+h,z)
            quad(ROCK,row[i-1],row[i],p,p,.04,.04,tone)

    for side in (-1,1):
        for bank,direction in ((12.6,1),(16.6,-1)):
            x=1.86
            while x<11:
                r=min(x-1.54,rand(.24,.63))
                z=bank+direction*rand(-.09,.16)
                boulder(side*x,-.67,z,r,rand(.59,.89))
                if rand(0,1)<.47:
                    boulder(side*x,-.71,z+direction*r*.71,r*.68,rand(.2,.52))
                    for _ in range(8):
                        a=rand(0,2*pi)
                        px=side*x+.16*cos(a)
                        pz=z+direction*.29+.12*sin(a)
                        top=rand(-.11,.42)
                        tip=(px+.16*cos(a),top,pz+.16*sin(a))
                        quad(11,(px-.068,-.59,pz),(px+.068,-.59,pz),
                             (tip[0]+.058,top,tip[2]),(tip[0]-.058,top,tip[2]),1,1,rand(.73,1.14))
                x+=r*rand(1.05,1.66)
        for i in range(74):
            z=rand(17.2,25.9)
            x=road(z)+side*rand(1.29,1.92)
            r=rand(.024,.112)
            boulder(x,height(x,z)-r*.48,z,r,r*rand(.62,1.05))
    # Stone sill bridges the gap between the deck and the grass grid.
    for i in range(7):
        box(STONE,(i-3)*.43,-.11,16.9,.421,.207,.6,rand(.74,.97))

def limestone():
    """Seamless quarried stone with sediment bands, mineral staining and pits."""
    import numpy as np
    from scipy.ndimage import map_coordinates
    from PIL import Image
    rng=np.random.default_rng(108)
    y,x=np.indices((1024,1024),dtype=np.float32)/1024
    def noise(n,ratio=1):
        field=rng.standard_normal((n,n//ratio),dtype=np.float32)
        return map_coordinates(field,[y*n,x*(n//ratio)],mode='grid-wrap',order=1)
    stain=noise(8)+.53*noise(32)+.37*noise(64)
    grain=noise(512)+.74*noise(1024)
    pits=np.maximum(0,noise(256)+.66*grain-1.6)
    strata=noise(56,4)+.72*noise(128,4)
    relief=1.3*strata+.81*noise(128)+.41*grain-1.9*pits
    value=13*stain+9*relief+6*grain
    color=np.stack([161+value+stain*6,148+value,125+value-stain*5],axis=2)
    dx,dy=[(np.roll(relief,1,i)-np.roll(relief,-1,i))*.23 for i in (1,0)]
    normal=np.stack([dx,-dy,np.ones_like(dx)],axis=2)
    normal/=np.linalg.norm(normal,axis=2,keepdims=True)
    for name,pixels in [('ashlar',color),('ashlar_n',127.5*(1+normal))]:
        Image.fromarray(np.clip(pixels,0,255).astype('uint8')).save('assets/'+name+'.jpg',quality=92)
