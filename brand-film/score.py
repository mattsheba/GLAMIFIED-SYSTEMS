"""Score + sound design for The blank line, synthesised (no samples, no licences). 100 BPM, D major, 27.6 s."""
import numpy as np, wave, os
SR=48000; DUR=27.6; N=int(SR*DUR); B=.6; rng=np.random.default_rng(7)
L=np.zeros(N+SR*4); R=np.zeros(N+SR*4)
F=lambda f:f/30
def put(x,t,g=1,pan=0):
    i=int(t*SR); L[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4)*1.2; R[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)*1.2
def lp(x,fc):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
hz=lambda m:440*2**((m-69)/12)
cache={}
def pluck(m,d=1.6,bright=.5,damp=.996):
    k=(m,d,bright,damp)
    if k in cache: return cache[k]
    f=hz(m); n=int(d*SR); P=SR/f; p=int(P-.5); frac=P-.5-p
    ex=rng.uniform(-1,1,p); ex=ex-np.roll(ex,int(p*.18)); ex=lp(np.tile(ex,3),1200+7000*bright)[p:2*p]
    out=np.zeros(n+p+2); out[:p]=ex; 
    i=p
    while i<n:                                   # one period at a time
        j=min(i+p-1,n); a=out[i-p:j-p]; b=np.concatenate([[out[i-p-1] if i>p else 0],out[i-p:j-p-1]]); out[i:j]=damp*((.5+.5*(1-frac)*.6)*a+(1-(.5+.5*(1-frac)*.6))*b); i=j
    x=out[:n]*np.minimum(1,np.arange(n)/60); x*=np.minimum(1,(n-np.arange(n))/2400)
    body=bp(x,90,260)*.5; x=x+body; x/=np.abs(x).max()+1e-9; cache[k]=x; return x
def gtr(m,b,g=.3,pan=-.25,**k): put(pluck(m,**k),b*B+rng.uniform(0,.006),g*rng.uniform(.88,1.05),pan)
def bass(m,b,g=.5,d=.9): x=lp(pluck(m,d,.12,.997),700); put(x/np.abs(x).max(),b*B,g,0)
def shaker(b,g):
    n=int(.07*SR); x=rng.normal(size=n)*np.exp(-np.arange(n)/(.016*SR))*np.minimum(1,np.arange(n)/300); put(bp(x,4500,11000),b*B,g,.35)
def clap(b,g):
    n=int(.16*SR); x=np.zeros(n)
    for o in (0,.011,.019): i=int(o*SR); x[i:]+=rng.normal(size=n-i)*np.exp(-np.arange(n-i)/(.02*SR))
    put(bp(x,900,3600),b*B,g,.15)
def drum(b,g,f=95):
    t=np.arange(int(.3*SR))/SR; put(np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*40))/40*2))*np.exp(-t*13),b*B,g,-.05)
# chords per half bar: D G A D ; arpeggio cells in 16ths, interlocking like a kalindula lead and thumb
CH=[(62,66,69,74),(67,71,74,79),(69,73,76,81),(62,66,69,74)]; BS=[38,43,45,38]
lead=[0,None,2,1,3,None,2,None]
def bar2(b0,ci,g=.3,second=False,skip=0):
    c=CH[ci%4]
    for i,n in enumerate(lead):
        if n is not None and i>=skip: gtr(c[n],b0+i*.25,g,d=1.1,bright=.55)
    if second:
        for i in (1,3,6,7): gtr(c[(i*2+ci)%4]+12,b0+i*.25,g*.42,pan=.5,d=.7,bright=.8,damp=.992)
def groove(b0,b1,g=.3,bs=True,perc=0,second=False):
    b=b0;i=0
    while b<b1-.01:
        bar2(b,i,g,second)
        if bs: bass(BS[i%4],b,.42); bass(BS[i%4]+(7 if i%2 else 12),b+1.25,.26,.5)
        if perc:
            for k in range(8): shaker(b+k*.25,(.10 if k%2==0 else .055)*perc)
            drum(b,.34*perc); drum(b+1.5,.2*perc,120)
            if perc>.8: clap(b+1,.16)
        b+=2;i+=1
# 0-72: one guitar, unhurried
for m,b,g in [(62,0,.34),(69,.5,.26),(74,1,.3),(73,1.5,.22),(69,1.75,.2),(66,2,.3),(64,2.75,.2),(62,3,.3),(57,3.5,.22)]: gtr(m,b,g,d=1.8)
# 72-138: the gap. Two notes, unresolved
gtr(57,5.2,.2,d=2.2); gtr(67,6.0,.14,d=2.0)
groove(F(144)/B,F(288)/B,.3,True,.45)
for m,b in [(69,16.3),(74,16.8),(76,17.3),(73,17.8),(69,18.3)]: gtr(m,b,.24,d=1.4)       # reading: thin
groove(F(342)/B,25,.3,True,.9)
for m,b in [(69,25.3),(76,25.8),(79,26.3),(78,26.8),(76,27.3)]: gtr(m,b,.24,d=1.4)
groove(28,38,.3,True,1.0,True)
for i,m in enumerate((45,57,64,69,74)): gtr(m,39.1+i*.09,.2,pan=-.3+i*.15,d=2.6)          # question over a held dominant
tail=len(L)
i0,i1=int(F(766)*SR),int(F(773.6)*SR); fade=np.linspace(1,.05,i1-i0); 
for c in (L,R): c[i0:i1]*=fade; c[i1:]*=0
for i,m in enumerate((38,50,57,62,66,69,74)): gtr(m,43+i*.035,.34,pan=-.4+i*.13,d=3.2,damp=.9985)
for m,b in ((78,44),(81,44.5),(86,45)): gtr(m,b,.16,pan=.3,d=1.8)
# clear the air before each hit, then let the music back in
env=np.ones(len(L)); tl=np.arange(len(L))/SR
for f,dep in ((72,.8),(259,.85),(288,.8),(450,.8),(566,.6),(684,.85)): env*=1-dep*np.interp(tl,[F(f)-.34,F(f)-.2,F(f)+.05,F(f)+.32],[0,1,1,0])
L*=env; R*=env
# ---- sound design ----
def noise(d): return rng.normal(size=int(d*SR))
def sl(t,g):                                                                              # blade: a short bright draw, then paper parting
    n=int(.17*SR); e=(np.arange(n)/n)**2.4; put(bp(noise(.17),2500,9000)*e,t-.17,g*.55,0)
    n=int(.4*SR); x=bp(noise(.4),500,3800); put(x*np.exp(-np.arange(n)/(.07*SR))*np.minimum(1,np.arange(n)/200),t,g*.6,0)
    tt=np.arange(int(.5*SR))/SR; put(sum(a*np.sin(2*np.pi*f*tt) for f,a in ((2630,.5),(4110,.3),(5870,.2)))*np.exp(-tt*16),t,g*.09,.1)
def whoosh(t,d,g,pan=0):
    n=int(d*SR); e=np.sin(np.pi*np.arange(n)/n)**2; put(bp(noise(d),250,1900)*e,t,g,pan)
def thud(t,g,f=70):
    tt=np.arange(int(.45*SR))/SR; x=np.sin(2*np.pi*(f*tt+2.2*(1-np.exp(-tt*30))))*np.exp(-tt*11); k=int(.03*SR); x[:k]+=.35*lp(noise(.03),2500)*np.exp(-np.arange(k)/(.006*SR)); put(x,t,g,0)
def tick(t,g,f=1500):
    n=int(.05*SR); put(bp(noise(.05),f*.6,f*1.8)*np.exp(-np.arange(n)/(.006*SR)),t,g,0)
def scribble(a,b,g):
    t=a
    while t<b: d=rng.uniform(.05,.11); n=int(d*SR); put(bp(noise(d),1800,5200)*np.sin(np.pi*np.arange(n)/n),t,g*rng.uniform(.5,1),-.1); t+=d+rng.uniform(.01,.05)
scribble(F(2),F(34),.085); scribble(F(146),F(186),.085)
for a in (212,224,236): scribble(F(a),F(a+8),.07)
for f in (72,288,450): sl(F(f),1.0); thud(F(f),.3,90)
sl(F(684),1.1); thud(F(684),.35,80)
for f in (138,336,498): whoosh(F(f-2),.42,.32)
thud(F(259),.85)
for k,f in enumerate((354,366,378,390,402)): thud(F(f+2),.24,120+k*14); tick(F(f+2),.2,2200)
tick(F(566),.55,1300)
whoosh(F(618),.75,.12,.5); tick(F(630),.3,1900)
whoosh(F(688),.6,.3,.5); whoosh(F(692),.6,.3,-.5); thud(F(706),.28,85)
t=F(774); tt=np.arange(int(2.6*SR))/SR                                                     # copper on copper
cl=sum(a*np.sin(2*np.pi*f*tt+p)*np.exp(-tt*d) for f,a,d,p in ((587.3,.5,2.2,0),(1174.6*1.003,.34,3.2,1),(1621,.28,5,2),(2437,.22,7,.5),(3710,.16,11,1.4),(5290,.1,16,.2)))
put(cl,t,.26,0); thud(t,1.0,62); n=int(.05*SR); put(bp(noise(.05),1500,9000)*np.exp(-np.arange(n)/(.008*SR)),t,.6,0)
# small room
def room(x,seed):
    r=np.random.default_rng(seed); n=int(.55*SR); ir=lp(r.normal(size=n),4200)*np.exp(-np.arange(n)/(.11*SR)); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; k=1<<int(np.ceil(np.log2(m)))
    return np.fft.irfft(np.fft.rfft(x,k)*np.fft.rfft(ir,k),k)[:len(x)]
l,r=L+.13*room(L,1),R+.13*room(R,2)
o=np.stack([l,r],1)[:N]; o=np.tanh(o*1.15)/1.15; o*=.9/np.abs(o).max(); o[-1200:]*=np.linspace(1,0,1200)[:,None]
os.makedirs('audio',exist_ok=True)
with wave.open('audio/score.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
