"""Falkenstein UG. All positions are in the shared Quest world, in metres."""
from math import sin,cos,tau,pi,sqrt
from random import Random
import numpy as np
from masonry import PEARL,OPAL,TURQUOISE,EMERALD,RUBY,SILVER,SLATE,BASALT,WALNUT,LOAM
from finishes import GOLD,STRAW

def clear_shaft(batches):
    # Clip only the existing overlapping roof slopes and terrain. Keep the
    # exterior cylindrical shell and interpolate every UV at the cut.
    for mat in (0,1,2,3,4,5,6,7,9,10):
        tri=np.frombuffer(batches[mat],'<f4').reshape(-1,3,9)
        x,z=tri[:,:,0]-8,tri[:,:,2]+8
        mask=(x.min(1)<2.33)&(x.max(1)>-2.33)&(z.min(1)<2.33)&(z.max(1)>-2.33)&(tri[:,:,1].min(1)<12.5)
        extra=[]
        for t in tri[mask]:
            poly=list(t)
            for i in range(16):
                a=tau*i/16
                def dist(p):return (p[0]-8)*cos(a)+(p[2]+8)*sin(a)-2.24
                outside,inside=[],[]
                for j,p in enumerate(poly):
                    q=poly[j-1]
                    u,v=dist(p),dist(q)
                    if (u>0)!=(v>0):
                        mid=p+(q-p)*(u/(u-v))
                        outside.append(mid)
                        inside.append(mid)
                    (outside if u>0 else inside).append(p)
                for k in range(2,len(outside)):
                    extra.extend((outside[0],outside[k-1],outside[k]))
                poly=inside
                if not poly:break
        batches[mat]=bytearray(tri[~mask].tobytes()+np.asarray(extra,'<f4').tobytes())

def patient(target,batches,part):
    # Lay the approved mesh face up. Feet at z=-2.10, crown towards T4.
    data=np.load(target.parent/'Figuren'/'Lina.npz')['vertices']
    # Keep the portrait, plaits, neck and hands from the approved rig. The
    # standing dress, belt, mantle, boots and pouch stay in the source model.
    palette=np.unique(data[:,4])
    joint,material=data[:,3:5].T
    tie=(material==0xe5b761)&np.repeat(abs(data[:,1].reshape(-1,3).mean(1)-.248)<.009,3)
    keep=np.isin(joint,[1,4,10])|((joint==0)&(tie|np.isin(material,[0xe6a684,0x813c21,0x874325,0x964a25,0xaa572f])))
    data=data[keep]
    material=data[:,4].copy()
    joint=data[:,3].copy()
    offsets=[(0,.899,0),(0,1.504,.021)]
    for s in (-1,1):
        offsets.extend([(s*.19,1.298,0),(s*.232,1.002,.01),(s*.246,.746,.053),
                        (s*.087,.899,0),(s*.087,.505,0),(s*.087,.11,0)])
    braids=(joint==0)&np.isin(data[:,4],[0x813c21,0x874325,0x964a25,0xaa572f])
    index=np.searchsorted(palette,material)
    u,v=data[:,0].copy(),data[:,1].copy()
    data[:,3]=(1600+index*24)/2048
    data[:,4]=16/2048
    face=(data[:,8]==3)&(data[:,2]>.024)&(abs(u)<.068)&(v>-.105)&(v<.078)
    # Clip the portrait to the face without UV interpolation across the atlas.
    surf=face.reshape(-1,3).any(1)
    f=np.repeat(surf,3)
    data[f,3]=(1824+(635+5700*u[f])*192/1254)/2048
    data[f,4]=(1568+(537-5810*v[f])*192/1254)/2048
    data[joint==1,:3]*=1.04
    # Tuck both plaits behind the ears. They turn back along the nape
    # and settle into the recess between the headrest and shoulder pads.
    braids=(joint==0)&(material!=0xe6a684)
    bx,by,bz=data[braids,:3].T
    t=np.clip((.59-by)*1.96+(bz+.053)*.56,0,1)
    data[braids,0]=np.sign(bx)*(.071+.029*np.sin(pi*t)+.55*(abs(bx)-.085))
    data[braids,1]=.59-.23*t
    data[braids,2]=-.056-.074*t+.007*np.sin(21*t)+.06*(bz-.15)
    # Turn backs of hands upwards, thumbs inwards. Relax each finger
    # independently at the knuckles instead of tilting the whole hand.
    palm=np.isin(joint,[4,10])
    for j,side in [(4,-1),(10,1)]:
        m=joint==j
        tilt=.29+side*.085
        for a,b in [(0,2),(5,7)]:
            dx,dz=data[m,a].copy(),data[m,b].copy()
            data[m,a]=side*(sin(tilt)*dx-cos(tilt)*dz)
            data[m,b]=cos(tilt)*dx+sin(tilt)*dz
        flex=np.clip((-v[m]-.072)/.088,0,1)
        data[m,2]-=.013*flex**2+.005*flex+.004
        data[m,0]+=side*(.011+.005*flex)
    # Fit the base of the neck inside the bound neckline.
    neck=(joint==0)&(material==0xe6a684)
    fit=np.clip((.47-v[neck])/.075,0,1)
    data[neck,0]*=1-.19*fit
    data[neck,2]*=1-.22*fit
    data[:,:3]+=np.asarray(offsets)[joint.astype(int)]
    data[:,:3]=data[:,[0,2,1]]*[.956,.956,-.956]+[8.72,-2.16,-2.10]
    data[:,5:8]=data[:,[5,7,6]]*[1,1,-1]
    data[:,8]=np.clip(2.98+.79*data[:,6]+.58*data[:,5]+.28*data[:,7],1.6,4.2)
    skin=(material==0xe6a684)|f
    data[skin,8]=np.clip(2.93+.49*data[skin,6]+.33*data[skin,5]+.15*data[skin,7],2.42,3.54)
    data[palm,8]*=.86
    data[neck,8]*=1-.22*np.clip((v[neck]-.427)/.134,0,1)
    # Give the flat palette samples a small UV area for stable tangent calculation.
    plain=~f
    data[plain,3]+=data[plain,5]*1.8/2048
    data[plain,4]+=data[plain,6]*1.8/2048
    # Preserve the approved rig's head joint and use the same neck pivot.
    body,feet=patient_gown(palette)
    legs=np.isin(joint,[5,6,7,11,12,13])
    for region,mask in [('Head',joint==1),('Body',(joint!=1)&~braids&~legs),('Braids',braids),('Legs',legs)]:
        assert (mask.reshape(-1,3)==mask.reshape(-1,3)[:,:1]).all()
        with part('live'+region+'6',(8.72,-2.14,-3.538)):
            batches[3].extend(data[mask].tobytes())
            if region=='Body':batches[3].extend(body)
            if region=='Legs':batches[3].extend(feet)

def patient_gown(palette):
    # Longitudinal sections from feet towards head. Independent front and
    # back depths allow the cotton to settle against the pads on both sides.
    skin=((1600+24*np.searchsorted(palette,0xe6a684))/2048,16/2048)
    cotton,edge,sock=(.75,.5),(.25,.5),(.7501,.5)
    from scipy.interpolate import PchipInterpolator
    body,feet=bytearray(),bytearray()
    def surface(out,levels,uv,fold=0,n=40):
        points=[]
        stations=np.asarray(levels)
        shape=PchipInterpolator(stations[:,0],stations[:,1:],axis=0)
        samples=np.unique(np.r_[stations[:,0],np.linspace(stations[0,0],stations[-1,0],
                         max(2,round((stations[-1,0]-stations[0,0])/.014)))])
        for h in samples:
            x,y,w,front,back=shape(h)
            row=[]
            for j in range(n):
                a=tau*j/n+pi
                c=cos(a)
                ripple=fold*(.52*sin(13*a+5*h)+.31*sin(19*a-6*h)+.17*sin(7*a+19*h))
                lateral=sin(a)
                if n==64:
                    # Diagonal folds bunch at the waist, disperse over the
                    # legs and flatten under each belt. Preserve the hem seam.
                    pinch=sum(np.exp(-((h-k)/.042)**2) for k in (.47,.98))
                    soft=np.exp(-((h-.925)/.105)**2)
                    ripple+=.004*soft*sin(h*82+5*lateral+3*cos(a*3))
                    ripple+=.004*sin(8*a+17*h)*sin(34*h+4*lateral)
                    ripple*=(1-.88*pinch)*min(1,max(0,(1.292-h)*23))
                    if h<.69:ripple-=.012*np.exp(-(lateral/.19)**2)
                    if c>0 and h>1.24:hshift=.022*c**3*min(1,(h-1.24)/.056)
                    else:hshift=0
                else:hshift=0
                row.append((8.72+x+w*lateral,-3.2+y+c*((front if c>0 else back)+ripple),-2.1-h+hshift))
            points.append(row)
        pos=np.asarray(points)
        normal=np.cross(np.roll(pos,-1,1)-np.roll(pos,1,1),np.gradient(pos,axis=0))
        normal/=np.maximum(np.linalg.norm(normal,axis=2,keepdims=True),1e-8)
        v=np.empty((*pos.shape[:2],9),'<f4')
        v[:,:,:3]=pos
        # Give every strip a non-degenerate UV footprint on its swatch.
        v[:,:,3]=uv[0]+np.linspace(-.0014,.0014,n)
        v[:,:,4]=uv[1]+np.linspace(-.0014,.0014,len(samples))[:,None]
        if uv==cotton and out is body:
            v[:,:,3]=(2624+80*np.linspace(0,1,n))/2048
            v[:,:,4]=(272+728*(1.34-samples[:,None]))/2048
        v[:,:,5:8]=normal
        v[:,:,8]=(2.48 if uv==skin else 1.75)+normal[:,:,1]*.41+normal[:,:,0]*.23+normal[:,:,2]*.19
        v[:,:,8]*=.75+.25*np.clip((pos[:,:,1]+2.26)/.132,0,1)
        if uv in (cotton,skin):
            for belt in (-3.08,-2.57):
                v[:,:,8]*=1-.26*np.exp(-((pos[:,:,2]-belt)/.054)**2)
        u=np.roll(v,-1,1)
        out.extend(np.stack([v[:-1],u[:-1],u[1:],v[:-1],u[1:],v[1:]],2).tobytes())
    # Loose opaque theatre shirt, bound hem, shallow round neck.
    cloth=[]
    for h,w,top in [(.364,.187,1.093),(.37,.188,1.094),(.39,.185,1.097),(.44,.181,1.108),
                    (.47,.18,1.12),(.51,.185,1.122),(.55,.189,1.109),(.63,.187,1.116),
                    (.68,.186,1.124),(.74,.188,1.131),(.81,.184,1.135),(.87,.172,1.134),
                    (.915,.16,1.139),(.947,.153,1.133),(.98,.15,1.147),(1.02,.151,1.151),
                    (1.09,.159,1.165),(1.145,.162,1.161),(1.205,.166,1.139),(1.237,.164,1.127),
                    (1.261,.144,1.117),(1.283,.104,1.111),(1.299,.077,1.116),(1.312,.051,1.11)]:
        cloth.append((h,0,1.012,w,top-1.012,.133))
    surface(body,cloth[:2],edge,.007,64)
    surface(body,cloth[1:-2],cotton,.007,64)
    surface(body,cloth[-3:],edge,.007,64)
    for sign in (-1,1):
        def limb(out,levels,uv,fold=0):
            surface(out,[(h,sign*x,y,r,d,d) for h,x,y,r,d in levels],uv,fold,28)
        limb(body,[(.696,.246,1.084,.028,.018),(.723,.245,1.087,.027,.02),
                   (.755,.242,1.084,.026,.023),(.815,.237,1.068,.032,.029),
                   (.894,.228,1.046,.04,.038),(.926,.223,1.041,.039,.037),
                   (.954,.218,1.038,.034,.035),(.973,.217,1.04,.035,.038),
                   (1.024,.209,1.046,.039,.042),(1.106,.198,1.048,.043,.045),
                   (1.155,.187,1.046,.045,.045)],skin)
        sleeve=[(1.09,.201,1.04,.052,.054),(1.098,.2,1.04,.053,.055),
                (1.115,.197,1.045,.051,.056),(1.161,.186,1.048,.055,.062),
                (1.206,.172,1.048,.059,.069),(1.232,.164,1.044,.056,.065),
                (1.247,.15,1.041,.054,.057),(1.263,.132,1.039,.044,.044),
                (1.278,.113,1.038,.026,.025),(1.284,.098,1.038,.007,.008)]
        limb(body,sleeve[:2],edge,.004)
        limb(body,sleeve[1:],cotton,.004)
        limb(feet,[(.097,.087,1.011,.033,.036),(.151,.085,1.009,.03,.032),
                   (.196,.084,1.01,.032,.035),(.248,.082,1.016,.041,.045),
                   (.296,.079,1.022,.048,.052),(.333,.078,1.026,.047,.05),
                   (.383,.076,1.032,.043,.046),(.433,.073,1.036,.046,.048),
                   (.48,.071,1.042,.05,.052)],skin)
        # Anatomical sock sections from heel over instep to relaxed toes.
        # Rotate the forefoot away from the midline, keeping both heels down.
        limb(feet,[(.067,.088,1.005,.035,.049),(.118,.086,1.009,.037,.046),
                   (.144,.085,1.009,.033,.037),(.168,.085,1.01,.034,.038)],sock)
        limb(feet,[(.163,.085,1.01,.034,.038),(.17,.085,1.01,.035,.039)],edge)
        rows=[(.000,.067,.002,.003),(.009,.065,.028,.027),(.032,.066,.037,.041),
              (.055,.069,.038,.049),(.08,.063,.036,.047),(.115,.046,.035,.039),
              (.148,.026,.041,.032),(.17,.014,.043,.027),(.193,.002,.038,.023),
              (.209,-.003,.028,.017),(.216,-.005,.014,.01),(.22,-.006,.002,.002)]
        # Build in a local sole frame and rotate both points and normals.
        foot=bytearray()
        surface(foot,[(t,0,origin,w,d,d) for t,origin,w,d in rows],sock,n=32)
        v=np.frombuffer(foot,'<f4').reshape(-1,9)
        angle=sign*(.295+.045*sign)
        for k in (0,5):
            u,vh,t=v[:,k:k+3].copy().T
            if k==0:u-=8.72;vh+=3.2;t+=2.1
            u=-u
            v[:,k]=cos(angle)*u-sin(angle)*t
            v[:,k+1]=-sin(angle)*u-cos(angle)*t
            v[:,k+2]=-vh
        v[:,:3]+=[8.72+sign*.087,-3.2+.947,-2.1]
        v[:,8]=1.7+.35*v[:,6]+.15*v[:,5]
        feet.extend(foot)
    return body,feet

def cellar(target,batches,box,tube,q,part):
    clear_shaft(batches)
    patient(target,batches,part)
    rng=Random(471)
    base=-3.2
    dark=10
    def B(m,x,y,z,w,h,d,k=1):box(m,x,base+y,z,w,h,d,k)
    def T(m,a,b,r,k=1,r2=None,n=9):
        tube(m,(a[0],base+a[1],a[2]),(b[0],base+b[1],b[2]),r,r if r2 is None else r2,k,n)
    def oval(m,x,y,z,w,h,d,k=1):
        def p(a,b):return x+w*cos(a)*cos(b),base+y+h*sin(b),z+d*sin(a)*cos(b)
        for j in range(8):
            b=j*pi/8-pi/2
            for i in range(14):
                a=i*tau/14
                q(m,p(a,b),p(a+tau/14,b),p(a+tau/14,b+pi/8),p(a,b+pi/8),shade=k*(.89+.19*sin(b)+.12*sin(a)))
    # T4 has no intermediate floors. Two low openings in the lowest six courses.
    def radial(a,y,r=2.2):return 8+r*cos(a),base+y,-8+r*sin(a)
    for j in range(45):
        y=j*.35
        for i in range(32):
            a=i*tau/32
            if j<6 and i in (7,8,15,16):continue
            b=a+tau/32
            q(3,radial(a,y),radial(b,y),radial(b,y+.35),radial(a,y+.35),shade=rng.uniform(1.05,1.65))
    for i in range(32):
        a,b=i*tau/32,(i+1)*tau/32
        q(SLATE,radial(a,0),radial(b,0),(8,base,-8),(8,base,-8),shade=1.1)
        q(WALNUT,radial(a,15.75),radial(b,15.75),(8,17.33,-8),(8,17.33,-8),shade=2.2)
    # Thick reveals bridge the round shaft and flat jambs.
    for s in (-1,1):
        B(3,5.64,1.05,-8+s*.52,.5,2.1,.14,1.6)
        B(PEARL,8+s*.52,1.05,-5.64,.14,2.1,.5,2.33)
    for y in (-.035,2.135):
        B(SLATE,5.64,y,-8,.5,.07,.9,1.15)
        B(PEARL,8,y,-5.64,.9,.07,.5,1.62)
    # The hidden R6 hatch follows the floor finish with two flush hinges.
    for i in range(4):
        box(BASALT,2.8,.002,-8+(i-1.5)*.25,.99,.008,.247,1.1)
    for x in (2.47,3.13):box(dark,x,.008,-8.44,.093,.009,.12,2.1)
    box(dark,2.8,.009,-7.62,.08,.008,.12,1.65)
    box(GOLD,2.8,.015,-7.62,.016,.005,.044,1.3)
    # The actual hatch key stays in the attic until the T2 puzzle is defined.
    tube(GOLD,(-7,12.631,8),(-7,12.631,8.19),.014,.014,2.4)
    for i in range(12):
        def key(j):return -7+.044*cos(j*tau/12),12.631,7.96+.044*sin(j*tau/12)
        tube(GOLD,key(i),key(i+1),.01,.01,2.2)
    for z in (8.14,8.18):box(GOLD,-6.98,12.631,z,.052,.022,.02,2)
    lights=[(x,z) for x in (1.2,4.4) for z in (-6.2,-9.8)]
    def glow(x,y,z):
        return sum(2.6/(1+5*((x-a)**2+(z-b)**2+(y-1.64)**2)) for a,b in lights)
    for x,z in lights:
        dx,dz=(.21,0) if x==-.41 else (0,.23 if z>-8 else -.23)
        B(dark,x+dx*.84,1.45,z+dz*.84,.12,.37,.12,2.3)
        T(dark,(x+dx,1.36,z+dz),(x,1.49,z),.023,3)
        T(GOLD,(x,1.45,z),(x,1.5,z),.035,1.6,.105)
        T(OPAL,(x,1.49,z),(x,1.67,z),.044,3.6,.035)
        T(GOLD,(x,1.67,z),(x+.012,1.76,z),.028,7,.001)
        T(OPAL,(x,1.67,z),(x,1.724,z),.019,7,.003)
    for cx in (2.8,):
        B(3,cx,-.07,-8,5.2,.1,4,.58)
        B(3,cx,2.83,-8,5.2,.06,4,.92)
        for i in range(9):
            for j in range(8):
                x=cx+(i-4)*5.2/9
                z=-8+(j-3.5)*.5
                B(SLATE,x,-.016,z,.57,.032,.492,rng.uniform(.85,1.2)+glow(x,0,z))
        for s in (-1,1):
            z=-8+s*2
            B(3,cx,1.4,z+s*.093,5.2,2.8,.14,.56)
            for j in range(8):
                for i in range(10):
                    width=.52
                    x=cx+(i-4.5)*width
                    B(3,x,.175+.35*j,z+s*.042,width-.007,.343,.084,rng.uniform(1.06,1.55)+glow(x,.175+.35*j,z))
            x=cx+s*2.6
            if x< -5:
                B(3,x-.055,1.4,-8,.11,2.8,4,1.45)
            else:
                for t in (-1,1):
                    B(3,x+s*.09,1.4,-8+1.225*t,.18,2.8,1.55,1.72)
                B(3,x+s*.09,2.45,-8,.18,.7,.9,1.43)
    B(SLATE,0,-.045,-8,.4,.09,.9)
    B(3,0,2.16,-8,.4,.12,.9)
    for x in (0,5.62):
        for s in (-1,1):
            B(dark,x,1.06,-8+.5*s,.42,2.12,.1,2.65)
        with part('steel'+str(int(x==0)),(x,base,-8)):
            B(SILVER,x,1.05,-8,.1,2.1,.895,2.29)
            for s in (-1,1):
                for j in range(5):
                    B(PEARL,x+s*.054,.24+j*.405,-8,.016,.38,.77,1.26)
                for z in (-8.38,-7.62):
                    B(dark,x+s*.071,1.05,z,.038,2.08,.056,3.6)
                    for j in range(6):B(SILVER,x+s*.095,.12+j*.37,z,.015,.033,.033,2.7)
                u=x+s*.09
                B(dark,u,1.25,-7.8,.066,.32,.2,1.62)
                if x:
                    B(TURQUOISE,u+s*.035,1.36,-7.8,.007,.042,.148,4)
                    for i in range(12):
                        B(PEARL,u+s*.04,1.302-.052*(i//3),-7.8+.05*(i%3-1),.018,.04,.04,2.54)
                else:
                    B(GOLD,u+s*.036,1.25,-7.8,.022,.136,.092,2.12)
                    B(dark,u+s*.052,1.24,-7.8,.018,.062,.015)
                    oval(dark,u+s*.053,1.27,-7.8,.012,.02,.02)
    B(WALNUT,2.8,2.778,-8,1,.04,1,2)
    for z in (-8.35,-7.65):B(dark,2.8,2.74,z,1,.042,.071,3)
    # Continuous resin floor, flush composite panels, light coves.
    for cz,lab in ((-2.8,False),(2.8,False),(-2.8,True)):
        # Third shell is the lab. Rotate it together with its fittings at the end.
        if lab:lab_start={m:len(b) for m,b in batches.items()}
        # Smooth pools from the two LED rows, with contact shade at the feet
        # of the racks, console and chair. No floor joints or second surface.
        def floor_point(i,j):
            return 6+i*.125,base,cz-2.6+j*.13
        for i in range(32):
            for j in range(40):
                q(PEARL,floor_point(i,j),floor_point(i+1,j),floor_point(i+1,j+1),floor_point(i,j+1))
        verts=np.frombuffer(batches[3],'<f4').reshape(-1,9)[-32*40*6:]
        x,z=verts[:,0]-8,verts[:,2]
        light=1.36+.38*np.exp(-((abs(x)-.68)/.41)**2)-.29*abs(x)
        if lab:
            light*=1-.62*np.clip((abs(x)-.87)*2.1,0,1)*np.clip(4.85-abs(z+2.8)*2,0,1)
        elif cz<0:
            light*=1-.56*np.exp(-((x-.72)**2*3.7+(z+2.94)**2))
        else:
            light*=1-.55*np.exp(-((z-2.56)**2+x*x)*2.4)
            light*=1-.48*np.exp(-((z-3.54)**2*4+x*x*.48))
            light*=1-.49*np.clip((abs(x)-.95)*2,0,1)*np.clip(2.95-z,0,1)
        verts[:,8]=light
        del verts,x,z
        B(PEARL,8,2.85,cz,4,.1,5.2,1.32)
        for s in (-1,1):
            x=8+s*2
            B(dark,x+s*.074,1.4,cz,.12,2.8,5.2,1.25)
            for j in range(8):
                for k in range(8):
                    y=.12+(k+.5)*.325
                    B(PEARL,x+s*.026,y,cz+(j-3.5)*.65,.052,.325,.639,1.64+.145*k+.09*(j%2))
                B(dark,x,.35,cz+(j-3.5)*.65,.025,.048,.646,2.1)
            B(dark,x,.066,cz,.064,.132,5.2,2.5)
            B(TURQUOISE,x,.14,cz,.066,.015,5.2,3.67)
            B(PEARL,8+s*.68,2.78,cz,.18,.04,4.35,5)
            B(TURQUOISE,8+s*1.93,2.72,cz,.14,.061,5.2,4.5)
            z=cz+s*2.6
            if z>5 or (lab and s==1):
                B(PEARL,8,1.4,z+.06,4,2.8,.12,2.64)
            else:
                for t in (-1,1):
                    B(PEARL,8+t*1.225,1.4,z+s*.1,1.55,2.8,.2,2.47)
                    B(dark,8+t*.49,1.05,z,.08,2.1,.09,2.4)
                B(PEARL,8,2.45,z+s*.1,.9,.7,.2,2.33)
    # Electronics workbench, soldering station and transceivers.
    B(PEARL,9.54,.87,-2.77,.89,.09,3.83,2)
    B(dark,9.55,.406,-2.77,.8,.812,3.76,2.4)
    for i in range(5):
        for j in range(3):
            z=-4.25+.74*i
            B(PEARL,9.144,.2+.24*j,z,.038,.226,.721,2.28)
            B(dark,9.115,.26+.24*j,z,.023,.024,.33)
    # Instrument rail and inspection light over the anti-static work surface.
    B(dark,9.94,1.34,-2.77,.12,.58,3.8,1.95)
    B(PEARL,9.77,1.94,-2.77,.46,.075,3.82,1.89)
    B(TURQUOISE,9.59,1.891,-2.77,.06,.02,3.68,4.27)
    for i in range(4):
        z=-1.38-.88*i
        B(PEARL,9.86,1.34,z,.055,.46,.78,1.44)
        B(dark,9.822,1.35,z,.028,.34,.57,1.18)
        for j in range(21):
            t=z+(j-10)*.024
            B(EMERALD if i%2 else TURQUOISE,9.8,1.35+.073*sin(j*.64+i),t,.014,.028,.019,3.8)
        for j in range(3):oval(SILVER,9.80,1.23+j*.113,z+.34,.034,.034,.034,1.9)
    for z in (-1.38,-1.94,-2.46):
        B(EMERALD,9.5,.933,z,.51,.027,.328,1.18)
        for i in range(4):
            for j in range(3):
                x,u=9.31+i*.121,z+(j-1)*.095
                B(dark,x,.964,u,.07,.033,.055,1.39)
                for k in (-1,1):B(GOLD,x,.951,u+k*.035,.085,.014,.009,1.87)
        for i in range(9):B(GOLD,9.31+i*.043,.95,z+.15,.024,.015,.029,1.5)
    B(dark,9.5,1.049,-3.62,.42,.27,.39,2)
    B(TURQUOISE,9.28,1.08,-3.65,.02,.1,.2,3)
    B(SILVER,9.47,.969,-4.18,.37,.09,.23,2)
    T(dark,(9.29,1.042,-4.21),(9.63,1.12,-4.14),.036,2)
    T(SILVER,(9.63,1.12,-4.14),(9.81,1.165,-4.11),.018,2.6,.002)
    for j in range(15):
        a,b=j/15,(j+1)/15
        def cable(t):return 9.31+.02*sin(t*pi),1.04-.105*sin(t*pi),-4.21+.53*t
        T(dark,cable(a),cable(b),.009,1.6)
    for j in range(3):
        z=-1.51-j*1.03
        B(dark,6.37,1,z,.71,2,.97,2.34)
        for h in range(5):
            y=.49+h*.316
            B(PEARL,6.737,y,z,.041,.303,.91,1.28)
            B(dark,6.766,y,z,.027,.198,.56,1.22)
            for i in range(17):
                B(TURQUOISE,6.787,y,z+(i-8)*.028,.01,rng.uniform(.015,.16),.017,4.4)
            for s in (-1,1):oval(SILVER,6.79,y,z+s*.36,.057,.073,.073,1.63)
    for m,buf in batches.items():
        vertices=np.frombuffer(buf,dtype='<f4',offset=lab_start.get(m,0)).reshape(-1,9)
        vertices[:,[0,2,5,7]]=vertices[:,[2,0,7,5]]*[-1,1,-1,1]+[-5.6,-16,0,0]
        del vertices
    B(PEARL,8,-.04,0,.9,.08,.4,1.44)
    operating_room(B,T,oval,q,base)
    # Three banks of displays. Fine telemetry, level bars and status lamps.
    def screen(x,y,z,side,index):
        def panel(m,u,v,w,h,k,offset):
            if side:B(m,x-side*offset,y+v,z+u,.018,h,w,k)
            else:B(m,x+u,y+v,z-offset,w,h,.018,k)
        panel(dark,0,0,.754,.54,1.8,0)
        panel(TURQUOISE,0,0,.715,.49,.48,.012)
        panel(PEARL,-.14,.18,.37,.016,3.6,.024)
        for j in range(22):
            h=.036+.17*(.5+.5*sin(j*.46+index))**2
            panel(TURQUOISE if index%4 else EMERALD,(j-10.5)*.028,h*.5-.133,.019,h,3.63,.025)
        for j in range(4):panel(PEARL,.16+j*.05,.175,.028,.027,3,.026)
    for i in range(4):
        for j in range(3):
            screen(8+(i-1.5)*.77,1.08+j*.554,5.32,0,i+j)
            for s in (-1,1):screen(8+s*1.91,1.08+j*.554,4.72-i*.77,s,i+2*j)
    for s in (-1,1):
        for z in (1.13,1.89):
            B(dark,8+s*1.64,1,z,.635,2,.705,1.83)
            for i in range(12):
                x=8+s*1.307
                B(PEARL,x,.22+i*.147,z,.035,.126,.657,1.06)
                B(TURQUOISE,x-s*.027,.22+i*.147,z-.19,.021,.026,.13,4)
    B(dark,8,.405,3.56,1.97,.81,.56,2.4)
    B(PEARL,8,.86,3.56,2.2,.11,.73,1.87)
    for i in range(3):
        B(dark,8+(i-1)*.67,.937,3.62,.63,.054,.4,1.86)
        B(TURQUOISE,8+(i-1)*.67,.969,3.62,.56,.018,.33,1.3)
    # The pilot in residents.py sits in this chair.
    for s in (-1,1):
        B(dark,8+s*.36,.682,2.58,.073,.366,.12,2.34)
        B(PEARL,8+s*.36,.85,2.51,.091,.058,.452,1.67)
        B(TURQUOISE,8+s*.36,.85,2.277,.06,.013,.018,4)
        T(dark,(8,.09,2.58),(8+s*.43,.057,2.31),.033,2)
        oval(dark,8+s*.43,.058,2.31,.044,.058,.063,2)
    T(SILVER,(8,0,2.58),(8,.47,2.58),.38,1.78,.075)
    B(dark,8,.49,2.58,.71,.135,.63,2.2)
    B(dark,8,.87,2.87,.67,.8,.11,2.2)


def operating_room(B,T,oval,q,base):
    x,z=8.72,-2.94
    dark=10
    # Telescopic pedestal, segmented mattress and side rails.
    for y,w,h,d,m,k in [(.065,.75,.13,1.42,dark,2),(.16,.68,.07,1.26,PEARL,2.1),
                         (.37,.42,.38,.72,SILVER,1.8),(.55,.48,.06,.8,dark,2),
                         (.63,.36,.15,.65,SILVER,2.4),(.705,.85,.085,2.08,PEARL,2.3)]:
        B(m,x,y,z,w,h,d,k)
    # Recessed amber supports with bevelled edges, inside a split silver shell.
    def pad(a,b,y,w,d,h):
        def point(i,f,dy):
            t=tau*i/32
            def bevel(v):return (1 if v>=0 else -1)*abs(v)**.42
            return a+w*f*bevel(cos(t)),base+y+dy,b+d*f*bevel(sin(t))
        for i in range(32):
            for u,v,r,t,k in [(0,.64,1,1,1.18),(.64,.91,1,.95,1.48),(.91,1,.95,.81,1.74),(1,1,.81,0,1.6)]:
                q(GOLD,point(i,r,u*h),point(i,t,v*h),
                  point(i+1,t,v*h),point(i+1,r,u*h),shade=k)
    B(dark,x,.763,z,.935,.084,2.14,2)
    for sz,length in [(-3.75,.194),(-3.339,.202),(-2.919,.204),(-2.48,.222),(-2.085,.16)]:
        pad(x,sz,.796,.395,length,.092)
        for side in (-1,1):
            pad(x+side*.359,sz,.869,.042,length,.092)
    for side in (-1,1):
        a=x+side*.46
        B(SILVER,a,.808,z,.119,.149,2.176,2.15)
        B(dark,a,.887,z,.081,.013,2.102,2.5)
        for j in range(43):
            B(PEARL,a,.898,-3.948+.048*j,.071,.012,.026,2.25)
        for j in range(8):
            B(dark,a+side*.061,.814,-3.85+.261*j,.008,.075,.233,1.7)
            B(TURQUOISE,a+side*.066,.817,-3.85+.261*j,.006,.014,.194,3)
    # Open scanner arch at the head. Concentric ribs leave the face visible.
    for b in (-3.945,-3.998):
        for j in range(32):
            def arc(i):return x+.468*cos(i*pi/32),.866+.594*sin(i*pi/32),b
            T(SILVER,arc(j),arc(j+1),.039,2.3)
            if b== -3.945:
                def strip(i):return x+.435*cos(i*pi/32),.866+.558*sin(i*pi/32),b+.012
                T(TURQUOISE,strip(j),strip(j+1),.009,3.8)
    for s in (-1,1):
        a=x+.456*s
        B(PEARL,a,.943,-3.957,.135,.258,.174,2)
        for r,t,m in [(.084,.071,dark),(.063,.082,SILVER),(.039,.093,TURQUOISE)]:
            T(m,(a,.961,-3.96),(a+s*t,.961,-3.96),r,2.8,n=18)
    pad(x,-3.304,.869,.223,.15,.06)
    pad(x,-3.527,.876,.175,.184,.071)
    pad(x,-2.36,.872,.177,.168,.104)
    pad(x,-2.129,.873,.171,.098,.079)
    for side in (-1,1):
        a=x+side*.435
        T(SILVER,(a,.79,-3.91),(a,.79,-1.98),.023,2.4)
        for b in (-3.82,-3.2,-2.82,-2.42,-2.06):
            B(dark,a,.743,b,.052,.122,.061,2.6)
            B(TURQUOISE,a+side*.028,.755,b,.007,.029,.035,3.8)
        # Contoured arm supports.
        pad(x+side*.228,-2.992,.88,.068,.208,.126)
        pad(x+side*.246,-2.762,.883,.068,.137,.178)
        for b in (-3.82,-2.08):
            T(SILVER,(a,.79,b),(a,.94,b),.016,2.2)
            oval(SILVER,a,.94,b,.022,.022,.022,2.3)
        T(SILVER,(a,.94,-3.82),(a,.94,-3.24),.017,2.2)
        T(SILVER,(a,.94,-2.29),(a,.94,-2.08),.017,2.2)
        T(SILVER,(a,.79,-3.24),(a,.94,-3.24),.016,2.2)
        T(SILVER,(a,.79,-2.29),(a,.94,-2.29),.016,2.2)
    # Padded webbing follows the silhouette. Four individual side releases.
    for j,(b,height,width) in enumerate([(-3.08,.158,.075),(-2.57,.129,.069)]):
        def strap(t,v):
            return x+.431*sin(t),base+.854+(.148+height)*cos(t)**.59,b+v
        for i in range(32):
            a,c=(i/32-.5)*pi,((i+1)/32-.5)*pi
            for lo,hi,m in [(-.5,-.4,SILVER),(-.4,.4,dark),(.4,.5,SILVER)]:
                q(m,strap(a,lo*width),strap(a,hi*width),strap(c,hi*width),strap(c,lo*width),shade=2.3)
        for side in (-1,1):
            a=x+side*.432
            B(SILVER,a,.925,b,.085,.137,.144,2.3)
            B(dark,a+side*.045,.93,b,.014,.101,.108,1.7)
            B(RUBY,a+side*.054,.93,b,.012,.054,.074,2.6)
    # Temple contacts, open face, cable loom into the acquisition unit.
    def cord(m,fn,r,k,steps=24):
        for i in range(steps):T(m,fn(i/steps),fn((i+1)/steps),r,k,n=8)
    for s in (-1,1):
        a=x+s*.117
        T(dark,(x+s*.083,1.05,-3.56),(a,1.05,-3.56),.06,2)
        T(PEARL,(a,1.05,-3.56),(a+s*.022,1.05,-3.56),.056,2.6)
        T(TURQUOISE,(a+s*.022,1.05,-3.56),(a+s*.029,1.05,-3.56),.033,4)
        cord(dark,lambda t:(a+s*.105*sin(pi*t),1.05+.305*sin(pi*t)+.25*t,-3.56-.62*t),.013,2)
    for b in (-3.618,-3.644):
        cord(SILVER,lambda t:(x+.12*cos(t*pi),1.05+.118*sin(t*pi),b),.013,2.3)
    B(PEARL,x,.613,-4.29,.66,1.226,.46,2)
    B(dark,x,1.217,-4.29,.72,.095,.5,2)
    for i in range(9):B(dark,x,.31+i*.041,-4.052,.45,.016,.02,1.5)
    for s in (-1,1):B(TURQUOISE,x+s*.117,1.259,-4.18,.067,.032,.066,4)
    T(SILVER,(x,1.23,-4.3),(x,1.76,-4.3),.05,2)
    # Recessed controls and cable sockets on the aisle side.
    B(dark,x-.334,.893,-4.29,.022,.386,.374,2)
    for i in range(4):
        for j in range(3):
            B(PEARL if i else TURQUOISE,x-.35,1.022-i*.082,-4.29+.095*(j-1),.018,.043,.066,2.6)
    for i in range(6):
        B(SILVER,x-.337,.214+i*.046,-4.29,.016,.018,.32,1.4)
    for s in (-1,1):
        T(SILVER,(x+s*.117,1.256,-4.18),(x+s*.117,1.307,-4.18),.029,2.4)
    # Three traces on a dark glass display facing the bedside aisle.
    def display(a,y,b):
        B(PEARL,a,y,b,.114,.675,1.02,2)
        B(dark,a-.062,y,b,.031,.625,.97,1.45)
        for row,m in enumerate((EMERALD,TURQUOISE,GOLD)):
            h=y+.184-row*.18
            for i in range(9):B(SILVER,a-.079,h,b+.08*(i-4),.004,.148,.003,.61)
            def trace(t):
                v=(t*4)%1
                dy=.064*max(0,1-abs(v-.42)*12)-.034*max(0,1-abs(v-.51)*16) if row==0 else .03*sin(t*31+row)*cos(t*17)+.012*sin(t*116)
                return a-.087,h+dy,b+.4-t*.8
            cord(m,trace,.006,4,112)
            B(m,a-.086,h,b+.43,.015,.045,.023,4)
    display(x,1.855,-4.37)
    display(9.9,1.62,-2.95)
    # Articulated ceiling light with six recessed reflectors.
    T(SILVER,(9.45,2.8,-2.3),(9.45,2.42,-2.3),.062,2)
    T(PEARL,(9.45,2.42,-2.3),(x,2.23,z),.053,2.5)
    for y,r,m in [(2.19,.345,PEARL),(2.14,.323,dark)]:
        T(m,(x,y-.032,z),(x,y+.032,z),r,2.3,n=32)
    for i in range(6):
        a,b=x+.207*cos(i*pi/3),z+.207*sin(i*pi/3)
        T(PEARL,(a,2.087,b),(a,2.119,b),.082,5,n=16)
    T(SILVER,(x,1.99,z),(x,2.119,z),.027,2.5)
