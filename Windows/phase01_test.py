"""Phase 01. Normal controls first, then independent debug and audio probes."""
import sys, contextlib, ctypes as C, tempfile, os, wave
from pathlib import Path
from math import sin,cos,pi,hypot
import numpy as np
from verify import verify
root=Path(__file__).resolve().parent
os.chdir(root)
stamp=verify()
game=C.CDLL(str(root/'questpreview.dll'))
game.sourceStamp.restype=C.c_char_p
assert game.sourceStamp().decode()==stamp
game.tick.argtypes=[C.c_float]*5+[C.c_int,C.c_int,C.c_void_p]
game.mixSound.argtypes=[C.c_void_p,C.c_int]
assert game.start()
s=np.zeros(508,'f4')
def step(keys=0,slot=0,x=0,z=0,yaw=0,pitch=0):
    return game.tick(.02,x,z,yaw,pitch,keys,slot,s.ctypes.data)
def wait(n,keys=0):
    for _ in range(n):step(keys)
def walk(x,z):
    for _ in range(900):
        a,b=x-s[0],z-s[2]
        if hypot(a,b)<.022:return
        c,t=cos(s[3]),sin(s[3])
        step(x=(a*c-b*t)*30,z=-(a*t+b*c)*30)
    raise AssertionError((x,z,s[:24]))
dest=root/'Phase03'
dest.mkdir(exist_ok=True)
preview=None
if '--bilder' in sys.argv:
    preview={'__file__':str(root/'spiel.py')}
    exec((root/'spiel.py').read_text(encoding='utf-8-sig').split('frame(0)\nif test:')[0],preview)
    # Render the same game instance that receives the controller inputs.
    game=preview['game']
    game.mixSound.argtypes=[C.c_void_p,C.c_int]
def shot(name):
    if preview:
        preview['state'][:]=s
        preview['shot'](str(dest/name))
def normal():
    step(slot=1)
    assert s[7]==2 and s[8]==0 and s[5]==0 and not s[495]
    wait(50)
    assert .75<s[22]<5
    shot('Start')
    wait(260)
    step(512)
    assert s[22]>5
    walk(6,23);walk(13,22);walk(20,25.9)
    step(1)
    assert s[8]==1 and not s[10],s[:24]
    step(16)
    assert s[10]
    walk(13,22);walk(6,23);walk(.35,17.74)
    step(2)
    assert s[9]==1 and not s[10]
    step(2,pitch=.109)
    wait(20,2)
    assert s[8]==2,(s[:24],s[30:36])
    wait(710,2)
    assert s[14] and s[5]==0
    shot('Haken')
    wait(16,66)
    assert s[15]==s[5]==0
    wait(30)
    walk(-3.84,18.05)
    assert s[10]
    # First miss the window, then hit the brake directly.
    step(2,yaw=.24,pitch=-s[4]);step();wait(44)
    assert s[10] and s[5]==0
    step(2,yaw=-s[3]);shot('Stein');step();wait(45)
    assert s[10] and s[5]==0
    walk(.35,17.74)
    step(2,pitch=.109);wait(85,2)
    assert s[8]==2 and s[14],s[:24]
    wait(16,66)
    assert .1<s[15]<.8,s[:24]
    wait(36);wait(2,2);wait(45,66);wait(350)
    assert s[8]==4 and s[5]==1,s[:24]
    shot('Bruecke')
    walk(0,11.65)
    step(4);step();step(4);step()
    assert s[7]==1
    walk(0,18.22);walk(0,11.35)
    wait(560)
    assert s[6]>.97,s[:24]
    wait(1)
    for _ in range(45):step(z=1)
    assert s[2]>10.4
    step(8);wait(40);shot('Gatter')
    walk(0,9);step(8);walk(0,4.7);wait(50)
    shot('Innenhof')
    step(yaw=pi);shot('Rueckblick');step(yaw=-pi)
    assert min(s[17],s[19])>11.76
    assert s[500] and s[6]==0 and not s[495] and not s[496],s[492:]
    print("Oskar, no subtitle replay, tree, inventory, right grip, partial pull, bridge, Y twice, standing blocked, crawl and courtyard",s[:3])
normal()

# Save only inside a temporary directory, never overwrite a developer's F5 point.
def snapshot():
    assert step(slot=9)==1
    fields=Path('windows-point.txt').read_text().split()
    assert fields[-1]=='END'
    return fields
def rights():
    for slot in (1,8,11,18,19,22,25,26,15,31,32,33,34,35):
        step(slot=slot)
        if slot in (22,31,32,33,34,35):shot('Punkt'+str(slot))
        f=snapshot()
        assert int(f[-6])==(slot==22), (slot,f[-12:])
        assert list(map(int,f[-19:-16]))==[int(slot>=31)]*3,(slot,f[-20:])
        assert bool(s[495])==(slot==11)
        assert bool(int(f[-20]))==(31<=slot<=34)
        assert s[8]==(0 if slot==1 else 4)
        print(slot, 'R2 / clock / hatch / T4 / lab:',int(s[495]),f[-6],*f[-19:-16])
def mix(n):
    a=np.empty((n,2),dtype='<i2')
    game.soundFocus(1)
    game.mixSound(a.ctypes.data,n)
    return a
def report(name,a):
    peak=np.max(np.abs(a.astype(float)))
    assert peak<32767
    print(name,'peak',peak,'RMS L/R',np.sqrt(np.mean(a.astype(float)**2,axis=0)).round(1))
    with wave.open(str(dest/(name+'.wav')),'wb') as wav:
        wav.setparams((2,2,48000,0,'NONE',''))
        wav.writeframes(a.tobytes())
def audio():
    for slot,name in [(2,'Apfelbaum'),(8,'Hof'),(16,'Stall'),(20,'Bibliothek'),(22,'Uhr')]:
        step(slot=slot)
        if slot==22:walk(.69,-8.13);step(yaw=-s[3])
        mix(48000)
        a=mix(12*48000) if slot!=22 else None
        if slot==22:
            def capture(n,key=0):
                out=[]
                for _ in range(n):
                    step(key);out.append(mix(960))
                return np.vstack(out)
            a=capture(175)
            capture(1,1024);capture(35)
            click=capture(1,2048)
            report('Klick',click)
            assert abs(click).max()>500
            capture(2);capture(1,1024);capture(80)
            chunks=[]
            while s[498]!=45 and len(chunks)<550:
                chunks.append(capture(1,2048 if s[498]<39 else 0))
            assert s[498]==45 and snapshot()[-3:-1]==['7','0']
            step(slot=8)
            assert step(slot=10)==2 and s[498]==45
            strikes=[]
            for _ in range(400):
                chunks.append(capture(1))
                if s[498]>45 and int(s[498])-38 not in strikes:strikes.append(int(s[498])-38)
            assert strikes==[8,9,10,11,12] and snapshot()[-4:-2]==['1','12']
            chime=np.vstack(chunks)
            report('Zwoelf',chime)
            rms=np.sqrt((chime.reshape(-1,960,2).astype(float)**2).mean(axis=(1,2)))
            hits=[]
            for j,r in enumerate(rms):
                if r>2200 and (not hits or j-hits[-1]>45):hits.append(j)
            assert len(hits)==12,hits
            print('Restore after 7:',strikes,'audible onsets',hits)
        report(name,a)
        assert a[-48000:].any()
        if slot==20:assert np.abs(a[-48000:].astype(float)).max()<200
        if slot in (8,20):
            peak=0
            for j in range(60):
                block=mix(480000)
                peak=max(peak,abs(block.astype(float)).max())
            assert 0<peak<(32767 if slot==8 else 200)
            print(name,'600 s peak',peak)
def tower():
    step(slot=11);walk(-4.5,6.95);walk(-6.88,6.95);walk(-8,8)
    step(yaw=-s[3],pitch=1.5);shot("T2")
    step(slot=19);walk(-7.74,2.94);walk(-7.74,4.87);walk(-6.60,4.87)
    step(yaw=pi-s[3]);assert s[498]==34
    step(1024);wait(35);walk(-6.60,7.45);shot("Steg1")
    step(slot=25);walk(-4.79,8);walk(-4.79,9.21);walk(-6.60,9.21)
    step(yaw=-s[3]);walk(-6.60,8.4);shot("Steg2")
assert game.startSound(12345)
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    rights()
    tower()
    audio()
if preview:preview['g'].terminate()
