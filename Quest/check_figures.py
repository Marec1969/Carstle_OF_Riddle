"""Compare against 0.15 except hands and Oskar head, or against 0.18 except Oskar head (--oskar)."""
from pathlib import Path
import struct
import numpy as np
import sys

def geometry(path,oskar=False):
    with (path/'assets/world.bin').open('rb') as src:
        table=[struct.unpack('<II',src.read(8)) for _ in range(29)]
        assert src.read(4)==b'COR9'
        src.seek(20*sum(c for _,c in table),1)
        raw=src.read(struct.unpack('<I',src.read(4))[0])
        verts=np.frombuffer(raw,dtype='V28')
        for i,(count,_) in enumerate(table):
            ix=np.fromfile(src,dtype='<u4',count=count)
            if oskar:
                data=verts[ix]
                if i==28:
                    data=data[data.view('<f4').reshape(-1,7)[:,3]!=1]
                yield str(i),data.tobytes()
                continue
            if i in (13,14,28):
                data=verts[ix]
                joints=data.view('<f4').reshape(-1,7)[:,3]
                yield str(i),data[~np.isin(joints,[4,10,1] if i==28 else [4,10])].tobytes()
            if i==16:
                data=verts[ix]
                # All original sleeve triangles are the final 3 tubes of 16 sides in 0.15.
                shade=data.view('<f2').reshape(-1,14)[:,13]
                yield 'cuffs',data[np.isin(shade,np.array([.68,1.4,.38],dtype='<f2'))].tobytes()
    for texture in ['emma.png','freunde.png']:
        yield texture,(path/'assets'/texture).read_bytes()
    lina=np.load(path/'Figuren/Lina.npz')['vertices']
    yield 'Lina',lina.tobytes() if oskar else lina[~np.isin(lina[:,3],[4,10])].tobytes()
    # Pose logic now depends on the active character. Joint layout is unchanged.
    yield 'rig layout',(path/'motion.h').read_bytes().split(b'void solve(')[0].replace(b'\r\n',b'\n')

if __name__=='__main__':
    oskar="--oskar" in sys.argv
    original=dict(geometry(Path(sys.argv[1]),oskar))
    for label,actual in geometry(Path(__file__).parent,oskar):
        assert (oskar or actual) and original[label]==actual,label
        print(label,len(actual),'bytes unchanged')
