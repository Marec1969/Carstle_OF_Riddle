"""R8-1 guest room. Ceramic wash set and accessible linen cupboard."""
from math import sin,cos,tau,pi
from finishes import WALNUT as oak,LINEN as ivory,STRAW as brass,OLIVE as green
from food import forms

def fittings(wash,closet,box,tube,q,part,level):
    rod,profile,oval=forms(tube,q)
    def feet(x,z,w,d,height):
        for s in (-1,1):
            for t in (-1,1):
                u=x+s*(w/2-.063)
                v=z+t*(d/2-.063)
                profile(oak,u,v,[(h*height,r) for h,r in [(0,.037),(.08,.053),(.17,.032),(.28,.047),(.39,.043),(.65,.027),(.82,.055),(1,.039)]],1.3,12)
    x,z,w,d=wash
    feet(x,z,w,d,.754)
    box(oak,x,.76,z,w,.068,d,1.26)
    box(oak,x,.225,z,w-.051,.05,d-.048,.94)
    box(brass,x,.727,z,w-.038,.013,d-.016,1.32)
    box(oak,x,.857,z+d/2-.024,w-.042,.142,.046,1.27)
    # Turned glazed basin, painted rim and a slightly inset water surface.
    u=x+.167
    profile(ivory,u,z,[(.794,.127),(.818,.128),(.85,.177),(.933,.24),(.958,.253),(.976,.242),(.972,.227),(.93,.208),(.847,.134),(.845,.001)],1.74,32)
    tube(green,(u,.928,z),(u,.949,z),.239,.253,1.04,32)
    tube(brass,(u,.961,z),(u,.968,z),.253,.249,1.59,32)
    rod(9,(u,.895,z),(u,.896,z),.179,1.2,32)
    # Hollow jug with a pulled lip, curved handle and water visible inside its neck.
    a,v=x-.301,z+.074
    profile(1,a,v,[(.794,.082),(.815,.091),(.853,.112),(.932,.133),(1.016,.112),(1.078,.07),(1.154,.063)],1.37,28)
    for h,r in [(.851,.114),(.938,.134),(1.012,.116),(1.085,.072)]:
        tube(ivory,(a,h,v),(a,h+.009,v),r,r,1.65,28)
    for j in range(18):
        t=tau*j/18
        oval(green,a+.13*cos(t),.978,v+.13*sin(t),.012,.023,1.08)
    def lip(i,r,h):
        t=i*tau/32
        spout=max(0,cos(t))**18
        return a+r*cos(t)+.041*spout,h+.019*spout,v+r*sin(t)
    for i in range(32):
        for r,R,h,H,m in [(.063,.081,1.154,1.183,1),(.081,.069,1.183,1.183,ivory),(.069,.051,1.183,1.115,1)]:
            q(m,lip(i,r,h),lip(i+1,r,h),lip(i+1,R,H),lip(i,R,H),.02,.04,1.41)
    rod(9,(a,1.163,v),(a,1.166,v),.064,1.34,32)
    # Highlights at the far edge of the water, below the lip.
    for cx,cz,h,r in [(a,v,1.167,.052),(u,z,.897,.162)]:
        def glint(i):return cx+r*cos(i*.085),h,cz+r*sin(i*.085)
        for i in range(7,17):
            tube(ivory,glint(i),glint(i+1),.0014,.0014,1.42,5)
    def handle(i):
        t=pi*i/18
        return a-.092-.094*sin(t)+.034*cos(t),1.032+.113*cos(t),v
    for i in range(18):tube(1,handle(i),handle(i+1),.018,.018,1.26,9)
    # Woven hand towel over the near edge.
    for i in range(20):
        def hem(k,h):return x-.19+.012*k,h+.009*sin(k*.73),z-.345+.011*sin(k*1.28)
        q(ivory,hem(i,.376),hem(i+1,.376),hem(i+1,.795),hem(i,.795),.04,.21,1.57+.27*cos(i*1.28))
        for h in (.415,.443):
            def stripe(k,y):
                a,b,c=hem(k,y)
                return a,b,c-.002
            q(green,stripe(i,h),stripe(i+1,h),stripe(i+1,h+.012),stripe(i,h+.012),.04,.012,.82)
    box(ivory,x-.07,.801,z-.253,.24,.016,.195,1.67)
    # Lower panel door and two open shelves facing towards the bed.
    x,z,w,d=closet
    feet(x,z,w,d,.178)
    box(oak,x-w/2+.033,.83,z,.044,1.38,d-.048,.61)
    for sign in (-1,1):
        box(oak,x,.815,z+sign*(d/2-.045),w-.032,1.37,.072,1.19)
        box(4,x+.258,.827,z+sign*(d/2-.045),.039,1.32,.044,.88)
    for h in (.154,.585,.908,1.276):
        box(4,x,h,z,w-.024,.046,d-.04,.91)
        box(brass,x+.27,h,z,.008,.008,d-.052,1.22)
    box(oak,x,.371,z,w-.114,.392,d-.152,.64)
    box(oak,x+.237,.371,z,.051,.365,d-.181,1.37)
    box(oak,x+.267,.371,z,.019,.283,d-.269,.82)
    oval(brass,x+.307,.401,z-.296,.027,.028,1.76)
    for h,b,t in [(1.48,.055,1.34),(1.529,.041,.86),(1.57,.045,1.42)]:
        box(oak,x,h,z,w,b,d,t)
    # The same stack is moved in the Quest room animation, never duplicated.
    with part('linen',(z,level+.931,-x)):
        for j in range(3):
            y=.956+j*.05
            box(ivory,x,y,z,.312-.008*j,.048,.367+.007*j,1.39+.083*j)
            box(20,x+.108,y+.025,z,.009,.002,.369+.007*j,.61)
            box(20,x+.157-.004*j,y,z+.098,.004,.046,.01,.65)
            box(20,x,y,z-.185-.0035*j,.31-.008*j,.012,.004,.72)
