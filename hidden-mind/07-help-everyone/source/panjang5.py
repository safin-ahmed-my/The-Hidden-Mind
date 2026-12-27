import p5sc
from p5sc import *
from bunyi import mixdown
LT={'b':('PART 1','The longest day'),'c':('PART 2','Where it began'),'d':('PART 3','The psychology'),'e':('PART 4','Five signs'),'f':('PART 5','The old notebook'),'g':('PART 6','How to open the door'),'h':('THE END','"Can you help me?"')}
_bgc={}
def latar(k,g,t,p):
    i='abcdefgh'.index(p); a,b,c=BG[i]; BGC[0]=a; INK[0]=mix(a,'#000000',.35); h6.FL=[INK[0]]; k.c.rectangle(0,0,W,H); k.grad(0,0,W,H,a,b); g.glow(W/2,H*.45,W*.42,c,.17)
    for j in range(34): r=random.Random(j); xx=(r.random()*W+t*(6+9*r.random()))%W; yy=(r.random()*H-t*(9+14*r.random()))%H; k.circ(xx,yy,1.4+2*r.random(),WH,.08+.12*r.random())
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
        s=spr(u,i*.12,.5); ww=tw_(l,'D9',sz); y=(450 if LB else 330)+(i-(len(P_)-1)/2)*sz*1.12; x=(96+ww/2) if LB else W/2
        if s<=0: continue
        k.lay(x,y,s); 
        if i in hi: k.rr(-ww/2-24,-sz*.52,ww+48,sz*1.02,24,GO); txt(k,0,0,l,sz,'#0B0B14','D9')
        else: txt(k,0,7,l,sz,'#000000','D9',a=.5,lv=3); txt(k,0,0,l,sz,WH,'D9')
        k.end()
def pentas(k,g,sh=1):
    for q in (k,g):
        q.c.save()
        if LB: q.c.translate(1330 if sh else 960,480); q.c.scale(.80,.80); q.c.translate(-540,-810)
        else: q.c.translate(0,20); q.c.translate(540,800); q.c.scale(.93,.93); q.c.translate(-540,-760)
LAST=[None]
def lukis(k,g,t,L):
    ph=PH.get(L.id); ph=ph if ph and ph[0] else None; old=[z for z in NY] if LAST[0]==(L.id,LB) else []; NY.clear(); LAST[0]=(L.id,LB)
    pentas(k,g,bool(ph)); [g.glow(*z) for z in old]; k.c.restore(); g.c.restore(); emit(k,g); pentas(k,g,bool(ph)); SC[L.id](k,g,t,t-L.t0,L); k.c.restore(); g.c.restore()
    if ph: frasa(k,t,L,ph)
def tamat(k,g,t,u,q):
    latar(k,g,t,'h'); y=H*.30; sz=120 if LB else 118
    while max(tw_(l,'D9',sz) for l in q)>W*.88: sz*=.96
    g.glow(W/2,H*.4,620,GO,.35); emit(k,g)
    for i,l in enumerate(q):
        s=spr(u,i*.12,.5); ww=tw_(l,'D9',sz)
        if s>0: k.lay(W/2,y+i*sz*1.14,s); (k.rr(-ww/2-24,-sz*.52,ww+48,sz*1.02,24,GO) if i==len(q)-1 else 0); txt(k,0,0,l,sz,'#0B0B14' if i==len(q)-1 else WH,'D9'); k.end()
    s=spr(u,.5,.5)*(1-.05*math.exp(-((u-1.45)/.08)**2)); by=H*.62 if LB else H*.53
    if s>0: k.lay(W/2,by,s); k.rr(-300,-74,600,148,74,'#E8364A' if u<1.5 else '#3A4A5E'); txt(k,0,2,'SUBSCRIBE' if u<1.5 else 'SUBSCRIBED',66,WH,'D8'); k.end()
    m=e3(u,.8,.5); (curs(k,W/2+170+(1-m)*300,by+20+(1-m)*300,1.4,col=WH),ripple(k,W/2+170,by+20,u-1.45,WH,150)) if u>.8 else 0; ktx(k,W/2,by+150,'A new story every week',46,u-.7,WH,'D6',stag=.012)
CV=dict(p5long=['SHE HELPS EVERYONE.','WHO HELPS HER?'],p5c1=['BROKEN WRIST.','SHE SAID "OF COURSE."'],p5c2=['"YOU ARE MY','STRONG GIRL."'],p5c3=['ALWAYS "FINE"?','5 SIGNS'],p5c4=['HE ASKED HER','61 TIMES'],p5c5=['THE HARDEST','4 WORDS'])
EQ=dict(p5long=['WHO WOULD','YOU CALL?'],p5c1=['WHAT HALF','DID SHE MISS?'],p5c2=['WERE YOU THE','STRONG CHILD?'],p5c3=['HOW MANY','ARE YOU?'],p5c4=['WHO KNOCKS','ON YOUR DOOR?'],p5c5=['WHO WOULD','YOU CALL?'])
def kulit(k,g,v,thumb=0):
    h6.TT[0]=1.; latar(k,g,1.,'b' if v in('p5long','p5c1') else 'c' if v=='p5c2' else 'e' if v=='p5c3' else 'f' if v=='p5c4' else 'h'); pentas(k,g,1); g.glow(540,820,620,GO,.45); k.c.restore(); g.c.restore(); emit(k,g); pentas(k,g,1)
    if v in('p5long','p5c1'): org(k,540,1240,1.75,'aye',cast=1,mood=-1,la=(-70,30)); kotakb(k,330,870,1.3,-.06); [telefon(k,x,y,.36,fn=lambda kk: txt(kk,0,0,'HELP?',74,INK[0],'D9'),rot=r) for x,y,r in ((960,560,.15),(1010,860,-.1),(110,540,-.15))]; sakit(k,540,850,1)
    elif v=='p5c2': org(k,330,1230,1.5,'kid',mood=-1,la=(20,70),ra=(10,70)); org(k,800,1230,1.5,'mom',pose='ch',mood=2,face=-1,la=(10,96),ra=(-10,96)); bayi(k,795,960,1.1)
    elif v=='p5c3': org(k,540,1230,1.6,'aye',mood=2,la=(-90,-30),ra=(90,-30)); turus(k,40,700,10,1.25,'#FF7A6B'); turus(k,790,700,10,1.25,'#FF7A6B')
    elif v=='p5c4': buku(k,540,860,1.5,1,-.03,lambda kk:[txt(kk,x,-170+i*62,"I'm fine.",38,'#7A2F2A','D7') for i in range(6) for x in (-168,168)])
    else: org(k,650,1230,1.55,'saf',pose='sit',mood=2,la=(-90,60)); org(k,410,1230,1.55,'aye',pose='sit',cast=1,mood=-3,lean=34,tilt=.34)
    k.c.restore(); g.c.restore(); P_=CV[v]; sz=170 if LB else 150
    lim=880 if LB else 960
    if LB and v=='p5long': P_=['SHE HELPS','EVERYONE.','WHO HELPS','HER?']
    while max(tw_(l,'D9',sz) for l in P_)>lim: sz*=.97
    for i,l in enumerate(P_):
        ww=tw_(l,'D9',sz); y=(H/2+(i-(len(P_)-1)/2)*sz*1.12) if LB else 330+i*sz*1.12; x=80+ww/2 if LB else W/2; h_=i>=len(P_)-(2 if len(P_)==4 else 1)
        (k.rr(x-ww/2-24,y-sz*.53,ww+48,sz*1.05,22,'#E8364A') if h_ else 0); txt(k,x,y+8,l,sz,'#000000','D9',a=.6,lv=3); txt(k,x,y,l,sz,'#FFE14A' if not h_ else WH,'D9')
def bingkai(k,g,t,n,D):
    h6.TT[0]=t; k.t=t; k.g_=g
    if n<2: kulit(k,g,D.v); tagl(k); return
    if t>=D.end: tamat(k,g,t,t-D.end,EQ[D.v])
    else:
        L=D.at(t); i=D.L.index(L); nx=D.L[i+1] if i+1<len(D.L) else None; ti=0
        if nx and nx.p!=L.p and D.v=='p5long' and t>L.e+.30: # part title
            u=t-L.e-.30; latar(k,g,t,nx.p); g.glow(W/2,H/2,520,BG['abcdefgh'.index(nx.p)][2],.5*cl(u/.4)); emit(k,g); a,b=LT[nx.p]; ktx(k,W/2,H*.41,a,54,u,GO,'D8',stag=.03); ktx(k,W/2,H*.52,b,130,u-.12,WH,'D9',stag=.018); w=520*e3(u,.2,.6); k.rr(W/2-w/2,H*.62,w,7,3,GO)
        else:
            latar(k,g,t,L.p); lukis(k,g,t,L); u=t-L.t0; f=1-cl(u/.16); (k.c.rectangle(0,0,W,H),k.f(BG['abcdefgh'.index(L.p)][1],f*.85)) if f>0 and i else 0
            G,q=D.cap(t); kcap(k,t,G,H-104 if LB else 1430,64 if LB else 88,WH,GO,'D8',until=q,shade='#04060C',mw=1500 if LB else 940) if G else 0
    tagl(k)
    if t>D.tot-.3: k.c.rectangle(0,0,W,H); k.f('#000000',min(1,(t-D.tot+.3)/.3))
def bunyi_(D):
    E=[]
    for i,l in enumerate(D.L):
        if i and D.L[i-1].p!=l.p and D.v=='p5long': E+=[(D.L[i-1].e+.30,'swell',1.2,98),(D.L[i-1].e+.45,'imp',.5)]
        else: E.append((l.t0,'whoosh',.28)) if i else 0
        ph=PH.get(l.id)
        if ph and ph[0] and ph[2]: E.append((l.w(ph[2])-.12,'pop',.8))
        for kd,w_,n,x in SFX.get(l.id,()): E.append((l.w(w_,n)-.08,kd)+x)
    return E+[(D.end,'whoosh',.4),(D.end+.5,'pop'),(D.end+1.45,'click'),(D.end+1.5,'ding')]
SFX={('a',2):[('ding','phone',0,()),('pop','can',0,())],('a',3):[('click','of',0,()),('pop','of',0,())],('a',1):[('err','broken',0,())],('b',6):[('imp','angry',0,(.7,))],('c',3):[('pop','not',2,())] if 0 else [],('c',5):[('shim','smiled',0,())],('c',7):[('err','problem',0,())],('c',8):[('shim','loved',0,())],('d',5):[('imp','choice',0,(.6,))],('e',1):[('ding','one',0,())],('e',2):[('ding','two',0,())],('e',4):[('ding','three',0,())],('e',6):[('ding','four',0,())],('e',7):[('ding','five',0,())],('f',5):[('err',"i'm",0,())],('f',6):[('err',"i'm",0,())],('f',7):[('imp','sixty',0,(.8,)),('imp','sixty',1,(.6,))],('f',12):[('drop','knocked',0,()),('imp','knocked',0,(.4,))],('g',2):[('imp','far',0,(.6,)),('shim','others',0,())],('g',4):[('shim','chance',0,())],('h',2):[('shim','can',0,())],('h',5):[('swell','put',0,(2.,131))],('h',8):[('shim','door',0,()),('swell','today',0,(1.8,131))]}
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
