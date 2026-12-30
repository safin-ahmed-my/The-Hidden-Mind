import os,sys,re,importlib
PJ=os.environ['PJ']; MS=PJ.endswith('m'); VN=PJ[:2]   # PJ = p6m | p7 | p7m
import p6kit, p6sc
p6sc=p6sc if VN=='p6' else importlib.import_module(VN+'sc')
from p6kit import *
from p6sc import *
if VN=="p7": from p7sc import *
if VN=="p8": from p8sc import *
from bunyi import mixdown
LT6={'b':('PART 1','The red circle'),'c':('PART 2','Three seconds'),'d':('PART 3','The psychology'),'e':('PART 4','Five habits'),'f':('PART 5','The six words'),'g':('PART 6','How to learn it'),'h':('THE END','The coin')}
_bgc={}
def _kertas():
    r=np.random.RandomState(5); n=cv2.GaussianBlur(r.randn(H,W).astype(np.float32),(0,0),1.1)*5+cv2.GaussianBlur(cv2.resize(r.randn(H//8,W//8).astype(np.float32),(W,H)),(0,0),6)*7
    y=np.linspace(0,1,H)[:,None]; o=np.zeros((H,W,4),np.uint8); o[...,3]=255
    for c,(a_,b_) in enumerate(((236,214),(249,238),(255,250))): o[...,c]=np.clip(a_+(b_-a_)*y+n,0,255)
    return surf(o),o
from teksx import *
import teksx; teksx._fix()
KT=[None]
def latar(k,g,t,p):
    KT[0]=KT[0] or _kertas(); i='abcdefgh'.index(p); h6.FL=[PA]; k.c.set_source_surface(KT[0][0],0,0); k.c.paint(); c=WASH[i]
    basuh(k,W*.16,H*.12,W*.26 if LB else W*.5,c,.34,11+i); basuh(k,W*.90,H*.88,W*.24 if LB else W*.5,c,.30,31+i)
    for j in range(16): r=random.Random(j*7+i); xx=(r.random()*W+t*(5+7*r.random()))%W; yy=(r.random()*H-t*(6+9*r.random()))%H; k.circ(xx,yy,3+5*r.random(),c,.10+.12*r.random())
def tagl(k): 
    w=tw_('THE HIDDEN MIND','D7',30)+76; x,y=(44,40) if LB else (40,146); k.rr(x,y,w,56,28,'#0B0B14',.72); k.rr(x,y,w,56,28); k.st(WH,2,.18); k.circ(x+30,y+28,8,'#FFD60A'); txt(k,x+50,y+28,'THE HIDDEN MIND',30,WH,'D7','lm')
def frasa(k,t,L,ph):
    P_,hi,at=ph; t0=L.w(at)-.15 if at else L.t0+.2; u=t-t0
    if u<=0: return
    sz=132 if len(P_)>1 else 150
    if LB:
        while max(tw_(l,'D9',sz) for l in P_)>690: sz*=.96
    else:
        sz=110
        while max(tw_(l,'D9',sz) for l in P_)>930: sz*=.96
    for i,l in enumerate(P_):
        s=spr(u,i*.12,.5); ww=tw_(l,'D9',sz); y=(450 if LB else 330)+(i-(len(P_)-1)/2)*sz*1.14; x=(96+ww/2) if LB else W/2
        if s<=0: continue
        k.lay(x,y,s,-.012 if i in hi else 0)
        if i in hi: k.rr(-ww/2-24,-sz*.52,ww+48,sz*1.02,24,RED); txt(k,0,0,l,sz,'#FFFFFF','D9')
        else: txt(k,0,0,l,sz,'#FFFFFF' if L.id in NT_ else LN,'D9')
        k.end()
ZM=[1.]
def pentas(k,g,sh=1):
    for q in (k,g):
        q.c.save()
        if LB: q.c.translate(1330 if sh else 960,480); q.c.scale(.80*ZM[0],.80*ZM[0]); q.c.translate(-540,-810)
        else: q.c.translate(0,20); q.c.translate(540,800); q.c.scale(.93*ZM[0],.93*ZM[0]); q.c.translate(-540,-760)
LAST=[None]
def lukis(k,g,t,L):
    ph=p6sc.PH.get(L.id); ph=ph if ph and ph[0] else None; old=[z for z in NY] if LAST[0]==(L.id,LB) else []; NY.clear(); LAST[0]=(L.id,LB)
    ZM[0]=1+.045*io(t,L.t0,max(3.,L.e-L.t0)); pentas(k,g,bool(ph)); [basuh(k,*z,sd=71+n) for n,z in enumerate(old)]; OZ[0]=p6sc.OZS.get(L.id,1.); p6sc.SC[L.id](k,g,t,t-L.t0,L); OZ[0]=1.; k.c.restore(); g.c.restore(); ZM[0]=1.
    if ph: frasa(k,t,L,ph)
def tamat(k,g,t,u,q):
    latar(k,g,t,'h'); y=H*.30; sz=120 if LB else 118
    while max(tw_(l,'D9',sz) for l in q)>W*.88: sz*=.96
    basuh(k,W/2,H*.42,W*.30 if LB else W*.55,GO,.5,5)
    for i,l in enumerate(q):
        s=spr(u,i*.12,.5); ww=tw_(l,'D9',sz)
        if s>0: k.lay(W/2,y+i*sz*1.14,s); (k.rr(-ww/2-24,-sz*.52,ww+48,sz*1.02,24,RED) if i==len(q)-1 else 0); txt(k,0,0,l,sz,'#FFFFFF' if i==len(q)-1 else LN,'D9'); k.end()
    s=spr(u,.5,.5)*(1-.05*math.exp(-((u-1.45)/.08)**2)); by=H*.62 if LB else H*.53
    if s>0: k.lay(W/2,by,s); k.rr(-300,-74,600,148,74,'#E8364A' if u<1.5 else '#3A4A5E'); txt(k,0,2,'SUBSCRIBE' if u<1.5 else 'SUBSCRIBED',66,WH,'D8'); k.end()
    m=e3(u,.8,.5); (curs(k,W/2+170+(1-m)*300,by+20+(1-m)*300,1.4,col=LN),ripple(k,W/2+170,by+20,u-1.45,LN,150)) if u>.8 else 0; ktx(k,W/2,by+196,'Cerita baharu setiap minggu' if MS else 'A new story every week',46,u-.7,LN,'D6',stag=.012)
def kulit(k,g,v,thumb=0):
    h6.TT[0]=1.; latar(k,g,1.,CB[v[-4:] if v.endswith('long') else v[-2:]]); pentas(k,g,1); (None if LB else k.c.translate(0,(330 if len(CV[v])>2 else 210)/.93)); p6sc.KU[VN+v[len(PJ):]](k,g); k.c.restore(); g.c.restore(); P_=CV[v]; sz=176 if LB else 150
    lim=(880 if VN=='p6' else 800) if LB else 980
    while max(tw_(l,'D9',sz) for l in P_)>lim: sz*=.97
    for i,l in enumerate(P_):
        ww=tw_(l,'D9',sz); y=(H/2+(i-(len(P_)-1)/2)*sz*1.12) if LB else 300+i*sz*1.10; x=80+ww/2 if LB else W/2; h_=i>=len(P_)-(2 if len(P_)==4 and v.endswith('long') else 1)
        (k.rr(x-ww/2-24,y-sz*.53,ww+48,sz*1.05,22,RED) if h_ else 0); txt(k,x,y,l,sz,LN if not h_ and VN+v[len(PJ):] not in CNT_ else '#FFFFFF','D9')
def bingkai(k,g,t,n,D):
    h6.TT[0]=t; k.t=t; k.g_=g
    if n<2: kulit(k,g,D.v); tagl(k); return
    if t>=D.end: tamat(k,g,t,t-D.end,EQ[D.v])
    else:
        L=D.at(t); i=D.L.index(L); nx=D.L[i+1] if i+1<len(D.L) else None; ti=0
        if nx and nx.p!=L.p and D.v.endswith('long') and t>L.e+.30: # part title
            u=t-L.e-.30; latar(k,g,t,nx.p); basuh(k,W/2,H*.48,(W*.34 if LB else W*.6)*(.8+.2*e3(u,0,.6)),WASH['abcdefgh'.index(nx.p)],.8*cl(u/.35),9); a,b=LT_[nx.p]; ktx(k,W/2,H*.41,a,54,u,RED,'D8',stag=.03); ktx(k,W/2,H*.52,b,130,u-.12,LN,'D9',stag=.018); w=520*e3(u,.2,.6); k.rr(W/2-w/2,H*.62,w,7,3,RED)
        else:
            latar(k,g,t,L.p); lukis(k,g,t,L); u=t-L.t0; f=1-cl(u/.16); (k.c.rectangle(0,0,W,H),k.f('#33437C' if L.id in NT_ else PA,f*.9)) if f>0 and i else 0
            if VN=='p8': [k.rr(-20,1180+i*10,W+40,10,0,'#0A0D22',.72*min(1,(i+1)/22)) for i in range(75)]
            G,q=D.cap(t); kcap(k,t,G,H-104 if LB else 1430,64 if LB else 88,'#FFFFFF' if L.id in NT_ else LN,GO if L.id in NT_ else '#DE3B22','D8',until=q,shade=None,mw=1500 if LB else 940) if G else 0
    tagl(k)
    if t>D.tot-.3: k.c.rectangle(0,0,W,H); k.f(PA,min(1,(t-D.tot+.3)/.3))
def bunyi_(D):
    E=[]
    for i,l in enumerate(D.L):
        if i and D.L[i-1].p!=l.p and D.v.endswith('long'): E+=[(D.L[i-1].e+.30,'swell',1.2,98),(D.L[i-1].e+.45,'imp',.5)]
        else: E.append((l.t0,'whoosh',.28)) if i else 0
        ph=p6sc.PH.get(l.id)
        if ph and ph[0] and ph[2]: E.append((l.w(ph[2])-.12,'pop',.8))
        for kd,w_,n,x in SFX.get(l.id,()): E.append((l.w(w_,n)-.08,kd)+x)
    return E+[(D.end,'whoosh',.4),(D.end+.5,'pop'),(D.end+1.45,'click'),(D.end+1.5,'ding')]
SFX=p6sc.SFX
def suara(D):
    ev=bunyi_(D); x=mixdown([tuple(e) for e in ev],D.tot); wf.write(f'x_{D.v}.wav',48000,(x.clip(-1,1)*32767).astype(np.int16)); tot=D.tot
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'../my/V_{D.v}.wav','-stream_loop','-1','-i','/home/claude/safin-ahmed-my/safin-videos/music/shafin_sad_piano.mp3','-i',f'x_{D.v}.wav','-filter_complex',f"[0:a]loudnorm=I=-16:TP=-2,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={tot},asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-27:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={tot-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.2:attack=40:release=500[m];[2:a]volume=0.42,aformat=channel_layouts=stereo,apad=whole_dur={tot}[f];[v][m][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]",'-map','[o]','-t',str(tot),f'A_{D.v}.wav'])
def bagi(v,a,b,out):
    """render frames a..b"""
    D=Tl(v); cv2.setNumThreads(1); g=GL(); k=S(W,H); k.D=2; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-g','60','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(a,b): random.seed(n); k.c.save(); bingkai(k,g,n/30,n,D); k.c.restore(); k.sf.flush(); assert k.c.status()==0 and g.c.status()==0,(v,n); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename(out+'.tmp.mp4',out)
def helaian(v,T,out,cols=6,sz=(480,270)):
    D=Tl(v); g=GL(); k=S(W,H); k.D=2; I=[]
    for t in T: k.c.save(); bingkai(k,g,t,int(t*30),D); k.c.restore(); random.seed(1); k.c.save(); bingkai(k,g,t,int(t*30),D); k.c.restore(); assert k.c.status()==0 and g.c.status()==0,t; I.append(Image.fromarray(arr(k)[...,[2,1,0]].copy()).resize(sz,Image.LANCZOS))
    o=Image.new('RGB',((sz[0]+4)*cols,(sz[1]+4)*((len(I)+cols-1)//cols))); [o.paste(x,((sz[0]+4)*(j%cols),(sz[1]+4)*(j//cols))) for j,x in enumerate(I)]; o.save(out,quality=86); print(out,o.size)
