# production engine: cover (first 2 frames), scenes by spoken word, captions, end card, sounds
import sys,json,subprocess,os,bisect,re
from gaya1 import *
from gaya2 import *
from gaya3 import *
from bunyi import mixdown
LEAD=.12; TAIL=2.7; VD='../my/'
FX={'Kei':'"K"','kei':'"K"'}
class Vd:
    def __init__(s,v):
        X=json.load(open(f'{VD}tl_{v}.json')); s.v=v; W_=[dict(w=a['w'],s=a['s']+LEAD,e=a['e']+LEAD) for a in X['words']]; i=0
        while i+2<len(W_):
            j=''.join(re.sub(r'\W','',a['w']) for a in W_[i:i+3])
            if j in('APK','OTP'): W_[i:i+3]=[dict(w=j+re.sub(r'\w','',W_[i+2]['w']),s=W_[i]['s'],e=W_[i+2]['e'])]
            i+=1
        for a in W_:
            b=re.sub(r'[^\w-]','',a['w']); a['w']=a['w'].replace(b,FX.get(b,b)) if b else a['w']
        s.W=W_; s.B=[a['s']+LEAD-.05 for a in X['sent']]; s.B[0]=0; s.S=X['sent']; s.end=LEAD+X['d']+.18; s.tot=s.end+TAIL; s.E=env(v) ; s.G=[]; g=[]
        for a in W_:
            g.append((a['w'],a['s'],a['e'])); n=sum(len(z[0]) for z in g)
            if len(g)>=4 or n>=19 or a['w'][-1] in '.?!' or (a['w'][-1]==',' and len(g)>=2): s.G.append(g);g=[]
        if g: s.G.append(g)
        for i in range(len(s.G)-1,0,-1):   # no lone short word unless it is a whole sentence
            if len(s.G[i])==1 and s.G[i-1][-1][0][-1] not in '.?!,' and sum(len(z[0]) for z in s.G[i-1])+len(s.G[i][0][0])<24: s.G[i-1]+=s.G.pop(i)
    def w(s,x,n=0):
        U=x[0].isupper(); L=[a['s'] for a in s.W if (re.sub(r'\W','',a['w']) if U else re.sub(r'\W','',a['w']).lower()).startswith(x)]; assert L,(s.v,x); return L[min(n,len(L)-1)]
    def cap(s,t):
        for g,n in zip(s.G,s.G[1:]+[None]):
            u=min(g[-1][2]+.45,n[0][1]-.04 if n else s.end)
            if g[0][1]-.05<=t<u: return g,u
        return None,0
    def amp(s,t): i=int((t-LEAD)*30); return float(s.E[min(max(i,0),len(s.E)-1)])
    def sen(s,t): return max(0,bisect.bisect_right(s.B,t)-1)
STY=dict(neon=dict(fg=WH,acc=CY1,btn=('#B45CFF','#5B22F0'),bg=lambda k,g,t:(n_bg(k,g,t),emit(k,g))),kad=dict(fg=WH,acc=LI,btn=('#8FE653','#3B8A22'),bg=lambda k,g,t:(c_bg(k,g,t),emit(k,g))),chat=dict(fg=WH,acc='#FFD60A',btn=CB,bg=lambda k,g,t:(h_bg(k,g,t,.12),emit(k,g))),putih=dict(fg=IK,acc='#FF4B1F',btn=('#FF7A4A','#E8361A'),bg=lambda k,g,t:w_bg(k,t,'#FFB52E')),orb=dict(fg=WH,acc='#FFD9A0',btn=('#FF7FA2','#C93A7A'),bg=lambda k,g,t:(o_bg(k,g,t),emit(k,g))),kaca=dict(fg=WH,acc='#FFE14A',btn=('#3FBF7F','#0E7F5A'),bg=None))
def fit(L,w,sz,mw=960):
    while max(tw_(l,w,sz) for l in L)>mw: sz*=.97
    return sz
def headl(k,L,y,st,sz=178,hi=(),u=9,lh=1.04):
    sz=fit(L,'D9',sz); f=STY[st]
    for i,l in enumerate(L):
        yy=y+(i-(len(L)-1)/2)*sz*lh; z=spr(u,i*.10,.5) if u<3 else 1
        if z>0:
            k.lay(W/2,yy,z)
            if i in hi and st!='putih': ww=tw_(l,'D9',sz); k.rr(-ww/2-26,-sz*.50,ww+52,sz*.98,26,f['acc']); txt(k,0,0,l,sz,'#0B0B14','D9')
            elif i in hi: ww=tw_(l,'D9',sz); k.rr(-ww/2-26,-sz*.50,ww+52,sz*.98,26,f['acc']); txt(k,0,0,l,sz,WH,'D9')
            else: (txt(k,0,8,l,sz,'#000000','D9',a=.55,lv=3) if st!='putih' else 0); txt(k,0,0,l,sz,f['fg'],'D9')
            k.end()
def endcard(k,g,u,C_,st,t):
    f=STY[st]; (C_['bg'] if f['bg'] is None or 'ebg' in C_ else f['bg'])(k,g,t) if f['bg'] is None else f['bg'](k,g,t); headl(k,C_['q'],560,st,130,(len(C_['q'])-1,),u)
    s=spr(u,.35,.55); pr=1-.05*math.exp(-((u-1.35)/.08)**2)
    if s>0: k.lay(W/2,960,s*pr); shade(k,-360,-84,720,168,84,34,.35,26); k.c.save(); k.rr(-360,-84,720,168,84); k.c.clip(); k.grad(-360,-84,720,168,*f['btn']); k.c.restore(); k.rr(-357,-81,714,162,81); k.st(WH,3,.5); txt(k,0,0,'LANGGAN / IKUT' if u<1.4 else 'TERIMA KASIH',68,WH,'D8'); k.end()
    m=e3(u,.8,.5); 
    if u>.8: curs(k,W/2+190+(1-m)*330,985+(1-m)*430,1.6,col=WH if st!='putih' else '#0B0B12'); ripple(k,W/2+190,985,u-1.35,WH if st!='putih' else '#FF4B1F',170)
    ktx(k,W/2,1190,'Kisah baru setiap hari',58,u-.6,f['fg'],'D6',stag=.012)
def frame(k,g,t,n,D,VID):
    c=VID[D.v]; st=c['st']; k.t=t; k.g_=g
    if n<2: k.t=1.2; c['cv'](k,g); tagc(k,st); return
    if t>=D.end: endcard(k,g,t-D.end,c,st,t)
    else:
        c['fn'](k,g,t,D); G_,u=D.cap(t); f=STY[st]
        if st=='orb':
            for i,z in enumerate(D.S):
                a,b=z['s']+LEAD,z['e']+LEAD; nx=D.S[i+1]['s']+LEAD-.12 if i+1<len(D.S) else D.end+9
                if a-.22<=t<nx: dcap(k,t,[x for x in D.W if a-.01<=x['s']<b-.01],1420,80,WH,'#626A86','D7',900,a=cl((t-a+.22)/.18)*(1-cl((t-nx+.12)/.12)),acc=f['acc'])
        elif G_: (w_words(k,t,G_,1430,104,until=u) if st=='putih' else kcap(k,t,G_,1450,90,WH,f['acc'],'D8',until=u,shade='#04060C'))
    tagc(k,st)
    if t>D.tot-.25: k.c.rectangle(0,0,W,H); k.f('#000000',min(1,(t-D.tot+.25)/.25))
def tagc(k,st): tagn(k) if st!='putih' else tagn(k,WH,'#14161F','#FFD60A',.92)
def audio(D,VID):
    import scipy.io.wavfile as wf; v,tot=D.v,D.tot; ev=VID[v]['sfx'](D)+[(D.end,'whoosh',.4),(D.end+.35,'pop'),(D.end+1.35,'click'),(D.end+1.42,'ding')]; x=mixdown([tuple(e) for e in ev],tot); wf.write(f'x_{v}.wav',48000,(x.clip(-1,1)*32767).astype(np.int16)); mu=VID[v].get('mu','shafin_main_bgm'); off=(sum(map(ord,v))*37)%90
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'{VD}V_{v}.wav','-ss',str(off),'-stream_loop','-1','-i',f'/home/claude/safin-ahmed-my/safin-videos/music/{mu}.mp3','-i',f'x_{v}.wav','-filter_complex',f"[0:a]loudnorm=I=-16:TP=-2,adelay={int(LEAD*1000)}:all=1,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={tot},asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-29:TP=-6,aresample=48000,afade=t=in:d=0.3,afade=t=out:st={tot-1.4}:d=1.4[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=30:release=350[m];[2:a]volume=0.5,aformat=channel_layouts=stereo,apad=whole_dur={tot}[f];[v][m][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]",'-map','[o]','-t',str(tot),f'A_{v}.wav'])
def render(v,VID):
    D=Vd(v); audio(D,VID); cv2.setNumThreads(1); g=GL(); k=S(W,H); k.D=2; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-i',f'A_{v}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-g','60','-pix_fmt','yuv420p','-c:a','aac','-flags:a','+bitexact','-b:a','192k','-movflags','+faststart','-shortest',f'tmp_{v}.mp4'],stdin=subprocess.PIPE)
    for n in range(int(D.tot*30)): random.seed(n); k.c.save(); frame(k,g,n/30,n,D,VID); k.c.restore(); k.sf.flush(); assert k.c.status()==0 and g.c.status()==0,(v,n); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename(f'tmp_{v}.mp4',f'OUT_{v}.mp4'); print(v,'done',round(D.tot,1),flush=True)
def sheet(v,VID,N=16,out=None):
    D=Vd(v); g=GL(); k=S(W,H); k.D=2; I=[]; T=[0]+[.45+(D.tot-.9)*i/(N-2) for i in range(N-1)]
    for t in T: random.seed(1); k.c.save(); frame(k,g,t,int(t*30),D,VID); k.c.restore(); assert k.c.status()==0,(v,t); I.append(Image.fromarray(arr(k)[...,[2,1,0]].copy()).resize((246,437),Image.LANCZOS))
    o=Image.new('RGB',(250*8,441*((N+7)//8))); [o.paste(x,(250*(j%8),441*(j//8))) for j,x in enumerate(I)]; o.save(out or f'sh_{v}.jpg',quality=88)
