"""Build the standalone arm64 NativeActivity with the Android SDK, NDK and OpenXR loader."""
import os
import argparse
import sys
parser=argparse.ArgumentParser()
parser.add_argument('--no-debug',action='store_true',help='Compile a control build without the development menu or checkpoints')
development=not parser.parse_args().no_debug
from pathlib import Path
import subprocess
import zipfile

os.chdir(Path(__file__).parent)
cache = Path(os.environ["LOCALAPPDATA"]) / "BurgVR"
sdk = Path(os.environ["LOCALAPPDATA"]) / "Android/Sdk"
tools = sdk / "build-tools/36.0.0"
ndk = cache / "android-ndk-r27c"
clang = ndk / "toolchains/llvm/prebuilt/windows-x86_64/bin/clang.exe"
glue = ndk / "sources/android/native_app_glue"
loader = cache / "jni/arm64-v8a"
target = "--target=aarch64-linux-android30"

def run(*args):
    subprocess.run([str(x) for x in args], check=True)

run(sys.executable,Path('../Konstruktionspläne/Zimmer/plaene.py'))
run(sys.executable,Path('../Konstruktionspläne/Zimmer/keller.py'))
run(sys.executable,'storybook.py')
run(sys.executable,'world.py')
run(clang,target,"-O3","-fPIC","-c",glue/"android_native_app_glue.c","-o",cache/"glue.o")
run(clang,target,"-std=c++17",*(["-DBURG_DEBUG"] if development else []),"-O3","-Wall","-fPIC","-shared","-I",glue,"-I",cache/"prefab/modules/headers/include",
    "main.cpp",cache/"glue.o","-L",loader,"-lopenxr_loader","-landroid","-ljnigraphics","-lEGL","-lGLESv3","-llog","-laaudio","-lm",
    "-lc++_static","-lc++abi","-Wl,-z,defs","-Wl,-z,max-page-size=16384","-o",cache/"libburg.so")
apk=cache/"unsigned.apk"
run(tools/"aapt2.exe","link","--manifest","AndroidManifest.xml","-I",sdk/"platforms/android-36/android.jar","-o",apk)
with zipfile.ZipFile(apk,"a") as z:
    for lib in [cache/"libburg.so",loader/"libopenxr_loader.so"]:
        z.write(lib,"lib/arm64-v8a/"+lib.name)
    from entry_text import captions
    captions(z)
    if development:
        from source_stamp import stamp
        z.writestr('assets/quest-source.txt',stamp())
        from debug_panel import panels
        panels(cache)
        for key in ('menu','saved','loaded','error','missing','help','upper','treasury','patrol','dive',*(f'sound{i}' for i in range(6)),*(f'home{i}' for i in range(8))):
            name='dev_'+key+'.png'
            z.write(cache/name,'assets/'+name)
    for asset in Path("assets").iterdir():
        if asset.name in ("ziehen.png","finn.pcm"):continue  # archived pose and voice
        if asset.name in ('world.vert','world.frag'):
            import re
            code=asset.read_text(encoding="utf-8")
            code=re.sub(r'// DEV_BEGIN.*?// DEV_END',lambda m:m.group(0) if development else "",code,flags=re.S)
            z.writestr(asset.as_posix(),code)
            continue
        z.write(asset,asset.as_posix(),compress_type=zipfile.ZIP_DEFLATED if asset.suffix==".bin" else 0)
run(tools/"zipalign.exe","-f","-p","4",apk,cache/"aligned.apk")
output=Path("Burg-am-Graben.apk") if development else cache/"Burg-ohne-Debug.apk"
key=cache/"burg-debug.jks"
if not key.exists():
    run("keytool","-genkeypair","-keystore",key,"-storepass","android","-alias","burg","-keypass","android","-keyalg","RSA","-validity","3650","-dname","CN=Burg Test")
run(tools/"apksigner.bat","sign","--ks",key,"--ks-pass","pass:android","--out",output,cache/"aligned.apk")
run(tools/"apksigner.bat","verify",output)

