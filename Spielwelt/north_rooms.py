import masonry
from floors import floor as lay_floor
def shell(room,box,rand):
    stone,oak,iron=3,4,10
    left=room['left']
    cx=left-room['width']/2
    door=None if room.get('openCourt') else left-room['door']
    def coords(item):
        return left-item['x'],9.8-item['y'],item['w'],item['d']

    box(stone,cx,-.095,8,5.6,.14,4,.63)
    lay_floor(room,box)
    for _ in range(72):rand(.85,1.22)
    box(oak,cx,2.60,8,5.6,.18,4,.92)
    for i in range(5):box(oak,cx+(i-2)*1.12,2.425,8,.14,.18,4,.78)
    if door is None:
        box(oak,cx,2.38,5.94,5.36,.27,.39,1.08)
        box(masonry.GRANITE,cx,-.06,5.94,5.28,.1,.59,.95)
    else:
        for a,b in [(left-room["width"],door-.66),(door+.66,left)]:
            box(stone,(a+b)/2,1.25,5.96,b-a,2.51,.08,.9)
        box(stone,door,2.32,5.96,1.32,.36,.08)
        box(masonry.GRANITE,door,-.06,5.94,1.32,.1,.59,.95)
    # R5 and R6 share an open passage. The tower module supplies the T3 wall.
    for side in (-1,1):
        if room["passages"][0 if side>0 else 1] in ("T1","T3"):continue
        x=cx+side*2.7
        if door is None:
            x=cx+side*2.7
            box(stone,x,1.25,8,.15,2.51,4,.65)
            if side==1:
                for i in range(10):
                    for j in range(6):
                        box(stone,x-.045,.125+i*.25,8+(j-2.5)*.668,.196,.243,.661,rand(.92,1.21),2.3)
                continue
        elif abs(x)<1:x=side*.103
        elif x<-.5:
            x+=.047
            box(stone,x,1.235,8,.164,2.52,4,.58)
            box(stone,x,.173,8,.221,.348,4,.91)
            for i in range(3):
                for j in range(3):
                    box(stone,x+.213,.099+i*.202,8+(j-1)*.43,.234,.198,.424,1.08)
            box(stone,x+.219,.63,8,.258,.06,1.32,1.31)
        for i in range(10):
            for j in range(6):
                if x>-.5 and j in (2,3) and i<8:continue
                box(stone,x,.125+i*.25,8+(j-2.5)*.668,.196,.243,.661,rand(.92,1.21),2.3)
        if x<-.5:continue
        for edge in (-1,1):box(masonry.PORTAL,x,1,8+edge*.533,.196,2,.164,.99)
        if x<1 and door is not None:continue
        for j in range(8):box(oak,x-side*.05,1,8+(j-3.5)*.1125,.13,2,.11,.67)
        for h in (.24,1.74):box(iron,x-side*.125,h,8,.035,.063,.88,1.92)
    box(stone,cx,1.25,10.145,5.6,2.54,.09,.6)
    for i in range(10):
        for j in range(9):
            box(stone,cx+(j-4)*.586,.125+i*.25,10.054,.58,.243,.102,rand(.92,1.22),2.2)
    for pos in room['outer']:
        x=left-pos
        for side in (-1,1):box(masonry.WINDOW,x+side*.293,1.37,9.934,.084,1.218,.142,1.11)
        for h in (.73,2):box(masonry.WINDOW,x,h,9.912,.78,.115,.26,1.42)
        for h in (1.14,1.61):box(iron,x,h,9.939,.52,.027,.039,2.3)
        box(oak,x,1.37,9.94,.037,1.2,.06,1.13)

    return list(map(coords,room["furniture"]))
