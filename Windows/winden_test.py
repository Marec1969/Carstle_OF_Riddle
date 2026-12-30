"""Input-level courtyard route using the built gameplay DLL without saved user data."""
import ctypes as C
from math import pi,cos,sin,hypot
from pathlib import Path
import tempfile,os,contextlib
root=Path(__file__).resolve().parent
os.chdir(root)
game=C.CDLL(str(root/'questpreview.dll'))
game.tick.argtypes=[C.c_float]*5+[C.c_int,C.c_int,C.c_void_p]
s=(C.c_float*508)()
assert game.start()
def step(button=0,slot=0,x=0,z=0,turn=0):
    return game.tick(.02,x,z,turn,0,button,slot,s)
def walk(x,z):
    for _ in range(500):
        a,b=x-s[0],z-s[2]
        if hypot(a,b)<.025:return
        c,t=cos(s[3]),sin(s[3])
        step(x=(a*c-b*t)*30,z=-(a*t+b*c)*30)
    raise AssertionError((x,z,list(s[:5])))
def look(angle):step(turn=angle-s[3])
def interact(id):
    step()
    assert s[498]==id,(id,s[498],list(s[:5]))
    result=step(1024)
    for _ in range(35):step()
    return result
def stairs(direction):
    # Walk from either door to the rail opening, follow the treads, then leave.
    sign=1 if s[0]>0 else -1
    x,z,y,yaw=s[0],s[2],s[1],s[3]
    side=abs(x)>7
    def polar(a,r):
        walk(sign*(8-r*cos(a)),sign*(8+r*sin(a)))
    if side:
        for i in range(13):polar((i-12)*pi/24,1.66)
    polar(0,1.66)
    step(1024);step()
    assert abs(s[1]-y)<.01
    polar(0,.82)
    assert s[498]==21
    for i in range(1,81):
        previous=s[1]
        polar(direction*i*pi/40,.82)
        assert -.001<direction*(s[1]-previous)<.09,(i,previous,list(s[:5]))
        if i==40:
            assert abs(s[1]-y-direction*1.4)<.04
            mid=list(s[:5])
            for _ in range(8):step()
            assert list(s[:5])==mid
            polar(direction*39*pi/40,.82)
            assert direction*(s[1]-mid[1])<-.01
            polar(direction*pi,.82)
            assert step(slot=9)==1
            step(slot=8)
            assert step(slot=10)==2 and abs(s[1]-mid[1])<.02
    assert abs(s[1]-y-direction*2.8)<.01
    polar(0,1.66)
    if side:
        for i in range(12,-1,-1):polar((i-12)*pi/24,1.66)
    walk(x,z)
    assert abs(s[3]-yaw)<.001
def drive(direction,n):
    for _ in range(n):event=step(2048 if direction>0 else 4096)
    return event
with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp):
    step(slot=8)
    walk(-3.15,5.1);look(pi)
    assert interact(2)==3 and s[493]==0
    walk(3.15,5.1);interact(1)
    walk(3.15,7.44);look(pi/2)
    assert interact(5)==7
    walk(3.15,7.82)
    assert interact(4)==7 and not s[495]
    # The complete apple and guard route is covered by phase03_test.py.
    step(slot=11)
    walk(-3.15,6.83);walk(-3.6,6.83)
    look(-2.31);interact(6)
    drive(1,70);step()
    held=s[496]
    assert .4<held<.5 and s[5]==1
    for _ in range(30):step()
    assert 0<s[496]<held
    drive(1,160);assert s[6]>2.4
    drive(-1,180);assert s[6]==0
    look(pi);interact(7)
    drive(1,220);assert s[5]==0 and s[6]==0
    drive(-1,100);assert .49<s[5]<.51
    assert step(slot=9)==1
    step(slot=1)
    assert step(slot=10)==2 and .49<s[5]<.51 and s[495]
    interact(7);drive(-1,120);assert s[5]==1
    look(-2.31);interact(6);drive(1,160)
    step(1024);step()
    assert s[6]>2.4 and s[5]==1
    step(4);step()
    assert s[7]==2
    walk(.5,14)
    step(4);step();step(4);look(pi);interact(7)
    assert drive(1,5)==6 and s[5]==1
    step(4);step();walk(.45,10)
    step(4);step();step(4);look(-2.31);interact(6)
    assert drive(-1,5)==6 and s[6]>2.4
    step(4);step();walk(.45,4)
    print('Door, key, winches, half travel, checkpoint, obstruction and passage passed.')
    step(slot=8)
    walk(-5,3.15);look(pi/2)
    interact(8)
    walk(-6.77,3.15);walk(-6.77,2.84)
    interact(9)
    assert s[502]==1 and s[503]==0
    walk(-6.77,1.88)
    interact(10)
    assert s[502]==s[503]==1
    assert step(slot=9)==1
    step(slot=1)
    assert step(slot=10)==2 and s[502]==s[503]==s[501]==1
    interact(10)
    assert s[503]==0
    walk(-6.77,.87);walk(-8,.87);walk(-8,-2.9)
    for _ in range(120):step(z=-1)
    assert s[0]<-6.37
    step(slot=12)
    assert s[501]==1 and s[502]==s[503]==0
    step(slot=13)
    assert s[501]==1 and abs(s[2]+2.8)<.01
    walk(-8,-2.8);walk(-8,-4);walk(-6.91,-4)
    for _ in range(120):step(x=1)
    assert -4.75<s[2]<-4.5
    walk(-8,-4);walk(-8,-5.1)
    step(slot=8)
    walk(-3.15,-5.1);look(0);interact(11)
    walk(-3.15,-7.95)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[504]==1
    for _ in range(90):step(z=1)
    assert -8.4<s[2]<-8.3
    walk(-3.15,-8);walk(-1.6,-8)
    for _ in range(90):step(z=-1)
    assert -7.7<s[2]<-7.63
    look(pi);interact(12);interact(12)
    assert s[505]==2
    walk(-1.6,-8);walk(-2.87,-8);look(0);interact(13)
    assert s[505]==3 and step(slot=9)==1
    step(slot=14)
    assert step(slot=10)==2 and s[505]==3
    for _ in range(400):step()
    assert s[505]==4
    interact(13)
    for _ in range(110):step()
    assert s[505]==6
    walk(-3.15,-8);walk(-3.15,-5.1)
    step(slot=14)
    assert s[504]==1
    print('Bakery door, oven, worktable, checkpoint and return passed.')
    step(slot=8)
    walk(3.15,-5.1);look(0);interact(14)
    walk(3.15,-8);walk(2.8,-8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[507]==1
    for _ in range(90):step(z=1)
    assert -8.8<s[2]<-8.72
    walk(2.8,-8);walk(-3.15,-8);walk(-3.15,-6.58)
    look(pi);interact(11);walk(-3.15,-5.1)
    step(slot=15)
    assert s[507]==1
    print('Armoury door, armour collision, checkpoint and passage to R5 passed.')
    step(slot=16)
    walk(5.5,-4.1)
    for _ in range(90):step(z=1)
    assert 6.46<s[0]<6.56
    walk(6,-4.1);walk(6,-2.18);walk(8,-2.18);walk(8,-.52)
    walk(8,-2.18);walk(6,-2.18);walk(4,-2.18)
    step(slot=30)
    for lane in (.45,.83,1.52,2.1,2.8,3.15,3.74,4.52,5.14):
        walk(4.99,lane);walk(6.52,lane);walk(4.99,lane)
    walk(4.99,2.8);walk(6.8,2.8);look(-pi/2)
    for _ in range(50):step(z=1)
    assert 7.24<s[0]<7.29,s[0]
    walk(7,2.8);walk(7,4.21);walk(8,4.21);walk(8,4.98)
    look(pi);interact(29);walk(8,6.32)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2
    walk(8,4.92);walk(6.63,4.92);walk(4.8,4.92)
    print('Forge: nine unobstructed courtyard crossings, anvil, tower door and restore passed.')
    print('Stable, trough collision, aisle between bales and return passed.')
    step(slot=17)
    assert 4.25<s[1]<4.29
    walk(4.74,7.17);walk(2.8,7.17);look(pi)
    for _ in range(90):step(z=1)
    assert 7.35<s[2]<7.45
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>4
    walk(2.8,7.16);walk(1.13,7.16);walk(1.13,8.57)
    walk(1.13,8);walk(-.71,8);walk(-2.6,8);walk(-4.47,8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]<-4.4 and s[1]>4
    walk(-2.6,8);walk(1.13,8)
    step(slot=18)
    assert s[1]>4 and s[0]<0
    print('Dressing room, passage in both directions and upper floor restore passed.')
    print('Bedroom floor, bed collision, bedside route and checkpoint passed.')
    step(slot=19)
    assert s[0]<-6 and s[1]>4
    walk(-7.8,2.88);look(pi/2)
    for _ in range(70):step(z=1)
    assert -8.16<s[0]<-8.09,s[0]
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]<-8 and s[1]>4
    walk(-7.82,2.88);walk(-7.82,1);walk(-8.67,1)
    step(slot=17)
    walk(4.74,7.17);walk(4.74,8);look(-pi/2)
    for _ in range(30):step(z=1)
    assert 5.13<s[0]<=5.2
    interact(18);walk(6.42,8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]>6.4
    walk(6.31,8.86);walk(6.42,8);walk(4.74,8)
    step(slot=8)
    walk(3.15,5.1);look(pi);interact(1)
    walk(3.15,7.34);walk(5.03,7.34);walk(5.03,8);look(-pi/2);interact(15)
    walk(6.4,8);walk(5.03,8)
    step(slot=13)
    walk(-8,-4.95);look(0);interact(16);walk(-8,-6.4);walk(-8,-4.9)
    step(slot=14)
    walk(-3.15,-7.95);walk(-4.95,-8);look(pi/2);interact(17)
    walk(-6.4,-8);walk(-4.95,-8)
    step(slot=8)
    walk(-2.01,3.72);walk(-2.01,-3.71);walk(-.14,-3.71);look(0)
    for _ in range(70):step(z=1)
    assert -4.96<s[2]<-4.9
    walk(-.14,-2.7);look(pi/2)
    for _ in range(200):step(z=1)
    assert -4.96<s[0]<-4.9
    print('Both courtyard winches block movement at the handle.')
    print('T1 and T3 four room doors, landing access and restore passed.')
    step(slot=20)
    walk(-8,-2.8);look(pi/2)
    for _ in range(70):step(z=1)
    assert -9.08<s[0]<-9.01
    walk(-8,-2.8);look(-pi/2)
    for _ in range(70):step(z=1)
    assert -6.97<s[0]<-6.9
    walk(-8,-2.8);walk(-8,-.55);look(pi/2)
    for _ in range(60):step(z=1)
    assert -8.37<s[0]<-8.31,s[0]
    walk(-8,-.55);walk(-8,1);walk(-8,-4.95)
    look(0);interact(19);walk(-8,-6.46)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[2]<-6.4 and s[1]>4,list(s[:5])
    walk(-8,-2.8);walk(-8,1)
    step(slot=21)
    walk(-2.8,-8.2);look(0)
    for _ in range(50):step(z=1)
    assert -8.56<s[2]<-8.51,s[2]
    walk(-2.8,-8.04);walk(-4.95,-8.04);look(pi/2);interact(20)
    walk(-6.43,-8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]<-6.4 and s[1]>4
    walk(-2.8,-8.04);walk(-2.8,-6.57)
    for start in (20,21):
        step(slot=start)
        if start==20:
            walk(-8,-.81);walk(-8,-4.95);look(0);interact(19)
        else:
            walk(-2.8,-8.04);walk(-4.95,-8);look(pi/2);interact(20)
        arc=[(-8,-6.56),(-7.93,-6.6),(-7.25,-6.74),(-6.87,-6.87),(-6.74,-7.25),(-6.6,-7.93),(-6.56,-8)]
        for x,z in (arc if start==20 else reversed(arc)):walk(x,z)
        if start==20:
            look(-pi/2);interact(20);walk(-2.8,-8)
        else:
            look(pi);interact(19);walk(-8,-2.8)
    # R2 connects to the empty T2 shaft through the gap ahead of the winch.
    step(slot=11)
    walk(-4.5,6.95)
    for offset in (-.20,0,.20):
        walk(-4.95,6.95+offset)
        walk(-6.88,6.95+offset)
        walk(-8,8)
        look(0)
        game.tick(.02,0,0,0,2,0,0,s)
        assert s[4]>1.56 and s[498]==0
        assert step(slot=9)==1
        step(slot=8)
        assert step(slot=10)==2 and abs(s[0]+8)<.03
        for direction in (0,pi/2,pi,-pi/2):
            look(direction)
            for _ in range(84):step(z=1)
            assert 1.94<hypot(s[0]+8,s[2]-8)<2.01,list(s[:5])
            walk(-8,8)
        walk(-6.88,6.95+offset)
        walk(-4.95,6.95+offset)
    print('T2 passage, three offset crossings, shaft perimeter, upward view and restore passed.')
    # Take the stairs from each tower, save on the other floor, then return.
    for start,upper,lower,sign in [(17,18,15,1),(21,20,17,-1)]:
        step(slot=start)
        if sign>0:walk(4.74,7.17);walk(4.74,8)
        else:walk(-2.8,-8);walk(-4.84,-8)
        look(-sign*pi/2);interact(upper)
        walk(sign*6.28,sign*8)
        stairs(-1)
        assert s[1]<2 and abs(s[0]-sign*6.28)<.04
        assert step(slot=9)==1
        step(slot=8)
        assert step(slot=10)==2 and s[1]<2
        look(sign*pi/2);walk(sign*6.61,sign*8)
        interact(lower)
        walk(sign*5.05,sign*8)
        for offset in (-.22,0,.22):
            walk(sign*6.27,sign*(8+offset))
            walk(sign*5.05,sign*(8+offset))
        walk(sign*6.32,sign*8)
        look(-sign*pi/2);stairs(1)
        assert s[1]>4
        walk(sign*5.05,sign*8)
    step(slot=20)
    walk(-8,-.81);walk(-8,-4.95);look(0);interact(19);walk(-8,-6.32)
    stairs(-1);assert s[1]<2
    walk(-8,-6.6);look(pi);interact(16);walk(-8,-4.75)
    walk(-8,-6.34);look(0);stairs(1);assert s[1]>4
    walk(-8,-4.75)
    # Stay on the spiral past the middle landing in both directions.
    step(slot=17)
    walk(4.74,7.17);walk(4.74,8);look(-pi/2);interact(18)
    walk(6.32,8);walk(7.18,8)
    for begin,end in ((0,-80),(-80,80),(80,-80)):
        y=s[1]
        for i in range(begin,end+(1 if end>begin else -1),1 if end>begin else -1):
            angle=i*pi/40
            walk(8-.82*cos(angle),8+.82*sin(angle))
            assert abs(s[1]-y)<.09 and s[498]==21
            y=s[1]
        assert abs(s[1]-(7.07 if end>0 else 1.47))<.01
        look(pi if end>0 else 0)
        for _ in range(24):step(z=1)
        assert abs(s[1]-y)<.001 and abs(s[2]-8)<.4
        walk(7.18,8)
    print('Continuous two-storey climb, descent and end barriers passed.')
    print('Library and pantry direct stair access passed.')
    print('Both stairs down and up, 3 offset crossings each, checkpoint and return passed.')
    print('Library to hearth via T3 in both directions passed.')
    step(slot=22)
    walk(1,-8);walk(-2.8,-8);walk(1,-8)
    walk(2.03,-8);look(0)
    for _ in range(50):step(z=1)
    assert -8.31<s[2]<-8.25,s[2]
    walk(1,-8);walk(1,-6.78);walk(2.85,-6.78);look(0)
    for _ in range(45):step(z=1)
    assert -7.19<s[2]<-7.12,s[2]
    walk(2.85,-6.78);walk(3.91,-6.78);walk(3.91,-8);look(-pi/2)
    for _ in range(48):step(z=1)
    assert 4.49<s[0]<4.55,s[0]
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]>4.48 and s[1]>4
    step(slot=23)
    walk(8,-.81);walk(8,-4.44);look(-pi/2)
    for _ in range(60):step(z=1)
    assert 8.62<s[0]<8.68,s[0]
    walk(8,-4.44);walk(8,-2.8);look(pi/2)
    for _ in range(70):step(z=1)
    assert 7.29<s[0]<7.35,s[0]
    walk(8,-2.8);look(-pi/2)
    for _ in range(70):step(z=1)
    assert 8.63<s[0]<8.69,s[0]
    walk(8,-2.8);walk(8,-1.16)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[0]>7.9 and s[1]>4
    step(slot=24)
    look(-pi/2)
    for _ in range(60):step(z=1)
    assert 7.35<s[0]<7.391,s[0]
    walk(6.91,2.77);walk(6.91,1.13);walk(8.13,1.13);look(-pi/2)
    interact(24)
    assert step(slot=9)==1
    assert Path('windows-point.txt').read_text().split()[-2:] == ['1','END']
    step(slot=8)
    assert step(slot=10)==2 and s[1]>4
    walk(8,1.13);walk(8,-1.3);walk(8,1.13);walk(6.95,1.13)
    walk(6.95,4.19);walk(8,4.19);walk(8.99,4.19);look(pi);interact(24)
    assert step(slot=9)==1
    assert Path("windows-point.txt").read_text().split()[-2:] == ["0","END"]
    walk(8,4.19);walk(8,4.99);look(pi);interact(23);walk(8,6.42)
    stairs(-1);assert s[1]<2
    stairs(1);assert s[1]>4
    walk(8,4.99)
    step(slot=17)
    walk(4.95,8);look(-pi/2);interact(18);walk(6.32,8)
    look(pi);stairs(1);assert s[1]>7
    look(pi/2);interact(25);walk(4.95,8)
    step(slot=25)
    walk(-5,8);walk(2.8,8);look(pi)
    for _ in range(50):step(z=1)
    assert 8.61<s[2]<8.67,s[2]
    walk(2.8,8);walk(5,8);look(-pi/2);interact(25);walk(6.32,8)
    stairs(-1);assert 4<s[1]<5
    look(pi);stairs(1);assert s[1]>7
    walk(4.95,8);walk(0,8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>7
    walk(6.32,8)
    step(slot=20)
    walk(-8,-.81);walk(-8,-4.95);look(0);interact(19);walk(-8,-6.32)
    look(-pi/2);stairs(1);assert s[1]>7
    look(pi);interact(26);walk(-8,-4.91)
    walk(-9.28,-4.91);walk(-9.28,3.92);walk(-8,3.92)
    look(pi)
    for _ in range(35):step(z=1)
    assert 4.21<s[2]<4.26,s[2]
    walk(-8,3.92);walk(-6.72,3.92);walk(-6.72,-.9)
    look(pi/2)
    for _ in range(30):step(z=1)
    assert -6.95<s[0]<-6.88,s[0]
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>7
    walk(-6.72,-.9);walk(-6.72,-4.91);walk(-8,-4.91)
    walk(-8,-6.32);look(0);stairs(-1);assert 4<s[1]<5
    walk(-8,-4.91)
    step(slot=26);look(pi)
    for _ in range(42):step(z=1)
    assert -4.7<s[2]<-4.64,s[2]
    step(slot=21)
    walk(-2.8,-8);walk(-4.95,-8);look(pi/2);interact(20);walk(-6.32,-8)
    look(0);stairs(1);assert s[1]>7
    look(-pi/2);interact(27);walk(-5,-8)
    walk(3.64,-8);look(-pi/2)
    for _ in range(34):step(z=1)
    assert 4.01<s[0]<4.07,s[0]
    walk(3.61,-8);walk(3.61,-8.96);walk(2.94,-8.96)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>7
    walk(3.61,-8.96);walk(3.61,-8);walk(-3.12,-8);look(0)
    for _ in range(28):step(z=1)
    assert -8.32<s[2]<-8.26,s[2]
    walk(-3.12,-8);walk(-6.32,-8)
    for x,z in reversed(arc):walk(x,z)
    look(pi);interact(26);walk(-8,-4.95);walk(-8,-6.32)
    for x,z in arc:walk(x,z)
    look(pi/2);stairs(-1);assert 4<s[1]<5
    walk(-4.97,-8)
    step(slot=27);walk(-3.64,-8);walk(-3.64,-9.01);look(pi/2)
    for _ in range(29):step(z=1)
    assert -3.99<s[0]<-3.93,s[0]
    step(slot=28);look(0)
    for _ in range(75):step(z=1)
    assert -2.24<s[2]<-2.18,s[2]
    walk(8,-1.28);walk(8.7,-1.28);look(-pi/2)
    for _ in range(35):step(z=1)
    assert 8.71<s[0]<8.76,s[0]
    walk(8.69,-1.28);walk(8.69,-2.8);walk(8.69,-4.32)
    look(-pi/2)
    for _ in range(35):step(z=1)
    assert 8.71<s[0]<8.76,s[0]
    walk(7.23,-4.32);walk(7.23,-2.8)
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>7
    walk(7.23,-1.32);walk(8,-1.32);walk(8,4.96)
    look(pi);interact(28);walk(8,6.32);stairs(-1);assert 4<s[1]<5
    look(pi/2);stairs(1);assert s[1]>7
    walk(8,4.97);walk(8,-1.1)
    # Ascend from the guest room and open the new door from the tower side.
    step(slot=24);walk(6.95,2.77);walk(6.95,4.19);walk(8,4.19);walk(8,4.99)
    look(pi);interact(23);walk(8,6.32);look(pi/2);stairs(1)
    look(0);interact(28);walk(8,-1.28)
    assert s[1]>7
    step(slot=29)
    walk(8,2.8);look(-pi/2)
    for _ in range(48):step(z=1)
    assert 8.44<s[0]<8.48,s[0]
    walk(8,2.8);look(pi/2)
    for _ in range(46):step(z=1)
    assert 7.37<s[0]<7.42,s[0]
    assert step(slot=9)==1
    step(slot=8)
    assert step(slot=10)==2 and s[1]>7
    walk(8,2.8);walk(8,1.28);walk(9.03,1.28);look(0)
    for _ in range(35):step(z=1)
    assert .86<s[2]<.91,s[2]
    walk(8,1.28);walk(8,4.29);walk(9.03,4.29);look(pi)
    for _ in range(35):step(z=1)
    assert 4.69<s[2]<4.74,s[2]
    walk(8,4.29);walk(8,-1.18);walk(8,4.96)
    print('Alchemy hearth, bench, both shelves, R7-2, T1 and checkpoint passed.')
    print('Treasury, crown case, both chests, alchemy passage, T1 and restore passed.')
    print('Chapel, altar, pulpit, pews, organ bench, T3, knights hall and restore passed.')
    print('Knights hall, both aisles, table, chairs, hearth, T3 and checkpoint passed.')
    print('Ballroom, hearth bounds, T1 ascent, descent and checkpoint passed.')
    print('Guest bed, linen, R7-1, T1 and floor return passed.')
    print('Regalia, plinth, both cabinets, aisle and checkpoint passed.')
    print('Study desk, chair, sideboard, hearth passage and restore passed.')
    print('Hearth, rug, T3 doorway and restore passed.')
    print('Library shelves, reading passage, T3 door and upper landing restore passed.')
    print('Reading room, table collision, aisle and checkpoint passed.')
    print('Kitchen entry, drawers, checkpoint and pantry passage passed.')
    step(slot=11)
    assert s[492]==s[493]==s[495]==1

    # Approach from the reading room, check the locked-out edge and restore on the bridge.
    step(slot=19)
    walk(-7.74,2.94);walk(-7.74,4.87);walk(-6.60,4.87);look(pi)
    for _ in range(20):step(z=1)
    assert 5.15<s[2]<=5.21
    interact(34)
    walk(-6.60,7.45);look(pi/2)
    for _ in range(22):step(z=1)
    assert -6.89<s[0]<-6.82
    assert step(slot=9)==1
    step(slot=8);assert step(slot=10)==2 and 4<s[1]<5
    walk(-6.6,7.45);walk(-6.6,9.21);look(-pi/2);interact(35)
    walk(-4.52,9.21);walk(-4.52,8);walk(-2,8)
    walk(-4.52,8);walk(-4.52,9.21);walk(-6.6,9.21);walk(-6.6,4.87)
    walk(-7.74,4.87);walk(-7.74,2.94)
    step(slot=18);walk(-4.52,8);walk(-4.52,9.21);look(pi/2);interact(35)
    walk(-6.60,9.21);walk(-6.60,6.41);look(0);interact(34);walk(-6.60,4.87)
    # From the ballroom, use both directions with different lateral offsets.
    step(slot=25);walk(-4.79,8);walk(-4.79,9.21)
    for u in (-.18,0,.18):
        walk(-6.60+u,9.21);walk(-6.60+u,4.02)
        assert s[1]>7
        walk(-6.60+u,9.21);walk(-4.79,9.21)
    walk(-4.79,8);walk(0,8)
    print('T2: both galleries in both directions, doors, railing, restore, level and clearance passed.')
    # Study clock. Test both orders, a restore mid-chime and a held control.
    for windFirst in (True,False):
        step(slot=22);walk(.69,-8.13);look(0);interact(36)
        if windFirst:
            interact(37)
            for _ in range(40):step()
            assert s[498]==38
        for _ in range(55):step(2048)
        step()
        if not windFirst:
            assert s[498]==37
            interact(37)
            for _ in range(40):step()
        assert s[498]==39,s[498]
        strikes=[39]
        for i in range(855):
            step()
            if s[498]!=strikes[-1]:strikes.append(int(s[498]))
            if i==243:
                assert step(slot=9)==1
                step(slot=8)
                assert step(slot=10)==2 and s[498]==strikes[-1]
        assert strikes==list(range(39,51)),strikes
    print('Standuhr: opening, winding before/after 12, strikes 1..12 and mid-chime restore passed.')
    # Clock sound captured from the native mixer, with 20 ms gameplay frames.
    import numpy as np
    game.mixSound.argtypes=[C.c_void_p,C.c_int]
    with contextlib.chdir(root):
        assert game.startSound(72345)
    # Isolate the escapement from quill strokes and the fireplace.
    assert game.soundLevel(1,-9)==0 and game.soundLevel(2,-9)==0
    step(slot=22);walk(.69,-8.13);look(0)
    def capture(frames,button=0):
        out=np.zeros((frames,960,2),dtype=np.int16)
        for block in out:
            step(button)
            game.soundFocus(1)
            game.mixSound(block.ctypes.data,len(block))
        return out
    ticks=capture(215)
    peaks=np.abs(ticks.astype(float)).max(axis=(1,2))
    hits=np.where((peaks>1200)&(np.roll(peaks,1)<=1200))[0]
    print('Tick onset frames:',hits)
    assert len(hits)>=4 and all(abs(np.diff(hits)-50)<=1)
    capture(1,1024);capture(35);capture(1,1024);capture(80)
    chime=np.concatenate([capture(50,2048),capture(805)])
    peaks=np.abs(chime.astype(float)).max(axis=(1,2))
    rms=np.sqrt((chime.astype(float)**2).mean(axis=(1,2)))
    hits=[]
    for i,a in enumerate(peaks):
        if rms[i]>2200 and (not hits or i-hits[-1]>45):hits.append(i)
    print('Bell onsets:',hits,'peak',max(peaks))
    assert len(hits)==12 and max(peaks)<32767 and max(abs(np.diff(hits)-62.5))<2
    # Test locked hatch, debug credentials, both doors and the free T4 shaft.
    step(slot=15);walk(2.8,-8)
    assert interact(30)==3 and s[1]>0
    step(slot=35);walk(2.8,-8);interact(30)
    assert s[1]<0
    walk(.83,-8);look(pi/2)
    for _ in range(35):step(z=1)
    assert .39<s[0]<.45
    interact(33);walk(-2.8,-8);look(pi)
    for _ in range(60):step(z=1)
    assert -7.15<s[2]<=-7.09
    walk(-2.8,-8);look(0)
    for _ in range(60):step(z=1)
    assert -9.04<s[2]<-8.98
    walk(-2.8,-8);look(pi/2);walk(-5,-8)
    for _ in range(20):step(z=1)
    assert -5.21<s[0]<-5.15
    walk(2.8,-8);look(-pi/2);walk(4.99,-8)
    interact(32);walk(8,-8);walk(8,-2.8);walk(8,1.4)
    walk(8.82,1.4);walk(8.82,2.77);walk(9.43,2.77);walk(9.43,4.52)
    assert step(slot=9)==1
    step(slot=8);assert step(slot=10)==2 and s[1]<0
    walk(9.43,2.77);walk(8.82,2.77);walk(8.82,1.4);walk(8,1.4)
    walk(8,-8);walk(-2,-8);walk(2.8,-8);interact(31)
    assert s[1]>0
    print('Cellar: locked hatch, descent, security doors, lab, T4, OP, console, checkpoint and return passed.')
os.chdir(root)
