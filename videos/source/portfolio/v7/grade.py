# One shared grade for the five licensed stock photos: 16:9 crop, navy tint, lower saturation, vignette.
import sys
from PIL import Image, ImageEnhance, ImageChops, ImageDraw, ImageFilter
CROPS={'01-devices':(0.55,0.5),'02-edge':(0.5,0.5),'03-data':(0.5,0.5),'04-apps':(0.75,0.45),'05-command':(0.5,0.5)}  # crop centre x,y
NAVY=(13,29,90)
for n,(cx,cy) in CROPS.items():
    im=Image.open(f'orig/{n}.jpg').convert('RGB'); W,H=im.size
    if W/H>16/9: w,h=int(H*16/9),H
    else: w,h=W,int(W*9/16)
    x=min(max(int(cx*W-w/2),0),W-w); y=min(max(int(cy*H-h/2),0),H-h)
    im=im.crop((x,y,x+w,y+h)).resize((1600,900),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(0.7)
    im=ImageEnhance.Brightness(im).enhance(0.82)
    tint=Image.new('RGB',im.size,NAVY)
    im=Image.blend(im,ImageChops.multiply(im,Image.new('RGB',im.size,(150,175,255))),0.55)
    im=Image.blend(im,ImageChops.screen(im,tint),0.15)
    im=ImageEnhance.Contrast(im).enhance(1.15)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((-250,-200,1850,1100),fill=255); m=m.filter(ImageFilter.GaussianBlur(160))
    im=Image.composite(im,Image.blend(im,Image.new('RGB',im.size,(8,20,63)),0.7),m)
    im.save(f'{n}.jpg',quality=84,optimize=True,progressive=True); print(n)
