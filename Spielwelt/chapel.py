"""R5-2 / R6-2. Plain oak pews, lectern, limestone altar and a small positive organ."""
from random import Random
from ballroom import hall_shell
from daily import daily
from finishes import WALNUT as oak, LINEN as cloth, LEATHER as leather, SANDSTONE as lime
from floors import floor
from food import forms

def chapel(room,box,tube,q):
    rod,profile,oval=forms(tube,q)
    rand=Random(5262).uniform
    iron,red=10,20
    def pos(item):return room['left']-item['x'],9.8-item['y']
    hall_shell(room,box,tube,q,False)
    box(iron,0,-.076,8,10.81,.131,4.01,1.52)
    floor(room,box)
    daily('R5-2',room,box,tube,q)
    altar,pulpit,organ,stool=room['furniture']

    for pew in room['pews']:
        x,z=pos(pew)
        w,d=pew['w'],pew['d']
        tone=rand(.86,1.13)
        for side in (-1,1):
            v=z+side*(d/2-.032)
            box(oak,x,.228,v,w-.05,.456,.064,tone)
            box(oak,x,.051,v,w,.098,.068,tone*1.14)
            box(oak,x+.183,.657,v,.095,.447,.064,tone)
            for h in (.185,.423,.744):
                box(iron,x+.177,h,v+side*.033,.016,.016,.005,2.1)
        for k in (-1,1):
            box(oak,x-.028+k*.094,.455,z,.184,.054,d-.072,tone*(1.21+.047*k))
        box(oak,x+.19,.773,z,.061,.161,d-.06,tone*1.12)
        box(oak,x+.19,.865,z,.088,.034,d,tone*1.27)
        box(oak,x+.171,.167,z,.12,.045,d-.07,tone*.97)
        box(oak,x+.17,.115,z,.046,.069,d-.07,tone)

    def book(x,h,z,side):
        # Open pages fan out from a centre seam. Short lines suggest handwriting.
        box(leather,x,h,z,.266,.027,.369,1.14)
        for s in (-1,1):
            def page(u,v,y):
                return x+side*u,h+.028+.035*v+y,z+s*v
            q(cloth,page(-.122,0,0),page(.122,0,0),page(.122,.17,0),page(-.122,.17,0),.24,.17,1.69)
            box(cloth,x,h+.021,z+s*.086,.244,.015,.166,1.29)
            for i in range(10):
                u=.091-.019*i
                v=.022
                for j in range(4):
                    end=v+rand(.016,.029)
                    ink=red if i==0 and j==0 else oak
                    q(ink,page(u,v,.002),page(u+.003,v,.002),page(u+.003,end,.002),page(u,end,.002),.01,.01,.76)
                    v=end+.006
        box(red,x-side*.05,h+.034,z,.193,.006,.009,.64)

    x,z=pos(altar)
    for h,w,b,d,t in [(.059,.63,.118,1.32,.81),(.144,.54,.055,1.23,.99),(.464,.447,.59,1.09,.92),(.796,.573,.078,1.22,1.11),(.875,altar['w'],.088,altar['d'],1.22)]:
        if b>.5:
            for j in range(3):
                box(lime,x,h+(j-1)*b/3,z,w,b/3-.004,d,t*(1+.04*j))
        else:box(lime,x,h,z,w,b,d,t)
    box(cloth,x,.925,z,.692,.012,1.397,1.62)
    for s in (-1,1):
        box(cloth,x,.818,z+s*.695,.68,.216,.012,1.38)
        box(cloth,x,.737,z+s*.704,.679,.012,.007,1.67)
    book(x+.061,.945,z,-1)
    # A small wooden crucifix on the end wall, without a gilded surround.
    wall=-5.281
    box(oak,wall,1.851,z,.095,1.232,.101,.79)
    box(oak,wall,2.112,z,.098,.097,.81,.82)
    def relief(v,h):return wall+.095,h,z+v
    for s in (-1,1):
        tube(lime,relief(.063*s,2.016),relief(.207*s,2.057),.031,.02,1.23,9)
        tube(lime,relief(.207*s,2.057),relief(.335*s,2.111),.023,.013,1.23,9)
        oval(lime,*relief(.337*s,2.111),.019,.025,1.23)
        tube(lime,relief(.032*s,1.697),relief(.021*s,1.441),.026,.014,1.05,9)
    profile(lime,wall+.095,z,[(1.711,.045),(1.887,.039),(1.998,.064),(2.035,.051),(2.046,.022)],1.26,10,1.23)
    profile(cloth,wall+.095,z,[(1.672,.074),(1.825,.059),(1.848,.048)],1.46,10,1.24)
    oval(lime,wall+.115,2.092,z+.019,.057,.074,1.29)
    oval(oak,wall+.085,2.129,z+.019,.057,.048,1.06)

    # Open at the back so the player can stand behind the book rest.
    x,z=pos(pulpit)
    front=x+pulpit['w']/2
    for s in (-1,1):
        v=z+s*(pulpit['d']/2-.035)
        for a in (-1,1):
            box(oak,x+a*.38,.479,v,.077,.958,.074,1.23)
        box(oak,x,.937,v,pulpit['w'],.064,.092,1.29)
        box(oak,x,.155,v,.777,.091,.065,1.11)
        for i in range(5):box(oak,x+(i-2)*.132,.55,v,.127,.705,.038,.81+.044*i)
    for i in range(7):
        box(oak,front-.058,.526,z+(i-3)*.116,.068,.984,.113,rand(.81,1.09))
    for h in (.135,.917):box(oak,front-.018,h,z,.044,.086,.847,1.15)
    box(oak,front-.106,1.046,z,.305,.066,.949,1.36)
    box(oak,front-.251,1.102,z,.027,.053,.59,1.21)
    book(front-.106,1.096,z,1)

    # Single manual, two stops, individual flue pipes with feet and mouth cuts.
    x,z=pos(organ)
    front=x-organ['w']/2
    box(oak,x+.082,.447,z,.402,.892,organ['d'],.81)
    box(iron,x+.22,1.573,z,.048,1.427,.94,1.37)
    for s in (-1,1):
        v=z+s*(organ['d']/2-.034)
        box(oak,x+.067,1.141,v,.431,2.282,.066,1.22)
        box(oak,x-.129,.383,z+s*.316,.033,.692,.052,1.23)
        box(oak,x-.127,.378,z+s*.154,.017,.527,.272,.94)
        rod(iron,(x-.121,.991,z+s*.404),(x-.181,.991,z+s*.404),.013,3.76)
        oval(oak,x-.193,.991,z+s*.404,.029,.028,1.66)
    for h in (.07,.752,1.102,2.292):
        box(oak,x+.052,h,z,.475,.069,1.048,1.41)
    box(oak,front+.22,.913,z,.053,.088,.936,1.34)
    box(iron,front+.097,.828,z,.182,.005,.77,.81)
    box(oak,front+.111,.799,z,.226,.059,.869,1.12)
    for i in range(28):
        v=z+(i-13.5)*.027
        box(cloth,front+.096,.841,v,.177,.024,.024,1.67)
        if i%7 not in (2,6):box(iron,front+.132,.864,v+.0135,.109,.024,.015,.77)
    for i in range(-8,9):
        v=z+i*.054
        u=x-.056
        h=2.215-.096*abs(i)
        r=.024-.00068*abs(i)
        t=rand(4.01,5.08)
        profile(iron,u,v,[(1.122,.007),(1.232,r),(h,r),(h+.002,r*.81),(h-.033,r*.81)],t,12)
        box(iron,u-r,1.251,v,.006,.019,r*1.32,.58)
        box(cloth,u-r,1.266,v,.007,.006,r*1.32,1.79)
        box(cloth,u-r+.002,(h+1.285)/2,v+.006,.004,h-1.285,.004,1.68)
    box(oak,x-.09,1.175,z,.036,.048,.968,1.17)
    x,z=pos(stool)
    box(oak,x,.484,z,stool['w'],.058,stool['d'],1.19)
    for s in (-1,1):box(oak,x,.228,z+s*.314,.247,.456,.064,1.24)
    box(oak,x,.192,z,.055,.086,.643,1.12)
