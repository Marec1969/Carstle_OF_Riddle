"""Forge sightlines, wall fittings and access from the yard and tower."""
import sys
from math import atan2
sys.argv.append('--bilder')
exec(open(__file__.replace('schmiede_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/('SchmiedeAlt' if '--vorher' in sys.argv else 'Schmiede')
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
    view('Eingang',4.72,1.52,2.77,8.35,1.07,2.77)
    view('Amboss',6.73,1.26,2.19,7.85,.56,2.81)
    view('Werkzeug',7.29,1.47,2.01,7.32,1.39,.51)
    view('Ketten',8.49,1.56,3.98,8.99,1.61,5.08)
    view('Zangen',6.49,1.55,1.84,7.36,1.42,.51)
    view('Beschlaege',8.04,1.34,1.52,7.54,1.5,.57)
    view('Auflage',6.98,.69,2.4,7.85,.558,2.75)
    view('Boden',6.58,.26,3.15,7.85,.52,2.73)
    view('Gewicht',5.81,1.26,1.54,7.14,.91,.94)
    view('Tuer',7.21,1.52,3.26,8.04,.94,5.24)
    # Compare the actual exported anvil base with the stock's top perimeter.
    if '--vorher' not in sys.argv:
        vertices=preview['raw']['p'][:,:3]
        px,h,pz=vertices.T
        top=vertices[(abs(h-.5625)<.0001)&(abs(px-7.85)<.43)&(abs(pz-2.755)<.48)]
        radii=np.hypot(top[:,0]-7.85,top[:,2]-2.755)
        assert np.count_nonzero(abs(radii-.394)<.001)>=24
        for sign in (-1,1):
            for side in (-1,1):
                corner=[7.85+.167*sign,.5625,2.716+side*.255]
                assert np.min(np.linalg.norm(top-corner,axis=1))<.001
                assert hypot(corner[0]-7.85,corner[2]-2.755)<.394*cos(pi/24)
        print('Four corners fully supported by the 24-sided timber stock')
preview['g'].terminate()
