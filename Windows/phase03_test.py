"""Input-only story route. Isolate saves and exercise both failure and recovery."""
exec(open(__file__.replace('phase03_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Phase03'
dest.mkdir(exist_ok=True)
samples=[]
markers={}
if '--ton' in sys.argv:
    assert game.startSound(12345)
    tick=step
    def step(*args,**kwargs):
        result=tick(*args,**kwargs)
        game.soundFocus(1)
        buf=np.empty((960,2),dtype='<i2')
        game.mixSound(buf.ctypes.data,len(buf))
        samples.append(buf)
        return result
    capture=shot
    def shot(name):
        markers[name]=len(samples)
        capture(name)
def look(yaw,pitch=0):step(yaw=yaw-s[3],pitch=pitch-s[4])
def use(id):
    step()
    assert s[498]==id,(id,s[498],s[:5])
    result=step(1024)
    wait(36)
    return result
def cycle(n=1):
    for _ in range(n):step(4);step()
def check():
    assert step(slot=9)==1
    step(slot=1)
    assert step(slot=10)==2
def apple(finn=False):
    walk(0,9);look(pi);cycle(2 if finn else 1)
    assert s[7]==(0 if finn else 2)
    walk(.36,18.9)
    fallen=finn and '--fallobst' in sys.argv
    if not fallen:
        look(-pi/2,.67);step(1 if finn else 2);step();assert s[12]
    walk(6,23);walk(13,22);walk(20,25.9)
    if fallen:
        walk(21.54,24.3);look(0,-.96);shot('Fallobst')
        step(2);step();assert game.entryCaption()==144
        check()
    else:
        look(-.62,.42);step(2);wait(46);shot('Ast');step(1);step()
    look(0)
    walk(13,22);walk(6,23);walk(.29,18.4);walk(.25,10.94)
    shot('Apfel');use(53);cycle(1 if finn else 2)
    assert s[7]==1
    walk(0,3.8);walk(3.55,2.4);walk(5.76,-2.04);walk(7.04,-2.04);look(-.61)
    use(54);use(54);wait(45);shot('Pferch')
    walk(4.5,-2.18);wait(92);walk(3.1,-2.18);wait(100)
    walk(1.11,-1.03);wait(115);look(2.35,-.3)
    use(55);wait(250);shot('Brunnen');wait(620)
    if preview:
        preview['state'][:]=s
        preview['state'][:5]=[3,1.56,0,1.02,-.16]
        preview['shot'](str(dest/'Waerter'))
def shelf():
    walk(2.5,1.8);walk(3.15,5.1);walk(3.15,7.44);look(pi/2)
def run():
    normal()
    walk(-3.15,5.1);look(pi)
    assert use(2)==3
    walk(3.15,5.1);use(1);walk(3.15,7.82);look(pi/2)
    assert use(4)==7 and not s[495]
    walk(3.15,5.1);walk(.12,6)
    apple()
    check()
    wait(3250)
    shelf();walk(3.15,7.82)
    assert use(4)==7 and not s[495]
    print('Guard returned, no free key')
    walk(3.15,5.1);walk(0,6)
    apple(True)
    shelf()
    use(5);assert use(5)==5
    walk(3.15,7.82);use(4);shot('Dose');check()
    assert use(4)==4 and s[495]
    check()
    step(16);step()
    import storybook, inventory
    key_caption=storybook.base+len(storybook.pages)+[k for k,_ in inventory.items].index('IronKey')
    assert game.visibleCaption()==key_caption,(game.visibleCaption(),key_caption)
    look(pi/2,-.55);shot('Inventar')
    step(2);step()
    assert game.visibleCaption()!=key_caption
    check()
    walk(3.15,5.1);walk(-3.15,5.1);look(pi)
    look(pi,-.52);shot('Schluessel');look(pi)
    use(2);walk(-3.15,6.83);walk(-3.6,6.83)
    look(-2.31);use(6);wait(80,2048)
    top=s[496];wait(40)
    assert .1<s[496]<top
    check()
    look(-2.31);use(6);wait(180,2048)
    assert s[496]==1
    step(1024);wait(140);check()
    assert s[496]==1
    shot('Winde')
    walk(-3.15,6.62);walk(-3.15,4.6);walk(0,3.9);look(0);wait(300)
    assert max(s[17],s[19])<2.1,(s[:24])
    shot('Zusammen')
    step(slot=36)
    assert s[10] and abs(s[0]+3.84)<.01
    step(2);step();wait(50)
    assert s[10]
    step(slot=37)
    assert s[7]==1
    use(54);use(54)
    print('Miss, brake, gate, two apples, transfer, pony, keeper, cans, key, rollback, pawl, reunion passed')
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):run()
if preview:preview['g'].terminate()
if samples:
    for name in ['Stein','Gatter','Ast','Pferch','Brunnen','Dose','Winde']:
        k=markers[name]
        buf=np.vstack(samples[k-250:k+120])
        peak=np.abs(buf.astype(float)).max()
        assert 0<peak<32767,(name,peak)
        print(name,peak,np.sqrt(np.mean(buf.astype(float)**2,axis=0)))
        with wave.open(str(dest/(name+'.wav')),'wb') as w:
            w.setparams((2,2,48000,0,'NONE',''))
            w.writeframes(buf.tobytes())
