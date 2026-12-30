"""Capture real shared game state through the existing desktop debug controls."""
exec(open(__file__.replace('phase04_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Phase04'
dest.mkdir(exist_ok=True)
samples=[]
if '--ton' in sys.argv:
    assert game.startSound(139)
    tick=step
    def step(*args,**kwargs):
        result=tick(*args,**kwargs)
        game.soundFocus(1)
        buf=np.empty((960,2),dtype='<i2')
        game.mixSound(buf.ctypes.data,len(buf))
        samples.append(buf)
        return result
def clip(name):
    if not samples:return
    buf=np.vstack(samples)
    peak=np.abs(buf.astype(float)).max()
    assert 0<peak<32767
    print(name,peak,np.sqrt(np.mean(buf.astype(float)**2,axis=0)))
    with wave.open(str(dest/(name+'.wav')),'wb') as w:
        w.setparams((2,2,48000,0,'NONE',''))
        w.writeframes(buf.tobytes())
    samples.clear()
def run():
    step(slot=39);wait(20);step(pitch=-.39);shot('Brutus')
    walk(8,1.31);wait(60);clip('Brutus')
    step(slot=40)
    def inspect(name,view):
        if preview:
            preview['state'][:]=s
            preview['state'][:5]=view
            preview['shot'](str(dest/name))
    inspect('Regal',[2.93,1.46,7.82,pi/2,-.11])
    inspect('Seite',[2.66,1.53,7.16,2.4,-.23])
    inspect('Tisch',[3.43,1.56,7.42,-2.9,-.68])
    inspect('Stuhl',[2.51,1.61,7.82,-2.53,-.94])
    step(slot=40);wait(16);step(1024);shot('Brot')
    samples.clear()
    step(slot=38);wait(70);shot('Warnung')
    wait(61);shot('Entdeckt')
    step(4);step()
    assert step(slot=9)==1
    assert step(slot=10)==2
    wait(145);assert s[2]>18 and s[495] and s[496]==1,s[:24]
    shot('Draussen');clip('Adelheid')
    walk(0,4);shot('Zurueck')
    for slot in (22,25,31):
        step(slot=slot)
        start=s[:3].copy()
        step(4);step()
        assert np.linalg.norm(s[:3]-start)>1
        assert step(slot=9)==1
        step(slot=1)
        assert step(slot=10)==2
        step(4);step();step(4);step()
        assert np.linalg.norm(s[:3]-start)<.1
    print('Real input Y, checkpoint, expulsion, return and three elevation changes passed')
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):run()
if preview:preview['g'].terminate()
