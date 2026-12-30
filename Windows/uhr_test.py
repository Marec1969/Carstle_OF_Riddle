"""Inspect the actual animated Quest mesh at a fixed camera, without touching F5."""
from pathlib import Path
import os,sys,contextlib,tempfile,re,ctypes as C
import numpy as np
from math import atan2,pi
os.chdir(Path(__file__).resolve().parent)
exec(Path('spiel.py').read_text(encoding='utf-8-sig').split('frame(0)\nif test:')[0])
target=root/'Phase01'
target.mkdir(exist_ok=True)
ranges=(root.parent/'Quest/room_ranges.inc').read_text()
def advance(n=1,key=0,slot=0):
    for j in range(n):
        game.tick(.02,0.,0.,0.,0.,key,slot if j==0 else 0,state.ctypes.data)
def measure(tag):
    advance(slot=9)
    seconds=float(Path('windows-point.txt').read_text().split()[-12])
    state[:5]=[.69,4.587,-8.70,0,0]
    shot(str(target/tag))
    for hand,period in [('clockHour',43200),('clockMinute',3600)]:
        a,n,xyz=re.search(r'\{"'+hand+r'",(\d+),(\d+),\{([^}]+)',ranges).groups()
        v=np.frombuffer(sceneBuffer.read(int(n)*28,int(a)*28),dtype=raw.dtype)['p'][:,:3]
        center=np.array([float(i.rstrip('f')) for i in xyz.split(',')])
        src=raw['p'][int(a):int(a)+int(n),:2]-center[:2]
        dst=v[:,:2]-center[:2]
        angle=atan2((src[:,1]*dst[:,0]-src[:,0]*dst[:,1]).sum(),(src*dst).sum())
        err=(angle-2*pi*(seconds+.02)/period+pi)%(2*pi)-pi
        print(tag,hand,round(seconds,3),round(angle*180/pi%360,4),round(err,6))
        assert abs(err)<.0001
    return seconds
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp):
    advance(slot=22)
    a0=measure('UhrStart')
    advance(3000)
    a1=measure('UhrMinute')
    assert abs(a1-a0-60.02)<.002
    advance(slot=8)
    advance(slot=10)
    advance(12000)
    a2=measure('UhrFuenf')
    assert abs(a2-a1-240)<.1
g.terminate()
