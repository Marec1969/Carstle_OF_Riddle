"""Exercise the Quest audio mix through the preview DLL without a physical device."""
import ctypes as C
import os,sys
from pathlib import Path
import numpy as np
os.chdir(Path(__file__).parent.resolve())
game=C.CDLL(str(Path("questpreview.dll").resolve()))
game.tick.argtypes=[C.c_float]*5+[C.c_int,C.c_int,C.c_void_p]
game.mixSound.argtypes=[C.c_void_p,C.c_int]
assert game.start()
s=(C.c_float*508)()
def place(slot,turn=0):
    game.tick(.02,0,0,turn,0,0,slot,s)
    game.soundFocus(1)
def mix(seconds):
    a=np.empty((round(seconds*48000),2),dtype=np.int16)
    game.mixSound(a.ctypes.data,len(a))
    return a
# Distinct levels in a temporary test bank let us count scheduled events
# independently of the shape, pitch and loudness of the real recordings.
import tempfile,contextlib
if '--timing' in sys.argv:
    with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
        Path('assets').mkdir()
        for name in ('wind','bird1','bird2','bird3','snort','sniff','neigh'):
            level=20000 if name=='neigh' else 5000 if name in ('snort','sniff') else 0
            Path('assets',name+'.pcm').write_bytes(np.full(24000,level,dtype='<i2').tobytes())
        assert game.startSound(12345)
        assert game.soundLevel(1,-9)==0 and game.soundLevel(4,-9)==0
        place(8)
        calls=[]
        for i in range(720):
            if i==12:place(8,np.pi)
            block=mix(1)
            # Test-bank horse clips are flat for ~1 s. Ignore short bird calls and gain ramps.
            if np.count_nonzero(block.max(axis=1)>1700)>2400 and (not calls or i-calls[-1][0]>3):
                calls.append((i,block.max(axis=0)))
        assert calls[0][1][1]>calls[0][1][0] and calls[1][1][0]>calls[1][1][1]
        neighs=[i for i,v in calls if v.sum()>8000]
        assert 180<=neighs[0]<=360 and all(179<=b-a<=361 for a,b in zip(neighs,neighs[1:]))
        assert 2<=len(neighs)<=4 and 14<=len(calls)-len(neighs)<=36
        print('12 min:',len(calls)-len(neighs),'snorts, neighs at',neighs,'s, stereo reversal passed')
    sys.exit(0)
import subprocess
subprocess.run([sys.executable,__file__,'--timing'],check=True)
game.soundFocus(0)
assert game.startSound(12345)
assert not mix(.1).any()
place(8)
print("Yard",list(s[:4]))
a=mix(7.5)
assert np.max(np.abs(a))>1000
place(17)
bed=mix(3)[-48000:].astype(float)
assert 0<np.sqrt(np.mean(bed**2))<60
place(16)
print("Stable",list(s[:4]))
b=mix(18)
game.soundFocus(0)
assert not mix(.3).any()
assert abs(b.astype(float)).max()<32767
place(1)
for i in range(48):
    x=mix(10)
    assert abs(x.astype(float)).max()<32767
if '--listen' in sys.argv:
    import wave,tempfile
    with wave.open(str(Path(tempfile.gettempdir())/'hofprobe.wav'),'wb') as f:
        f.setparams((2,2,48000,0,'NONE',''))
        f.writeframes(np.vstack([a,b]).tobytes())
print('Outdoor, courtyard, stable, closed room, mute and peak tests passed.')
