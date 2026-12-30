"""Views taken with the shared Quest world and shader."""
import sys
sys.argv.append('--bilder')
exec(open(__file__.replace('op_test','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'OP'
dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    step(slot=33)
    wait(45)
    assert abs(s[0]-7.24)<.02,s[:5]
    shot('OP')
    # The hem lies over the knees. Check actual positions from the packed APK.
    import re
    ranges=(root.parent/'Quest/room_ranges.inc').read_text()
    def points(region):
        match=re.search(r'\{"live'+region+r'6",(\d+),(\d+),',ranges)
        first,count=map(int,match.groups())
        return preview['raw']['p'][first:first+count,:3]
    body=points('Body')
    hem=body[abs(body[:,2]+2.464)<.002]
    assert len(hem)>20 and np.ptp(hem[:,1])<.255 and np.ptp(hem[:,0])<.39
    assert np.allclose(points('Head')[:,0].mean(),8.72,atol=.04)
    # Hair must stay behind the plane of the face in the OP.
    hair=points('Braids')
    assert hair[:,1].max() < -2.19
    # No leg or sock may sample the reserved gown panel.
    legs=preview['raw']['p']
    first,count=map(int,re.search(r'\{"liveLegs6",(\d+),(\d+),',ranges).groups())
    assert legs[first:first+count,3].max()<1
    assert np.isfinite(body).all()
    print('OP hem width and height in metres:',np.ptp(hem,axis=0))
    for b in (-4.33,-2.9):
        walk(7.5,b)
        for _ in range(90):step(x=cos(s[3]),z=-sin(s[3]))
        assert 8.00<s[0]<8.08,s[:5]
    step(slot=33)
    walk(7.55,-2.95)
    walk(7.55,-.7)
    walk(8,-.52)
    walk(8,.58)
    for name,x,y,z,yaw,pitch in [
        ('Gesamt',7.46,-1.47,-1.61,-.77,-.36),
        ('Kopf',8.37,-1.48,-2.87,-.47,-.77),
        ('Bett',7.29,-1.62,-2.44,-1.22,-.38),
        ('Lina',8.05,-1.46,-3.28,-1.19,-.79),
        ('Eingang',8,-1.58,-5.27,3.14159,-.22),
        ('Boden',7.25,-2.94,-1.45,-.84,.22),
        ('Labor',-.59,-1.59,-8,pi/2,-.18),
        ('Werkbank',-2.8,-1.73,-8.05,pi,-.34)]:
        preview['state'][:]=s
        preview['state'][:5]=x,y,z,yaw,pitch
        preview['shot'](str(dest/name))
    # Read only the 3D viewport, excluding the desktop key legend.
    for title,pose in [('Lina-OP',(7.61,-.94,-2.62,-1.30,-.803)),
                       ('Lina-Nah',(7.82,-1.03,-2.53,-1.16,-.835)),
                       ('Lina-Portrait',(8.46,-1.47,-3.04,-.58,-.91)),
                       ('Lina-Perspektive',(7.91,-.97,-2.61,-1.20,-.94)),
                       ('Lina-Draufsicht',(8.15,-.80,-2.76,-1.30,-1.15)),
                       ('Lina-Seite',(7.41,-1.18,-2.54,-1.28,-.61)),
                       ('Lina-Liege',(7.76,-.85,-2.38,-1.05,-.86))]:
        preview['state'][:5]=pose
        preview['render']()
        w,h=preview['g'].get_framebuffer_size(preview['window'])
        bar=preview['bar']
        pixels=C.create_string_buffer(w*(h-bar)*4)
        C.windll.opengl32.glReadPixels(0,bar,w,h-bar,0x1908,0x1401,pixels)
        Image=preview['Image']
        im=Image.frombytes('RGBA',(w,h-bar),pixels.raw).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        im.convert('RGB').save(dest/(title+'.png'))
preview['g'].terminate()
