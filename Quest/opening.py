"""Generate scene-one geometry, German subtitle and controller gloves."""
from math import cos, sin, tau, exp
from PIL import Image, ImageDraw, ImageFont

LINE = "Kommt, lasst uns Lina retten."

def opening_assets(quad, tube):
    panel=Image.new('RGBA',(1280,256))
    draw=ImageDraw.Draw(panel)
    draw.rounded_rectangle((8,8,1272,248),radius=40,fill='#1d211e',outline='#cfae73',width=4)
    draw.text((640,66),'F I N N',anchor='mm',font=ImageFont.truetype('georgiab.ttf',48),fill='#f0cb89')
    draw.text((640,155),LINE,anchor='mm',font=ImageFont.truetype('georgia.ttf',78),fill='#fff8e6')
    panel.save('assets/finn.png')
    quad(15,(-.69,-.138,0),(.69,-.138,0),(.69,.138,0),(-.69,.138,0))
    # Keep the existing leather cuffs. The glove mesh comes from hands.py.
    tube(16,(0,0,.026),(.016,-.038,.082),.032,.036,.68,16)
    tube(16,(.013,-.031,.072),(.016,-.038,.082),.037,.038,1.4,16)
    tube(16,(.016,-.038,.082),(.017,-.039,.084),.036,0,.38,16)
