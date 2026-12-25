from lib import *
DUR=18
def make(d,out,audio,stills=None):
    fr=d['lang']=='fr'; day=d['day']; states=[screen(x) for x in quiz_states(d)]
    v=d['verb']
    T=dict(intro=('Practise French verbs','Just open Pratique Français'),hook=(f'Conjugate “{v}”',f"{d['tense']}  ·  answer before the app does"),
      check=('Check your answers',f"{v} = {d['en']}"),prog=('Track your weak tenses','And practise exactly those'),
      end=((f'Day {day}/30','done?') if day else ('How many did','you get right?')),
      cm=('Comment your answer below' if day else 'Comment your score below'),pr='Practise 7,000 French verbs in',dl='Download on the App Store',bio='Link in bio')
    if fr: T=dict(intro=('Pratique les verbes','Ouvre Pratique Français'),hook=(f'Conjugue « {v} »',f"{d['tense']}  ·  réponds avant l’appli"),
      check=('Vérifie tes réponses',f"{v} = {d['en']}"),prog=('Suis tes points faibles','Et entraîne-toi dessus'),
      end=((f'Jour {day}/30','réussi ?') if day else ('Combien de','bonnes réponses ?')),
      cm=('Écris ta réponse en commentaire' if day else 'Écris ton score en commentaire'),pr='7 000 verbes à pratiquer dans',dl='Télécharger sur l’App Store',bio='Lien dans la bio')
    def frames(t):
        if t<2: return intro_frame(t,*T['intro'],states[0],day,fr)
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(*CREAM); c.paint(); pill2(c,day,fr)
        h=T['hook'] if t<7 else T['check'] if t<12.3 else T['prog']
        c.select_font_face(SER,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(62); size=min(62,62*960/c.text_extents(h[0])[4])
        text(c,h[0],320,SER,size,NAVY)
        c.select_font_face(SAN,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); c.set_font_size(36); size=min(36,36*960/c.text_extents(h[1])[4])
        text(c,h[1],382,SAN,size,RUST,bold=False)
        if t<12.3:
            n=0 if t<7 else min(6,int((t-7)/.55)+1); phone(c,states[7 if t>=10.5 else n])
        else: phone(c,PROG)
        if 4<=t<7:
            n=3-int(t-4); l=(t-4)%1; cy=PY+PH*.53
            c.arc(540,cy,120,0,2*math.pi); c.set_source_rgba(*NAVY,.95); c.fill()
            c.arc(540,cy,120,-math.pi/2,-math.pi/2+2*math.pi*(1-l)); c.set_source_rgb(*GOLD); c.set_line_width(12); c.stroke()
            text(c,str(n),cy+52,SER,150,CREAM)
        a=ph(t,14.5,15)
        if a>0:
            c.rectangle(0,0,W,H); c.set_source_rgba(*NAVY,a); c.fill()
            text(c,T['end'][0],620,SER,92,CREAM,a); text(c,T['end'][1],735,SER,92,CREAM,a)
            text(c,T['cm'],860,SAN,44,GOLD,a)
            text(c,T['pr'],1030,SAN,40,CREAM,a,bold=False); text(c,'Pratique Français',1140,SER,90,CREAM,a)
            rr(c,200,1215,680,100,50); c.set_source_rgba(*RUST,a); c.fill(); text(c,T['dl'],1279,SAN,39,WHITE,a)
            text(c,T['bio'],1420,SAN,40,CREAM,a,bold=False)
        return s
    if stills: return [imsurf(frames(t)) for t in stills]
    encode(out,frames,audio,DUR*FPS)
