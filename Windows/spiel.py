"""Windows host for the Castle of Riddles world. Native framebuffer pixels."""
import ctypes as C
import sys, os, struct, time
from pathlib import Path
from math import sin, cos, atan2, hypot, pi
root=Path(__file__).resolve().parent
os.chdir(root)
cache=Path(os.environ['LOCALAPPDATA'])/'BurgVR'
sys.path[:0]=[str(cache/'pc-libs'),str(cache/'previewlib')]
import glfw as g
import moderngl as gl
import numpy as np
from PIL import Image,ImageFont,ImageDraw
C.windll.user32.SetProcessDPIAware()
test='--test' in sys.argv
if not g.init():raise RuntimeError('GLFW')
g.window_hint(g.SAMPLES,4)
g.window_hint(g.VISIBLE,0)
g.window_hint(g.CONTEXT_VERSION_MAJOR,3)
g.window_hint(g.CONTEXT_VERSION_MINOR,3)
left,top,mw,mh=g.get_monitor_workarea(g.get_primary_monitor())
bar=108
W,H=min(1440,mw-90),min(1008,mh-110)
window=g.create_window(W,H,'Castle of Riddles   ·   Burg Falkenstein   |   Windows · Burg Falkenstein',None,None)
if not window:raise RuntimeError('OpenGL 3.3')
g.set_window_size_limits(window,800,540,g.DONT_CARE,g.DONT_CARE)
g.set_window_pos(window,left+(mw-W)//2,top+(mh-H)//2)
g.make_context_current(window)
g.swap_interval(1)
ctx=gl.create_context()
from verify import verify
stamp=verify()
# A running preview must not lock the next build's adapter.
import shutil
adapter=cache/('questpreview-'+stamp[:16]+'.dll')
if not adapter.exists() or adapter.read_bytes()!=(root/'questpreview.dll').read_bytes():
    shutil.copyfile(root/'questpreview.dll',adapter)
game=C.CDLL(str(adapter))
game.sourceStamp.restype=C.c_char_p
if game.sourceStamp().decode()!=stamp:raise RuntimeError('Quest-Build und Debug-Adapter stimmen nicht überein')
game.tick.argtypes=[C.c_float]*5+[C.c_int,C.c_int,C.c_void_p]
if not game.start():raise RuntimeError('world.bin')
state=np.zeros(508,dtype='f4')
def program(name):
    return ctx.program(vertex_shader=Path('assets/'+name+'.vert').read_text(),
                       fragment_shader=Path('assets/'+name+'.frag').read_text())
p=program('world')
p['coverage'].value=bool(ctx.screen.samples>1)
sky=program('sky')
sv=ctx.vertex_array(sky,[])
def texture(n):
    im=Image.open('assets/'+n).convert('RGBA')
    t=ctx.texture(im.size,4,im.tobytes())
    t.build_mipmaps()
    return t
maps=[texture(str(i)+'.jpg') for i in range(8)]
bumps=[texture(str(i)+'n.jpg') for i in range(5)]
road=maps[3]
road.anisotropy=maps[4].anisotropy=2.0
maps[3]=texture('ashlar.jpg')
bumps[3]=texture('ashlar_n.jpg')
maps.extend([texture('leaves.png'),maps[2],maps[2],maps[2],maps[7],texture('freunde.png'),texture('emma.png')])
maps.extend([maps[4]]*13+[texture('oskar.png')])
maps[20]=maps[7];maps[27]=maps[10]
bg=texture('sky.jpg');forest=texture('forest.png')
shadow=ctx.depth_texture((2048,2048))
shadow.repeat_x=shadow.repeat_y=False
sf=ctx.framebuffer(depth_attachment=shadow)
for i,n in enumerate(['diffuseMap','normalMap','sky','shadowMap','roadMap','forestMap']):p[n].value=i
sky['sky'].value=2
va={}
with open('assets/world.bin','rb') as buf:
    headers=[struct.unpack('<II',buf.read(8)) for i in range(29)]
    assert buf.read(4)==b'COR9'
    buf.seek(20*sum(k for _,k in headers),1)
    raw=np.frombuffer(buf.read(struct.unpack('<I',buf.read(4))[0]),dtype=[('p','<f4',5),('n','<f2',4)])
    sceneBuffer=ctx.buffer(raw.tobytes())
    for i,(count,_) in enumerate(headers):
        if count:va[i]=ctx.vertex_array(p,[(sceneBuffer,'3f 2f 3f2 1f2','position','uv','normal','shade')],ctx.buffer(buf.read(count*4)))
Upload=C.CFUNCTYPE(None,C.c_size_t,C.c_size_t,C.c_void_p)
@Upload
def upload(offset,size,data):
    sceneBuffer.write(C.string_at(data,size),offset=offset)
game.animateRooms.argtypes=[C.c_void_p,Upload]
game.animateRooms.restype=None
game.handCurl.argtypes=[C.c_int,C.c_float]
game.handCurl.restype=C.c_float
game.animateRooms(state.ctypes.data,upload)
def transform(pos,yaw=0,tilt=0,flat=False):
    a,b=sin(tilt/2),cos(tilt/2)
    c,d=sin(yaw/2),cos(yaw/2)
    x,y,z,w=a,0,0,b
    if flat:x,y,z,w=[i*.70710678 for i in (a,-a,b,b)]
    p['origin'].value=tuple(pos)
    p['orientation'].value=(d*x+c*z,d*y+c*w,d*z-c*x,d*w-c*y)
def draw(bake):
    p['bake'].value=bake
    p['time'].value=state[13]
    p['bridgeAngle'].value=(1-state[5])*pi/2
    p['feet'].value=tuple(state[16:20])
    p['miniature'].value=bool(state[10])
    tool=state[30:33]
    dx,dy,dz=state[33:36]-tool
    direction=atan2(dx,dz);slope=atan2(-dy,hypot(dx,dz))
    for i in [13,14,28,26,27,16,21,22,17,18,19,3,0,1,4,10,6,5,20,7,9,2,12,23,24,11,8]:
        if i not in va:continue  # Empty Quest material batch
        if bake and (i in (9,11,12) or i>=13 and i!=20):continue
        if i in (13,14,28):
            who=2 if i==28 else i-13
            if who==state[7]:continue
            base=36 if state[20]==who else 264
            p['joints'].write(state[base:base+224].tobytes())
            p['expression'].value=(state[base+224],0)
            p['curl'].value=state[base+225]
            p['gait'].value=tuple(state[base+226:base+228])
        if i in (26,27):transform((0,state[6],0))
        if i in (17,18):transform((0,0,12.6),0,-(1-state[5])*pi/2)
        if i in (21,22):
            if state[10]:
                if state[11]<0:continue
                k=24+3*int(state[11])
                transform(state[k:k+3]+(0,.105,0),state[3],state[4])
            else:transform(tool,direction,slope,state[8]==0)
        p['mat'].value=i
        maps[i].use(0)
        (maps[7] if i in (2,7) else bumps[i if i<5 else 4 if i==17 else 3 if i in (13,14,28) else 2]).use(1)
        if i==16:
            for j in (0,1):
                k=24+j*3
                held=state[9]==j and state[8]==1 and state[12] and not state[10]
                if held:transform(state[33:36],direction,slope)
                else:transform(state[k:k+3],state[3],state[4])
                p['handedness'].value=(1 if j else -1)*(.91 if state[7]==1 else 1)
                p['curl'].value=2 if held else game.handCurl(j,float((buttons>>j)&1))
                va[i].render()
        elif i in (8,11) and not bake:
            ctx.enable_direct(0x809E)  # GL_SAMPLE_ALPHA_TO_COVERAGE
            va[i].render()
            ctx.disable_direct(0x809E)
        else:va[i].render()
ctx.enable(gl.DEPTH_TEST)
sf.use();sf.clear();draw(True)
ctx.screen.use()
for t,i in [(shadow,3),(bg,2),(road,4),(forest,5)]:t.use(i)
# One separate interface strip below the game viewport. No scene blit or scaling.
ui=ctx.program(vertex_shader="""#version 330
out vec2 uv;
void main(){
 vec2 a=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);
 uv=vec2(a.x,1.-a.y); gl_Position=vec4(2.*a-1.,0.,1.);
}""",fragment_shader="""#version 330
in vec2 uv; uniform sampler2D strip; out vec4 color;
void main(){color=texture(strip,uv);}""")
ui['strip'].value=6
uv=ctx.vertex_array(ui,[])
font=lambda n,b=False:ImageFont.truetype('segoeuib.ttf' if b else 'segoeui.ttf',n)
fonts=[font(16,True),font(15),font(13),font(13,True)]
last=None;strip=None
right=False;notice='';until=0
captions=Path('assets/entry.dat').read_text(encoding='utf8').splitlines()
audioGroup=-1
groupNames=['Gesamt','Umgebung','Bewohner und Ereignisse','Sprache','Rätsel','Musik']
def controls(w):
    global strip,last
    role=['Finn','Emma','Oskar'][int(state[7])]
    info=['','Pflücker im Inventar' if state[10] else 'Pflücker '+('rechts' if state[9] else 'links'),
          'Eingehakt','Brücke senkt sich',''][int(state[8])]
    if state[8]==2 and state[14]:info='Zug '+str(round(state[15]*100))+' %'
    if .75<=state[22]<5.75:info='Finn   „Kommt, lasst uns Lina retten.“'
    focus=int(state[498])
    if focus>=60:info='F   Untersuchen / benutzen'
    elif focus in (1,2,8,11,14):info='F   Tür öffnen'
    elif 3<=focus<=5:info='Dose offen' if int(state[494])&(1<<(focus-3)) else 'F   Dose öffnen'
    elif focus in (9,10):info='F   Schublade '+('schließen' if state[502+focus-9]>.5 else 'öffnen')
    elif focus in (12,13):info=['F   Teig kneten','F   Laib formen','F   Brot einschießen','Brot backt','F   Brot herausholen','Brot auf der Schaufel','F   Neuer Teig'][int(state[505])]
    elif focus in (21,22):info='Treppe'
    elif focus==36:info='F   Uhrengehäuse öffnen'
    elif focus==37:info='F   Schlagwerk aufziehen'
    elif focus==38:info='Schlagwerk bereit'
    elif 39<=focus<=49:info=f'Schlag {focus-38} von 12'
    elif focus==50:info='Geisterstunde'
    elif focus==52:info='Gewicht steigt'
    elif focus==51:info='Aufziehschlüssel fehlt'
    elif focus in (34,35):info='F   Schiebetür zum Steg öffnen'
    elif 30<=focus<=33:info=['F   Bodenluke','F   Aufsteigen','F   Codeschloss','F   Laborschloss'][focus-30]
    elif focus in (53,54,55):info=['F   Durchreichen','F   Pferd / Riegel','F   Eimer'][focus-53]
    elif focus>=15:info='Wäsche' if focus==24 else 'Turmtür'
    elif focus>=6:info=('Fallgatter' if focus==6 else 'Zugbrücke')+'   ·   '+('frei' if state[499] else 'gesperrt')+'   '+str(round(state[496 if focus==6 else 497]*100))+' %'
    elif state[495]:info='Schlüssel für R2'
    subtitleID=game.visibleCaption()
    if subtitleID>=0:info=captions[subtitleID]
    if time.monotonic()<until:info=notice
    key=(w,right,role,info,focus,state[1]>2.8)
    if last!=key:
        last=key
        im=Image.new('RGB',(w,bar),'#131c20')
        d=ImageDraw.Draw(im)
        gold='#f5cb83'; pale='#e6eceb'
        d.line((0,0,w,0),fill='#b3925b',width=2)
        d.rounded_rectangle((14,10,218,37),6,fill='#304745')
        d.text((25,23),'F1    '+('Rechter Stick · Blick' if right else 'Linker Stick · Gehen'),anchor='lm',font=fonts[0],fill=gold)
        d.text((235,23),'Maus ziehen   ·   '+role,anchor='lm',font=fonts[0],fill=pale)
        d.text((w-18,23),info,anchor='rm',font=fonts[1],fill=gold)
        rows=[['WASD   Gehen','Pfeile   Blick','Q / E   Greifen L / R','X / B   Inventar','Y   Figur','C   Kriechen'],
              ['R / T   Hand ↑ / ↓','Leertaste   Ziehen','1–8   Einstieg','F5   Speichern','F9   Laden','Esc   Ende']]
        if w>1060:
            rows[0][0]='WASD   Gehen   ·   Shift+F1 Ton'
            rows[0].insert(3,'Strg+1/2   Pflücker')
            rows[1][2]='1   Start    2   Baum    6   Tor    8   Hof'
        if state[500]:
            rows[1]=['F   Benutzen','J / K   Heben / Senken','9   Winden','F5 / F9   Speichern / Laden','Esc   Ende']
            if state[498] in (6,7):rows[1][0]='F   Hebel'
        elif w>1060:rows[1][2]+='    9   Winden'
        if 36<=focus<=52:
            rows[1]=['F   Öffnen / Aufziehen','J / K   Minuten + / −','Shift + J / K   Stunden + / −','F5 / F9   Speichern / Laden']
        elif state[1]>5.6:
            rows[1]=['F   Benutzen','H   Ballsaal','N   Rittersaal','L   Kapelle','M   Schatzkammer','I   Alchemie','F5 / F9','Esc   Ende']
        elif state[1]>2.8:
            rows[1]=['F7   Schlafzimmer','F8   Ankleide','F10   Lesestube','F11   Bibliothek','F12   Kaminzimmer','P   Arbeitszimmer','U   Prunkwaffen','G   Gästezimmer','H   Ballsaal','N   Rittersaal','L   Kapelle','F5 / F9','Esc   Ende']
        elif state[0]>3 and .2<abs(state[2])<5.4 and state[0]<10:
            rows[1]=['F6   Stall','O   Schmiede','8   Innenhof','F5 / F9   Speichern / Laden','Esc   Ende']
        elif state[2]<-5.45 and state[0]>0 and (state[504] or state[507]):
            rows[1]=['F   Tür','F4   Waffenkammer','F3   Bäckerei','8   Hof','F5 / F9   Speichern / Laden','Esc   Ende']
        elif (state[504] or state[507]) and state[2]<-5.45 and state[0]<=0:
            action=['Knettisch · Kneten','Knettisch · Formen','Ofen · Einschießen','Backzeit '+str(int(8-state[506])+1)+' s','Ofen · Herausholen','Herausholen','Knettisch · Neuer Teig'][int(state[505])]
            rows[1]=[('' if state[505] in (3,5) else 'F   ')+action,'F3   Bäckerei','8   Innenhof','F5 / F9   Speichern / Laden','Esc   Ende']
        elif state[501] and state[0]<-5.45:
            rows[1]=['F2   Vorräte' if state[2]<0 else 'F   Schublade','0   Küche','8   Innenhof','F5 / F9   Speichern / Laden','Esc   Ende']
        elif w>1060:rows[1].insert(2,'0   Küche    F3   Bäckerei    F4   Waffen')
        elif state[501]:rows[1][1:3]=['0   Küche','8   Hof']
        if state[1]<0 or state[498]==30:
            rows[1]=['F   Tür / Luke','Shift + 6   Zugang','Shift + 5   Labor','Shift + 7 / 8   OP / Kontrolle','Shift + 4   Luke']
        if state[498] in (34,35):rows[1][0]='F   Stegtür öffnen'
        if state[498]==21:rows[1][0]='WASD   Stufen folgen'
        if state[498]==24:rows[1][0]='F   Wäsche umräumen'
        if state[498] in (23,25,26,27,28,29) or 15<=state[498]<=20:rows[1][0]='F   Turmtür öffnen'
        for j,row in enumerate(rows):
            face=fonts[1 if w>1030 else 2]
            gap=(w-36-sum(face.getlength(x) for x in row))/(len(row)-1)
            x=18
            for label in row:
                d.text((x,55+j*31),label,font=face,anchor='lm',fill=pale if not j else '#b6cccb')
                x+=face.getlength(label)+gap
        if strip:strip.release()
        strip=ctx.texture(im.size,3,im.tobytes(),alignment=1)
    ctx.disable(gl.DEPTH_TEST)
    ctx.viewport=(0,0,w,bar)
    strip.use(6);uv.render(vertices=3)
    ctx.enable(gl.DEPTH_TEST)
def render():
    w,h=g.get_framebuffer_size(window)
    if not w or h<=bar:return
    h-=bar
    ctx.viewport=(0,bar,w,h)
    ctx.screen.clear()
    yaw,pitch=state[3:5]
    z=np.array([sin(yaw)*cos(pitch),-sin(pitch),cos(yaw)*cos(pitch)])
    x=np.array([cos(yaw),0,-sin(yaw)])
    for pr in (p,sky):
        pr['view'].write(np.array([x,np.cross(z,x),z],dtype='f4').T.tobytes())
        pr['projection'].value=(1.34*h/w,1.34,0,0)
    p['eye'].value=tuple(state[:3])
    ctx.depth_func='<=';sv.render(vertices=3);ctx.depth_func='<'
    game.animateRooms(state.ctypes.data,upload)
    draw(False)
    controls(w)
def shot(name):
    render()
    w,h=g.get_framebuffer_size(window)
    pixels=C.create_string_buffer(w*h*4)
    C.windll.opengl32.glReadPixels(0,0,w,h,0x1908,0x1401,pixels)
    im=Image.frombytes('RGBA',(w,h),pixels.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB')
    im.save(name+'.png')
buttons=0;drag=None;slot=31 if '--keller' in sys.argv else 30 if '--schmiede' in sys.argv else 29 if '--alchemie' in sys.argv else 28 if '--schatzkammer' in sys.argv else 27 if '--kapelle' in sys.argv else 26 if '--rittersaal' in sys.argv else 25 if '--ballsaal' in sys.argv else 24 if '--gaestezimmer' in sys.argv else 23 if '--prunkwaffen' in sys.argv else 22 if '--arbeitszimmer' in sys.argv else 21 if '--kaminzimmer' in sys.argv else 20 if '--bibliothek' in sys.argv else 19 if '--lesestube' in sys.argv else 18 if '--ankleide' in sys.argv else 17 if "--schlafzimmer" in sys.argv else 16 if "--stall" in sys.argv else 15 if "--waffen" in sys.argv else 14 if "--baeckerei" in sys.argv else 13 if "--vorrat" in sys.argv else 12 if '--kueche' in sys.argv else 11 if '--winden' in sys.argv else 8
def mouse(win,btn,action,mods):
    global drag
    if btn==g.MOUSE_BUTTON_LEFT:
        x,y=g.get_cursor_pos(win)
        drag=(x,y) if action==g.PRESS and y<g.get_window_size(win)[1]-bar else None
def key(win,k,scan,action,mods):
    global right,slot,drag,audioGroup,notice,until
    if action==g.PRESS and (k==g.KEY_F1 and mods&g.MOD_SHIFT or audioGroup>=0):
        if k in (g.KEY_ESCAPE,g.KEY_ENTER) or (k==g.KEY_F1 and audioGroup>=0):
            audioGroup=-1;until=0;return
        if audioGroup<0:audioGroup=0
        elif k in (g.KEY_LEFT,g.KEY_RIGHT):audioGroup=(audioGroup+(1 if k==g.KEY_RIGHT else -1))%6
        value=game.soundLevel(audioGroup,int(k==g.KEY_UP)-int(k==g.KEY_DOWN))
        notice=f'← →  {groupNames[audioGroup]}   ↑ ↓  {value} %    Enter   Ende' if value>=0 else 'Tonpegel nicht gespeichert'
        until=float('inf')
        return
    if action!=g.PRESS:return
    if k==g.KEY_ESCAPE:g.set_window_should_close(win,True)
    if mods&g.MOD_CONTROL and k in (g.KEY_1,g.KEY_2):
        slot=53+k-g.KEY_1
        return
    if mods&g.MOD_ALT and k in (g.KEY_F5,g.KEY_F9):
        slot=(57 if mods&g.MOD_SHIFT else 55)+int(k==g.KEY_F9)
        return
    if k==g.KEY_F1 and not mods&g.MOD_CONTROL:right=not right;drag=None
    if g.KEY_1<=k<=g.KEY_8:slot=k-g.KEY_0
    if k==g.KEY_0:slot=12
    if mods&g.MOD_CONTROL and g.KEY_F1<=k<=g.KEY_F12:
        slot=41+k-g.KEY_F1
        return
    if mods&g.MOD_SHIFT and k in (g.KEY_F6,g.KEY_F7,g.KEY_F8):
        slot=38+k-g.KEY_F6
        return
    if mods&g.MOD_SHIFT and k in (g.KEY_1,g.KEY_3):slot=36 if k==g.KEY_1 else 37;return
    if k in (g.KEY_6,g.KEY_5,g.KEY_7,g.KEY_8,g.KEY_4) and mods&g.MOD_SHIFT:
        slot={g.KEY_6:31,g.KEY_5:32,g.KEY_7:33,g.KEY_8:34,g.KEY_4:35}[k]
        return
    if k==g.KEY_O:slot=30
    if k==g.KEY_I:slot=29
    if k==g.KEY_M:slot=28
    if k==g.KEY_L:slot=27
    if k==g.KEY_N:slot=26
    if k==g.KEY_H:slot=25
    if k==g.KEY_G:slot=24
    if k==g.KEY_U:slot=23
    if k==g.KEY_P:slot=22
    if k==g.KEY_F12:slot=21
    if k==g.KEY_F11:slot=20
    if k==g.KEY_F10:slot=19
    if k==g.KEY_F8:slot=18
    if k==g.KEY_F7:slot=17
    if k==g.KEY_F6:slot=16
    if k==g.KEY_F4:slot=15
    if k==g.KEY_F3:slot=14
    if k==g.KEY_F2:slot=13
    if k==g.KEY_9:slot=11
    if k==g.KEY_F5:slot=9
    if k==g.KEY_F9:slot=10
g.set_key_callback(window,key)
g.set_mouse_button_callback(window,mouse)
g.set_input_mode(window,g.STICKY_KEYS,True)
def frame(dt):
    global buttons,slot,notice,until,drag
    if audioGroup>=0:return
    down=lambda k:int(g.get_key(window,k)==g.PRESS)
    if not g.get_window_attrib(window,g.FOCUSED):drag=None
    a=down(g.KEY_D)-down(g.KEY_A);b=down(g.KEY_W)-down(g.KEY_S)
    h=down(g.KEY_LEFT)-down(g.KEY_RIGHT);v=down(g.KEY_UP)-down(g.KEY_DOWN)
    if drag:
        x,y=g.get_cursor_pos(window)
        u,t=(x-drag[0])/100,(drag[1]-y)/100
        k=max(1,hypot(u,t))
        if right:h-=u/k;v+=t/k
        else:a+=u/k;b+=t/k
    buttons=sum(down(k)<<j for j,k in enumerate([g.KEY_Q,g.KEY_E,g.KEY_Y,g.KEY_C,g.KEY_X,g.KEY_B,g.KEY_SPACE,g.KEY_R,g.KEY_T,g.KEY_V,g.KEY_F,g.KEY_J,g.KEY_K]))
    if down(g.KEY_LEFT_SHIFT) or down(g.KEY_RIGHT_SHIFT):
        buttons=(buttons&~6144)|((buttons&6144)<<2) if 36<=state[498]<=52 else buttons
    event=game.tick(dt,a,b,h*dt*1.85,v*dt*1.4,buttons,slot,state.ctypes.data)
    if event:
        notice={-1:'Prüfpunkt nicht verfügbar',3:'Abgeschlossen',4:'Schlüssel für R2 genommen',5:'Leere Dose',6:'Weg blockiert',7:'Torwärter   „Finger weg von meinen Dosen!“'}.get(event) or ['','Spielbeginn','Apfelbaum','Ufer · Inventar','Ufer · rechte Hand','Gemeinsam ziehen','Brücke unten','Fallgatter','Innenhof','Prüfpunkt gespeichert','Prüfpunkt geladen','Zugbrückenraum','Burgküche','Speisekammer','Bäckerei','Waffenkammer','Stall','Schlafzimmer R1-1','Ankleidezimmer R2-1','Lesestube R3-1','Bibliothek R4-1','Kaminzimmer R5-1','Arbeitszimmer R6-1','Prunkwaffen R7-1','Gästezimmer R8-1','Ballsaal R1-2 / R2-2','Rittersaal R3-2 / R4-2','Burgkapelle R5-2 / R6-2','Schatzkammer R7-2','Alchemistenkammer R8-2','Schmiede R8','Zugangsraum','Elektroniklabor','OP','Computerkontrollraum','Bodenluke R6','Ufersteine','Apfeldieb','Kontrollgang','Brutus','Brotprüfung','Speiseaufzug','21. Gast','Weiße Fahne','Tanz','Hörrohr','Siegel','Wasserprobe'][slot]
        until=time.monotonic()+1.8
    slot=0
frame(0)
if test:
    print(ctx.info['GL_RENDERER'],g.get_framebuffer_size(window))
    shot('Innenhof')
    state[24:30]=0
    for label,view in [('Lastenrolle',[1.52,1.53,-2.62,.59,.302]),('Stallhof',[2.39,1.59,-2.96,-1.69,-.38]),('Laterne',[-1.35,1.66,3.91,2.67,.26]),('Hofpflaster',[2.25,1.53,-1.57,-1.05,-.76])]:
        state[:5]=view;shot(label)
    state[:5]=[-1.2,1.53,-2.81,.59,.19]
    shot('Sandstein')
    slot=30;frame(0);shot('Schmiede')
    state[24:30]=0;until=0
    for label,view in [('Schmiedehof',[6.97,1.55,3.54,1.42,-.084]),('Esse',[7.04,1.44,2.88,-1.54,-.208]),('Amboss',[6.77,1.34,1.93,-2.14,-.348]),('Schmiedewerkzeug',[7.22,1.34,1.63,.02,-.023]),('Hofseite',[1.91,1.62,.12,-1.58,-.06]),('Blasebalg',[7.99,1.31,1.78,-1.12,-.35])]:
        state[:5]=view;shot(label)
    slot=29;frame(0);shot('Alchemistenkammer')
    state[24:30]=0;until=0
    for label,view in [('Laborfeuer',[7.46,6.77,2.78,-pi/2,-.065]),('Arbeitsbank',[8.21,6.95,2.91,1.46,-.297]),('Reagenzglaeser',[7.54,6.79,2.48,1.47,-.372]),('Erlenmeyerkolben',[7.57,6.85,3.31,1.37,-.421]),('Pulverregal',[8.91,6.78,1.68,-.08,-.071]),('Apothekerflaschen',[9.02,6.8,3.96,pi,-.108]),('Laborzugang',[8,7.05,.55,pi,-.15])]:
        state[:5]=view;shot(label)
    slot=28;frame(0);shot('Schatzkammer')
    state[24:30]=0;until=0
    for label,view in [('Goldtruhe',[8.42,6.83,-1.34,-1.65,-.66]),('Kronenvitrine',[8.12,6.99,-1.61,.10,-.228]),('Krone',[8,6.83,-2.16,0,-.196]),('Pokale',[8.62,6.77,-2.8,-pi/2,-.08]),('Goldbecher',[8.98,7,-3.47,.74,-.16]),('Schatzgang',[7.18,7.06,-4.49,-2.76,-.22])]:
        state[:5]=view;shot(label)
    slot=27;frame(0);shot('Burgkapelle')
    state[24:30]=0;until=0
    for label,view in [('Kapellenaltar',[2.33,7.05,-7.72,-1.45,-.08]),('Kanzel',[1.92,7.05,-7.93,-.69,-.249]),('Orgel',[-3.49,7.01,-8.09,.98,-.127]),('Orgelmanual',[-3.84,6.93,-9.03,pi/2,-.51]),('Kirchenbaenke',[2.82,7.12,-7.32,1.32,-.21]),('Predigt',[2.96,7.18,-8.96,1.9,-.26])]:
        state[:5]=view;shot(label)
    slot=26;frame(0);shot('Rittersaal')
    state[24:30]=0;until=0
    for label,view in [('Ritterkamin',[-9.31,7.04,3.03,-2.49,-.13]),('Ritterhelm',[-6.84,7.13,0,pi/2,-.08]),('Kreuzschwerter',[-8,7.24,3.93,pi,.322]),('Rittertafel',[-9.26,7.14,-4.76,-2.84,-.16]),('Gedeck',[-6.74,7.03,-1.27,1.44,-.62]),('Ritterbilder',[-6.69,7.19,1.92,1.90,-.09])]:
        state[:5]=view;shot(label)
    slot=25;frame(0);shot('Ballsaal')
    state[24:30]=0;until=0
    for label,view in [('Saalfeuer',[1.74,7.03,6.85,-2.62,-.14]),('Saalfenster',[-.7,7.11,8.86,.48,-.07]),('Saalkrone',[-2,7.04,8,-pi/2,.447]),('Marmor',[2,7.15,8,pi/2,-.63]),('Ahnengalerie',[-3.14,7.12,8,pi/2,-.04])]:
        state[:5]=view;shot(label)
    slot=24;frame(0);shot('Gaestezimmer')
    state[24:30]=0;until=0
    for label,view in [('Gaestebett',[7.01,4.27,1.08,-2.27,-.32]),('Gaestewaschtisch',[8.15,4.09,1.26,-pi/2,-.43]),('Wasserkrug',[8.76,4.392,1.31,-pi/2,-.951]),('Waescheschrank',[8.61,4.05,3.98,-2.65,-.364]),('Gasttuer',[7.43,4.15,3.37,-2.85,-.16])]:
        state[:5]=view;shot(label)
    slot=24;frame(0)
    def guest_step(turn=0,forward=0,button=0):
        game.tick(.02,0,forward,turn,0,button,0,state.ctypes.data)
    guest_step(-state[3])
    for _ in range(50):guest_step(forward=1)
    guest_step(-pi/2)
    for _ in range(48):guest_step(forward=1)
    assert state[498]==24
    guest_step(button=1024)
    state[24:30]=0
    state[:5]=[8.01,3.55,1.14,-pi/2,-.229]
    shot('Gaestewaesche')
    slot=23;frame(0);shot('Prunkwaffen')
    state[24:30]=0;until=0
    for label,view in [('Prunkruestungen',[6.5,4.09,-2.8,-pi/2,-.08]),('Rubinschwert',[8.26,4.32,-2.8,-pi/2,-.626]),('Smaragdschwert',[7.73,4.32,-2.8,pi/2,-.626]),('Rubine',[8.58,4.24,-3.35,-pi/2,-.77]),('Smaragde',[7.42,4.24,-2.25,pi/2,-.77]),('Koenige',[8,4.23,-3.22,0,-.013]),('Kronleuchter',[8.15,4.17,-.55,.09,.289]),('Schlacht',[8.45,4.39,-2.8,-pi/2,.055]),('Helm',[8.08,4.34,-4.43,-pi/2,.043])]:
        state[:5]=view;shot(label)
    slot=22;frame(0);shot('Arbeitszimmer')
    state[24:30]=0;until=0
    for label,view in [('Sekretaer',[1.61,4.16,-7.95,-.81,-.32]),('Anrichte',[3.65,4.12,-8.04,-pi/2,-.33]),('Whisky',[4.19,4.12,-8.04,-pi/2,-.474]),('Ledersessel',[3.82,4.06,-8.56,2.14,-.38]),('Brief',[2.42,4.11,-8.17,-.16,-.63])]:
        state[:5]=view;shot(label)
    slot=21;frame(0);shot('Kaminzimmer')
    state[24:30]=0;until=0
    for label,view in [('Sitzecke',[-2.8,4.13,-8.54,pi,-.375]),('Wandteppich',[-2.29,4.18,-8.15,1.32,-.07]),('Kaminfeuer',[-2.45,3.8,-7.51,.21,-.135]),('Samtsessel',[-3.14,3.96,-8.46,-2.26,-.21]),('Wollteppich',[-2.8,4.39,-6.59,0,-.952])]:
        state[:5]=view;shot(label)
    slot=20;frame(0);shot('Bibliothek')
    state[24:30]=0;until=0
    for label,view in [('Buecher',[-8.36,4.14,-2.62,1.62,-.13]),('BibliothekHof',[-8.91,4.23,-3.67,-1.92,-.22]),('BibliothekGang',[-7.85,4.19,-3.24,2.89,-.21]),('BibliothekTurm',[-8,4.25,-2.02,0,-.17])]:
        state[:5]=view;shot(label)
    slot=19;frame(0);shot('Lesestube')
    state[24:30]=0;until=0
    for label,view in [('Leseplatz',[-7.45,3.98,2.63,2.21,-.25]),('Zigarren',[-8,4.07,2.73,1.75,-.65]),('Spirituosen',[-8.23,3.92,1.8,1.57,-.19]),('Segelboot',[-8.02,4.16,2.88,-1.57,.14]),('Stillleben',[-7.96,4.29,3.5,pi,.06]),('Sitzblick',[-8.88,3.94,3.95,-1.18,.03])]:
        state[:5]=view;shot(label)
    slot=18;frame(0);shot('Ankleidezimmer')
    state[24:30]=0;until=0
    for label,view in [('Kleider',[-2.63,4.14,7.19,pi,-.105]),('Anzuege',[-2.65,4.18,8.85,0,-.139]),('Samthocker',[-2.04,4.12,8,pi/2,-.25])]:
        state[:5]=view;shot(label)
    slot=17;frame(0);shot('Schlafzimmer')
    state[24:30]=0;until=0
    state[:5]=[1.08,4.24,7.97,-.8,-.25]
    shot('Frisierkommode')
    state[:5]=[1.25,4.21,7.93,3.54,-.47]
    shot('Waschplatz')
    state[:5]=[2.8,4.29,6.99,pi,-.164]
    shot('Himmelbett')
    state[:5]=[3.99,4.23,8,-pi/2,-.19]
    shot('Turmtuer')
    slot=17;frame(0)
    game.tick(0,0,0,pi-state[3],0,0,0,state.ctypes.data)
    for _ in range(40):game.tick(.02,0,1,0,0,0,0,state.ctypes.data)
    game.tick(.02,0,0,-pi/2-state[3],0,1024,0,state.ctypes.data)
    assert state[498]==18
    for _ in range(38):frame(.02)
    state[:5]=[3.99,4.23,8,-pi/2,-.19]
    shot('TurmOffen')
    state[:5]=[5.88,4.27,8,-pi/2,-.13]
    shot('Wendeltreppe')
    slot=16;frame(0);shot('Stall')
    state[24:30]=0;until=0
    state[:5]=[5.14,1.54,-4.08,-pi/2,-.18]
    shot('Pferde')
    state[:5]=[6.28,1.53,-2.22,-2.26,-.38]
    shot('Heuballen')
    slot=15;frame(0);shot('Waffenkammer')
    state[24:30]=0;until=0
    for side,label in [(1,'Schwerter'),(-1,'AexteDolche')]:
        state[:5]=[2.8,1.42,-8,side*pi/2,-.26]
        shot(label)
    slot=14;frame(0);shot('Baeckerei')
    state[24:30]=0;until=0
    state[:5]=[-3.77,1.37,-7.19,2.14,-.27]
    shot('Backwaren')
    state[:5]=[-3.14,1.49,-8.04,-2.32,-.53]
    shot('Knettisch')
    state[:5]=[-3.55,1.52,-7.41,-.49,-.38]
    state[505:507]=[5,6.65]
    shot('Brotschaufel')
    state[505:507]=0
    slot=13;frame(0);shot('SpeisekammerInnen')
    state[24:30]=0;until=0
    state[:5]=[-8,1.53,-1.34,.04,-.24]
    shot('Vorratsregale')
    state[:5]=[-8.37,1.54,-1.58,.99,.283]
    shot('Wandkerze')
    slot=12;frame(0);shot('Burgkueche')
    state[24:30]=0;until=0
    state[:5]=[-7.78,1.47,3.93,1.03,-.39]
    shot('Kessel')
    state[:5]=[-6.43,1.48,2.48,1.58,-.29]
    shot('Kuechentisch')
    state[502:504]=1
    state[:5]=[-6.83,1.47,2.36,pi/2,-.92]
    shot('Schubladen')
    state[502:504]=0
    state[:5]=[-6.73,1.47,1.01,2.31,-.13]
    shot('Regale')
    state[:5]=[-6.72,1.46,3.5,2.26,-.82]
    shot('Kuechenboden')
    slot=11;frame(0);shot('Winden')
    slot=8;frame(0)
    for name,pov in [('Speisekammer',[-1.95,1.47,-2.91,1.57,0]),('Torzimmer',[2.93,1.47,6.52,-2.91,-.33]),('Winde',[-4.5,1.47,6.69,-2.32,-.21]),('Torweg',[0,1.47,8.94,0,0]),('Kurbel',[1.87,1.5,1.01,.92,-.13]),
                     ('Seite',[2.7,1.47,2.4,.84,0]),('Portal',[2.1,1.47,1.5,2.68,.04])]:
        state[:5]=pov
        for hand in (0,1):
            x=.19 if hand else -.19
            state[24+hand*3:27+hand*3]=[pov[0]+x*cos(pov[3])-.41*sin(pov[3]),pov[1]-.29,pov[2]-x*sin(pov[3])-.41*cos(pov[3])]
        shot(name)
    slot=1;frame(0);shot('Start')
    key(window,g.KEY_F1,0,g.PRESS,0)
    assert right
    slot=2;frame(0)
    assert game.tick(.016,0,0,0,.4,2,0,state.ctypes.data)==0
    assert state[8]==1 and state[12] and not state[23]
    shot('Pfluecker')
    game.tick(.016,0,0,0,0,4,0,state.ctypes.data)
    assert state[7]==0 and state[10]
    slot=5;frame(0)
    for _ in range(310):game.tick(.02,0,0,0,0,66,0,state.ctypes.data)
    assert state[8]==4
    slot=7;frame(0)
    for _ in range(140):game.tick(.02,0,0,0,0,0,0,state.ctypes.data)
    assert state[6]>.97
    for _ in range(350):game.tick(.02,0,1,0,0,8,0,state.ctypes.data)
    assert state[2]<9.35
    game.tick(.02,0,0,0,0,0,0,state.ctypes.data)
    game.tick(.02,0,0,0,0,8,0,state.ctypes.data)
    for _ in range(300):game.tick(.02,0,1,0,0,0,0,state.ctypes.data)
    assert 1.01<state[2]<1.05
    print('Input, handoff, bridge, gate, courtyard and well collision passed.')
    assert ctx.error=='GL_NO_ERROR'
else:
    # Only the output device is local. PCM and the mixer come from Quest.
    stream=None
    try:
        import sounddevice as sd
        game.mixSound.argtypes=[C.c_void_p,C.c_int]
        def output(data,frames,clock,status):
            game.mixSound(C.addressof(C.c_char.from_buffer(data)),frames)
        if not game.startSound(C.c_uint(time.time_ns())):raise RuntimeError('Quest-Audiodaten fehlen')
        game.loadLevels()
        stream=sd.RawOutputStream(samplerate=48000,channels=2,dtype='int16',callback=output)
        stream.start()
    except Exception as error:
        print('Audioausgabe nicht verfügbar',error)
    render();g.swap_buffers(window);g.show_window(window)
    prev=time.monotonic()
    while not g.window_should_close(window):
        g.poll_events()
        now=time.monotonic()
        if not g.get_window_attrib(window,g.FOCUSED):
            game.soundFocus(0)
            g.wait_events_timeout(.12);prev=time.monotonic();continue
        frame(min(.04,now-prev));prev=now
        game.soundFocus(1)
        render();g.swap_buffers(window)
    if stream is not None:stream.close()
g.terminate()
