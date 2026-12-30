"""Phase 02. Isolated preference restart, stereo captures and room transition."""
import ctypes as C,os,sys,subprocess,tempfile,wave,contextlib
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
os.chdir(root)
from verify import verify
stamp=verify()
game=C.CDLL(str(root/'questpreview.dll'))
game.sourceStamp.restype=C.c_char_p
assert game.sourceStamp().decode()==stamp
game.tick.argtypes=[C.c_float]*5+[C.c_int,C.c_int,C.c_void_p]
game.mixSound.argtypes=[C.c_void_p,C.c_int]
def values():return [game.soundLevel(i,0) for i in range(6)]
if len(sys.argv)>1:
    os.chdir(sys.argv[1])
    game.loadLevels()
    assert values()==[90,75,60,50,40,30]
    sys.exit(0)
assert game.start() and game.startSound(1849)
target=root/'Phase02'
target.mkdir(exist_ok=True)
s=np.zeros(508,'f4')
def step(key=0,slot=0,x=0,z=0,turn=0):
    game.tick(.02,x,z,turn,0,key,slot,s.ctypes.data)
    game.soundFocus(1)
def walk(x,z):
    for _ in range(500):
        a,b=x-s[0],z-s[2]
        if np.hypot(a,b)<.025:return
        c,t=np.cos(s[3]),np.sin(s[3])
        step(x=(a*c-b*t)*30,z=-(a*t+b*c)*30)
    raise AssertionError(s[:4])
def mix(n):
    v=np.empty((n,2),'<i2')
    game.mixSound(v.ctypes.data,len(v))
    return v
def save(name,v):
    peak=np.max(abs(v.astype(float)))
    assert peak<32767
    print(name,round(peak),np.round(np.sqrt(np.mean(v.astype(float)**2,axis=0)),1))
    with wave.open(str(target/(name+'.wav')),'wb') as f:
        f.setparams((2,2,48000,0,'NONE',''))
        f.writeframes(v.tobytes())
def seconds():
    step(slot=9)
    return float(Path('windows-point.txt').read_text().split()[-12])
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    for i in range(6):game.soundLevel(i,-1-i)
    subprocess.run([sys.executable,str(Path(__file__).resolve()),tmp],check=True)
    for i in range(6):game.soundLevel(i,9)
    print('All six levels restored from a new process.')
    step(slot=22)
    walk(1,-8)
    a=seconds()
    walk(-2.8,-8)
    for _ in range(3000):step()
    walk(1,-8)
    b=seconds()
    assert 64<b-a<66
    print('Clock through hearth passage and back, elapsed',round(b-a,2))
    walk(.69,-8.13)
    step(turn=-s[3])
    step(1024)
    for _ in range(36):step()
    a=seconds()
    step(8192)
    b=seconds()
    assert abs(b-a-3600.04)<.001
    step(16384)
    assert abs(seconds()-a-.08)<.001
    print('Hour adjustment both directions preserved minute and fractional time.')
    for i in (1,2):game.soundLevel(i,-9)
    step(slot=8)
    mix(48000)
    save('T4-Hof',mix(12*48000))
    for i in (1,2):game.soundLevel(i,9)
    for slot,name in [(21,'Kamin'),(33,'OP'),(32,'Labor')]:
        step(slot=slot)
        mix(48000)
        save(name,mix(9*48000))
    step(slot=8)
    frames=[]
    for i in range(210):
        step(z=1 if i<110 else 0)
        frames.append(mix(960))
    save('ZumBrunnen',np.vstack(frames))
