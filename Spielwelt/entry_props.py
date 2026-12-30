"""Interactive fittings of the entrance puzzle, in world coordinates."""
from math import sin,cos,tau
from food import forms

def props(box,tube,q,part):
    rod,profile,oval=forms(tube,q)
    def pebble(x,y,z,r):
        profile(3,x,z,[(y-r*.64,.013),(y-r*.44,r*.87),(y,r),(y+r*.56,r*.67),(y+r*.69,.006)],1.26,9,.83)
    for i in range(7):
        pebble(-4.18+i*.17,.052,17.63+.19*sin(i*3.7),.059+.024*cos(i))
    with part('questStone',(-3.65,.075,17.87)):
        pebble(-3.65,.075,17.87,.082)
    with part('questParing',(4.105,.772,8.29)):
        rod(4,(4.02,.775,8.29),(4.13,.775,8.29),.014,1.56)
        box(10,3.951,.771,8.29,.138,.008,.024,3.61)
        for x in (4.05,4.104):rod(10,(x,.786,8.29),(x,.791,8.29),.004,2)
    with part('questHalter',(7.19,1.24,-3.01)):
        for i in range(22):
            def loop(t):return 7.19+.045*cos(t),1.24+.268*cos(t),-3.01+.133*sin(t)
            rod(5,loop(i*tau/22),loop((i+1)*tau/22),.023,1.48)
        box(10,7.19,1,-3.01,.056,.084,.093,2.87)
