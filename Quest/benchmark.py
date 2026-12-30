"""Compile and run the actual GLES renderer in a Quest pbuffer, without OpenXR.
Run after world.py. Close the game first. Requires one connected Quest.
"""
from pathlib import Path
import os, re, subprocess, sys
import numpy as np

os.chdir(Path(__file__).parent)
cache=Path(os.environ["LOCALAPPDATA"])/"BurgVR"
adb=cache.parent/"Android/Sdk/platform-tools/adb.exe"
ndk=cache/"android-ndk-r27c"
clang=ndk/"toolchains/llvm/prebuilt/windows-x86_64/bin/clang.exe"
exe=cache/"burgbench"
name=sys.argv[1]
assert re.fullmatch(r'[A-Za-z0-9_-]+',name)
subprocess.run([clang,"--target=aarch64-linux-android30","-std=c++17","-O3","-I",
    ndk/"sources/android/native_app_glue","-I",cache/"prefab/modules/headers/include",
    *(["-DBURG_PARTY_TEST"] if "--party" in sys.argv else ["-DBURG_OSKAR_TEST"] if "--oskar" in sys.argv else ["-DBURG_PULL_TEST"] if "--pull" in sys.argv else ["-DBURG_HAND_TEST"] if "--hands" in sys.argv else []),"bench.cpp","-landroid","-ljnigraphics","-lEGL","-lGLESv3","-llog","-lm",
    "-lc++_static","-lc++abi","-o",exe],check=True)
def device(*args):
    return subprocess.check_output([adb,*args],text=True).strip()
if subprocess.run([adb,"shell","pidof","de.castleofriddles.aussen"],capture_output=True).returncode==0:
    raise RuntimeError("Close Burg am Graben before the offscreen test")
tmp=device("shell","mktemp -d /data/local/tmp/burgbench.XXXXXX")
if not re.fullmatch(r'/data/local/tmp/burgbench\.[a-zA-Z0-9]{6}',tmp):
    raise RuntimeError(tmp)
try:
    device("push",exe,tmp+"/burgbench")
    device("push","assets",tmp+"/assets")
    csv=device("shell",f"cd {tmp} && chmod 700 burgbench && ./burgbench")
    device("pull",tmp+"/views.rgba",cache/(name+".rgba"))
finally:
    device("shell",f"cd {tmp} && rm -f burgbench views.rgba assets/* && rmdir assets && cd .. && rmdir {tmp}")
rows=csv.splitlines()
assert rows[0]=="pass,view,frame,ms" and len(rows)==865
out=Path("Messungen")
out.mkdir(exist_ok=True)
(out/(name+".csv")).write_text(csv+"\n",encoding="utf-8")
data=np.genfromtxt(rows[1:],delimiter=",",dtype=None,encoding="utf-8",names="run,view,frame,ms")
for label in [*np.unique(data["view"]),"Gesamt"]:
    a=data["ms"] if label=="Gesamt" else data["ms"][data["view"]==label]
    print(label,"median / p95",np.percentile(a,[50,95]).round(2))
