"""R2-1. Upper floor wardrobe in the native scene, local height above floor."""
from math import sin,cos,pi,tau,sqrt
from food import forms
from finishes import WALNUT,LINEN,STRAW,OLIVE

def dressing(room,box,tube,q):
    rod,profile,oval=forms(tube,q)
    oak,ivory,brass,ruby,iron,olive=WALNUT,LINEN,STRAW,20,10,OLIVE
    def point(item):
        return room['left']-item['x'],9.8-item['y']
    def bead(x,y,z,r=.009,t=1.76):
        profile(brass,x,z,[(y-r,.001),(y,r),(y+r,.001)],t,7)
    def turned(x,z,h,r):
        profile(oak,x,z,[(a*h,b*r) for a,b in [(0,1.32),(.043,1.28),(.062,.86),(.093,1.09),(.137,.81),(.236,.92),(.42,.73),(.693,.83),(.78,1.08),(.81,.8),(.893,1.07),(.957,1.04),(1,.42)]],1.12,12)
        for a in (.06,.78,.9):rod(brass,(x,a*h,z),(x,a*h+.014,z),r*1.126,1.43,12)

    def garment(x,z,front,k,dress):
        mat,t,trim,edge=[(ruby,.77,brass,1.78),(olive,.84,ivory,1.62),(ivory,1.23,ruby,.61),(oak,.99,brass,1.81),
                         (iron,2.52,brass,1.74),(ruby,.58,ivory,1.29),(olive,.72,brass,1.48)][k]
        # Curved hook and triangular wooden hanger, visible through the neckline.
        for j in range(13):
            def hook(i):
                a=-.42+i*.32
                return x,1.995+.058*sin(a),z+.058*cos(a)
            tube(iron,hook(j),hook(j+1),.008,.008,3.54,6)
        rod(iron,hook(13),(x,1.866,z),.009,3.6)
        for s in (-1,1):
            rod(oak,(x,1.884,z),(x+s*.231,1.787,z),.019,1.15)
        rod(oak,(x-.221,1.787,z),(x+.221,1.787,z),.012,.97)
        # Each section describes width, depth and the amplitude of the folds.
        hem=(.186,.23,.162,.26)[k] if dress else 1.048
        skirt=[(hem,.35,.148,.033),(hem+.036,.347,.147,.031),(hem+.07,.344,.147,.031),
               (.62,.276,.119,.022),(1.046,.213,.093,.017),(1.28,.157,.081,.006)] if dress else [
               (hem,.253,.107,.016),(hem+.03,.249,.107,.014),(hem+.054,.248,.104,.012),(1.26,.184,.086,.005)]
        rows=skirt+[(1.317,.164,.083,.005),(1.36,.157,.077,.004),(1.534,.18,.084,.005),
                    (1.72,.224,.098,.006),(1.794,.23,.089,.004),(1.837,.137,.069,.004),(1.865,.072,.054,.003)]
        def cloth(i,row):
            a=tau*i/48
            h,r,d,p=row
            pleat=cos(10*a+.47*h+k)*p
            return x+(r+pleat*.36)*sin(a),h+.009*sin(5*a+k)*p/.033,z+front*(d+pleat)*cos(a)
        for j,(lo,hi) in enumerate(zip(rows,rows[1:])):
            for i in range(48):
                band=j in (1,len(skirt)) or (j==len(rows)-2 and k%2)
                light=.86+.18*cos((i+.5)*tau*10/48+k)+.083*sin(i*tau/48)
                q(trim if band else mat,cloth(i,lo),cloth(i+1,lo),cloth(i+1,hi),cloth(i,hi),.031,.066,(edge if band else t)*light)
        # Contrasting front panel on the court gowns, stitched to follow each fold.
        if k in (0,3):
            for j in range(len(skirt)-1):
                for i in range(-4,4):
                    def panel(step,row):
                        a,b,c=cloth(step,skirt[row])
                        return a,b,c+front*.004
                    q(ivory if k==0 else ruby,panel(i,j),panel(i+1,j),panel(i+1,j+1),panel(i,j+1),.027,.073,
                      (.97 if k==0 else .63)+.104*cos(i*1.35))
                for i in (-4,4):rod(brass,panel(i,j),panel(i,j+1),.006,1.58,6)
        for side in (-1,1):
            # Two-piece sleeves gathered into contrasting cuffs.
            arm=[(1.803,.18,.056),(1.729,.227,.087 if k%2 else .072),
                 (1.586,.256,.068),(1.457,.271,.054),(1.26,.29,.09 if k==2 else .068 if dress else .048),
                 (1.213,.29,.071 if k in (0,2) else .043),(1.117 if k==2 else 1.172,.293,.103 if k==2 else .051)]
            for j,(a,b) in enumerate(zip(arm,arm[1:])):
                def sleeve(i,row):
                    h,u,r=row;ang=tau*i/16
                    return x+side*(u+r*sin(ang)),h,z+front*(.013+.91*r*cos(ang))
                for i in range(16):
                    border=j==5 or (j==1 and k in (1,4,6))
                    q(trim if border else mat,sleeve(i,a),sleeve(i+1,a),sleeve(i+1,b),sleeve(i,b),.03,.044,(edge if border else t)*(.87+.16*cos(tau*i/16)))
            def seam(a,b,r=.008):
                rod(trim,(x+side*a[0],a[1],z+front*a[2]),(x+side*b[0],b[1],z+front*b[2]),r,edge,7)
            if k in (2,4,6):
                seam((.136,1.828,.067),(.104,1.724,.094),.014)
                seam((.104,1.724,.094),(0,1.724,.105),.015)
                for n in range(4):bead(x+side*(.015+.025*n),1.694,z+front*.108,.008)
            else:seam((.107,1.833,.066),(.013,1.635+.044*(k%3),.106),.013)
            seam((.012,1.64,.106),(.011,1.375,.084),.006)
            if dress:
                for j in range(4):
                    seam((.036,1.384+j*.054,.092),(-.036,1.437+j*.054,.093),.004)
                for j in range(5):
                    a=side*(j+.45)*.269
                    bead(x+.336*sin(a),hem+.111,z+front*(.153*cos(a)+.018),.009)
            else:
                # A pair of hose suspended from the same hanger behind each doublet.
                u=x+side*.108
                profile(iron if k!=5 else oak,u,z-front*.026,[(.299,.052),(.352,.056),(.621,.079),(.802,.069),(1.052,.101),(1.23,.092)],2.06 if k!=5 else .77,14,.68)
                rod(trim,(u,.313,z-front*.026),(u,.34,z-front*.026),.057,edge*.84)
        if k in (1,4,6):
            for a in range(-6,7):
                b=a*.203
                h=hem+.102
                u=x+(.338 if dress else .222)*sin(b)
                v=z+front*((.146 if dress else .102)*cos(b)+.032)
                for side in (-1,1):
                    rod(brass,(u,h-.024,v),(u+side*.015,h,v),.003,1.77,5)
                    rod(brass,(u,h+.024,v),(u+side*.015,h,v),.003,1.77,5)
        if not dress:
            for j in range(6):bead(x,1.405+.045*j,z+front*(.093+j*.003),.011)
        box(brass,x,1.34,z+front*.093,.063,.045,.014,1.82)
        box(iron,x,1.34,z+front*.103,.036,.023,.009,1.43)

    rail1,rail2,mirror,*seats=room['furniture']
    for rail,front in [(rail1,-1),(rail2,1)]:
        x,z=point(rail);w=rail['w'];n=rail['slots']
        for s in (-1,1):
            u=x+s*(w/2-.055)
            box(oak,u,.05,z,.11,.099,.55,.88)
            turned(u,z,2.084,.044)
            bead(u,2.103,z,.049)
            for sign in (-1,1):
                rod(oak,(u,.087,z+sign*.224),(u,.321,z),.024,1.02)
        rod(oak,(x-w/2,1.991,z),(x+w/2,1.991,z),.034,1.36,16)
        for j in range(n):
            garment(x-(j-(n-1)/2)*(w-.16)/n,z,front,j+(4 if front>0 else 0),front<0)

    x,z=point(mirror)
    for s in (-1,1):
        u=z+s*.529
        box(oak,x,.053,u,.394,.103,.112,1.05)
        turned(x,u,1.686,.048)
        rod(brass,(x,1.11,u),(x,1.11,z+s*.425),.038,1.76)
        bead(x,1.722,u,.053)
    box(oak,x,.179,z,.071,.103,1.066,.85)
    # Tall burnished oval, beaded trim and a carved crest.
    def edge(i,r,d):
        a=tau*i/80
        return x+d,1.147+.925*r*sin(a),z+.447*r*cos(a)
    for i in range(80):
        for r,R,a,b,m,t in [(1.112,1.112,-.053,.03,oak,.88),(1.112,1.063,.03,.067,oak,1.21),
                             (1.063,1.031,.067,.071,brass,1.83),(1.031,.952,.071,.046,oak,.94),(.952,.925,.046,.054,brass,1.57)]:
            q(m,edge(i,r,a),edge(i+1,r,a),edge(i+1,R,b),edge(i,R,b),.041,.039,t)
        if i%2==0:bead(*edge(i,.991,.069),.011,1.68)
    for i in range(96):
        def glass(j,s):
            a=j/48-1
            return x+.039,1.147+a*.864,z+s*.419*sqrt(max(0,1-a*a))
        q(iron,glass(i,-1),glass(i,1),glass(i+1,1),glass(i+1,-1),.47,.026,4.35+.026*i+.78*cos(i*.109))
    for j in range(-2,3):
        oval(brass,x+.038,2.177-.017*abs(j),z+j*.046,.025,.089-.022*abs(j),1.68,.78)
    for seat in seats:
        x,z=point(seat)
        for i in range(4):
            a=(i+.5)*pi/2
            turned(x+.193*sin(a),z+.193*cos(a),.381,.034)
        profile(oak,x,z,[(.295,.193),(.318,.232),(.372,.25),(.396,.236)],1.08,32)
        profile(brass,x,z,[(.32,.236),(.332,.237)],1.65,32)
        # Rounded velvet edge with vertical gathers, soft button depressions.
        def rim(i,h,r):
            a=i*tau/64;w=r+.003*cos(24*a)
            return x+w*cos(a),h,z+w*sin(a)
        rows=[(.36,.231),(.384,.255),(.427,.268),(.489,.255),(.514,.228)]
        for i in range(64):
            for j,(lo,hi) in enumerate(zip(rows,rows[1:])):
                q(ruby,rim(i,*lo),rim(i+1,*lo),rim(i+1,*hi),rim(i,*hi),.03,.04,(.59+.117*j)*(.91+.103*cos(24*i*tau/64)))
            tube(brass,rim(i,.391,.261),rim(i+1,.391,.261),.006,.006,1.68,6)
            if i%4==0:bead(*rim(i,.355,.248),.008)
        buttons=[(0,0)]+[(.132*cos(i*tau/6),.132*sin(i*tau/6)) for i in range(6)]
        def tuft(i,j):
            a=i*tau/48;r=j/14
            u=.228*r*cos(a);v=.228*r*sin(a)
            dd=min((u-b)**2+(v-c)**2 for b,c in buttons)
            fall=max(0,1-dd/.0036)**3
            return (x+u,.514+.043*(1-r*r)-fall*.026,z+v),fall
        for i in range(48):
            for j in range(14):
                a,f=tuft(i,j);b,g=tuft(i+1,j+1)
                q(ruby,a,tuft(i,j+1)[0],b,tuft(i+1,j)[0],.017,.017,1.16-.38*(f+g)-.13*(j/14)**3)
        for u,v in buttons:bead(x+u,.534-.043*(u*u+v*v)/.228**2,z+v,.011,1.49)
