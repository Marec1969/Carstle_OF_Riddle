"""Only signed Quest development APK assets feed the Windows debug host."""
from pathlib import Path
import sys,zipfile
root=Path(__file__).resolve().parent
quest=root.parent/'Quest'
sys.path.insert(0,str(quest))
from source_stamp import stamp

def desktop(src):
    src=src.replace('#version 300 es','#version 330 core')
    return '\n'.join(l.replace('highp ','').replace('mediump ','') for l in src.splitlines()
                     if not l.startswith('precision '))+'\n'

def verify(sync=False):
    current=stamp()
    with zipfile.ZipFile(quest/'Burg-am-Graben.apk') as apk:
        if apk.read('assets/quest-source.txt').decode()!=current:
            raise RuntimeError('Quest-Quellen geändert. Zuerst python Quest/build.py ausführen.')
        for name in apk.namelist():
            if not name.startswith('assets/') or name.endswith('/') or name.endswith('.txt'):continue
            f=root/'assets'/Path(name).name
            data=apk.read(name)
            if f.suffix in ('.vert','.frag'):
                data=desktop(data.decode('utf8')).encode('utf8')
            if sync:f.write_bytes(data)
            if f.read_bytes()!=data:raise RuntimeError('APK-Abweichung: '+name)
        if (root/'assets/world.bin').read_bytes()!=(quest/'assets/world.bin').read_bytes():
            raise RuntimeError('Quest-Export ist nicht der APK-Stand')
    if sync:
        (root/'quest_build.h').write_text('#define QUEST_SOURCE "'+current+'"\n',encoding='ascii')
    print('Full Quest APK world, textures, shaders and source stamp verified.',current[:12])
    return current
if __name__=='__main__':verify('--sync' in sys.argv)
