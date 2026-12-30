"""Swing, clearance and side exit from the brown horse's stall."""
import sys,re
from math import atan2
sys.argv.append('--bilder')
__file__=__file__.replace('stalltor_test','phase03_test')
exec(open(__file__,encoding='utf-8-sig').read().split('def apple(')[0])
dest=root/'Stalltor'
dest.mkdir(exist_ok=True)
ranges=[(k,int(a),int(n)) for k,a,n in re.findall(r'{"(\w+)",(\d+),(\d+)',(root.parent/'Quest/room_ranges.inc').read_text())]
def coords(tag):
    return np.concatenate([points(a,n) for k,a,n in ranges if k==tag])
def points(a,n):
    return np.frombuffer(preview['sceneBuffer'].read(n*28,a*28),preview['raw'].dtype)['p'][:,:3].copy()
def view(title,x,y,z,tx,ty,tz):
    preview['state'][:]=s
    preview['state'][:5]=x,y,z,atan2(x-tx,z-tz),atan2(ty-y,hypot(x-tx,z-tz))
    preview['render']()
    w,h=preview['g'].get_framebuffer_size(preview['window'])
    bar=preview['bar']
    pixels=C.create_string_buffer(w*(h-bar)*4)
    C.windll.opengl32.glReadPixels(0,bar,w,h-bar,0x1908,0x1401,pixels)
    if title is None:
        video.stdin.write(pixels.raw)
        return
    Image=preview['Image']
    im=Image.frombytes('RGBA',(w,h-bar),pixels.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    im.convert('RGB').save(dest/(title+'.png'))

with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    step(slot=37)
    assert not any(k=='questTrough' for k,a,n in ranges)
    def pose():
        game.animateRooms(s.ctypes.data,preview['upload'])
        return coords('questPen')
    def aisle(title):
        view(title,6.21,1.56,-1.62,8.05,1,-2.91)
    closed=pose()
    assert closed[:,0].min()>7.38 and closed[:,0].max()<8.94
    latch=coords('questLatch')
    assert latch[:,0].min()>7.25 and latch[:,0].max()<7.91
    dark=coords('horseBody1')
    view('Front',4.68,1.57,-3.36,8.12,1.12,-3.14)
    aisle('Zu')
    view('Riegel',7.05,1.37,-2.04,7.77,1.024,-2.94)
    record='--video' in sys.argv
    if record:
        import subprocess,imageio_ffmpeg
        w,h=preview['g'].get_framebuffer_size(preview['window'])
        video=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y',
            '-f','rawvideo','-pix_fmt','rgba','-s',f"{w}x{h-preview['bar']}",'-r','25','-i','-',
            '-vf','vflip','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',
            '-movflags','+faststart',str(dest/'Pforte.mp4')],stdin=subprocess.PIPE,cwd=root)
    def frame(x=5.63):
        if record:view(None,*s[:3],8.05,1.12,-2.91)
    walk(6.64,-1.83);look(-1.04,-.16)
    use(54)
    for i in range(18):frame()
    assert np.allclose(pose(),closed)
    assert s[498]==54
    step(1024)
    for i in range(1,51):
        step()
        gate=pose()
        if i%2==0:frame()
        if i==27:aisle('Schwenk')
    aisle('Offen')
    assert np.ptp(gate[:,0])<.24 and np.ptp(gate[:,2])>1.45
    assert np.allclose(gate[:,0]-8.89,closed[:,2]+2.96,atol=.002)
    assert np.allclose(gate[:,2]+2.96,8.89-closed[:,0],atol=.002)
    # Retreat at walking speed and capture the turn without changing game time.
    for i in range(65):
        if s[0]>4.53:
            a,b=4.5-s[0],-2.18-s[2]
            step(x=(a*cos(s[3])-b*sin(s[3]))*30,z=-(a*sin(s[3])+b*cos(s[3]))*30,yaw=atan2(s[0]-8.05,s[2]+2.91)-s[3])
        else:step()
        if i%2==0:frame(5.63-.017*i)
    walk(4.5,-2.18)
    wait(12)
    view('Abbiegung',5.51,1.66,-1.78,8.03,1.12,-2.62)
    for i in range(48):
        step()
        if i%2==0:frame(4.54-i*.018)
    if record:
        video.stdin.close()
        assert video.wait()==0
    view('Ausgang',3.92,1.63,-.69,6.53,1.03,-2.87)
    walk(3.1,-2.18);wait(100)
    view('Hof',3.05,1.58,-.44,5.51,1.05,-2.84)
    pose()
    assert np.allclose(coords('horseBody1'),dark)
    assert coords('horseBody0')[:,0].mean()<6
    walk(1.11,-1.03);wait(115);look(2.35,-.3)
    use(55);wait(3300)
    assert np.allclose(pose(),closed)
    print('Fixed trough, hinge, horse exit, second horse and return passed')
preview['g'].terminate()
