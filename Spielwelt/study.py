"""R6-1. Writing desk, leather chair and drinks cabinet."""
from math import sin,cos,pi
from food import forms
from finishes import WALNUT as walnut, LINEN as paper, STRAW as brass, OLIVE as green, LEATHER
from reading import armchair,cigar_set

def study(room,box,tube,q,part):
    rod,profile,oval=forms(tube,q)
    def center(item):return room['left']-item['x'],9.8-item['y']
    desk,seat,cabinet,clock=room['furniture']
    x,z=center(desk)
    def pull(x,h,v):
        rod(brass,(x,h,v),(x,h,v-.032),.019,1.56,10)
        oval(brass,x,h,v-.037,.024,.021,1.51,.67)
    # Both pedestals have raised panels, bracket feet and three inset drawers.
    for sign in (-1,1):
        u=x+.782*sign
        box(walnut,u,.421,z,.608,.612,.948,.79)
        for side in (-1,1):
            for edge in (-1,1):
                profile(walnut,u+side*.236,z+edge*.391,[(.002,.058),(.028,.073),(.076,.051),(.136,.068)],1.27,12)
            box(4,u+side*.278,.437,z-.483,.052,.548,.055,.92)
            box(walnut,u+side*.309,.433,z,.029,.467,.784,1.26)
            box(walnut,u+side*.328,.433,z,.019,.403,.693,.82)
        for h in (.127,.717):box(walnut,u,h,z,.667,.074,1.025,1.27)
        for j in range(3):
            h=.251+.172*j
            box(4,u,h,z-.478,.493,.16,.048,.8)
            box(walnut,u,h,z-.507,.448,.119,.022,1.29)
            for s in (-1,1):pull(u+s*.14,h,z-.52)
    box(walnut,x,.697,z-.261,.946,.119,.446,1.08)
    box(brass,x,.687,z-.492,.064,.083,.012,1.65)
    rod(10,(x,.7,z-.5),(x,.7,z-.507),.012,1)
    box(walnut,x,.766,z,desk['w'],.096,desk['d'],1.32)
    box(brass,x,.763,z-.561,2.284,.009,.005,1.47)
    box(green,x,.818,z-.17,1.26,.008,.654,.71)
    for s in (-1,1):
        box(brass,x+s*.61,.824,z-.17,.006,.003,.622,1.36)
        box(brass,x,.824,z-.17+s*.309,1.224,.003,.006,1.36)
    # Pigeonholes with letters, ledgers and a stepped cornice.
    box(walnut,x,1.185,z+.499,1.794,.742,.056,.57)
    for s in (-1,1):
        box(walnut,x+s*.873,1.186,z+.371,.064,.75,.291,1.23)
        for j in range(4):
            h=.898+j*.162
            box(walnut,x+s*.651,h,z+.362,.353,.152,.27,1.31)
            box(4,x+s*.651,h,z+.221,.307,.114,.028,.79)
            pull(x+s*.651,h,z+.201)
    for h,w,d in [(1.513,1.83,.322),(1.559,1.89,.353),(1.602,1.95,.389)]:
        box(walnut,x,h,z+.359,w,.044,d,1.44 if h!=1.559 else .84)
    for j in range(3):
        box(walnut,x,.999+.176*j,z+.366,.974,.027,.265,1.05)
    for i in range(4):
        u=x+(i-1.5)*.303
        box(walnut,u,1.162,z+.366,.029,.697,.261,1.08)
        if i==3:continue
        for j in range(3):
            if (i+j)%3==2:continue
            for k in range(2+(j+i)%3):
                box(paper,u+.151+.005*k,.825+.177*j+k*.016,z+.336-.008*k,.193,.014,.156,1.15+.09*k)
    for j,m in enumerate([20,green,walnut,10,20,green]):
        box(m,x-.36+j*.115,1.422,z+.362,.103,.119,.205,.74 if m!=10 else 2.2)
        box(brass,x-.36+j*.115,1.45,z+.258,.089,.009,.004,1.39)
    # Letter and quill beside a turned inkpot.
    u,v=x+.224,z-.194
    box(paper,u,.828,v,.321,.006,.426,1.59)
    for j in range(9):
        w=.104+(.124 if j%4 else .049)
        box(10,u+.12-w*.5,.832,v+.128-j*.027,w,.002,.003,1.32)
    rod(20,(u-.087,.832,v-.143),(u-.087,.839,v-.143),.03,.86,13)
    u,v=x-.324,z-.056
    with part('questInk',(-u,3.625,-v)):
        profile(10,u,v,[(.824,.05),(.842,.067),(.891,.06),(.904,.033),(.935,.036),(.935,.021),(.902,.021)],1.96,16)
        rod(brass,(u,.915,v),(u,.924,v),.037,1.55)
        def feather(t,b):
            return u-.239*t+b*.84,.915+.341*t+b*.54,v-.076*t
        rod(paper,feather(0,0),feather(1,0),.004,1.48,7)
        for j in range(19):
            t=.19+j*.04
            for side in (-1,1):
                a=side*.035*sin((t-.18)*pi/.81)
                q(paper,feather(t,0),feather(t+.036,0),feather(t+.107,a),feather(t+.071,a),.02,.04,1.27+.12*side)
    # Reorient shared upholstery and smoking accessories without changing their source meshes.
    def local(cx,cy,cz,scale,turn):
        def p(a):
            u,h,v=a
            return cx-scale*(v if turn else u),cy+scale*h,cz+scale*(u if turn else -v)
        def block(m,u,h,v,w,b,d,k):
            if turn:w,d=d,w
            box(m,*p((u,h,v)),w*scale,b*scale,d*scale,k)
        def lathe(m,a,b,r,R,*args):tube(m,p(a),p(b),r*scale,R*scale,*args)
        def face(m,a,b,c,d,*args):q(m,p(a),p(b),p(c),p(d),*args)
        return block,lathe,face
    u,v=center(seat)
    armchair(0,0,*local(u,0,v,seat['w']/1.04,False),red=LEATHER)
    u,v=center(cabinet)
    for s in (-1,1):
        for edge in (-1,1):
            profile(walnut,u+s*.186,v+edge*.661,[(0,.044),(.045,.061),(.107,.037),(.18,.05)],1.31,10)
    box(walnut,u,.508,v,.465,.692,1.44,.78)
    for h in (.174,.847):box(walnut,u,h,v,.512,.061,1.496,1.34)
    for s in (-1,1):
        a=v+s*.351
        box(4,u+.242,.509,a,.033,.591,.67,.91)
        box(walnut,u+.263,.509,a,.021,.517,.587,1.28)
        box(walnut,u+.278,.509,a,.014,.443,.513,.92)
        oval(brass,u+.312,.59,v+s*.081,.027,.028,1.72)
    box(walnut,u,.893,v,.55,.056,1.54,1.4)
    # One stoppered amber whisky bottle and exactly two faceted tumblers.
    a,b=u-.061,v+.423
    profile(1,a,b,[(.921,.069),(.952,.081),(1.152,.076),(1.199,.035),(1.299,.026),(1.314,.031),(1.316,.001)],1.06,16)
    rod(walnut,(a,1.312,b),(a,1.35,b),.023,1.43)
    rod(brass,(a,1.28,b),(a,1.294,b),.032,1.66)
    tube(paper,(a,1.011,b),(a,1.106,b),.082,.081,1.47,16)
    oval(20,a+.082,1.058,b,.013,.024,.86,1.77)
    for j in range(2):
        a,b=u+.107,v+.144+j*.169
        # Open crystal, with a solid foot and refracted highlights around the rim.
        profile(paper,a,b,[(.921,.048),(.925,.053),(.933,.052),(.935,.001)],1.26,16)
        fill=.972+.012*j
        tube(1,(a,.935,b),(a,fill,b),.047,.049,1.39,16)
        tube(1,(a,fill,b),(a,fill+.001,b),.049,.0001,1.58,16)
        for h,r in [(.931,.052),(1.05,.057)]:
            tube(paper,(a,h,b),(a,h+.004,b),r,r,1.86,20)
            tube(paper,(a,h+.004,b),(a,h+.0041,b),r,r-.003,1.74,20)
        for k in range(12):
            ang=k*pi/6
            low=(a+.051*cos(ang),.933,b+.051*sin(ang))
            high=(a+.056*cos(ang),1.05,b+.056*sin(ang))
            tube(paper,low,high,.0015,.0007,1.36 if k%3 else .63,5)
            if k in (0,2,6,9):
                tube(paper,(low[0]+.003,.936,low[2]+.004),
                     (high[0]+.003,1.038,high[2]+.004),.001,.002,1.94,5)
    cigar_set(-.179,0,*local(u,.234,v,1,True))
