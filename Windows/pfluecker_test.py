"""Verify the rendered picker, then grip with either hand as Finn and Oskar."""
import sys
from math import atan2
sys.argv.append('--bilder')
exec(open(__file__.replace('pfluecker_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Pfluecker'
dest.mkdir(exist_ok=True)
def view(title,x,y,z,tx=-3.65,ty=1.337,tz=8.772):
    preview['state'][:]=s
    preview['state'][:5]=x,y,z,atan2(x-tx,z-tz),atan2(ty-y,hypot(x-tx,z-tz))
    preview['render']()
    w,h=preview['g'].get_framebuffer_size(preview['window'])
    bar=preview['bar']
    pixels=C.create_string_buffer(w*(h-bar)*4)
    C.windll.opengl32.glReadPixels(0,bar,w,h-bar,0x1908,0x1401,pixels)
    Image=preview['Image']
    im=Image.frombytes('RGBA',(w,h-bar),pixels.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    im.convert('RGB').save(dest/(title+'.png'))

with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):

    # Mesh bounds in the signed world, measured from the crook origin.
    raw=preview['raw']
    with open(root/'assets/world.bin','rb') as f:
        headers=preview['headers']
        f.seek(29*8+4+20*sum(k for _,k in headers)+4+raw.nbytes+4*sum(n for n,_ in headers[:21]))
        shaft,hook=[raw['p'][np.frombuffer(f.read(4*n),'<u4'),:3] for n,_ in headers[21:23]]
    length=shaft[:,2].max()
    winding=hook[hook[:,2]>1,2]
    grip=(winding.min()+winding.max())/2
    assert abs(length-5.05)<.001 and abs(length-grip-.55)<.001
    for actor in (53,54):
        for hand in (1,2):
            step(slot=actor)
            step(hand)
            assert s[12] and s[9]==hand-1,s[:16]
            tip,palm=s[30:33],s[33:36]
            assert abs(np.linalg.norm(tip-palm)-grip)<.002
            if actor==54 and hand==2:
                x,y,z=palm
                view('Griff',x-.39,y+.36,z-.69,x-.02,y,z)
                view('Hand',x+.53,y+.12,z+.81,x-.10,y,z)
                view('Wicklung',x-.03,y+.59,z+.38,x-.09,y,z)
                view('Perspektive',*s[:3],x+.23,y,z)
                view('Seite',x+1.98,y+.77,z+2.72,x+1.98,y,z)
    # A distant hand cannot extend the pole to catch the eyelet.
    step(slot=3)
    walk(.35,18.55)
    step(2,pitch=.094-s[4],yaw=-s[3]);wait(10,2)
    assert s[8]==1 and abs(np.linalg.norm(s[30:33]-s[33:36])-grip)<.002
    print('Length, wrap centre and actual grip:',length,grip,np.linalg.norm(tip-palm))
preview['g'].terminate()
