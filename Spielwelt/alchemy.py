"""R8-2. Apothecary storage and workshop in local metres above T1."""
from math import sin,cos,tau,pi
from random import Random
from food import forms
from finishes import WALNUT as oak, LINEN as white, JADE as green, GOLD as amber, SANDSTONE as stone
from kitchen import kettle_hearth

def alchemy(room,box,tube,q,part,level):
    rod,profile,oval=forms(tube,q)
    rand=Random(8202).uniform
    steel,red=10,20
    def pos(it):return room['left']-it['x'],9.8-it['y']
    fire,bench,*shelves=room['furniture']
    x,z=pos(fire)
    kettle_hearth(x,z,fire['w'],fire['d'],box,tube,q,part,rand,'flameAlchemy',(z,level+.216,-x),(4.03,2.38))
    # A recessed firebrick lining catches light above the coals.
    for j in range(10):
        for i in range(5+j%2):
            left=max(-.75,-.75+.3*i-.15*(j%2))
            right=min(.75,-.45+.3*i-.15*(j%2))
            t=.42+.61*(1-j/10)*(1-abs(left+.15))
            box(1,x+(left+right)/2,.264+.176*j,z+.329,right-left-.008,.168,.026,t)
    profile(green,x,z,[(.995,.323),(.998,.001)],.72,28)
    # Glass is suggested by the rim, base and narrow reflections. The contents
    # have a separate silhouette and never require a transparent shader.
    def vessel(x,y,z,kind,r,h,color,tone,fill,face=0):
        powder=kind=='powder'
        flask=kind=='flask'
        test=kind=='tube'
        neck=1 if test else .30 if flask else .79 if powder else .40
        wall=[(0,.05),(.026,.65),(.06,.91),(.094,1)] if test else [(0,.87),(.034,.99),(.089,1)]
        wall+=([(1,1)] if test else [(.136,1),(.655,.30),(1,.30)] if flask else [(.69,1),(.756,.95),(.838,neck),(1,neck)])
        def radius(f):
            for (a,u),(b,v) in zip(wall,wall[1:]):
                if f<=b:return u+(v-u)*(f-a)/(b-a)
            return neck
        def at(a,f,scale=1):
            d=r*radius(f)*scale
            return x+cos(a)*d,y+h*f,z+sin(a)*d
        profile(white,x,z,[(y+h*f,r*u) for f,u in wall[:3]],1.37,16)
        body=[(.06,.91),(.094,1)] if test else [(.089,1)]
        body+=[(f,u) for f,u in wall if .10<f<fill]
        body.append((fill,radius(fill)))
        for (f,u),(g,v) in zip(body,body[1:]):
            for j in range(16):
                a=j*tau/16;b=(j+1)*tau/16
                q(color,at(a,f),at(b,f),at(b,g),at(a,g),.015,.015,tone*(.87+.22*cos(a-face+.6)))
        rr=r*radius(fill)
        if powder:
            profile(color,x,z,[(y+h*fill,rr),(y+h*(fill+.085),rr*.52),(y+h*(fill+.111),.001)],tone*1.14,16)
            for _ in range(11):
                a=rand(0,tau);d=rand(.14,.83)
                oval(color,x+rr*d*cos(a),y+h*(fill+.116*(1-d*d)),z+rr*d*sin(a),.004,.003,tone*rand(.91,1.3))
        else:
            profile(color,x,z,[(y+h*fill,rr),(y+h*fill+.003,rr*.93),(y+h*fill+.003,.0001)],tone*1.27,16)
        lip=r*neck
        profile(white,x,z,[(y+h-.009,lip),(y+h-.006,lip+.004),(y+h+.002,lip+.004),(y+h+.003,lip-.003),(y+h-.011,lip-.003)],1.89,16)
        # Discrete highlights follow the shoulder rather than crossing the neck.
        for offset,k in [(-1.48,1.21),(1.48,1.41),(-.58,2.38),(.91,1.58)]:
            a=face+offset
            rows=[f for f,u in wall if f>=.089]
            for f,g in zip(rows,rows[1:]):
                delta=(.062 if test else .041) / max(.45,radius(g))
                q(white,at(a-delta,f,1.019),at(a+delta,f,1.019),at(a+delta,g,1.019),at(a-delta,g,1.019),.01,.01,k)
        if not test:
            shoulder=.655 if flask else .838
            profile(white,x,z,[(y+h*shoulder,lip),(y+h*shoulder+.004,lip)],1.47,16)
        if flask or test:
            # Thin lipped glass, with an inner gleam along the liquid level.
            for j in range(6):
                a=face-.96+j*.21
                q(white,at(a,fill,1.016),at(a+.21,fill,1.016),at(a+.21,fill+.007,1.016),at(a,fill+.007,1.016),.01,.01,1.67)
            return
        profile(stone,x,z,[(y+h-.006,lip*.80),(y+h+.029,lip*.92),(y+h+.031,.001)],.81,10)
        # Parchment label, wax mark and short ink strokes on the front.
        for j in range(5):
            a=face-.59+.236*j
            q(white,at(a,.182,1.031),at(a+.236,.182,1.031),at(a+.236,.414,1.031),at(a,.414,1.031),.09,.04,1.42)
        for f,b,m in [(.33,.31,red),(.264,.21,oak)]:
            q(m,at(face-b,f,1.049),at(face+b,f,1.049),at(face+b,f+.022,1.049),at(face-b,f+.022,1.049),.03,.01,.79)

    x,z=pos(bench);w,d=bench['w'],bench['d']
    for s in (-1,1):
        for t in (-1,1):
            u,v=x+s*(w/2-.117),z+t*(d/2-.109)
            box(oak,u,.405,v,.109,.81,.106,1.17)
            box(steel,u,.073,v,.119,.146,.114,2.19)
            box(steel,u,.731,v,.119,.058,.114,2.7)
        box(oak,x,.718,z+s*(d/2-.103),w-.2,.152,.066,1.07)
        box(oak,x+s*(w/2-.12),.225,z,.072,.077,d-.15,1.21)
    box(oak,x,.224,z,w-.19,.087,.09,1.14)
    for i in range(4):box(oak,x,.823,z+(i-1.5)*d/4,w,.084,d/4-.003,1.28+.09*(i%3))
    for j in range(3):
        a=x+(j-1)*.719
        box(oak,a,.715,z+.362,.695,.13,.057,1.28)
        rod(steel,(a,.715,z+.379),(a,.715,z+.424),.016,3.98)
        oval(amber,a,.715,z+.426,.031,.028,1.12)
    base=.865
    rack,flasks=map(pos,room['items'][:2])
    a,b=rack
    box(oak,a,base+.019,b,.624,.038,.164,.88)
    for side in (-1,1):
        box(oak,a+side*.293,base+.119,b,.038,.217,.151,1.29)
        box(oak,a,base+.185,b+side*.046,.59,.033,.031,1.36)
    for i in range(7):
        box(oak,a+(i-3)*.088,base+.185,b,.019,.033,.086,1.25)
    for i,(m,k) in enumerate([(green,1.39),(amber,1.32),(red,.93),(steel,4.27),(green,.91),(amber,1.79)]):
        vessel(a+(i-2.5)*.088,base+.038,b,'tube',.026,.31,m,k,[.48,.65,.41,.69,.32,.54][i],pi/2)
    a,b=flasks
    for u,v,r,h,m,k,f in [(.202,-.081,.116,.346,green,1.34,.392),(-.044,.088,.096,.261,red,.87,.314),(-.221,-.096,.089,.294,amber,1.4,.527)]:
        vessel(a+u,base,b+v,'flask',r,h,m,k,f,pi/2)
    # Pestle, mortar and a small residue on the work surface.
    a,b=x-.972,z+.037
    profile(stone,a,b,[(base,.089),(.902,.112),(.929,.101),(1.041,.156),(1.058,.151),(1.06,.126),(.954,.068),(.948,.001)],1.13,18)
    rod(stone,(a+.026,.977,b),(a-.158,1.218,b+.048),.031,.93,10)
    oval(stone,a+.026,.977,b,.042,.04,.96)
    for _ in range(32):
        u,v=a+rand(.058,.222),b+rand(.085,.218)
        r=rand(.002,.009)
        q(amber,(u-r,.867,v),(u,.867,v+r),(u+r,.867,v),(u,.867,v-r),.02,.02,rand(.89,1.36))

    for idx,shelf in enumerate(shelves):
        x,z=pos(shelf);w,d=shelf['w'],shelf['d']
        sign=1 if idx else -1
        box(oak,x-sign*(w/2-.014),1.02,z,.028,1.99,d,.66)
        for s in (-1,1):
            box(oak,x,1.01,z+s*(d/2-.032),w,2.02,.064,1.08)
            box(steel,x+sign*.199,.174,z+s*(d/2-.032),.016,.225,.069,2.9)
        for j in range(5):
            y=.163+.452*j
            box(oak,x,y,z,w+.023,.055,d+.019,1.26)
            if j==4:continue
            count=3 if (idx+j)%2 else 4
            colors=[(amber,1.45),(green,1.52),(white,1.33),(red,.76),(steel,4.4)]
            for i in range(count):
                u=x+sign*rand(.01,.069)
                v=z+(i-(count-1)/2)*.883/count+rand(-.011,.011)
                m,k=colors[(j*3+i+idx)%len(colors)]
                vessel(u,y+.028,v,'powder' if not idx else 'bottle',rand(.068,.086) if not idx else rand(.056,.076),rand(.18,.263) if not idx else rand(.233,.348),m,k,rand(.426,.636),0 if idx else pi)
