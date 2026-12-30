"""Well lining, copper bell and working tackle. Coordinates in courtyard metres."""
from math import sin,cos,tau,pi
from random import Random
from food import forms
from finishes import GOLD,JADE,WALNUT,FIRED_CLAY
def shaft(box,tube,q,part,forge):
    rod,profile,oval=forms(tube,q)
    rng=Random(471)
    def loop(m,x,y,z,r,wire,t=1.6,s=1,n=24):
        def p(i):return x+r*cos(tau*i/n),y+r*s*sin(tau*i/n),z
        for i in range(n):tube(m,p(i),p(i+1),wire,wire,t,7)
    def arc(a,h,r):return r*sin(a),h,r*cos(a)
    for j in range(19):
        h=-1.05-.189*j
        for i in range(14):
            a=(i+.5*(j%2))*tau/14;b=a+tau/14
            r=.49+rng.uniform(-.011,.008)
            t=rng.uniform(.49,.85)
            q(3,arc(a,h,.527),arc(b,h,.527),arc(b,h-.189,.527),arc(a,h-.189,.527),.18,.13,.32)
            def course(H,R,margin):return arc(a+margin,H,R),arc(b-margin,H,R)
            rows=[course(h-.003,.509,.007),course(h-.014,r,.022),course(h-.175,r,.022),course(h-.186,.51,.007)]
            for k,((u,v),(w,x)) in enumerate(zip(rows,rows[1:])):
                q(3,u,v,x,w,.17,.13,t*(1.12-.13*k),rng.random(),rng.random())
            for k in (0,1):
                q(3,rows[0][k],rows[1][k],rows[2][k],rows[3][k],.05,.14,.38)
    rod(3,(0,-4.66,0),(0,-4.55,0),.55,.47,28)
    for i in range(53):
        a=rng.random()*tau;r=.43*rng.random()
        oval(3,r*sin(a),-4.55,r*cos(a),rng.uniform(.012,.06),.022,rng.uniform(.42,.82))
    tube(3,(0,-4.66,0),(0,-1.05,0),.534,.534,.29,32)
    # Stone shelf, rusty washer, recessed key.
    oval(3,0,-3.123,-.414,.266,.071,.96,.78)
    oval(3,-.03,-3.32,-.476,.217,.132,.57,.53)
    for i in range(20):
        def node(j):return .034+.043*sin(j*tau/20),-3.048,-.32+.043*cos(j*tau/20)
        tube(1,node(i),node(i+1),.008,.008,.91,7)
    with part('questDiveKey',(0,-3.234,-.204)):
        loop(GOLD,0,-3.234,-.204,.037,.006,2.1)
        rod(GOLD,(0,-3.234,-.24),(0,-3.234,-.407),.009,1.96)
        for z in (-.38,-.396):box(GOLD,.013,-3.234,z,.033,.011,.009,1.76)
    with part('questDivePrize',(0,0,0)):
        loop(GOLD,0,0,0,.038,.007,2)
        rod(GOLD,(.037,0,0),(.19,0,0),.009,1.96)
        for x in (.163,.187):box(GOLD,x,-.013,0,.01,.031,.011,1.86)
    with part('questDiveSilt',(0,-3.21,-.19)):
        for i in range(38):
            oval(5,rng.uniform(-.144,.144),rng.uniform(-3.29,-3.12),rng.uniform(-.23,-.14),.008,.006,1.2)
    # Rolled rim, brass rivets and a circular opening facing the shelf.
    with part('questDiveBell',(0,0,0)):
        for i in range(40):
            a=i*tau/40;b=a+tau/40
            for y,Y in [(-.29,-.19),(-.19,.19),(.19,.235)]:
                if y==-.19 and 14<=i<26:continue
                q(FIRED_CLAY,arc(a,y,.268),arc(b,y,.268),arc(b,Y,.268),arc(a,Y,.268),.12,.22,1.46)
            if i%2==0:oval(GOLD,.27*sin(a),-.25,.27*cos(a),.008,.008,1.8)
        profile(FIRED_CLAY,0,0,[(.235,.268),(.277,.224),(.311,.116),(.318,.003)],1.42,32)
        # Spun copper seams and four heavy mounting lugs.
        for x in (-.207,.207):
            rod(GOLD,(x,-.21,-.169),(x,.215,-.169),.011,1.48)
            for y in (-.183,.183):oval(10,x,y,-.178,.019,.019,2.3)
        for y in (-.29,.214):tube(GOLD,(0,y,0),(0,y+.021,0),.275,.275,1.7,40)
        loop(GOLD,0,0,-.213,.201,.018,1.8,n=40)
        for i in range(12):
            a=i*tau/12
            oval(10,.2*cos(a),.2*sin(a),-.232,.008,.008,2.14)
        loop(10,0,.345,0,.043,.012,2.3)
        loop(GOLD,0,-.241,-.269,.058,.004,1.9,.45)
        for s in (-1,1):rod(GOLD,(.058,-.241,-.269),(.088,-.241+s*.02,-.26),.004,2)
    for i in range(4):
        with part('questDiveScale'+str(i),(0,0,0)):
            oval(JADE,-.036+i*.021,-.241,-.275,.009,.012,3.8)
    with part('questDiveHose',(6.83,7,5.21)):
        rod(10,(6.83,7.27,5.45),(6.83,7.27,5.14),.027,2)
        loop(GOLD,7.096,6.89,5.182,.022,.003,2,.52)
        for j in range(4):loop(10,6.83,7+.03*j,5.21+.035*j,.266,.02,2.48)
        rod(GOLD,(7.096,7,5.21),(7.096,6.83,5.21),.026,1.7)
    with part('questDiveStand',(8.88,.17,1.98)):
        rod(WALNUT,(8.88,.31,1.98),(8.88,.366,1.98),.307,1.28,16)
        for i in range(3):
            x=8.88+.22*sin(tau*i/3);z=1.98+.22*cos(tau*i/3)
            rod(WALNUT,(x,.011,z),(x,.31,z),.045,1.42)
    weight=forge['weight']
    x,z=9.8-weight['y'],weight['x']-forge['left']
    with part('questDiveWeight',(x,.21,z)):
        profile(10,x,z,[(.001,weight['radius']),(.229,.124),(.25,.004)],1.92)
        loop(10,x,.309,z,.076,.018,2.12)
    with part('questDiveHarness',(9.12,1.28,-.84)):
        for x in (9.04,9.23):
            loop(WALNUT,x,1.28,-.84,.147,.025,1.3,1.88)
            box(GOLD,x,1.02,-.88,.063,.071,.019,1.8)
    with part('questDiveTack',(0,0,0)):
        loop(WALNUT,0,1.11,0,.365,.039,1.32,1.15)
        for x in (-.37,.37):box(GOLD,x,1.16,0,.064,.092,.075,1.9)
    with part('questDiveDraw',(0,0,0)):
        rod(5,(0,1.67,-.11),(0,1.16,-4.52),.019,2.3)
    with part('questDiveAir',(0,0,0)):
        path=[(9.03,.82,1.32),(8.2,.048,1.47),(1.6,.036,1.05),(.86,.06,.52),(.75,.91,.26),(.47,.956,.19),(.26,1,.12)]
        for a,b in zip(path,path[1:]):rod(10,a,b,.023,1.71)
    with part('questDiveSeat',(0,0,0)):
        box(WALNUT,0,.42,.12,.438,.043,.255,1.27)
        for x in (-.193,.193):
            rod(5,(x,.43,.12),(.16,1.196,.106),.013,2.4)
    with part('questDiveWater',(.16,.92,.106)):
        rod(9,(.16,.915,.106),(.16,.923,.106),.149,1.5)
