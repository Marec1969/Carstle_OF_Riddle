"""R3-1. Furnishings in local metres above the gallery floor."""
from math import sin,cos,pi,tau,exp
from random import Random
from food import forms
from finishes import WALNUT as wood,LINEN as linen,STRAW as gold,OLIVE as green

def reading(room,box,tube,q):
    rod,profile,oval=forms(tube,q)
    red,iron,amber=20,10,1
    def center(item):return room['left']-item['x'],9.8-item['y']
    bead,leg,pad=upholstery(tube,q)
    arm,table,shelf,*chairs=room['furniture']
    armchair(*center(arm),box,tube,q)
    for item in chairs:
        u,v=center(item)
        for s in (-1,1):
            for a in (-1,1):leg(u+s*.211,v+a*.208,.424,.037)
            rod(wood,(u+s*.215,.41,v-.228),(u+s*.215,1.059,v-.271),.032,1.04)
            bead(u+s*.215,1.076,v-.271,.035)
        box(wood,u,.415,v,.546,.075,.53,1.08)
        pad(u,.489,v,.253,.251,.069,green,.78)
        for j in range(5):rod(wood,(u+(j-2)*.074,.44,v-.221),(u+(j-2)*.074,.962,v-.263),.018,1.14)
        box(wood,u,.977,v-.264,.503,.133,.066,1.25)
        for j in range(5):bead(u+(j-2)*.074,.976,v-.226,.014)
    x,z=center(table)
    profile(wood,x,z,[(.008,.315),(.056,.319),(.104,.225),(.155,.12),(.23,.075),(.334,.119),(.399,.082),(.529,.069),(.616,.242),(.635,.414),(.687,.429),(.687,.001)],1.24,36)
    for h,r in [(.081,.28),(.325,.123),(.648,.426)]:rod(gold,(x,h,z),(x,h+.012,z),r,1.53,32)
    cigar_set(x,z,box,tube,q)
    # Leather-bound book with clasps and a ribbon.
    u=x+.184
    box(linen,u,.718,z-.012,.204,.046,.289,1.26)
    for h in (.694,.747):box(red,u,h,z-.012,.224,.011,.308,.47)
    box(wood,u+.113,.722,z-.012,.023,.067,.312,.92)
    for a in (-1,1):
        box(gold,u,.754,z-.012+a*.127,.188,.004,.006,1.74)
        box(gold,u+.092*a,.754,z-.012,.006,.004,.252,1.74)
        box(gold,u-.103,.726,z-.012+a*.083,.029,.063,.029,1.56)
    box(red,u-.033,.719,z-.187,.015,.008,.075,.89)
    x,z=center(shelf)
    for s in (-1,1):
        for a in (-1,1):leg(x+.469*s,z+.165*a,.168,.044)
        box(wood,x+s*.525,.625,z,.054,.98,.437,1.17)
    box(wood,x,.643,z+.199,1.05,.952,.038,.67)
    for h in (.178,.605,1.116):box(wood,x,h,z,1.12,.058,.465,1.24)
    for j in range(5):
        u=x+(j-2)*.184
        m,t=[(green,.66),(amber,1.31),(amber,.78),(iron,1.91),(green,.91)][j]
        h=[.32,.364,.396,.314,.371][j]
        profile(m,u,z,[(.636,.067),(.666,.076),(.636+h*.62,.074),(.636+h*.74,.032),(.636+h,.024),(.636+h,.002)],t,16)
        rod(wood,(u,.63+h,z),(u,.671+h,z),.023,1.31)
        rod(gold,(u,.614+h,z),(u,.626+h,z),.031,1.48)
        if j in (1,2,4):
            tube(linen,(u,.708,z),(u,.794,z),.078,.077,1.31,18)
            oval(red,u,.752,z-.079,.019,.023,.74,.25)
        profile(iron,u,z-.064,[(.208,.05),(.223,.058),(.236,.027),(.293,.018),(.334,.062),(.418,.072),(.42,.063),(.357,.052),(.344,.001)],3.85,18)
        tube(gold,(u,.412,z-.064),(u,.426,z-.064),.073,.073,1.59,16)
    for j,(u,m) in enumerate([(x-.22,amber),(x-.405,green)]):
        profile(m,u,z,[(1.145,.059),(1.226,.078),(1.322,.038),(1.415,.028),(1.416,.001)],1.09,18)
        bead(u,1.433,z,.037)
    from paintings import gallery
    gallery(room,box,q)


def armchair(x,z,box,tube,q,red=20):
    rod,profile,oval=forms(tube,q)
    bead,leg,pad=upholstery(tube,q)
    for s in (-1,1):
        for v in (-1,1):leg(x+.382*s,z+.362*v,.281,.059)
        box(wood,x+.414*s,.446,z,.102,.41,.812,1.11)
        pad(x+.409*s,.638,z-.026,.11,.467,.112,red,.83)
        rod(wood,(x+.414*s,.28,z-.384),(x+.414*s,.629,z-.384),.061,1.23)
        oval(wood,x+.414*s,.645,z-.46,.073,.079,.99,.42)
        bead(x+.414*s,.645,z-.497,.029)
        rod(wood,(x+.422*s,.314,z+.308),(x+.422*s,1.404,z+.467),.043,1.12)
        oval(wood,x+.422*s,1.407,z+.467,.056,.075,1.3)
        bead(x+.422*s,1.48,z+.467,.024)
        for i in range(8):bead(x+s*.472,.439,z-.34+.092*i)
        # Upholstered wings curve towards the sitter.
        for j in range(11):
            a=j/10
            oval(red,x+s*(.388+.021*a),.71+.058*j,z+.212+.173*a,.083,.126,.68+.13*a,1.94)
    box(wood,x,.259,z,.938,.145,.87,.91)
    pad(x,.416,z-.061,.391,.418,.143,red,.99)
    box(wood,x,.923,z+.429,.812,.921,.083,.91)
    def back(i,j):
        a,b=i/48,j/50
        u=(a-.5)*.8
        h=.469+b*(.926+.097*sin(pi*a))
        score=sin(4*pi*a+4*pi*b)**2*sin(4*pi*a-4*pi*b)**2
        pull=exp(-92*((a*4-round(a*4))**2+(b*4-round(b*4))**2))
        return (x+u,h,z+.139+.194*b+.053*pull-.029*score),.71+.226*score-.41*pull+.086*b
    for i in range(48):
        for j in range(50):
            p,t=back(i,j)
            q(red,p,back(i+1,j)[0],back(i+1,j+1)[0],back(i,j+1)[0],.02,.023,t)
        a,b=back(i,50)[0],back(i+1,50)[0]
        q(red,a,b,(b[0],b[1]-.014,z+.478),(a[0],a[1]-.014,z+.478),.03,.12,.87)
        tube(gold,a,b,.008,.008,1.46,6)
    for i in (12,24,36):
        for j in (12.5,25,37.5):
            u,h,v=back(i,j)[0];bead(u,h,v-.042,.016)

def cigar_set(x,z,box,tube,q):
    rod,profile,oval=forms(tube,q)
    red,iron,amber=20,10,1
    # Brass ashtray with a recessed bowl and rests.
    u,v=x-.181,z-.142
    profile(iron,u,v,[(.688,.066),(.698,.099),(.731,.104),(.739,.093),(.715,.074),(.708,.001)],3.91,24)
    tube(gold,(u,.731,v),(u,.741,v),.105,.105,1.72,24)
    for a in (-1,1):box(iron,u+a*.088,.742,v,.033,.014,.025,1.94)
    for j in range(9):oval(iron,u+.045*cos(j*2.7),.711,v+.04*sin(j),.011,.005,1.2)
    # Open cedar case with banded cigars.
    u,v=x-.182,z+.103
    box(wood,u,.701,v,.254,.026,.172,.84)
    box(wood,u,.783,v+.091,.256,.193,.018,1.21)
    box(gold,u,.788,v+.078,.22,.141,.008,1.29)
    box(wood,u,.788,v+.071,.201,.124,.009,.89)
    for a in (-1,1):
        box(wood,u+.121*a,.724,v,.013,.054,.172,1.36)
        box(wood,u,.724,v+.08*a,.236,.054,.013,1.33)
    for j in range(5):
        h=.732;w=v+(j-2)*.029
        rod(amber,(u-.098,h,w),(u+.098,h,w),.013,.73+.065*j,12)
        rod(gold,(u-.064,h,w),(u-.041,h,w),.014,1.86,12)
        rod(red,(u-.058,h,w),(u-.049,h,w),.0145,.88,12)
    rod(amber,(x-.202,.763,z-.142),(x-.032,.763,z-.142),.014,.82)
    rod(gold,(x-.081,.763,z-.142),(x-.058,.763,z-.142),.015,1.67)
    rod(red,(x-.074,.763,z-.142),(x-.065,.763,z-.142),.0156,.93)
    rod(iron,(x-.21,.763,z-.142),(x-.202,.763,z-.142),.014,3.2)


def upholstery(tube,q):
    rod,profile,oval=forms(tube,q)
    def bead(x,y,z,r=.011):
        profile(gold,x,z,[(y-r,.001),(y,r),(y+r,.001)],1.86,8)
    def leg(x,z,h,r):
        profile(wood,x,z,[(y*h,a*r) for y,a in [(0,1.16),(.12,1.18),(.18,.79),(.34,1.01),(.65,.62),(.83,1.12),(1,1)]],1.09,12)
        rod(gold,(x,.78*h,z),(x,.78*h+.013,z),r*1.07,1.43)
    def pad(x,y,z,w,d,h,mat,t):
        def p(i,v):
            a=i*tau/48
            def squash(b):return (1 if b>=0 else -1)*abs(b)**.44
            return x+w*squash(sin(a))*v[0],y+v[1]*h,z+d*squash(cos(a))*v[0]
        rows=[(.01,-1),(.89,-.88),(1,-.38),(1,.42),(.91,.83),(.58,.98),(.001,1)]
        for i in range(48):
            for j,(a,b) in enumerate(zip(rows,rows[1:])):
                q(mat,p(i,a),p(i+1,a),p(i+1,b),p(i,b),.047,.062,t*(.63+.084*j+.075*sin(i*tau/48)))
            tube(gold,p(i,rows[3]),p(i+1,rows[3]),.005,.005,1.52,6)
    return bead,leg,pad
