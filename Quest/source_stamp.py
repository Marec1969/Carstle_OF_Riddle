"""Bind the desktop debug adapter to the exact sources of a Quest APK."""
from pathlib import Path
from hashlib import sha256
def stamp():
    base=Path(__file__).resolve().parent
    inputs=[p for ext in ('*.h','*.inc','*.cpp','*.py','*.xml') for p in base.glob(ext)]
    inputs+=list((base.parent/'Spielwelt').glob('*.py'))
    inputs.extend((base/'Figuren').glob('*-Entwurf-01.png'))
    inputs.append(base.parent/'Konstruktionspläne/Zimmer/raeume.json')
    inputs.extend(p for p in (base/'assets').iterdir() if p.name not in ('world.bin','ziehen.png','finn.pcm'))
    inputs.extend(base/'Figuren'/name for name in ('Lina.npz','Lina-Textur.png'))
    inputs.append(base.parent/'Storybook.md')
    digest=sha256()
    for p in sorted(inputs):
        digest.update(p.relative_to(base.parent).as_posix().encode())
        digest.update(sha256(p.read_bytes()).digest())
    return digest.hexdigest()
