"""Plan-derived windows and clear glass for the shared Quest mesh."""
from math import sin,cos,pi
import numpy as np
from reveals import cut
from masonry import WINDOW, OPAL, SILVER

def openings(rooms):
    for key,room in rooms.items():
        a=-room['wing']*pi/2
        for wall in ('outer','court'):
            for offset in room[wall]:
                x=room['left']-offset
                z=10.075 if wall=='outer' else 5.89
                y=1.4+room['floor']*2.8
                yield key,wall,(x*cos(a)-z*sin(a),y,x*sin(a)+z*cos(a)),a,.245,.55,.215
    for wing in range(4):
        a=-wing*pi/2
        for t in (pi/8,3*pi/8):
            b=a-t
            for y in (1.48,4.28,7.08,10.5):
                yield 'tower','slit',(8*(cos(a)-sin(a))-2.4*sin(b),y,8*(sin(a)+cos(a))+2.4*cos(b)),b,.081,.575,.29

def basis(a):
    return np.array([[cos(a),0,sin(a)],[0,1,0],[-sin(a),0,cos(a)]],dtype='f4')

def carve(mesh,holes):
    # Fast broad phase, then cut only intersecting triangles in window coordinates.
    tri=np.frombuffer(mesh,'<f4').reshape(-1,3,9)
    pos=tri[:,:,:3]
    lo,hi=pos.min(1),pos.max(1)
    ids=np.flatnonzero((hi[:,1]>.8)&(lo[:,1]<11.2)&(lo[:,0]<11)&(hi[:,0]>-11)&(lo[:,2]<11)&(hi[:,2]>-11))
    rest=np.ones(len(tri),bool)
    rest[ids]=False
    work=tri[ids].copy()
    low,high=lo[ids],hi[ids]
    for _,_,center,a,w,h,d in holes:
        local=basis(a)
        r=np.array([w,h,d],dtype='f4')
        margin=r@abs(local)
        subset=np.all((high>center-margin)&(low<center+margin),axis=1)
        if not subset.any():continue
        chunk=work[subset]
        chunk[:,:,:3]=(chunk[:,:,:3]-center)@local.T
        chunk=np.frombuffer(cut(chunk.tobytes(),-r,r),'<f4').reshape(-1,3,9).copy()
        chunk[:,:,:3]=chunk[:,:,:3]@local+center
        work=np.concatenate((work[~subset],chunk))
        low=np.concatenate((low[~subset],chunk[:,:,:3].min(1)))
        high=np.concatenate((high[~subset],chunk[:,:,:3].max(1)))
    return bytearray(tri[rest].tobytes()+work.tobytes())

def glaze(rooms,batches,q,root):
    holes=list(openings(rooms))
    for mat in (0,3):
        batches[mat]=carve(batches[mat],holes)
    panes=[]
    for key,wall,center,a,w,h,d in holes:
        axes=basis(a)
        def point(x,y,z):
            return tuple(np.array((x,y,z))@axes+center)
        def face(m,points,tone):
            q(m,*(point(*p) for p in points),.21,.43,tone)
        # Recessed sandstone returns, including the inner and outer tower shells.
        depth=.233 if wall=='slit' else .19 if wall=='outer' else .16
        for s in (-1,1):
            face(WINDOW,[(s*w,-h,-depth),(s*w,h,-depth),(s*w,h,depth),(s*w,-h,depth)],.94)
            face(WINDOW,[(-w,s*h,-depth),(w,s*h,-depth),(w,s*h,depth),(-w,s*h,depth)],1.26 if s<0 else .87)
        if key=='R2':continue
        # A clear centre with cool bevels and broken, grazing highlights.
        # Avoid blended layers and moving screen-space patterns in stereo.
        for s in (-1,1):
            face(OPAL,[(s*w,-h,0),(s*(w-.009),-h,.006),(s*(w-.009),h,.006),(s*w,h,0)],.82)
            face(SILVER,[(-w,s*h,0),(w,s*h,0),(w,s*(h-.012),.006),(-w,s*(h-.012),.006)],1.15)
            if wall!='slit':
                x=s*(w-.015)
                face(OPAL,[(x,s*.11,0),(x-s*.011,s*.14,0),(x-s*.07,s*.27,0),(x-s*.066,s*.275,0)],.84)
        corners=[point(x,y,0) for x,y in [(-w,-h),(w,-h),(w,h),(-w,h)]]
        for indices in [(0,1,2),(0,2,3)]:
            panes.append('{'+','.join('{%.6ff,%.6ff,%.6ff}'%corners[i] for i in indices)+'},')
    (root/'panes.inc').write_text('\n'.join(panes)+'\n',encoding='ascii')
