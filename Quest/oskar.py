"""Oskar only. Cross sections in millimetres, origin between the eyes."""
from math import sin, cos, exp, pi
import numpy as np
from scipy.interpolate import PchipInterpolator

def head(mesh,oval):
    skin=0xd49b78
    levels=np.array([
        [-118,.1,.1,54],[-114,23,32,31],[-105,40,52,21],[-92,54,67,13],
        [-75,63,79,6],[-54,68,85,-1],[-32,74,90,-5],[-14,77,92,-7],
        [0,78,91,-8],[20,79,96,-8],[48,79,95,-10],[73,74,84,-12],
        [100,56,64,-14],[118,22,28,-14],[122,.1,.1,-14]])
    shape=PchipInterpolator(levels[:,0],levels[:,1:],axis=0)
    rows=[]
    for y in np.unique(np.r_[levels[:,0],np.arange(-111,76,3),np.arange(-49,-31,1.5)]):
        w,d,o=shape(y)
        row=[]
        for a in np.linspace(-pi,pi,112,endpoint=False):
            x=w*sin(a)
            c=cos(a)
            z=o+d*c
            if c>0:
                def pad(u,v,s,t):
                    return exp(-((abs(x)-u)/s)**2-((y-v)/t)**2)
                depth=8*c*(1-c*c)+5*pad(32,13,22,10)-5.5*pad(31,0,20,11)
                depth+=3.8*pad(31,0,14,5.8)+6*pad(41,-25,19,21)
                depth+=12*pad(0,-21,10,26)+12.5*pad(0,-36,13,11)
                depth+=7*pad(12,-41,7,6)-2.4*pad(10,-44,4,2.4)
                depth+=4*pad(0,-57,23,16)-1.4*pad(0,-54,3,7)
                smile=2.8*(x/27)**2
                depth+=3.6*pad(6,-64+smile,16,3.8)+4*pad(0,-72+smile,18,4.4)
                depth+=5*pad(0,-94,23,12)-2*pad(0,-80,15,4)
                z+=depth*min(1.,3*c)
            row.append((x*.001,y*.001,z*.001))
        rows.append(row)
    mesh(1,skin,rows,2)
    for side in (-1,1):
        oval(1,skin,side*.076,-.023,-.006,.014,.028,.017,16,10)
        oval(1,0xb87b61,side*.084,-.021,.001,.005,.017,.009,14,8)
        oval(1,skin,side*.082,-.029,.008,.004,.008,.006,12,6)

    # Continuous swept hairline down to the nape, blended into the skull.
    fringe=PchipInterpolator([-pi,-2.35,-1.85,-1.5,-1.3,-1.16,-1,-.68,-.38,.05,.53,.9,1.15,1.29,1.5,1.84,2.4,pi],
                           [-1.22,-.95,-.46,-.08,-.13,-.35,.055,.017,.09,.26,.38,.16,-.31,-.16,-.1,-.46,-1.,-1.22])
    rows=[]
    for t in np.linspace(0,1,39):
        row=[]
        for a in np.linspace(-pi,pi,128,endpoint=False):
            angle=fringe(a)*(1-t)+(pi*.5-.0001)*t
            flow=a+.245*sin(4*t)+.085*sin(5*a+2*t)
            wave=1+(.036*sin(13*flow)+.015*sin(25*a+6*t)+.024*cos(8*a-6*t))*cos(angle)
            y=23+116*sin(angle)
            x=89*sin(a)*cos(angle)*wave
            z=-15+115*cos(a)*cos(angle)*wave
            w,d,o=shape(np.clip(y,-115,120))
            contact=max(0,1-t/.19)**2
            x+=((w-1)*sin(a)-x)*contact
            z+=(o+(d-1)*cos(a)-z)*contact
            row.append((x*.001,y*.001,z*.001))
        rows.append(row)
    mesh(1,0x46291b,rows,4)
    # Fine locks following the actual curvature of the cap. The tips extend
    # a few millimetres past the boundary at the temples and nape.
    cap=np.asarray(rows)
    def sample(t,a):
        j=128*(a+pi)/(2*pi)
        i=int(t)
        k=int(np.floor(j))
        def at(r):
            return cap[r,k%128]*(1-j+k)+cap[r,(k+1)%128]*(j-k)
        return at(i)*(1-t+i)+at(i+1)*(t-i)
    for k in range(72):
        a=k*2*pi/72
        front=max(0,cos(a))
        lock=[]
        width=.025+.034*(.5+.5*cos(k*2.7))
        for t in np.linspace(0,1,16):
            ridge=sin(pi*t)**.75
            row=[]
            for j in np.linspace(0,2*pi,8,endpoint=False):
                angle=a+.22*t*front+.046*sin(5*t+k)+width*ridge*cos(j)
                pt=sample(t*(10+8*front),angle)
                normal=pt-[0,.023,-.015]
                normal/=np.linalg.norm(normal)
                pt=pt+normal*(.001+.0035*ridge*sin(j)+.002*ridge)
                pt[1]-=.009*(1-t)**5*(.55+.45*sin(5*k))
                row.append(pt)
            lock.append(row)
        mesh(1,[0x492c1b,0x362116,0x70472e,0x583219][k%4],lock,4)
