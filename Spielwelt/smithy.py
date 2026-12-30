"""R8. Open-fronted forge with a clear apron facing the yard."""
from math import sin,cos,tau,pi
from random import Random
from finishes import WALNUT as oak, LEATHER as hide, FIRED_CLAY as brick
from food import forms
from north_rooms import shell

def smithy(room,box,tube,q,part):
    rand=Random(808).uniform
    rod,profile,oval=forms(tube,q)
    iron,stone,coal=10,3,10
    hearth,bellows,anvil,bin_,rack,wheels=shell(room,box,rand)
    x,z,w,d=hearth
    for j in range(4):
        for i in range(4):
            box(stone,x+(i-1.5)*w/4,.086+j*.171,z,w/4-.008,.166,d-.023,rand(.71,1.18))
    box(iron,x,.709,z,w,.071,d,2.44)
    for i in range(8):
        for j in range(6):
            box(brick,x+(j-2.5)*.274,.823+i*.163,z+.405,.269,.159,.126,.42+.69*(1-i/9))
    for s in (-1,1):
        for j in range(5):box(stone,x+s*.756,.824+j*.159,z+.23,.211,.152,.446,.93)
        box(iron,x+s*.704,1.164,z-.293,.056,.874,.061,2.74)
        rod(iron,(x+s*.71,1.318,z-.287),(x+s*.42,1.571,z-.287),.023,3.8)
    # Blackened sheet-iron smoke hood with folded seams.
    box(iron,x,1.606,z,w,.106,d,3.72)
    for i in range(4):
        def corner(k,t):
            return x+(-1 if k%4 in (0,3) else 1)*(.863-t*.553),1.653+.589*t,z+.188*t+(-1 if k%4<2 else 1)*(.496-.267*t)
        q(iron,corner(i,0),corner(i+1,0),corner(i+1,1),corner(i,1),.6,.4,2.24+i*.23)
        rod(iron,corner(i,0),corner(i,1),.023,4.03)
    box(iron,x,2.352,z+.188,.62,.249,.46,2.6)
    for i in range(13):oval(iron,x+(i-6)*.128,1.605,z-.523,.016,.017,5.17)
    for _ in range(70):
        a,b=rand(-.577,.577),rand(-.35,.27)
        oval(20 if abs(a)<.39 else coal,x+a,.763,z+b,.069,rand(.043,.082),rand(.72,2.19))
    for k in range(4):
        with part('flameForge'+str(k),(z,.755,-x)):
            for j in range(4):
                a=x+rand(-.415,.415);b=z+rand(-.239,.167)
                height=rand(.24,.50)
                def point(i,f):
                    r=.098*(1-f)*(1+.29*sin(tau*f))
                    return a+r*cos(tau*i/8)+.055*sin(f*5+k),.759+f*height,b+r*sin(tau*i/8)
                for i in range(8):
                    for step in range(5):
                        lo=step/5;hi=(step+1)/5
                        q(1,point(i,lo),point(i+1,lo),point(i+1,hi),point(i,hi),.01,.01,4.54-3.18*lo,.825,.77)

    x,z,w,d=bellows
    for s in (-1,1):
        box(oak,x+s*.36,.316,z,.093,.632,.117,1.16)
        box(oak,x+s*.36,.061,z,.132,.122,.631,.91)
    def pleat(i,f,r):
        a=i*tau/24
        return x+.56*cos(a)*r,.63+f*(.36+.245*r*cos(a)),z+.315*r*sin(a)*(1+.29*cos(a))
    with part('questDivePump',(z,.63,-x)):
        for i in range(24):
            for j in range(8):
                a=1-.106*(j%2);b=1-.106*((j+1)%2)
                q(hide,pleat(i,j/8,a),pleat(i+1,j/8,a),pleat(i+1,(j+1)/8,b),pleat(i,(j+1)/8,b),.25,.04,1.28 if j%2 else .81)
            for t in (0,1):
                q(oak,pleat(i,t,1),pleat(i+1,t,1),pleat(i,t,0),pleat(i,t,0),.12,.16,1.49)
                tube(oak,pleat(i,t,1),pleat(i+1,t,1),.032,.032,1.37,7)
        tube(iron,(x-.51,.691,z),(x-.966,.822,z),.084,.038,3.86,12)
        rod(oak,(x+.294,1.137,z),(x+.622,1.293,z),.043,1.32)
        rod(oak,(x+.61,1.29,z-.198),(x+.61,1.29,z+.198),.031,1.51)
    # Charcoal chips and scale around the stock, below ankle height.
    for i in range(94):
        a,b=((bin_[0]+rand(-.59,.52),bin_[1]-rand(.35,.76)) if i<43
             else (anvil[0]+rand(-.56,.56),anvil[1]+rand(-.45,.64)))
        r=rand(.006,.028)
        def chip(k):return a+r*cos(k*pi/2),.001,b+.72*r*sin(k*pi/2)
        for j in range(4):
            q(iron,chip(j),chip(j+1),(a,.003+.6*r,b),(a,.003+.6*r,b),.016,.016,rand(.46,2.1))
    x,z,w,d=anvil
    # A continuous end-grain bearing face under the entire iron foot.
    stock=x+room['furniture'][2]['stockOffset']
    r=d/2
    top=.597-.069/2
    assert (abs(x+.084-stock)+.255)**2+.167**2 < ((r-.016)*cos(pi/24))**2
    profile(oak,stock,z,[(0,r),(.063,r),(.28,r-.014),(.51,r-.013),(top-.009,r-.008),
                         (top,r-.016),(top,.0001)],1.26,24)
    for h,rim in [(.068,r+.003),(.454,r-.006)]:
        profile(iron,stock,z,[(h,rim-.007),(h+.006,rim+.003),(h+.055,rim+.003),
                            (h+.061,rim-.007)],2.97,24)
        for k in range(12):
            a=tau*(k+.25)/12
            oval(iron,stock+rim*cos(a),h+.03,z+rim*sin(a),.017,.016,5.25)
    for k in range(12):
        a=tau*k/12+.063
        for h1,h2 in ((.13,.27),(.27,.454)):
            def seam(h):
                rad=r-.012+.009*abs(h-.27)
                return stock+rad*cos(a),h,z+rad*sin(a)
            tube(oak,seam(h1),seam(h2),.003,.003,.48,5)
    for side in (-1,1):
        for off in (-.123,.123):
            u=x+.084+off
            box(iron,u,.596,z+side*.189,.051,.069,.036,2.52)
            box(iron,u,.638,z+side*.161,.053,.019,.092,3.98)
            box(iron,u,.57,z+side*.228,.062,.015,.086,3.41)
            rod(iron,(u,.56,z+side*.239),(u,.591,z+side*.239),.016,5.22,6)
    for h,a,b,c in [(.597,.51,.069,.334),(.657,.403,.054,.261),(.756,.262,.157,.173),(.858,.494,.083,.237),(.933,.635,.081,.257)]:
        box(iron,x+.084,h,z,a,b,c,3.59 if h<.90 else 5.19)
    tube(iron,(x-.196,.895,z),(x-.468,.942,z),.091,.009,4.57,16)
    box(iron,x+.317,.975,z,.044,.006,.044,.44)
    for s in (-1,1):box(iron,x+.084,.962,z+s*.129,.634,.014,.006,6.17)

    x,z,w,d=bin_
    box(iron,x,.319,z,w-.058,.101,d-.063,.46)
    for s in (-1,1):
        box(oak,x+s*(w/2-.022),.211,z,.05,.422,d,1.01)
        for j in range(3):box(oak,x,.072+j*.138,z+s*(d/2-.023),w,.133,.046,1.08+.11*j)
        for a in (-1,1):box(iron,x+a*.363,.212,z+s*d/2,.048,.419,.016,2.68)
    for _ in range(94):
        a,b=rand(-.372,.372),rand(-.227,.227)
        oval(coal,x+a,.408+.07*(1-abs(a)/.38),z+b,rand(.043,.083),rand(.035,.088),rand(.54,1.94))

    # Round stock in the shade of the roof. Transport a cross section around
    # each elbow and vary the steel finish across the facets, including ends.
    def unit(v):
        length=sum(a*a for a in v)**.5
        return tuple(a/length for a in v)
    def cross(a,b):
        x,y,z=a;u,v,w=b
        return y*w-z*v,z*u-x*w,x*v-y*u
    def bar(points,r,t):
        rings=[]
        previous=None
        for j,point in enumerate(points):
            before=points[max(j-1,0)]
            after=points[min(j+1,len(points)-1)]
            axis=unit([b-a for a,b in zip(before,after)])
            if previous is None:previous=(1,0,0) if abs(axis[0])<.9 else (0,0,1)
            across=unit(cross(axis,previous))
            previous=cross(across,axis)
            ring=[]
            for k in range(12):
                a=tau*k/12
                n=tuple(u*cos(a)+v*sin(a) for u,v in zip(previous,across))
                ring.append((tuple(u+r*v for u,v in zip(point,n)),n))
            rings.append(ring)
        light=(-.52,.79,-.32) if points[0][0]>-2 else (.52,.79,-.32)
        for start,end in zip(rings,rings[1:]):
            for k in range(12):
                a,n=start[k-1];b,m=start[k]
                value=.5*sum((u+v)*w for u,v,w in zip(n,m,light))
                gloss=.78+.49*value+.83*max(0,value)**6
                q(iron,a,b,end[k][0],end[k-1][0],.014,.06,t*gloss)
        for p0,ring in ((points[0],rings[0]),(points[-1],rings[-1])):
            for k in range(12):q(iron,ring[k-1][0],ring[k][0],p0,p0,.01,.01,t*1.24)
    def boss(a,h,v,side):
        rod(iron,(a,h,v),(a+side*.014,h,v),.024,2.1,10)
        tube(iron,(a+side*.014,h,v),(a+side*.022,h,v),.024,.016,5.73,10)
        rod(iron,(a+side*.021,h,v),(a+side*.024,h,v),.016,4.27,8)
    x,z,w,d=rack
    wall=-.24
    for h in (1.17,1.71):
        box(oak,wall-.072,h,z,.112,.166,d,.96)
        for sign in (-1,1):
            v=z+sign*(d/2-.032)
            box(iron,wall-.132,h,v,.022,.17,.041,2.14)
            for y in (h-.049,h+.049):
                rod(iron,(wall-.12,y,v),(wall-.157,y,v),.014,5.56,6)
    for i in range(5):
        v=z+(i-2)*.213
        u=wall-.305-.019*(i%2)
        # Each tool sits in its own hooked or forked cradle.
        box(iron,wall-.136,1.707,v,.025,.129,.135,2.42)
        for sign in (-1,1):
            t=v+sign*.048
            rod(iron,(wall-.131,1.756,t),(wall-.159,1.756,t),.011,5.39,6)
            bar([(wall-.141,1.69,t),(u-.045,1.685,t),(u-.058,1.716,t)],.012,3.36)
        if i<2:
            # Crossing shanks lie on opposite sides of the pivot pin.
            y=1.56-.024*i
            for sign in (-1,1):
                a=u+sign*.017
                b=v+sign*(.068+.012*i)
                grip=(a,y-.476-.048*i,b)
                bar([grip,(a,y-.41,b),(a,y-.108,v+sign*.034),(a,y,v),
                    (a,y+.087,v-sign*.051),(a,y+.157,v-sign*.044),
                    (a,y+.203,v-sign*(.011 if i else .024))],.015,3.95)
                bar([grip,(a,grip[1]+.053,b)],.021,2.73)
                box(iron,a,y+.197,v-sign*(.015 if i else .024),.045,.044,.024,5.39)
                oval(iron,a,y,v,.027,.035,3.13)
            rod(iron,(u-.048,y,v),(u+.046,y,v),.018,5.05,10)
            boss(u-.039,y,v,-1)
        else:
            # Swelled ash grip, ferrule, bevelled head and upset striking faces.
            base=1.13-(i-2)*.084
            profile(oak,u,v,[(base,.004),(base+.008,.032),(base+.041,.037),
                    (base+.084,.029),(1.54,.022),(1.663,.033),(1.836,.028),
                    (1.842,.001)],1.32+.14*(i-2))
            for y in (base+.044,base+.061,1.647):
                tube(iron,(u,y,v),(u,y+.012,v),.034,.034,2.53,12)
            h=1.755
            scale=(.87,1.02,1.14)[i-2]
            rings=[(-.089,.78),(-.079,1),(-.05,.86),(-.033,1),(.029,1),
                   (.051,.84),(.084,(.33,.68,.98)[i-2]),(.091,(.23,.33,.78)[i-2])]
            def edge(section,k):
                along,width=section
                a=(k+.5)*tau/8
                # One peen is drawn to a wedge, another to a rounded point.
                thick=width if along<.06 or i!=2 else .9
                return u+.055*scale*thick*cos(a),h+.061*scale*width*sin(a),v+along*scale
            for a,b in zip(rings,rings[1:]):
                for k in range(8):
                    tone=(4.16,5.36,4.27,3.56,2.64,2.09,2.59,3.44)[k]
                    q(iron,edge(a,k),edge(a,k+1),edge(b,k+1),edge(b,k),.02,.04,tone*(1.46 if abs(a[0])>.08 else 1))
            for end in (rings[0],rings[-1]):
                center=(u,h,v+end[0]*scale)
                for k in range(8):q(iron,edge(end,k),edge(end,k+1),center,center,.02,.02,5.07)
            box(iron,u,1.843,v,.031,.009,.009,3.44)
    x,z,w,d=wheels
    for j,r in enumerate((.473,.342)):
        u=x+.074-j*.155
        def rim(i,radius):
            a=i*tau/28
            return u-.061*cos(a),r+.028+r*cos(a)*radius,z+.093*j+r*sin(a)*radius
        for i in range(28):
            tube(oak,rim(i,1),rim(i+1,1),.036,.036,1.34,8)
            tube(iron,rim(i,1.072),rim(i+1,1.072),.014,.014,3.25,7)
            if i%2==0:rod(oak,rim(i,0),rim(i,1),.022,1.38,7)
        rod(iron,(u-.076,r+.028,z+.093*j),(u+.076,r+.028,z+.093*j),.078,3.94)
    # Forged eyes follow a closed oval. Alternate the link planes by 90 degrees.
    def eye(u,h,v,yaw,rx,ry,r):
        cs,sn=cos(yaw),sin(yaw)
        def surface(i,j):
            a,b=tau*i/20,tau*j/10
            radial=(rx+r*cos(b))*cos(a)
            return (u+cs*radial-sn*r*sin(b),h+(ry+r*cos(b))*sin(a),
                    v+sn*radial+cs*r*sin(b))
        for i in range(20):
            for j in range(10):
                a,b=tau*(i+.5)/20,tau*(j+.5)/10
                light=.79*sin(a)*cos(b)+.54*(cs*cos(a)*cos(b)-sn*sin(b))
                tone=3.12+1.86*light+2.49*max(light,0)**5
                q(iron,surface(i,j),surface(i+1,j),surface(i+1,j+1),surface(i,j+1),.01,.012,tone)
    box(oak,-5.292,2.012,z,.161,.173,.934,1.12)
    for n in range(3):
        v=z+(n-1)*.282
        u=-4.988+.016*n
        box(iron,-5.196,2.015,v,.038,.17,.122,2.41)
        for h in (1.96,2.072):
            boss(-5.177,h,v,1)
        bar([(-5.18,2.014,v),(u-.052,2.014,v),(u,1.986,v),(u+.044,2.002,v),
             (u+.06,2.056,v)],.018,3.87)
        count=(10,8,11)[n]
        for j in range(count):
            angle=1.24+j*pi/2+.24*sin(j*.64+n)
            eye(u,1.954-j*.081,v,angle,.035,.054,.012)
        h=1.954-(count-1)*.081
        if n==1:
            bar([(u,h-.035,v),(u,h-.112,v),(u,h-.156,v+.026),(u,h-.154,v+.064),
                 (u,h-.128,v+.082),(u,h-.099,v+.079)],.014,4.08)
        else:eye(u,h-.087,v,angle+pi/2,.055,.055,.013)
