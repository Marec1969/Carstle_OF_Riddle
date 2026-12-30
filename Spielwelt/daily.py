"""Small fittings and traces of work, in each room's local coordinates."""
from math import cos,sin,pi,tau
from random import Random
from food import forms
from finishes import LINEN,STRAW,WALNUT

def light_points(room):
    return [(room['left']-l['x'],l['base']+.34,9.8-l['y'])
            for l in room['lights'] if l['mount']!='Laterne']

def daily(key,room,box,tube,q):
    rng=Random(401+int(key[1:].replace('-','')))
    rand=rng.uniform
    rod,profile,oval=forms(tube,q)
    clay,cord,iron=1,5,10
    left=room['left']
    for lamp in room['lights']:
        x,y,z=left-lamp['x'],lamp['base'],9.8-lamp['y']
        lantern=lamp['mount']=='Laterne'
        if lamp['mount'] in ('Altar','Arbeitsbank'):
            profile(iron,x,z,[(y-.005,.077),(y+.006,.081),(y+.021,.048)],2.97,16)
        if lamp['mount']=='Trennwand':
            box(iron,x+.306,y,z,.04,.282,.112,2.51)
            rod(iron,(x+.31,y-.055,z),(x,y-.055,z),.018,3.27)
            rod(iron,(x,y-.055,z),(x,y+.03,z),.021,3.82)
            rod(iron,(x+.31,y-.116,z),(x+.035,y-.049,z),.011,2.84)
        if lamp['mount']=='Seitenwand':
            box(iron,x-.194,y,z,.04,.282,.112,2.51)
            rod(iron,(x-.19,y-.055,z),(x,y-.055,z),.018,3.27)
            rod(iron,(x,y-.055,z),(x,y+.03,z),.021,3.82)
            rod(iron,(x-.185,y-.116,z),(x-.035,y-.049,z),.011,2.84)
        if lamp['mount'] in ('Wand','Ofen','Hofwand'):
            # Forged backplate and curled supporting arm.
            depth=.241 if lamp['mount']=='Ofen' else lamp['y']+.19
            if lamp['mount']=='Hofwand':depth=lamp['y']-3.79
            box(iron,x,y+.022,z+depth,.113,.292,.034,2.38)
            for h in (-.092,.133):
                oval(iron,x,y+h,z+depth-(.023 if depth>0 else -.023),.014,.013,4.89)
            rod(iron,(x,y-.061,z+depth),(x,y-.061,z),.019,2.92)
            rod(iron,(x,y-.061,z),(x,y+.03,z),.021,3.54)
            rod(iron,(x,y-.103,z+depth),(x,y-.063,z+(.014 if depth>0 else -.014)),.012,2.71)
        profile(iron,x,z,[(y,.001),(y+.002,.081),(y+.023,.084),(y+.048,.04),(y+.058,.027),
             (y+.112,.019),(y+.125,.035),(y+.135,.086),(y+.156,.09),(y+.157,.078),(y+.146,.03)],3.31,20)
        profile(STRAW,x,z,[(y+.062,.024),(y+.093,.028),(y+.101,.02)],1.46,16)
        top=y+(.24 if lantern else .307)
        profile(STRAW,x,z,[(y+.146,.033),(top-.013,.032),(top,.034),(top+.002,.025),(top-.007,.003)],1.32 if not lantern else 1.77,20)
        for i in range(9):
            a=i*tau/9;h=rand(.009,.051)
            oval(STRAW,x+.032*cos(a),top-h,z+.032*sin(a),.005,h,1.58)
        rod(iron,(x,top-.006,z),(x+.002,top+.018,z),.003,.81,6)
        if lantern:
            for i in range(4):
                u=x+.048*(1 if i%2 else -1);v=z+.048*(1 if i>1 else -1)
                rod(iron,(u,y+.021,v),(u,y+.326,v),.006,2.79,7)
            profile(iron,x,z,[(y+.313,.096),(y+.335,.097),(y+.397,.038),(y+.416,.034),(y+.417,.001)],3.53)
            for i in range(12):
                def handle(j):return (x+.057*cos(j*pi/12),y+.409+.066*sin(j*pi/12),z)
                tube(iron,handle(i),handle(i+1),.005,.005,3.14)
        else:
            profile(clay,x,z,[(top+.011,.002),(top+.021,.014),(top+.041,.016),(top+.069,.008),(top+.093,.0002)],5.72,12)
            oval(STRAW,x,top+.029,z-.009,.009,.019,5.4)
    def cup(x,y,z,scale):
        profile(clay,x,z,[(y+a*scale,b*scale) for a,b in [(0,.048),(.017,.056),(.081,.069),(.151,.049),(.157,.056),(.172,.054),(.172,.041),(.093,.046),(.091,.001)]],1.22,18)
        for i in range(12):
            def p(j):
                a=j*pi/12
                return x+scale*(.056+.047*sin(a)),y+scale*(.089+.048*cos(a)),z
            tube(WALNUT,p(i),p(i+1),.009*scale,.009*scale,1.31)
        rod(iron,(x,y+.125*scale,z),(x,y+.131*scale,z),.061*scale,2.58)
    def dust(x,y,z,w,d,count,m,t,r):
        for _ in range(count):
            u=x+rand(-w,w);v=z+rand(-d,d)
            a=rand(.18,1)*r;b=a*rand(.26,.86)
            h=y+rand(.0002,.0019)
            q(m,(u-a,h,v),(u,h,v-b),(u+a,h,v+.002),(u,h,v+b),.03,.02,t*rand(.73,1.14))
    if key=='R1':
        cup(left-1.947,.762,8.225,.94)
        oval(clay,left-.91,.991,9.44,.199,.082,1.82,.64)
        for j in range(3):
            u=left-.91+(j-1)*.067
            rod(STRAW,(u-.018,1.066-.011*abs(j-1),9.398),(u+.018,1.066-.011*abs(j-1),9.483),.008,1.55)
        dust(left-1.17,.931,9.46,.133,.119,44,STRAW,1.08,.014)
    if key=='R2':
        x=left-.61
        for layer in range(3):
            for i in range(28):
                def coil(j):
                    a=tau*j/28
                    return (x+.192*cos(a),.028+layer*.034,7.835+.132*sin(a))
                tube(cord,coil(i),coil(i+1),.019,.019,1.91,7)
    if key=='R3':
        cup(left-3.525,.922,7.85,1.37)
        dust(left-3.3,.922,7.815,.154,.143,48,STRAW,1.14,.011)
    if key=='R4':
        for _ in range(73):
            u=left-rand(1.71,3.5);v=rand(8.92,9.31)
            oval(STRAW,u,.003,v,.008,.006,1.53,1.46)
    if key=='R5':
        x=left-3.76
        for i in range(11):
            a=x+rand(-.618,.613);b=7.09+rand(-.253,.254)
            dust(a,.907,b,.097,.073,66,LINEN,1.64,.017)
        for i in range(4):
            for j in range(25):
                u=x+.329+.072*cos(j*.053+i*.03)
                v=6.91+j*.006
                dust(u+i*.017,.908,v,.008,.009,3,LINEN,1.86,.009)
        dust(x,-.003,7.671,.57,.13,160,LINEN,1.26,.012)
    if key=='R6':
        u=left-.47;v=9.173
        profile(clay,u,v,[(.132,.034),(.142,.044),(.223,.041),(.247,.019),(.276,.021),(.28,.001)],.99,14)
        rod(WALNUT,(u,.269,v),(u,.293,v),.014,1.46)
    # Settled dust stays along wall edges, clear of the main walking path.
    for side in (-1,1):
        u=left-room['width']/2+side*(room['width']/2-.171)
        dust(u,-.003,8,.112,1.47,114,cord,1.15,.027)
    # Curved threads in upper corners, with an irregular, incomplete outer edge.
    for side in ([1,-1] if key in ('R2','R4','R7') else [-1]):
        u=left-.048 if side==1 else left-room['width']+.048
        v=9.94
        length=rand(.32,.54)
        def web(a,f):
            return u-side*length*sin(a)*f,2.486-length*.81*cos(a)*f,v-.087*f*sin(2*a)
        def thread(a,b):
            tube(LINEN,a,b,.002,.00165,.96,4)
        for j in range(7):
            angle=j*pi/12
            thread(web(angle,0),web(angle,1))
            if j:
                for f in (.22,.396,.61,.81,1):
                    if rng.random()<.14:continue
                    p=web(angle-pi/24,f*.93)
                    thread(web(angle-pi/12,f),p)
                    thread(p,web(angle,f))
