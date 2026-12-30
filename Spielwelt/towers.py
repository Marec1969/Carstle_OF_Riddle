"""Shared spiral tower portals. Coordinates are local to the adjoining wing."""
import masonry
from math import cos,sin,tau
from contextlib import nullcontext

def portal(key,room,side,rotation,box,tube,part):
    sign=1-2*side
    y=room['floor']*2.8
    x=room['left']-side*room['width']
    assert abs(x-sign*5.4)<.001
    def block(m,d,h,z,w,a,b,k):
        box(m,x+sign*d,y+h,8+z,w,a,b,k)
    for edge in (-1,1):
        block(3,.13,1.4,edge*1.231,.238,2.8,1.538,.67)
        for i in range(11):
            for j in range(3):
                block(3,.09,.127+i*.254,edge*(.757+j*.499),.186,.247,.491,.81+(.085*((i+j)%5)))
        block(masonry.PORTAL,.129,1.05,edge*.49,.312,2.10,.08,.92)
        block(masonry.PORTAL,.129,.11,edge*.504,.329,.22,.102,1.4)
    block(3,.129,2.456,0,.26,.688,1.08,.94)
    block(masonry.PORTAL,.123,2.145,0,.324,.09,1.127,1.13)
    block(masonry.SLATE,.12,-.043,0,.36,.076,.906,1.26)
    # Paired narrow leaves keep the sweep out of the landing's walking line.
    index={'R1':0,'R4':1,'R5':2,'R1-1':3,'R4-1':4,'R5-1':5,'R8-1':6,'R1-2-R2-2':7,'R3-2-R4-2':8,'R5-2-R6-2':9,'R8-2':10,'R8':11}.get(key)
    u=x+sign*.278
    c,s=cos(rotation),sin(rotation)
    for edge in (-1,1):
        hinge=8+edge*.44
        pivot=(u*c+hinge*s,y,hinge*c-u*s)
        name='towerL' if edge<0 else 'towerR'
        with part(name+str(index),pivot) if index is not None else nullcontext():
            block(4,.278,1.051,edge*.224,.045,2.074,.44,.56)
            for j in range(4):
                block(4,.278,1.052,edge*(j+.5)*.111,.079,2.072,.107,.89+.073*(j*3%5))
            for face in (-1,1):
                for h in (.298,1.781):
                    block(10,.278+.045*face,h,edge*.242,.016,.075,.39,1.92)
                    for z in (.38,.21,.084):
                        block(10,.278+.06*face,h,edge*z,.019,.027,.027,4.35)
                block(10,.278+.051*face,1.03,edge*.113,.022,.201,.114,1.47)
                a=u+sign*face*.107
                center=8+edge*.113
                tube(10,(u,1.07+y,center),(a,1.07+y,center),.025,.034,3.8,10)
                def ring(t):return a,y+1.009+.064*cos(t),center+.058*sin(t)
                for i in range(14):tube(10,ring(i*tau/14),ring((i+1)*tau/14),.011,.011,4.4,7)
            for h in (.298,1.781):
                tube(10,(u,y+h-.086,hinge),(u,y+h+.086,hinge),.028,.028,2.51,10)

def stairwell(box,tube,q,*,closed_base=False):
    def p(r,h,t):return 8+r*sin(t),h,8+r*cos(t)
    tube(3,(8,0,8),(8,8.4,8),.264,.264,1.04,24)
    for floor in range(3):
        y=floor*2.8
        for i in range(64):
            a,b=i*tau/64,(i+1)*tau/64
            # Annular landing around the spiral and stone edging at the stair opening.
            q(masonry.SLATE,p(1.19,y,a),p(2.59,y,a),p(2.59,y,b),p(1.19,y,b),.62,.29,.99+.064*(i%3))
            q(3,p(1.19,y,a),p(1.19,y,b),p(1.19,y-.164,b),p(1.19,y-.164,a),.19,.13,.79)
            if 30<=i<34 or 46<=i<50:continue
            for j in range(9):
                low=y+j*.311
                q(3,p(2.405,low,a),p(2.405,low,b),p(2.405,low+.306,b),p(2.405,low+.306,a),.28,.34,.81+.065*((i+j)%4))
        # A flush landing between the outgoing and incoming flights.
        start=-tau/4
        mouth=tau/16
        # T1 ends at grade. Continue the same slate under the stairs up to
        # the column, without overlapping the eight sectors of the entry.
        sectors=64 if closed_base and floor==0 else 8
        for i in range(-4,sectors-4):
            a,b=start+i*tau/64,start+(i+1)*tau/64
            q(masonry.SLATE,p(.25,y,a),p(1.19,y,a),p(1.19,y,b),p(.25,y,b),.61,.3,1.22)
        # Mark the closed side at either end of the spiral, and protect
        # the upper landing where there is no further ascending flight.
        if floor in (0,2):
            end=start+(mouth if floor==2 else -mouth)
            for r in (.64,1.15):
                tube(4,p(r,y,end),p(r,y+.84,end),.032,.032,.94,8)
            for h in (.42,.84):
                tube(4,p(.25,y+h,end),p(1.15,y+h,end),.04,.04,1.18,10)
        stride=(tau-2*mouth)/16
        if floor==2:
            for i in range(16):
                a=start+mouth+i*stride
                if i: tube(4,p(1.15,y,a),p(1.15,y+.84,a),.024,.024,.91,8)
                tube(4,p(1.15,y+.84,a),p(1.15,y+.84,a+stride),.041,.041,1.24,10)
            continue
        for i in range(16):
            a=start+mouth+i*stride
            b=a+stride
            h=y+(i+1)*.175
            q(masonry.SLATE,p(.25,h,a),p(1.19,h,a),p(1.19,h,b),p(.25,h,b),.61,.3,1.41)
            q(3,p(.25,h,a),p(.25,h-.175,a),p(1.19,h-.175,a),p(1.19,h,a),.63,.15,.86)
            q(3,p(1.19,h,a),p(1.19,h,b),p(1.19,h-.175,b),p(1.19,h-.175,a),.31,.14,.95)
            q(3,p(.25,h-.175,a),p(1.19,h-.175,a),p(1.19,h-.175,b),p(.25,h-.175,b),.61,.3,.62)
            # Keep the landing clear at both ends of each flight.
            tube(4,p(1.15,h,a),p(1.15,h+.81,a),.024,.024,.91,8)
            if i==15:
                tube(4,p(1.15,h,b),p(1.15,h+.81,b),.024,.024,.91,8)
                tube(4,p(1.15,h+.81,a),p(1.15,h+.81,b),.041,.041,1.24,10)
                continue
            tube(4,p(1.15,h+.81,a),p(1.15,h+.985,b),.041,.041,1.24,10)
