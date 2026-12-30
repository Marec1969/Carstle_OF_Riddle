"""Sample the shared Quest stable animation via the debug adapter."""
from pathlib import Path
import ctypes as C,numpy as np,re,os
os.chdir(Path(__file__).resolve().parent)
dll=C.CDLL(str(Path('questpreview.dll').resolve()))
assert dll.start()
names={int(i)*28:n for n,i in re.findall(r'\{"(horse\w+)",(\d+),',Path('../Quest/room_ranges.inc').read_text())}
data={}
Upload=C.CFUNCTYPE(None,C.c_size_t,C.c_size_t,C.c_void_p)
@Upload
def record(offset,size,ptr):
 if offset in names:
  arr=np.frombuffer(C.string_at(ptr,size),dtype='f4').reshape(-1,7)[:,:3]
  data.setdefault(names[offset],[]).append(arr)
dll.animateRooms.argtypes=[C.c_void_p,Upload]
view=np.zeros(508,dtype='f4')
view[:3]=[5.5,1.52,-4.13]
path={}
gaps=[[],[]]
for i in range(241):
 view[13]=i*.05
 data.clear()
 dll.animateRooms(view.ctypes.data,record)
 assert len(data)==8
 for k in range(2):
  head=np.vstack(data['horseHead'+str(k)]).mean(0)
  chin=np.vstack(data['horseJaw'+str(k)]).mean(0)
  gaps[k].append(np.linalg.norm(head-chin))
 for name,v in data.items():
  values=np.vstack(v)
  assert np.isfinite(values).all()
  path.setdefault(name,[]).append(np.array([values.mean(0),values.min(0),values.max(0)]))
for name,steps in path.items():
 a=np.array(steps)
 print(name,'span',np.ptp(a[:,0],axis=0).round(3),'min',a[:,1].min(0).round(3),'max',a[:,2].max(0).round(3))
 if 'Tail' in name:assert np.ptp(a[:,0,2])>.08
 if 'Head' in name:assert np.ptp(a[:,0,1])>.09 and np.ptp(a[:,0,2])>.09
 if 'Jaw' in name:assert a[:,1,1].min()>1.21

for gap in gaps:assert np.ptp(gap)>.01, np.ptp(gap)
for k in range(2):
 tail=np.array(path['horseTail'+str(k)])
 assert tail[:,1,2].min()>-5.22 and tail[:,2,2].max()<-3.08
assert not np.allclose(gaps[0],gaps[1])
print('R7: independent head turns, nods, chewing, tail motion and fence clearance passed.')
