"""Solid, metre-scale cast for the Quest world. +Z is the front in local space."""
from math import sin,cos,pi
import numpy as np
from PIL import Image

cast=[]
def actor(name,pos,yaw,crop=0):
    def register(build):
        cast.append((name,pos,yaw,crop,build))
        return build
    return register

def origin(i):
    return 2048+672*(i%3),1024*(i//3)

def atlas(target,diffuse,normal):
    models.clear()
    color=Image.new('RGB',(4096,2048))
    bump=Image.new('RGB',color.size,(128,128,255))
    color.paste(diffuse)
    bump.paste(normal)
    for i,(name,_,_,crop,build) in enumerate(cast):
        x,y=origin(i)
        with Image.open(target.parent/'Figuren'/(name+'-Entwurf-01.png')) as art:
            patch=art.convert('RGB').crop((crop,0,crop+560,1024))
            if name=='Konrad':
                # Feather the edge of the three-quarter portrait into the sculpted cheek.
                pixels=np.array(patch)
                v,u=np.mgrid[:135,:560]
                mask=np.clip((u-256+.05*(v-62))/12,0,1)*np.clip((v-28)/15,0,1)
                pixels[:135]=pixels[:135]*(1-mask[:,:,None])+mask[:,:,None]*[181,126,91]
                patch=Image.fromarray(pixels)
            if name=='Alien':
                # Wrap the portrait around the entire skull with a continuous skin grain.
                v,u=np.mgrid[:1024,:560]
                a=(u-280)*2*pi/548
                h=(1018-v)/1012
                w=np.interp(h,[0,.06,.18,.32,.41,.55,.67,.78,.9,1],[.014,.051,.075,.103,.113,.13,.136,.129,.097,.002])
                source=np.asarray(patch)
                face=source[np.clip(np.rint(119+(.165-.393*h)*445),0,1023).astype(int),
                            np.rint(271+w*np.sin(a)*480).astype(int)]
                blend=np.clip((1.41-abs(a))/.52,0,1)*np.clip((.956-h)/.2,0,1)
                grain=np.random.default_rng(16).normal(0,6,(1024,560,1))
                base=[113,135,58]+grain+16*h[:,:,None]
                patch=Image.fromarray(np.clip(face*blend[:,:,None]+base*(1-blend[:,:,None]),0,255).astype('uint8'))
            if name=='Theobald':
                # The head seam lies at the back. A dark inner rim follows each aperture.
                linen=np.random.default_rng(42).normal(0,8,(1024,560,1))+[216,196,168]
                linen=np.clip(linen,0,255)
                patch=Image.fromarray(linen.astype('uint8'))
                v,u=np.mgrid[:520,:560]
                radius=np.hypot((abs(u-280)-34)/18,(v-231)/63)
                mask=np.clip((radius-1)*13,0,1)*(.73+.27*np.clip((radius-1)*4,0,1))
                patch.paste(Image.fromarray((linen[:520]*mask[:,:,None]+[17,12,10]*(1-mask[:,:,None])).astype('uint8')))
            color.paste(patch,(x,y))
        # Allocate swatches in the same deterministic order as the mesh.
        model=Model(i,crop)
        build(model)
        if name=='Mortimer':brutus(model)
        for key,(a,b) in model.colors.items():
            color.paste('#'+key,(x+a-10,y+b-10,x+a+10,y+b+10))
        models.append(model)
    from lina_costume import theatre_cotton
    theatre_cotton(color)
    return color,bump

models=[]
def emit(batches,moving):
    # The original stone/Lina atlas occupies the left 2048 square, at 1:1.
    np.frombuffer(batches[3],'<f4').reshape(-1,9)[:,3]*=.5
    for name,data in moving.items():
        if name.endswith('_3'):data[:,3]*=.5
    # Neck anchors (height, forward offset) in each model's rest frame.
    anchors=[(1.151,.179),(1.622,.014),(1.235,.065),(1.621,.06),(1.858,0),(1.438,.04)]
    for i,(model,(_,pos,a,_,_)) in enumerate(zip(models,cast)):
        rot=np.array([[cos(a),0,-sin(a)],[0,1,0],[sin(a),0,cos(a)]])
        h,z=anchors[i]
        pivot=np.array([0,h,z])@rot+pos
        for region in dict.fromkeys(model.regions):
            v=np.concatenate([p for p,r in zip(model.parts,model.regions) if r==region])
            if region.startswith("Dog"):
                v[:,:3]+=np.array([8.,5.6,.69])
                moving['live'+region+'3_3']=v.astype('<f4')
                moving['live'+region+'3_pivot']=np.array([8.,5.6,.69],'f4')
                continue
            v[:,:3]=v[:,:3]@rot+pos
            v[:,5:8]=v[:,5:8]@rot
            assert np.isfinite(v).all()
            if region=='Fixed':
                batches[3].extend(v.astype('<f4').tobytes())
                continue
            key=f'live{region}{i}'
            moving[key+'_3']=v.astype('<f4')
            moving[key+'_pivot']=pivot.astype('f4')

def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-10)

class Model:
    def __init__(self,i,crop):
        self.parts=[]
        self.region="Body"
        self.regions=[]
        self.colors={}
        self.offset=origin(i)
        self.crop=crop
        self.rng=np.random.default_rng(42+i)

    def surface(self,q,tex,gain=1,closed=True):
        n=np.cross(np.gradient(q,axis=1),np.gradient(q,axis=0))
        if closed:n[:,0]=n[:,-1]=n[:,0]+n[:,-1]
        n=unit(n)
        t,s=np.mgrid[0:1:complex(0,len(q)),0:1:complex(0,len(q[0]))]
        if isinstance(tex,str):
            k=len(self.colors)
            a,b=self.colors.setdefault(tex,(572+20*(k%5),12+20*(k//5)))
            u,v=a+4*s-2,b+4*t-2
        elif callable(tex):
            u,v=tex(q,s,t)
            u=u-self.crop
        else:
            a,b,w,h=tex
            u,v=a-self.crop+w*s,b+h*(1-t)
        assert u.min()>=0 and u.max()<672 and v.min()>=0 and v.max()<1024
        uv=np.stack(((self.offset[0]+u)/4096,(self.offset[1]+v)/2048),-1)
        light=(1.68+n@np.array([.24,.46,.18]))*gain
        light*=1+.63*np.clip(1-q[:,:,1]/1.5,0,1)
        a=np.concatenate((q,uv,n,light[:,:,None]),-1)
        self.regions.append(self.region)
        self.parts.append(np.stack((a[:-1,:-1],a[:-1,1:],a[1:,1:],a[:-1,:-1],a[1:,1:],a[1:,:-1]),2).reshape(-1,9))

    def loft(self,rows,tex,fold=0,count=12,N=32,gain=1,warp=None):
        y,w,d,z=np.asarray(rows).T[:,:,None]
        a=np.linspace(-pi,pi,N+1)[None,:]
        f=1+fold*(np.cos(count*a+2*y)+.45*np.sin((count-3)*a-3*y))
        q=np.stack((w*np.sin(a)*f,y+0*a,z+d*np.cos(a)*f),-1)
        if warp:warp(q,a)
        self.surface(q,tex,gain)

    def ball(self,c,r,tex,gain=1,N=12):
        x,y,z=c
        w,h,d=r
        self.loft([(y+h*sin(a),w*cos(a),d*cos(a),z) for a in np.linspace(-1.568,1.568,N//2+1)],tex,N=N,gain=gain,warp=lambda q,a:q[:,:,0].__iadd__(x))

    def tube(self,points,r,tex,gain=1,N=10):
        p=np.array(points,float)
        axis=unit(np.gradient(p,axis=0))
        base=np.eye(3)[np.argmin(np.max(abs(axis),axis=0))]
        u=unit(np.cross(axis,base))
        v=np.cross(u,axis)
        a=np.linspace(-pi,pi,N+1)[None,:,None]
        q=p[:,None]+(u[:,None]*np.sin(a)+v[:,None]*np.cos(a))*np.broadcast_to(r,(len(p),))[:,None,None]
        self.surface(q,tex,gain)

    def face(self,Y,Z,eyes,skin,hair,scale=1):
        self.region="Head"
        # Sculpt brow ridge, sockets, cheek bones, bridge, tip and lips.
        x0,y0,k,tilt=eyes
        def sculpt(q,a):
            x,y,z=q.transpose(2,0,1)
            def bump(dx,dy,w,h):
                return np.exp(-((abs(x)-dx)/w)**2-((y-dy)/h)**2)*np.maximum(0,np.cos(a))
            z+=.032*bump(0,-.031,.014,.017)+.015*bump(0,-.008,.011,.035)
            z+=.012*bump(.013,-.035,.009,.009)+.006*bump(.03,.017,.024,.01)
            z+=.006*bump(.042,-.023,.02,.018)-.006*bump(.031,0,.018,.01)
            z+=.005*bump(0,-.056,.03,.008)
        def portrait(q,s,t):
            x=(q[:,:,0]/scale)*k
            y=(Y-q[:,:,1])/scale*k
            u=x0+x-tilt*y
            if k==445:
                # Adelheid's source is a three-quarter view. Sample the unobscured
                # cheek on both sides, anchoring bridge, tip and lips on x=0.
                mid=np.interp(y,[-35,-10,0,7,14,18,25,38,51],[255,260,263,266,269,270,271,270,265])
                width=np.interp(y,[-30,0,15,25,45],[1,1,1.13,1.08,.94])
                return mid-abs(x)*width,139+y*1.05+abs(x)*.085
            if k==529: u=np.where(x>0,239+.88*x-.07*y,u)
            return u,y0+y+tilt*x
        rows=[(-.114,.012,.02,.035),(-.097,.044,.055,.022),(-.075,.061,.071,.011),(-.04,.074,.086,0),(0,.078,.092,0),(.05,.077,.089,-.002),(.077,.061,.071,-.004),(.096,.032,.04,0),(.101,.002,.003,0)]
        a=np.linspace(-pi,pi,61)[None,:]
        y=np.linspace(-.114,.101,45)[:,None]
        w,d,z=[np.interp(y,np.array(rows)[:,0],col) for col in np.array(rows).T[1:]]
        q=np.stack((w*np.sin(a),y+0*a,z+d*np.cos(a)),-1)
        sculpt(q,a)
        q=q*scale+[0,Y,Z]
        self.surface(q[:,19:42],portrait,1.08,False)
        self.surface(np.concatenate((q[:,41:],q[:,1:20]),1),skin,.93,False)
        for side in (-1,1):
            self.ball((side*.078*scale,Y-.014,Z),(.016,.033,.019),skin)
            self.ball((side*.086*scale,Y-.014,Z+.01),(.008,.018,.011),skin,.68)
        self.ball((0,Y+.026,Z-.043),(.084*scale,.082*scale,.067*scale),hair,N=24)

    def hand(self,c,side,skin,up=-1):
        x,y,z=c
        self.ball(c,(.043,.056,.027),skin,N=16)
        for i in range(4):
            a=x+side*(i-1.5)*.019
            b=y+up*(.081-.007*abs(i-1)-.008*(i==3))
            self.tube([(a,y+up*.024,z),(a,b,z+.009),(a,b+.023*up,z-.005),(a,b+.024*up,z-.016)],[.011,.009,.008,.001],skin,N=8)
        self.tube([(x,y,z),(x-side*.043,y+up*.012,z+.009),(x-side*.057,y+up*.04,z),(x-side*.05,y+up*.052,z-.012)],[.021,.016,.012,.002],skin)

    def boots(self,x,z,leather):
        for s in (-1,1):
            for h,w,d,b,col in [(.028,.075,.142,.058,'37261f'),(.064,.074,.14,.058,leather),(.128,.067,.078,0,leather)]:
                self.ball((s*x,h,z+b),(w,h*.64,d),col,N=16)
            for i in range(3):
                self.tube([(s*x+t*.044,.119+.018*i-.02*abs(t),z+.082-.008*i) for t in (-1,0,1)],.005,'a07850')

@actor('Torwaerter',(4.55,0,8.48),pi)
def keeper(m):
    cloth=(189,292,109,91)
    wool=(131,715,51,63)
    hood=(132,187,49,42)
    skin='a56a4c'
    hair=(243,147,44,21)
    m.region="Fixed"
    # Worn wooden armchair with leather upholstery and a cap on the back.
    for s in (-1,1):
        for z in (-.216,.223):
            m.tube([(s*.246,.002,z),(s*.246,.69 if z>0 else 1.24,z)],.031,'69432e',N=8)
        m.tube([(s*.248,.677,-.245),(s*.248,.677,.236),(s*.248,.668,.274)],[.04,.042,.002],'855239')
        m.tube([(s*.246,.14,-.216),(s*.246,.14,.223)],.018,'744731')
        for i in range(7):m.ball((s*.219,.6+i*.1,-.169),(.009,.009,.01),'d59c54',N=8)
    m.ball((0,.427,0),(.367,.098,.341),'663a26',N=24)
    for z in (-.216,.223):
        m.tube([(-.259,.416,z),(.259,.416,z)],.048,'73432c',N=8)
        m.tube([(-.259,.15,z),(.259,.15,z)],.018,'683928',N=8)
    for s in (-1,1):
        m.tube([(s*.246,.416,-.227),(s*.246,.416,.228)],.05,'70402b',N=8)
        m.ball((s*.246,1.235,-.216),(.037,.042,.037),'90613e')
    m.ball((0,.842,-.22),(.332,.454,.07),'573325',N=24)
    m.ball((-.189,1.244,-.22),(.116,.055,.096),hood)
    m.tube([(-.23,1.268,-.22),(-.294,1.22,-.21),(-.311,1.118,-.2)],[.05,.049,.008],hood)
    m.region="Legs"
    m.boots(.168,.403,(105,916,46,57))
    for s in (-1,1):
        m.tube([(s*.168,.139,.403),(s*.17,.245,.391),(s*.178,.434,.414),(s*.148,.534,.383),(s*.119,.553,0)],[.058,.075,.091,.101,.099],wool)
        for i in range(4):
            m.ball((s*.168,.184+i*.034,.398),(.068+i*.004,.026,.072+i*.003),wool)
    m.region="Hem"
    m.loft([(.474,.24,.286,.155),(.52,.265,.321,.149),(.61,.238,.274,.109),(.683,.178,.166,.021),(.732,.196,.169,.026),(.887,.21,.157,.041),(1.004,.166,.137,.063),(1.052,.072,.077,.088)],cloth,.05,N=48,gain=1.38)
    m.loft([(.661,.187,.178,.026),(.704,.189,.178,.026)],'563326')
    m.tube([(-.02,.68,.208),(.047,.677,.211),(.05,.713,.208),(-.02,.714,.208),(-.02,.68,.208)],.006,'d7aa72')
    m.tube([(.014,.681,.218),(.04,.607,.392),(.08,.51,.468)],[.018,.016,.012],'77442c')
    for s in (-1,1):
        # Separate sleeve sections so that unfolding the elbow cannot twist the cuff.
        elbow=(s*.261,.735,.105)
        wrist=(s*.238,.719,.253) if s<0 else (.144,.968,.293)
        m.region="Sleeve"
        m.tube([(s*.154,.935,.056),(s*.211,.866,.067),elbow],[.088,.086,.074],cloth,1.4,N=16)
        m.ball(elbow,(.076,.078,.075),cloth,1.4,N=16)
        m.region="AppleArm" if s>0 else "FreeArm"
        m.tube([elbow,wrist],[.073,.049],cloth,1.4,N=16)
        m.ball(wrist,(.058,.054,.052),'dfbb8a')
        m.tube([wrist,(-.233,.702,.284) if s<0 else (.104,1.011,.33)],.039,skin)
    m.region="FreeHand"
    m.hand((-.231,.692,.294),-1,skin)
    m.region="AppleArm"
    m.ball((.107,1.008,.324),(.04,.05,.033),skin)
    for i in range(4):
        h=1.061-i*.016
        m.tube([(.126,h-.031,.332),(.104,h,.366),(.072,h,.37),(.056,h-.003,.351)],[.012,.011,.009,.005],skin)
    m.tube([(.085,.995,.32),(.061,1.025,.322),(.054,1.06,.336)],[.019,.015,.008],skin)
    m.region="Body"
    m.loft([(.859,.265,.192,.064),(.977,.253,.181,.076),(1.049,.14,.15,.097),(1.078,.084,.085,.136)],hood,.036,N=48,warp=lambda q,a:q.__setitem__((0,slice(None),1),.87+.04*np.sin(a*3)+m.rng.uniform(-.015,.015,a.shape[1])))
    m.ball((0,1.032,.04),(.157,.088,.125),hood)
    for i in range(3):
        m.tube([(-.033,.91+i*.033,.257),(.03,.94+i*.033,.259)],.004,'c09764')
    m.face(1.151,.179,(282,97,636,.28),skin,hair,1.1)
    for s in (-1,1):
        m.ball((s*.076,1.157,.183),(.02,.061,.049),hair,.85,N=16)
    m.loft([(1.008,.01,.013,.254),(1.031,.045,.042,.244),(1.084,.075,.057,.225),(1.119,.077,.051,.212)],hair,.057,N=40)
    for s in (-1,1):
        for i in range(13):
            m.tube([(s*.046,1.243,.119+i*.007),(s*(.084+i*.001),1.182,.114+i*.008),(s*(.102-i*.003),1.108+i*.004,.128+i*.008)],[.012,.013,.002],hair,.85+i*.035)
        m.tube([(0,1.099,.296),(s*.029,1.094,.296),(s*.055,1.066,.276)],[.009,.014,.003],hair)
    m.region="AppleArm"
    for r,col,h in [(.012,'94251b',0),(.009,'ffde95',.005)]:
        m.tube([(-.034,1.064+h,.339),(.015,1.047+h,.351),(.066,1.062+h,.35)],[.002,r,.003],col)

@actor('Adelheid',(1.3,5.6,8.85),pi+.48)
def lady(m):
    blue=(207,684,35,194)
    gold=(265,752,12,193)
    wine=(297,677,18,262)
    skin='bb917f'
    hair='46312d'
    # Continuous skirt, velvet insert and woven borders share the same folds.
    def skirt(q,a):
        q[:,:,1]+=np.maximum(0,1-q[:,:,1])*.012*np.cos(11*a)
    rows=[(.014,.335,.366,-.06),(.075,.32,.351,-.055),(.27,.278,.303,-.038),(.64,.212,.211,-.014),(.964,.162,.151,0),(1.133,.118,.106,0)]
    m.ball((0,.042,-.06),(.321,.028,.342),blue,.72,N=32)
    m.region="Legs"
    m.boots(.108,.047,"512e21")
    m.region="Body"
    m.loft(rows,blue,.061,16,80,1.06,skirt)
    m.loft([(h,w+.003,d+.003,z) for h,w,d,z in rows[:2]],(195,962,61,19),.061,16,80,1.4,skirt)
    def inset(q,s,t):
        u=307+16*(s-.5)
        return np.where(abs(s-.5)>.36,269+4*np.sin(10*s),u),940-380*t
    a=np.linspace(-.233,.233,23)[None,:]
    panel=[]
    for h,w,d,z in rows:
        f=1.026+.061*(np.cos(16*a+2*h)+.45*np.sin(13*a-3*h))
        panel.append(np.stack((w*np.sin(a)*f,h+.012*max(0,1-h)*np.cos(11*a),z+d*np.cos(a)*f),-1)[0])
    m.surface(np.array(panel),inset,1.25,False)
    m.loft([(1.09,.122,.108,0),(1.16,.119,.105,0),(1.24,.138,.117,0),(1.327,.161,.132,.007),(1.37,.158,.121,.005),(1.42,.176,.085,0),(1.451,.07,.07,0)],(255,302,40,55),.024,gain=1.4)
    m.loft([(1.368,.116,.122,.005),(1.425,.119,.088,0),(1.469,.052,.059,0),(1.56,.046,.054,.009)],skin)
    m.loft([(1.1,.126,.112,0),(1.132,.125,.114,0)],(235,365,45,13),gain=1.54)
    m.tube([(-.146,1.435,0),(-.117,1.365,.098),(0,1.354,.142),(.117,1.365,.098),(.146,1.435,0)],.016,gold,1.4)
    for y,z in [(1.116,.115),(1.352,.15)]:
        m.ball((0,y,z),(.024,.03,.01),'cc9748')
        m.ball((0,y,z+.01),(.011,.016,.006),'702039')
    for s in (-1,1):
        m.tube([(s*.134,1.376,0),(s*.178,1.363,0),(s*.204,1.313,.003),(s*.233,1.17,.063),(s*.242,1.087,.097)],[.064,.074,.066,.049,.067],blue,1.4,16)
        m.tube([(s*.232,1.179,.059),(s*.24,1.139,.08)],[.055,.064],gold,1.4)
        m.tube([(s*.243,1.104,.097),(s*.21,1.066,.15),(s*.098,1.012,.202)],[.049,.043,.031],wine,1.25)
        # Hanging split sleeves lined with patterned silk.
        t,a=np.mgrid[0:1:19j,-2.68:2.68:33j]
        q=np.stack((s*(.244+.069*t)+(.069+.014*np.sin(9*t))*np.sin(a),1.127-t*(.68+.086*np.cos(a)),.068-.153*t+(.068+.088*t)*np.cos(a)+.03*np.sin(11*t)),-1)
        m.surface(q[:,3:-3],blue,1.4,False)
        for edge in (q[:,:4],q[:,-4:]):m.surface(edge,(148,431,21,169),1.5,False)
        m.ball((s*.083,1.008,.212),(.041,.032,.025),skin)
        for j in range(4):
            h=1.028-j*.013
            m.tube([(s*.085,h,.22),(s*.045,h-.012,.231),(s*.009,h-.032,.215)],[.009,.007,.004],skin,N=8)
        m.tube([(s*.097,1.011,.209),(s*.064,1.038,.218),(s*.033,1.027,.223)],[.014,.011,.004],skin)
    m.face(1.622,.014,(262,137,445,-.08),skin,hair,.96)
    m.ball((0,1.675,-.007),(.091,.064,.097),hair,N=24)
    m.ball((0,1.57,-.056),(.074,.05,.058),hair,N=20)
    for s in (-1,1):
        m.ball((s*.064,1.636,-.004),(.027,.068,.072),hair,N=20)
        for j in range(5):
            m.tube([(s*.013,1.7-j*.006,.06),(s*.062,1.674-j*.007,.067),(s*.081,1.631-j*.009,.019),(s*.058,1.564,-.05)],[.011,.013,.012,.018],hair,.9+.09*j)
    m.tube([(0,1.661,-.012),(0,1.716,-.042),(0,1.931,-.241)],[.102,.089,.004],(195,65,21,26),1.32,32)
    m.tube([(0,1.66,-.011),(0,1.69,-.028)],[.104,.103],gold,1.5,32)
    m.region="Veil"
    t,a=np.mgrid[0:1:30j,-1:1:29j]
    q=np.stack((a*(.012+.208*np.sqrt(t))+.072*np.sin(4*t),1.935-1.82*t+.03*t*np.sin(6*a),-.245-.29*t+.039*np.sin(6*t+12*a)*np.sqrt(t)-.069*np.sin(8*t)),-1)
    m.surface(q,(147,187,17,68),.99,False)
    m.region="Keys"
    m.tube([(-.09,1.12,.08),(-.125,.925,.143)],.006,'bf8947')
    m.tube([(-.125+.035*cos(a),.9+.035*sin(a),.159) for a in np.linspace(0,2*pi,25)],.004,'c99348',N=6)
    for j in range(3):
        x=-.146+j*.021
        y=.724+.032*j
        m.tube([(x,.878,.16),(x,y,.214)],.006,'d7a353')
        m.tube([(x,y+.01,.213),(x+.016,y+.01,.213)],.009,'cf9844')

@actor('Konrad',(2.85,2.8,-7.865),pi)
def lord(m):
    red=(199,247,60,92)
    trim=(168,520,84,38)
    brass='e3ac56'
    hair='41291f'
    skin='c48b65'
    leather=(112,819,40,67)
    m.region="Legs"
    m.boots(.134,.436,leather)
    for s in (-1,1):
        m.tube([(s*.134,.105,.436),(s*.134,.333,.394),(s*.138,.474,.38),(s*.11,.499,.028)],[.06,.074,.09,.107],(146,588,46,99),N=16)
        m.tube([(s*.134,.101,.436),(s*.134,.233,.407),(s*.134,.317,.394)],[.068,.068,.079],leather,N=16)
        m.tube([(s*.134,.277,.399),(s*.134,.351,.386)],[.085,.087],leather,1.26,16)
    m.region="Body"
    m.loft([(.427,.229,.251,.128),(.507,.242,.293,.13),(.611,.196,.231,.081),(.716,.153,.127,.013),(.926,.21,.142,.017),(1.028,.234,.131,.028),(1.08,.105,.09,.036)],red,.032,N=48,gain=1.35)
    m.loft([(.429,.236,.26,.128),(.496,.251,.298,.13)],trim,.032,N=48)
    m.loft([(.685,.17,.148,.019),(.74,.162,.135,.015)],'633725')
    m.tube([(-.031,.692,.17),(.031,.692,.17),(.031,.738,.17),(-.031,.738,.17),(-.031,.692,.17)],.006,brass)
    m.loft([(1.017,.09,.084,.033),(1.14,.074,.068,.05)],skin)
    m.loft([(1.046,.102,.107,.033),(1.133,.086,.084,.041)],red)
    m.loft([(1.129,.087,.085,.041),(1.141,.088,.086,.041)],'e5cbaa')
    for s in (-1,1):
        m.tube([(s*.147,.991,.006),(s*.222,.969,.018),(s*.254,.842,.035),(s*.29,.716,.129)],[.094,.088,.073,.064],red,1.35,16)
        m.tube([(s*.147,.993,.006),(s*.193,.99,.008)],[.105,.101],trim,1.2,20)
        wrist=(s*.181,.786,.339) if s<0 else (s*.225,.982,.244)
        p=np.array((s*.29,.705,.128))
        m.tube([p,p*.7+np.array(wrist)*.3,wrist],[.062,.068,.045],red,1.4,16)
        m.tube([p*.26+np.array(wrist)*.74,wrist],[.062,.054],trim,1.25,16)
        m.ball(wrist,(.048,.043,.045),'e6d1b3')
        m.tube([(s*.098,1.073,.065),(s*.071,1.014,.157),(0,.944,.171)],.004,brass)
    m.ball((0,.93,.173),(.028,.033,.009),brass)
    m.ball((0,.93,.181),(.019,.023,.005),'995125')
    for j in range(7):
        m.ball((0,.765+.026*j,.153+.002*j),(.01,.01,.009),brass)
    m.ball((-.16,.802,.376),(.046,.036,.038),skin)
    for i in range(4):
        x=-.138-.016*i
        m.tube([(x,.82,.376),(x,.806,.411),(x,.78,.414),(x,.773,.397)],[.012,.011,.009,.006],skin)
    m.tube([(-.168,.819,.372),(-.12,.816,.391),(-.119,.793,.4)],[.017,.014,.006],skin)
    m.ball((.218,1.026,.255),(.042,.057,.024),skin)
    for j in range(4):
        x=.19+.018*j
        m.tube([(x,1.043,.255),(x,1.079,.268),(x+.012*(j-1),1.116 if j<3 else 1.074,.271 if j<3 else .294),(x+.016*(j-1),1.132 if j<3 else 1.046,.265 if j<3 else .291)],[.011,.009,.008,.004],skin)
    m.tube([(.2,1.008,.257),(.169,1.044,.269),(.155,1.067,.257)],[.019,.013,.005],skin)
    m.ball((.223,1.075,.279),(.012,.009,.008),brass)
    # A folded account held against the thumb.
    t,a=np.mgrid[0:1:12j,0:1:8j]
    page=np.stack((-.179+.172*a+.028*t,.791+.224*t-.018*a,.396+.087*t+.015*np.sin(4*a)),-1)
    m.surface(page,'d9bf92',1,False)
    for j in range(3,10):
        m.tube(page[j,1:6 if j!=9 else 4]-[0,0,.0015],.0014,'623827',N=5)
    m.ball((0,1.126,.04),(.082,.026,.082),skin)
    m.face(1.235,.065,(239,62,529,.10),skin,hair,1.07)
    m.ball((0,1.239,-.008),(.086,.08,.056),hair)
    m.ball((0,1.303,.032),(.096,.065,.104),hair,N=22)
    for s in (-1,1):
        m.ball((s*.078,1.254,.096),(.014,.039,.029),hair)
        for j in range(7):
            m.tube([(s*.008,1.329,.118-j*.009),(s*.062,1.312+j*.004,.115-j*.012),(s*.088,1.261+j*.005,.067-j*.013),(s*.065,1.192,-.023)],[.014,.019,.014,.009],hair,.78+j*.095)
        m.tube([(0,1.186,.179),(s*.024,1.184,.175),(s*.048,1.178,.16),(s*.063,1.184,.157),(s*.067,1.195,.161),(s*.059,1.199,.166)],[.007,.011,.007,.004,.003,.001],hair,N=12)

@actor('Mortimer',(8.91,5.6,4.089),-2.31,976)
def alchemist(m):
    hair=(1414,249,18,173)
    velvet=(1412,737,30,74)
    trim=(1029,752,21,52)
    skin='bd815e'
    gold='e7ab4c'
    m.region="Legs"
    for s in (-1,1):
        m.ball((s*.141,.058,.004),(.064,.037,.082),'a36541')
        for j in range(7):
            m.ball((s*.141,.114+j*.018,0),(.049,.016,.051),'957051',N=10)
        m.tube([(s*.141,.06,0),(s*.14,.25,0)],.045,'977052')
        m.tube([(s*.14,.24,0),(s*.141,.3,0),(s*.15,.48,.015),(s*.125,.78,0)],[.059,.083,.086,.117],'783429',N=16)
        m.ball((s*.141,.029,.06),(.081,.026,.148),'60321e')
        m.ball((s*.141,.07,.111),(.081,.06,.105),'842332')
        for a in np.linspace(-1.5,1.5,13):
            m.ball((s*.141+.071*sin(a),.058+.074*cos(a),.067),(.017,.018,.02),'edc68d',N=8)
    m.region="Body"
    m.ball((0,.428,-.046),(.306,.047,.236),'2c1421')
    m.loft([(.388,.318,.24,-.047),(.491,.295,.212,-.039),(.785,.246,.175,-.018),(1.063,.179,.146,0),(1.181,.19,.167,0),(1.368,.218,.14,0),(1.45,.144,.127,.008),(1.475,.081,.078,.024)],velvet,.054,15,64,1.09)
    m.loft([(.379,.324,.245,-.047),(.43,.318,.239,-.045)],trim,.051,15,64,1.25)
    # Embroidered eight point stars around the coat.
    for j,(y,w,d,z) in enumerate([(.53,.291,.21,-.035),(.715,.26,.186,-.024),(.9,.22,.17,-.008),(1.205,.198,.166,0),(1.315,.216,.148,0)]):
        for a in np.arange(-pi+.14*(j%2),pi,.58):
            if abs(a)<.33:continue
            radius=m.rng.uniform(.018,.044)
            f=1+.054*(cos(15*a+2*y)+.45*sin(12*a-3*y))
            base=np.array([w*f*sin(a),y,z+d*f*cos(a)])
            star=[]
            for b in np.linspace(0,2*pi,17):
                r=radius*(.68+.32*cos(8*b))*1.22
                star.append(base+r*np.array([cos(a)*sin(b),cos(b),-sin(a)*sin(b)]))
            m.surface(np.stack((base+.03*(star-base),star)),gold,1.24,False)
    m.loft([(1.017,.19,.16,0),(1.068,.193,.162,0)],'57301e')
    m.tube([(-.03,1.024,.17),(.03,1.024,.17),(.03,1.075,.17),(-.03,1.075,.17),(-.03,1.024,.17)],.006,gold)
    for s in (-1,1):
        m.tube([(s*.116,.394,.19),(s*.105,.688,.18),(s*.075,1.018,.142),(s*.1,1.208,.152),(s*.15,1.391,.098)],.029,trim,1.36)
        wrist=(s*.168,1.55 if s<0 else 1.24,.305)
        elbow=np.array((s*.314,1.155,.177))
        m.tube([(s*.152,1.368,0),(s*.24,1.334,.034),elbow,elbow*.7+np.array(wrist)*.3,wrist],[.105,.098,.113,.123,.078],velvet,1.39,18)
        m.tube([elbow*.16+np.array(wrist)*.84,wrist],[.097,.087],trim,1.4,18)
        m.ball(wrist,(.066,.067,.068),'75705a')
        x,y,z=wrist
        m.ball((x*.81,y+.039,.343),(.047,.06,.032),skin)
        for j in range(4):
            h=y+.079-j*.018
            m.tube([(x*.92,h-.013,.35),(x*.71,h,.38),(x*.47,h-.004,.37),(x*.45,h-.012,.345)],[.013,.011,.009,.006],skin)
        m.tube([(x*.87,y+.02,.332),(x*.57,y+.05,.313),(x*.448,y+.063,.328)],[.019,.016,.009],skin)
    m.tube([(-.12,1.646,.356),(-.056,1.564,.348),(.033,1.478,.35)],[.01,.008,.004],'b9ddc9')
    m.ball((.041,1.456,.35),(.007,.012,.007),'78cf39')
    m.tube([(.058,1.224,.35),(.058,1.25,.35),(.05,1.375,.35),(.046,1.426,.35)],[.004,.021,.022,.023],'80a62a')
    m.tube([(.046,1.411,.35),(.046,1.433,.35)],.025,'cfdfcd')
    for s in (-1,1):
        m.tube([(.058+s*.019,1.26,.36),(.046+s*.02,1.43,.36)],.0025,'dff7ef',1.45)
    m.face(1.621,.06,(1308,205,1135,.39),skin,hair,1.12)
    m.ball((0,1.696,.021),(.106,.06,.105),hair,N=20)
    m.ball((0,1.55,-.037),(.135,.188,.104),hair,N=24)
    m.loft([(1.256,.014,.026,.17),(1.35,.078,.077,.148),(1.475,.11,.072,.113),(1.515,.087,.044,.107),(1.552,.045,.03,.083)],hair,.115,N=48)
    # Cascades with separate curls along the silhouette.
    for i,a in enumerate(np.linspace(-2.38,2.38,41)):
        t=np.linspace(0,1,29)
        r=.04+.135*np.sqrt(t)+.012*np.sin(18*t+i)
        y=1.727+.041*np.sin(5*t+i*.42)-t*m.rng.uniform(.28,.49)
        q=np.stack((r*np.sin(a)+.014*np.sin(t*21+i),y,.048-r*np.cos(a)+.014*np.cos(t*23+i)),-1)
        m.tube(q,.019*(1-t**3)+.001,hair,m.rng.uniform(.64,1.05),7)
    for i,a in enumerate(np.linspace(-1.45,1.45,17)):
        t=np.linspace(0,1,15)
        q=np.stack(((.094-.051*t)*sin(a)+.01*np.sin(i+19*t),1.529+.035*abs(sin(a))+.008*np.sin(i*3)-t*m.rng.uniform(.215,.32),.133+(.063-.02*t)*cos(a)+.013*np.sin(i+13*t)),-1)
        m.tube(q,.017*(1-t**3)*np.minimum(1,t*8)+.001,hair,m.rng.uniform(1.05,1.56),7)

@actor('Theobald',(-6.984,12.61,8.086),-pi/2)
def ghost(m):
    m.region="Sheet"
    # A single open sheet, free hem and bias-cut folds trailing behind the head.
    t,a=np.mgrid[0:1:76j,-pi:pi:129j]
    t=1-(1-t)**1.43
    r=np.interp(t,[0,.3,.67,.75,.9,.935,.958,.98,.994,1],[.363,.32,.231,.188,.113,.108,.103,.08,.046,.001])
    r=np.where(t>.932,.109*np.sqrt(np.maximum(.00002,1-((t-.932)/.068)**2)),r)
    wave=np.cos(13*a+.72*np.sin(7*t+2*a))+.49*np.cos(8*a+3*t)+.21*np.sin(21*a-2*t)
    f=1+(.004+.156*(1-t**4)*np.clip((.935-t)*10,0,1))*wave
    hem=.137*np.cos(4*a+.65)+.076*np.cos(9*a)+.027*np.sin(17*a)+.009*np.sin(41*a)
    x=r*f*np.sin(a)*(1+.095*np.exp(-((t-.72)/.051)**2))
    z=r*f*np.cos(a)-.225*(1-t)**2
    y=.397+1.593*t+hem*(1-t)**4
    q=np.stack((x,y,z),-1)
    def linen(q,s,t):
        return 6+548*s,1006-469*t
    cut=np.searchsorted(t[:,0],.817)
    m.surface(q[:cut+1],linen,.89-.179*wave[:cut+1])
    def head(q,s,t):
        return 6+548*s,6+499*(1.99-q[:,:,1])/.285
    m.surface(q[cut:],head,.88-.095*wave[cut:]*np.clip((.94-t[cut:])*12,0,1))
    m.tube(q[0],.003,'e5d6b8',N=6)
    for j in range(0,128,3):
        p=q[0,j]
        m.tube([p,p+[.003,-.009,0],p+[0,-m.rng.uniform(.012,.029),.002]],[.0014,.001,.0002],'dfcbaa',N=4)

@actor('Alien',(8,-3.2,2.55),pi)
def pilot(m):
    suit='343342'
    metal='aba5aa'
    cyan='22eafa'
    green='819741'
    black='191824'
    m.boots(.189,.489,'302d38')
    for s in (-1,1):
        m.tube([(s*.189,.105,.489),(s*.189,.339,.461),(s*.197,.545,.424),(s*.181,.62,.365),(s*.108,.631,.027)],[.049,.069,.073,.085,.092],suit,1.29,18)
        m.tube([(s*.189,.117,.489),(s*.189,.292,.467)],[.061,.072],black,1.41,18)
        m.tube([(s*.248,.297,.46),(s*.261,.546,.424),(s*.247,.623,.366),(s*.191,.64,.027)],.015,metal)
    m.ball((0,.599,0),(.159,.06,.122),suit)
    m.loft([(.548,.138,.101,.006),(.606,.167,.125,.01),(.743,.128,.102,0),(.82,.124,.091,0),(1.029,.184,.128,0),(1.113,.202,.104,0),(1.174,.079,.077,0)],suit,N=36,gain=1.4)
    m.loft([(.724,.143,.115,0),(.771,.138,.109,0)],black,N=32)
    m.ball((0,.749,.115),(.05,.024,.008),metal)
    m.loft([(1.126,.077,.077,0),(1.271,.046,.054,.03),(1.367,.081,.072,.036)],green)
    m.ball((0,1.202,.013),(.084,.019,.084),black)
    for h,col in [(1.153,black),(1.204,cyan),(1.214,black)]:
        m.loft([(h,.084,.085,.013),(h+(.051 if h<1.2 else .01),.084,.085,.013)],col)
    for j in range(3):
        y=.925+j*.061
        z=.118+.006*j
        m.tube([(-.046,y,z),(.046,y,z)],.024,black,N=8)
        m.tube([(-.029,y,z+.023),(.029,y,z+.023)],.007,cyan,1.7,N=8)
    for s in (-1,1):
        m.tube([(s*.114,.772,.049),(s*.124,.918,.071),(s*.152,1.029,.06),(s*.194,1.101,.027),(s*.082,1.146,.025)],[.013,.018,.029,.045,.02],metal,N=14)
        elbow=np.array((s*.322,.911,.037))
        wrist=np.array((s*.352,.937 if s<0 else 1.09,.264))
        m.tube([(s*.172,1.084,0),(s*.228,1.061,0),elbow,elbow*.63+wrist*.37,wrist],[.062,.07,.061,.058,.037],suit,1.32,16)
        m.ball((s*.211,1.1,0),(.071,.052,.072),metal)
        m.tube([elbow*.21+wrist*.79,wrist],[.048,.043],black)
        m.tube([elbow*.07+wrist*.93,elbow*.045+wrist*.955],.046,cyan)
        x,y,z=wrist
        m.ball((x,y+.006,z+.035),(.049,.026,.067),green)
        for j in range(4):
            u=x+s*(j-1.5)*.021
            h=y+.015-.008*abs(j-1)
            end=h-(.108 if s<0 else .058)+.011*abs(j-1)
            m.tube([(u,h,z+.061),(u,h+.011,z+.102),(u+s*(j-1)*.008,h-.013,z+.148),(u+s*(j-1)*.017,end,z+.174),(u+s*(j-1)*.018,end-.004,z+.176)],[.012,.011,.009,.007,.002],green)
        m.tube([(x,y,z+.033),(x-s*.059,y-.01,z+.062),(x-s*.078,y-.03,z+.108),(x-s*.08,y-.031,z+.114)],[.017,.014,.009,.001],green)
    m.region="Fixed"
    # Inclined instrument display on the right arm.
    m.tube([(.36,.86,.19),(.396,.903,.256),(.425,.941,.314),(.395,1.02,.443)],.018,metal)
    m.ball((.36,.86,.187),(.037,.037,.04),metal)
    m.ball((.395,1.008,.443),(.042,.023,.04),black)
    for r,h,col in [(1,0,black),(.91,.004,'135565')]:
        t,a=np.mgrid[-1:1:3j,-1:1:3j]
        m.surface(np.stack((.39+.135*a*r,1.015+.044*t*r+h,.451+.09*t*r),-1),col,1.1,False)
    for r in (.034,.052):
        m.tube([(.398+r*sin(a),1.027+.48*r*cos(a),.451+r*cos(a)) for a in np.linspace(0,2*pi,25)],.002,cyan,N=6)
    m.region="Head"
    # Broad cranium tapering to a small pointed jaw, hooded almond eyes.
    rows=np.array([(1.273,.014,.018,.123),(1.293,.051,.056,.092),(1.345,.075,.082,.074),(1.397,.103,.106,.057),(1.434,.113,.121,.043),(1.488,.13,.143,.019),(1.534,.136,.154,.006),(1.581,.129,.143,0),(1.626,.097,.119,-.006),(1.659,.048,.061,-.01),(1.666,.002,.003,-.012)])
    y=np.linspace(1.273,1.666,52)[:,None]
    a=np.linspace(-pi,pi,73)[None,:]
    w,d,b=[np.interp(y,rows[:,0],col) for col in rows.T[1:]]
    x=w*np.sin(a)
    z=b+d*np.cos(a)
    def bump(u,v,r,h):
        return np.maximum(0,np.cos(a))*np.exp(-((abs(x)-u)/r)**2-((y-v)/h)**2)
    z+=.018*bump(.056,1.439,.042,.027)+.021*bump(.055,1.481,.05,.024)+.021*bump(0,1.38,.016,.027)
    q=np.stack((x,y+0*a,z),-1)
    m.surface(q,(6,6,548,1012),1.14)
    for s in (-1,1):
        t,a=np.mgrid[0:1:16j,-pi:pi:25j]
        f=(1-t)**.74
        q=np.stack((s*(.089+.117*t),1.412+.069*t**1.8+.052*f*np.cos(a),.03-.047*t+.024*f*np.sin(a)),-1)
        m.surface(q,green)
        m.tube([(s*.102,1.4,.052),(s*.143,1.424,.031),(s*.196,1.473,-.007)],[.016,.01,.001],'50612b')
        m.tube([(s*.103,1.439,.056),(s*.154,1.448,.028),(s*.204,1.481,-.015)],[.008,.007,.001],'a1b951')

def brutus(m):
    # A resting mastiff in the passage, with tan markings and a studded collar.
    dark,tan,mask='503225','ae7341','281d1b'
    m.region='Dog'
    m.ball((-.06,.222,0),(.408,.21,.203),dark,N=24)
    m.ball((.187,.252,.04),(.188,.234,.186),tan,N=18)
    for side in (-1,1):
        m.ball((-.27,.146,.119*side),(.181,.133,.107),dark)
        m.tube([(.16,.196,.137*side),(.24,.081,.156*side),(.445,.065,.16*side)],[.081,.059,.044],tan)
        for i in (-1,0,1):
            m.ball((.47,.051,.157*side+i*.038),(.066,.046,.023),tan)
            m.ball((.526,.038,.157*side+i*.038),(.014,.019,.012),mask)
    m.tube([(-.35,.24,0),(-.49,.129,.11),(-.54,.057,.27),(-.42,.054,.36),(-.32,.052,.35)],[.06,.05,.043,.033,.016],dark)
    m.region='DogHead'
    m.ball((.245,.399,.084),(.174,.157,.157),dark,N=24)
    m.ball((.243,.354,.217),(.103,.087,.111),mask)
    m.ball((.243,.385,.31),(.063,.043,.033),'171414')
    m.ball((.241,.293,.225),(.08,.034,.057),mask)
    for s in (-1,1):
        x=.243+s*.079
        m.ball((x,.453,.211),(.047,.022,.024),tan)
        m.ball((x,.422,.224),(.022,.021,.015),'201612')
        m.ball((x+.005,.428,.236),(.006,.006,.005),'ffedcc')
        m.tube([(.245+s*.105,.493,.065),(.245+s*.167,.446,.113),(.245+s*.177,.322,.127)],[.061,.069,.021],mask)
    m.tube([(.204,.323,.042),(.214,.358,.053)],.168,'752b22',N=24)
    for i in range(12):
        m.ball((.212+.168*cos(i*pi/6),.335,.051+.168*sin(i*pi/6)),(.014,.014,.014),'c59a52')
