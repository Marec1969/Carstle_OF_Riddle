"""R7-2. Treasure fittings in the same local metres as the room plan."""
from math import cos,sin,pi,tau
from random import Random
from finishes import WALNUT as oak, LINEN as white, GOLD as gold
from food import forms
from masonry import SILVER,EMERALD,RUBY,TURQUOISE,OPAL,PEARL,ROSE

def ornament(q,x,z,front,y,radius,metal,gem,size,cut):
    """Raised octagonal bezel with a cut stone and a polished table."""
    def point(i,scale,depth):
        t=i*tau/8
        u=size*scale*cos(t)
        h=size*scale*sin(t)*(1.22 if cut else .95)
        r=radius+size*depth
        return x+r*cos(front)-u*sin(front),y+h,z+r*sin(front)+u*cos(front)
    for i in range(8):
        def band(m,a,b,lo,hi,k):
            q(m,point(i,a,lo),point(i+1,a,lo),point(i+1,b,hi),point(i,b,hi),.01,.01,k)
        light=(1.03,1.42,1.18,.88,.71,.86,1.12,.8)[i]
        band(metal,1.31,1.23,-.52,.16,.91*light)
        band(metal,1.23,1,.16,.31,1.77*light)
        facet=gem
        if gem==OPAL:
            facet=(OPAL,PEARL,OPAL,TURQUOISE,OPAL,ROSE,OPAL,PEARL)[i]
        band(facet,1,.55,.31,.78,light*1.63)
        band(gem,.55,0,.78,.84,1.49+.15*(i%3))
    # A small off-centre glint, part of the cut itself.
    q(PEARL,point(1,.84,.51),point(2,.93,.42),point(2,.58,.78),point(1,.6,.77),.01,.01,2.4)

vessels=[]
def treasury(room,box,tube,q,part):
    from contextlib import nullcontext
    rod,profile,oval=forms(tube,q)
    rand=Random(702).uniform
    steel,ruby=10,20
    def pos(it):return room['left']-it['x'],9.8-it['y']
    first,second,*shelves,case=room['furniture']
    for chest in (first,second):
        x,z=pos(chest)
        w,d=chest['w'],chest['d']
        box(oak,x,.108,z,w,.087,d,1.08)
        for side in (-1,1):
            u=x+side*(w/2-.034)
            for sign in (-1,1):
                box(oak,u-side*.06,.048,z+sign*.233,.094,.096,.086,.78)
            for j in range(4):
                box(oak,u,.19+j*.105,z,.067,.102,d,rand(.87,1.32))
                box(oak,x,.19+j*.105,z+side*(d/2-.033),w-.134,.102,.065,rand(.98,1.37))
            box(steel,u,.557,z,.071,.032,d,2.4)
            box(steel,x,.557,z+side*(d/2-.032),w,.032,.066,2.8)
        # Upright lid with iron straps, hinges and two stays.
        back=z+d/2-.041
        for j in range(5):box(oak,x,.636+j*.117,back,w,.114,.061,rand(.86,1.16))
        for sign in (-1,1):
            u=x+sign*(w/2-.135)
            box(steel,u,.883,back-.036,.072,.583,.022,2.78)
            box(steel,u,.312,z-d/2,.079,.492,.021,2.43)
            rod(steel,(u-.073,.586,back-.036),(u+.073,.586,back-.036),.028,3.54)
            tube(steel,(x+sign*.497,.536,z-.121),(x+sign*.497,.93,back-.041),.013,.013,3.79)
            for j in range(4):
                for h,v in [(.133+.122*j,z-d/2-.014),(.665+.143*j,back-.051)]:
                    oval(gold,u,h,v,.013,.014,1.41)
        box(steel,x,.432,z-d/2-.012,.16,.179,.023,2.93)
        box(gold,x,.457,z-d/2-.028,.067,.082,.008,1.47)
        box(steel,x,.451,z-d/2-.037,.012,.037,.009,.64)
        oval(steel,x,.466,z-d/2-.043,.012,.012,.49)
        box(gold,x,.473,z,w-.129,.115,d-.126,.87)
        # Loose, tilted coins overlap the filled core. Stacks have reeded edges.
        for i in range(16):
            for j in range(9):
                a=x+(i-7.5)*.058+rand(-.009,.009)
                b=z+(j-4)*.053+rand(-.009,.009)
                h=.533+.076*max(0,1-((x-a)/.49)**2-((z-b)/.278)**2)+rand(-.008,.009)
                r=rand(.033,.039)
                stack=rand(0,1)<.083
                if stack:
                    for k in range(int(rand(3,10))):
                        tube(gold,(a,h,b),(a,h+.009,b),r,r,1.11+.58*(k%2),12)
                        h+=.009
                dx,dz=(0,0) if stack else (rand(-.38,.38),rand(-.38,.38))
                def coin(n,t,y):
                    u,v=t*r*cos(n*tau/10),t*r*sin(n*tau/10)
                    return a+u,h+u*dx+v*dz+y,b+v
                tint=rand(1.09,1.93)
                for k in range(10):
                    q(gold,coin(k,1,-.078 if not stack else 0),coin(k+1,1,-.078 if not stack else 0),coin(k+1,1,.009),coin(k,1,.009),.01,.01,tint*.72)
                    q(gold,coin(k,1,.009),coin(k+1,1,.009),coin(k+1,.78,.011),coin(k,.78,.011),.01,.01,tint*1.38)
                    q(gold,coin(k,.78,.011),coin(k+1,.78,.011),coin(k,0,.011),coin(k,0,.011),.01,.01,tint)
                if stack or (i+j)%3==0:
                    for l in (0,1):
                        def mint(s,t):
                            return a+s,h+.014+s*dx+t*dz,b+t
                        u,v=(.003,.016) if l else (.016,.003)
                        q(gold,mint(-u,-v),mint(u,-v),mint(u,v),mint(-u,v),.01,.01,.81)

    for index,shelf in enumerate(shelves):
        x,z=pos(shelf)
        end=index==2
        w,d=(shelf['d'],shelf['w']) if end else (shelf['w'],shelf['d'])
        sign=-1 if index==1 else 1
        def block(m,u,y,v,a,b,c,k):
            if end:box(m,x+v,y,z+u,c,b,a,k)
            else:box(m,x+u,y,z+sign*v,a,b,c,k)
        block(oak,0,1,d/2-.019,w,1.95,.038,.62)
        for s in (-1,1):
            block(oak,s*(w/2-.035),1,0,.07,2,d,1.08)
            block(oak,s*(w/2-.035),.108,0,.096,.216,d+.034,1.29)
        for j in range(5):
            y=.166+j*.451
            block(oak,0,y,0,w+.022,.057,d+.018,1.26)
            block(gold,0,y-.012,-d/2-.013,w,.008,.01,1.21)
            if j==4:continue
            n=3+(index+j)%2
            for i in range(n):
                u=(i-(n-1)/2)*(w-.13)/n+rand(-.016,.016)
                a,b=(x,z+u) if end else (x+u,z)
                foot=y+.029
                cup=(i+j+index)%3==0
                height=rand(.179,.23) if cup else rand(.25,.272) if (i+j)%2 else rand(.292,.364)
                tint=rand(1.18,1.81)
                rows=[(0,.071),(.066,.077),(.15,.061),(.82,.084),(.93,.09),(1,.092)] if cup else [(0,.089),(.055,.091),(.099,.051),(.138,.022),(.31,.016),(.36,.037),(.424,.022),(.46,.052),(.57,.085),(.74,.11),(.921,.106),(1,.114)]
                if not cup and (i+j)%2:
                    rows=[(h,r*(.77+.22*h) if h>.43 else r) for h,r in rows]
                # Alternate plain silver, parcel-gilt silver and solid gold.
                style=(i+2*j+index)%4
                body,trim=((SILVER,gold),(gold,gold),(SILVER,SILVER),(gold,SILVER))[style]
                gem=(EMERALD,RUBY,OPAL,TURQUOISE)[(i+j+2*index)%4]
                front=pi if end else -sign*pi/2
                def radius(t):
                    for (low,r),(high,R) in zip(rows,rows[1:]):
                        if t<=high:return r+(R-r)*(t-low)/(high-low)
                    return rows[-1][1]
                def moulding(t):
                    h=foot+height*t
                    r=radius(t)
                    profile(trim,a,b,[(h-.005,r-.001),(h-.002,r+.004),
                                      (h+.003,r+.004),(h+.006,r-.001)],1.74,16)
                special=j==2 and i==1
                if special:
                    body=trim=SILVER if index==0 else gold
                    height=.287
                    rows=[(0,.086),(.08,.09),(.15,.021),(.39,.024),(.46,.058),(.78,.104),(1,.104)]
                    cup=False
                vessels.append((b,foot+.51*height,-a,index if special else -1))
                with part('questCup'+str(index),(b,5.6+foot,-a)) if special else nullcontext():
                    if special:
                        for k in range(3):
                            t=tau*k/3
                            if index==0:oval(SILVER,a+.077*cos(t),foot+.019,b+.077*sin(t),.042,.024,1.8)
                        if index==1:
                            for wing in (-1,1):
                                rod(gold,(a,foot+.16,b),(a+wing*.159,foot+.24,b),.016,1.62)
                                rod(gold,(a+wing*.159,foot+.24,b),(a+wing*.115,foot+.11,b),.013,1.56)
                        if index==2:
                            for side in (-1,1):
                                for k in range(12):
                                    def curl(l):
                                        return a+.04*sin(pi*l/6),foot+.19+.079*cos(pi*l/12),b+side*(.056+.114*sin(pi*l/12))
                                    rod(gold,curl(k),curl(k+1),.012,1.56)
                    for (low,r),(high,R) in zip(rows,rows[1:]):
                        m=trim if high<=.14 or (.35<=high<=.43 and not cup) else body
                        tube(m,(a,foot+low*height,b),(a,foot+high*height,b),r,R,tint,16)
                    r=rows[-1][1]
                    profile(trim,a,b,[(foot+height,r),(foot+height+.006,r-.009)],1.76,16)
                    profile(body,a,b,[(foot+height+.006,r-.009),(foot+height-.071,r-.022),
                                      (foot+height-.073,.001)],tint*.54,16)
                    for t in ((.09,.29,.86,.956) if cup else (.04,.56,.882,.96)):
                        moulding(t)
                    t=.59 if cup else .738
                    h=foot+t*height
                    size=.022 if cup else .026
                    ornament(q,a,b,front,h,radius(t),trim,gem,size,(i+j)%2)
                    for side in (-1,1):
                        angle=front+side*.69
                        accent=OPAL if style%2 and gem!=OPAL else gem
                        ornament(q,a,b,angle,h,radius(t),trim,accent,size*.56,False)
                    if not special and not cup and (i+j)%2:
                        profile(trim,a,b,[(foot+height-.009,.109),(foot+height+.021,.113),
                                         (foot+height+.067,.052),(foot+height+.072,.013)],tint*.93,16)
                        oval(gem,a,foot+height+.089,b,.022,.028,1.71)
                    if not special and not cup and (i+j)%2==0:
                        for s in (-1,1):
                            def handle(k):
                                offset=s*(.084+.068*sin(k*pi/9))
                                return a+(0 if end else offset),foot+height*(.73+.172*cos(k*pi/9)),b+(offset if end else 0)
                            for k in range(9):tube(trim,handle(k),handle(k+1),.012,.012,tint,7)
    x,z=pos(case)
    w,d=case['w'],case['d']
    # Glazed display, dark plinth and red velvet pad.
    for y,a,b,t in [(.062,0,.124,1.12),(.45,.089,.696,.79),(.816,.034,.093,1.11),(.881,0,.055,1.34)]:
        box(oak,x,y,z,w-a,b,d-a,t)
    for s in (-1,1):
        for v in (-1,1):
            a=x+s*(w/2-.025);b=z+v*(d/2-.025)
            box(gold,a,1.154,b,.019,.518,.019,1.46)
            box(white,a-s*.014,1.154,b,.004,.484,.005,1.88)
            box(oak,a-s*.031,.46,b-v*.031,.058,.686,.054,1.25)
        for y in (.142,.855,.921,1.408):
            box(gold,x+s*(w/2-.024),y,z,.025,.018,d-.024,1.39)
            box(gold,x,y,z+s*(d/2-.024),w-.024,.018,.025,1.39)
        for t in (0,.056):
            rod(white,(x+s*(.342-t),1.414,z-.253),(x+s*(.231-t),1.414,z-.069),.0025,1.97,5)
    box(ruby,x,.917,z,w-.09,.019,d-.09,.34)
    profile(ruby,x,z,[(.925,.273),(.957,.319),(.989,.312),(1.022,.222)],.61,32,.89)
    profile(ruby,x,z,[(1.022,.222),(1.023,.001)],.72,32)
    profile(gold,x,z,[(.955,.319),(.964,.321)],1.49,32,.89)
    crown(x,1.023,z,profile,tube,q)

def crown(x,y,z,profile,tube,q):
    ruby=20
    def p(a,r,h):return x+r*cos(a),y+h,z+r*sin(a)
    def stone(a,h,r,m,radius):
        def facet(i,size,depth):
            t=i*tau/8
            u,v=r*size*cos(t),r*size*sin(t)
            c,b,d=p(a,radius+r*depth,h+v)
            return c-u*sin(a),b,d+u*cos(a)
        for i in range(8):
            for lo,hi,bottom,top,mat,k in [(1.26,1.13,-.19,.24,gold,1.74),(1.13,.53,.24,.89,m,1.34 if m==ruby else 2.64),(.53,0,.89,.9,m,1.28 if m==ruby else 2.3)]:
                q(mat,facet(i,lo,bottom),facet(i+1,lo,bottom),facet(i+1,hi,top),facet(i,hi,top),.012,.012,k*(.61+.28*((i+1)%4)))
        q(white,facet(1,1.08,.32),facet(2,1.08,.32),facet(2,.52,.925),facet(1,.52,.925),.01,.01,3.3)
    profile(gold,x,z,[(y,.178),(y+.013,.189),(y+.024,.183),(y+.091,.188),(y+.106,.196),(y+.112,.186),(y+.111,.169),(y,.166)],1.48,48)
    profile(ruby,x,z,[(y+.074,.166),(y+.143,.159),(y+.184,.124),(y+.201,.067),(y+.206,.001)],.53,32)
    for i in range(8):
        a=i*pi/4
        stone(a,.057,.029,ruby,.187)
        stone(a+pi/8,.057,.021,white,.187)
        for side in (-1,1):
            t=a+side*pi/8
            q(gold,p(t,.187,.103),p(a,.187,.104),p(a,.214,.251),p(a+side*.126,.198,.157),.03,.04,1.85 if side>0 else 1.24)
            tube(gold,p(t,.187,.109),p(a+side*.126,.198,.157),.007,.007,2.04,7)
            tube(gold,p(a+side*.126,.198,.157),p(a,.214,.251),.007,.007,1.81,7)
        stone(a,.154,.018,white,.199)
        stone(a,.252,.017,ruby,.214)
