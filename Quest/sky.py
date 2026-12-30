"""Bake the daylight gradient, cloud shapes and remote ridgelines into a sky texture."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

width, height = 3072, 1536
rng = np.random.default_rng(18)
angle = ((np.arange(width) + .5) / width - .59) * (2 * np.pi)
elevation = (.5 - (np.arange(height)[:, None] + .5) / height) * np.pi
up = np.sin(elevation)
east = np.cos(elevation) * np.sin(angle)
north = np.cos(elevation) * np.cos(angle)

def smooth(low, high, value):
    fraction = np.clip((value-low)/(high-low), 0, 1)
    return fraction**2 * (3 - 2*fraction)

def mix(first, second, factor):
    return first + (np.asarray(second)-first) * factor[..., None]

def noise(x, z):
    samples = rng.normal(size=(128,128))
    return map_coordinates(samples, [x,z], order=2, mode="grid-wrap")

# Project the cloud field onto a horizontal layer without a longitude seam.
horizon = np.array([250.,197.,143.])
sky = mix(horizon, [139.,157.,179.], smooth(-.05,.41,up))
sky = mix(sky, [50.,78.,124.], smooth(.20,1.,up))
sun = np.clip(.513*east+.38*up+.77*north,0,1)
sky = sky + sun[...,None]**12 * [98,53,14]
x = east / np.maximum(up,.065)
z = north / np.maximum(up,.065)
density = sum(noise(x*f,z*f)*weight for f,weight in [(1.4,.85),(3,.43),(6,.23),(13,.11)])
coverage = smooth(.18,1.,density) * smooth(.035,.24,up)
cloud = mix(np.array([184.,167.,171.]),[255.,222.,169.],smooth(.1,1.8,density+.6*sun))
sky = mix(sky,cloud,coverage*.93)
sky = mix(sky,[255.,249.,212.],smooth(.985,.9997,sun))
sky = mix(sky,[255.,255.,246.],smooth(.9995,.99972,sun))

# Only the most distant silhouettes are in the sky. Parallax comes from the 3D terrain.
for base,amplitude,color in [(.126,.047,[162,180,185]),(.073,.035,[132,157,166]),(.026,.029,[110,139,145])]:
    ridge = np.full(width,base)
    for frequency,weight in [(3,1),(8,.54),(21,.23),(51,.09),(100,.04)]:
        ridge += amplitude*weight*noise(frequency*np.cos(angle),frequency*np.sin(angle))
    tint = mix(np.array(color,dtype=float),[189,199,192],smooth(-.14,.13,ridge-elevation)*.64)
    sky = mix(sky,tint,smooth(-.001,.001,ridge-elevation))
Image.fromarray(np.uint8(np.clip(sky,0,255))).save(Path(__file__).parent/'assets/sky.jpg',quality=96,subsampling=0)
