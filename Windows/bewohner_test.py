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
review=Image.new('RGB',(3*206,7*206))

for i,(name,heading,head,depth,height,distance) in enumerate(views):
    if i in (1,3,6):assert game.start(), 'reset resident paths'
    tag='liveSheet4' if i==4 else 'liveHead'+str(i)
    start,count,pivot=ranges[tag]
    ids=allFaces[:,0]
    active=np.zeros(len(ids),bool)
    for k,(first,n,_) in ranges.items():
        if k.endswith(str(i)):active|=(ids>=first)&(ids<first+n)
    mesh=ctx.vertex_array(p,[(sceneBuffer,'3f 2f 3f2 1f2','position','uv','normal','shade')],ctx.buffer(allFaces[active].tobytes()))
    center=pivot.copy()
    if i==6:center[2]+=.091
    else:center[1]-=.091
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
    offsets=[]
    lifts=[]
    for j in range(120):
        angle=.98*sin(2*pi*j/100)
        state[:3]=pivot+(1.0 if i==0 else 1.62)*(forward*cos(angle)+side*sin(angle))+[0,.34*cos(2*pi*j/100),0]
        if j>=100:state[:3]=pivot-forward*2
        if i==0 and j>=100:state[:3]=pivot+forward
        state[13]=10+i*8+j/20
        game.animateRooms(state.ctypes.data,upload)
        pos=positions(start,count)
        assert np.isfinite(pos).all()
        delta=pos[marker]-rest[marker]
        if i==4:
            # Remove the sheet's lateral drift using the crown as a reference.
            crown=rest[:,1].argmax()
            delta-=pos[crown]-rest[crown]
        offsets.append(delta@side)
        if i!=4:
            a,n,_=ranges['liveBody'+str(i)]
            body=positions(a,n)
            lifts.append((body[:,1]-raw['p'][a:a+n,1]).max()+(body[:,1]-raw['p'][a:a+n,1]).min())
            if i in (1,3,6):
                a,n,_=ranges["liveLegs"+str(i)]
                body=positions(a,n)
            if i in (1,2,3,5,6):
                feet=np.ones(len(body),bool) if i==6 else body[:,1]<pivot[1]-.9
                assert np.allclose(body[feet],raw['p'][a:a+n,:3][feet],atol=2e-6,rtol=0)
        else:lifts.append(pos[:,1].max())
        im=view(0,0)
        if j in (25,75,119):review.paste(im.resize((206,206)),((25,75,119).index(j)*206,i*206))
        frames.append(im)
    print(name, np.round(np.array(offsets)[[25,75,-1]],3),round(float(np.ptp(lifts)),4),flush=True)
    assert np.ptp(lifts)>.006
    if i==6:
        assert np.max(np.abs(offsets))<.0001
    else:assert offsets[25]>.02 and offsets[75]<-.02 and abs(offsets[-1])<.017
    if '--preview' in sys.argv:
        frames[0].save(folder/(name+'-Bewegung.webp'),save_all=True,append_images=frames[1:],duration=50,loop=0,quality=84,method=2)
    mesh.release()
review.save(folder/'Blickkontakt.jpg',quality=96)
if '--preview' in sys.argv:
    (folder/'Bewegung.html').write_text("""<!doctype html><html lang="de"><meta charset=utf-8><title>Blickkontakt · Burg Falkenstein</title>
<style>body{background:#211e20;color:#eddfca;text-align:center;font:17px system-ui}main{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}figure{margin:0}img{width:min(360px,92vw,37vh);border-radius:8px}figcaption{padding:5px}</style>
<h2>Blickkontakt in Burg Falkenstein</h2><p>Die Spielfigur bewegt sich zur Seite und tritt dann hinter die Bewohner. Die Kamera bleibt stehen.</p><main>"""+''.join(f'<figure><img src="{n}-Bewegung.webp"><figcaption>{n.replace("ae","ä")}</figcaption></figure>' for n,*_ in views)+'</main></html>',encoding='utf-8')
g.terminate()
