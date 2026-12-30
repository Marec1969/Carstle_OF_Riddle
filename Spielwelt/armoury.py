"""R6. Three harnesses and free-standing paired weapon racks."""
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,tau
from random import Random
from north_rooms import shell
from food import forms

def armoury(room,box,tube,q):
    fixtures=shell(room,box,Random(623).uniform)
    rod,profile,oval=forms(tube,q)
    oak,steel,leather=4,10,1
    suits(fixtures[:3],box,tube,q)
    for item,(x,z,w,d) in zip(room['furniture'][3:],fixtures[3:]):
        name=item['kind']
        side=1 if x< -3 else -1
        for j in range(item['racks']):
            span=d/item['racks']
            centre=z+(j-.5)*span
            height=1.22 if 'Lang' in name else .93 if 'Äxte' in name else .79 if 'Kurz' in name else .64
            box(WALNUT,x,.066,centre,w,.132,span-.025,1.13)
            for sign in (-1,1):
                u=centre+sign*(span/2-.046)
                box(WALNUT,x-side*.096,height/2,u,.081,height+.15,.065,.89)
                box(steel,x-side*.096,height-.045,u,.087,.049,.071,2.74)
            for y in (.22,height-.081):
                box(WALNUT,x-side*.096,y,centre,.078,.099,span-.032,1.29)
                for end in (-1,1):
                    box(steel,x-side*.096,y,centre+end*(span/2-.05),.089,.061,.071,2.01)
                    oval(steel,x-side*.044,y,centre+end*(span/2-.05),.011,.011,5.87)
            for i in range(item['slots']):
                u=centre+(i-(item['slots']-1)/2)*(span-.1)/item['slots']
                v=x+side*.009
                box(WALNUT,v,.188,u,.134,.107,.083,.92)
                for sign in (-1,1):
                    box(steel,v,height-.083,u+sign*.043,.136,.029,.017,3.65)
                if 'Äxte' in name:
                    y=height+.12+j*.132
                    rod(leather,(v,.151,u),(v,y+.085,u),.025,1.05)
                    rod(steel,(v,y-.053,u),(v,y+.066,u),.036,4.14)
                    for sign in (-1,1):
                        def p(a,b,c):return v+sign*a,y+b,u+c
                        q(steel,p(.026,.05,-.055),p(.026,-.036,-.055),p(.017,-.098,.108),p(.017,.068,.108),.18,.16,4.3)
                        q(steel,p(.017,.068,.108),p(.017,-.098,.108),p(.002,-.14,.135),p(.002,.086,.135),.09,.17,7.3)
                    for a,b in [((.05,-.055),(.068,.108)),((-.036,-.055),(-.098,.108)),((-.098,.108),(-.14,.135)),((.068,.108),(.086,.135))]:
                        q(steel,(v-.019,y+a[0],u+a[1]),(v+.019,y+a[0],u+a[1]),(v+.017,y+b[0],u+b[1]),(v-.017,y+b[0],u+b[1]),.04,.16,3.8)
                    continue
                dagger='Dolche' in name
                grip=.114 if dagger else .236 if 'Lang' in name else .161
                h=height+.023*j
                low=.214 if dagger else .196
                r=.024 if dagger else .037
                for a in (-1,1):
                    for b in (-1,1):
                        q(steel,(v+a*.013,h,u),(v,h,u+b*r),(v,low+.118,u+b*r*.57),(v+a*.009,low+.118,u),.06,.58,6.6 if b==1 else 3.78)
                        q(steel,(v+a*.009,low+.118,u),(v,low+.118,u+b*r*.57),(v,low,u),(v+a*.001,low,u),.05,.14,5.5)
                guard=.067 if dagger else .103
                rod(steel,(v,h,u-guard),(v,h,u+guard),.014,5.2)
                rod(leather,(v,h,u),(v,h+grip,u),.021,.76+j*.31)
                for l in range(6):
                    y=h+.012+l*(grip-.025)/5
                    rod(steel,(v,y,u),(v,y+.006,u),.022,3.22)
                oval(steel,v,h+grip+.02,u,.033,.039,5.3)


def suits(fixtures,box,tube,q,polished=False):
    rod,profile,oval=forms(tube,q)
    steel,leather=10,1
    # Elliptical sections, with raised rolled edges and a narrow polished ridge.
    def plate(x,z,rows,t=1,n=20):
        def point(i,row):
            h,r,d=row
            a=i*tau/n
            return x+r*sin(a),h,z-d*cos(a)
        for j,(a,b) in enumerate(zip(rows,rows[1:])):
            for i in range(n):
                u=tau*(i+.5)/n
                shine=.86+.25*cos(u)+.42*max(0,cos(u-.62))**18+.22*max(0,cos(u+1))**12
                if polished:
                    shine=.65+.35*cos(u)+1.08*max(0,cos(u-.62))**28+.84*max(0,cos(u+1))**24
                    shine+=.56*max(0,cos(u+2.4))**16
                shade=t*shine*(1.32 if j==0 else .76 if b[1]>a[1]+.025 else 1)
                trim=polished and j==0 and b[0]-a[0]<.032
                q(STRAW if trim else steel,point(i,a),point(i+1,a),point(i+1,b),point(i,b),.06,.1,shade*(1.36 if trim else 5.94 if polished else 4.8))
    def ring(x,z,y,w,d,t=1):
        plate(x,z,[(y,w,d),(y+.009,w+.002,d+.002),(y+.018,w-.005,d-.005)],t,16)
    for k,(x,z,w,d) in enumerate(fixtures):
        t=(.92,1.08,.82)[k]
        box(WALNUT,x,.048,z,w,.096,d,1.23)
        # Dark wool lining beneath each steel harness, piped edges.
        box(20,x,.153,z,w-.071,.014,d-.069,.48+.1*k)
        for side in (-1,1):
            box(STRAW,x,.162,z+side*(d/2-.054),w-.102,.004,.012,1.34)
        box(WALNUT,x,.119,z,w-.058,.054,d-.059,.8)
        box(WALNUT,x,.957,z+.124,.092,1.63,.085,1.15)
        box(WALNUT,x,1.531,z+.056,.61,.077,.103,.75)
        box(WALNUT,x,1.77,z,.064,.306 if polished else .47,.074,.94)
        for s in (-1,1):
            u=x+s*.121
            oval(steel,u,.205,z-.059,.09,.069,3.8,1.94)
            for i in range(3):ring(u,z-.06,.211+i*.017,.092-i*.004,.163-i*.014,.83)
            plate(u,z,[(.238,.069,.089),(.27,.064,.078),(.486,.085,.097),(.57,.076,.085)],t)
            oval(steel,u,.594,z-.022,.092,.099,4.7,1.06)
            plate(u,z,[(.624,.09,.103),(.644,.092,.107),(.85,.105,.119),(.975,.104,.116)],t)
            for j in range(3):
                y=.817+j*.059
                plate(u,z-.019,[(y,.113,.132),(y+.014,.11,.129),(y+.076,.101,.116)],t)
            v=x+s*.302
            rod(steel,(v,1.522,z),(v,1.006,z-.057),.055,1.26)
            plate(v,z,[(1.207,.072,.077),(1.23,.069,.076),(1.47,.081,.094)],t)
            oval(steel,v,1.207,z-.025,.089,.097,3.6)
            ring(v,z-.026,1.198,.091,.092,t)
            plate(v,z-.045,[(.99,.052,.059),(1.012,.05,.058),(1.184,.073,.088)],t)
            for j in range(3):
                y=1.382+j*.056
                plate(x+s*(.284-.01*j),z,[(y,.104,.122),(y+.014,.102,.124),(y+.083,.097,.109)],t)
            plate(x+s*.246,z,[(1.547,.128,.139),(1.56,.127,.14),(1.631+.011*k,.091,.106),(1.665+.01*k,.025,.048),(1.67+.01*k,.001,.001)],t)
            for j in range(3):oval(steel,x+s*.246+(j-1)*.059,1.579,z-.125+.02*abs(j-1),.01,.01,7.3)
            oval(steel,v,.943,z-.063,.055,.084,2.7,1.15)
            for j in range(3):ring(v,z-.061,.909+j*.029,.056,.073,.89)
        plate(x,z,[(.977,.219,.147),(1.001,.212,.14),(1.132,.161,.114),(1.299,.212,.17),(1.424,.24,.188),(1.538,.224,.153),(1.612,.135,.119)],t,28)
        for y in (1.016,1.066):ring(x,z,y,.213-(y-1)*.32,.154-(y-1)*.26,t)
        profile(leather,x,z,[(1.104,.19),(1.156,.19)],.77,20,.73)
        box(STRAW,x,1.13,z-.142,.074,.049,.016,2.11)
        box(leather,x,1.13,z-.153,.054,.03,.008,.65)
        for s in (-1,1):
            for h in (1.415,1.46,1.502):
                oval(steel,x+s*.152,h,z-.129,.008,.008,6.1)
            for j in range(3):
                ring(x+s*.302,z-.062,.909+j*.029,.056,.073,.96)
        for s in (-1,1):
            rod(steel,(x,1.165,z-.137),(x+s*.161,1.311,z-.117),.009,5.6)
            rod(steel,(x,1.535,z-.16),(x+s*.125,1.578,z-.087),.009,5.8)
        plate(x,z,[(1.566,.169,.153),(1.593,.158,.147),(1.646,.115,.111),(1.697,.104,.101)],t)
        # Brow, dark sight slit and perforated bevor.
        plate(x,z,[(1.648,.107,.116),(1.674,.119,.135),(1.753,.133,.154+.008*k),(1.778,.13,.151)],t)
        oval(steel,x,1.788,z,.126,.055,.35,1.13)
        r=(.134,.15,.142)[k]
        plate(x,z,[(1.799,r,.156),(1.821,r,.154),(1.874,r-.012,.139),
                   (1.925,.087,.102),(1.947+.031*k,.034,.052),(1.957+.034*k,.001,.001)],t)
        if k==1:ring(x,z,1.805,.188,.201,t)
        if k==2:box(steel,x,1.794,z-.157,.026,.094,.022,5.1)
        for a in (-.6,-.36,-.12,.12,.36,.6):
            for h in (1.712,1.74):
                oval(steel,x+.13*sin(a),h,z-(.155+.008*k)*cos(a),.007,.009,.29)
