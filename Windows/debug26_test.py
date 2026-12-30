"""Exercise the actual preset and file dispatch in a private save directory."""
exec(open(__file__.replace('debug26_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
import zipfile
dest=root/'Debug26'
dest.mkdir(exist_ok=True)
with zipfile.ZipFile(root.parent/'Quest/Burg-am-Graben.apk') as apk:
    for name in ['home0','home1','dive']:
        (dest/(name+'.png')).write_bytes(apk.read('assets/dev_'+name+'.png'))
    import sys
    sys.path.insert(0,str(root.parent/'Quest'))
    import storybook as book
    assert apk.read('assets/entry.dat').decode().splitlines()[book.base:book.base+len(book.pages)]==book.pages
    for i in range(book.base,book.base+len(book.pages)):
        assert apk.read(f'assets/entry{i}.png').startswith(b'\x89PNG')
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    for preset,save,actor in [(1,9,2),(53,55,0),(54,57,2)]:
        assert step(slot=preset)==2 and s[7]==actor
        if preset>1:
            step(pitch=-.85)
            shot('Finn' if actor==0 else 'Oskar')
            step(1 if actor==0 else 2)
            assert s[12] and game.entryCaption()==107
            step()
        assert step(slot=save)==1
    for load,actor in [(56,0),(10,2),(58,2)]:
        assert step(slot=load)==2 and s[7]==actor
        assert s[8]==(0 if load==10 else 4)
    step(slot=1)
    assert not s[8] and not s[10]
    print('Three files, restart and both shore pickups passed')
if preview:preview['g'].terminate()
