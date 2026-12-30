"""Hand-sized inventory representations. Coordinates follow the pointing axis."""
from math import sin,cos,tau
from pathlib import Path
import runpy
from masonry import SILVER, PEARL, RUBY, OPAL, OAK, WALNUT
from finishes import GOLD, LEATHER, LINEN

def hand_items(box,tube,part):
    items=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Quest/inventory.py'))['items']
    def block(m,x,y,z,w,h,d,k=1):box(m,x,y-40,z,w,h,d,k)
    def rod(m,a,b,r,k=1,end=None):
        def p(v):return v[0],v[1]-40,v[2]
        tube(m,p(a),p(b),r,r if end is None else end,k,10)
    def ring(m,y,r,t=.004,k=1,z=0):
        def p(i):return r*cos(i*tau/20),y+r*sin(i*tau/20),z
        for i in range(20):rod(m,p(i),p(i+1),t,k)
    def vessel(m,points):
        for (y,r),(v,s) in zip(points,points[1:]):rod(m,(0,y,0),(0,v,0),r,1.08,s)
    for i,(name,_) in enumerate(items):
        if name in ('Empty','Pole','Apple'):continue
        with part('questBag%02d'%i,(0,-40,0)):
            if name.endswith('Key'):
                m=GOLD if name=='HatchKey' else SILVER
                k=1.22 if name=='IronKey' else 1.55
                ring(m,.126,.026,.005,k)
                if name!='IronKey':ring(m,.126,.014,.003,k)
                rod(m,(0,-.015,0),(0,.105,0),.007,k)
                for y in (.017,.086,.096):rod(m,(0,y,0),(0,y+.006,0),.01,k*1.35)
                for j in range(3):
                    w=(.027,.017,.024)[j]
                    block(m,w/2,-.01+.009*j,0,w,.007,.012,k)
            elif name=='Knife':
                rod(WALNUT,(0,-.025,0),(0,.044,0),.012)
                block(GOLD,0,.045,0,.04,.008,.018)
                for j in range(8):
                    block(SILVER,.001*j,.055+j*.018,0,.028-.00035*j*j,.018,.006,1.3)
            elif name in ('Letter','Reply','Invite','DancePlan','Confession','Sheet'):
                sheet=name=='Sheet'
                block(LINEN,0,.055,0,.155,.115,.045 if sheet else .007,1.25)
                for j in range(5):
                    block(OAK if not sheet else PEARL,-.013,.028+j*.014,.005 if not sheet else .024,.081+.007*(j%3),.002,.002,.67)
                if name in ('Invite','Letter'):rod(RUBY,(.044,.034,.004),(.044,.034,.011),.016)
            elif name in ('Silver','Gold','BirdCup','Mug','Jug','Bell'):
                m={'Silver':SILVER,'Gold':GOLD,'BirdCup':GOLD,'Jug':OPAL,'Bell':LEATHER,'Mug':OAK}[name]
                if name=='Bell':
                    vessel(m,[(0,.083),(.012,.087),(.023,.078),(.117,.065),(.137,.03),(.138,.001)])
                    block(OPAL,0,.073,.071,.082,.043,.009)
                elif name in ('Mug','Jug'):
                    vessel(m,[(0,.041),(.064,.062),(.105,.034),(.114,.042)])
                    for a,b in [(0,.061),(.061,0)]:rod(m,(.033,.031+a,0),(.085,.044+b*.5,0),.007)
                    rod(m,(.085,.044,0),(.085,.075,0),.007)
                else:
                    vessel(m,[(0,.046),(.014,.02),(.066,.008),(.094,.042),(.143,.056),(.15,.059)])
                    rod(RUBY,(0,.103,.044),(0,.103,.053),.008)
                    if name!='Silver':
                        for side in (-1,1):
                            rod(m,(side*.021,.079,0),(side*.078,.146 if name=='BirdCup' else .116,0),.007)
                            rod(m,(side*.078,.116,0),(side*.054,.14,0),.005)
            elif name in ('Bread','Roll'):
                r=.081 if name=='Bread' else .052
                vessel(OAK,[(0,r*.78),(.025,r),(.063,r*.68),(.078,.002)])
            elif name in ('Hose','Cord','Harness'):
                for j in range(3):ring(GOLD if name=='Cord' else LEATHER,.064,.06,.008,1,-.018*j)
                block(SILVER,0,.008,.005,.024,.021,.022)
            elif name=='Swallow':
                for sign in (-1,1):
                    rod(GOLD,(0,.03,0),(.075*sign,.093,0),.018,1,.002)
                    rod(GOLD,(0,.03,0),(.032*sign,-.018,0),.009,1,.002)
            elif name=='Board':block(OAK,0,.058,0,.176,.13,.018)
            elif name=='Weight':
                vessel(SILVER,[(0,.056),(.08,.034)])
                ring(SILVER,.101,.022)
            elif name=='Charcoal':rod(10,(0,0,0),(0,.114,0),.011,.46)
            elif name=='Stamp':vessel(WALNUT,[(0,.046),(.026,.046),(.036,.014),(.098,.019)])
            elif name=='Foot':vessel(GOLD,[(0,.041),(.018,.04),(.028,.017),(.091,.018)])
            elif name=='Cylinder':vessel(GOLD,[(0,.025),(.013,.029),(.12,.025),(.127,.03)])
            else:raise ValueError(name)
