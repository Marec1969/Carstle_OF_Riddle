"""Hand surfaces in mm. +X is dorsal, -Y towards fingertips, +Z radial.
Tags 5..8 identify digits, 9 the thumb, 10 palm, 11 seam. Both
skins use the same local landmarks so grips can share the contact model.
"""
from math import sin, cos, tau, pi
import numpy as np
from scipy.interpolate import PchipInterpolator


def hand(mesh, joint, skin, glove=False):
    n = 16 if glove else 10
    def surface(tag, rows, color=skin):
        mesh(joint,color,np.asarray(rows)*.001,tag)

    # Spread the metacarpals from the narrower wrist, with a shallower
    # concave palm and soft pads along the thenar and little-finger edges.
    sections = np.array([
        [-16,21,26,0,0],[0,20,29,0,0],[14,19,32,-1,1],
        [34,18,38,-1,2],[52,16,41,0,1],[68,14,42,1,0],
        [77,11,40,1,1],[84,6,36,0,2],[87,.5,30,0,2]])
    shape=PchipInterpolator(sections[:,0],sections[:,1:],axis=0)
    rows=[]
    for t in np.linspace(-16,87,24):
        d,w,x,z=shape(t)
        row=[]
        for a in np.linspace(0,tau,2*n,endpoint=False):
            u,v=cos(a),sin(a)
            lateral=np.sign(v)*abs(v)**.79
            height=np.sign(u)*abs(u)**.76
            pad=max(0,-u)*sin(pi*max(t,0)/87)**2
            if glove and t<12:
                w*=.81+.19*max(0,t)/12
            arch=4.2*lateral**2
            ridge=2.1*cos(lateral*4*pi+pi)*max(u,0)*max(0,t/87)
            offset=max(0,-t/16) if glove else 0
            row.append((x+d*height-arch+pad*(3-7*lateral*lateral)+ridge+6*offset,
                        -t+max(0,-lateral)**2*max(0,t-52)*.28,z+w*lateral-10*offset))
        rows.append(row)
    surface(10,rows)

    # Proximal, middle and terminal phalanges. Shallow paired creases
    # delimit joints, with a tapered pad and a rounded nail bed.
    for digit,(z,start,length,r,spread) in enumerate([
            (30,74,78,10.3,4),(10,77,83,10.5,1),(-10,75,77,9.9,-2),(-29,68,64,8.9,-5)]):
        rows=[]
        for u,w in [(0,.78),(.065,1.04),(.15,1.01),(.34,.88),(.415,.93),
                    (.45,.96),(.48,.88),(.53,.87),(.66,.8),(.705,.84),
                    (.745,.79),(.82,.77),(.885,.74),(.94,.63),(.975,.43),(.996,.19),(1,.015)]:
            row=[]
            for a in np.linspace(0,tau,n,endpoint=False):
                x=r*w*cos(a)-.003*z*z+1.6*(1-u)+1.4*max(0,1-u*4)
                row.append((x,-start-length*u,z+spread*u+r*w*sin(a)))
            rows.append(row)
        surface(5+digit,rows)
        if not glove:
            # Thin curved plate set into each distal pad.
            nail=[]
            for u,w in [(.78,.28),(.804,.49),(.88,.52),(.93,.44),(.947,.19)]:
                row=[]
                for a in np.linspace(0,tau,n,endpoint=False):
                    lateral=w*sin(a)
                    depth=np.interp(u,[.78,.885,.947],[.81,.76,.62])
                    x=r*((depth**2-lateral**2)**.5+.058*cos(a))-.003*z*z+1.6*(1-u)
                    row.append((x,-start-length*u,z+spread*u+r*lateral))
                nail.append(row)
            surface(5+digit,nail,0xeeb697 if skin==0xd49372 else 0xf3bfa8)

    # The thumb runs out of the heel of the palm at an opposing angle.
    rows=[]
    for t,x,z,d,w in [(5,-6,16,6,9),(16,-10,21,13,16),(32,-14,26,14,17),
            (46,-18,33,13,14),(57,-21,39,11,12),(69,-23,45,10,11),
            (75,-24,47,10.6,11.4),(81,-25,48,9.5,10.3),(92,-26,49,9.4,10),
            (98,-26,49,8,8),(102,-26,49,5,5),(104,-26,49,.3,.3)]:
        rows.append([(x+d*cos(a),-t,z+w*sin(a)) for a in np.linspace(0,tau,n,endpoint=False)])
    surface(9,rows)
    if glove:
        # Dark wrist lining tucked inside the existing open cuff.
        lining=[]
        axis=np.array([16.,-38.,56.])
        axis/=np.linalg.norm(axis)
        u=np.cross(axis,[0,1,0])
        u/=np.linalg.norm(u)
        v=np.cross(axis,u)
        for t,r in [(1,.1),(1,33.9),(5,33.9),(6,.1)]:
            lining.append([np.array([0,0,26])+t*axis+r*(cos(a)*u+sin(a)*v)
                           for a in np.linspace(0,tau,16,endpoint=False)])
        surface(12,lining)
        # Raised, rolled leather welt across the back of the glove.
        rows=[]
        for u in np.linspace(-.82,.82,28):
            x=19*(1-abs(u)**(2/.79))**.38-4.2*u*u
            rows.append([(x+.95*cos(a),-17+6*u*u+.95*sin(a),1+33*u)
                         for a in np.linspace(0,tau,6,endpoint=False)])
        surface(11,rows)
