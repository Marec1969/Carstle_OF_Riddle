"""R7-1. Ceremonial arms and royal portraits."""
from math import sin,cos,tau,pi
from finishes import WALNUT as oak, LINEN as white, STRAW as gold, OLIVE as emerald
from food import forms
from armoury import suits
from paintings import gallery

def exhibition(room,box,tube,q):
    rod,profile,oval=forms(tube,q)
    ruby,steel=20,10
    def jewel(x,y,z,r,m):
        # Step-cut crown with alternating facets and a gold bezel.
        def p(j,scale,h):
            a=tau*j/8
            return x+r*scale*cos(a),y+r*h,z+r*scale*sin(a)
        for i in range(8):
            q(gold,p(i,1.21,0),p(i+1,1.21,0),p(i+1,1.05,.34),p(i,1.05,.34),.03,.03,1.9)
            tint=(2.72 if m==white else 1.63 if m==emerald else 1.07)
            q(m,p(i,1.05,.34),p(i+1,1.05,.34),p(i+1,.55,.88),p(i,.55,.88),.008,.008,tint*(.62+.31*(i%4)))
            q(m,p(i,.55,.88),p(i+1,.55,.88),p(i+1,0,.89),p(i,0,.89),.01,.01,tint)
        q(white,p(2,1.01,.38),p(3,.99,.41),p(3,.56,.91),p(2,.52,.9),.012,.012,3.8)
    fixtures=[(room['left']-a['x'],9.8-a['y'],a['w'],a['d']) for a in room['furniture']]
    suits(fixtures[:2],box,tube,q,True)
    for k,(x,z,w,d) in enumerate(fixtures[:2]):
        # Gilt crest socket and layered dyed feathers.
        height=1.936+.034*k
        profile(gold,x,z,[(height,.048),(height+.026,.041),(height+.071,.018)],1.86,12)
        for j in range(5):
            def plume(i):
                t=i/9
                return (x+(.12 if not k else -.07)*t+(j-2)*.022*t,
                        height+.059+(.155-.014*abs(j-2))*sin(t*2.37),
                        z+(.207+.024*j)*t*t)
            for i in range(9):
                tube(emerald if k else ruby,plume(i),plume(i+1),.008+.017*sin(pi*i/9),
                     .003+.019*sin(pi*(i+1)/9),.77+.09*j,6)
        # Order chain and enamel medallion follow the curved breastplate.
        for j in range(17):
            t=(j-8)/8
            oval(gold,x+.169*t,1.343+.153*t*t,z-.185+.061*t*t,.014,.017,1.89,.68)
        rod(gold,(x,1.32,z-.183),(x,1.32,z-.213),.047,2.1,14)
        rod(emerald if k else ruby,(x,1.32,z-.213),(x,1.32,z-.225),.031,1.44,8)
        for s in (-1,1):
            box(gold,x,.084,z+s*(d/2+.001),w-.042,.014,.008,1.58)
    for k,(x,z,w,d) in enumerate(fixtures[2:]):
        side=1 if k==0 else -1
        for sign in (-1,1):
            for corner in (-1,1):
                u,v=x+sign*(w/2-.097),z+corner*(d/2-.093)
                profile(oak,u,v,[(0,.06),(.053,.081),(.127,.047),(.195,.058),(.279,.038),(.533,.057),(.568,.077),(.626,.064)],1.26,12)
                for h in (.155,.553):rod(gold,(u,h,v),(u,h+.016,v),.066,1.65)
                u,v=x+sign*(w/2-.023),z+corner*(d/2-.023)
                box(gold,u,.854,v,.024,.218,.024,1.64)
                box(white,u-sign*.019,.854,v,.004,.209,.005,1.71)
            box(oak,x,.585,z+sign*.25,w-.123,.133,.066,1.03)
            box(gold,x,.583,z+sign*.286,w-.176,.018,.009,1.47)
        box(oak,x,.683,z,w,.114,d,1.16)
        box(ruby if k else emerald,x,.747,z,w-.058,.022,d-.062,.39 if k else .57)
        for s in (-1,1):
            for h in (.748,.972):
                box(oak,x+s*(w/2-.017),h,z,.034,.034,d,1.32)
                box(oak,x,h,z+s*(d/2-.017),w,.014 if h>.8 else .034,.024,1.29)
                box(gold,x,h+(.008 if h>.8 else .019),z+s*(d/2-.017),w,.004,.009,1.56)
            # Fine highlights along the glass lid and reflected bands at its corners.
            box(white,x+s*(w/2-.041), .975,z,.004,.004,d-.065,1.87)
            box(white,x,.975,z+s*(d/2-.039),w-.071,.003,.004,1.38)
            for offset in (0,.047):
                u=x+s*(w/2-.164-offset)
                rod(white,(u,.975,z-.284),(u-.139,.975,z-.094),.0023,1.43,5)
        for t in (-.43,.39):
            box(oak,x+t,.782,z,.091,.044,.154,.88)
            box(gold,x+t,.808,z,.098,.011,.158,1.47)
        # Blade tapers from a raised spine into two polished cutting edges.
        def p(u,v,h):return x+side*u,.831+h,z+side*v
        for s in (-1,1):
            for a,b,r,R in [(-.844,-.612,.001,.039),(-.612,.424,.039,.061)]:
                q(steel,p(a,0,.016),p(b,0,.018),p(b,s*R,0),p(a,s*r,0),.48,.04,7.91 if s>0 else 4.77)
                q(white,p(a,s*r,0),p(b,s*R,0),p(b,s*(R-.009),.004),p(a,s*r,.002),.26,.012,1.97)
            rod(gold,p(.424,0,.012),p(.393,.188*s,.012),.029,1.91,12)
            rod(gold,p(.393,.187*s,.012),p(.333,.222*s,.012),.023,1.66)
            for j in range(4):
                jewel(*p(.417-j*.009,s*(.064+j*.04),.038),.016,white if j%2==0 else ruby if k else emerald)
            jewel(*p(.336,s*.221,.033),.025,white)
        rod(oak,p(.436,0,.013),p(.753,0,.013),.036,.76,12)
        for j in range(9):
            u=.452+.036*j
            rod(gold,p(u,0,.013),p(u+.009,0,.013),.04,1.76,12)
        crown=emerald if k else ruby
        for u,r in [(.424,.059),(.792,.052)]:
            oval(gold,*p(u,0,.014),r*1.17,.045,1.79)
            jewel(*p(u,0,.052),r*.81,crown)
        for j in range(5):jewel(*p(.32-j*.061,0,.018),.019-.002*j,white if j%2==0 else crown)
    lamp=room['chandelier']
    x,z=room['left']-lamp['x'],9.8-lamp['y']
    n,r=lamp['count'],lamp['r']
    def spoke(i,r,h):return x+r*cos(i*tau/n),h,z+r*sin(i*tau/n)
    profile(gold,x,z,[(1.929,.004),(1.99,.052),(2.03,.104),(2.1,.051),(2.171,.032),(2.28,.071),(2.32,.031),(2.389,.046)],1.24,16)
    for i in range(n):
        for h,b,t in [(2.014,.016,1.18),(2.074,.022,1.37)]:
            rod(gold,spoke(i,r-.075,h),spoke(i+1,r-.075,h),b,t)
        if i%3==0:rod(gold,spoke(i,.044,2.297),spoke(i,r-.075,2.061),.013,1.18)
        rod(gold,spoke(i,.065,2.06),spoke(i,.36,1.995),.016,1.18)
        rod(gold,spoke(i,.36,1.995),spoke(i,r,2.047),.017,1.28)
        u,_,v=spoke(i,r,0)
        profile(gold,u,v,[(2.025,.022),(2.068,.032),(2.091,.066),(2.107,.066),(2.112,.022)],1.34,12)
        rod(white,(u,2.11,v),(u,2.242,v),.026,1.87,12)
        profile(1,u,v,[(2.243,.004),(2.266,.019),(2.283,.016),(2.326,.001)],5.4,8)
        oval(white,*spoke(i,r-.075,1.983),.019,.044,2.54)
    gallery(room,box,q)
