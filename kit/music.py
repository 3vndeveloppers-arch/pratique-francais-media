# usage: python3 music.py SEMITONES OUT.wav   (18 s original track; vary SEMITONES between reels: 0, 2, -3 ...)
import numpy as np, wave, sys
SR=48000; DUR=18.0; N=int(SR*DUR); t=np.arange(N)/SR
BPM=110; BEAT=60/BPM; BAR=4*BEAT
def mtof(m): return 440*2**((m+int(sys.argv[1])-69)/12)
# C - G - Am - F  (MIDI)
CH=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]
ROOT=[36,43,45,41]
out=np.zeros((N,2))
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*gain; out[i:j,0]+=s*(1-pan)*.5+s*.5*(1-abs(pan)); out[i:j,1]+=s*(1+pan)*.5+s*.5*(1-abs(pan))
def tone(f,d,harm=(1,.5,.25,.12),atk=.01,dec=None):
    tt=np.arange(int(d*SR))/SR; s=sum(a*np.sin(2*np.pi*f*(k+1)*tt) for k,a in enumerate(harm))
    env=np.minimum(1,tt/atk)
    env*=np.exp(-tt/dec) if dec else np.minimum(1,(d-tt)/.3)
    return s*env
rng=np.random.default_rng(3)
nbars=int(np.ceil(DUR/BAR))
for b in range(nbars):
    c=CH[b%4]; t0=b*BAR
    for m in c: add(tone(mtof(m),BAR+.3,harm=(1,.3,.1),atk=.6),t0,gain=.05)          # pad
    if b>=1:
        for k in range(8):                                                           # pluck arpeggio
            m=c[[0,1,2,1][k%4]]+12
            add(tone(mtof(m),.5,harm=(1,.4,.15),atk=.004,dec=.18),t0+k*BEAT/2,pan=(-.3 if k%2 else .3),gain=.11)
        for k in (0,2):                                                              # bass
            add(tone(mtof(ROOT[b%4]),BEAT*1.8,harm=(1,.35),atk=.01,dec=.5),t0+k*BEAT,gain=.22)
        for k in range(4):                                                           # kick
            if k in (0,2):
                tt=np.arange(int(.3*SR))/SR; f=45+80*np.exp(-tt/.04)
                add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/.12),t0+k*BEAT,gain=.35)
            n=rng.standard_normal(int(.06*SR)); n=np.diff(n,prepend=0)*np.exp(-np.arange(len(n))/SR/.015)
            add(n,t0+k*BEAT+BEAT/2,pan=.2,gain=.05)                                  # offbeat hat
add(tone(1200,.1,harm=(1,.3),atk=.002,dec=.03),.85,gain=.22)
# countdown ticks
for tk in (2.0,3.0,4.0):
    add(tone(1760,.12,harm=(1,.2),atk=.002,dec=.03),tk+2.0,gain=.18)
# answer chimes (rising)
for i,m in enumerate([76,79,81,84,86,88]):
    add(tone(mtof(m),.8,harm=(1,.25),atk=.003,dec=.25),7.0+.55*i,gain=.09)
# end shimmer under CTA
for m in (72,76,79,84): add(tone(mtof(m),3.0,harm=(1,.2),atk=.02,dec=1.2),14.6,gain=.05)
# master: fade in/out, soft limit
fade=np.minimum(1,t/1.0)*np.minimum(1,(DUR-t)/1.5); out*=fade[:,None]
out=np.tanh(out*1.6)/np.tanh(1.6); out*=0.8/np.abs(out).max()
pcm=(out*32767).astype(np.int16)
with wave.open(sys.argv[2],'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
