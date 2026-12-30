"""Profile views of the guard along the actual decoy route."""
import sys,re
from math import atan2
sys.argv.append('--bilder')
__file__=__file__.replace('torwart_test','phase03_test')
exec(open(__file__,encoding='utf-8-sig').read().split('def apple(')[0])
dest=root/'Torwart'
dest.mkdir(exist_ok=True)
ranges={k:(int(a),int(n)) for k,a,n in re.findall(r'{"(live\w+0)",(\d+),(\d+)',(root.parent/'Quest/room_ranges.inc').read_text())}
def coords(tag):
    a,n=ranges['live'+tag+'0']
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
    use(54);use(54);wait(45)
    walk(4.5,-2.18);wait(92);walk(3.1,-2.18);wait(100)
    walk(1.11,-1.03);wait(115);look(2.35,-.3)
    use(55)
    # Extra lead-in from the longer side-gate route to the bucket.
    wait(46)
    start,count=ranges['liveLegs0']
    rest=preview['raw']['p'][start:start+count]
    soles=[(rest[:,1]<.016)&((rest[:,0]<4.55)==left) for left in (True,False)]
    planted={}
    checks=0
    a,n=ranges['liveAppleArm0']
    grip=preview['raw']['p'][a:a+n,:3]
    piece=(grip[:,1]>1.04)&(grip[:,0]>4.475)&(grip[:,2]<8.145)
    assert piece.sum()>8
    record='--video' in sys.argv
    if record:
        import subprocess,imageio_ffmpeg
        w,h=preview['g'].get_framebuffer_size(preview['window'])
        video=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-y',
            '-f','rawvideo','-pix_fmt','rgba','-s',f"{w}x{h-preview['bar']}",'-r','25','-i','-',
            '-vf','vflip','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','17',
            '-movflags','+faststart',str(dest/'Torwaerter.mp4')],stdin=subprocess.PIPE,cwd=root)
    for i in range(800):
        step() if i else wait(5)
        frame=record and i%2==0 and (42<=i<=143 or 298<=i<=524)
        if i%5 and not frame:continue
        game.animateRooms(s.ctypes.data,preview['upload'])
        body=coords('Body')
        x,y,z=body.mean(axis=0)
        if frame:
            if i<144:view(None,3.01,1.12,7.65,4.52,.83,7.9)
            else:
                # Follow the path from the courtyard side without inheriting head bob.
                view(None,x-1.83,.92,z-.44,x,.84,z)
        if i%5:continue
        legs=coords('Legs')
        assert np.isfinite(legs).all()
        if 300<=i<=500:
            held=coords('AppleArm')[piece]
            assert np.linalg.norm(np.ptp(held,axis=0))<.17
            assert .0<legs[:,1].min()<.025
            # Measure in the guard's sagittal plane, independent of the turn at the forge.
            hem=coords('Hem')
            route=np.array([1.81,-3.2] if z>1.5 else [.86,-4.12])
            depth=np.ptp(hem[hem[:,1]<.94][:,[0,2]] @ (route/np.linalg.norm(route)))
            assert depth<.51,(i,depth)
        if 425<=i<=500:
            for foot,mask in enumerate(soles):
                xyz=legs[mask].mean(axis=0)
                if xyz[1]<.017:
                    if foot in planted:
                        slip=np.linalg.norm(xyz-planted[foot])
                        assert slip<.01,(i,foot,slip)
                        checks+=1
                    planted[foot]=xyz
                else:planted.pop(foot,None)
        if i in (0,90,105,125):
            view(str(i),3.0,1.34,7.53,x,.87,z)
        if i in (300,350,400,450,460,470,480,490,500):
            view(str(i),x-1.74,.94,z,x,.84,z)
        if i==300:view('Gegenseite',x+1.55,.94,z+.92,x,.84,z)
        if i==460:
            view('Vorne',x+.31,1.04,z-1.75,x,.84,z)
        if i==475:view('Ruecken',x-.35,.93,z+1.79,x,.84,z)
        if i==700:view('Stand',x+1.6,1.08,z+.72,x,.84,z)
    if record:
        video.stdin.close()
        assert video.wait()==0
    assert checks>=9,checks
    wait(2600)
    view('Zurueck',3.0,1.34,7.53,4.55,.87,8.35)
    assert coords('Body')[:,1].mean()<1.01
    delta=abs(coords('Legs')-rest[:,:3])
    print('Seat displacement by axis',delta.max(axis=0))
    assert delta[rest[:,1]<.14].max()<.002
    # The seated upper legs follow the breathing and weight shift.
    assert delta.max()<.01
    print('Rise, walking profile, supporting foot, tunic and return checked')
preview['g'].terminate()
