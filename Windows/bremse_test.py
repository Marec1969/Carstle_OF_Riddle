"""Bridge brake in the shared Quest scene, from both sides of the window."""
import sys
from math import atan2
sys.argv.append('--bilder')
exec(open(__file__.replace('bremse_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Bremse'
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
    step(slot=36)
    assert abs(s[0]+3.84)<.02,s[:5]
    view('Ufer',*s[:3])
    view('Fenster',-3.65,1.42,10.64)
    view('Winde',-3.22,1.51,7.23,-4.18,1.15,8.52)
    view('Bremse',-3.22,1.54,9.49,-3.93,1.22,8.58)
    view('Boden',-3.37,.32,7.34,-4.32,.68,8.45)
    view('Zugang',-3.16,1.54,6.42,-4.42,1.18,7.46)
    step(2,yaw=-s[3],pitch=.052-s[4]);step();wait(45)
    assert game.entryCaption()==2,(s[:5],game.entryCaption())
    step(2,pitch=-s[4]);step();wait(30)  # Past the inner reveal, still short of the handle.
    assert game.entryCaption()!=3
    wait(40)
    assert game.entryCaption()==3,(s[:5],game.entryCaption())
    view('Geloest',-3.22,1.54,9.49,-3.93,1.22,8.58)
    view('Stein',-3.2,1.5,8.1,-3.73,.63,9.41)
    print('High miss, clear window, direct hit and release passed')
preview['g'].terminate()
