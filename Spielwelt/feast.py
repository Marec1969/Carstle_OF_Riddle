"""Hand-operated fittings in castle coordinates for puzzles 5–7."""
from math import sin,cos,pi,tau
from finishes import WALNUT as oak, LINEN, GOLD, JADE
from masonry import SILVER
from food import forms

def feast(box,tube,q,part):
    rod,profile,oval=forms(tube,q)
    def ring(x,y,z,r,material=GOLD):
        def node(i):return x+r*cos(i*tau/24),y,z+r*sin(i*tau/24)
        for i in range(24):rod(material,node(i),node(i+1),.006,1.52)
    # Loading hatch, brass runners, frayed hoist and sliding tray.
    box(10,-9.07,1.12,.242,1.03,1.71,.045,.58)
    for sign in (-1,1):
        box(oak,-9.07+sign*.49,1.11,.29,.089,1.82,.12,1.24)
        box(GOLD,-9.07+sign*.41,1.12,.345,.013,1.67,.022,1.36)
    rod(10,(-9.07,2.14,.28),(-9.07,2.14,.42),.125,2.11)
    with part('questLoop',(-9.07,2,.4)):
        for i in range(16):
            def loop(k):return -9.07+.072*cos(k*pi/8),1.955+.134*sin(k*pi/8),.418
            rod(GOLD,loop(i),loop(i+1),.018,1.48)
    with part('questLoopHook',(-9.07,1.92,.47)):
        rod(oak,(-8.26,1.07,.89),(-9.03,1.91,.54),.021,1.41)
        rod(10,(-9.03,1.91,.54),(-9.06,1.98,.44),.014,2.1)
        rod(10,(-9.06,1.98,.44),(-9.08,1.94,.39),.015,2.6)
    with part('questCrust',(-9,.94,.55)):
        profile(1,-8.99,.56,[(.93,.074),(.95,.12),(.994,.113),(1.019,.084),(1.028,.002)],1.87)
        box(GOLD,-8.99,1.03,.56,.052,.006,.062,1.45)
    with part('questSplice',(-9.08,1.59,.41)):
        for i in range(2):rod(20 if i else GOLD,(-9.08+i*.02,.88,.4),(-9.08+i*.02,2.14,.4),.012,1.7)
    with part('questTray',(-9.07,.91,.47)):
        box(oak,-9.07,.89,.53,.78,.073,.36,1.4)
        for s in (-1,1):box(10,-9.07+s*.365,.967,.53,.034,.105,.36,2.41)
        profile(1,-9.21,.56,[(.93,.057),(.98,.099),(.995,.096),(.976,.083),(.95,.01)],1.8,16)
        for i in range(13):oval(GOLD,-8.99+.12*cos(i*7),.931,.51+.08*sin(i*3),.007,.005,1.45)
    with part('questLetter',(-9,.94,.55)):
        box(LINEN,-8.958,.946,.56,.196,.016,.119,1.77)
        rod(GOLD,(-9,.963,.58),(-8.953,.963,.524),.011,1.5)
        rod(GOLD,(-8.953,.963,.524),(-8.91,.963,.58),.011,1.5)
    with part('questCord',(4.72,7.23,6.21)):
        for i in range(23):
            def knot(k):return 4.72+.108*cos(k*tau/23),7.23+.46*sin(k*tau/23),6.21
            rod(20 if i%2 else GOLD,knot(i),knot(i+1),.021,1.64)
    with part('questGuest',(-8,6.44,3.33)):
        box(oak,-8,6.428,3.36,.41,.035,.23,1.65)
        oval(1,-8.064,6.50,3.34,.096,.065,1.9)
        profile(10,-7.85,3.36,[(6.45,.039),(6.54,.063),(6.59,.066),(6.59,.056),(6.5,.018)],4.4,18)
    # Double-faced hanging sheet, fixed in the guest-room window.
    with part('questFlag',(9.83,4.2,3.85)):
        for i in range(22):
            def hem(k,h):return 10.245+.037*sin(k*1.1)+h*.032,4.18-h+.019*cos(k*.8),3.49+k*.033
            q(LINEN,hem(i,0),hem(i+1,0),hem(i+1,1.35),hem(i,1.35),.12,.2,1.68)
            q(LINEN,hem(i,1.35),hem(i+1,1.35),hem(i+1,0),hem(i,0),.12,.2,1.68)
        box(LINEN,9.95,4.18,3.85,.62,.032,.72,1.44)
    with part('questDressFoot',(-3.92,4,8.98)):
        box(GOLD,-3.92,4,8.98,.096,.092,.102,1.79)
        box(10,-3.92,4.048,8.98,.044,.005,.044,1.39)
    with part('questLatchDress',(-2.35,4,9.02)):
        box(10,-2.35,4.013,9.02,3.17,.064,.041,2.25)
        box(GOLD,-2.35,4.013,8.981,.111,.156,.044,1.58)
    for i,z in enumerate([8.49,7.51]):
        with part('questHem'+str(i),(-3.63,3.3,z)):
            box(20,-3.63,3.34,z,.46,.022,.365,1.19)
            for x in (-3.81,-3.45):box(GOLD,x,3.355,z,.012,.008,.365,1.58)
            for j in range(4):oval(GOLD,-3.72+j*.057,3.36,z+.05*sin(j*2),.017,.008,1.55)
    for i,(x,z) in enumerate([(0,8),(.54,8),(.54,8.54),(.54,9.08),(0,9.08)]):
        with part('questStep'+str(i),(x,5.61,z)):
            for sign in (-1,1):
                box(10,x+sign*.244,5.612,z,.009,.006,.492,2.68)
                box(10,x,5.612,z+sign*.244,.49,.006,.009,2.68)
    with part('questBird',(0,5.62,8)):
        for sign in (-1,1):
            rod(GOLD,(0,5.627,8),(sign*.134,5.627,7.912),.023,1.8)
            rod(GOLD,(0,5.627,8),(sign*.044,5.627,8.078),.012,1.71)
    # Fan with brass ribs, sealed invitation and an asymmetric stone repair.
    box(oak,0,7.11,6.139,.86,1.13,.061,1.36)
    box(20,0,7.11,6.18,.74,1.01,.021,.64)
    for s in (-1,1):
        for d in (0,.038):
            box(GOLD,s*(.407-d),7.11,6.182,.013,1.104-2*d,.018,1.51)
            box(GOLD,0,7.11+s*(.544-d),6.182,.813-2*d,.014,.018,1.52)
    box(10,-.238,6.97,6.203,.186,.33,.02,.62)
    for i in range(4):
        for s in (-1,1):
            if s==1 and i==3:continue
            box(3,-.24+.111*s,6.84+.085*i,6.218,.044,.079,.023,1.45)
    for i in range(6):
        rod(GOLD,(-.29+.022*i,6.85,6.227),(-.28+.022*i,6.92+.04*sin(i),6.231),.011,1.43)
    oval(oak,0,7.362,6.228,.134,.159,1.24)
    oval(LINEN,0,7.332,6.259,.094,.121,1.17)
    for s in (-1,1):
        oval(oak,.042*s,7.359,6.351,.014,.009,.73)
        rod(JADE,(s*.055,7.208,6.244),(s*.195,7.087,6.266),.049,1.28)
        for k in range(6):
            oval(GOLD,s*(.07+k*.014),7.198-k*.021,6.305,.008,.008,1.67)
    for k in range(7):
        a=(k-3)*.039
        rod(GOLD,(a,6.721,6.442-abs(a)*.23),(a*.39,6.99,6.374),.004,1.23)
    rod(GOLD,(.193,7.116,6.321),(.193,7.039,6.321),.005,1.68)
    for h in (7.116,7.082):rod(GOLD,(.193,h,6.321),(.152,h,6.321),.005,1.68)
    tube(JADE,(0,6.7,6.222),(0,7.23,6.222),.236,.079,1.57,24)
    for s in (-1,1):rod(GOLD,(0,6.82,6.459),(.076*s,6.883,6.451),.014,1.55)
    with part('questInvite',(0,7.26,6.38)):
        box(LINEN,0,7.146,6.39,.222,.12,.018,1.74)
        for h in (7.115,7.137,7.159):
            box(oak,0,h,6.401,.144,.006,.003,.76)
        rod(20,(.07,7.117,6.4),(.07,7.117,6.416),.028,1.56)
    with part('questFan',(0,7.119,6.41)):
        def point(i):return .312*sin((i-8)*.127),7.119+.312*cos((i-8)*.127),6.442
        for i in range(16):
            q(20,(0,7.119,6.442),point(i),point(i+1),(0,7.119,6.442),.13,.18,.84+.31*(i%2))
            rod(GOLD,(0,7.119,6.45),point(i),.006,1.64)
    for x in (8.59,8.96):
        z=5.96 if x<8.8 else 2.8
        tube(GOLD,(x,6.95,z-.14),(x,6.95,z+.14),.029,.143,1.6,20)
        rod(10,(x,6.95,z+.139),(x,6.95,z+.148),.115,.51)
    rod(GOLD,(8.59,6.95,5.82),(8.59,6.95,3.57),.019,1.6)
    rod(GOLD,(8.59,6.95,3.57),(8.96,6.95,2.66),.019,1.6)
    with part('questBook',(8.28,5.65,2.6)):
        for s in (-1,1):
            box(oak,8.16+s*.128,5.64,2.74,.256,.068,.36,1.32)
            box(LINEN,8.16+s*.128,5.68,2.74,.245,.023,.34,1.57)
    for i,z in enumerate([.7,-.1,-.9]):
        with part('questPin'+str(i),(-8,6.413,z)):
            ring(-8,6.42,z,.1)
            rod(GOLD,(-8,6.414,z),(-8,6.46,z),.012,1.62)
        with part('questWater'+str(i),(-8,6.632,z)):
            rod(JADE,(-8,6.626,z),(-8,6.632,z),.081,1.36)
    with part('questCylinder',(-2.8,4.296,-8.91)):
        rod(GOLD,(-2.92,4.296,-8.91),(-2.68,4.296,-8.91),.036,1.59)
        for x in (-2.88,-2.72):rod(GOLD,(x,4.296,-8.91),(x,4.356,-8.91),.011,1.7)

    with part('questFlap',(-8,6.418,-.52)):
        box(oak,-8,6.422,-.52,.194,.021,.215,1.31)
        ring(-8,6.437,-.52,.042)
        box(GOLD,-8,6.44,-.574,.031,.011,.036,1.36)
