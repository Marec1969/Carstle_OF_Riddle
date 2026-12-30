"""Export contiguous VrApi seconds of the running game, never other applications."""
import csv
import os
from pathlib import Path
import re
import subprocess
import sys
import numpy as np

adb=Path(os.environ["LOCALAPPDATA"])/"Android/Sdk/platform-tools/adb.exe"
package="de.castleofriddles.aussen"
def device(*args):
    return subprocess.check_output([adb,*args],text=True,encoding="utf-8",errors="replace").strip()

name=sys.argv[1]
seconds=int(sys.argv[2]) if len(sys.argv)>2 else 60
if not re.fullmatch(r"[a-zA-Z0-9_-]+",name) or seconds<1:
    raise ValueError("Provide a short run name and positive duration")
pid=device("shell","pidof",package)
if not pid.isdigit():raise RuntimeError("Start the game first")
version=re.search(r"versionName=([^\s]+)",device("shell","dumpsys","package",package))[1]
lines=device("logcat","-d","--pid="+pid,"-s","VrApi:I","BurgVR:I").splitlines()
rows=[]
last=None
for line in lines:
    if "BurgVR" in line and "Session " in line:
        rows.clear()
        last=None
    match=re.search(r"^(\d+-\d+) (\d\d):(\d\d):(\d\d)\.\d+.*FPS=(\d+)/(\d+),.*?Stale=(\d+),.*?App=([\d.]+)ms",line)
    if not match:continue
    day,h,m,s,fps,hz,stale,ms=match.groups()
    t=int(h)*3600+int(m)*60+int(s)
    if last is not None and (t-last)%86400!=1:rows.clear()
    rows.append([version,day,f"{h}:{m}:{s}",int(fps),int(hz),int(stale),float(ms)])
    last=t
if len(rows)<seconds:raise RuntimeError(f"Only {len(rows)} contiguous seconds available")
rows=rows[-seconds:]
out=Path(__file__).parent/"Messungen"
out.mkdir(exist_ok=True)
with (out/(name+".csv")).open("w",newline="",encoding="utf-8") as file:
    writer=csv.writer(file)
    writer.writerow(["version","date","time","fps","hz","stale","app_ms"])
    writer.writerows(rows)
fps,hz,stale,ms=np.array([r[3:] for r in rows]).T
print(version,rows[0][2],rows[-1][2],len(rows),"s")
print("fps mean/min/max",fps.mean(),fps.min(),fps.max(),"stale",stale.sum())
print("App mean/p95/max (per-second samples)",ms.mean(),np.percentile(ms,95),ms.max())
