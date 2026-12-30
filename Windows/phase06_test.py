"""Controller simulation with isolated debug saves and rendered checks."""
exec(open(__file__.replace('phase06_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Phase06'
dest.mkdir(exist_ok=True)
samples=[]
if '--ton' in sys.argv:
    assert game.startSound(512)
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
def look(yaw,pitch=0):
    step(yaw=yaw-s[3],pitch=pitch-s[4])
def use(focus):
    assert s[498]==focus,(focus,s[498],s[:5])
    step(1024);step()
def cycle():
    step(4);step()
def reload():
    assert step(slot=9)==1
    step(slot=1)
    assert step(slot=10)==2
def run():
    step(slot=48);look(2.70,-.74);shot('Glocke');use(111);use(111)
    walk(7.51,4.28);look(2.51,-.07);shot('Schlauch');use(112)
    step(slot=49);look(-pi/2,-.41);shot('Luft')
    for _ in range(4):use(113);wait(37)
    assert game.entryCaption()==117
    look(-2.31,-.71);shot('Fisch');clip('Luft')
    step(slot=50);look(0,-.35);shot('Sitz');use(118);use(118)
    wait(92);shot('Abstieg');cycle();wait(15);look(-pi/2,-.5);shot('Pumpe')
    cycle();wait(10);look(pi/2,-.23);shot('Pferd');reload();cycle();look(0,-.15)
    wait(270);assert s[1]<-2.95,s[:5]
    shot('Stein');clip('Schacht')
    use(110);wait(16);shot('Schlamm');wait(52)
    use(110);shot('Ring');use(110);use(110);assert game.entryCaption()==131
    use(110);wait(22);use(110);assert game.entryCaption()==133
    wait(92);shot('Aufstieg');clip('Klopfen')
    wait(280);assert s[1]>1.4
    look(0,-.41);use(118);wait(330);shot('Eimer')
    step(slot=51);look(pi/2);use(110);wait(85);assert s[1]<-2.95
    use(110);wait(10);use(110);wait(375);assert s[1]>1.4
    step(slot=52);use(110);wait(14);use(110);wait(375);assert s[1]>1.4
    print('Five dive presets, air, descent, Y, save, key, ascent, timeout and early return passed.')
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):run()
if preview:preview['g'].terminate()
