# App slides for carousels/stories and the badge for long videos.
import subprocess, os
from lib import *
def phone_im(scr):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*NAVY); c.paint(); phone(c,scr)
    return imsurf(s).crop((PX-16,PY-16,PX+PW+16,PY+PH+16))
def paste_surface(c,im,x,y):
    c.set_source_surface(surf(im),x,y); c.paint()
def button(c,y,label,x=540,w=640):
    rr(c,x-w/2,y,w,84,42); c.set_source_rgb(*RUST); c.fill(); text(c,label,y+56,SAN,36,WHITE,x=x)
def app_slide(verb,tense,rows,out):
    """Last carousel slide (replaces 'Save this post'). rows = [(pronoun, form)]*6"""
    scr=screen(quiz_states(dict(verb=verb,tense=tense,rows=rows))[-1])
    _slide(scr,f'Practise “{verb}”','in the app','Save this post and test yourself tomorrow',out)
def recap_slide(n_verbs,out):
    _slide(PROG,'How many did','you get right?',f'Comment your score out of {n_verbs}',out)
def _slide(scr,h1,h2,sub,out):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1350); c=cairo.Context(s); c.set_source_rgb(*NAVY); c.paint()
    text(c,h1,110,SER,66,CREAM); text(c,h2,186,SER,66,CREAM); text(c,sub,244,SAN,32,GOLD)
    im=phone_im(scr); hh=850; im=im.resize((round(im.width*hh/im.height),hh),Image.LANCZOS); paste_surface(c,im,540-im.width//2,280)
    button(c,1158,'Download on the App Store'); text(c,'Pratique Français  ·  Link in bio',1300,SAN,30,CREAM,.85)
    imsurf(s).save(out,quality=92)
def cover_pill(path):
    """'iPhone app inside' pill on the carousel cover (in place)"""
    s=surf(Image.open(path).convert('RGB')); c=cairo.Context(s); rr(c,650,120,350,64,32); c.set_source_rgba(1,1,1,.16); c.fill()
    text(c,'iPhone app inside',163,SAN,30,CREAM,x=825); imsurf(s).save(path,quality=92)
def story(cover_path,out):
    """1080x1920 story: cover (without cover_pill) centred on navy, app pill on top, button below"""
    st=Image.new('RGB',(1080,1920),(29,35,67)); st.paste(Image.open(cover_path).convert('RGB'),(0,285))
    s=surf(st); c=cairo.Context(s); rr(c,250,150,580,66,33); c.set_source_rgba(1,1,1,.16); c.fill(); text(c,'Pratique Français  ·  iPhone app',194,SAN,30,CREAM)
    button(c,1690,'Download on the App Store'); text(c,'Link in bio',1830,SAN,34,CREAM); imsurf(s).save(out,quality=92)
def longv(src,out):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1920,1080); c=cairo.Context(s)
    rr(c,460,990,1000,66,33); c.set_source_rgb(*NAVY); c.fill(); text(c,'Pratique Français  ·  iPhone app  ·  Download on the App Store',1033,SAN,28,CREAM,x=960)
    png=out+'.png'; s.write_to_png(png)
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',png,'-filter_complex','[0:v][1:v]overlay=0:0','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True)
    os.remove(png)
