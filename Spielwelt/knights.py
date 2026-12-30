"""R3-2 / R4-2. Banquet hall, in metres above the T3 landing."""
from math import sin, cos, pi
from random import Random
from ballroom import hall_shell
from finishes import WALNUT as oak, LINEN as linen, STRAW as brass, LEATHER
from food import forms
from floors import floor
from hearth import hearth
from paintings import gallery

def knights(room,box,tube,q,part,level):
    rod,profile,oval=forms(tube,q)
    rand=Random(342).uniform
    iron,wine=10,20
    hall_shell(room,box,tube,q,False)
    box(iron,0,-.077,8,10.81,.135,4.01,1.68)
    floor(room,box)
    gallery(room,box,q)
    table,fire=room['furniture']
    cx,cz=room['left']-table['x'],9.8-table['y']
    length,width=table['w'],table['d']
    # Five long oak boards over paired trestles, pegged to a central stretcher.
    for i in range(-2,3):
        box(4,cx,.754,cz+i*width/5,length,.092,width/5-.003,rand(.87,1.08))
    for sign in (-1,1):
        box(oak,cx,.679,cz+sign*(width/2-.078),length-.19,.104,.062,1.12)
        box(oak,cx+sign*(length/2-.036),.755,cz,.078,.099,width+.007,1.13)
    box(oak,cx,.238,cz,length-.49,.122,.102,1.03)
    for i in range(5):
        u=cx+(i-2)*(length-.84)/4
        box(oak,u,.647,cz,.14,.132,.85,1.27)
        box(oak,u,.071,cz,.187,.134,.83,1.16)
        for side in (-1,1):
            profile(oak,u,cz+side*.272,[(.12,.084),(.174,.089),(.204,.064),(.353,.052),(.511,.081),(.556,.063),(.604,.084)],1.26,10)
            box(iron,u,.094,cz+side*.347,.191,.088,.051,2.38)
            box(brass,u,.675,cz+side*.437,.035,.034,.017,1.38)
    box(wine,cx,.804,cz,length-.25,.008,.227,.68)
    for s in (-1,1):
        box(brass,cx,.81,cz+.098*s,length-.25,.003,.008,1.46)
    for seat in room['chairs']:
        x,z=room['left']-seat['x'],9.8-seat['y']
        s=1 if z>cz else -1
        back=z+s*.19
        tone=rand(.96,1.33)
        for a in (-1,1):
            u=x+a*.175
            for b in (-1,1):
                v=z+b*s*.19
                box(oak,u,.214,v,.053,.428,.052,tone)
                box(oak,u,.042,v,.063,.078,.062,tone*.85)
                if b==1:
                    box(oak,u,.742,v,.052,.614,.056,tone)
                    profile(oak,u,v,[(1.035,.035),(1.064,.024),(1.091,.039),(1.123,.008)],tone,8)
            box(oak,u,.168,z,.031,.047,.38,tone)
            box(oak,x+a*.085,.713,back,.041,.46,.03,tone*1.1)
        box(oak,x,.199,back,.347,.038,.034,tone)
        box(4,x,.451,z,seat['w'],.065,seat['d'],tone)
        box(oak,x,.971,back,.354,.112,.048,tone)
        box(oak,x,.573,back,.35,.059,.038,tone)
        for a in (-1,1):
            box(brass,x+a*.139,.973,back+s*.027,.019,.019,.008,1.27)
        # Individual place setting: glazed rim, stemmed cup, knife and spoon.
        v=cz+s*.287
        u=x+rand(-.013,.013)
        profile(linen,u,v,[(.801,.094),(.813,.099),(.837,.138),(.843,.137),(.844,.119),(.819,.092),(.819,.001)],1.43,20)
        profile(brass,u,v,[(.844,.131),(.845,.127)],1.45,20)
        a,b=u-s*.275,cz+s*.193
        row=round((3.1-x)/.8)
        assert 0<=row<10
        # The scorch is smaller than the cup base. One swallow, repeated blades.
        def scorch(i,j,k,l):
            rod(iron,(a+i,.8011,b+j),(a+k,.8011,b+l),.003,.51,6)
        if s>0 and row==4:
            for d in (-1,1):
                scorch(0,0,.026*d,-.022)
                scorch(.026*d,-.022,.013*d,.002)
                scorch(0,0,.011*d,.023)
        else:
            scorch(0,-.031,0,.031)
            if row%2:scorch(-.018,.012,.018,.012)
            else:
                for t in range(4):scorch(0,-.017,.02,-.029+t*.008)
        with part('questToast'+('A' if s>0 else 'B')+str(row),(a,.8,b)):
            profile(iron,a,b,[(.801,.048),(.811,.048),(.824,.016),(.873,.012),(.89,.038),(.913,.05),(.977,.061),(.979,.055),(.926,.044),(.898,.002)],4.81,12)
            profile(brass,a,b,[(.965,.059),(.977,.062)],1.62,12)
        for j in (-1,1):
            a=u+j*s*.179
            box(oak,a,.81,v+s*.076,.024,.017,.106,1.39)
            box(brass,a,.811,v+s*.026,.026,.018,.012,1.37)
            if j==1:
                box(iron,a,.809,v-s*.046,.026,.009,.139,5.4)
                box(linen,a+.012,.815,v-s*.046,.004,.003,.131,1.87)
            else:
                box(iron,a,.81,v-s*.021,.012,.009,.094,5.3)
                oval(iron,a,.813,v-s*.085,.023,.011,5.09,1.49)
    for light in room['lights']:
        x,z=room['left']-light['x'],9.8-light['y']
        h=light['base']
        profile(brass,x,z,[(.808,.081),(.823,.086),(.837,.058),(.845,.033),(.882,.018),(h-.052,.021),(h-.031,.043),(h,.026)],1.44,12)
        for j in ((-1,0,1) if light['mount']=='Dreiarmiger Leuchter' else (0,)):
            a=x+j*.17
            y=h-.048*abs(j)
            if j:
                for k in range(8):
                    def arm(t):return x+j*.17*sin(pi*t/2),h-.109-.052*sin(pi*t)+.061*t,z
                    tube(brass,arm(k/8),arm((k+1)/8),.013,.013,1.6,7)
            profile(brass,a,z,[(y-.013,.018),(y+.009,.069),(y+.022,.066),(y+.031,.03),(y+.067,.032)],1.62,12)
            top=y+rand(.205,.259)
            profile(linen,a,z,[(y+.066,.026),(top,.026),(top+.002,.003)],1.77,12)
            oval(linen,a+.023,top-.028,z,.006,.035,1.91)
            tube(iron,(a,top,z),(a,top+.023,z),.003,.002,.83,6)
            profile(1,a,z,[(top+.012,.003),(top+.038,.018),(top+.089,.001)],5.69,9)

    # Rotate the fireplace onto the short wall. Its local +Z faces the masonry.
    fx,fz=room['left']-fire['x'],9.8-fire['y']
    def turn(p):return fx+p[2],p[1],fz-p[0]
    def fbox(m,x,y,z,w,h,d,*args):box(m,*turn((x,y,z)),d,h,w,*args)
    def ftube(m,a,b,*args):tube(m,turn(a),turn(b),*args)
    def fq(m,a,b,c,d,*args):q(m,turn(a),turn(b),turn(c),turn(d),*args)
    def fpart(name,pivot):
        x,y,z=turn(pivot)
        return part('flameFeast'+name[-1],(-z,y,x))
    hearth(dict(left=0,furniture=[dict(x=0,y=9.8)]),fbox,ftube,fq,fpart,level,hall_id=0)
    # Steel ridge and bevels catch different amounts of the firelight.
    for sign in (-1,1):
        def blade(l,w=0,d=0):
            return fx-.119+sign*.026-d,1.976+.64*l+.768*w,fz+sign*(.768*l-.64*w)
        for edge in (-1,1):
            for a,b,r,R in [(-.335,.433,.049,.033),(.433,.63,.033,.001)]:
                q(iron,blade(a,0,.014),blade(b,0,.014),blade(b,edge*R),blade(a,edge*r),.32,.04,7.63 if edge>0 else 4.65)
                q(linen,blade(a,edge*r),blade(b,edge*R),blade(b,edge*R*.83,.004),blade(a,edge*r*.83,.004),.31,.008,2.06)
            rod(brass,blade(-.346),blade(-.378,.167*edge),.022,1.75)
            oval(brass,*blade(-.378,.167*edge),.028,.028,1.98)
        rod(LEATHER,blade(-.362),blade(-.573),.029,1.28)
        for i in range(6):
            a=-.372-i*.034
            rod(brass,blade(a),blade(a-.008),.031,1.54,8)
        oval(brass,*blade(-.605),.051,.051,1.87)
        oval(wine,*blade(-.605,0,.044),.019,.02,1.15)
        rod(iron,blade(.222,0,-.25),blade(.222,0,-.006),.012,2.12)
