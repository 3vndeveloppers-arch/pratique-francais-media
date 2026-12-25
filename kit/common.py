import cairocffi as cairo, subprocess, math, sys, io
from PIL import Image
W,H,FPS,DUR=1080,1920,30,19.5
import os
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','')
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
NAVY,CREAM,GOLD,RUST,WHITE=rgb('1D2343'),rgb('F4F3EE'),rgb('B88743'),rgb('B2432D'),(1,1,1)
SER,SAN='Source Serif Pro','Inter'
CROP,PH=200,1340; S=PH/(2622-CROP); PW=round(1206*S); PX,PY=(W-PW)//2,440
def surf(im):
    b=bytearray(im.convert('RGBA').tobytes('raw','BGRA'))
    return cairo.ImageSurface(cairo.FORMAT_ARGB32,im.width,im.height,data=b,stride=im.width*4)
def load_raw(n): return Image.open(A+n+'.png').convert('RGB')
def screen(im): return surf(im.crop((0,CROP,1206,2622)).resize((PW,PH),Image.LANCZOS))
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def ph(t,a,b): return ease((t-a)/(b-a))
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def text(c,s,y,fam,size,col,a=1,bold=True,x=540):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w=c.text_extents(s)[4]; assert w<1000,s
    c.set_source_rgba(*col,a); c.move_to(x-w/2,y); c.show_text(s)
def phone(c,scr,a=1):
    rr(c,PX-16,PY-16,PW+32,PH+32,88); c.set_source_rgba(*rgb('0F1226'),1); c.fill()
    c.save(); rr(c,PX,PY,PW,PH,74); c.clip(); c.set_source_surface(scr,PX,PY); c.paint(); c.restore()
    rr(c,540-85,PY+10,170,30,15); c.set_source_rgb(0,0,0); c.fill()
def pill(c):
    rr(c,290,130,500,66,33); c.set_source_rgb(*NAVY); c.fill()
    text(c,'Pratique Français  ·  iPhone app',174,SAN,30,CREAM)
