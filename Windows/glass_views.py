"""Views taken with the shared Quest world and shader."""
import sys
sys.argv.append('--bilder')
exec(open(__file__.replace('glass_views','phase01_test'),encoding='utf-8-sig').read().split('\nnormal()')[0])
dest=root/'Fenster'
dest.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    step(slot=1)
    wait(270)
    for name,x,y,z,yaw in [
        ('Torzimmer',3.65,1.42,9.3,pi),('Hof',1.25,4.2,6.8,0),
        ('Fassade',3.65,1.52,11.35,0),('Ballsaal',4.35,7.04,9.08,pi),
        ('Turm',8.67,1.51,9.62,pi+.3927),('Vorrat',-6.9,1.38,-1.25,-pi/2),
        ('Hofseite',-1.25,4.16,4.72,pi),('Nord',1.25,4.2,-8.95,0)]:
        preview['state'][:]=s
        preview['state'][:5]=x,y,z,yaw,0
        preview['shot'](str(dest/name))
preview['g'].terminate()
