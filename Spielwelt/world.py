"""Bake the A01 exterior in metres. +Z points from the gate towards the road."""
from math import sin, cos, pi, tau, hypot, sqrt, atan2
from random import Random
from collections import defaultdict
from finishes import WALNUT, LINEN, STRAW, OLIVE, SANDSTONE, FIRED_CLAY, EARTH, LEATHER, GOLD, JADE
from pathlib import Path
import masonry
import struct
import os

target=Path(__file__).resolve().parent.parent/'Quest'/'assets'
masonry.bake(target)
rng = Random(31)
rand = rng.uniform
batches = defaultdict(bytearray)
vertex = struct.Struct("<9f")
stone, roof, lawn, path, wood, bark, rock, meadow, leaves, water, iron, blade, pine = range(13)
rotation = 0
kitchen_mesh=False
candlelights=[]

def quad(mat,a,b,c,d,w=1,h=1,shade=1,u=0,v=0,smooth=None,tones=None):
    # UV origin at lower left. Flat surface normals are flipped towards the observer in GLSL.
    x,y,z = [i-j for i,j in zip(b,a)]
    X,Y,Z = [i-j for i,j in zip(d,a)]
    nx,ny,nz = y*Z-z*Y,z*X-x*Z,x*Y-y*X
    if nx==ny==nz==0:
        nx,ny,nz=0,1,0
    size = max(.000001,sqrt(nx*nx+ny*ny+nz*nz))
    cs,sn=cos(rotation),sin(rotation)
    normal=((nx*cs+nz*sn)/size,ny/size,(nz*cs-nx*sn)/size)
    swap_uv=False
    if mat==3 or masonry.WALL<=mat<=masonry.BEECH:
        width,height=hypot(x,y,z),hypot(X,Y,Z)
        if mat==3:
            mat=masonry.WALL
            if abs(normal[1])<.1 and width>.73 and height>.76 and abs(y)<.001:
                if width>6.0:
                    mid=lambda p,r:tuple((i+j)*.5 for i,j in zip(p,r))
                    e,f=mid(a,b),mid(d,c)
                    quad(3,a,e,f,d,shade=shade)
                    quad(3,e,b,c,f,shade=shade)
                    return
                mat=masonry.COURSES
        swap_uv=mat>=masonry.OAK and height>width
        if swap_uv:width,height=height,width
        u,v,w,h=masonry.patch(mat,a,c,width,height)
        mat=3
    # Align long timbers with one plank on the six-board oak texture.
    timber=mat==wood and max(abs(a[0]),abs(a[2]))<6 and max(abs(c[0]),abs(c[2]))<6
    if kitchen_mesh and mat==roof:
        # Keep the orange clay within one tile of the existing atlas.
        u,v,w,h=.316+(u%1)*.003,.288+(v%1)*.002,.001,.002
    if kitchen_mesh and mat==wood:
        timber=True
        # Warmer strips beside the original oak grain, with distinct end faces.
        shade*=1.33 if abs(normal[1])>.8 else 1.15
    if kitchen_mesh and mat==stone and max(a[1],b[1],c[1],d[1])>1.8 and max(w,h)>.11:
        shade*=.84
    if timber:
        along=hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])
        across=hypot(a[0]-d[0],a[1]-d[1],a[2]-d[2])
        board=int(abs((a[0]+b[0]+c[0]+d[0])*2.4))%5
        u,v,w,h=0,0,1,1
    if kitchen_mesh and mat==roof and shade<3:
        # Face tones on curved pottery and food in the shaded room.
        shade*=.75+.34*normal[1]+.28*normal[0]+.19*normal[2]
    # Local surface swatches use only existing Quest texture and material IDs.
    if mat==OLIVE:
        mat=meadow
        u,v,w,h=.87,.23,.015,.017
    if mat in (WALNUT,LINEN,STRAW):
        finish=mat
        mat=roof if finish==WALNUT else wood if finish==LINEN else bark
        if finish==WALNUT:
            u,v,w,h=.705,.112,.009,.009
            shade*=1.28+.18*abs(normal[1])+.12*normal[0]+.072*sin(13*a[0]+11*a[2]+2*a[1])
        elif finish==LINEN:
            u,v,w,h=.141,.267,.023,.011
            shade*=1.16+.21*normal[1]+.18*normal[0]+.12*normal[2]
        else:
            u,v,w,h=.557,.002,.003,.004
            shade*=1.62
    if mat in masonry.JEWELS:
        col,row,_=masonry.JEWELS[mat]
        w=h=.5/(4*masonry.N)
        u,v=col/4-w/2,row/4-h/2
        if mat==masonry.SILVER:
            nx,ny,nz=normal
            shade*=.71+.42*abs(ny)+.69*(nx*.91+nz*.414)**12+.52*(nz*.91-nx*.414)**18
        mat=3
    if mat==JADE:
        mat=meadow
        u,v,w,h=629/1024,414/1024,.6/1024,.6/1024
        shade*=1.41
    if mat==GOLD:
        # Warm ochre from the existing Quest atlas. Keep the UV footprint inside
        # one swatch and bake narrow highlights along curved metal profiles.
        mat=bark
        u,v,w,h=675.75/1024,916.75/1024,.5/1024,.5/1024
        nx,ny,nz=normal
        shade*=1.83*(.91+.22*abs(ny)+.46*(nx*.83+nz*.558)**12+.31*(nz*.923-nx*.385)**18)
    if mat==LEATHER:
        mat=1
        u,v,w,h=.652,.652,.026,.026
        shade*=1.24+.24*normal[1]+.15*normal[0]
    elif mat==SANDSTONE:
        # Pale ochre mineral grain, with cut faces catching more light than returns.
        mat=4
        u,v,w,h=.968,.891,.027,.024
        shade*=1.98 if abs(normal[1])<.9 else 1.81
    elif mat==FIRED_CLAY:
        mat=1
        u,v,w,h=.652,.652,.025,.026
    elif mat==EARTH:
        mat=5
        u,v,w,h=.616,.326,.029,.03
    pts=[]
    for (x,y,z),s,t in [(a,u,v+h),(b,u+w,v+h),(c,u+w,v),(d,u,v)]:
        if swap_uv:s,t=u+(t-v)*w/h,v+(s-u)*h/w
        if timber:
            s,t=(s,t) if along>=across else (t,s)
            if kitchen_mesh:
                s,t=.08+s*min(.89,max(along,across)*.42),.047+board/6+t*.028
            else:
                s,t=.08+s*max(along,across)*.43,.064+board/6+t*.119
        tone=shade if tones is None else tones[len(pts)]
        if smooth is not None:
            sx,sy,sz=smooth[len(pts)]
            normal=(sx*cs+sz*sn,sy,sz*cs-sx*sn)
        if kitchen_mesh and shade<4:
            for lx,ly,lz in candlelights:
                if abs(x-lx)>1.24 or abs(z-lz)>1.24:continue
                dist2=(x-lx)**2+(y-ly)**2+(z-lz)**2
                if dist2<1.53:tone+=shade*.93*(1-dist2/1.53)**3/(1+dist2*5)
        pts.append(vertex.pack(x*cs+z*sn,y,z*cs-x*sn,s,t,*normal,tone))
    batches[mat].extend(b''.join(pts[i] for i in [0,1,2,0,2,3]))

def box(mat,x,y,z,width,height,depth,shade=1,scale=3):
    left,right=x-width/2,x+width/2
    low,high=y-height/2,y+height/2
    front,back=z+depth/2,z-depth/2
    ring=[(left,front),(right,front),(right,back),(left,back)]
    for i,(a,b) in enumerate(ring):
        c,d=ring[(i+1)%4]
        quad(mat,(a,low,b),(c,low,d),(c,high,d),(a,high,b),hypot(a-c,b-d)/scale,height/scale,shade)
    for level in [low,high]:
        quad(mat,*[(a,level,b) for a,b in ring],width/scale,depth/scale,shade)

def tube(mat,a,b,r1,r2,shade=1,n=7):
    x,y,z=[j-i for i,j in zip(a,b)]
    length=sqrt(x*x+y*y+z*z)
    angle=atan2(z,x)
    def point(p,r,t):
        side=r*cos(t)
        along=r*sin(t)/length
        return (p[0]-sin(angle)*side+cos(angle)*y*along,p[1]-hypot(x,z)*along,p[2]+cos(angle)*side+sin(angle)*y*along)
    for i in range(n):
        t=i*tau/n
        q=t+tau/n
        quad(mat,point(a,r1,t),point(a,r1,q),point(b,r2,q),point(b,r2,t),1/n,length/2,shade,i/n)

def window(x,y):
    # One shared set of muntins is fitted from the room side.
    for side in [-1,1]:
        box(masonry.WINDOW,x+side*.31,y,10.25,.12,1.22,.19,1.18,1.5)
        box(masonry.WINDOW,x,y+side*.625,10.26,.84,.13,.28,1.12,1.7)

for wing in range(4):
    rotation=wing*pi/2
    for start,end in ([(-7,7)] if wing else []):
        quad(stone,(start,-.2,10.2),(end,-.2,10.2),(end,8.4,10.2),(start,8.4,10.2),(end-start)/3.7,8.6/3.7,1,(start+1.5)/3.7)
        box(rock,(start+end)/2,.23,10.22,end-start,.52,.11,.84)
    box(wood,0,8.32,10.23,14,.2,.26,.56)
    if wing in (0,3):
        # End the adjoining roof slopes within the outer skin of T2.
        for side in (-1,1):
            def slope(i):
                t=i/8
                y,z=10.8-2.4*t,8+side*2.4*t
                edge=8-sqrt(2.51**2-(z-8)**2)
                return ((-edge if wing==0 else -7,y,z),(edge if wing==3 else 7,y,z))
            for j in range(8):
                a,b=slope(j);d,c=slope(j+1)
                quad(roof,a,b,c,d,5,1.35/8,1,0,j*1.35/8)
    else:
        quad(roof,(-7,8.4,10.4),(7,8.4,10.4),(7,10.8,8),(-7,10.8,8),5,1.35)
        quad(roof,(-7,10.8,8),(7,10.8,8),(7,8.4,5.6),(-7,8.4,5.6),5,1.35)
    for floor in range(3 if wing else 0):
        for x in [-4.35,-1.25,1.25,4.35]:
            window(x,1.48+floor*2.8)
    def radial(r,y,t):
        return 8+r*sin(t),y,8+r*cos(t)
    for y0,y1,r0,r1,mat,s in [(-.2,12.6,2.6,2.6,stone,1),(-.2,.56,2.72,2.69,rock,.87),(12.15,12.46,2.61,2.76,stone,1.12),(12.46,12.6,2.77,2.77,wood,.5),(12.6,17.4,2.9,.025,roof,.95)]:
        for i in range(64):
            a,b=i*tau/64,(i+1)*tau/64
            if wing==3 and 33<=i<40 and y0<2.1:
                if y1>2.1:quad(mat,radial(r0,2.1,a),radial(r0,2.1,b),radial(r1,y1,b),radial(r1,y1,a),5/64,(y1-2.1)/3.3,s,i*5/64)
                continue
            # Two inward-facing portals per spiral tower, wrapped by masonry reveals.
            if wing in (0,2) and (30<=i<34 or 46<=i<50) and y0<8.4:
                if y1>8.4:quad(mat,radial(r0,8.4,a),radial(r0,8.4,b),radial(r1,y1,b),radial(r1,y1,a),5/64,(y1-8.4)/3.3,s,i*5/64)
                continue
            tiles=7 if mat==roof else 5
            quad(mat,radial(r0,y0,a),radial(r0,y0,b),radial(r1,y1,b),radial(r1,y1,a),tiles/64,(y1-y0)/3.3,s,i*tiles/64)
rotation=0
from gate import facade, approach
facade(box,tube,quad)
from courtyard import wall, well, paving
from rooms import rooms, interiors
from contextlib import contextmanager
import numpy as np
moving={}
@contextmanager
def part(name,pivot):
    materials=(1,3,4,5,10,20) if name.startswith(("batch","horse","steel","clock","live")) else (1,4,5,10,20)
    if name.startswith(('quest','tin','horse')):materials=(1,3,4,5,6,7,8,9,10,19,20,26,27)
    start={i:len(batches[i]) for i in materials}
    yield
    for i,offset in start.items():
        if len(batches[i])==offset:continue
        data=np.frombuffer(batches[i][offset:],dtype='<f4').reshape(-1,9).copy()
        del batches[i][offset:]
        moving[f'{name}_{i}']=data
    moving[name+'_pivot']=np.array(pivot,dtype='f4')


for wing in range(4):
    rotation=wing*pi/2
    wall(box,tube,quad,wing,rooms)
    from yard_details import fittings
    fittings(wing,box,tube,quad)
    for y in (2.8,5.6,8.32):
        box(wood,0,y,5.77,11.64,.15,.18,.72)
    for room in rooms.values():
        if room['wing']!=wing:continue
        for offset in room['court']:
            x=room['left']-offset
            y=1.37+room['floor']*2.8
            for sign in (-1,1):
                for j in range(4):
                    box(masonry.WINDOW,x+sign*.315,y+(j-1.5)*.28,5.715,.13,.275,.18,1.11+.043*(j%3))
                box(masonry.WINDOW,x,y+.625*sign,5.71,.89,.135,.21,1.16)
                box(masonry.WINDOW,x,y+.709*sign,5.692,.933,.041,.242,1.04)
                box(masonry.WINDOW,x+sign*.312,y+.529,5.684,.165,.099,.206,1.23)
        if room['door'] is None:continue
        x=room['left']-room['door']
        latch=-1 if room['hinge']=='links' else 1
        from contextlib import nullcontext
        movingDoor=part('door1' if x>0 else 'door2',(x-latch*.66,0,5.992)) if wing==0 else nullcontext()
        if wing==3 and x>0:movingDoor=part('door3',(-5.992,0,x-latch*.66))
        if wing==2:movingDoor=part('door4' if x>0 else 'door5',(-x+latch*.66,0,-5.992))
        for edge in (-1,1):
            box(masonry.PORTAL,x+edge*.736,1.07,5.928,.18,2.14,.255,1.14)
            box(masonry.PORTAL,x+edge*.76,2.095,5.658,.241,.124,.298,1.21)
            box(masonry.PORTAL,x+edge*.76,.138,5.666,.237,.274,.284,.98)
        box(masonry.PORTAL,x,2.204,5.99,1.69,.151,.183,1.23)
        box(masonry.PORTAL,x,2.342,5.678,1.86,.064,.305,1.12)
        box(masonry.PORTAL,x,2.239,5.652,.192,.249,.309,1.29)
        with movingDoor:
            for i in range(9):
                box(wood,x+(i-4)*.147,1.07,5.731,.144,2.14,.074,.74+.04*(i%3))
            for sign in (-1,1):
                for j in range(7):
                    box(masonry.PORTAL,x+sign*.76,.154+j*.312,5.69,.195,.305,.25,1.09+.045*(j%3))
                box(iron,x,1.08+sign*.71,5.665,1.3,.082,.04,1.05)
            box(masonry.PORTAL,x,2.22,5.69,1.78,.2,.26,1.2)
            box(iron,x+latch*.46,1.08,5.657,.13,.24,.05,1.39)
            if wing==0 and room is rooms['R2']:
                # Working keyhole below the handle on the moving escutcheon.
                lock=x+latch*.46
                tube(10,(lock,1.006,5.633),(lock,1.006,5.623),.028,.028,2.8,16)
                tube(10,(lock,1.006,5.622),(lock,1.006,5.618),.013,.013,.22,14)
                box(10,lock,.985,5.619,.013,.035,.005,.23)
            for side in (-1,1):
                for heightRail in (.37,1.79):
                    tube(iron,(x+side*.56,heightRail,5.67),(x+side*.56,heightRail,5.647),.022,.013,1.81,8)
            tube(iron,(x+latch*.46,1.08,5.68),(x+latch*.46,1.08,5.59),.022,.052,3.54,10)
    for x in (-5.35,0,5.35):
        if not wing and not x:continue
        box(wood,x,1.38,5.66,.19,2.76,.22,.71)
        for side in (-1,1):
            tube(wood,(x,2,5.63),(x+side*.77,2.75,5.63),.094,.088,.83,6)
    from daily import daily,light_points
    occupied=[(k,r) for k,r in rooms.items() if r['wing']==wing and not r['floor'] and r.get('lights')]
    candlelights=[p for _,room in occupied for p in light_points(room)]
    kitchen_mesh=True
    for key,room in occupied:daily(key,room,box,tube,quad)
    kitchen_mesh=False
    if wing==1:
        from stable import stable
        kitchen_mesh=True
        stable(rooms['R7'],box,tube,quad,part)
        from smithy import smithy
        forge=rooms['R8']
        fire=forge['furniture'][0]
        candlelights.append((forge['left']-fire['x'],.93,9.8-fire['y']-.16))
        smithy(forge,box,tube,quad,part)
        kitchen_mesh=False
    if wing==2:
        from bakery import bakery
        kitchen_mesh=True
        bakery(rooms['R5'],box,tube,quad,part)
        from armoury import armoury
        armoury(rooms['R6'],box,tube,quad)
        kitchen_mesh=False
    if wing==3:
        from kitchen import kitchen
        kitchen_mesh=True
        kitchen(rooms['R3'],box,tube,quad,part)
        from pantry import pantry
        pantry(rooms['R4'],box,tube,quad)
        kitchen_mesh=False
rotation=0
candlelights=light_points(rooms["R1"])+light_points(rooms["R2"])
kitchen_mesh=True
interiors(box,tube,quad,part)
from bedroom import bedroom
for upper in (rooms['R1-1'],rooms['R2-1'],rooms['R3-1'],rooms['R4-1'],rooms['R5-1'],rooms['R6-1'],rooms['R7-1'],rooms['R8-1'],rooms['R1-2-R2-2'],rooms['R3-2-R4-2'],rooms['R5-2-R6-2'],rooms['R7-2'],rooms['R8-2']):
    rotation=upper['wing']*pi/2
    level=upper['floor']*2.8
    candlelights=[(x,y+level,z) for x,y,z in light_points(upper)]
    if 'chandelier' in upper:
        lamp=upper['chandelier']
        for i in range(4):
            candlelights.append((upper['left']-lamp['x']+lamp['r']*cos(i*pi/2),level+2.25,9.8-lamp['y']+lamp['r']*sin(i*pi/2)))
    if upper is rooms['R5-1']:
        candlelights.extend([(2.8,level+.63,9.12),(2.8,level+.36,8.85)])
    if upper is rooms['R1-2-R2-2']:
        candlelights.extend((upper['left']-f['x'],level+.55,9.12) for f in upper['furniture'])
    if upper is rooms['R3-2-R4-2']:
        candlelights.append((4.77,level+.59,8))
    if upper is rooms['R8-2']:
        fire=upper['furniture'][0]
        candlelights.extend((upper['left']-fire['x']+dx,level+.54,9.8-fire['y']-.12) for dx in (-.43,.43))
    bedroom(upper,level,box,tube,quad,part)
from towers import portal,stairwell
candlelights=[]
for key,room in rooms.items():
    for side,targetTower in enumerate(room['passages']):
        if targetTower in ('T1','T3'):
            rotation=room['wing']*pi/2
            portal(key,room,side,rotation,box,tube,part)
for rotation in (0,pi):stairwell(box,tube,quad,closed_base=rotation==0)
rotation=0
kitchen_mesh=False

from shaft import shaft,galleries
shaft(rooms['R2']['shaft'],box,tube,quad)
galleries(rooms['R2']['shaft'],batches,box,tube,part)
from longcase import longcase
longcase(rooms['R6-1'],box,tube,quad,part)
paving(box,quad)
well(box,tube,quad,part)
# Preserve the original landscape seed after replacing the 15 arch blocks.
for _ in range(30):rng.random()
# Rounded concentric contours of the islands, water, banks and hillside.
def contour(radius):
    corners=[]
    for i,(x,z) in enumerate([(1,1),(1,-1),(-1,-1),(-1,1)]):
        for j in range(13):
            t=(i+j/12)*pi/2
            corners.append((11.05*x+radius*sin(t),11.05*z+radius*cos(t)))
    return corners
def ground(mat,points,s,shade=1):
    quad(mat,*points,shade=shade)
    # Continuous world coordinates along shared edges.
    buf=batches[mat]
    for k in range(1,7):
        x,y,z=struct.unpack_from('<3f',buf,-36*k)
        struct.pack_into('<2f',buf,len(buf)-36*k+12,x/s,z/s)
def height(x,z):
    distance=hypot(x,z)
    slope=-.018-.235*max(0,distance-22)
    if distance<=43:
        return slope
    # Keep the walkable hill in sync with the camera. Blend into rolling ridges outside it.
    blend=min(1,(distance-43)/34)
    waves=4.8*sin(x*.073+sin(z*.08))+3.9*cos(z*.11+x*.033)+1.4*sin(x*.19+z*.13)
    ridge=-5+waves+6*sin(distance*.084+sin(x*.057))
    return slope+(ridge-slope)*blend*blend*(3-2*blend)
for r,R,m in [(0,1.55,meadow),(1.55,5.55,water),(5.55,6.47,rock)]:
    inner,outer=contour(r),contour(R)
    for i,p in enumerate(inner):
        y=-.54 if m==water else (-.034 if m==rock else -.02)
        ground(m,[(x,y,z) for x,z in (p,inner[i-1],outer[i-1],outer[i])],3)
    if m!=rock:
        for i,(x,z) in enumerate(outer):
            X,Z=outer[i-1]
            quad(rock,(x,-.75,z),(X,-.75,Z),(X,-.02,Z),(x,-.02,z),hypot(x-X,z-Z)/2,.4,.83)
# grass shelf outside the castle walls, including the gate approach
for i in range(4):
    rotation=i*pi/2
    ground(meadow,[(-9,-.02,9),(9,-.02,9),(11.05,-.02,11.05),(-11.05,-.02,11.05)],3)
rotation=0
def road(z):
    t=max(0,z-21)
    # Ease the turn into a gentle bend before the first ridge.
    return .045*t*t if t<15 else 10.125+1.35*(t-15)+4*(cos((t-15)*.15)-1)

# Grid clipped to the rounded moat boundary.
def border(z):
    return 11.05+sqrt(max(0,6.1**2-max(0,abs(z)-11.05)**2))
# Draw the road in the terrain shader outside the bridge, so it follows every slope.
# Each tier of the distant hills uses a coarser mesh.
def grid_point(side, row, col, clipped):
    z=row*1.715
    limit=border(z) if clipped else 0
    x=side*(limit+(174-limit)*((col/55)**1.55))
    return x,height(x,z),z

for side in [-1,1]:
    for row in range(-100,100):
        clipped=-10<=row<10
        for col in range(55):
            corners=[grid_point(side,row+dz,col+dx,clipped) for dx,dz in [(0,0),(1,0),(1,1),(0,1)]]
            ground(lawn,corners,5)
approach(box,tube,quad,height,road)
# Trees and meadow clumps
trees=[(27,16.45,1.3),(22,21,.92),(-24.36,22,1.16),(-28,15.8,.88),(-25,-11,1.35),(-20,-22,.95),(14,-25,1.2),(23.45,-15.36,1.05)]
for x,z,k in trees:
    y=height(x,z)
    tube(bark,(x,y-.6,z),(x,y+5*k,z),.39*k,.095*k,1,12)
    for j in range(14):
        angle=j*2.4
        length=rand(1.5,3.2)*k*(1-.042*j)
        tip=(x+sin(angle)*length,y+(3.5+j*.23)*k,z+cos(angle)*length)
        tube(bark,(x,y+(1.6+j*.19)*k,z),tip,.145*k,.026*k,.87)
        for q in range(26):
            t=rand(0,tau)
            a,b,c=[coord+rand(-.92,.92)*k for coord in tip]
            dx,dz=cos(t)*k*1.18,sin(t)*k*1.18
            tilt=rand(-1.2,1.2)
            shade=rand(.78,1.28)
            if q>=9:continue  # fewer overlapping cards, preserve the landscape seed
            quad(leaves,(a-dx,b-k,c-dz),(a+dx,b-k,c+dz),(a+dx-dz*tilt,b+k,c+dz+dx*tilt),(a-dx-dz*tilt,b+k,c-dz+dx*tilt),.808,.615,shade,.018,.027)
# Shore stones, reeds and clumps break up the two rims.
for i in range(4):
    rotation=i*pi/2
    for j in range(106):
        x=rand(-10.95,10.95)
        if i==0 and abs(x)<1.64:continue
        z=rand(16.55,17.1)
        radius=rand(.07,.38)
        top=rand(.03,.24)
        if i==0:
            # The north bank has its own rock and reed groups.
            for _ in range(11):rng.random()
            continue
        tube(rock,(x,-.55,z),(x+.07,top,z),radius,radius*.45,rand(.72,1.03),6)
        tube(rock,(x+.07,top,z),(x+.09,top+.06,z),radius*.45,.001,.89,6)
        for t in range(3):
            z1=z+rand(-.18,.19)
            h=rand(.32,.85)
            quad(blade,(x-.19,-.15,z1),(x+.19,-.15,z1),(x+.26,h,z1),(x-.12,h,z1),1,1,rand(.77,1.25))
    for j in range(160):
        x=rand(-10.9,10.9)
        if i==0 and abs(x)<1.56:continue
        z=rand(11,12.58)
        h=rand(.13,.5)
        quad(blade,(x-.16,-.02,z),(x+.16,-.02,z),(x+.24,h,z),(x-.08,h,z),1,1,rand(.81,1.16))
rotation=0
for j in range(7500):
    t,r=rand(0,tau),rand(17.3,41)
    x,z=sin(t)*r,cos(t)*r
    if (abs(z)<17.2 and abs(x)<border(z)) or (z>16 and abs(x-road(z))<1.53):continue
    y=height(x,z)-.045
    for i in range(2):
        a=rand(0,tau)
        dx,dz=.19*cos(a),.19*sin(a)
        h=rand(.14,.43)
        quad(blade,(x-dx,y,z-dz),(x+dx,y,z+dz),(x+dx+.05,y+h,z+dz),(x-dx+.05,y+h,z-dz),1,1,rand(.78,1.22))
# Group small conifers into groves beyond the player's walking radius.
# Asymmetric crowns share a single material and draw call.
forest=[]
for group in range(54):
    angle=(group+rand(-.4,.4))*tau/48
    distance=rand(64,127)
    for _ in range(rng.randint(10,24)):
        x=sin(angle)*distance+rand(-12,12)
        z=cos(angle)*distance+rand(-10,10)
        if hypot(x,z)<48 or (16<z<91 and abs(x-road(z))<3.2):
            continue
        y=height(x,z)-1.15
        h=rand(4.3,8.2)
        radius=h*rand(.22,.31)
        shade=rand(.72,1.22)
        forest.append((x,z,h))
        tube(bark,(x,y-.45,z),(x,y+h*.54,z),.19,.1,.76,4)
        for tier in range(3):
            start=.18+tier*.205
            r=radius*(1.-tier*.22)
            phase=rand(0,tau)
            def branch(index):
                t=phase+index*tau/6
                reach=r*(1 if index%2 else .81)
                return x+sin(t)*reach,y+h*(start+.057*(index%2)),z+cos(t)*reach
            for index in range(6):
                tip=(x+.1,y+h*(start+.43),z-.1)
                quad(pine,branch(index),branch(index+1),tip,tip,1,1,shade*(.82+tier*.13))

from bridge import make_bridge
make_bridge(box,tube,quad,height,part)
# Gate beams and cables retain their original material and shader transforms.
for m,name in [(26,'questTilt'),(27,'questTilt'),(19,'questCable')]:
    moving[name+'_'+str(m)]=np.frombuffer(batches[m],dtype='<f4').reshape(-1,9).copy()
    moving[name+'_pivot']=np.zeros(3)
    batches[m].clear()
from entry_props import props
props(box,tube,quad,part)
from treasury import vessels
assert len(vessels)==42 and sum(i>=0 for x,h,z,i in vessels)==3
(target.parent/'cup_locations.inc').write_text(''.join('{%.5ff,%.5ff,%.5ff,%d},\n'%v for v in vessels),encoding='ascii')
from feast import feast
feast(box,tube,quad,part)
from dive import shaft
shaft(box,tube,quad,part,rooms['R8'])
from cellar import cellar
cellar(target,batches,box,tube,quad,part)
from glazing import glaze
glaze(rooms,batches,quad,target.parent)
# Index exact vertex records (including UV seams), then partition large static
# batches into bounded cells. Moving and rigged objects retain their local frame.
import numpy as np
from array import array
# Native Quest characters, subtitle, cuffs and teleport marker.
from opening import opening_assets
from actors import companions
opening_assets(quad,tube)
companions(batches)
for i in range(48):
    def mark(j,r):return r*cos(j*tau/48),0,r*sin(j*tau/48)
    quad(25,mark(i,.26),mark(i,.33),mark(i+1,.33),mark(i+1,.26))
from hand_items import hand_items
hand_items(box,tube,part)
from residents import emit
emit(batches,moving)
ranges=[]
vertices=bytearray()
indices=array('I')
groups=bytearray()
with open(target/'world.bin','wb') as out:
    for m in range(29):
        tri=np.frombuffer(batches[m],dtype='<f4').reshape(-1,3,9)
        # Continuous normals allow adjacent terrain triangles to reuse vertices.
        if m==lawn:
            tri=tri.copy()
            cache={}
            for v in tri.reshape(-1,9):
                x,z=float(v[0]),float(v[2])
                if (x,z) not in cache:
                    dx=height(x-.1,z)-height(x+.1,z)
                    dz=height(x,z-.1)-height(x,z+.1)
                    length=sqrt(dx*dx+.04+dz*dz)
                    cache[x,z]=(dx/length,.2/length,dz/length)
                v[5:8]=cache[x,z]
        cuts=[0,len(tri)] if len(tri) else [0]
        if m in (0,1,2,3,4,5,6,7,8,11,12,20):
            center=tri[:,:,[0,2]].mean(axis=1)
            cell=np.floor(center/({2:28,12:38,5:32,11:6}.get(m,12))).astype(int)
            key=cell[:,0]*1024+cell[:,1]
            order=key.argsort(kind='stable')
            tri=tri[order]
            cuts=[0,*list(np.flatnonzero(np.diff(key[order]))+1),len(tri)]
        # Keep each articulated part contiguous in the same COR9 file. Both
        # hosts animate these exact vertices with Quest/room_animation.h.
        parts=[(name.split('_')[0],mesh) for name,mesh in moving.items() if name.endswith('_'+str(m))]
        out.write(struct.pack('<II',len(tri)*3+sum(len(mesh) for _,mesh in parts),len(cuts)-1+len(parts)))
        lookup={}
        for lo,hi in zip(cuts,cuts[1:]):
            pts=tri[lo:hi,:,:3].reshape(-1,3)
            center=(pts.min(0)+pts.max(0))*.5
            radius=np.linalg.norm(pts-center,axis=1).max()+.02
            groups.extend(struct.pack('<I4f',(hi-lo)*3,*center,radius))
        buf=tri.tobytes()
        for start in range(0,len(buf),36):
            v=buf[start:start+36]
            if v not in lookup:
                lookup[v]=len(vertices)//36
                vertices.extend(v)
            indices.append(lookup[v])
        for name,mesh in parts:
            pivot=moving[name+'_pivot']
            center=mesh[:,:3].mean(axis=0)
            radius=np.linalg.norm(mesh[:,:3]-center,axis=1).max()+(26.0 if name.startswith("live") and name.endswith("1") else 3.0)
            if name=='questStone' or name.startswith('questFruit') or name.startswith("questCup") or (name.startswith("live") and name.endswith("2")):radius+=39
            if name.startswith('questBag'):radius+=62
            if name.startswith('questDive') or name.startswith('horse') or (name.startswith('live') and name.endswith('0')) or name=='questHalter':radius+=14
            groups.extend(struct.pack('<I4f',len(mesh),*center,radius))
            first=len(vertices)//36
            if name.startswith(('horse','live')):
                # Share repeated triangle corners within each moving part.
                mesh,remap=np.unique(mesh,axis=0,return_inverse=True)
                indices.extend((remap.reshape(-1)+first).astype('uint32'))
            else:
                indices.extend(range(first,first+len(mesh)))
            vertices.extend(mesh.tobytes())
            ranges.append('{"%s",%d,%d,{%s}},'%(name,first,len(mesh),','.join('%.7ff'%n for n in pivot)))
    # Positions, UVs and packed character colours retain float32 precision.
    # Unit normals and shade fit in half precision.
    source=np.frombuffer(vertices,dtype='<f4').reshape(-1,9)
    packed=np.empty(len(source),dtype=[('position_uv','<f4',5),('normal_tone','<f2',4)])
    packed['position_uv']=source[:,:5]
    packed['normal_tone']=source[:,5:]
    assert packed.itemsize==28 and np.isfinite(packed['normal_tone']).all()
    out.write(b'COR9')
    out.write(groups)
    out.write(struct.pack('<I',packed.nbytes))
    out.write(packed.tobytes())
    out.write(indices.tobytes())
print(len(indices)//3,'triangles,',len(vertices)//36,'vertices,',len(groups)//20,'cells')

(target.parent/'room_ranges.inc').write_text('\n'.join(ranges)+'\n',encoding='ascii')
