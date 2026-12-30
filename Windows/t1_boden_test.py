"""Check the closed T1 ground floor in the APK."""
import sys
from math import atan2
sys.argv.append('--bilder')
exec(open(__file__.replace('t1_boden_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'T1'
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

    step(slot=30)
    view('Treppenfuss',6.19,1.49,8.05,7.54,.12,8.12)
    view('Unterbau',7.9,1.25,6.17,8.11,.04,7.64)
    view('Schiefer',8.67,.43,6.51,8,.03,7.95)
    vertices=preview['raw']['p'][:,:3]
    x,y,z=vertices.T
    base=vertices[(abs(y)<.0001)&(np.hypot(x-8,z-8)<1.20)]
    # Both edges of the infill must meet the column and landing all around.
    for r in (.25,1.19):
        for i in range(64):
            a=i*pi/32
            assert np.min(np.linalg.norm(base-[8+r*sin(a),0,8+r*cos(a)],axis=1))<.0001,(r,i)
    print('T1: slate reaches column and outer landing in all 64 sectors')
preview['g'].terminate()
