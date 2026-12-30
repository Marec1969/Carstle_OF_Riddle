"""Rigged companions. Local +Z faces forward. Dimensions in metres at Finn's scale.
The shared vertex format stores a joint index and packed RGB in the UV channels.
"""
from math import sin,cos,tau,pi,exp
from random import Random
import numpy as np

def companions(batches,lina=False):
    for role in ((1,) if lina else (0,1,2)):
        emma=int(role==1)
        oskar=role==2
        out=batches[28 if oskar else 13+emma]
        rng=Random(43+emma)
        skin=0xd49372 if not emma else 0xe6a681
        leather,edge,brass=0x56352a,0x96633f,0xe5b761
        wool=0x963c2b if emma else 0x455b61
        hood=0xc37b28 if emma else 0x563931
        trim=0xe6ac51 if emma else 0x9c6e4a
        hair=0x46291e if emma else 0x533425

        if oskar:
            hair,hood,wool,trim=0x39251a,0x293f36,0x52613b,0xb19862
        if lina:
            skin,hair,hood,trim,wool=0xe6a684,0x874325,0x356365,0xb7b892,0x33515b
        def mesh(joint,color,rows,kind=1,closed=True):
            # Average longitudinal and circumferential slopes across each ring.
            p=np.array(rows,dtype=float)
            n=np.cross(np.roll(p,-1,1)-np.roll(p,1,1),np.gradient(p,axis=0))
            if not closed:
                n=np.cross(np.gradient(p,axis=1),np.gradient(p,axis=0))
            n/=np.maximum(np.linalg.norm(n,axis=2,keepdims=True),1e-12)
            v=np.empty((*p.shape[:2],9),dtype='<f4')
            v[:,:,:3]=p
            v[:,:,3:5]=joint,color
            v[:,:,5:8]=n
            v[:,:,8]=kind
            q=np.roll(v,-1,1)
            if not closed:v,q=v[:,:-1],q[:,:-1]
            out.extend(np.stack([v[:-1],q[:-1],q[1:],v[:-1],q[1:],v[1:]],2).tobytes())

        def profile(j,c,levels,n=16,fold=0,kind=1):
            rows=[]
            for y,rx,rz,*offset in levels:
                x,z=(offset or (0,0))
                row=[]
                for i in range(n):
                    a=tau*i/n
                    f=1+fold*(sin(9*a+2*y)+.45*sin(5*a-3*y))
                    row.append((x+rx*f*sin(a),y,z+rz*f*cos(a)))
                rows.append(row)
            mesh(j,c,rows,kind)

        def oval(j,c,x,y,z,w,h,d,n=10,k=6,kind=1):
            levels=[]
            for i in range(k+1):
                a=(i/k-.5)*(pi-.002)
                levels.append((y+h*sin(a),w*cos(a),d*cos(a),x,z))
            profile(j,c,levels,n,kind=kind)

        def cord(j,c,a,b,r,end=None,n=7):
            a,b=np.array(a),np.array(b)
            axis=b-a
            axis=axis/np.linalg.norm(axis)
            u=np.cross(axis,[1,0,0] if abs(axis[0])<.9 else [0,0,1])
            u/=np.linalg.norm(u)
            v=np.cross(axis,u)
            ring=np.array([cos(tau*i/n)*u+sin(tau*i/n)*v for i in range(n)])
            mesh(j,c,[a+r*ring,b+(end if end is not None else r)*ring])

        # Torso, pleated skirt/tunic, neck, leather belt and pouch.
        hem=-.735 if emma else -.225
        profile(0,wool,[(hem,.328 if emma else .213,.29 if emma else .166),
                 (-.175,.246 if emma else .213,.217 if emma else .165),(-.09,.202,.152),(-.04,.187,.142),(.09,.145,.111),
                 (.17,.155,.109),(.26,.177,.118),(.32,.182,.119)],48,.026)
        profile(0,trim,[(hem,.332 if emma else .216,.294 if emma else .17),
                 (hem+.016,.329 if emma else .208,.292 if emma else .168)],36,.039)
        # Short neck blends into the jaw. Linen folds down over the tunic.
        profile(0,skin,[(.378,.105,.093),(.422,.088,.085),(.46,.058,.056),(.489,.048,.045),
                        (.523,.041,.039,0,.002),(.568,.04,.04,0,.006)],32)
        linen=0xefd9af if emma else 0xcbb798
        # Continuous neckline: wool and facing meet along a shared curved seam.
        rows=[]
        for t in (0,.25,.5,.75,1,1.08,1.17,1.29):
            row=[]
            for a in np.linspace(0,tau,48,endpoint=False):
                c=cos(a)
                f=1+.026*(sin(9*a+.64)+.45*sin(5*a-.96))
                dip=max(0,c)**3
                if t<=1:
                    y=.32+.129*t-.059*dip*t
                    x=(.182*f*(1-t*t)+.104*t*t)*sin(a)
                    z=(.119*f*(1-t)+(.078+.033*dip)*t+.005*sin(pi*t))*c
                else:
                    u=(t-1)/.29
                    y=.449-.059*dip+(.017+.037*dip)*u
                    x=(.104-.052*u)*sin(a)
                    z=(.078+.033*dip-(.026+.023*dip)*u+.006*sin(pi*u))*c
                row.append((x,y,z))
            rows.append(row)
        mesh(0,wool,rows[:5])
        mesh(0,linen,rows[4:])
        profile(0,leather,[(.048,.165,.135),(.106,.154,.126)],24)
        for y in (.05,.104):
            profile(0,edge,[(y,.166,.136),(y+.004,.166,.136)],24)
        for s in (-1,1):
            cord(0,brass,(s*.033,.051,.137),(s*.033,.103,.137),.005)
            cord(0,brass,(-.033,.077+s*.026,.137),(.033,.077+s*.026,.137),.005)
        hip=.16 if emma else -.16
        oval(0,leather,hip,-.045,.106,.089,.1,.049,14)
        oval(0,edge,hip,-.007,.128,.088,.058,.041,14)
        oval(0,brass,hip,-.036,.165,.012,.012,.006)
        cord(0,leather,(hip,.094,.1),(hip,-.032,.165),.017)
        if emma:
            # Thin satchel strap curved along the front of the tunic.
            rows=[]
            for x,y,z in [(.159,.014,.112),(.13,.062,.098),(.095,.105,.109),
                          (.054,.156,.111),(0,.224,.122),(-.05,.289,.121),
                          (-.084,.336,.111),(-.097,.352,.102),(-.124,.397,.061)]:
                rows.append([(x+.012*cos(a),y+.009*cos(a),z+.003*sin(a))
                             for a in np.linspace(0,tau,12,endpoint=False)])
            mesh(0,leather,rows)
        for i in range(5):
            oval(0,brass,0,.183+i*.036,.113+.008*sin(i*.49),.004,.004,.004,8,4)
        # A soft shoulder mantle. The lower edge follows the sleeves and back.
        def mantle(t):
            row=[]
            gap=.19+.26*t+.52*t**4
            for a in np.linspace(gap,tau-gap,72):
                c=cos(a)
                front,back=max(0,c),max(0,-c)
                bottom=.362-.02*front**4-.184*back**1.5
                y=bottom+(.469-bottom)*t
                width=np.interp(y,[.17,.29,.34,.39,.414,.437,.46,.478],
                                  [.19,.249,.26,.26,.249,.219,.14,.074])
                depth=np.interp(y,[.17,.26,.325,.39,.435,.478],
                                  [.128,.14,.141,.119,.095,.073])
                depth+=.034*sin(a)**4*max(0,1-abs(y-.38)/.08)
                f=1+(.011+.024*back)*(1-t)*sin(11*a+2*t+.45*sin(5*a))
                # Roll the front edge outward and leave the throat exposed.
                y-=.012*front*t
                row.append((width*sin(a)*f,y,depth*c*f+.005*front*sin(t*pi)))
            return row
        panels=[mantle(t) for t in np.linspace(0,1,24)]
        mesh(0,hood,panels,closed=False)
        edgeRow=panels[0]
        mesh(0,trim,[[(x*.976,y+.002,z*.976) for x,y,z in edgeRow],
                     [(x*1.005,y-.002,z*1.005) for x,y,z in edgeRow],
                     [(x*1.009,y,z*1.009) for x,y,z in mantle(.035)]],closed=False)
        for k in (0,-1):
            for a,b in zip(panels,panels[1:]):
                cord(0,trim,a[k],b[k],.0025,n=8)
        x,y,z=panels[7][0]
        oval(0,brass,x,y,z,.014,.014,.005,16)
        oval(0,leather,x,y,z+.004,.01,.01,.004,14)
        oval(0,brass,x,y,z+.008,.004,.004,.002)

        if oskar:
            from oskar import head
            head(mesh,oval)
        elif emma:
            from faces import heroine
            heroine(lina,mesh,oval,cord,skin,hair,hood,trim,brass)
        else:
            # Skull, jaw, cheeks, brow, eye sockets and nose. Texture coordinates for
            # the central features are projected in head space, never in view space.
            from scipy.interpolate import PchipInterpolator
            sections=np.array([[-116,.2,.2,55],[-113,22,30,31],[-102,40,52,21],
                [-87,54,67,12],[-68,63,79,6],[-46,71,87,-2],[-22,78,91,-4],
                [0,78,91,-6],[18,80,96,-6],[47,81,96,-8],[74,74,84,-10],
                [102,51,60,-10],[121,.2,.2,-8]])
            section=PchipInterpolator(sections[:,0],sections[:,1:],axis=0)
            rows=[]
            for y in np.unique(np.r_[sections[:,0],np.arange(-108,52,3),np.arange(-50,-32,1.25)]):
                width,depth,offset=section(y)
                row=[]
                for a in np.linspace(-pi,pi,112,endpoint=False):
                    x=width*sin(a)
                    z=offset+depth*cos(a)
                    if cos(a)>0:
                        def bump(u,v,w,h):
                            return exp(-((abs(x)-u)/w)**2-((y-v)/h)**2)
                        relief=6*bump(31,14,24,10)-5*bump(30,0,19,10)+3*bump(31,0,12,5)
                        relief+=6*bump(41,-25,19,21)
                        # Bridge, rounded tip, wings and a recessed nasal base.
                        relief+=13*bump(0,-21,10,27)+14*bump(0,-36,12,10)
                        relief+=7*bump(12,-41,7,7)-1.4*bump(8,-45,4,2)
                        relief+=4*bump(0,-63,27,17)+3*bump(6,-64,14,3)+4*bump(0,-72,17,4)
                        relief+=5*bump(0,-95,20,11)
                        z+=relief*min(1,cos(a)*3)
                    row.append((x*.001,y*.001,z*.001))
                rows.append(row)
            mesh(1,skin,rows,2)
            for s in (-1,1):
                oval(1,skin,s*.079,-.027,-.004,.016,.031,.017)
                oval(1,0xad624b,s*.088,-.027,.004,.007,.018,.009)
            # Hair cap, layered locks and silhouette.
            oval(1,hair,0,.047,-.029,.095,.101,.099,20,10)
            for i in range(22):
                a=tau*i/22
                y=.016+.064*cos(a)
                c=rng.choice([hair,0x633f2c,0x48291f,0x714832])
                x,z=.079*sin(a),.089*cos(a)-.013
                oval(1,c,x,y,z,.023,.049,.024,8,5)
                cord(1,c,(x,y,z),(x-.014,y-.062+rng.uniform(-.012,.013),z+.003),.021,.002)
            for i in range(1,12):
                x=(i-6)*.011
                cord(1,hair,(x-.009,.094,.053),(x+.009,.032+.009*sin(i*.7),.092-6*x*x),.019,.003)
        for side,s in enumerate((-1,1)):
            j=2+side*6
            # Upper arm, forearm, then palm and individually articulated-looking digits.
            profile(j,wool,[(-.33,.047,.046),(-.29,.061,.061),(-.26,.056,.057),
                   (-.218,.057,.055),(-.1,.055,.054),(-.052,.051,.05),(-.022,.046,.045),(0,.038,.036),(.016,.017,.017),(.021,.002,.002)],16,.03)
            profile(j+1,wool,[(-.266,.039,.037),(-.2,.047,.048),(-.14,.059,.055),
                   (-.068,.055,.053),(-.04,.055,.052),(0,.057,.057),(.032,.024,.024)],14,.04)
            profile(j+1,leather,[(-.275,.043,.045),(-.232,.046,.048),(-.182,.056,.054)])
            for y,r in [(-.275,.046),(-.19,.057)]:
                profile(j+1,edge,[(y,r,r),(y+.009,r,r)])
            from hands import hand
            hand(mesh,j+2,skin)
            if not lina and role==0 and side==0:
                actor_batch=out
                out=batches[16]
                hand(mesh,0,skin,glove=True)
                out=actor_batch
            if not emma:profile(j+3,0x47362d,[(-.427,.053,.054),(-.386,.071,.072),(-.34,.068,.067),
                (-.305,.08,.081),(-.13,.081,.088),(0,.078,.081),(.055,.058,.058)],16,.048)
            if not emma:profile(j+4,0x46342b,[(-.39,.049,.05),(-.31,.062,.059),(-.28,.053,.051),
                (-.145,.077,.068),(-.075,.071,.066),(-.036,.061,.062),(.017,.068,.067)],16,.038)
            profile(j+4,leather,[(-.425,.058,.069),(-.39,.066,.071),(-.33,.059,.063),
                (-.234,.069,.072),(-.2,.076,.079)])
            profile(j+4,edge,[(-.234,.073,.076),(-.21,.078,.081)])
            for y in (-.11,-.081):
                profile(j+5,0x34251f if y<-.1 else leather,
                    [(y,.066,.128,0,.051),(y+.023,.069,.134,0,.051),
                     (y+.029,.063,.127,0,.051)],16)
            oval(j+5,leather,0,-.052,.05,.067,.053,.134,16)
            oval(j+5,leather,0,-.012,.01,.062,.071,.088,12)
            for k in range(3):
                cord(j+5,edge,(-.041,-.006-.012*k,.072+.019*k),(.041,-.006-.012*k,.072+.019*k),.005)


if __name__=="__main__":
    # Standalone character for the dungeon. Keep her out of the exterior APK.
    from pathlib import Path
    from collections import defaultdict
    model=defaultdict(bytearray)
    companions(model,lina=True)
    data=np.frombuffer(model[14],dtype='<f4').reshape(-1,9)
    # The skirt completely covers both upper legs, joints 5 and 11.
    assert np.isfinite(data).all() and set(data[:,3])==set(range(14))-{5,11}
    target=Path(__file__).parent/'Figuren'/'Lina.npz'
    np.savez_compressed(target,vertices=data)
    print(target,len(data)//3,'triangles')
