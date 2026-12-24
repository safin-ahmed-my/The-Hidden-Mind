import sys,json,subprocess,os,bisect
from cerita2 import *
W,H=1080,1920; TAIL=2.6; LEAD=.12
def plan(v):
    X=json.load(open(f'tl_{v}.json')); E=[(LEAD+(X['sent'][j]['s']-.06 if n else 0),f) for n,(j,f) in enumerate(SC[v])]; G=[];g=[]
    for w in X['words']:
        g.append((w['w'],LEAD+w['s'],LEAD+w['e'])); n=sum(len(z[0]) for z in g)
        if len(g)>=4 or n>=20 or w['w'][-1] in '.?!' or (w['w'][-1]==',' and len(g)>=2): G.append(g);g=[]
    if g: G.append(g)
    end=LEAD+X['d']+.15; return E,G,end,end+TAIL
def cover(k,v):
    L,n,m,ar,p,_,_=CV[v]; k.t=1.2; bg(k,1.2,p); stk(k,lambda s:body(s,n,540,{3:2215,2:2130}[len(L)],2.1,mood=m,look=(0,0),**AR[ar])) ; ttl(k,9,L,0,300,158 if len(L)<3 else 140); tagm(k); end_strip(k)
def endc(k,t,v):
    _,n,_,_,p,q,_=CV[v]; bg(k,t,p); ttl(k,t,[(q[0],WH),(q[1],G)],.05,330,140); w=boing(t,.35)*(1+.035*math.sin(t*9)); stk(k,lambda s:(s.rr(170,640,740,150,75,'#FF3B3B'),s.text(540,714,'LANGGAN / IKUT',72,WH,'Arch')),w,540,715); ppl(k,t,n,540,'happy','wave',.94,at=.1); strip(k,540,1515,'Kisah baru setiap hari',74,boing(t,.6),INK,G,0)
def frame(k,t,n,v,P):
    E,G,end,tot=P; k.t=t
    if n<2: cover(k,v); return
    B=[a[0] for a in E]+[end]
    if t>=end: endc(k,t-end,v)
    else:
        e=max(0,bisect.bisect_right(B,t)-1); u=max(0,t-B[e]); k.D=B[e+1]-B[e]; z=1+.05*(1-ez(u,0,.35))+min(.03,.012*u); k.c.save(); k.c.translate(W/2,H*.46); k.c.scale(z,z); k.c.translate(-W/2,-H*.46); E[e][1](k,u); k.c.restore(); end_strip(k)
        for g,nx in zip(G,G[1:]+[None]):
            if g[0][1]-.05<=t<min(g[-1][2]+.35,nx[0][1]-.05 if nx else 1e9): capn(k,[w[0] for w in g],max([j for j,w in enumerate(g) if w[1]<=t+.03] or [0])); break
    tagm(k)
    for i,b in enumerate(B[1:]):
        if CUT(i,B) and abs(t-b)<.17: wipe(k,(t-b)/.17)
    if t>tot-.25: k.c.rectangle(0,0,W,H); k.f('#000000',min(1,(t-tot+.25)/.25))
CUT=lambda i,B:(i%3==2 and B[i+1]-B[i]>.9) or i==len(B)-2
def fx(v,P,tot):
    """soft paper swish at the wipes and a small pop at each new scene"""
    sr=48000; a=np.zeros(int(tot*sr)+sr); B=[x[0] for x in P[0]]+[P[2]]; R=np.random.default_rng(4)
    for i,b in enumerate(B[1:]):
        if CUT(i,B): n=int(.34*sr); w=R.standard_normal(n); w=np.convolve(w,np.ones(14)/14,'same')*np.sin(np.linspace(0,np.pi,n))**2*.20; j=int((b-.17)*sr)
        else: n=int(.09*sr); x=np.arange(n)/sr; w=np.sin(2*np.pi*(330*x+1900*x*x))*np.exp(-x*46)*.085; j=int((b+.05)*sr)
        a[j:j+n]+=w
    a=a[:int(tot*sr)]; import scipy.io.wavfile as wf; wf.write(f'fx_{v}.wav',sr,(np.clip(a,-1,1)*32767).astype(np.int16))
def audio(v,P):
    tot=P[3]; fx(v,P,tot); mu=CV[v][6]; m=f'/home/claude/safin-ahmed-my/safin-videos/music/{mu}.mp3'; off=dict(my01=20,my02=60,my03=110,my04=5,my05=48).get(v,(sum(map(ord,v))*37)%90)
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'V_{v}.wav','-ss',str(off),'-stream_loop','-1','-i',m,'-i',f'fx_{v}.wav','-filter_complex',f"[0:a]loudnorm=I=-16:TP=-2,adelay={int(LEAD*1000)}:all=1,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={tot},asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-29:TP=-6,aresample=48000,afade=t=in:d=0.3,afade=t=out:st={tot-1.4}:d=1.4[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=30:release=350[m];[2:a]aformat=channel_layouts=stereo,apad=whole_dur={tot}[f];[v][m][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]",'-map','[o]','-t',str(tot),f'A_{v}.wav'])
if __name__=='__main__':
    v=sys.argv[1]; P=plan(v)
    if len(sys.argv)>2:
        for j,t in enumerate(map(float,sys.argv[2:])): k=S(W,H); k.D=2; frame(k,t,int(t*30),v,P); k.save(f'st_{v}_{j}.jpg')
        sys.exit()
    tot=P[3]; audio(v,P); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-i',f'A_{v}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-threads','1','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'tmp_{v}.mp4'],stdin=subprocess.PIPE)
    k=S(W,H); k.D=2; cv2.setNumThreads(1)
    for n in range(int(tot*30)): k.c.save(); frame(k,n/30,n,v,P); k.c.restore(); k.sf.flush(); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename(f'tmp_{v}.mp4',f'OUT_{v}.mp4'); print(v,'done',round(tot,1))
