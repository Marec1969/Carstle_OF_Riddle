"""R7, open to the courtyard. Dimensions in metres, local +Z towards rear wall."""
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,tau,pi
from random import Random
from food import forms
from north_rooms import shell

def stable(room,box,tube,q,part):
    rng=Random(1707)
    rand=rng.uniform
    rod,profile,oval=forms(tube,q)
    coat,white,oak,fibre,green,water,iron=1,3,4,5,7,9,10
    pen,trough,hay,straw=shell(room,box,rand)
    def strand(m,points,r,t,n=6):
        for i,(a,b) in enumerate(zip(points,points[1:])):
            tube(m,a,b,r*(1-i/len(points)),r*(1-(i+1)/len(points)),t,n)
    # Continuous sections along the spine and down the bridge of the nose.
    def loft(m,rows,t,n=20):
        def p(row,i):
            x,y,z,w,h,d=row
            a=i*tau/n
            return x+sin(a)*w,y+cos(a)*h,z+cos(a)*d
        for a,b in zip(rows,rows[1:]):
            for i in range(n):
                shade=t*(.85+.22*cos(tau*(i+.5)/n))
                q(m,p(a,i),p(a,i+1),p(b,i+1),p(b,i),.1,.14,shade)
    def horse(x,k):
        m=coat
        tone=(1.34,.72)[k]
        z=8.38+.06*k
        with part('horseBody'+str(k),(z,1.2,-x)):
            loft(m,[(x,y,z+a,w,h,0) for a,y,w,h in [
                (.89,1.21,.015,.025),(.82,1.21,.225,.267),(.66,1.24,.329,.352),
                (.42,1.23,.351,.362),(.21,1.19,.326,.361),(-.08,1.175,.354,.402),
                (-.38,1.21,.351,.416),(-.56,1.243,.308,.389),(-.71,1.233,.25,.32),
                (-.813,1.221,.129,.19),(-.847,1.22,.002,.003)]],tone,26)
            for side in (-1,1):
                for back in (False,True):
                    u=x+side*.193
                    v=z+(.595 if back else -.566)+side*.054
                    leg=[(1.37,0,.151),(1.15,0,.155),(.952,-.092,.119),(.797,-.056,.085),(.605,.094,.069),(.506,.095,.052),(.285,.053,.041),(.209,.039,.057),(.111,-.024,.048)] if back else [(1.37,0,.132),(1.107,0,.134),(.904,.034,.085),(.701,.027,.059),(.559,-.01,.066),(.473,-.007,.048),(.238,.004,.039),(.181,0,.052),(.105,-.051,.045)]
                    loft(m,[(u,h,v+d,w,0,w*1.12) for h,d,w in leg],tone,12)
                    if (side==1)==back:rod(white,(u,.096,v-.041),(u,.239,v+.009),.051,1.57)
                    profile(iron,u,v-.074,[(.008,.076),(.034,.079),(.112,.059),(.12,.004)],1.9,12,1.24)
        with part('horseTail'+str(k),(z+.73,1.43,-x)):
            for i in range(19):
                u=x+rand(-.083,.083)
                strand(iron,[(x,1.43,z+.73),(u,1.31,z+.92),(u,1.03,z+.97),(u+.037,.58,z+1),(u+.1,.33+rand(-.13,.13),z+.96)],.034,rand(.65,1.55))
        # The second horse dips its head and turns slightly towards the aisle.
        dz=.067*k
        down=.109*k
        # The stall is rotated by 90 degrees. Animation pivots are in world space.
        pivot=(7.85+dz,1.42,-x)
        with part('horseNeck'+str(k),pivot):
            # Cross sections run from the throat up towards the mane.
            loft(m,[(x-.065*k*a,y-down*a,v+dz,w,h,d) for a,y,v,w,h,d in [
                (0,1.31,7.88,.275,.26,.19),(.17,1.48,7.737,.271,.265,.243),
                (.43,1.666,7.596,.231,.181,.207),(.76,1.828,7.45,.179,.139,.166),
                (1,1.936,7.319,.118,.098,.133)]],tone,24)
            for i in range(38):
                a=i/37
                u=x-.065*k*a;v=8.034-.603*a+dz;h=1.656+(.393-down)*a
                strand(iron,[(u,h,v),(u+.055,h+.03,v+.008),(u+.132,h-.059,v+.018),(u+.214-.066*a,h-.22+rand(-.06,.032),v-.055)],.031,rand(.62,1.39))
        u=x-.065*k
        def head(a,b,c):return u+a+k*.26*(c-7.3),b-down,c+dz
        with part('horseHead'+str(k),pivot):
            loft(m,[(*head(0,h,v),w,b,c) for h,v,w,b,c in [
                (1.923,7.46,.049,.048,-.045),(1.916,7.362,.146,.114,-.106),
                (1.866,7.261,.173,.129,-.128),(1.807,7.185,.146,.119,-.128),
                (1.714,7.088,.118,.098,-.099),(1.604,6.994,.096,.073,-.075),
                (1.524,6.933,.112,.067,-.062),(1.483,6.903,.083,.045,-.045)]],tone,28)
            for side in (-1,1):
                a=side
                ear=[(*head(a*dx,h,v),w,0,w*.68) for dx,h,v,w in [(.084,1.977,7.296,.038),(.096,2.038,7.32,.046),(.115,2.113,7.327,.03),(.134,2.179-.019*k,7.305,.003)]]
                loft(m,ear,tone,12)
                q(iron,head(a*.071,2.037,7.287),head(a*.12,2.036,7.291),head(a*.133,2.15,7.286),head(a*.117,2.127,7.286),.04,.08,1.43)
                oval(m,*head(a*.114,1.844,7.157),.052,.05,tone,.98)
                oval(iron,*head(a*.128,1.846,7.124),.029,.023,.34,.92)
                oval(white,*head(a*.13,1.854,7.101),.006,.006,2.38)
                strand(iron,[head(a*.107,1.857,7.096),head(a*.134,1.875,7.111),head(a*.165,1.855,7.142)],.009,1.42)
            oval(iron,*head(0,1.503,6.901),.114,.091,2.41,.84)
            for a in (-1,1):
                oval(iron,*head(a*.067,1.52,6.83),.024,.032,.31,.52)
                strand(iron,[head(0,1.455,6.818),head(.065*a,1.452,6.843),head(.103*a,1.468,6.91)],.006,.38)
            # Irregular white blaze crossing the forehead.
            if not k:
                stripe=[(1.984,7.103,.022),(1.92,7.04,.033),(1.84,7.004,.022),(1.771,6.96,.013),(1.674,6.891,.018),(1.59,6.852,.027)]
                for (a,b,c),(d,e,f) in zip(stripe,stripe[1:]):
                    q(white,head(-c,a,b),head(c,a,b),head(f,d,e),head(-f,d,e),.04,.05,1.54)
            for i in range(15):
                a=rand(-.071,.068)
                strand(iron,[head(a,2.014,7.31),head(a,2.056,7.217),head(a+.012,2.008,7.123),head(a+.04,rand(1.922,1.99),7.066)],.016,rand(.66,1.47))
        with part('horseJaw'+str(k),pivot):
            oval(iron,*head(0,1.445,6.923),.091,.055,1.97,.94)
            # Lower lip and chin overlap the muzzle throughout the chew.
            oval(iron,*head(0,1.435,6.879),.079,.027,1.67,.88)
            oval(m,*head(0,1.504,6.992),.078,.075,tone*.83,1.1)
    for k,offset in enumerate(room['horses']):horse(room['left']-offset,k)

    x,z,w,d=pen
    front=z-d/2
    gate=room['sideGate']
    hinge=9.8-gate['y']
    span=gate['span']
    rail=room['left']-gate['x']
    for side in (-1,1):
        u=x+side*(w/2-.064)
        for v in (front+.063,hinge+.076 if side<0 else z,z+d/2-.064):
            box(WALNUT,u,.649,v,.124,1.298,.124,.85)
            box(iron,u,1.19,v,.133,.066,.132,2.4)
        end=z+d/2
        start=hinge+.07 if side<0 else front
        for i in range(6):box(WALNUT,u,.186+i*.172,(start+end)/2,.069,.163,end-start-.065,rand(.89,1.34))
        box(WALNUT,u,1.137,(start+end)/2,.127,.097,end-start,1.21)
    # Front rails, centre post and manger are bolted to the stall.
    box(WALNUT,x,.627,front+.063,.108,1.254,.127,.94)
    for i in range(18):
        u=x+(i-8.5)*.123
        box(WALNUT,u,.61,front+.076,.118,1.086,.066,rand(.95,1.58))
        for h in (.271,1.038):
            rod(iron,(u,h,front-.018),(u,h,front-.034),.013,3.8,8)
    for h in (.271,1.038):box(WALNUT,x,h,front+.011,w-.14,.109,.066,.84)
    box(WALNUT,x,1.164,front+.063,w,.086,.146,1.51)
    for s in (-1,1):
        rod(WALNUT,(x+.061*s,.246,front+.006),(x+1.09*s,1.064,front+.006),.062,1.22,4)
        for h in (.27,1.04):box(iron,x+s*.977,h,front-.031,.292,.061,.022,2.09)
    def wisps(x,y,z,w,d,count,m,t):
        for _ in range(count):
            u=x+rand(-w,w);v=z+rand(-d,d)
            a=rand(-.11,.11);b=rand(-.081,.081);h=y+rand(.001,.036)
            q(m,(u,h,v),(u+.009,h+.004,v+.003),(u+a+.009,h-.013,v+b),(u+a,h-.017,v+b),.03,.04,t*rand(.78,1.26))
    wisps(x,.016,z,1.05,1.06,540,coat,2.1)
    x,z,w,d=trough
    for side in (-1,1):
        for v in (-.163,.163):box(WALNUT,x+side*.823,.221,z+v,.123,.439,.108,.83)
        for h in (.434,.568,.702):box(WALNUT,x,h,z+side*.224,w,.129,.046,1.21)
        box(WALNUT,x,.788,z+side*.215,w+.03,.053,.07,1.62)
        for u in (-.934,-.341,.341,.934):
            box(iron,x+u,.576,z+side*.251,.041,.404,.013,2.63)
            for h in (.419,.72):oval(iron,x+u,h,z+side*.262,.011,.011,4.7)
    box(WALNUT,x,.366,z,w,.049,d,1.14)
    for i in (-1.5,-.5,.5,1.5):box(WALNUT,x+i*(w-.045)/3,.581,z,.045,.434,d,1.26)
    box(STRAW,x+.7,.648,z,.645,.123,.393,1.28)
    for _ in range(310):
        u=rand(-.306,.306);v=rand(-.174,.174)
        h=.731-.19*u*u-.28*v*v+rand(-.006,.01)
        profile(STRAW,x+.7+u,z+v,[(h-.011,.013),(h,.019),(h+.011,.002)],rand(1.11,2.13),5)
    box(green,x,.674,z,.646,.17,.399,1.03)
    wisps(x,.783,z,.292,.176,420,green,1.95)
    wisps(x,.784,z,.29,.174,125,fibre,2.55)
    box(iron,x-.699,.658,z,.644,.081,.39,1)
    box(water,x-.699,.711,z,.645,.011,.394,1.24)
    for k,(x,z,w,d) in enumerate((hay,straw)):
        m=STRAW if k else green
        t=1.57 if k else 1.06
        for j in range(3 if not k else 2):
            for i in (-1,1):
                u=x+rand(-.019,.019)
                v=z+i*.275+rand(-.011,.011)
                h=.212+j*.426
                # Rounded bundles with uneven layers of compressed stems.
                for row in range(8):
                    inset=.037 if row in (0,7) else rand(0,.01)
                    box(m,u,h+(row-3.5)*.05,v,1.041-inset,.056,.523-inset,t*rand(.83,1.07))
                for side in (-1,1):
                    for a in range(170):
                        b=rand(-.491,.365);c=rand(-.195,.191);l=rand(.07,.163)
                        f=v+side*rand(.26,.276)
                        q(coat if k and a%7==0 else m,(u+b,h+c,f),(u+b+l,h+c+.013,f),(u+b+l,h+c+.019,f),(u+b,h+c+.011,f),.08,.04,t*rand(.6,1.21))
                    for a in range(103):
                        b=rand(-.24,.116);c=rand(-.191,.185);l=rand(.057,.14)
                        f=u+side*rand(.519,.529)
                        q(coat if k and a%7==0 else m,(f,h+c,v+b),(f,h+c+.014,v+b+l),(f,h+c+.021,v+b+l),(f,h+c+.012,v+b),.08,.04,t*rand(.61,1.23))
                    for end_sign in (-1,1):
                        rod(fibre,(u+side*.31,h-.211,v+end_sign*.274),(u+side*.31,h+.211,v+end_sign*.274),.016,.71)
                    rod(fibre,(u+side*.31,h+.211,v-.274),(u+side*.31,h+.211,v+.274),.016,.71)
                wisps(u,h+.194,v,.462,.197,112,m,t)
        wisps(x+.51,.009,z,.247,.623,94,m,t)

    # Outward-opening gate. The hinge pin is on the aisle face of the rear jamb.
    pivot=(hinge,.62,-rail)
    edge=hinge-span
    mid=hinge-span/2
    for h in (.28,1.025):
        box(iron,rail-.012,h,hinge+.074,.036,.16,.126,2.38)
        rod(iron,(rail,h-.12,hinge),(rail,h+.12,hinge),.024,2.8,12)
        for t in (-.092,.092):oval(iron,rail,h+t,hinge,.033,.019,3.8)
    box(iron,rail-.042,1.005,edge-.065,.115,.115,.048,2.67)
    with part('questPen',pivot):
        for j in range(12):
            v=edge+(j+.5)*span/12
            box(WALNUT,rail+.078,.618,v,.058,1.07,span/12-.006,rand(.96,1.46))
        for h in (.28,1.025):
            box(WALNUT,rail+.02,h,mid,.062,.124,span-.018,1.18)
            box(iron,rail-.022,h,hinge-.195,.025,.073,.397,2.42)
            rod(iron,(rail,h-.063,hinge),(rail,h+.063,hinge),.038,2.51,12)
            for i in range(12):
                rod(iron,(rail+.001,h,edge+.061+i*span/12),(rail-.041,h,edge+.061+i*span/12),.014,3.64,8)
        box(WALNUT,rail+.056,1.169,mid,.112,.071,span-.012,1.28)
        rod(WALNUT,(rail+.019,.344,hinge-.092),(rail+.019,.968,edge+.086),.061,1.29,4)
        for v in (edge+.111,edge+.437):
            box(iron,rail-.05,1.026,v,.082,.135,.033,2.36)
    with part('questLatch',pivot):
        box(iron,rail-.063,1.025,edge+.171,.037,.042,.555,3.42)
        rod(iron,(rail-.063,1.025,edge+.216),(rail-.155,1.025,edge+.216),.024,3.15,10)
        oval(iron,rail-.165,1.025,edge+.216,.04,.04,3.5)
