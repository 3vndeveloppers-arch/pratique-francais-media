import cairocffi as cairo, subprocess, math, sys
W,H,FPS,DUR=1080,1920,30,19.5
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
NAVY=rgb('1D2343'); CREAM=rgb('F4F3EE'); GOLD=rgb('B88743'); RUST=rgb('B2432D'); WHITE=(1,1,1)
SLATE=rgb('5A6178'); LINE=rgb('E6E3DC'); GREEN=rgb('4E9A4E'); PILL=rgb('3A4166'); TRACK=rgb('E5E2DA')
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def ph(t,a,b): return ease((t-a)/(b-a))
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def font(c,fam,size,bold=True):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
def text(c,s,x,y,fam,size,col,a=1,bold=True,align='l'):
    font(c,fam,size,bold); e=c.text_extents(s); xa=e[4]
    if align=='c': x-= xa/2
    elif align=='r': x-= xa
    c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(s); return xa
SER='Source Serif Pro'; SAN='Inter'
ROWS=[('je','vais'),('tu','vas'),('il / elle / on','va'),('nous','allons'),('vous','allez'),('ils / elles','vont')]
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*CREAM); c.paint()
    # level badge
    a=ph(t,0,.3); rr(c,60,200,130,64,32); c.set_source_rgba(*RUST,a); c.fill()
    text(c,'A1',125,245,SAN,36,WHITE,a,align='c')
    text(c,'Level',210,245,SAN,34,SLATE,a,bold=False)
    # header card slides down
    dy=(1-ph(t,0,.45))*-60; a=ph(t,0,.35)
    rr(c,60,290+dy,960,400,48); c.set_source_rgba(*NAVY,a); c.fill()
    text(c,'CONJUGATE IN 3 SECONDS',120,372+dy,SAN,32,GOLD,a)
    text(c,'aller',116,535+dy,SER,150,CREAM,a)
    rr(c,770,450+dy,190,70,35); c.set_source_rgba(*PILL,a); c.fill()
    text(c,'Présent',865,498+dy,SAN,36,CREAM,a,align='c')
    text(c,'to go  ·  se déplacer, se rendre',120,625+dy,SAN,40,CREAM,a*.8,bold=False)
    # progress bar (drains during countdown)
    rr(c,60,722,960,14,7); c.set_source_rgba(*TRACK,ph(t,.3,.6)); c.fill()
    frac=1-ph(t,2.0,5.0) if t<5 else 0
    if t>=.3 and frac>0.01:
        rr(c,60,722,max(14,960*frac),14,7); c.set_source_rgba(*RUST,ph(t,.3,.6)); c.fill()
    # rows card / tip card crossfade
    rows_a=ph(t,.3,.7)*(1-ph(t,9.8,10.3)); tip_a=ph(t,10.0,10.5)*(1-ph(t,16.2,16.6))
    if rows_a>0:
        rr(c,60,770,960,720,48); c.set_source_rgba(*WHITE,rows_a); c.fill()
        for i,(p,v) in enumerate(ROWS):
            y0=770+i*120
            if i: c.set_source_rgba(*LINE,rows_a); c.rectangle(60,y0,960,2); c.fill()
            text(c,p,120,y0+76,SAN,44,SLATE,rows_a,bold=False)
            ra=ph(t,5.0+.55*i,5.0+.55*i+.3)
            if ra<1: text(c,'…',470,y0+76,SAN,52,SLATE,rows_a*(1-ra)*.5,bold=False)
            if ra>0:
                ox=(1-ra)*40
                text(c,v,470+ox,y0+78,SAN,56,NAVY,rows_a*ra)
                c.set_source_rgba(*GREEN,rows_a*ra); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.move_to(918,y0+60); c.line_to(936,y0+80); c.line_to(966,y0+40); c.stroke()
    # countdown
    if 1.8<=t<5.2:
        n=3-int(min(2.999,max(0,t-2.0))); local=(t-2.0)%1 if t>=2 else 0
        a=ph(t,1.8,2.1)*(1-ph(t,4.9,5.2))
        c.arc(540,1130,150,0,2*math.pi); c.set_source_rgba(*NAVY,a*.94); c.fill()
        c.set_line_width(12); c.set_source_rgba(*GOLD,a)
        c.arc(540,1130,150,-math.pi/2,-math.pi/2+2*math.pi*(1-local)); c.stroke()
        sc=1+.15*(1-ease(local*3))
        font(c,SER,190); e=c.text_extents(str(n)); exa,eh=e[4],e[3]
        c.save(); c.translate(540,1130); c.scale(sc,sc)
        c.set_source_rgba(*CREAM,a); c.move_to(-exa/2,eh/2-6); c.show_text(str(n)); c.restore()
    if tip_a>0:
        rr(c,60,770,960,720,48); c.set_source_rgba(*WHITE,tip_a); c.fill()
        text(c,'TIP',120,870,SAN,34,GOLD,tip_a)
        text(c,'aller is irregular',120,975,SER,72,NAVY,tip_a)
        L=[('Only ',False),('nous allons',True),(' and ',False),('vous allez',True)]
        x=120
        for s_,b in L: x+=text(c,s_,x,1090,SAN,44,NAVY if b else SLATE,tip_a,bold=b)
        text(c,'start with all-. The rest start with v-:',120,1155,SAN,44,SLATE,tip_a,bold=False)
        text(c,'je vais, tu vas, il va, ils vont.',120,1260,SAN,46,NAVY,tip_a)
        text(c,'Learn these four by heart.',120,1360,SAN,40,SLATE,tip_a,bold=False)
    # CTA
    ca=ph(t,16.2,16.7)
    if ca>0:
        c.set_source_rgba(*NAVY,ca); c.paint_with_alpha(1) if False else None
        c.rectangle(0,0,W,H); c.set_source_rgba(*NAVY,ca); c.fill()
        text(c,'How many did',540,640,SER,96,CREAM,ca,align='c')
        text(c,'you get right?',540,750,SER,96,CREAM,ca,align='c')
        text(c,'Comment your score below',540,880,SAN,46,GOLD,ca,align='c')
        rr(c,140,1000,800,2,1); c.set_source_rgba(*PILL,ca); c.fill()
        text(c,'Practise 7,000 French verbs in',540,1110,SAN,42,CREAM,ca*.85,bold=False,align='c')
        text(c,'Pratique Français',540,1220,SER,90,CREAM,ca,align='c')
        rr(c,390,1275,300,74,37); c.set_source_rgba(*RUST,ca); c.fill()
        text(c,'Link in bio',540,1325,SAN,38,WHITE,ca,align='c')
    return s
if __name__=="__main__" and False:
    if len(sys.argv)>1:
        for tt in sys.argv[1:]: frame(float(tt)).write_to_png(f'./f_{tt}.png')
        sys.exit()
    out='/home/claude/work/Sample Reel - aller A1 present.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(bytes(frame(i/FPS).get_data()))
    p.stdin.close(); p.wait(); print('done')
