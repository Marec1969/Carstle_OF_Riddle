"""Small relief paintings in the reading room. Each layer has its own depth."""
from math import sin,cos,tau
from finishes import WALNUT as wood,LINEN as ivory,STRAW as gold,OLIVE as leaf

def gallery(room,box,q):
    slate,red,ochre=10,20,1
    for art in room['paintings']:
        wall,w,h,t=map(art.get,('wall','width','height','offset'))
        def point(u,v,d):
            y=art.get('center',1.59)+v
            if wall=='right':return -5.34+d,y,9.8-t-u
            if wall=='left':return 5.34-d,y,9.8-t+u
            if wall=='court':return room['left']-t+u,y,6.035+d
            return room['left']-t-u,y,9.965-d
        def rail(m,u,v,d,a,b,c,k):
            if wall in ('left','right'):a,c=c,a
            box(m,*point(u,v,d),a,b,c,k)
        rail(wood,0,0,.007,w,h,.014,.85)
        for inset,thick,d,m,k in [(.012,.024,.044,wood,1.3),(.03,.012,.052,gold,1.54),(.05,.028,.041,wood,1.12),(.068,.009,.05,gold,1.8)]:
            for sign in (-1,1):
                rail(m,0,sign*(h/2-inset),d,w-2*inset+thick,thick,d*1.5,k)
                rail(m,sign*(w/2-inset),0,d,thick,h-2*inset-thick,d*1.5,k)
        def poly(m,k,l,*uv):
            p=[point((u-.5)*(w-.13),(v-.5)*(h-.13),.016+.0016*l) for u,v in uv]
            for a,b in zip(p[1:],p[2:]):q(m,p[0],a,b,b,.12,.12,k)
        def rect(m,k,l,x,y,a,b):
            poly(m,k,l,(x,y),(x+a,y),(x+a,y+b),(x,y+b))
        def oval(m,k,l,x,y,a,b):
            poly(m,k,l,*[(x+a*cos(i*tau/20),y+b*sin(i*tau/20)) for i in range(20)])
        if 'theme' in art:
            royal(art['theme'],rect,oval,poly)
            continue
        if wall=='left':
            rect(wood,.51,0,0,0,1,1)
            rect(ochre,.85,1,0,0,1,.28)
            oval(slate,.52,2,.52,.21,.45,.085)
            oval(leaf,1.27,3,.7,.5,.146,.245)
            rect(leaf,1.36,4,.65,.59,.1,.29)
            oval(gold,1.2,5,.7,.88,.076,.022)
            oval(ivory,1.22,5,.768,.584,.017,.065)
            for i,(u,v,m) in enumerate([(.28,.42,red),(.39,.55,gold),(.52,.43,red),(.4,.36,ochre),(.63,.37,gold)]):
                oval(m,1.24,6+i*2,u,v,.106,.112)
                oval(ivory,1.38,7+i*2,u+.035,v+.046,.021,.022)
            poly(gold,1.26,16,(.14,.36),(.76,.36),(.59,.17),(.31,.17))
            rect(ivory,1.27,17,.14,.338,.62,.022)
            continue
        sea=wall=='court'
        rect(slate if sea else ochre,3.8 if sea else 1.65,0,0,0,1,1)
        oval(ivory,1.86,1,.78,.72,.071,.071*(w-.13)/(h-.13))
        for x,y in [(.19,.8),(.59,.65),(.83,.57)]:
            oval(ivory,1.07,2,x,y,.134,.023)
            oval(ivory,1.15,3,x+.024,y+.019,.068,.035)
        for i,v in enumerate([.35,.61,.45,.52,.29,.45,.37,.53,.26]):
            x=i/10
            poly(slate,2.1+i%3*.38,4+i%2,(x,.21),(x+.105,v),(x+.2,.21))
        if sea:
            rect(slate,1.56,6,0,0,1,.31)
            for i in range(18):
                rect(gold if i%3==0 else ivory,1.08,7,.04+(i*17%19)*.045,.04+(i%6)*.042,.078,.011)
            poly(wood,.65,8,(.18,.34),(.74,.34),(.65,.22),(.29,.22))
            rect(wood,.66,9,.447,.32,.017,.56)
            poly(ivory,1.51,10,(.423,.81),(.423,.37),(.19,.397))
            poly(gold,1.72,10,(.483,.77),(.71,.382),(.483,.39))
            poly(red,1.4,11,(.45,.88),(.28,.83),(.45,.794))
        else:
            poly(leaf,.77,6,(0,0),(0,.21),(.39,.47),(.96,.19),(1,.19),(1,0))
            rect(wood,1.32,7,.21,.36,.44,.17)
            for j,(x,y) in enumerate([(.2,.62),(.34,.81),(.54,.656)]):
                rect(slate,1.48,8,x,.348,.11,y-.348)
                rect(ivory,1.24,9,x+.06,.348,.05,y-.348)
                poly(red,1.05,10,(x-.016,y),(x+.055,y+.142),(x+.126,y))
                rect(wood,.53,11,x+.032,y-.105,.023,.064)
            for i in range(8):
                x=.076+i*.12
                y=.22+.093*(i%3)
                for j in range(3):
                    a=.073-.013*j
                    poly(leaf,1.06+j*.19,12+j,(x-a,.047*j),(x,y-.08+.05*j),(x+a,.047*j))

def royal(theme,rect,oval,poly):
    iron,red,amber=10,20,1
    def line(m,k,l,a,b,w):
        x,y=a;u,v=b
        d=max(.001,((u-x)**2+(v-y)**2)**.5)
        dx,dy=(v-y)*w/d,(x-u)*w/d
        poly(m,k,l,(x+dx,y+dy),(u+dx,v+dy),(u-dx,v-dy),(x-dx,y-dy))
    if theme.startswith('ancestor'):
        i=int(theme[8:])
        cloth=(red,leaf,iron)[i%3]
        tone=3.76 if cloth==iron else 1.16
        hair=(wood,ivory,amber)[(i//2)%3]
        x=.50+.039*(i%3-1)
        rect(wood,.63,0,0,0,1,1)
        oval(cloth,tone*.62,1,.5,.5,.46,.48)
        oval(wood,.49,2,.5,.5,.423,.45)
        oval(hair,.9,3,x,.586,.215,.257)
        poly(cloth,tone,4,(.02,0),(.105,.286),(x,.458),(.889,.289),(.98,0))
        for sign in (-1,1):
            line(gold,1.63,5,(x+sign*.32,.309),(x,.112),.014)
            for k in range(6):oval(ivory,1.67,6,x+sign*k*.048,.135+.029*k,.014,.01)
            oval(ivory,1.51,7,x+sign*.122,.376,.139,.058)
        oval(gold,1.7,8,x,.113,.064,.043)
        oval(red,1.44,9,x,.113,.041,.027)
        oval(amber,1.55+.08*(i%4),10,x,.583,.159,.178)
        for sign in (-1,1):
            a=x+sign*.068
            oval(wood,.41,11,a,.61,.039,.008)
            oval(ivory,1.69,12,a,.58,.033,.011)
            oval(wood,.39,13,a+.006*(i%3-1),.581,.014,.011)
            oval(gold,1.83,14,x+sign*.168,.489,.015,.022)
        line(wood,.84,14,(x,.568),(x-.016,.518),.006)
        oval(red,.89,15,x,.476,.046,.008)
        if i%2:
            poly(hair,1.1,16,(x-.155,.53),(x,.436),(x+.155,.53),(x+.116,.39),(x,.32),(x-.127,.39))
        if i%3==0:
            for j in range(5):
                a=x-.174+j*.087
                poly(gold,1.75,17,(a-.046,.703),(a,.817+.035*(j%2)),(a+.046,.703))
            rect(gold,1.47,18,x-.213,.688,.426,.029)
        else:
            oval(cloth,tone*1.12,17,x,.736,.245,.079)
            line(gold,1.78,18,(x-.224,.702),(x+.222,.716),.009)
            oval(ivory,1.69,19,x+.15,.747,.031,.023)
        return
    knight=theme.startswith('knight-')
    if knight:theme=theme[7:]
    if theme in ('sword','axe'):
        if not knight:
            metal=ivory if theme=='sword' else gold
            poly(metal,1.55,27,(.123,.43),(.325,.43),(.281,.325),(.224,.31),(.159,.335))
            line(metal,1.49,28,(.222,.323),(.222,.167),.018)
            if theme=='axe':
                for sign in (-1,1):
                    oval(gold,1.74,28,.223+sign*.099,.364,.051,.056)
                    oval(wood,.79,29,.223+sign*.099,.364,.033,.036)
            for k in (-1,0,1):
                line(metal,1.7,30,(.222,.18),(.222+k*.069,.134),.018)
                oval(metal,1.42,31,.222+k*.069,.13,.034,.016)
        beard=wood if theme=="sword" else ivory
        cloth=red if theme=='sword' else leaf
        rect(wood,.48,0,0,0,1,1)
        oval(cloth,.67,1,.48,.54,.445,.443)
        oval(wood,.64,2,.48,.553,.398,.407)
        poly(cloth,1.13,3,(.034,0),(.098,.339),(.457,.472),(.833,.343),(.897,0))
        poly(iron,3.8,4,(.218,0),(.16,.315),(.418,.439),(.746,.352),(.694,0))
        for s in (-1,1):
            oval(iron,4.64,5,.46+s*.238,.324,.168,.104)
            line(gold,1.29,6,(.46+s*.245,.389),(.46,.157),.012)
            for i in range(6):oval(gold,1.88,7,.46+s*(i*.041),.16+i*.039,.016,.014)
        oval(gold,2.13,8,.46,.149,.061,.052)
        oval(red,1.25,9,.46,.149,.037,.033)
        oval(beard,1.12,10,.449,.602,.223,.206)
        oval(amber,1.73,11,.469,.611,.156,.168)
        oval(beard,1.32 if cloth==red else 1.07,12,.471,.505,.157,.111)
        poly(beard,1.09,13,(.332,.512),(.617,.512),(.467,.365 if theme=='sword' else .298))
        for j in range(9):
            u=.47+(j-4)*.026
            line(beard,.82+.12*(j%3),14,(u,.493),(.47+(u-.47)*.34,.353+abs(j-4)*.023),.008)
        for j in range(3):
            y=.309-.037*j
            line(gold,1.07,15,(.082,y+.021),(.272,y-.014),.006)
            line(gold,1.07,15,(.653,y-.014),(.839,y+.021),.006)
        for s in (-1,1):
            line(wood,.57,14,(.474+s*.027,.647),(.474+s*.114,.665),.009)
            oval(ivory,1.25,14,.47+s*.081,.616,.035,.01)
            oval(wood,.36,15,.47+s*.081,.616,.013,.011)
            line(wood,1.11,15,(.47,.529),(.47+s*.088,.492),.013)
        line(ivory,1.29,15,(.47,.607),(.457,.566),.009)
        if knight:
            # Raised visor and a horsehair plume in the knight's own colours.
            oval(iron,4.14,16,.47,.731,.204,.126)
            poly(cloth,1.54,17,(.47,.828),(.367,.952),(.184,.912),(.123,.819),(.257,.87),(.444,.808))
            line(ivory,1.42,18,(.47,.847),(.47,.717),.009)
            rect(iron,2.1,17,.252,.675,.438,.064)
            rect(gold,1.65,18,.254,.671,.433,.012)
            for x in (.287,.657):
                oval(gold,1.87,18,x,.706,.019,.014)
                line(iron,4.18,19,(x,.671),(x,.525),.029)
            for j in range(5):rect(iron,5.55,19,.342+j*.059,.687,.021,.036)
        else:
            rect(gold,1.79,16,.269,.731,.395,.065)
            for i in range(5):
                x=.31+.078*i
                poly(gold,1.97,17,(x-.04,.794),(x,.882+.023*(i%2)),(x+.04,.794))
                oval(red,1.29,18,x,.762,.014,.014)
        rect(gold,1.69,18,.791,.069,.029,.691)
        if theme=='sword':
            poly(ivory,1.63,19,(.753,.335),(.805,.908),(.857,.335))
            poly(iron,4.6,20,(.805,.335),(.805,.908),(.857,.335))
            rect(gold,2.09,21,.668,.317,.275,.032)
        else:
            poly(iron,5.08,19,(.677,.626),(.806,.705),(.81,.784),(.674,.859),(.621,.742))
            rect(gold,1.97,20,.755,.7,.15,.082)
        oval(iron,4.92,22,.804,.233,.075,.061)
        for j in range(3):rect(iron,2.02,23,.777,.212+j*.018,.082,.005)
        return
    siege=theme=='siege'
    rect(iron if siege else amber,3.87 if siege else 1.53,0,0,0,1,1)
    oval(ivory,1.67,1,.208,.775,.046,.09)
    for i in range(5):
        x=.2*i
        poly(leaf,.77+i*.12,2,(x,.334),(x+.112,.587+.081*(i%2)),(x+.2,.336))
    rect(leaf,.78,3,0,0,1,.397)
    if siege:
        rect(iron,2.01,4,.531,.39,.39,.286)
        for x in (.512,.682,.842):
            rect(iron,4.2,5,x,.39,.099,.399)
            poly(red,.96,6,(x-.012,.786),(x+.047,.944),(x+.111,.786))
            rect(wood,.57,7,x+.042,.612,.015,.076)
    else:
        poly(iron,4.94,4,(.03,0),(.392,.391),(.511,.391),(.352,0))
    for j in range(14):
        x=.05+j*.068
        m=red if j<7 else leaf
        line(wood,.69,8,(x,.245),(x+.037,.636+.093*(j%3)),.004)
        if j%3==0:poly(m,1.51,9,(x+.037,.635),(x-.035,.576),(x+.037,.522))
        rect(m,1.16,10,x-.019,.226,.041,.136)
        oval(iron,4.9,11,x,.384,.023,.043)
    for i in range(2):
        s=1-2*i
        x=.247+.508*i
        coat=red if not i else leaf
        hide=wood if not i else ivory
        for sign in (-1,1):
            for j in range(2):
                u=x+sign*(.063+j*.032)
                line(hide,1.22,12,(u,.187),(u+s*(.078-j*.111),.046),.011)
        oval(hide,1.29,13,x,.224,.151,.093)
        line(hide,1.31,14,(x+s*.093,.232),(x+s*.14,.38),.041)
        oval(hide,1.44,15,x+s*.158,.365,.061,.046)
        oval(wood,.46,16,x+s*.157,.382,.007,.011)
        line(iron,4.83,17,(x,.245),(x,.472),.042)
        oval(iron,5.83,18,x,.514,.041,.076)
        rect(wood,.41,19,x-.038,.505,.077,.016)
        poly(coat,1.28,20,(x,.446),(x-s*.194,.298),(x,.308))
        line(ivory,1.91,21,(x,.385),(x+s*.234,.74),.008)
        oval(gold,1.7,22,x,.349,.067,.117)
        oval(coat,1.26,23,x,.349,.052,.095)
        rect(gold,1.7,24,x-.008,.271,.016,.157)
        rect(gold,1.7,25,x-.036,.342,.072,.018)
