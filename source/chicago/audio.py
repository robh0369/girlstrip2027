"""Chicago hype video sound: original house track, train sounds, conductor voice. Run: python3 audio.py out.wav"""
import numpy as np,subprocess as S,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;T=61.0;OFF=0;N=int(T*SR);r=np.random.default_rng(7);B=.5
f=lambda m:440*2**((m-69)/12);tm=lambda d:np.arange(int(d*SR))/SR
def flt(x,k,c,o=2):return sosfilt(butter(o,c,k,fs=SR,output='sos'),x)
dry=np.zeros((2,N));wet=np.zeros((2,N));drum=np.zeros((2,N));duck=np.ones(N)
def add(t,x,g=1,pan=0,bus=None,send=0):
    i=int((t+OFF)*SR)
    if i>=N:return
    x=x[:N-i];b=dry if bus is None else bus
    for c,p in((0,1-pan),(1,1+pan)):
        b[c,i:i+len(x)]+=x*g*p
        if send:wet[c,i:i+len(x)]+=x*g*p*send
def kick(t,g=.9):
    x=tm(.34);ph=2*np.pi*np.cumsum(47+130*np.exp(-x*36))/SR
    add(t,np.sin(ph)*np.exp(-x*8.5)+.25*r.standard_normal(len(x))*np.exp(-x*400),g,bus=drum)
    i=int((t+OFF)*SR);n=int(.3*SR);
    if i<N:e=.3+.7*np.minimum(1,np.arange(n)/n*1.25)**1.4;duck[i:i+n]=np.minimum(duck[i:i+n],e[:max(0,min(n,N-i))])
def nz(d,dec,lo,hi):x=tm(d);return flt(r.standard_normal(len(x)),'bandpass',[lo,hi])*np.exp(-x*dec)
def clap(t,g=.5):
    for k in range(3):add(t+k*.011,nz(.05,70,900,6000),g*.7,bus=drum)
    add(t+.03,nz(.22,17,900,7000),g,bus=drum,send=.25)
def hat(t,g=.2,o=False,p=.15):add(t,nz(.2 if o else .05,14 if o else 75,7000,16000),g,p,bus=drum)
def bass(t,m,d,g=.42):
    x=tm(d);w=2*np.pi*f(m)*x;y=np.sin(w)+.45*np.sin(2*w)*np.exp(-x*9)+.22*np.sin(3*w)*np.exp(-x*14);add(t,np.tanh(1.4*y)*np.minimum(1,x*250)*np.minimum(1,(d-x)*50),g)
def piano(t,ms,d=.42,g=.1,br=1):
    x=tm(d+.35)
    for j,m in enumerate(ms):
        y=sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*x+j)*np.exp(-x*(2.2+1.5*k))*br**k/k**.9 for k in range(1,8))
        add(t,y*np.minimum(1,x*900)*np.minimum(1,(d+.35-x)*8),g,(j-1.5)*.18,send=.3)
def pad(t,ms,d,g=.03,cut=1400):
    x=tm(d);y=np.zeros((2,len(x)))
    for m in ms:
        for k,p in((-1,-.6),(0,0),(1,.6)):
            s=2*((f(m)*(1+k*.004)*x+r.random())%1)-1
            y[0]+=s*(1-p);y[1]+=s*(1+p)
    e=np.minimum(1,x*6)*np.minimum(1,(d-x)*5)
    for c in(0,1):
        z=flt(y[c],'lowpass',cut)*e*g;i=int((t+OFF)*SR);z=z[:N-i];dry[c,i:i+len(z)]+=z;wet[c,i:i+len(z)]+=z*.4
def bell(t,m,g=.2,dec=2.2,p=0):
    x=tm(2.4);y=(np.sin(2*np.pi*f(m)*x)+.35*np.sin(2*np.pi*f(m)*2.76*x)*np.exp(-x*5)+.12*np.sin(2*np.pi*f(m)*5.4*x)*np.exp(-x*12))*np.exp(-x*dec)*np.minimum(1,x*700);add(t,y,g,p,bus=fx,send=.35)
fx=np.zeros((2,N))
def ding(t,g=.3):bell(t,79,g);bell(t+.48,75,g)
def clack(t,g=.3):
    for d in(0,.085):add(t+d,nz(.06,60,350,2600)+.8*np.sin(2*np.pi*150*tm(.06))*np.exp(-tm(.06)*50),g,-.2 if d else .2,bus=fx,send=.3)
def rumble(t,d,g,shape):
    x=tm(d);y=flt(r.standard_normal(len(x)),'bandpass',[45,420])*3+flt(r.standard_normal(len(x)),'bandpass',[1800,5200])*.35;add(t,y*shape(x/d),g,bus=fx)
def whoosh(t,d=1.0,g=.34):rumble(t-d*.5,d,g,lambda u:np.sin(np.pi*u)**2);clack(t-.1,.22);clack(t+.12,.18)
def riser(t,d,g=.14):x=tm(d);u=x/d;add(t,flt(r.standard_normal(len(x)),'highpass',1500)*u**2.4,g,bus=fx,send=.2)
def crash(t,g=.22):add(t,nz(1.8,2.6,3000,15000),g,.05,bus=fx,send=.3)
CH=[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,65]];RT=[33,29,36,31]
def house(t0,beats,start=0,lvl=1,pn=True,sw=False):
    for k in range(beats):
        t=t0+k*B;c=(start+k//4)%4;kick(t,.88*lvl);hat(t+.25,.2*lvl,True)
        for q in(.125,.375):hat(t+q,.07*lvl,p=-.3)
        if k%2:clap(t,.36*lvl)
        for q,o,d in((0,0,.16),(.25,12,.14),(.375,0,.1)) if k%2==0 else((.125,0,.12),(.25,7,.12),(.375,12,.1)):bass(t+q,RT[c]+12+o-(12 if o>7 else 0)*0,d,.3*lvl)
        if k%4==0:pad(t,CH[c],min(4,beats-k)*B,.02*lvl)
        if pn:
            for q in({0:(0,.375),1:(.25,),2:(.125,.375),3:(.25,)}[k%4]):piano(t+q,[m+12 for m in CH[c]],.16 if q else .2,.062*lvl)
# --- arrangement
rumble(0,4.5,.12,lambda u:(1-u)**.6);ding(.2);
for k in range(12):clack(2+k*.625,.12+.008*k)
for k in range(14):
    if k>2:hat(2.5+k*B+.25,.08+.006*k,True)
    kick(2.5+k*B,.3+.03*k)
pad(2.5,CH[0],2,.012,500);pad(4.5,CH[1],2,.014,700);pad(6.5,CH[2],2,.016,1000);pad(8.5,CH[3],1,.018,1700)
riser(7.5,2.3,.16);[clap(9+k*.125,.1+.03*k) for k in range(5)]
whoosh(7.6,1.6,.4);crash(10);house(10,4,0,1.05);whoosh(12.05);crash(12,.12);house(12,21,0,.95)
whoosh(22.55);crash(22.5,.2);house(22.5,12,1,1)
OFF=6  # everything below was timed before the Saturday stop was added
whoosh(22.55);crash(22.5,.14);house(22.5,8,0,.9)
# "Ma'am" : tape stop, silence, second one alone
x=tm(.5);add(26.5,np.sin(2*np.pi*np.cumsum(220*(1-x/.5)**1.5+20)/SR)*(1-x/.5),.16,bus=fx)
bell(28.62,55,.12,5);clack(28.75,.25);riser(28.75,.75,.12)
whoosh(29.55);crash(29.5,.2);house(29.5,10,0,.95,pn=False);
for k in range(5):piano(29.5+k*1.0+.25,[m+12 for m in CH[(k//2)%4]],.12,.05)
crash(34.5,.24);house(34.5,6,2,1.12);riser(36.5,1,.12)
whoosh(37.55);
for j,c in enumerate((2,0,1)):
    t=37.5+2*j;pad(t,CH[c],2,.022,1100);[piano(t+q,[m+12 for m in CH[c]],.5,.06) for q in(0,.75,1.5)];bass(t,RT[c]+12,.7,.24);bass(t+1,RT[c]+12,.5,.2)
    for k in range(4):hat(t+k*B+.25,.1,True);(kick(t+k*B,.5) if k%2==0 else clap(t+k*B,.14))
[clack(43.6+k*.55,.2-.03*k) for k in range(3)];ding(43.05,.12);riser(44.5,1,.16)
whoosh(45.55);crash(45.5,.24);house(45.5,9,0,1.1);kick(50,.95);crash(50,.2);bass(50,45,.3,.3)
ding(51.5,.34);rumble(52.1,2.9,.3,lambda u:np.minimum(1,u*2.2)*np.minimum(1,(1-u)*2.5));[clack(52.6+k*max(.22,.5-.045*k),.2) for k in range(7)]
for k in range(5):kick(52.5+k*B,.5);hat(52.75+k*B,.09,True)
pad(52.5,CH[2],2.5,.02,1200);piano(52.5,[m+12 for m in CH[2]],1.6,.08)
# hush the bed for the joke
g=np.ones(N);a=lambda t:int(t*SR);g[a(32.75):a(35.0)]=0;g[a(32.5):a(32.75)]=np.linspace(1,0,a(32.75)-a(32.5));g[a(35.0):a(35.05)]=np.linspace(0,1,a(35.05)-a(35.0))
ir=np.stack([r.standard_normal(int(1.3*SR))*np.exp(-tm(1.3)*4.6) for _ in(0,1)]);ir=np.stack([flt(z,'bandpass',[250,6500]) for z in ir]);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
rv=np.stack([fftconvolve(wet[c],ir[c])[:N] for c in(0,1)])
music=((dry*duck+rv*.55*(.5+.5*duck)+drum*.8)*g+fx*.9)
# --- voice
def load(n):
    y=np.frombuffer(S.run(['ffmpeg','-v','error','-i',f'voice/{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
    return y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.115
vo=np.zeros(N)
def pa(y):
    z=np.tanh(flt(y,'bandpass',[380,3600],2)*5)*.2;d=int(.09*SR);z2=z.copy();z2[d:]+=.28*z[:-d];return z2*1.15
# file: (cut from, cut to, place at, loudspeaker effect). The laugh in "open" (4.46-5.04) is left out.
V={'open':[(0,2.02,1.5,1),(2.03,2.89,3.51,0),(2.89,3.64,4.5,0),(3.64,4.46,5.44,0),(5.04,6.11,7.49,0),(6.11,7.4,8.62,0)],
'friday':[(0,1.25,12.0,1),(1.3,2.85,13.36,0),(2.95,5.12,14.74,0),(5.28,7.42,17.42,0),(7.48,9.95,19.87,0)],
'saturday':[(0,1.28,22.78,1),(1.35,3.68,24.1,0),(3.68,4.4,26.65,0),(4.4,5.6,27.35,0)],
'armitage':[(0,.9,29.0,1),(1.05,3.5,30.15,0),(3.6,4.3,33.05,0),(4.4,5.45,33.9,0)],
'bar':[(0,1.52,35.8,0),(1.55,3.55,37.4,0),(3.66,5.6,39.26,0)],
'sunday':[(0,.92,43.43,1),(.98,1.7,44.55,0),(1.7,2.96,45.33,0),(2.96,4.7,46.78,0),(4.75,6.05,49.3,0)],
'end':[(.05,.96,51.48,0),(.98,1.64,52.62,0),(1.66,2.82,53.6,0),(2.95,4.05,54.77,0),(4.08,5.3,56.19,1)]}
for n,cuts in V.items():
    y=load(n)
    for s0,e0,at,p in cuts:
        z=y[int(s0*SR):int(e0*SR)].copy();h=int(.012*SR);z[:h]*=np.linspace(0,1,h);z[-2*h:]*=np.linspace(1,0,2*h)
        if p:z=pa(z)
        i=int(at*SR);z=z[:N-i];vo[i:i+len(z)]+=z
vo=flt(vo,'highpass',80);c=np.sqrt(np.maximum(1e-9,flt(vo**2,'lowpass',12,1)));gain=np.where(c>.1,(c/.1)**-.45,1);vo=vo*gain*1.5
env=np.sqrt(np.maximum(0,flt(vo**2,'lowpass',3,1)));dk=1-.62*np.clip(env/.07,0,1)
vv=np.stack([fftconvolve(vo,ir[c])[:N] for c in(0,1)])*.045
music*=.30/np.sqrt((music**2).mean())*.42
out=music*dk+vo+vv;fade=np.ones(N);fade[a(60.2):]=np.linspace(1,0,N-a(60.2));out*=fade
def lim(x):
    pk=np.abs(x).max(0);from_=np.maximum(1,pk/.86);w=int(.004*SR)
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    return x/uniform_filter1d(maximum_filter1d(from_,2*w+1),2*w+1)
out=lim(out*1.6)
wavfile.write('/tmp/raw.wav',SR,(np.clip(out,-1,1).T*32767).astype(np.int16));wavfile.write('/tmp/vo.wav',SR,(np.clip(vo,-1,1)*32767).astype(np.int16))
S.run(['ffmpeg','-v','error','-y','-i','/tmp/raw.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',sys.argv[1]])
mr=np.sqrt(((music*dk).mean(0)[vo.__abs__()>.05]**2).mean());print('voice/music dB while talking',round(20*np.log10(np.sqrt((vo[abs(vo)>.05]**2).mean())/mr),1))
