import cairocffi as cairo, subprocess, math, sys, json
from render import rgb, NAVY, CREAM, GOLD, RUST, WHITE, SLATE, LINE, GREEN, PILL, ease, ph, rr, text, font, SER, SAN
W,H,FPS=1920,1080,30
P=['je','tu','il / elle / on','nous','vous','ils / elles']
T=[
('Présent','A1',['je suis','tu es','il est','nous sommes','vous êtes','ils sont'],'Completely irregular: learn these six forms by heart.','Je suis étudiant.','I am a student.'),
('Passé composé','A2',["j'ai été",'tu as été','il a été','nous avons été','vous avez été','ils ont été'],'Avoir + été. Never say “je suis été”.','J’ai été malade hier.','I was ill yesterday.'),
('Imparfait','A2',["j'étais",'tu étais','il était','nous étions','vous étiez','ils étaient'],'Stem ét- plus the imparfait endings.','Quand j’étais petit, j’habitais à Lyon.','When I was little, I lived in Lyon.'),
('Plus-que-parfait','B1',["j'avais été",'tu avais été','il avait été','nous avions été','vous aviez été','ils avaient été'],'Imparfait of avoir + été.','Il avait été prévenu.','He had been warned.'),
('Futur simple','B1',['je serai','tu seras','il sera','nous serons','vous serez','ils seront'],'Irregular future stem: ser-.','Je serai à Paris demain.','I will be in Paris tomorrow.'),
('Futur antérieur','B2',["j'aurai été",'tu auras été','il aura été','nous aurons été','vous aurez été','ils auront été'],'Futur of avoir + été.','Demain, il aura été absent une semaine.','By tomorrow, he will have been away a week.'),
('Conditionnel présent','B1',['je serais','tu serais','il serait','nous serions','vous seriez','ils seraient'],'Stem ser- plus the imparfait endings.','Ce serait parfait.','That would be perfect.'),
('Conditionnel passé','B2',["j'aurais été",'tu aurais été','il aurait été','nous aurions été','vous auriez été','ils auraient été'],'Conditionnel of avoir + été.','J’aurais été content de venir.','I would have been happy to come.'),
('Subjonctif présent','B2',['que je sois','que tu sois',"qu'il soit",'que nous soyons','que vous soyez',"qu'ils soient"],'After il faut que, bien que, pour que…','Il faut que tu sois à l’heure.','You must be on time.'),
('Subjonctif passé','C1',["que j'aie été",'que tu aies été',"qu'il ait été",'que nous ayons été','que vous ayez été',"qu'ils aient été"],'Subjonctif of avoir + été.','Je suis content qu’il ait été là.','I am glad he was there.'),
('Passé simple','C1',['je fus','tu fus','il fut','nous fûmes','vous fûtes','ils furent'],'Literary tense: you will meet it in books, not conversation.','Ce fut une belle journée.','It was a beautiful day.'),
('Passé antérieur','C2',["j'eus été",'tu eus été','il eut été','nous eûmes été','vous eûtes été','ils eurent été'],'Passé simple of avoir + été, after quand or dès que.','Dès qu’il eut été informé, il partit.','As soon as he had been informed, he left.'),
('Subjonctif imparfait','C2',['que je fusse','que tu fusses',"qu'il fût",'que nous fussions','que vous fussiez',"qu'ils fussent"],'Very formal and literary.','Il fallait qu’il fût présent.','He had to be present.'),
]
INTRO=8.0; SEC=24.0; OUTRO=10.0; N=len(T); DUR=INTRO+N*SEC+OUTRO
def wrap(c,s,fam,size,maxw,bold=False):
    font(c,fam,size,bold); words=s.split(); lines=[]; cur=''
    for w_ in words:
        tt=(cur+' '+w_).strip()
        if c.text_extents(tt)[4]<=maxw: cur=tt
        else: lines.append(cur); cur=w_
    lines.append(cur); return lines
def frame(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
    c.set_source_rgb(*CREAM); c.paint()
    if t<INTRO:
        a=ph(t,0,.6)*(1-ph(t,INTRO-.6,INTRO)); dy=(1-ph(t,0,.8))*30
        text(c,'FRENCH VERBS · EVERY TENSE',960,330+dy,SAN,34,GOLD,a,align='c')
        text(c,'être',960,520+dy,SER,200,NAVY,a,align='c')
        text(c,'to be  ·  exister, se trouver',960,610+dy,SAN,44,SLATE,a,bold=False,align='c')
        text(c,f'{N} tenses, from A1 to C2, with examples',960,720+dy,SAN,40,NAVY,a,align='c')
        text(c,'Chapters are in the description',960,790+dy,SAN,32,SLATE,a*.8,bold=False,align='c')
        return s
    if t>=INTRO+N*SEC:
        tt=t-(INTRO+N*SEC); a=ph(tt,0,.6)
        c.set_source_rgba(*NAVY,a); c.paint()
        text(c,'Practise être in every tense',960,380,SER,84,CREAM,a,align='c')
        text(c,'7,000 verbs · every tense · daily reminders',960,470,SAN,42,GOLD,a,align='c')
        text(c,'Pratique Français',960,620,SER,110,CREAM,a,align='c')
        rr(c,700,680,520,86,43); c.set_source_rgba(*RUST,a); c.fill()
        text(c,'Link in the description',960,737,SAN,40,WHITE,a,align='c')
        text(c,'Next: avoir in every tense',960,880,SAN,38,CREAM,a*.75*ph(tt,1.5,2.2),bold=False,align='c')
        return s
    i=int((t-INTRO)//SEC); lt=(t-INTRO)-i*SEC; name,lvl,forms,tip,ex,en=T[i]; forms=[f.replace("'",'’') for f in forms]
    a=ph(lt,0,.5)*(1-ph(lt,SEC-.5,SEC))
    # top bar
    text(c,'Pratique Français',120,90,SER,34,NAVY,.85)
    text(c,f'être · {i+1} / {N}',1800,90,SAN,30,SLATE,1,bold=False,align='r')
    c.set_source_rgba(*LINE,1); c.rectangle(120,115,1680,3); c.fill()
    c.set_source_rgba(*RUST,1); c.rectangle(120,115,1680*((i+min(lt/SEC,1))/N),3); c.fill()
    # left: navy card
    dx=(1-ph(lt,0,.5))*-40
    rr(c,120+dx,170,800,330,40); c.set_source_rgba(*NAVY,a); c.fill()
    text(c,'ÊTRE · TO BE',180+dx,245,SAN,30,GOLD,a)
    lines=wrap(c,name,SER,84,680,True)
    sz=84
    if len(lines)>1:
        sz=64; lines=wrap(c,name,SER,sz,680,True)
    y=345 if len(lines)==1 else 300
    for ln in lines: text(c,ln,176+dx,y,SER,sz,CREAM,a); y+=68
    rr(c,180+dx,425,120,52,26); c.set_source_rgba(*RUST,a); c.fill()
    text(c,lvl,240+dx,462,SAN,30,WHITE,a,align='c')
    text(c,'Level',320+dx,462,SAN,28,CREAM,a*.75,bold=False)
    # left: tip card
    ta=a*ph(lt,7.5,8.3)
    if ta>0:
        rr(c,120,540,800,420,40); c.set_source_rgba(*WHITE,ta); c.fill()
        text(c,'TIP',180,610,SAN,28,GOLD,ta)
        y=665
        for ln in wrap(c,tip,SAN,36,680): text(c,ln,180,y,SAN,36,NAVY,ta,bold=False); y+=48
        ea=a*ph(lt,11.0,11.8); y+=30
        text(c,'EXAMPLE',180,y,SAN,28,GOLD,ea); y+=55
        for ln in wrap(c,ex,SER,44,680,True): text(c,ln,180,y,SER,44,NAVY,ea); y+=54
        for ln in wrap(c,en,SAN,32,680): text(c,ln,180,y+4,SAN,32,SLATE,ea,bold=False); y+=42
    # right: conjugation card
    rr(c,1000,170,800,790,40); c.set_source_rgba(*WHITE,a); c.fill()
    for k,f in enumerate(forms):
        y0=170+k*131
        if k: c.set_source_rgba(*LINE,a); c.rectangle(1000,y0,800,2); c.fill()
        ra=a*ph(lt,1.5+k*.8,1.9+k*.8)
        ox=(1-ph(lt,1.5+k*.8,1.9+k*.8))*30
        text(c,f,1060+ox,y0+82,SER,50,NAVY,ra)
    return s
def chapters():
    out=['0:00 Introduction']
    for i,(name,lvl,*_ ) in enumerate(T):
        sec=int(INTRO+i*SEC); out.append(f'{sec//60}:{sec%60:02d} {name} ({lvl})')
    sec=int(INTRO+N*SEC); out.append(f'{sec//60}:{sec%60:02d} Practise in the app')
    return out
if __name__=='__main__':
    if sys.argv[1:2]==['chapters']: print('\n'.join(chapters())); print(DUR); sys.exit()
    if len(sys.argv)>1:
        for tt in sys.argv[1:]: frame(float(tt)).write_to_png(f'./L_{tt}.png')
        sys.exit()
    out='./long_video.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-tune','stillimage',out],stdin=subprocess.PIPE)
    prev=None
    for n in range(int(DUR*FPS)):
        p.stdin.write(bytes(frame(n/FPS).get_data()))
    p.stdin.close(); p.wait(); print('done',DUR)
