"""Lina's fabric swatch and portrait colour calibration for the shared Quest atlas."""
import numpy as np
from PIL import Image,ImageDraw

# Reserve the bottom of the keeper's palette gutter for a repeated dress panel.
X,Y=2616,264
def fabric(atlas):
    t,x=np.mgrid[0:744,0:96]
    s=(x-8)/80
    f=(t-8)/728
    nap=np.random.default_rng(16).normal(0,4,x.shape)
    wave=2*np.pi*s+.45*np.sin(5*f)
    light=1+.15*np.cos(wave)-.16*np.cos(2*wave+.8)+.065*np.sin(4*wave)
    rgb=light[:,:,None]*[28,76,108]+nap[:,:,None]
    im=Image.fromarray(np.uint8(np.clip(rgb,0,255)))
    d=ImageDraw.Draw(im)
    gold=(219,159,68)
    silk=(246,196,118)
    for y in (22,601,610,701,711):
        d.line((0,y,96,y),fill=gold,width=3)
    for y in range(106,601,129):
        for cx in (8,48,88):
            cy=y+(40 if cx==48 else 0)
            d.polygon([(cx,cy-9),(cx+5,cy),(cx,cy+9),(cx-5,cy)],fill=(62,112,137))
            d.ellipse((cx-1,cy-2,cx+1,cy+2),fill=(160,145,98))
    # Gold scrolling stems with mirrored leaves and little cream flowers.
    for sign in (-1,1):
        d.line([(i,660+sign*24*np.sin((i-8)*np.pi/40)) for i in range(96)],fill=gold,width=3)
        for cx in (28,68):
            d.polygon([(cx,660+sign*9),(cx+7,660+sign*17),(cx,660+sign*21),(cx-7,660+sign*17)],fill=silk)
    for cx in (8,48,88):
        for i in range(5):
            a=2*np.pi*i/5
            px,py=cx+7*np.sin(a),660+8*np.cos(a)
            d.ellipse((px-3,py-4,px+3,py+4),fill=silk)
        d.ellipse((cx-4,656,cx+4,664),fill=(160,49,47))
    d.rectangle((0,718,96,743),fill=gold)
    d.line((0,720,96,720),fill=silk,width=3)
    atlas.paste(im,(X,Y))
    # A matched diamond weave for the fitted bodice. Keep the blouse and belt separate.
    v,u=np.mgrid[:256,:96]
    diag=np.minimum(np.abs((u+v*.78)%40-20),np.abs((u-v*.78)%40-20))
    weave=10*np.exp(-diag**2/2)+3*np.sin(.8*u)+nap[:256]*.4
    bodice=Image.fromarray(np.uint8(np.clip([26,63,94]+weave[:,:,None],0,255)))
    d=ImageDraw.Draw(bodice)
    for i in range(-1,6):
        for j in range(2):
            x=28+j*40
            y=round((40*i+32)/.78)
            d.polygon([(x,y-6),(x+3,y),(x,y+6),(x-3,y)],fill=(129,115,91))
    atlas.paste(bodice,(X+672,Y))

def dress_uv(data,material,joint):
    cloth=(material==0x33515b)&(joint==0)
    x,y,z=data[:,:3].T
    # Keep whole triangles on the same panel, including the back seam.
    panels=(cloth & (y<=.09)).reshape(-1,3).all(1)
    mask=np.repeat(panels,3)
    a=np.arctan2(x[mask]*.84,z[mask])
    u=(a*8/np.pi).reshape(-1,3)
    u-=np.floor(u.mean(1,keepdims=True))
    data[mask,3]=(X+8+80*np.clip(u.ravel(),0,1))/2048
    data[mask,4]=(Y+8+728*(.09-y[mask])/.825)/2048
    bodice=np.repeat((cloth&~mask).reshape(-1,3).all(1),3)
    a=np.arctan2(x[bodice]*.74,z[bodice])
    u=(a*4/np.pi).reshape(-1,3)
    u-=np.floor(u.mean(1,keepdims=True))
    data[bodice,3]=(X+680+80*np.clip(u.ravel(),0,1))/2048
    data[bodice,4]=(Y+8+240*np.clip((.46-y[bodice])/.37,0,1))/2048
    # Fluting fades into the waist, and the binding follows the hem.
    lower=mask
    angle=np.arctan2(x[lower]*.84,z[lower])
    strength=np.clip((.09-y[lower])/.75,0,1)
    fold=1+strength*(.046*np.cos(angle*16)+.022*np.sin(angle*8))
    fold*=1-.057*np.exp(-((y[lower]+.175)/.041)**2)
    x[lower]*=fold
    z[lower]*=fold
    y[lower]+=.009*strength*np.sin(8*angle)
    return mask

def portrait(im):
    # Correct the cold underground light, taper to the same skin at jaw and temples.
    p=np.asarray(im,dtype=float)
    y,x=np.mgrid[0:1:192j,0:1:192j]
    fade=np.maximum(np.clip((abs(x-.505)-.195)/.108,0,1),np.clip((y-.79)/.116,0,1))
    tone=p*[1.21,.91,.98]
    tone=tone*(1-fade[:,:,None])+[236,139,112]*fade[:,:,None]
    return Image.fromarray(np.uint8(np.clip(tone,0,255)))


def theatre_cotton(atlas):
    """The OP outfit uses the same reserved atlas panel as the dress."""
    y,x=np.mgrid[:744,:96]
    a=(x-8)*2*np.pi/80
    h=1.34-(y-8)/728
    nap=np.random.default_rng(133).normal(0,2.1,x.shape)
    light=1+.025*np.sin(17*a+11*h)+.028*np.cos(9*a-13*h)
    light-=.095*np.exp(-((h-.41)/.012)**2)
    light-=.04*np.cos(65*h+np.sin(4*a))*np.exp(-((h-.916)/.12)**2)
    rgb=light[:,:,None]*[181,207,218]+nap[:,:,None]
    # Two fine parallel stitch lines run just inside the hem.
    for row in (687,690):rgb[row,:,:]*=.82
    atlas.paste(Image.fromarray(np.uint8(np.clip(rgb,0,255))),(X,Y))
