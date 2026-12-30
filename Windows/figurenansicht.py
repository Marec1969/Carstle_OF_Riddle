"""Orbit inspection of indexed triangles in the installed Quest preview."""
import base64,io,json,re
from pathlib import Path
import sys
import os
os.chdir(Path(__file__).resolve().parent)
exec(Path('spiel.py').read_text(encoding='utf-8-sig').split('frame(0)\nif test:')[0])
frame(0)
folder=root.parent/'Quest'/'Figuren'
views=[
    ('Torwaerter',pi,1.15,.212,1.4,1.36),
    ('Adelheid',pi+.48,1.60,.109,2.1,1.81),
    ('Konrad',pi,1.224,-.104,1.55,1.09),
    ('Mortimer',-2.31,1.613,-.029,1.97,1.66),
    ('Theobald',-pi/2,1.677,.09,2.1,1.89),
    ('Alien',pi,1.43,-.17,1.91,1.65),
    ('Lina',0,1.43,.018,1.78,1.48),
]
i=int(sys.argv[1])
name,heading,head,depth,height,distance=views[i]
with open('assets/world.bin','rb') as f:
    f.seek(29*8+4+20*sum(k for _,k in headers)+4+raw.nbytes+4*sum(k for k,_ in headers[:3]))
    idx=np.frombuffer(f.read(4*headers[3][0]),'<u4').reshape(-1,3)
region=raw['p'][idx[:,0],3:5]*[4096,2048]-[2048+672*(i%3),1024*(i//3)]
lina=np.zeros(len(idx),bool)
for first,n in re.findall(r'\{"live\w+6",(\d+),(\d+),',(root.parent/'Quest/room_ranges.inc').read_text()):
    lina|=(idx[:,0]>=int(first))&(idx[:,0]<int(first)+int(n))
idx=idx[lina if i==6 else ~lina & np.all((region>=0)&(region<[672,1024]),axis=1)]
verts=raw['p'][idx.ravel(),:3]
lo,hi=verts.min(0),verts.max(0)
print(name,len(idx),lo,hi)
center=(lo+hi)/2
mesh=ctx.vertex_array(p,[(sceneBuffer,'3f 2f 3f2 1f2','position','uv','normal','shade')],ctx.buffer(idx.tobytes()))
def capture(w,h):
    pixels=C.create_string_buffer(w*h*4)
    C.windll.opengl32.glReadPixels(0,0,w,h,0x1908,0x1401,pixels)
    return Image.frombytes('RGBA',(w,h),pixels.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB')
def view(angle,pitch,close=False,room=False):
    yaw=heading+angle*pi/180
    z=np.array([sin(yaw)*cos(pitch),-sin(pitch),cos(yaw)*cos(pitch)])
    x=np.array([cos(yaw),0,-sin(yaw)])
    aim=center.copy()
    if close:
        aim[1]=lo[1]+head
        aim+=np.array([sin(heading),0,cos(heading)])*depth
    if i==6:
        if room:
            aim=np.array([8.72,-2.16,-2.94])
            yaw,pitch,distance=-.86,-.54,2.1
            z=np.array([sin(yaw)*cos(pitch),-sin(pitch),cos(yaw)*cos(pitch)])
        else:
            if close:aim=np.array([8.72,-2.14,-3.538])
            x=x[[0,2,1]]*[1,1,-1]
            z=z[[0,2,1]]*[1,1,-1]
    if room:
        state[:5]=[*list(aim+distance*z),yaw,pitch]
        render()
        w,h=g.get_framebuffer_size(window)
        return capture(w,h).crop(((w-h+bar)//2,0,(w+h-bar)//2,h-bar))
    size=min(768,W,H)
    ctx.viewport=(0,0,size,size)
    ctx.screen.clear(.62,.59,.56,1)
    p['view'].write(np.array([x,np.cross(z,x),z],dtype='f4').T.tobytes())
    p['projection'].value=(2.65,2.65,0,0)
    p['eye'].value=tuple(aim+(.54 if close else 1.51*height)*z)
    p['bake'].value=False
    p['mat'].value=3
    maps[3].use(0)
    bumps[3].use(1)
    mesh.render()
    return capture(size,size)
room=view(78 if i==2 else 47 if i==3 else 15,-.4 if i==2 else -.23,room=True)
frames=[view(j*15,-.065) for j in range(24)]
extra=[view(0,-1.16),view(180,1.16),view(0,0,True),view(72,0,True)]
sheet=Image.new('RGB',(1920,1440))
for j,im in enumerate([frames[0],extra[2],extra[3],room,frames[4],frames[6],frames[9],frames[12],frames[15],frames[18],*extra[:2]]):
    sheet.paste(im.resize((480,480),Image.Resampling.LANCZOS),(480*(j%4),480*(j//4)))
sheet.save(folder/(name+'-3D.png'))
if '--preview' in sys.argv:sheet.resize((880,660)).save('inspection.jpg',quality=96)
def encode(im):
    stream=io.BytesIO()
    im.save(stream,'JPEG',quality=92)
    return 'data:image/jpeg;base64,'+base64.b64encode(stream.getvalue()).decode()
html="""<!doctype html><meta charset=utf-8><title>NAME · Burg Falkenstein</title>
<style>body{background:#211e20;color:#eddfca;text-align:center;font:18px system-ui}img{width:min(79vh,95vw);touch-action:none;cursor:grab}button{padding:9px;margin:4px}</style>
<h3>NAME · Quest 2 · 360°</h3><img id="im" draggable="false"><p>Zum Drehen ziehen oder Pfeiltasten nutzen</p>
<button onclick="show(0)">Vorne</button><button onclick="show(24)">Oben</button><button onclick="show(25)">Unten</button><button onclick="show(26)">Gesicht</button><button onclick="show(27)">Profil</button><button onclick="show(28)">Spielwelt</button>
<script>let frames=DATA,i=0,x;function show(n){im.src=frames[i=n]}show(0);
im.onpointerdown=e=>{x=e.clientX;im.setPointerCapture(e.pointerId)};
im.onpointermove=e=>{if(e.buttons&&Math.abs(e.clientX-x)>14){show((i+24-Math.sign(e.clientX-x))%24);x=e.clientX}};
onkeydown=e=>{if(e.key.startsWith('Arrow'))show((i+24+(e.key=='ArrowLeft'?-1:1))%24)}</script>"""
(folder/(name+'-3D.html')).write_text(html.replace('NAME',name.replace('ae','ä')).replace('DATA',json.dumps(list(map(encode,frames+extra+[room])))),encoding='utf-8')
g.terminate()
