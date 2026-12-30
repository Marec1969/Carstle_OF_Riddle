"""Controller simulation with isolated debug saves and rendered checks."""
exec(open(__file__.replace('phase05_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Phase05'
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
    if preview:
        step(slot=40)
        for tag,x,z,yaw in [('Tuer',4.49,6.93,-3.1),('Regal',3.24,7.88,-1.92),('Hand',3.24,7.88,-1.92),
                            ('Zurueck',4.49,6.93,-3.1),('Apfel',4.49,6.93,-3.1)]:
            for j in range(80):
                step()
                preview['state'][:]=s
                preview['state'][:5]=[x,1.48,z,yaw,-.21]
                preview['game'].animateRooms(preview['state'].ctypes.data,preview['upload'])
            preview['shot'](str(dest/('Blick'+tag)))
    samples.clear()
    step(slot=41);look(pi/2,-.4);use(9);wait(52);use(61);use(9);wait(52)
    walk(-6.75,.88);walk(-8.07,.88);look(1.2,-.23);use(60);wait(160);use(60);wait(80);shot('Aufzug');clip('Klopfen')
    step(slot=42);look(-pi/2);use(67);wait(920);shot('Arbeitszimmer');clip('Konrad')
    step(slot=43);use(73);cycle();wait(550);cycle();cycle()
    walk(.5,8);walk(-2.35,8);look(pi,-.12);use(74);use(74);assert game.entryCaption()==73;shot('Riegel');samples.clear()
    step(slot=44);look(pi,-.88);shot('Rose');use(84)
    walk(0,8);walk(.54,8);walk(.54,8.54);walk(.54,9.08);walk(0,9.08);look(0,-.22)
    walk(0,7.15);look(0);shot('Einladung');use(82)
    assert game.entryCaption()==82;clip('Tanz')
    step(slot=45);use(89);use(89);use(89)
    import storybook
    protocol=storybook.spans[storybook.names.index('Protocol')][0]
    for _ in range(3200):
        if game.visibleCaption()==protocol:break
        wait(1)
    assert game.visibleCaption()==protocol
    wait(110)
    walk(8,5);look(0,-.38);shot('Protokoll');clip('Rohr')
    walk(8,1.3);walk(8,-1.34);walk(8.64,-1.81);walk(8.66,-2.8)
    look(-pi/2,-.14);shot('Silber');use(91)
    step(slot=46);look(-pi/2,-.47);use(104);wait(32);shot('Siegel')
    for i in range(3):
        walk(-9.31,.7-i*.8);look(-pi/2,-.37);use(78+i)
    walk(-9.31,-.1);look(-pi/2,-.39);shot('Tafel');reload();samples.clear()
    step(slot=47)
    for i in (0,1,2):
        walk(-9.31,.7-i*.8);look(-pi/2,-.37);use(78+i)
    wait(110);use(80);assert game.entryCaption()==101;clip('Wasser')
    print('Seven debug entries, roles during flag, dance on foot, protocol, seal and water passed.')
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):run()
if preview:preview['g'].terminate()
