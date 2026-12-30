"""Shared room coordinates. x increases to the right as viewed from the court."""
import masonry
from floors import floor as lay_floor
from finishes import WALNUT
from math import tau,cos,sin
from pathlib import Path
import json
rooms=json.loads((Path(__file__).resolve().parents[1]/'Konstruktionspläne/Zimmer/raeume.json').read_text('utf8'))
stone,wood,iron=3,4,10

def interiors(box,tube,q,part):
    from windlass import windlass
    # Export bounds and interaction centres from the same layout as the SVG.
    values=[]
    for room in (rooms['R1'],rooms['R2']):
        for item in room['furniture']:
            values.append([room['left']-item['x'],9.8-item['y'],item['w']/2,item['d']/2])
    kitchen=rooms['R3']
    for item in kitchen['furniture']:
        values.append([item['y']-9.8,kitchen['left']-item['x'],item['d']/2,item['w']/2])
    pantry=rooms['R4']
    for item in pantry['furniture']:
        for x in item.get('hooks',[item['x']]):
            values.append([item['y']-9.8,pantry['left']-x,item['d']/2,.18 if 'hooks' in item else item['w']/2])
    bakery=rooms['R5']
    bakeryStart=len(values)
    for item in bakery['furniture']:
        values.append([item['x']-bakery['left'],item['y']-9.8,item['w']/2,item['d']/2])
    armoury=rooms['R6']
    armouryStart=len(values)
    for item in armoury['furniture']:
        values.append([item['x']-armoury['left'],item['y']-9.8,item['w']/2,item['d']/2])
    assert all(rooms[k].get('openCourt') and rooms[k]['door'] is None and not rooms[k]['court'] for k in ('R7','R8')), 'Keep the stable and smithy open to the yard'
    stableStart=len(values)
    for west in (rooms['R7'],rooms['R8']):
        for item in west['furniture']:
            values.append([9.8-item['y'],item['x']-west['left'],item['d']/2,item['w']/2])
    bedroom=[[room['left']-item['x'],9.8-item['y'],item['w']/2,item['d']/2]
             for room in (rooms['R1-1'],rooms['R2-1']) for item in room['furniture']]
    lounge=[[item['y']-9.8,reading['left']-item['x'],item['d']/2,item['w']/2] for reading in (rooms['R3-1'],rooms['R4-1']) for item in reading['furniture']]
    hearth=[[item['x']-upper['left'],item['y']-9.8,item['w']/2,item['d']/2] for upper in (rooms['R5-1'],rooms['R6-1']) for item in upper['furniture']]
    regalia=[[9.8-item['y'],item['x']-upper['left'],item['d']/2,item['w']/2] for upper in (rooms['R7-1'],rooms['R8-1']) for item in upper['furniture']]
    hall=rooms['R1-2-R2-2']
    ballroom=[[hall['left']-it['x'],9.8-it['y'],it['w']/2,it['d']/2] for it in hall['furniture']]
    feast=rooms['R3-2-R4-2']
    knights=[[it['y']-9.8,feast['left']-it['x'],it['d']/2,it['w']/2] for it in feast['furniture']+feast['chairs']]
    chapel=rooms['R5-2-R6-2']
    altar,pulpit,organ,stool=chapel['furniture']
    fittings=[altar,organ,stool]+chapel['pews']
    # Three sides leave the preacher's position accessible from the altar.
    fittings.append(dict(pulpit,x=pulpit['x']-pulpit['w']/2+.105,w=.21))
    for sign in (-1,1):
        fittings.append(dict(pulpit,y=pulpit['y']+sign*(pulpit['d']/2-.035),d=.07))
    chapelBounds=[[it['x']-chapel['left'],it['y']-9.8,it['w']/2,it['d']/2] for it in fittings]
    treasury=[[9.8-it['y'],it['x']-r['left'],it['d']/2,it['w']/2] for r in (rooms['R7-2'],rooms['R8-2']) for it in r['furniture']]
    guest=rooms['R8-1']
    def spot(item):return [9.8-item['y'],item['x']-guest['left']]
    wash,closet=map(spot,guest['furniture'][1:])
    shelf=rooms['R1']
    constants=Path(__file__).resolve().parents[1]/'Quest'/'layout.h'
    def row(nums):return '{'+','.join(f'{v:.4f}f' for v in nums)+'}'
    clock=next(i for i in rooms['R6-1']['furniture'] if i['name']=='Standuhr')
    shaft=rooms['R2']['shaft']
    walk=shaft['walkway']
    depth,={r['depth'] for r in rooms.values()}
    winch=rooms['R2']['furniture'][1]
    brake=winch['brake']
    stall=rooms['R7']
    gate=stall['sideGate']
    weight=rooms['R8']['weight']
    import picker
    constants.write_text('#pragma once\nnamespace layout {\n'+
        f"constexpr float brakeX={rooms['R2']['left']-winch['x']+brake['offsetX']:.4f}f,brakeZ={9.8-winch['y']+brake['offsetZ']:.4f}f,brakeY={brake['height']:.4f}f,brakeW={brake['width']/2:.4f}f,brakeH={brake['sizeY']/2:.4f}f;\n"+
        f"constexpr float weightX={9.8-weight['y']:.4f}f,weightZ={weight['x']-rooms['R8']['left']:.4f}f,weightR={weight['radius']:.4f}f;\n"+
        f'constexpr float pickerLength={picker.LENGTH:.4f}f,pickerTail={picker.TAIL:.4f}f;\n'+
        f'constexpr float roomHalfDepth={depth/2:.4f}f;\n'+
        f"constexpr float t2Entry={shaft['entryZ']}f,t2Width={shaft['width']}f,t2Radius={shaft['radius']}f;\n"+
        f"constexpr float galleryX={walk['x']}f,galleryZ={walk['z']}f,galleryHalf={walk['width']/2}f;\n"+
        f"constexpr float clockX={clock['x']-rooms['R6-1']['left']:.4f}f,clockZ={clock['y']-9.8:.4f}f;\n"+
        'struct Bounds {float x,z,w,d;};\nconstexpr Bounds furniture[]={'+','.join(map(row,values))+'};\n'+
        f'constexpr int bakeryStart={bakeryStart};\n'+
        f'constexpr int armouryStart={armouryStart};\n'+
        f"constexpr float gateX={9.8-gate['y']:.4f}f,gateZ={gate['x']-stall['left']:.4f}f,gateSpan={gate['span']:.4f}f,horseZ={stall['horses'][0]-stall['left']:.4f}f;\n"+
        f'constexpr int stableStart={stableStart};\n'+
        'constexpr Bounds treasury[]={'+','.join(map(row,treasury))+'};\n'+
        'constexpr Bounds chapel[]={'+','.join(map(row,chapelBounds))+'};\n'+
        'constexpr Bounds knights[]={'+','.join(map(row,knights))+'};\n'+
        'constexpr Bounds ballroom[]={'+','.join(map(row,ballroom))+'};\n'+
        'constexpr Bounds bedroom[]={'+','.join(map(row,bedroom))+'};\n'+
        'constexpr Bounds hearth[]={'+','.join(map(row,hearth))+'};\n'+
        'constexpr Bounds regalia[]={'+','.join(map(row,regalia))+'};\n'+
        'constexpr float wash[]='+row(wash)+',closet[]='+row(closet)+';\n'+
        'constexpr Bounds reading[]={'+','.join(map(row,lounge))+'};\n'+
        'constexpr float cans[]='+row([9.8-y for y in shelf['doses']])+';\n'+
        'constexpr int keyCan='+str(shelf['doses'].index(shelf['items'][0]['y']))+';\n}\n')
    for key in ('R1','R2'):
        room=rooms[key]
        left=room['left']
        center=left-room['width']/2
        box(stone,center,-.08,8,room['width']+.03,.14,room['depth'],.84)
        lay_floor(room,box)
        for sign in (-1,1):
            box(masonry.WINDOW,center+sign*.328,1.39,9.943,.074,1.33,.115,1.29)
            box(masonry.WINDOW,center,1.39+sign*.64,9.938,.741,.073,.127,1.22)
            if key!="R2":box(iron,center,1.39+sign*.218,9.952,.615,.024,.027,3.1)
            for i in range(3):
                box(WALNUT,center+sign*(.564+i*.44),1.275,9.964,.085,2.47,.07,.87)
            for y in (.22,.74,2.19):
                box(WALNUT,center+sign*.997,y,9.925,1.316,.088,.068,1.03)
        if key!="R2":box(wood,center,1.398,9.939,.042,1.31,.044,1.51)
        # 20 cm outer wall with the existing window reveal left clear.
        for sign in (-1,1):
            box(stone,center+sign*1.025,1.24,10.06,1.45,2.54,.12,.94)
        box(stone,center,.395,10.06,.6,.85,.12,.93)
        box(stone,center,2.245,10.06,.6,.56,.12,.93)
        box(wood,center,2.59,8,room['width'],.18,room['depth'],.77)
        x=left-room['door']
        for lo,hi in [(left-room['width'],x-.66),(x+.66,left)]:
            box(stone,(lo+hi)/2,1.25,5.96,hi-lo,2.5,.08,.82)
        box(stone,x,2.32,5.96,1.32,.36,.08,.9)
        box(masonry.GRANITE,x,-.06,5.99,1.32,.1,.49,.95)
        for side,passage in enumerate(room['passages']):
            x=left-room['width']*side+(.09 if not side else -.09)
            if passage in ('T1','T3'):continue
            if passage=='T2':
                mid=shaft['entryZ']
                r=shaft['width']/2
                for a,b in [(6,mid-r),(mid+r,10)]:
                    box(stone,x,1.25,(a+b)/2,.18,2.5,b-a,.91)
                h=shaft['height']
                box(stone,x,(2.5+h)/2,mid,.18,2.5-h,r*2,.91)
            elif passage:
                for s in (-1,1):box(stone,x,1.25,8+s*1.225,.18,2.5,1.55,.91)
                box(stone,x,2.35,8,.18,.3,.90,.91)
            else:box(stone,x,1.25,8,.18,2.5,room['depth'],.91)
        for item in room['furniture']:
            x,z=left-item['x'],9.8-item['y']
            w,d=item['w'],item['d']
            name=item['name']
            if name=='Sessel':continue  # Torzimmer, built with the keeper
            if name=='Regal':
                for sign in (-1,1):box(WALNUT,x,1.27,z+sign*(d/2-.022),w,.81,.044,.86)
                for y in (.89,1.23,1.65):box(WALNUT,x,y,z,w,.045,d,.94)
                for index,offset in enumerate(room['doses']):
                    a=9.8-offset
                    with part("tin"+str(index),(x,1.35,a)):
                        tube(1,(x,1.255,a),(x,1.437,a),.091,.091,[1.32,1.68,1.12][index],24)
                        for y in (1.29,1.385):tube(5,(x,y,a),(x,y+.009,a),.092,.092,2.31,24)
                        for y in (1.267,1.408):tube(iron,(x,y,a),(x,y+.016,a),.093,.093,1.72,18)
                    with part('lid'+str(index),(x,1.437,a)):
                        tube(wood,(x,1.432,a),(x,1.456,a),.097,.097,.87,24)
                        tube(wood,(x,1.456,a),(x,1.457,a),.097,.001,1.15,18)
                        tube(iron,(x,1.457,a),(x,1.49,a),.013,.018,1.81,10)
                for obj in room['items']:
                    assert obj['y'] in room['doses'] and obj['x']==item['x']
                    a,b=left-obj['x'],9.8-obj['y']
                    with part('key',(a,1.273,b)):
                        tube(iron,(a,1.273,b-.03),(a,1.273,b+.067),.007,.007,2,8)
                        box(iron,a+.009,1.273,b+.055,.02,.012,.02,2)
                        for i in range(12):
                            def ring(j):return a+.022*cos(j*tau/12),1.273,b-.049+.022*sin(j*tau/12)
                            tube(iron,ring(i),ring(i+1),.005,.005,2,7)
            elif name.endswith('winde'):
                windlass(box,tube,q,part,x,z,name=='Gatterwinde',item.get('brake'))
            else:
                h={'Stuhl':.46,'Tisch':.76,'Arbeitsplatte':.93}[name]
                for i in range(4):
                    box(wood,x,h-.035,z+(i-1.5)*d/4,w,.07,d/4-.003,1.19+.075*i)
                for edge in (-1,1):
                    box(1,x,h-.093,z+edge*(d/2-.05),w-.044,.077,.05,.97)
                    box(1,x+edge*(w/2-.05),h-.093,z,.05,.077,d-.05,.89)
                    box(wood,x+edge*(w/2-.056),.188,z,.047,.05,d-.069,.77)
                if name=='Tisch':
                    # Woven runner with paired madder-red stripes and short fringe.
                    box(20,x,h+.003,z,.35,.006,d+.01,.62)
                    for side in (-1,1):
                        box(20,x,h-.093,z+side*(d/2+.006),.35,.192,.01,.51)
                        for off in (-.144,-.118,.118,.144):
                            if side<0:box(3,x+off,h+.007,z,.012,.003,d+.02,2.01)
                            box(3,x+off,h-.092,z+side*(d/2+.013),.012,.192,.004,1.77)
                        for j in range(23):
                            a=x+(j-11)*.015
                            tube(5,(a,h-.187,z+side*(d/2+.012)),(a,h-.22-.008*(j%3),z+side*(d/2+.017)),.004,.003,1.92,5)
                for s in (-1,1):
                    for t in (-1,1):
                        # Tenons terminate inside the boards, never on their visible face.
                        leg_height=h-.058
                        box(WALNUT,x+s*(w/2-.056),leg_height/2,z+t*(d/2-.056),.074,leg_height,.074,.91)
                if name=='Stuhl':
                    back=x+(.20 if item['x']<1.6 else -.20)
                    for end in (-1,1):box(WALNUT,back,.712,z+end*(d/2-.035),.062,.568,.064,1.17)
                    for y in (.71,.905):box(1,back,y,z,.055,.118,d,.94)
                    box(WALNUT,back,.99,z,.077,.052,d+.03,1.46)
