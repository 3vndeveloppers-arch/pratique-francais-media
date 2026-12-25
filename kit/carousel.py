import sys; sys.path.insert(0,'/home/claude/reel')
import cairocffi as cairo
from PIL import Image
from render import rgb, rr, text, font, NAVY, CREAM, GOLD, RUST, WHITE, SLATE, LINE, PILL, SER, SAN
W,H=1080,1350

def wrap(c,s,fam,size,maxw,bold=False):
    font(c,fam,size,bold); words=s.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if c.text_extents(t)[4]>maxw and cur: lines.append(cur); cur=w
        else: cur=t
    lines.append(cur); return lines

def footer(c,i,n,dark):
    col=CREAM if dark else SLATE
    text(c,'Pratique Français',80,H-70,SAN,30,col,.8)
    text(c,f'{i}/{n}',W-80,H-70,SAN,30,col,.8,align='r')

def slides(S):
    out=[]; n=4
    # 1 cover
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(*NAVY); c.paint()
    rr(c,80,120,130,64,32); c.set_source_rgb(*RUST); c.fill(); text(c,S['level'],145,165,SAN,36,WHITE,align='c')
    text(c,'Level',230,165,SAN,34,CREAM,.8,bold=False)
    text(c,'CONJUGATION CHEAT SHEET',80,330,SAN,34,GOLD)
    font(c,SER,190); vw=c.text_extents(S['verb'])[4]; fs=190 if vw<900 else int(190*900/vw)
    text(c,S['verb'],76,540,SER,fs,CREAM)
    font(c,SAN,44); pw=c.text_extents(S['tense'])[4]+80
    rr(c,80,600,pw,84,42); c.set_source_rgb(*PILL); c.fill(); text(c,S['tense'],80+pw/2,656,SAN,44,CREAM,align='c')
    text(c,S['en'],80,800,SAN,48,CREAM)
    for k,l in enumerate(wrap(c,S['fr'],SAN,40,900)): text(c,l,80,870+k*54,SAN,40,CREAM,.75,bold=False)
    text(c,'Swipe to learn it  →',80,1150,SAN,44,GOLD)
    footer(c,1,n,True); out.append(s)
    # 2 table
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(*CREAM); c.paint()
    text(c,S['verb'],80,200,SER,96,NAVY); text(c,S['tense'],80,270,SAN,40,GOLD)
    rr(c,60,330,960,840,48); c.set_source_rgb(*WHITE); c.fill()
    pc=max(c.text_extents(p)[4] for p,_ in S['rows']) if False else None
    font(c,SAN,46,False); px=max(c.text_extents(p)[4] for p,_ in S['rows'])
    vx=130+px+40
    for i,(p,v) in enumerate(S['rows']):
        y0=330+i*140
        if i: c.set_source_rgb(*LINE); c.rectangle(60,y0,960,2); c.fill()
        text(c,p,120,y0+88,SAN,46,SLATE,bold=False)
        font(c,SAN,58); vw=c.text_extents(v)[4]; fs=58 if vx+vw<980 else int(58*(980-vx)/vw)
        text(c,v,vx,y0+90,SAN,fs,NAVY)
    footer(c,2,n,False); out.append(s)
    # 3 examples + tip
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(*CREAM); c.paint()
    text(c,'USE IT',80,190,SAN,36,GOLD); text(c,'In real sentences',80,280,SER,80,NAVY)
    y=420
    for fr,en in S['ex']:
        rr(c,60,y-70,960,170,36); c.set_source_rgb(*WHITE); c.fill()
        font(c,SER,52); fs=52 if c.text_extents(fr)[4]<880 else int(52*880/c.text_extents(fr)[4])
        text(c,fr,100,y,SER,fs,NAVY); text(c,en,100,y+60,SAN,38,SLATE,bold=False); y+=200
    rr(c,60,y-40,960,260,36); c.set_source_rgb(*NAVY); c.fill()
    text(c,'TIP',100,y+20,SAN,32,GOLD)
    for k,l in enumerate(wrap(c,S['tip'],SAN,40,880)): text(c,l,100,y+80+k*54,SAN,40,CREAM,bold=False)
    footer(c,3,n,False); out.append(s)
    # 4 CTA
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); c.set_source_rgb(*NAVY); c.paint()
    text(c,'Save this post',540,470,SER,100,CREAM,align='c')
    text(c,'and test yourself tomorrow',540,560,SAN,44,GOLD,align='c')
    rr(c,190,650,700,2,1); c.set_source_rgb(*PILL); c.fill()
    text(c,'Practise 7,000 French verbs in',540,760,SAN,42,CREAM,.85,bold=False,align='c')
    text(c,'Pratique Français',540,870,SER,90,CREAM,align='c')
    rr(c,390,930,300,78,39); c.set_source_rgb(*RUST); c.fill(); text(c,'Link in bio',540,982,SAN,38,WHITE,align='c')
    footer(c,4,n,True); out.append(s)
    return out

def save(S,prefix):
    paths=[]
    for i,s in enumerate(slides(S),1):
        p=f'{prefix}-{i}.jpg'; tmp='/tmp/_c.png'; s.write_to_png(tmp)
        Image.open(tmp).convert('RGB').save(p,quality=92); paths.append(p)
    return paths

if __name__=='__main__':
    import spec
    for S in spec.CAROUSELS: print(save(S,f'out/carousel-{S["date"]}-{S["slug"]}'))
