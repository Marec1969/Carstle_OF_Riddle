"""Cut openings through the baked masonry while retaining UVs and shading."""
import numpy as np

def cut(mesh,lo,hi):
    # Split intersecting triangles at the six planes of the reveal.
    # Retain normals, tone and UVs along every clipped edge.
    tri=np.frombuffer(mesh,'<f4').reshape(-1,3,9)
    pos=tri[:,:,:3]
    mask=((pos.max(1)>lo)&(pos.min(1)<hi)).all(axis=1)
    if not mask.any():return mesh
    extra=[]
    for t in tri[mask]:
        poly=list(t)
        for axis in (0,2,1):
            for bound,sign in ((lo[axis],-1),(hi[axis],1)):
                outside,inside=[],[]
                for j,p in enumerate(poly):
                    prev=poly[j-1]
                    a=(p[axis]-bound)*sign
                    b=(prev[axis]-bound)*sign
                    if (a>0)!=(b>0):
                        mid=p+(prev-p)*(a/(a-b))
                        outside.append(mid)
                        inside.append(mid)
                    (outside if a>0 else inside).append(p)
                for k in range(2,len(outside)):
                    extra.extend((outside[0],outside[k-1],outside[k]))
                poly=inside
                if not poly:break
            if not poly:break
    return bytearray(tri[~mask].tobytes()+np.asarray(extra,'<f4').tobytes())
