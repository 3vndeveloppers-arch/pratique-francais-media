# Long YouTube video in app style. usage: python3 long_app.py etre|avoir OLD.mp4(for audio) OUT.mp4  |  ... stills
import sys, ast, os, subprocess
from lib import *
W,H=1920,1080; SW,SH=486,976; X,Y=170,52
INTRO,SEC,OUTRO,N=8.0,24.0,10.0,13
def load():
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'long.py')).read()
    return ast.literal_eval(src[src.index('T=[\n')+2:src.index('\n]\nINTRO')+2])
T=load()
AV=[("j’ai|tu as|il a|nous avons|vous avez|ils ont",'Irregular and essential: avoir is also the helper verb of most past tenses.','J’ai deux enfants.','I have two children.'),
("j’ai eu|tu as eu|il a eu|nous avons eu|vous avez eu|ils ont eu",'Avoir + eu. The participle eu sounds like the letter “u”.','J’ai eu de la chance.','I was lucky.'),
("j’avais|tu avais|il avait|nous avions|vous aviez|ils avaient",'Stem av- (from nous avons) + -ais, -ais, -ait, -ions, -iez, -aient.','Quand j’avais dix ans, j’avais un chien.','When I was ten, I had a dog.'),
("j’avais eu|tu avais eu|il avait eu|nous avions eu|vous aviez eu|ils avaient eu",'Imparfait of avoir + eu: the past before another past.','Il avait eu peur avant l’examen.','He had been scared before the exam.'),
("j’aurai|tu auras|il aura|nous aurons|vous aurez|ils auront",'Irregular stem aur-: j’aurai, nous aurons.','Nous aurons les résultats demain.','We will have the results tomorrow.'),
("j’aurai eu|tu auras eu|il aura eu|nous aurons eu|vous aurez eu|ils auront eu",'Futur of avoir + eu: done before a moment in the future.','Quand tu auras eu ton visa, tu partiras.','When you have got your visa, you will leave.'),
("j’aurais|tu aurais|il aurait|nous aurions|vous auriez|ils auraient",'Future stem aur- + imparfait endings. Perfect for polite requests.','J’aurais besoin d’aide, s’il vous plaît.','I would need some help, please.'),
("j’aurais eu|tu aurais eu|il aurait eu|nous aurions eu|vous auriez eu|ils auraient eu",'Conditionnel of avoir + eu: what would have happened.','Avec plus de temps, j’aurais eu le niveau B2.','With more time, I would have reached B2.'),
("que j’aie|que tu aies|qu’il ait|que nous ayons|que vous ayez|qu’ils aient",'Spelling trap: que j’aie, qu’il ait, que nous ayons (no i).','Il faut que tu aies ton passeport.','You must have your passport.'),
("que j’aie eu|que tu aies eu|qu’il ait eu|que nous ayons eu|que vous ayez eu|qu’ils aient eu",'Subjonctif of avoir + eu, after que.','Je suis content que vous ayez eu le poste.','I am glad you got the job.'),
("j’eus|tu eus|il eut|nous eûmes|vous eûtes|ils eurent",'Literary past: recognise it in novels and history books.','Il eut une idée brillante.','He had a brilliant idea.'),
("j’eus eu|tu eus eu|il eut eu|nous eûmes eu|vous eûtes eu|ils eurent eu",'Passé simple of avoir + eu, after quand, dès que, après que.','Quand il eut eu vingt ans, il partit.','When he had turned twenty, he left.'),
("que j’eusse|que tu eusses|qu’il eût|que nous eussions|que vous eussiez|qu’ils eussent",'Literary only. In speech, use the subjonctif présent: que j’aie.','Il fallait qu’il eût du courage.','He needed to have courage.')]
VERB=sys.argv[1]
if VERB=='avoir': T=[(t[0],t[1],a[0].split('|'),*a[1:]) for t,a in zip(T,AV)]
else: T=[(n,l,[f.replace("'",'’') for f in fs],*r) for n,l,fs,*r in T]
V,EN,NEXT={'etre':('être','to be  ·  exister, se trouver','Next: avoir in every tense'),'avoir':('avoir','to have  ·  posséder','Subscribe for more verbs')}[VERB]
def split(f):
    for pre in ('que j’','j’','que je ','que tu ','qu’ils ','qu’il ','que nous ','que vous ','ils ','il ','nous ','vous ','je ','tu '):
        if f.startswith(pre):
            p=pre.strip(); return ({'il':'il / elle / on','ils':'ils / elles'}.get(p,p),f[len(pre):])
    raise ValueError(f)
def resize(s): return imsurf(s).resize((SW,SH),Image.LANCZOS)
def small(s): return surf(resize(s))
HOMEs,PROGs=small(HOME),small(PROG)
def states(i):
    return [small(surf(x)) for x in quiz_states(dict(verb=V,tense=T[i][0],rows=[split(f) for f in T[i][2]]))]
def phone_at(c,scr,a=1,dx=0):
    rr(c,X-16+dx,Y-16,SW+32,SH+32,76); c.set_source_rgb(*rgb('0F1226')); c.fill()
    c.save(); rr(c,X+dx,Y,SW,SH,62); c.clip(); c.set_source_surface(scr,X+dx,Y); c.paint_with_alpha(a); c.restore()
    rr(c,X+SW/2-64+dx,Y+9,128,24,12); c.set_source_rgb(0,0,0); c.fill()
def wrap(c,s,fam,size,maxw,bold):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    out=[]; cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if c.text_extents(t)[4]<=maxw: cur=t
        else: out.append(cur); cur=w
    return out+[cur]
L=760
def lt_(c,s,y,fam,size,col,a=1,bold=True,x=L):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    c.set_source_rgba(*col,a); c.move_to(x,y); c.show_text(s)
def button(c,y,a):
    rr(c,L,y,640,92,46); c.set_source_rgba(*RUST,a); c.fill(); lt_(c,'Download on the App Store',y+59,SAN,38,WHITE,a,x=L+75)
def brand(c):
    lt_(c,'Pratique Français',105,SER,46,NAVY); lt_(c,'iPhone app  ·  7,000 French verbs',150,SAN,28,SLATE,bold=False)
CACHE={}
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*CREAM); c.paint()
    if t<INTRO:
        if 'first' not in CACHE: CACHE['first']=states(0)[0]
        brand(c); phone_at(c,HOMEs)
        k=SW/PW; ix,iy,iw,ih=X+371*S*k,Y+(1176-CROP)*S*k,192*S*k,189*S*k; cx,cy=ix+iw/2,iy+ih/2
        if .9<=t<2:
            a=ph(t,.9,1.2)*(1-ph(t,1.85,2)); d=(1-ph(t,.9,1.6))*70
            c.arc(cx+d,cy+d,24,0,6.2832); c.set_source_rgba(1,1,1,.75*a); c.fill_preserve(); c.set_source_rgba(*NAVY,.6*a); c.set_line_width(4); c.stroke()
        o=ph(t,1.9,2.7)
        if o>0:
            x=ix+(X-ix)*o; y=iy+(Y-iy)*o; w=iw+(SW-iw)*o; h=ih+(SH-ih)*o
            c.save(); rr(c,x,y,w,h,20+42*o); c.clip(); c.translate(x,y); c.scale(w/SW,h/SH); c.set_source_surface(CACHE['first'],0,0); c.paint_with_alpha(min(1,o*2)); c.restore()
            rr(c,X+SW/2-64,Y+9,128,24,12); c.set_source_rgb(0,0,0); c.fill()
        a=ph(t,0,.6)
        lt_(c,'FRENCH VERBS · EVERY TENSE',360,SAN,34,GOLD,a); lt_(c,V,560,SER,200,NAVY,a); lt_(c,EN,640,SAN,42,SLATE,a,False)
        lt_(c,f'{N} tenses, from A1 to C2, with examples',760,SAN,42,NAVY,a); lt_(c,'Say each form before the app shows it',830,SAN,34,RUST,a,False)
        return s
    if t>=INTRO+N*SEC:
        tt=t-INTRO-N*SEC; a=ph(tt,0,.6); c.set_source_rgb(*NAVY); c.paint(); phone_at(c,PROGs)
        lt_(c,f'Practise {V}',330,SER,88,CREAM,a); lt_(c,'in every tense',430,SER,88,CREAM,a)
        lt_(c,'Track your weak tenses · daily reminders',520,SAN,38,GOLD,a)
        lt_(c,'Pratique Français',660,SER,80,CREAM,a); button(c,720,a); lt_(c,'Link in the description',875,SAN,34,CREAM,a,False)
        lt_(c,NEXT,990,SAN,34,CREAM,a*.7*ph(tt,1.5,2.2),False); return s
    i=int((t-INTRO)//SEC); u=(t-INTRO)-i*SEC; name,lvl,forms,tip,ex,en=T[i]
    if CACHE.get('i')!=i: CACHE['i']=i; CACHE['st']=states(i)
    st=CACHE['st']
    times=[2.0+1.2*k for k in range(6)]
    n=sum(u>=x for x in times)
    phone_at(c,st[7] if u>=9.6 else st[n])
    a=ph(u,0,.5)*(1-ph(u,SEC-.5,SEC))
    brand(c)
    lt_(c,f'{V}  ·  {i+1} / {N}',105,SAN,32,SLATE,bold=False,x=1600)
    c.set_source_rgba(*LINE_,1); c.rectangle(L,180,1050,4); c.fill()
    c.set_source_rgb(*RUST); c.rectangle(L,180,1050*((i+min(u/SEC,1))/N),4); c.fill()
    rr(c,L,225,120,56,28); c.set_source_rgba(*RUST,a); c.fill(); lt_(c,lvl,265,SAN,32,WHITE,a,x=L+38); lt_(c,'Level',264,SAN,30,SLATE,a,False,x=L+140)
    sz=92
    while len(wrap(c,name,SER,sz,1050,True))>1: sz-=4
    lt_(c,name,400,SER,sz,NAVY,a)
    ta=a*ph(u,10.2,11)
    if ta<a:
        lt_(c,'Say it out loud before the app does',480,SAN,38,RUST,a-ta,False)
    if ta>0:
        rr(c,L,460,1050,520,36); c.set_source_rgba(1,1,1,ta); c.fill()
        y=535; lt_(c,'TIP',y,SAN,30,GOLD,ta,x=L+55); y+=62
        for l in wrap(c,tip,SAN,40,940,False): lt_(c,l,y,SAN,40,NAVY,ta,False,x=L+55); y+=54
        ea=a*ph(u,13,13.8); y+=40; lt_(c,'EXAMPLE',y,SAN,30,GOLD,ea,x=L+55); y+=66
        for l in wrap(c,ex,SER,50,940,True): lt_(c,l,y,SER,50,NAVY,ea,x=L+55); y+=62
        for l in wrap(c,en,SAN,36,940,False): lt_(c,l,y+4,SAN,36,SLATE,ea,False,x=L+55); y+=46
    return s
LINE_=rgb('E2DFD8')
def thumb(out):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,720); c=cairo.Context(s); c.set_source_rgb(*NAVY); c.paint()
    scr=states(0)[7]
    c.save(); c.translate(800,40); c.scale(.82,.82)
    rr(c,-16,-16,SW+32,SH+32,76); c.set_source_rgb(*rgb('0F1226')); c.fill(); rr(c,0,0,SW,SH,62); c.clip(); c.set_source_surface(scr,0,0); c.paint(); c.restore()
    lt_(c,'PRATIQUE FRANÇAIS APP',110,SAN,32,GOLD,x=70); lt_(c,V.upper(),340,SER,190,CREAM,x=64)
    lt_(c,'in all 13 tenses',450,SER,68,CREAM,x=70)
    rr(c,70,520,230,76,38); c.set_source_rgb(*RUST); c.fill(); lt_(c,'A1 → C2',572,SAN,40,WHITE,x=108)
    imsurf(s).save(out)
if __name__=='__main__':
    if sys.argv[2]=='stills':
        for tt in (1.5,5,8+6,8+20,8+12*24+20,325): imsurf(frame(tt)).resize((640,360)).save(f'st_{VERB}_{int(tt*10):05d}.png')
        thumb(f'thumb-{VERB}.png'); sys.exit()
    old,out=sys.argv[2:4]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-i',old,'-map','0:v','-map','1:a','-c:a','copy',
      '-c:v','libx264','-preset','veryfast','-crf','21','-tune','stillimage','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    times=[2.0+1.2*k for k in range(6)]; prev=None; buf=None
    for f in range(9900):
        t=f/30; u=(t-8)%24
        if t<8: key=None if t<2.8 else 'intro'
        elif t>=320: key=None if t<322.3 else 'outro'
        else:
            moving=u<.5 or u>23.5 or 10.2<=u<=11.02 or 13<=u<=13.82
            # progress bar advances every half second
            key=None if moving else (int((t-8)//24),sum(u>=x for x in times),u>=9.6,u>=11,u>=13.8,int(u*2))
        if key is None or key!=prev:
            s=frame(t); s.flush(); buf=bytes(s.get_data())
        prev=key; p.stdin.write(buf)
    p.stdin.close(); assert p.wait()==0; print('done',out)
