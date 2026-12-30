"""Sample the actual Quest triangles within each reveal, independently of glass collision."""
from pathlib import Path
import numpy as np
import struct,sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'Spielwelt'))
from glazing import openings,basis
from rooms import rooms
with (root/'Quest/assets/world.bin').open('rb') as src:
    headers=[struct.unpack('<II',src.read(8)) for _ in range(29)]
    assert src.read(4)==b'COR9'
    src.seek(20*sum(k for _,k in headers),1)
    points=np.frombuffer(src.read(struct.unpack('<I',src.read(4))[0]),dtype=[('p','<f4',5),('n','<f2',4)])['p'][:,:3]
    walls=[]
    for mat,(cnt,_) in enumerate(headers):
        ix=np.frombuffer(src.read(4*cnt),'<u4')
        if mat in (0,1,3,4,5,6,10,20,24):
            tri=points[ix].reshape(-1,3,3)
            center=tri.mean(axis=1)
            walls.append(tri[(np.abs(center[:,[0,2]])<12).all(1)&(center[:,1]>.2)])
mesh=np.concatenate(walls)
low,high=mesh.min(1),mesh.max(1)
holes=list(openings(rooms))
ratios=[]
for key,wall,c,a,w,h,d in holes:
    frame=basis(a)
    radius=np.array([w,h,d])@abs(frame)
    selected=np.all((low<c+radius)&(high>c-radius),axis=1)
    local=(mesh[selected]-c)@frame.T
    x,y=np.meshgrid(np.linspace(-w*.91,w*.91,23),np.linspace(-h*.94,h*.94,37))
    X,Y=x.reshape(-1,1),y.reshape(-1,1)
    A,B,C=local.transpose(1,2,0)
    U,V=B-A,C-A
    det=U[0]*V[1]-U[1]*V[0]
    with np.errstate(divide='ignore',invalid='ignore'):
        u=((X-A[0])*V[1]-(Y-A[1])*V[0])/det
        v=((Y-A[1])*U[0]-(X-A[0])*U[1])/det
        hit=(u>=0)&(v>=0)&(u+v<=1)&(abs(A[2]+u*U[2]+v*V[2])<d)
    clear=1-hit.any(1).mean()
    if clear<.42:print('Restricted:',key,wall,c,clear)
    ratios.append(clear)
print(len(holes),'windows. Min / mean clear area',min(ratios),np.mean(ratios))
assert len(holes)==112 and min(ratios)>.5
