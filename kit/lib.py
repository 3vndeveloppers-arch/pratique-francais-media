from common import *
def imsurf(s):
    s.flush(); return Image.frombuffer('RGBA',(s.get_width(),s.get_height()),bytes(s.get_data()),'raw','BGRA',0,1).convert('RGB')
EMPTY=load_raw('empty'); DONE=load_raw('done'); CHECK=surf(DONE.crop((1030,840,1100,900)))
CARDC=tuple(v/255 for v in EMPTY.getpixel((100,420)))
PROG=screen(load_raw('progress')); HOME=screen(load_raw('home'))
def ltext(c,s,x,y,size,col,maxw,fam=SAN,bold=True):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w=c.text_extents(s)[4]
    if w>maxw: c.set_font_size(size*maxw/w)
    c.set_source_rgb(*col); c.move_to(x,y); c.show_text(s)
SLATE=rgb('5A6178')
def quiz_states(d):
    """7 screens: 0..6 answers revealed"""
    s=surf(EMPTY); c=cairo.Context(s)
    c.rectangle(80,430,1040,250); c.set_source_rgb(*CARDC); c.fill()
    ltext(c,'PRATIQUE LIBRE',120,492,33,GOLD,600)
    c.select_font_face(SAN,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(38); tw=c.text_extents(d['tense'])[4]
    pw=tw+56; rr(c,1080-pw,552,pw,70,35); c.set_source_rgba(1,1,1,.16); c.fill(); ltext(c,d['tense'],1080-pw+28,600,38,WHITE,600)
    ltext(c,d['verb'],118,620,108,WHITE,1080-pw-150,SER)
    for i,(p,v) in enumerate(d['rows']):
        y=870+195*i
        if p!=['je','tu','il / elle / on','nous','vous','ils / elles'][i] and p!=['je','tu','il / elle','nous','vous','ils / elles'][i]:
            c.rectangle(90,y-50,360,100); c.set_source_rgb(1,1,1); c.fill(); ltext(c,p,108,y+15,42,SLATE,330,bold=False)
    out=[imsurf(s)]
    for i,(p,v) in enumerate(d['rows']):
        y=870+195*i
        ltext(c,v,462,y+17,48,NAVY,540)
        c.set_source_surface(CHECK,1030,y-30); c.rectangle(1030,y-30,70,60); c.fill()
        out.append(imsurf(s))
    last=out[-1].copy(); box=(0,1990,1206,2330); last.paste(DONE.crop(box),box); out.append(last)
    return out
def pill2(c,day=None,fr=False):
    label='Pratique Français  ·  iPhone app' if not fr else 'Pratique Français  ·  appli iPhone'
    rr(c,250,120,580,66,33); c.set_source_rgb(*NAVY); c.fill(); text(c,label,164,SAN,30,CREAM)
    if day: text(c,(f'JOUR {day}/30' if fr else f'DAY {day}/30')+'  ·  #PratiqueFrancais30',232,SAN,28,GOLD)
def intro_frame(t,title,sub,into,day=None,fr=False):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*CREAM); c.paint(); pill2(c,day,fr)
    text(c,title,320,SER,62,NAVY); text(c,sub,382,SAN,36,RUST,bold=False)
    phone(c,HOME)
    ix,iy,iw,ih=PX+371*S,PY+(1176-CROP)*S,192*S,189*S; cx,cy=ix+iw/2,iy+ih/2
    if .35<=t<1.2:
        a=ph(t,.35,.6)*(1-ph(t,1.05,1.2)); d=(1-ph(t,.35,.8))*90
        c.arc(cx+d,cy+d,34-8*ph(t,.8,.95),0,2*math.pi); c.set_source_rgba(1,1,1,.75*a); c.fill_preserve(); c.set_source_rgba(*NAVY,.6*a); c.set_line_width(4); c.stroke()
    if .85<=t<1.25:
        k=(t-.85)/.4; c.arc(cx,cy,34+80*k,0,2*math.pi); c.set_source_rgba(1,1,1,.8*(1-k)); c.set_line_width(6); c.stroke()
    k=ph(t,1.15,1.85)
    if k>0:
        x=ix+(PX-ix)*k; y=iy+(PY-iy)*k; w=iw+(PW-iw)*k; h=ih+(PH-ih)*k
        c.save(); rr(c,x,y,w,h,28+46*k); c.clip(); c.translate(x,y); c.scale(w/PW,h/PH); c.set_source_surface(into,0,0); c.paint_with_alpha(min(1,k*2)); c.restore()
        rr(c,540-85,PY+10,170,30,15); c.set_source_rgb(0,0,0); c.fill()
    return s
def encode(out,frames,audio,n):
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-']
    if audio: cmd+=['-i',audio,'-c:a','aac','-b:a','192k']
    cmd+=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','-shortest',out+'.tmp.mp4']
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(n):
        s=frames(i/FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait()==0
    import os; os.rename(out+'.tmp.mp4',out)
