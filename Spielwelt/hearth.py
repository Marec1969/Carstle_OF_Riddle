"""R5-1. Draped textiles, upholstered chairs and open hearth in upper-floor metres."""
from math import sin,cos,tau,pi
from random import Random
from food import forms
from finishes import WALNUT as oak, LINEN as cream, STRAW as gold, OLIVE as moss

def hearth(room,box,tube,q,part,level,hall_id=None):
    rod,profile,oval=forms(tube,q)
    rand=Random(5501+(hall_id or 0)).uniform
    wine,iron,stone=20,10,3
    def center(it):return room['left']-it['x'],9.8-it['y']
    fireplace,*seats=room['furniture']
    x,z=center(fireplace)
    box(stone,x,.077,z,1.84,.154,.96,1.17)
    box(iron,x,.76,z+.361,1.52,1.21,.078,.38)
    for j in range(8):
        for i in range(6):
            u=(i-2.5)*.24+.086*(j%2)
            box(1,x+u,.219+j*.139,z+.313,.235,.133,.036,.43+.62*(1-abs(u))*(1-j/9))
    for s in (-1,1):
        a=x+s*.756
        for i in range(5):
            box(stone,a,.255+i*.204,z+.042,.278,.201,.75,rand(.82,1.06))
        for h,w in [(.199,.33),(1.122,.317),(1.209,.361)]:
            if hall_id==0 and s==1 and h==1.209:
                box(stone,a-.063,h,z+.028,w-.126,.083,.786,1.24)
                box(stone,a+.116,h,z+.137,.123,.083,.568,.93)
            else:box(stone,a,h,z+.028,w,.083,.786,1.24)
        profile(stone,a,z-.34,[(.231,.103),(.32,.08),(.389,.065),(1.012,.067),(1.123,.111)],1.26,12)
        for h in (.28,1.074):rod(gold,(a,h,z-.34),(a,h+.016,z-.34),.097,1.24)
        for i in range(2):
            u=x+s*(.375+i*.033)
            rod(iron,(u,.204,z-.331),(u,.239,z+.25),.023,2.1)
            rod(iron,(u,.158,z-.328),(u,.399,z-.328),.023,2.91)
            oval(gold,u,.395,z-.328,.03,.046,1.56)
    for i in range(9):
        a=(i-4)*.151
        h=1.194-.124*(i-4)**2/16
        box(stone,x+a,(1.39+h)/2,z+.03,.147,1.39-h,.72,1.36 if i==4 else 1.05)
    box(oak,x,1.413,z,1.84,.094,.864,1.17)
    box(gold,x,1.369,z-.427,1.764,.018,.02,1.45)
    # Receding plaster hood.
    for i in range(8):
        f=i/8
        box(stone,x,1.519+i*.119,z+.187+f*.08,1.27-.49*f,.117,.446-.155*f,1.12-.19*f)
    for j in range(3):
        rod(5,(x-.51,.248+.055*j,z-.237+j*.158),(x+.492,.25+.034*j,z-.186+.104*j),.082,.55)
    for i in range(26):
        oval(wine,x+rand(-.51,.51),.174,z+rand(-.29,.21),.056,rand(.024,.068),rand(.82,1.92))
    for k in range(5):
        name,pivot=('flame'+str(k+5),(-x,level+.211,-z)) if hall_id is None else ('flameHall'+str(5*hall_id+k),(x,level+.211,z))
        with part(name,pivot):
            for _ in range(4):
                u=rand(-.451,.451)
                v=rand(-.171,.139)
                height=rand(.31,.77)*(1-.65*abs(u))
                def p(i,f):
                    a=i*tau/8
                    r=.098*(1-f)*(.96+.29*sin(f*tau))
                    return x+u+r*cos(a)+.057*sin(f*5+k),.234+height*f,z+v+r*sin(a)
                for i in range(8):
                    for j in range(6):
                        f=j/6
                        q(1,p(i,f),p(i+1,f),p(i+1,f+1/6),p(i,f+1/6),.01,.01,4.12-2.77*f,.825,.77)

    if hall_id is not None:return
    # A softly rounded cushion with a stitched welt, turned towards the hearth.
    for seat in seats:
        cx,cz=center(seat)
        a=.57 if cx>x else -.57
        def pos(u,h,v):return cx+u*cos(a)+v*sin(a),h,cz+u*sin(a)-v*cos(a)
        def cushion(u,h,v,w,b,d,m,t,tilt=0):
            def curve(n):return (1 if n>=0 else -1)*abs(n)**.59
            def pt(i,j):
                lat=pi*(j/12-.5)
                height=b*curve(sin(lat))
                r=curve(cos(lat))
                return pos(u+w*r*curve(cos(i*tau/32)),h+height,v+d*r*curve(sin(i*tau/32))+height*tilt)
            for i in range(32):
                for j in range(12):
                    q(m,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),.031,.04,t*(.67+.041*j+.096*cos(i*tau/32)))
                tube(gold,pt(i,6),pt(i+1,6),.004,.004,1.38,5)
        for s in (-1,1):
            for t in (-1,1):
                u,_,v=pos(s*.322,0,t*.313)
                profile(oak,u,v,[(.008,.051),(.057,.062),(.119,.038),(.216,.069)],1.12,12)
            cushion(s*.37,.422,.012,.097,.238,.398,wine,.68)
            cushion(s*.358,.667,.003,.121,.113,.405,wine,.9)
            cushion(s*.353,.932,.253,.107,.316,.143,wine,.74,.15)
        cushion(0,.248,0,.423,.127,.416,wine,.53)
        cushion(0,.44,-.061,.34,.134,.372,wine,.89)
        cushion(0,.868,.314,.412,.532,.119,wine,.76,.14)
        for i in range(5):
            for j in range(3):
                u,v,h=pos((i-2)*.128,.856+j*.154,.191+j*.025)
                oval(gold,u,v,h,.015,.015,1.38)
        cushion(.031,.731,.073,.246,.197,.101,cream,1.13,.27)

    # Field, border and medallion follow the folds of each woven surface.
    def weave(point,w,h,base):
        def patch(m,l,u,v,a,b,t):
            q(m,point(u-a,v-b,l),point(u+a,v-b,l),point(u+a,v+b,l),point(u-a,v+b,l),.09,.074,t)
        def diamond(m,l,u,v,a,b,t):
            # Split the embroidery at each pleat so it stays on the cloth.
            n=max(1,int(a*64/w)+1)
            for i in range(-n,n):
                left,right=i/n,(i+1)/n
                lo,hi=u+left*a,u+right*a
                b0,b1=b*(1-abs(left)),b*(1-abs(right))
                q(m,point(lo,v-b0,l),point(hi,v-b1,l),point(hi,v+b1,l),point(lo,v+b0,l),.06,.08,t)
        for i in range(48):
            u=w*((i+.5)/48-.5)
            patch(base,0,u,0,w/96,h/2,.67+.092*sin(i*.88)+.033*sin(i*2.7))
            for s in (-1,1):
                patch(gold,.003,u,s*(h/2-.053),w/96,.012,1.47)
                patch(gold,.004,u,s*(h/2-.136),w/96,.006,1.26)
                if i%2 and 3<=i<=45:diamond(cream,.005,u,s*(h/2-.094),w*.017,.023,1.28)
        for s in (-1,1):
            for a in (.052,.137):patch(gold,.005,s*(w/2-a),0,.009,h/2-.052,1.38)
            for i in range(13):
                diamond(gold,.006,s*(w/2-.094),(i-6)*(h-.38)/12,.023,.034,1.52)
        # Repeated small diamonds and a curling vine around the central rosette.
        for j in range(3):
            u=(j-1)*w*.261
            for i in range(17):
                v=(i-8)*(h-.45)/16
                a=u+.054*sin(i*.76)
                diamond(gold,.012,a,v,.024,.044,1.56)
                if i%2:diamond(cream,.014,a+.055*cos(i*pi/2+.5),v,.039,.023,1.27)
        for j in range(16):
            a=tau*j/16
            diamond(gold,.019,.222*cos(a),.265*sin(a),.048,.052,1.56)
        for j,m in enumerate([gold,oak,cream,wine,gold]):
            diamond(m,.025+j*.004,0,0,.22-.04*j,.269-.047*j,1.56 if m==gold else .98)
    rug=room['rug']
    rx,rz=center(rug)
    w,d=rug['w'],rug['d']
    box(oak,rx,.007,rz,w,.014,d,1.01)
    weave(lambda u,v,l:(rx+u,.016+l*.65,rz+v),w,d,wine)
    for s in (-1,1):
        for i in range(65):
            v=rz+(i-32)*d/66
            tube(cream,(rx+s*w/2,.018,v),(rx+s*(w/2+rand(.047,.088)),.008,v+rand(-.009,.009)),.007,.005,1.24,5)
    for art in room['hangings']:
        wall,w=art['wall'],art['w']
        def point(u,v,l):
            fold=u*48/w
            j=int(fold//1)
            depth=.229+.018*((1-fold+j)*cos(13*pi*j/48)+(fold-j)*cos(13*pi*(j+1)/48))+l
            if wall=='court':return room['left']-art['offset']+u,1.45+v,6.0+depth
            return (5.4-depth if wall=='left' else .2+depth),1.45+v,9.8-art['offset']+u
        rod(oak,point(-w/2-.041,.791,0),point(w/2+.041,.791,0),.027,1.22)
        weave(point,w,1.54,wine if wall!='court' else moss)
        for i in range(42):
            u=w*((i+.5)/42-.5)
            tube(gold,point(u,-.76,0),point(u,-rand(.812,.857),0),.007,.005,1.38,5)
    for off in room['outer']:
        u=room['left']-off
        rod(oak,(u-.536,2.171,9.553),(u+.536,2.171,9.553),.025,1.38)
        for s in (-1,1):
            def cloth(i,j):
                a=i/18
                f=j/22
                gather=sin(pi*f**.67)**4
                return u+s*(.451-(.394-.297*gather)*a),.212+1.958*f+.027*sin(a*16)*(1-f),9.53+.053*cos(a*25)-.093*sin(pi*f)
            for i in range(18):
                for j in range(22):
                    q(gold if j==8 else wine,cloth(i,j),cloth(i+1,j),cloth(i+1,j+1),cloth(i,j+1),.04,.06,1.51 if j==8 else .67+.24*cos((i+.5)*25/18))
