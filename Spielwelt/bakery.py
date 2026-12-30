"""R5 in local coordinates of the wing opposite the courtyard gate."""
from finishes import WALNUT, LINEN, STRAW
from math import sin,cos,pi
from random import Random
from food import forms

def bakery(room,box,tube,q,part):
    rod,profile,oval=forms(tube,q)
    rand=Random(513).uniform
    clay,stone,oak,bark,iron=1,3,4,5,10
    from north_rooms import shell
    oven,table,ingredients,goods,boards=shell(room,box,rand)
    def bread(x,y,z,r,stretch=1,dough=False):
        h=r*.63
        m=LINEN if dough else clay
        tone=1.94 if dough else rand(1.7,2.25)
        profile(m,x,z,[(y,.001),(y+.006,r*.88),(y+h*.43,r),(y+h*.8,r*.8),
                       (y+h,r*.42),(y+h*1.04,.001)],tone,14,stretch)
        if not dough:
            for a in (-.41,0,.41):
                rod(clay,(x+r*(a-.13),y+h*(1.025-.29*abs(a)),z-r*.28*stretch),
                    (x+r*(a+.13),y+h*(1.025-.29*abs(a)),z+r*.28*stretch),r*.048,2.84,7)
    def bun(x,y,z):
        bread(x,y,z,.077)
        last=(x,y+.054,z)
        for i in range(1,35):
            t=i*.43;r=.00182*i
            p=(x+r*cos(t),y+.054-.028*(i/34)**2,z+r*sin(t))
            tube(clay,last,p,.005,.005,.66,6)
            last=p

    x,z,w,d=oven
    front=z-d/2
    # Deep hearth with individual arch stones and a continuous inner vault.
    box(stone,x,.465,z,w-.025,.93,d-.02,.55)
    for j in range(4):
        for i in range(5):
            box(stone,x+(i-2)*w/5,.112+j*.225,front+.066,w/5-.008,.217,.138,rand(.82,1.21),2.2)
    box(stone,x,.955,z,w,.105,d,1.36)
    box(iron,x,1.42,z+.49,w-.1,.84,.05,.41)
    box(stone,x,2.09,z+.12,w-.09,.57,d-.28,.89)
    for side in (-1,1):
        for i in range(4):
            box(stone,x+side*.85,1.126+i*.245,z+.09,.49,.239,d-.19,rand(.83,1.12))
        for i in range(2):box(clay,x+side*.594,1.077+i*.146,front+.136,.17,.14,.18,1.13)
    for i in range(17):
        a,b=i*pi/17,(i+1)*pi/17
        def arch(t,r,v):return x+r*cos(t),1.30+r*sin(t),front+v
        for v in (.048,.24):
            q(clay,arch(a,.505,v),arch(b,.505,v),arch(b,.681,v),arch(a,.681,v),.15,.18,rand(1.07,1.64))
        for r in (.505,.681):
            q(clay,arch(a,r,.048),arch(a,r,1),arch(b,r,1),arch(b,r,.048),.6,.12,.87)
        q(stone,arch(a,.681,.18),arch(b,.681,.18),(x+.681*cos(b),2.02,front+.18),
          (x+.681*cos(a),2.02,front+.18),.2,.47,.86)
    for i in range(18):
        oval(clay,x+rand(-.47,.47),1.044,front+rand(.65,.97),.051,rand(.02,.062),rand(2.1,3.32))
    for j in (-1,1):bread(x+j*.289,1.009,front+.498,.144,.86)
    for stage in (3,4,5):
        with part('batch'+str(stage),(0,0,0)):
            bread(x,1.009,front+.392,.137,1.28,stage==3)

    for i in (-2,-1,1,2):bread(x+i*.188,1.009,front+.155,.076)
    with part('peel',(0,0,0)):
        box(oak,x,1.025,front+.392,.285,.033,.389,1.71)
        rod(oak,(x,1.041,front+.217),(x,1.14,front-.81),.023,1.73)
    for i in range(2):
        with part('hung'+str(i),(0,0,0)):
            u=x+.746+.224*i
            box(iron,u,1.82,front-.045,.123,.036,.164,2)
            rod(WALNUT,(u,.24,front-.096),(u,2.12,front-.096),.023,1.46)
            box(WALNUT,u,.46+i*.076,front-.075,.196,.349,.039,2.1)
            for h in (.44,.53):rod(iron,(u,h,front-.109),(u,h,front-.123),.012,2)
    x,z,w,d=table
    for side in (-1,1):
        for edge in (-1,1):box(WALNUT,x+side*(w/2-.09),.435,z+edge*.308,.106,.87,.106,.86)
        box(WALNUT,x,.766,z+side*.31,w-.095,.148,.075,.94)
        box(WALNUT,x+side*(w/2-.09),.251,z,.077,.088,.68,1.03)
    box(oak,x,.251,z,w-.12,.092,.084,.95)
    for j in range(5):box(oak,x,.86,z+(j-2)*d/5,w,.093,d/5-.004,1.47+j*.055)
    for i in range(65):
        u=x+rand(-.44,.32);v=z+rand(-.25,.25)
        oval(stone,u,.908,v,rand(.011,.045),.003,2.03)
    for stage in (0,1,2,6):
        with part('batch'+str(stage),(0,0,0)):
            if stage==0:
                for i in range(4):oval(stone,x-.28+i*.135,.97,z-.06+.046*sin(i*3.9),.145,.073,1.97)
            elif stage==1:bread(x-.12,.912,z-.057,.258,.62,True)
            else:bread(x-.12,.912,z-.057,.137,1.28,stage==2)
    bread(x+.224,.912,z-.048,.104,1.23,True)
    bread(x-.474,.912,z-.048,.104,1.23,True)
    profile(WALNUT,x+.514,z-.04,[(.908,.088),(.951,.133),(1.074,.181),(1.076,.164),(.973,.09)],1.66)
    oval(LINEN,x+.514,1.034,z-.04,.15,.051,2.11)
    rod(oak,(x-.58,.95,z+.228),(x+.14,.95,z+.228),.018,1.07)
    rod(oak,(x-.444,.95,z+.228),(x,.95,z+.228),.045,1.79,16)
    for kind,(x,z,w,d) in enumerate((ingredients,goods,boards)):
        levels=(5,4,3)[kind]
        for side in (-1,1):
            for edge in (-1,1):
                box(WALNUT,x+side*(w/2-.033),levels*.194,z+edge*(d/2-.043),.065,levels*.388,.068,.78)
        for j in range(levels):
            h=.185+j*.406
            box(WALNUT,x,h-.027,z,w,.054,d,1.26)
            if kind==0:
                for k in (-1,0,1):
                    u=z+k*.325
                    if j%2==0:
                        profile(LINEN,x,u,[(h,.101),(h+.07,.142),(h+.21,.13),(h+.282,.064),(h+.32,.1),(h+.326,.001)],1.34,12)
                        rod(bark,(x,h+.269,u),(x,h+.288,u),.076,1.87)
                    else:
                        profile(clay,x,u,[(h,.085),(h+.146,.13),(h+.211,.086),(h+.242,.099),(h+.25,.001)],1.3+.39*k)
                        rod(oak,(x,h+.241,u),(x,h+.267,u),.103,1.41)
            elif kind==1:
                if j in (0,3):
                    for k in (-1,0,1):bread(x,h,z+k*.29,.165,.79)
                else:
                    for side in (-1,1):
                        for k in range(5):
                            p=(x+side*.091,h,z+(k-2)*.167)
                            if j==2:bun(*p)
                            else:bread(*p,.074)
            else:
                for k in range(3-j):
                    box(oak,x+rand(-.025,.025),h+.019+k*.039,z+rand(-.045,.045),.33,.038,.81,rand(1.25,1.8))
