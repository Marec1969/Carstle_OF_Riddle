"""Native Quest 2 scene build. The desktop preview only consumes the signed APK."""
from pathlib import Path
import os,runpy,sys
quest=Path(__file__).resolve().parent
os.chdir(quest)
shared=quest.parent/'Spielwelt'
sys.path.insert(0,str(shared))
runpy.run_path(str(shared/'world.py'),run_name='__main__')
