"""R6-1 longcase clock, in Quest world coordinates. Front faces +Z."""
from math import sin,cos,tau,pi
from masonry import OAK,OPAL
from finishes import GOLD,WALNUT
from food import forms

def longcase(room,box,tube,q,part):
    item=next(f for f in room['furniture'] if f['name']=='Standuhr')
    x,z=item['x']-room['left'],item['y']-9.8
    floor=room['floor']*2.8
    rod,profile,oval=forms(tube,q)
    def p(a,b,c):return x+a,floor+b,z+c
    def B(m,a,b,c,w,h,d,k=1):box(m,*p(a,b,c),w,h,d,k)
    def R(m,a,b,r,k=1,n=10):rod(m,p(*a),p(*b),r,k,n)
    def disc(m,a,b,c,r,d,k):
        R(m,(a,b,c),(a,b,c+d),r,k,48)
    # Raised walnut plinth, turned corner columns, brass stringing and crest.
    B(WALNUT,0,1.08,-.164,.618,1.97,.078,.65)
    B(10,0,.881,-.118,.488,1.17,.02,.83)
    for h,w,d in [(.063,.736,.5),(.129,.694,.468),(.222,.654,.434),(.29,.684,.465),
                  (1.415,.649,.434),(1.475,.711,.469),(2.108,.684,.465),(2.169,.733,.49)]:
        B(WALNUT,0,h,0,w,.079,d,1.12)
        B(GOLD,0,h+.033,0,w+.003,.007,d+.004,1.47)
    B(OAK,0,.198,0,.648,.166,.437,1.17)
    B(WALNUT,0,1.781,-.012,.642,.65,.396,1.41)
    B(OAK,0,1.786,.189,.571,.559,.017,.89)
    for s in (-1,1):
        B(WALNUT,s*.255,.849,0,.067,1.10,.345,1.19)
        for a,b,y in [(.275,.148,.315),(.307,.205,1.51)]:
            high=1.38 if y<1 else 2.071
            profile(4,x+s*a,z+b,[(floor+y,.042),(floor+y+.046,.044),(floor+y+.078,.028),
                (floor+high-.077,.028),(floor+high-.035,.043),(floor+high,.042)],1.26,12)
            for h in (y+.056,high-.05):profile(GOLD,x+s*a,z+b,[(floor+h,.044),(floor+h+.012,.044)],1.58,12)
        oval(GOLD,*p(s*.297,2.25,0),.044,.067,1.7)
        for j in range(10):
            a=s*(j+.5)*.026
            B(WALNUT,a,2.233-.46*abs(a),0,.027,.093,.357,1.35)
    oval(GOLD,*p(0,2.305,0),.05,.061,1.8)
    # Ivory dial with minute track and twelve individually drawn Roman numerals.
    center=1.787
    for m,c,r,k in [(10,.199,.272,2.7),(GOLD,.205,.26,1.95),(OPAL,.211,.245,1.72),
                    (GOLD,.218,.153,1.45),(OPAL,.222,.148,1.58)]:
        disc(m,0,center,c,r,.005,k)
    for j in range(60):
        a=tau*j/60
        def at(r):return sin(a)*r,center+cos(a)*r,.219
        R(10,at(.218 if j%5 else .21),at(.233),.0017 if j%5 else .0035,1.36,5)
    glyph={'I':[(0,-1,0,1)],'V':[(-1,1,0,-1),(0,-1,1,1)],'X':[(-1,1,1,-1),(-1,-1,1,1)]}
    for i,word in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')):
        a=i*pi/6
        for j,char in enumerate(word):
            def mark(u,v):
                t=(j-(len(word)-1)/2)*.022+u*.008
                r=.182+v*.019
                return r*sin(a)+t*cos(a),center+r*cos(a)-t*sin(a),.219
            for u,v,U,V in glyph[char]:R(10,mark(u,v),mark(U,V),.0029,1,6)
    B(GOLD,0,center+.107,.229,.042,.042,.004,1.52)
    B(10,0,center+.107,.233,.021,.021,.005,.63)
    for name,length,c,w in [('Hour',.134,.239,.01),('Minute',.207,.251,.006)]:
        with part('clock'+name,p(0,center,c)):
            R(10,(0,center-.034,c),(0,center+length,c),w,.83)
            for s in (-1,1):
                R(10,(0,center+length,c),(s*.014,center+length-.03,c),.004,.86)
                R(10,(s*.014,center+length-.03,c),(0,center+length-.054,c),.004,.86)
    disc(GOLD,0,center,.256,.018,.012,2.1)
    # Weight moves behind the pendulum. A fixed cable runs inside its guide.
    R(GOLD,(-.157,.37,-.039),(-.157,1.407,-.039),.004,1.63)
    B(GOLD,-.221,1.304,.028,.02,.012,.123,1.8)
    with part('clockWeight',p(-.157,.4,-.039)):
        profile(GOLD,x-.157,z-.039,[(floor+y,r) for y,r in [(.338,.012),(.35,.041),(.515,.041),(.532,.021),(.545,.008)]],1.46,14)
    with part('clockPendulum',p(0,1.398,.081)):
        R(GOLD,(0,1.398,.081),(0,.394,.081),.009,1.42)
        disc(GOLD,0,.518,.058,.081,.043,1.68)
        disc(10,0,.518,.104,.067,.007,3.54)
        disc(GOLD,0,.518,.113,.057,.006,2.12)
        disc(GOLD,0,1.398,.088,.027,.026,1.56)
    # Clear glazing is suggested by slender edge reflections, with no shader changes.
    with part('clockDoor',p(-.277,1.2,.286)):
        for s in (-1,1):
            B(4,s*.262,1.21,.286,.031,1.786,.036,1.04)
            B(GOLD,s*.245,1.21,.303,.005,1.75,.004,1.76)
            B(OPAL,s*.238,1.207,.289,.003,1.73,.004,1.47)
        for h in (.336,1.451,2.08):
            B(4,0,h,.286,.553,.036,.039,1.16)
            B(GOLD,0,h,.309,.546,.005,.006,1.77)
        for h in (.53,1.23,1.931):B(10,-.279,h,.303,.025,.089,.036,3.24)
        for h in (1.26,1.36):R(GOLD,(.26,h,.297),(.26,h,.352),.01,1.71)
        R(GOLD,(.26,1.26,.352),(.26,1.36,.352),.014,1.89)
