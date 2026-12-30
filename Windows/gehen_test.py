"""Exercise the actual Quest vertex updates and capture a fixed-camera animation review."""
from pathlib import Path
import os, re
os.chdir(Path(__file__).resolve().parent)
source=Path('figurenansicht.py').read_text(encoding='utf-8')
exec(source.split('i=int(sys.argv')[0])
ranges={}
for tag,start,count,xyz in re.findall(r'\{"(live\w+)",(\d+),(\d+),\{([^}]+)',(root.parent/'Quest/room_ranges.inc').read_text()):
    ranges[tag]=(int(start),int(count),np.array([float(v.strip('f')) for v in xyz.split(',')]))
with open('assets/world.bin','rb') as f:
    f.seek(29*8+4+20*sum(k for _,k in headers)+4+raw.nbytes+4*sum(k for k,_ in headers[:3]))
    allFaces=np.frombuffer(f.read(4*headers[3][0]),'<u4').reshape(-1,3)
exec(source[source.index('def capture'):source.index('room=view(')])
review=Image.new('RGB',(5*212,2*212))

for i,(name,heading,head,depth,height,distance) in enumerate(views):
    if i not in (1,3):continue
    assert game.start(), 'reset resident paths'
    tag='liveSheet4' if i==4 else 'liveHead'+str(i)
    start,count,pivot=ranges[tag]
    ids=allFaces[:,0]
    active=np.zeros(len(ids),bool)
    for k,(first,n,_) in ranges.items():
        if k.endswith(str(i)):active|=(ids>=first)&(ids<first+n)
    mesh=ctx.vertex_array(p,[(sceneBuffer,'3f 2f 3f2 1f2','position','uv','normal','shade')],ctx.buffer(allFaces[active].tobytes()))
    center=pivot.copy()
    center[1]-=.091
    height=.78 if i!=4 else .95
    W=H=384
    frames=[]
    forward=np.array([sin(heading),0,cos(heading)])
    side=np.array([cos(heading),0,-sin(heading)])
    rest=raw['p'][start:start+count,:3]
    face=(rest-pivot)@forward
    marker=np.where(rest[:,1]>pivot[1]-.06,face,-100).argmax()
    def positions(a,n):
        return np.frombuffer(sceneBuffer.read(n*28,a*28),raw.dtype)['p'][:,:3].copy()
    height=[2.19,1.96,1.73][(1,3).index(i)]
    row=(1,3).index(i)
    floor=5.6
    a,n,_=ranges['liveLegs'+str(i)]
    r=raw['p'][a:a+n,:3]
    sideSign=(r-pivot)@side
    soles=[(sideSign*s>0)&(r[:,1]<floor+.046) for s in (-1,1)]
    history=[]
    # Stand clear of the route, then follow the figure with the review camera.
    state[:3]=[(3.8,7.1,7.2),(8,7.1,.42),(-2.2,-1.7,-8)][row]
    for j in range(650):
        state[13]=100+i*60+j/16
        game.animateRooms(state.ctypes.data,upload)
        legs=positions(a,n)
        feet=np.array([legs[mask].mean(0) for mask in soles])
        history.append(feet)
        center=feet.mean(0)
        center[1]=floor+height*.45
        if j in (0,124,165,216,265):
            im=view([-147,-139,71][row]-heading*180/pi,-.09)
            review.paste(im.resize((212,212)),((0,124,165,216,265).index(j)*212,row*212))
        if 96<=j<288 and '--preview' in sys.argv:
            frames.append(view([-147,-139,71][row]-heading*180/pi,-.09))
    history=np.array(history)
    print(name,history.min((0,1)),history.max((0,1)),np.ptp(history[:,:,1],axis=0),flush=True)
    assert np.isfinite(history).all()
    assert np.ptp(history[:,:,1],axis=0).min()>.048
    assert np.ptp(history.mean(1),axis=0).max()>1.85
    assert np.linalg.norm(np.diff(history,axis=0),axis=2).min(axis=1).max()<.0001
    if frames:frames[0].save(folder/(name+'-Gehen.webp'),save_all=True,append_images=frames[1:],duration=62,loop=0,quality=85,method=2)
    mesh.release()
review.save(folder/'Schritte.jpg',quality=95)
g.terminate()
