"""R1-1. Furnishings in metres above the upper floor."""
import masonry
from floors import floor as lay_floor
from math import sin,cos,tau,pi,sqrt
from random import Random
from finishes import WALNUT,LINEN,STRAW
from food import forms
from daily import daily

def bedroom(room,level,worldbox,worldtube,worldquad,part):
    def up(p):return p[0],p[1]+level,p[2]
    def box(m,x,y,z,*args):worldbox(m,x,y+level,z,*args)
    def tube(m,a,b,*args):worldtube(m,up(a),up(b),*args)
    def q(m,a,b,c,d,*args):worldquad(m,up(a),up(b),up(c),up(d),*args)
    rod,profile,oval=forms(tube,q)
    wood,steel,cloth,gold,linen,stone=WALNUT,10,20,STRAW,LINEN,3
    rand=Random(275).uniform
    left=room['left']
    cx=left-room['width']/2
    if room['name']=='Burgkapelle':
        from chapel import chapel
        return chapel(room,box,tube,q)
    if room['name']=='Rittersaal':
        from knights import knights
        return knights(room,box,tube,q,part,level)
    if room['name']=='Ballsaal':
        from ballroom import ballroom
        return ballroom(room,box,tube,q,part,level)
    box(wood,cx,-.09,8,5.48,.13,4.02,.56)
    lay_floor(room,box)
    for _ in range(22):rand(.85,1.18)
    box(4,cx,2.565,8,5.6,.128,4.02,.76)
    for i in range(5):box(wood,cx+(i-2)*1.12,2.427,8,.122,.152,4,.85)
    for side in (-1,1):
        x=cx+side*2.7
        passage=room['passages'][0 if side==1 else 1]
        if passage=='T2':passage=None  # The off-axis portal is cut with the tower shell.
        connected=passage in ('R1-1','R2-1','R3-1','R4-1','R5-1','R6-1','R7-1','R8-1','R7-2','R8-2')
        if passage in ('T1','T3'):
            continue
        if not connected:box(stone,x,1.24,8,.15,2.5,4,.68)
        for a,b in [(6,7.536),(8.464,10)] if connected else [(6,7.55),(8.45,10)]:
            for i in range(10):
                for j in range(3):
                    box(stone,x-side*.017,.125+i*.25,a+(j+.5)*(b-a)/3,.177,.244,(b-a)/3-.007,rand(.82,1.19))
        if connected:
            # The two rooms share one continuous reveal, lintel and threshold.
            if side==1:
                for edge in (-1,1):box(masonry.PORTAL,0,1.055,8+edge*.49,.414,2.11,.079,.88)
                box(masonry.PORTAL,0,2.149,8,.412,.088,1.034,1.14)
                box(wood,0,-.026,8,.418,.048,.903,.97)
        elif passage:
            for j in range(8):box(wood,x-side*.063,1.05,8+(j-3.5)*.111,.053,2.1,.108,rand(.7,1.04))
            for h in (.28,1.83):box(steel,x-side*.105,h,8,.032,.072,.894,2.49)
        else:
            for i in range(10):
                for j in (-1,1):
                    box(stone,x-side*.017,.125+i*.25,8+j*.225,.177,.244,.443,.92+.058*((i+j)%4))
            continue
        box(masonry.PORTAL,x-side*.075,2.298,8,.065,.401,.91,.83)
        for sign in (-1,1):box(masonry.PORTAL,x-side*.117,1.1,8+sign*.46,.094,2.2,.087,.89)
    for side in (-1,1):
        z=8+side*(room['depth']/2+.024)
        box(stone,cx,1.25,z,5.39,2.5,.048,.92)
        for i in range(13):
            box(wood,cx+(i-6)*.398,.352,z-side*.064,.392,.704,.058,rand(.63,.91))
        for h in (.096,.697):box(wood,cx,h,z-side*.091,5.25,.076,.084,1.25)
        for offset in room['outer' if side>0 else 'court']:
            u=left-offset
            for s in (-1,1):
                box(masonry.WINDOW,u+s*.288,1.37,z-side*.124,.079,1.26,.11,1.03)
                box(masonry.WINDOW,u,1.37+s*.634,z-side*.124,.762,.084,.162,1.48)
                for i in range(-2,3):
                    a=i*.23
                    rod(steel,(u-.248,1.37+a-.11*s,z-side*.151),(u+.248,1.37+a+.11*s,z-side*.151),.006,3.2,6)
            box(wood,u,1.368,z-side*.164,.028,1.178,.041,1.13)

    if room['name']=='Schatzkammer':
        from treasury import treasury
        treasury(room,box,tube,q,part)
        daily('R7-2',room,box,tube,q)
        return
    if room['name']=='Alchemistenkammer':
        from alchemy import alchemy
        alchemy(room,box,tube,q,part,level)
        daily('R8-2',room,box,tube,q)
        return
    if 'chandelier' in room:
        from regalia import exhibition
        exhibition(room,box,tube,q)
        daily('R7-1',room,box,tube,q)
        return
    if room['name']=='Arbeitszimmer':
        from study import study
        study(room,box,tube,q,part)
        daily('R6-1',room,box,tube,q)
        return
    if room['name']=='Kaminzimmer':
        from hearth import hearth
        hearth(room,box,tube,q,part,level)
        daily('R5-1',room,box,tube,q)
        return
    if room['name']=='Bibliothek':
        from library import library
        library(room,box,q)
        daily('R4-1',room,box,tube,q)
        return
    if room['name']=='Lesestube':
        from reading import reading
        reading(room,box,tube,q)
        daily('R3-1',room,box,tube,q)
        return
    if room['name']=='Ankleidezimmer':
        from dressing import dressing
        dressing(room,box,tube,q)
        daily('R2-1',room,box,tube,q)
        return
    guest=room['name']=='Gästezimmer'
    pieces=[(left-item['x'],9.8-item['y'],item['w'],item['d']) for item in room['furniture']]
    if guest:
        bed,basin,closet=pieces
        from finishes import OLIVE
        cloth=OLIVE
    else:bed,night1,night2,dresser,basin=pieces
    def knob(u,h,v,sign):
        rod(steel,(u,h,v),(u,h,v+sign*.039),.012,3.5)
        oval(gold,u,h,v+sign*.047,.022,.021,1.85)
    def post(x,z,h,r):
        profile(wood,x,z,[(a*h,b*r) for a,b in [(0,1.13),(.044,1.13),(.057,.8),(.11,.92),(.149,1.03),(.18,.92),(.207,1),(.266,1.01),(.31,.94),(.33,1.22),(.355,.85),(.6,.81),(.776,.67),(.84,1.06),(.87,.86),(.906,1.25),(.96,1.07),(1,.57)]],1.14,16)
        for f in (.055,.327,.83,.915):rod(gold,(x,h*f,z),(x,h*f+.014,z),r*1.21,1.42,14)
    def cabinet(item,h,sign,rows):
        x,z,w,d=item
        for a in (-1,1):
            for b in (-1,1):post(x+a*(w/2-.067),z+b*(d/2-.067),.163,.044)
        box(wood,x,(h+.086)/2,z,w-.051,h-.16,d-.055,.73)
        box(wood,x,h-.026,z,w,.052,d,1.31)
        box(gold,x,h-.061,z,w-.024,.009,d-.018,1.04)
        for j in range(rows):
            y=.134+(j+.5)*(h-.22)/rows
            v=z+sign*(d/2-.021)
            height=(h-.22)/rows
            box(wood,x,y,v,w-.11,height-.012,.048,1.15+.09*j)
            box(wood,x,y,v+sign*.029,w-.17,height-.069,.015,.92)
            for a in ([-1,1] if rows>1 else [0]):knob(x+a*w*.287,y,v+sign*.036,sign)
    for night in (() if guest else (night1,night2)):
        cabinet(night,.678,-1,1)
    x,z,w,d=bed
    box(wood,x,.374,z,w-.039,.228,d-.036,.91)
    box(linen,x,.565,z,w-.095,.195,d-.087,1.5)
    if guest:
        for i in (-1,1):
            for j in (-1,1):
                u=x+i*(w/2-.068);v=z+j*(d/2-.061)
                h=1.26 if j>0 else .798
                post(u,v,h,.059)
                oval(wood,u,h+.047,v,.061,.071,1.36)
        box(wood,x,1.203,z+d/2-.074,w-.128,.083,.15,1.3)
    else:
        for i in (-1,1):
            for j in (-1,1):
                u=x+i*(w/2-.068);v=z+j*(d/2-.061)
                post(u,v,2.169,.059)
                oval(gold,u,2.223,v,.056,.076,1.56)
                # Gathered curtains with pleats held by a braided cord.
                def curtain(a,b):
                    h=.318+1.79*b
                    f=abs(b-.38)
                    width=.076+.84*f**1.25
                    fold=sin(a*tau*5+b*.33)*(.018+.028*f)
                    return u-i*(a-.13)*width,h+.025*cos(9*a)*(1-b),v+j*(.065+fold)
                for l in range(40):
                    for m in range(13):
                        a=l/40;b=m/13
                        q(cloth,curtain(a,b),curtain(a+.025,b),curtain(a+.025,b+1/13),curtain(a,b+1/13),.04,.07,.63+.23*cos(a*tau*5+.32)+.096*b)
                for h in (.974,.991,1.008):rod(gold,(u,h,v+j*.026),(u,h+.016,v+j*.026),.089,1.68,18)
                rod(gold,(u,h,v+j*.097),(u-i*.06,.819,v+j*.12),.009,1.31)
                tube(gold,(u-i*.06,.832,v+j*.12),(u-i*.06,.75,v+j*.12),.012,.03,1.8,12)
            box(wood,x+i*(w/2-.077),2.089,z,.091,.143,d,1.13)
            box(wood,x,2.089,z+i*(d/2-.063),w,.143,.091,1.13)
            box(gold,x,2.159,z+i*(d/2-.063),w,.014,.098,1.44)
        box(cloth,x,2.178,z,w,.036,d,.78)
        box(linen,x,2.149,z,w-.216,.015,d-.211,1.41)
        for edge in range(4):
            length=w if edge<2 else d
            def border(t,top):
                a=length*(t-.5);s=1 if edge%2 else -1
                r=.014*sin(t*24*pi)
                h=2.118 if top else 1.905+.055*cos(t*8*pi)
                return (x+a,h,z+s*(d/2+r)) if edge<2 else (x+s*(w/2+r),h,z+a)
            for i in range(96):
                a=i/96;b=(i+1)/96
                q(cloth,border(a,0),border(a,1),border(b,1),border(b,0),.04,.16,.728+.174*sin(a*24*pi))
                tube(gold,border(a,0),border(b,0),.011,.011,1.72,6)
    box(wood,x,.849,z+d/2-.075,w-.19,.676,.1,.92)
    for i in range(9):box(wood,x+(i-4)*.18,.964,z+d/2-.141,.159,.372,.042,1.09)
    for h in (.936,1.134):box(gold,x,h,z+d/2-.166,1.631,.012,.014,1.62)
    for i in range(9):
        u=x+(i-4)*.18
        for s in (-1,1):
            rod(gold,(u,1.085,z+d/2-.173),(u+s*.048,1.039,z+d/2-.173),.005,1.57,6)
            rod(gold,(u,.993,z+d/2-.173),(u+s*.048,1.039,z+d/2-.173),.005,1.57,6)
    for i in (-1,1):
        def pillow(a,b,side):
            u=a/9-1;v=b/6-1
            bulge=((1-u*u)*(1-v*v))**.61
            return (x+i*.402+.387*u*(1-.09*v*v),
                    .771+.062*v+side*(.015+.108*bulge)+.007*cos(12*u+3*v),
                    z+.626+.244*v*(1-.082*u*u))
        for a in range(18):
            for b in range(12):
                for side in (-1,1):
                    q(linen,pillow(a,b,side),pillow(a+1,b,side),pillow(a+1,b+1,side),pillow(a,b+1,side),.034,.03,1.42+.2*side+.092*cos(a*.64))
        for a,b,n,da,db in [(0,0,18,1,0),(0,12,18,1,0),(0,0,12,0,1),(18,0,12,0,1)]:
            for j in range(n):
                q(linen,pillow(a,b,1),pillow(a+da,b+db,1),pillow(a+da,b+db,-1),pillow(a,b,-1),.04,.02,1.28)
                tube(gold,pillow(a,b,0),pillow(a+da,b+db,0),.004,.004,1.41,6)
                a+=da;b+=db
    # Quilted bedspread and narrow woven foot cover.
    for j in range(31):
        for i in range(32):
            def stitch(a,b):
                return x+(a/32-.5)*(w-.13),.687+.009*sin(a*pi/4)*sin(b*pi/4)+.004*cos(a*1.37),z-.971+b*.045
            q(linen,stitch(i,j),stitch(i+1,j),stitch(i+1,j+1),stitch(i,j+1),.04,.04,1.51+.105*sin(i+j))
    box(cloth,x,.713,z-.654,w-.133,.027,.497,.83)
    for j in (-1,1):
        for k in (0,.029):box(gold,x,.73,z-.654+j*(.217-k),w-.142,.007,.013,1.78)
    for i in range(12):
        u=x+(i-5.5)*.14
        for j in range(4):
            def corner(k):return (u+.054*cos(k*pi/2),.73,z-.65+.111*sin(k*pi/2))
            rod(gold,corner(j),corner(j+1),.004,1.7,5)
    box(wood,x,.492,z-d/2+.033,w-.184,.306,.093,1.17)
    for h in (.38,.601):box(gold,x,h,z-d/2-.017,w-.2,.012,.014,1.42)

    if guest:
        from guest import fittings
        fittings(basin,closet,box,tube,q,part,level)
        daily('R8-1',room,box,tube,q)
        return
    x,z,w,d=dresser
    cabinet(dresser,.827,1,3)
    v=z-.124
    for side in (-1,1):
        rod(wood,(x+side*.401,.817,v),(x+side*.401,1.533,v),.033,1.14)
        oval(gold,x+side*.401,1.551,v,.046,.048,1.57)
        rod(gold,(x+side*.31,1.361,v),(x+side*.41,1.361,v),.02,1.52)
    # Polished metal looking glass, oval carved frame and a fine inner bead.
    def rim(i,r,depth):
        a=tau*i/64
        return x+r*.334*cos(a),1.398+r*.472*sin(a),v+depth
    for i in range(64):
        for r,R,a,b,m,t in [(1.13,1.13,-.04,.02,wood,.93),(1.13,1.06,.02,.065,wood,1.39),(1.06,1,.065,.048,gold,1.87),(1,.94,.048,.041,wood,1.27),(.94,.92,.041,.046,gold,1.66)]:
            q(m,rim(i,r,a),rim(i+1,r,a),rim(i+1,R,b),rim(i,R,b),.031,.02,t)
        if i%4==0:oval(gold,*rim(i,1.084,.062),.012,.013,1.66)
    for j in range(60):
        def glass(k,s):
            h=k/30-1
            return (x+s*.311*sqrt(max(0,1-h*h)),1.398+h*.44,v+.036)
        q(steel,glass(j,-1),glass(j,1),glass(j+1,1),glass(j+1,-1),.44,.015,4.35+j*.055+.91*cos(j*.164))
    for i in range(3):
        u=x-.559+(i%2)*.121;b=z+.083-.177*(i//2)
        profile(1,u,b,[(.828,.037),(.854,.051),(.921,.049),(.951,.022),(.981,.022)],1.26+i*.46)
        rod(gold,(u,.978,b),(u,.996,b),.022,1.51)
    box(gold,x+.394,.84,z+.129,.234,.02,.032,1.43)
    for i in range(19):box(gold,x+.292+i*.011,.84,z+.077,.006,.014,.081,1.79)
    rod(wood,(x+.33,.856,z-.05),(x+.604,.856,z-.05),.021,1.46)
    oval(wood,x+.562,.866,z-.05,.093,.027,1.39,.69)
    for i in range(7):
        for j in range(4):
            u=x+.509+i*.016;b=z-.074+j*.016
            rod(5,(u,.869,b),(u,.923,b),.006,2.04,5)

    x,z,w,d=basin
    for i in (-1,1):
        for j in (-1,1):post(x+i*.292,z+j*.211,.764,.032)
    box(wood,x,.746,z,w,.063,d,1.34)
    box(wood,x,.222,z,w-.081,.046,d-.072,1.06)
    profile(linen,x+.083,z,[(.779,.109),(.807,.163),(.901,.23),(.926,.236),(.938,.219),(.909,.207),(.832,.139),(.816,.002)],1.78,32)
    rod(9,(x+.083,.878,z),(x+.083,.885,z),.189,1.32,32)
    profile(1,x-.218,z+.087,[(.779,.067),(.857,.101),(.928,.094),(1.004,.044),(1.073,.052),(1.081,.04),(1.026,.038)],1.63,20)
    for i in range(12):
        def handle(j):return (x-.263-.089*sin(j*pi/12),.964+.083*cos(j*pi/12),z+.087)
        tube(wood,handle(i),handle(i+1),.011,.011,1.12)
    box(linen,x-.161,.788,z-.194,.194,.019,.191,1.74)
    box(linen,x-.161,.588,z-.286,.194,.41,.023,1.78)
    for j in range(3):box(cloth,x-.161,.443+j*.018,z-.299,.194,.008,.004,.71)
    daily('R1-1',room,box,tube,q)
