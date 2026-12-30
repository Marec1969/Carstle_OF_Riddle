"""Sculpted heads in joint-local coordinates. Eye line at y=0, forward +Z."""
from math import sin, cos, pi, tau, exp
import numpy as np
from scipy.interpolate import PchipInterpolator

def heroine(lina,mesh,oval,cord,skin,hair,hood,trim,brass):
    # Horizontal sections in mm, measured from the eye plane. Interpolate the
    # silhouette separately from the features so cheeks stay rounded in profile.
    sections=np.array([
        [-109,1,1,58],[-106,17,22,44],[-99,30,40,32],[-85,44,58,16],
        [-67,56,71,6],[-46,65,81,-2],[-23,71,85,-4],[0,72,84,-5],
        [19,74,89,-6],[43,75,90,-9],[66,72,81,-12],[88,62,70,-13],
        [106,43,47,-13],[117,18,21,-12],[119,1,1,-12]],float)
    if lina:
        sections[:,1]*=1.032
        sections[:6,0]*=.972
    shape=PchipInterpolator(sections[:,0],sections[:,1:],axis=0)
    rows=[]
    for y in np.unique(np.r_[sections[:,0],np.arange(-101,60,3),np.arange(-48,-34,1.5)]):
        w,d,offset=shape(y)
        row=[]
        for a in np.linspace(-pi,pi,88,endpoint=False):
            x=w*sin(a)
            def bump(cx,cy,dx,dy):
                return exp(-((abs(x)-cx)/dx)**2-((y-cy)/dy)**2)
            z=offset+d*cos(a)
            if cos(a)>0:
                # Broad face plane, orbital rim, lids, malar pads, nasal bridge,
                # alae, philtrum, smiling upper and lower lips and chin.
                relief=8*sin(a)**2*cos(a)
                relief+=4*bump(32,15,23,9)-5*bump(32,0,20,11)
                relief+=3.8*bump(32,0,13,5.8)
                relief+=(7 if lina else 5)*bump(40,-27,22,20)
                relief+=11*bump(0,-20,9,24)+(16 if lina else 18)*bump(0,-38,10,9)
                relief+=8*bump(11,-41,6,6)-2.5*bump(7,-45,3,2)
                relief+=4*bump(0,-60,28,18)-1.4*bump(0,-54,3,6)
                smile=4*(x/26)**2
                relief+=3*bump(6,-61+smile,14,3)+4*bump(0,-68+smile,17,4)
                relief+=4*bump(0,-91,20,9)
                z+=relief*min(1,cos(a)*3)
            row.append((x*.001,y*.001,z*.001))
        rows.append(row)
    mesh(1,skin,rows,3 if lina else 2)
    for s in (-1,1):
        oval(1,skin,s*.072,-.018,-.003,.014,.028,.016,14,9)
        oval(1,0xb16e53,s*.081,-.019,.005,.006,.016,.009)

    def lock(j,c,points,width,depth=None,n=16,sides=8):
        controls=np.array(points)
        rows=[]
        for t in np.linspace(0,1,n):
            u=1-t
            a,b,c1,d=controls
            p=u**3*a+3*u*u*t*b+3*u*t*t*c1+t**3*d
            tangent=u*u*(b-a)+2*u*t*(c1-b)+t*t*(d-c1)
            tangent/=np.linalg.norm(tangent)
            across=np.cross(tangent,[0,0,1])
            across/=max(np.linalg.norm(across),.001)
            other=np.cross(across,tangent)
            r=.08+.92*sin(pi*t)**.44
            rows.append([p+r*(width*across*cos(q)+(depth or width)*other*sin(q))
                         for q in np.linspace(0,tau,sides,endpoint=False)])
        mesh(j,c,rows)

    # Offset centre part with swept, tapering strands instead of a rigid fringe.
    palette=([0x813c21,0x964a25,0xaa572f,0x77381e,0xb46537] if lina else
             [0x412319,0x533023,0x663b29,0x37221c,0x79503a])
    # Continuous scalp from the hairline to the crown. Each side sweeps
    # towards the temple, with additional fine strands along the silhouette.
    rows=[]
    for t in np.linspace(0,1,25):
        row=[]
        for a in np.linspace(-pi,pi,96,endpoint=False):
            u=abs(a)
            border=np.interp(u,[0,.36,.72,1.05,1.21,1.48,1.9,pi],
                             [.36,.41,.30,.15,-.11,-.39,-1.06,-1.48])
            theta=border+(pi*.5-.001-border)*t
            wave=1+.015*sin(14*a+4*t)+.008*sin(23*a-8*t)+.021*sin(6*a-5*t)
            y=.021+.114*sin(theta)
            x=.091*wave*sin(a)*cos(theta)
            z=-.014+.114*wave*cos(a)*cos(theta)
            if t<.24 and u<1.6:
                w,d,o=shape(y*1000)
                contact=(1-t/.24)**2*min(1,(1.6-u)*3)
                x+=(.001*w*sin(a)-x)*contact
                z+=(.001*(o+d*cos(a))-z)*contact
            row.append((x,y,z))
        rows.append(row)
    mesh(1,hair,rows,4)
    oval(1,hair,0,-.041,-.052,.079,.084,.061,24,12)
    for s in (-1,1):
        # Fine flyaways follow the temples, the crown carries continuous texture.
        for i in range(4):
            t=i/3
            lock(1,palette[i%5],[(s*.012,.086+.011*t,.058-.01*t),
                  (s*.079,.074+.021*t,.073-.014*t),
                  (s*.081,.018,.033-.012*t),
                  (s*.074,-.028-.033*t,-.021-.012*t)],.00085, n=22, sides=5)
        for k in range(3):
            lock(1,palette[k+1],[(s*.055,.064,.059),(s*(.087+.002*k),.023,.047),
                 (s*(.056+.005*k),-.024,.036),(s*(.069+.004*k),-.069+.006*k,.026)],.0024)
    if not lina:
        # Keep the inside edge well outside the cheek at a three-quarter view.
        rim=[]
        for z,r in [(-.154,.0001),(-.151,.033),(-.135,.069),(-.109,.093),(-.074,.11),(-.025,.117),(.01,.118),(.068,.116)]:
            rim.append([(r*sin(t),-.028+r*1.52*cos(t),z-.06*max(0,-cos(t))**2*max(0,min(1,(z+.04)/.108))-.046*abs(sin(t))*max(0,min(1,(z+.14)/.14)))
                       for t in np.linspace(-pi,pi,64,endpoint=False)])
        mesh(1,hood,rim)
        for a,b in zip(rim[-1],rim[-1][1:]):
            if a[1]>-.145:cord(1,trim,a,b,.0035,n=8)
        # Emma's hair is tucked under the hood at the nape.
        return
    for s in (-1,1):
        for j in range(3):
            strand=[]
            for t in np.linspace(0,1,42):
                a=t*3.4*pi+j*tau/3
                x=s*(.06+.041*t+.009*sin(a))
                y=.59-.075*t+.007*cos(a*2)
                z=-.053+.221*t
                strand.append((x,y,z))
            rows=[]
            for k,(x,y,z) in enumerate(strand):
                rows.append([(x+.013*cos(a),y+.013*sin(a),z) for a in np.linspace(0,tau,9,endpoint=False)])
            mesh(0,palette[j],rows)
        lock(0,hair,[(s*.105,.528,.163),(s*.108,.497,.176),(s*.109,.476,.174),(s*.102,.445,.182)],.018)
        for i in range(13):
            x=s*(.103+.008*sin(i*.43))
            y=.526-.021*i
            z=.166+.018*sin(i*.28)
            r=.0165-i*.00047
            w=(-1)**i
            lock(0,palette[i%3],[(x-w*.017,y+.016,z-.006),(x+w*.016,y+.008,z+.016),
                  (x+w*.022,y-.018,z+.009),(x-w*.009,y-.028,z-.008)],r,n=10)
        oval(0,brass,x,.248,z,.014,.006,.014)
        lock(0,hair,[(x,.26,z),(x,.237,z),(x+.013,.209,z),(x+.007,.193,z)],.011)

