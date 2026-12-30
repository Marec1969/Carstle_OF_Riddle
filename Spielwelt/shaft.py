"""T2, empty shaft behind the windlass room. Coordinates in world metres."""
from math import asin, cos, sin, tau, pi, sqrt
from random import Random
from masonry import PORTAL, SLATE
from finishes import WALNUT

def shaft(plan,box,tube,q):
    rng=Random(207)
    x,z=-8,8
    R=plan['radius']
    entry=plan['entryZ']
    low,high=entry-plan['width']/2,entry+plan['width']/2
    lintel=plan['height']
    deck=plan['deck']
    half=plan['hatch']/2
    def p(t,y,r=R):
        return x+r*cos(t),y,z+r*sin(t)
    def face(m,a,b,y,h,r,shade):
        q(m,p(a,y,r),p(b,y,r),p(b,h,r),p(a,h,r),.27,.14,shade)
    # Continuous mortar backing with the same cut as the dressed stone.
    start=asin((high-z)/R)
    stop=tau+asin((low-z)/R)
    for row in range(36):
        y=row*.35
        a=start if row<6 else -.12*(row%2)
        last=stop if row<6 else a+tau
        while a<last-.001:
            b=min(last,a+rng.uniform(.19,.32))
            if last-b<.13:b=last
            face(3,a,b,y,y+.35,R+.056,.46)
            r=R+rng.uniform(-.009,.008)
            k=rng.uniform(.87,1.15)*(.86+.24*y/deck)
            face(3,a+.003,b-.003,y+.007,y+.343,r,k)
            for u,v,h in [(a+.003,b-.003,y+.007),(b-.003,a+.003,y+.343)]:
                q(3,p(u,h,r),p(v,h,r),p(v,h,R+.06),p(u,h,R+.06),.24,.03,k*.68)
            for t in (a+.003,b-.003):
                q(3,p(t,y,r),p(t,y+.35,r),p(t,y+.35,R+.06),p(t,y,R+.06),.14,.02,k*.69)
            a=b
    # Radial flagstones, with a solid centre and no central post.
    for i in range(48):
        q(3,p(i*tau/48,-.009,2.24),p((i+1)*tau/48,-.009,2.24),(x,-.009,z),(x,-.009,z),.4,.4,.65)
    for j in range(5):
        n=8*(j+1)
        for i in range(n):
            a,b=(i+j*.31)*tau/n,(i+1+j*.31)*tau/n
            r,s=j*.45,(j+1)*.45
            q(SLATE,p(a,0,s),p(b,0,s),p(b,0,r),p(a,0,r),.2,.2,rng.uniform(.96,1.32))
    # Straight passage through the haunch of the tower, clear of the winch.
    def reveal(v):return x+sqrt(R**2-(v-z)**2)
    for v,side in [(low,-1),(high,1)]:
        edge=reveal(v)
        for i in range(7):
            box(3,(edge-5.39)/2,.15+.30*i,v+side*.073,-5.39-edge+.08,.296,.122,rng.uniform(.84,1.12))
            box(PORTAL,-5.39,.15+.30*i,v+side*.062,.135,.296,.148,1.16+.06*(i%3))
    box(PORTAL,-5.39,lintel+.081,entry,.163,.186,plan['width']+.33,1.27)
    for i in range(6):
        a,b=low+i*plan['width']/6,low+(i+1)*plan['width']/6
        for y,m in [(-.002,SLATE),(lintel,3)]:
            q(m,(-5.4,y,a),(-5.4,y,b),(reveal(b)-.13,y,b),(reveal(a)-.13,y,a),.4,.09,1.18)
    # A small attic under the roof. Split the planking at the actual opening.
    for side in (-1,1):
        box(4,x+side*(half+.76),deck-.062,z,1.52,.04,4.5,.69)
        box(4,x,deck-.062,z+side*(half+.76),half*2,.04,1.52,.69)
    for j in range(-9,9):
        u=(j+.5)*half/3
        span=sqrt((R+.12)**2-u*u)
        for a,b in ([(-span,-half),(half,span)] if -3<=j<3 else [(-span,span)]):
            box(4,x+u,deck-.055,z+(a+b)/2,half/3-.002,.11,b-a,rng.uniform(.9,1.31))
    for side in (-1,1):
        box(WALNUT,x+side*(half+.085),deck-.143,z,.17,.246,4.26,1.33)
        box(WALNUT,x,deck-.14,z+side*(half+.078),half*2,.24,.156,1.48)
        for other in (-1,1):
            box(10,x+side*(half+.083),deck-.27,z+other*(half+.078),.178,.02,.15,3.8)
            tube(10,(x+side*(half+.083),deck-.273,z+other*(half+.078)),
                 (x+side*(half+.083),deck-.304,z+other*(half+.078)),.033,.026,5,8)
    # Lid folded back onto the attic floor, with two iron hinge straps.
    for j in range(6):
        box(4,x+(j-2.5)*half/3,deck+.039,z+2*half,half/3-.006,.078,2*half,1.17)
    for s in (-1,1):
        u=x+s*half*.63
        box(10,u,deck+.091,z+half*1.76,.078,.027,half*1.62,3.64)
        tube(10,(u-.087,deck+.055,z+half),(u+.087,deck+.055,z+half),.044,.044,4.2,10)
    # Light timber lining and exposed rafters visible through the hatch.
    for i in range(32):
        a,b=i*tau/32,(i+1)*tau/32
        q(4,p(a,12.58,2.24),p(b,12.58,2.24),p(b,17.04,.05),p(a,17.04,.05),.2,1.8,rng.uniform(1.94,2.71))
        if i%4==0:tube(WALNUT,p(a,12.58,2.16),p(a,17,.025),.092,.056,1.38,8)
    box(4,x,16.98,z,.2,.13,.2,1.72)

def galleries(plan,batches,box,tube,part):
    """Carve the tower skins and wall returns, then fit level oak galleries."""
    import numpy as np
    from masonry import OAK
    walk=plan['walkway']
    x,z=walk['x'],walk['z']
    r,h=walk['width']/2,walk['height']
    from reveals import cut
    for y in (2.8,5.6):
        for m in (0,1,3,4,5,6,10,20):
            mesh=cut(batches[m],(x-r,y-.012,5.32),(x+r,y+h,z+r))
            batches[m]=cut(mesh,(x-r,y-.012,z-r),(-5.28,y+h,z+r))
        def block(m,a,b,c,w,d,e,k=1):box(m,a,y+b,c,w,d,e,k)
        # Planks butt at the turn. No central support or intermediate floor.
        for i in range(22):
            d=(z+r-5.4)/22
            block(OAK,x,-.059,5.4+(i+.5)*d,2*r,.116,d-.002,1.32+.09*(i%3))
        for i in range(4):
            w=(-5.4-x-r)/4
            block(OAK,x+r+(i+.5)*w,-.059,z,w-.002,.116,2*r,1.42)
        for side in (-1,1):
            block(WALNUT,x+side*(r-.06),-.157,(5.4+z+r)/2,.115,.138,z+r-5.4,1.4)
        # Solid masonry returns at both ends, clear of the centre line.
        for a,b,c,w in [(x-r-.05,5.57,6.12,.10),(x+r+.05,5.57,7.06,.10)]:
            block(3,a,h/2,(b+c)/2,w,h,c-b,1.19)
        block(3,(x-r-5.57)/2,h/2,z+r+.05,-5.57-x+r,h,.10,1.13)
        block(3,(-5.57+x+r)/2,h/2,z-r-.05,-5.57-x-r,h,.10,1.16)
        block(3,x,h+.065,6.315,.9,.13,1.49,1.18)
        block(3,(-5.57+x-r)/2,h+.065,z,-5.57-x+r,.13,.9,1.11)
        # Guard posts with iron collars, rails and diagonal braces.
        for a,start,end in [(x-r,6.12,z+r),(x+r,7.06,z-r)]:
            count=4 if a<x else 2
            for i in range(count+1):
                c=start+(end-start)*i/count
                block(OAK,a,.49,c,.075,1.12,.075,1.39)
                for b in (.12,.93):block(10,a,b,c,.082,.062,.082,3.8)
                if i<count:
                    tube(WALNUT,(a,y+.18,c),(a,y+.93,c+(end-start)/count),.027,.027,1.48,7)
            for b in (.17,1.04):block(OAK,a,b,(start+end)/2,.083,.073,end-start+.06,1.57)
        for side in (0,1):
            # Side 0 faces the library wing. Side 1 faces the gate wing.
            def fit(m,u,b,v,w,d,e,k):
                if side:block(m,-5.45+v,b,z+u,e,d,w,k)
                else:block(m,x+u,b,5.45-v,w,d,e,k)
            for s in (-1,1):
                for j in range(7):
                    fit(PORTAL,s*(r+.042),.15+.30*j,0,.108,.295,.242,1.13+.09*(j%3))
            fit(PORTAL,0,h+.069,0,2*r+.26,.162,.25,1.29)
            if y>3:continue
            with part('gallery'+str(side),(-5.45,y,z) if side else (x,y,5.45)):
                for j in range(6):
                    fit(4,(j-2.5)*.15,h/2,0,.147,h-.018,.061,1.02+.075*(j%3))
                for b in (.24,1.85):
                    fit(10,0,b,0,.888,.086,.084,3.2)
                    for j in range(5):fit(10,(j-2)*.186,b,0,.021,.021,.103,5)
                for s in (-1,1):
                    fit(10,.315,1.04,s*.041,.091,.164,.033,3.11)
                    fit(10,.315,1.04,s*.065,.038,.105,.044,5.2)
