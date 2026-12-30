"""R3 and its passage to R4, in local coordinates of the eastern wing."""
import masonry
from floors import floor as lay_floor
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,tau,pi
from random import Random

def kitchen(room,box,tube,q,part):
    tile,stone,oak,bark,leaf,iron,red=1,3,4,5,7,10,20
    rng=Random(139)
    rand=rng.uniform
    from food import forms
    rod,profile,oval=forms(tube,q)
    # Continuous stone floors, ceiling joists and wall openings. R4 only opens to R3.
    box(stone,0,-.08,8,11,.12,4.02,.54)
    from rooms import rooms
    lay_floor(room,box)
    lay_floor(rooms['R4'],box)
    for _ in range(128):rand(.84,1.18)
    for side in (-1,1):
        box(masonry.PORTAL,0,1.06,8+side*.51,.46,2.12,.12,1.16)
    box(masonry.PORTAL,0,2.17,8,.46,.115,1.14,1.18)
    box(oak,0,2.60,8,10.94,.18,4.02,.97)
    for i in range(-4,5):box(oak,i*1.15,2.425,8,.139,.18,4,.76)
    for side in (-1,1):
        if side>0:box(stone,side*5.5,1.24,8,.21,2.52,4.02,.95)
        box(stone,0,1.24,8+side*1.231,.4,2.52,1.538,.86)
    box(stone,0,2.32,8,.4,.4,.92,.89)
    for a,b in [(-5.41,2.49),(3.81,5.41)]:
        box(stone,(a+b)/2,1.25,5.96,b-a,2.5,.08,.88)
    box(stone,3.15,2.32,5.96,1.32,.36,.08,.9)
    box(masonry.GRANITE,3.15,-.06,5.94,1.32,.1,.59,.95)
    def wall_courses(a,b,low,n,z):
        for j in range(n):
            x=a
            while x<b-.001:
                end=min(x+rand(.4,.8),b)
                if end>b-.28:end=b
                box(stone,(x+end)/2,low+(j+.5)*.25,z+rand(-.008,.008),end-x-.009,.24,.14,rand(.91,1.19),2.4)
                x=end
    box(stone,0,1.25,10.144,10.94,2.54,.094,.54)
    for a,b in [(-5.4,-4.6),(-4.1,-1.5),(-1,.999),(1.5,4.1),(4.6,5.4)]:
        wall_courses(a,b,0,10,10.066)
    for x in (-4.35,-1.25,1.25,4.35):
        wall_courses(x-.25,x+.25,0,3,10.066)
        wall_courses(x-.25,x+.25,2,2,10.066)
        for side in (-1,1):box(masonry.WINDOW,x+side*.298,1.37,9.951,.09,1.216,.149,1.11)
        for y in (.73,2):box(masonry.WINDOW,x,y,9.947,.78,.115,.26,1.41)
        for y in (1.14,1.61):box(iron,x,y,9.995,.52,.027,.039,2.3)
        box(oak,x,1.37,9.99,.037,1.2,.06,1.13)
    for item in room['furniture']:
        name=item['name']
        x=room['left']-item['x'];z=9.8-item['y']
        w,d=item['w'],item['d']
        if name=='Kamin mit Kessel':
            kettle_hearth(x,z,w,d,box,tube,q,part,rand,'flame',(-z,.216,x))
        elif name=='Arbeitstisch':
            # A shallow wooden bowl, root vegetables and striped table linen.
            u=x+.486
            box(LINEN,u,.925,z,.576,.006,.748,1.44)
            for side in (-1,1):
                for i in (0,1):box(20,u+side*(.21+.034*i),.929,z,.014,.002,.747,.67)
            profile(WALNUT,u,z,[(.93,.11),(.983,.17),(1.087,.226),(1.092,.204),(.995,.139),(.969,.001)],1.56,24)
            for i in range(6):
                a=tau*i/6
                oval(leaf if i%2 else tile,u+.122*cos(a),1.074,z+.123*sin(a),.067,.075,1.39 if i%2 else 1.33)
                rod(bark,(u+.122*cos(a),1.14,z+.123*sin(a)),(u+.13*cos(a),1.16,z+.13*sin(a)),.006,1.24,6)
            for j in range(5):box(oak,x,.884,z+(j-2)*d/5,w,.075,d/5-.004,1.31+j*.042,1.7)
            for s in (-1,1):
                box(oak,x+s*(w/2-.057),.709,z,.064,.26,d-.044,.91)
                for v in (-1,1):
                    a=x+s*(w/2-.079);b=z+v*(d/2-.08)
                    box(WALNUT,a,.407,b,.098,.816,.098,1.04)
                    box(oak,a,.119,b,.125,.09,.125,.83)
            box(oak,x,.71,z+.345,w-.09,.25,.07,.87)
            for i in range(2):
                cx=x+(.48 if not i else -.48)
                with part('drawer'+str(i),(-z,.7,cx)):
                    box(oak,cx,.604,z-.09,.808,.035,.555,.94)
                    for s in (-1,1):
                        box(oak,cx+s*.398,.69,z-.087,.027,.16,.544,1.06)
                    box(oak,cx,.719,z-.37,.864,.223,.037,1.33)
                    box(oak,cx,.681,z+.186,.812,.14,.026,.81)
                    rod(iron,(cx,.714,z-.391),(cx,.714,z-.463),.031,2.6)
                    oval(iron,cx,.714,z-.465,.048,.045,2.6)
                    for k in range(5):
                        a=cx+(k-2)*.145
                        rod(oak,(a,.654,z-.29),(a,.654,z-.14),.018,1.55)
                        rod(iron,(a,.654,z-.155),(a,.654,z+.046),.008,3.04)
                        if i==0 and k<2:
                            box(iron,a+.017,.662,z-.043,.047,.009,.203,5.63)
                            q(iron,(a-.006,.666,z+.056),(a+.041,.666,z+.056),(a+.041,.666,z+.112),(a+.039,.666,z+.11),.1,.1,3.2)
                        elif not i:
                            box(iron,a,.655,z+.031,.056,.01,.021,4.7)
                            for t in (-1,0,1):rod(iron,(a+t*.022,.655,z+.037),(a+t*.022,.655,z+.111),.004,5.45,6)
                        elif k<3:
                            profile(iron,a,z+.072,[(.627,.002),(.64,.044),(.664,.061),(.67,.061),(.67,.054),(.65,.039),(.636,.001)],4.91,12)
                        else:oval(oak,a,.657,z+.052,.042,.014,1.84,1.68)
        else:
            from contextlib import nullcontext
            with part('questShelf',(-z,1,x)) if name=='Gemüseregal' else nullcontext():
                for v in (-1,1):box(WALNUT,x,1.013,z+v*(d/2-.026),w,2.03,.052,1.09)
                for y in (.24,.77,1.35,1.98):
                    if name=='Fleischregal' and y==1.35:continue
                    box(oak,x,y,z,w,.055,d,1.27)
                if name=='Vorratsregal':
                    for i in range(4):
                        y=.8 if i<2 else .27
                        a=z+(.31 if i%2 else -.31)
                        profile(LINEN,x,a,[(y,.139),(y+.075,.17),(y+.304,.151),(y+.38,.119),(y+.406,.13),(y+.408,.104)],1.57,14)
                        oval(stone,x,y+.398,a,.113,.03,2.11 if i%2 else 1.77)
                    for i in range(5):
                        a=z+(i-2)*.22
                        profile(tile,x,a,[(1.38,.066),(1.43,.094),(1.57,.087),(1.591,.063),(1.63,.068)],2.21)
                        tube(bark,(x,1.561,a),(x,1.579,a),.089,.088,1.27)
                        # Flared lip and tied cover on the honey crock.
                        tube(stone,(x,1.628,a),(x,1.666,a),.086,.059,1.86,14)
                        rod(oak,(x,1.63,a),(x,1.668,a),.08,1.74)
                        tube(bark,(x,1.59,a),(x,1.611,a),.074,.074,2.3)
                elif name=='Fleischregal':
                    rod(iron,(x,1.87,z-d/2),(x,1.87,z+d/2),.016,2.2)
                    for i in range(5):
                        a=z-.48+i*.195
                        rod(iron,(x,1.87,a),(x,1.762,a),.007,2)
                        if i<3:
                            for k in range(3):
                                oval(tile,x,1.638-.207*k,a,.054,.107,.89+.12*i)
                                tube(bark,(x,1.522-.207*k,a),(x,1.541-.207*k,a),.014,.014,2.4)
                        else:
                            profile(tile,x,a,[(1.155,.001),(1.19,.084),(1.36,.129),(1.526,.115),(1.68,.041),(1.77,.035)],1.38,16,.68)
                            tube(bark,(x,1.67,a),(x,1.707,a),.053,.052,2.4)
                else:
                    for side in (-1,1):
                        rod(iron,(x-.03,.105,z+.41*side),(x+.03,.105,z+.41*side),.103,1.9,14)
                    with part('questCrates',(-z,1,x)):
                        for level in (.28,.81,1.39):
                            for edge in (-1,1):
                                box(oak,x+edge*.172,level+.058,z,.023,.113,.932,1.17)
                                box(oak,x,level+.058,z+edge*.465,.34,.113,.019,1.14)
                        for h in (.28,.81,1.39):
                            for i in range(8):
                                a=z+rand(-.42,.42);b=x+rand(-.08,.08)
                                if h<.5:oval(stone,b,h+.076,a,.076,.073,1.59)
                                elif h<1:
                                    tube(tile,(b-.17,h+.049,a),(b+.108,h+.062,a),.009,.049,1.94)
                                    for j in range(3):tube(leaf,(b+.1,h+.062,a),(b+.17,h+.18,a+.05*(j-1)),.021,.001,2.33)
                                else:oval(leaf,b,h+.094,a,.108,.107,1.18)
                            box(oak,x+w/2,h+.043,z,.024,.088,d,.98)


def kettle_hearth(x,z,w,d,box,tube,q,part,rand,flame_name,pivot,flame_tone=(6.25,3.98)):
    from food import forms
    rod,profile,oval=forms(tube,q)
    tile,stone,bark,iron,red=1,3,5,10,20
    # Hearth, smoke-darkened back, two stone jambs and a heavy lintel.
    box(stone,x,.085,z,w,.18,d,1.23)
    box(iron,x,1.07,z+.395,w-.18,1.89,.103,.38)
    for s in (-1,1):
        box(stone,x+s*.866,1.049,z,.223,1.78,.872,.73)
        for i in range(7):
            box(stone,x+s*.866,.306+i*.258,z,.243,.249,.904,rand(1.15,1.47))
        box(stone,x+s*.866,1.916,z,.3,.13,.98,1.43)
    box(stone,x,2.073,z,2.01,.22,.93,1.3)
    box(stone,x,2.211,z,2.12,.085,1.018,1.56)
    rod(iron,(x-.85,1.804,z),(x+.85,1.804,z),.033,2.23)
    for k in range(6):
        def link(i):
            a=i*tau/10
            return (x+(.023 if k%2 else .009)*cos(a),1.78-k*.055+.039*sin(a),z+(.009 if k%2 else .023)*cos(a))
        for i in range(10):rod(iron,link(i),link(i+1),.006,2.6,6)
    def handle(j):return (x+.39*cos(j*pi/24),1.076+.424*sin(j*pi/24),z)
    for i in range(24):tube(iron,handle(i),handle(i+1),.016,.016,2.68,9)
    profile(iron,x,z,[(.648,.001),(.662,.18),(.72,.305),(.81,.37),(.96,.395),(1.11,.354),(1.15,.365),(1.15,.33),(1.098,.321),(.99,.33),(.99,.001)],2.48,32)
    for y,r in [(.805,.377),(1.104,.364),(1.139,.374)]:
        tube(iron,(x,y,z),(x,y+.018,z),r,r,4.27,32)
    for sign in (-1,1):
        oval(iron,x+sign*.382,1.08,z,.042,.041,2.95)
        for j in range(3):
            rod(bark,(x-.62,.237+j*.069,z+sign*.29),(x+.56,.253+j*.07,z+sign*.1),.061,.61)
    for i in range(32):
        a=x+rand(-.65,.65);b=z+rand(-.34,.34)
        oval(red,a,.21,b,.075,rand(.035,.081),rand(1.45,3.1))
    for j in range(6):
        a=x-.59+j*.234
        rod(bark,(a,.228,z-.365),(a+.06,.243,z+.32),.054,.72)
    for k in range(5):
        with part(flame_name+str(k),pivot):
            for j in range(7):
                a=x+rand(-.62,.62);b=z+rand(-.29,.29)
                h=rand(.36,.73) if abs(a-x)>.36 else rand(.21,.46)
                for j in range(9):
                    def point(i,f):
                        r=(1-f)*.107*(1+.37*sin(f*pi*2))
                        return a+r*cos(tau*i/9)+.045*sin(f*4+k),.228+h*f,b+r*sin(tau*i/9)
                    for m in range(5):
                        v=m/5;V=(m+1)/5
                        q(tile,point(j,v),point(j+1,v),point(j+1,V),point(j,V),.01,.01,flame_tone[0]-flame_tone[1]*v,.825,.77)
