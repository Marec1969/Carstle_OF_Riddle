"""Floor courses in room-local metres. Keep the existing collision plane and sills."""
from random import Random
import masonry as surface

def floor(room,box):
    style=room['floorFinish']
    rng=Random(1700+room['wing']*37+int(room['left']*10)+room['floor'])
    # Width, length, material, brightness, joint and orientation.
    specs={
        'Nussbaumdielen':(.196,1.52,surface.WALNUT,.79,.005,True),
        'Zweifarbige Steinfliesen':(.435,.435,surface.IVORY,1.06,.007,True),
        'Helle Kieferndielen':(.265,1.83,surface.ASH,1.23,.005,True),
        'Eichendielen':(.24,1.96,surface.OAK,1.06,.005,True),
        'Basaltplatten':(.45,.69,surface.BASALT,1.12,.012,False),
        'Terrakottafliesen':(.31,.31,surface.CLAY,1.14,.009,False),
        'Kalksteinplatten':(.48,.52,surface.LIMESTONE,1.08,.009,True),
        'Ziegel im Läuferverband':(.174,.36,surface.CLAY,.95,.007,True),
        'Schieferplatten':(.38,.76,surface.SLATE,1.05,.009,False),
        'Stampflehm':(.46,.69,surface.LOAM,1.05,.001,False),
        'Breite Eschendielen':(.31,2.4,surface.ASH,1.35,.005,False),
        'Eichenparkett':(.16,.88,surface.OAK,1.15,.004,True),
        'Dunkle Dielen':(.215,1.87,surface.WALNUT,.83,.005,True),
        'Buchendielen':(.24,1.74,surface.BEECH,1.21,.005,False),
        'Geräucherte Eiche':(.27,2.65,surface.OAK,.92,.006,False),
    }
    width,length,m,light,gap,turn=specs[style]
    span=room['width']+.042
    cx=room['left']-room['width']/2
    depth=room['depth']+.012
    across,along=(span,depth) if turn else (depth,span)
    count=round(across/width)
    for i in range(count):
        v=(i+.5-count/2)*across/count
        a=-along/2
        while a<along/2-.001:
            step=length
            if a==-along/2 and i%2 and style not in ('Terrakottafliesen','Kalksteinplatten','Zweifarbige Steinfliesen'):step*=.51
            if m>=surface.OAK:step*=rng.uniform(.8,1.16)
            b=min(along/2,a+step)
            if along/2-b<length*.21:b=along/2
            u=(a+b)/2
            x,z=(cx+v,8+u) if turn else (cx+u,8+v)
            w,d=across/count-gap,b-a-gap
            t=light*rng.uniform(.87,1.11)
            if i in (0,count-1):t*=.84
            if style=='Schieferplatten' and i in (1,count-2):t*=1.33
            if style=='Terrakottafliesen' and (i+round(u/length))%2:t*=.87
            tile=surface.VERDE if m==surface.IVORY and (i+int((a+along/2)/length+.1))%2 else m
            if style=='Eichenparkett' and i%4<2:t*=.82
            box(tile,x,-.022,z,w if turn else d,.041,d if turn else w,t,2.3)
            a=b
