"""Deterministic Quest diffuse and relief atlas for material 3. No runtime generation."""
import numpy as np
from PIL import Image

(WALL, WINDOW, PORTAL, GRANITE, LIMESTONE, SLATE, BASALT, CLAY,
 IVORY, VERDE, COURSES, LOAM, OAK, ASH, WALNUT, BEECH) = range(-40,-24)
COLORS = [
    (168,158,142),(239,190,126),(216,130,86),(116,119,116),
    (231,207,157),(101,121,125),(104,100,98),(201,99,60),
    (241,233,211),(49,86,87),(174,163,145),(150,111,70),
    (169,107,59),(212,164,103),(126,68,46),(198,125,77)]
N=512
# Small constant swatches in the unused intersections of the atlas gutters.
SILVER,EMERALD,RUBY,TURQUOISE,OPAL,PEARL,ROSE=range(-50,-43)
JEWELS={
    SILVER:(1,1,(204,195,173)), EMERALD:(2,1,(9,193,85)),
    RUBY:(3,1,(242,13,38)), TURQUOISE:(1,2,(19,221,202)),
    OPAL:(2,2,(225,226,194)), PEARL:(3,2,(206,216,248)),
    ROSE:(1,3,(253,155,164)),
}

def bake(target):
    rng=np.random.default_rng(815)
    def noise(h,w=None):
        data=rng.standard_normal((h,w or h)).astype('f')
        return np.asarray(Image.fromarray(data).resize((N,N),Image.Resampling.BICUBIC))
    y,x=np.mgrid[:N,:N].astype('f')
    diffuse,normal=[Image.new('RGB',(N*4,N*4)) for _ in range(2)]
    for slot,color in enumerate(COLORS):
        m=WALL+slot
        cloud,grain,dust=noise(6),noise(75),noise(N)
        field=cloud*.043+noise(24)*.039+grain*.047+dust*.043
        height=grain*.24+cloud+noise(30)*.53+dust*.042
        tint=0
        if m==WALL:
            tint=(cloud*4+noise(4)*5)[:,:,None]*np.array([1,.25,-.78])
        if m==COURSES:
            # 6.4 m by 3.2 m, uneven beds with staggered perpendicular joints.
            yy=(y+noise(9)*1.12+grain*.54+5*np.sin(y*.038))/42
            row=np.floor(yy).astype(int)
            offset=(np.arange(14)%2)*.5+rng.uniform(-.13,.13,14)
            xx=(x+noise(8)*1.5+grain*.62+noise(4)*5)/47+offset[row]
            stones=(row,np.floor(xx).astype(int))
            tint=rng.uniform(-9,11,(14,14))[stones][:,:,None]*np.array([1,.22,-.7])
            seam=np.minimum(abs(xx-xx.round()),abs(yy-yy.round()))
            depth=np.clip(1-seam*20,0,1)
            field+=rng.uniform(-.11,.11,(14,14))[stones]-.34*depth
            height-=depth*1.6
        elif m in (WINDOW,PORTAL,SLATE):
            field+=.028*np.sin(y*.57+cloud*3+grain*.35)+noise(165,7)*.036
        elif m in (IVORY,VERDE):
            vein=np.exp(-abs(cloud+.45*noise(13)+.15*noise(43)+grain*.045)*26)
            field=field*.48+vein*(-.31 if m==IVORY else .64)
            height*=.18
        elif m in (GRANITE,BASALT):
            field+=np.clip(noise(198)*.145,-.31,.38)
        elif m>=OAK:
            rings=y*.74+noise(7,3)*2.1+noise(20,4)*.69
            field=.065*noise(91,5)+.047*noise(206,13)+.033*dust-.103*np.cos(rings)**8+.033*cloud
            height=.08*noise(108,6)+field*.33
        rgb=(np.array(color)+tint)*(1+field[:,:,None])
        dy,dx=np.gradient(height)
        n=np.stack((-dx,-dy,np.ones_like(dx)),axis=-1)
        n/=np.linalg.norm(n,axis=-1,keepdims=True)
        for im,data in ((diffuse,rgb),(normal,128+127*n)):
            im.paste(Image.fromarray(np.clip(data,0,255).astype('uint8')),((slot%4)*N,(slot//4)*N))
    for col,row,rgb in JEWELS.values():
        bounds=(N*col-8,N*row-8,N*col+8,N*row+8)
        diffuse.paste(rgb,bounds)
        normal.paste((128,128,255),bounds)
    import lina_costume
    # Lina uses a portrait inset in the beech tile and palette in its gutter.
    model=np.load(target.parent/'Figuren'/'Lina.npz')['vertices']
    for i,c in enumerate(np.unique(model[:,4]).astype(int)):
        x=1600+24*i
        pigments={0xe6a684:(236,135,118),0xf3bfa8:(242,147,123),0x33515b:(28,66,103),
                  0x356365:(32,94,112),0xb7b892:(220,155,73),0xefd9af:(207,158,138)}
        diffuse.paste(pigments.get(int(c),(c>>16,(c>>8)&255,c&255)),(x-8,8,x+8,24))
        normal.paste((128,128,255),(x-8,8,x+8,24))
    portrait=Image.open(target.parent/'Figuren'/'Lina-Textur.png').convert('RGB')
    diffuse.paste(lina_costume.portrait(portrait.resize((192,192),Image.Resampling.LANCZOS)),(1824,1568))
    normal.paste((128,128,255),(1824,1568,2016,1760))
    from residents import atlas
    diffuse,normal=atlas(target,diffuse,normal)
    for im,name in ((diffuse,'ashlar.jpg'),(normal,'ashlar_n.jpg')):
        im.save(target/name,quality=95,subsampling=0)

def patch(m,a,c,width,height):
    # Guard bands keep the sampling footprint off neighbouring materials.
    key=(a[0]+c[0])*7.21+(a[1]+c[1])*9.13+(a[2]+c[2])*4.39
    if m==COURSES:
        w,h=min(.91,width/6.4),min(.91,height/3.2)
    else:
        span=3.1 if m>=OAK else 1.15
        w=min(.82,max(.055,width/span))
        h=min(.82,max(.055,height/.94))
    slot=m-WALL
    u=slot%4+.045+(.91-w)*(key%1)
    v=slot//4+.045+(.91-h)*((key*1.73)%1)
    if m==BEECH:
        v=3.49+(v-3)*.5
        h*=.5
    return u/4,v/4,w/4,h/4
