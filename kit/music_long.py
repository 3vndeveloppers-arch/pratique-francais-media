import numpy as np, wave
SR=44100; DUR=330.0; N=int(SR*DUR); t=np.arange(N)/SR
BPM=80; BEAT=60/BPM; BAR=4*BEAT
def mtof(m): return 440*2**((m-69)/12)
CH=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]]   # Fmaj7 Em7 Dm7 Cmaj7
ROOT=[41,40,38,36]
out=np.zeros((N,2)); rng=np.random.default_rng(7)
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i>=N or j<=i: return
    s=sig[:j-i]*gain; out[i:j,0]+=s*(1-pan*.5); out[i:j,1]+=s*(1+pan*.5)
cache={}
def tone(f,d,harm,atk,dec):
    k=(round(f,2),d,harm,atk,dec)
    if k in cache: return cache[k]
    tt=np.arange(int(d*SR))/SR
    s=sum(a*np.sin(2*np.pi*f*(n+1)*tt) for n,a in enumerate(harm))
    env=np.minimum(1,tt/atk)*np.exp(-tt/dec)*np.minimum(1,(d-tt)/.05)
    cache[k]=s*env; return cache[k]
tt=np.arange(int(.35*SR))/SR; kf=40+70*np.exp(-tt/.05)
KICK=np.sin(2*np.pi*np.cumsum(kf)/SR)*np.exp(-tt/.15)
def snare():
    n=rng.standard_normal(int(.18*SR)); y=np.zeros_like(n); p=0
    for i in range(len(n)): p=.75*p+.25*n[i]; y[i]=p
    return y*np.exp(-np.arange(len(n))/SR/.05)
SN=snare()
nb=int(np.ceil(DUR/BAR))
for b in range(nb):
    c=CH[b%4]; t0=b*BAR; sw=.03
    for k,m in enumerate(c): add(tone(mtof(m),BAR,(1,.35,.12),.01,1.6),t0+k*.015,pan=(k-1.5)*.2,gain=.045)   # e-piano chord
    for k,m in enumerate([c[3]+12,c[2]+12,c[1]+12,c[2]+12]):
        if (b+k)%3: add(tone(mtof(m),.9,(1,.2),.005,.35),t0+BEAT*(k+.5)+sw,pan=.3,gain=.03)             # sparse melody
    add(tone(mtof(ROOT[b%4]),BAR*.9,(1,.25),.02,1.2),t0,gain=.16)                                        # bass
    if b>=1:
        add(KICK,t0,gain=.22); add(KICK,t0+2*BEAT+BEAT/2,gain=.15)
        add(SN,t0+BEAT,gain=.12); add(SN,t0+3*BEAT,gain=.12)
# chapter chimes
for i in range(14):
    for m,dl in ((84,0),(88,.08),(91,.16)): add(tone(mtof(m),1.5,(1,.15),.003,.5),8.0+24*i+dl-0.1,gain=.035)
# gentle crackle bed
cr=(rng.random(N)<.0004)*rng.standard_normal(N)*.03; out[:,0]+=cr; out[:,1]+=np.roll(cr,57)
fade=np.minimum(1,t/2.0)*np.minimum(1,(DUR-t)/3.0); out*=fade[:,None]
out=np.tanh(out*1.4)/np.tanh(1.4); out*=0.7/np.abs(out).max()
with wave.open('track_long.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
