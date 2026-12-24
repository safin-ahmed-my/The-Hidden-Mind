# joins several finished vertical stories into one 16:9 video with its own layout
import sys,json,subprocess,os,bisect
from render import *
WW,HH=1920,1080
def wk(): k=S(WW,HH); k.F=1010; k.D=2; return k
MASK=None
def card(k,a,x,y,w,h,rot=0):
    """a: BGRA picture of the vertical video"""
    k.lay(x,y,1,rot); k.rr(-w/2-10+16,-h/2-10+20,w+20,h+20,44,'#000000',.32); k.rr(-w/2-12,-h/2-12,w+24,h+24,44,WH); k.c.save(); k.rr(-w/2,-h/2,w,h,34); k.c.clip(); k.c.set_source_surface(surf(a),-w/2,-h/2); k.c.paint(); k.c.restore(); k.end()
def cap9(k,ws,hi,cx=640,y=930,z=84,mw=1180):
    f=ext.font('Arch',z); sp=26; L=[f.getlength(w) for w in ws]; T=sum(L)+sp*(len(ws)-1); 
    if T>mw: z=int(z*mw/T); f=ext.font('Arch',z); L=[f.getlength(w) for w in ws]; T=sum(L)+sp*(len(ws)-1)
    k.rr(cx-T/2-44,y-z*.88,T+88,z*1.76,36,INK,.78); k.rr(cx-T/2-44,y-z*.88,T+88,z*1.76,36); k.st(WH,3,.35); x=cx-T/2
    for i,w in enumerate(ws):
        if i==hi: k.rr(x-14,y-z*.68,L[i]+28,z*1.36,20,G)
        k.text(x,y,w,z,INK if i==hi else WH,'Arch','lm'); x+=L[i]+sp
def ttlw(k,t,lines,cx,y,sz,at=.1):
    for i,(tx,b) in enumerate(lines): f=INK if b in(G,WH,CREAM) else WH; W=ext.font('Anton',sz).getlength(tx)+sz*.55; z=min(sz,sz*1130/W); strip(k,cx+(-14 if i%2 else 14),y+i*sz*1.36,tx,z,boing(t,at+i*.16),b,f,-.03 if i%2==0 else .018)
def badge(k,t,n,N,x=130,y=230): q=boing(t,.05); stk9(k,lambda s:(s.circ(x,y,92,'#FF3B3B'),s.text(x,y-4,str(n),130,WH,'Anton')),q,x,y); 
def stk9(k,fn,q=1,px=960,py=540,rot=0): stk(k,fn,q,px,py,rot,6)
def endw(k): k.rr(0,HH-34,WW,34,1,'#8E1C3D'); songket(k,HH-60,54,'#8E1C3D',G)
def tagw(k): k.rr(40,36,446,62,14,INK); k.circ(72,67,10,G); k.text(94,68,'THE HIDDEN MIND',34,WH,'Arch','lm')
def talkmood(v,t,X): 
    on=any(w['s']-.03<=t<=w['e'] for w in X['words']); return 'talk' if on else 'calm'
HOST=dict(my01='hana',my02='hana',my03='aiman',my04='sofea',my05='zul',my06='aiman',my07='mak',my08='sofea',my09='hana',my10='zul')
class Clip:
    def __init__(s,v,w=520,h=924): s.v=v; s.w,s.h=w,h; s.p=subprocess.Popen(['ffmpeg','-v','error','-i',f'OUT_{v}.mp4','-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','bgra','-'],stdout=subprocess.PIPE,bufsize=10**8); s.n=-1; s.a=None
    def at(s,n):
        while s.n<n:
            b=s.p.stdout.read(s.w*s.h*4)
            if len(b)<s.w*s.h*4: break
            s.a=np.frombuffer(b,np.uint8).reshape(s.h,s.w,4).copy(); s.n+=1
        return s.a
    def close(s): s.p.stdout.close(); s.p.wait()
def seg_story(v,n,N):
    X=json.load(open(f'tl_{v}.json')); E,Gp,end,tot=plan(v); L=CV[v][0]; p=CV[v][4]; cl=Clip(v); host=HOST[v]
    def f(k,t,fr):
        a=cl.at(max(2,fr)); bg(k,t+n*3,p,0); k.poly([(0,1000),(900,976),(1920,1004),(1920,1080),(0,1080)],INK,.4); m=talkmood(v,t-LEAD,X)
        stk9(k,lambda s:body(s,host,1105,1030-abs(math.sin(t*3))*7,.98,mood=m,look=(.9,0),**AR['point' if int(t/2.6)%2==0 else 'none']),boing(t,.1),1105,1030); badge(k,t,n,N); ttlw(k,t,[(a_,b_) for a_,b_ in L],640,190 if len(L)<3 else 170,128 if len(L)<3 else 112)
        card(k,a,1610,512,520,924,.018*math.sin(t*.8)); tagw(k); endw(k)
        for g,nx in zip(Gp,Gp[1:]+[None]):
            if g[0][1]-.05<=t<min(g[-1][2]+.35,nx[0][1]-.05 if nx else 1e9): capx(k,[w[0] for w in g],max([j for j,w in enumerate(g) if w[1]<=t+.03] or [0])); break
    f.dur=end+.25; f.voice=(f'V_{v}.wav',LEAD); f.fx=f'fx_{v}.wav'; f.close=cl.close; f.end=end; return f
def capx(k,ws,hi): cap9(k,ws,hi,cx=500,y=880,z=74,mw=860)
def seg_title(vf,lines,ppls,p,extra=None):
    X=json.load(open(f'tl_{vf}.json')) if vf else None
    def f(k,t,fr):
        bg(k,t,p,0); k.poly([(0,900),(900,870),(1920,904),(1920,1080),(0,1080)],INK,.4)
        for i,(n,x,ar) in enumerate(ppls): stk9(k,lambda s,n=n,x=x,ar=ar:body(s,n,x,1030-abs(math.sin(t*3.2+i))*8,.64,mood='happy',**AR[ar]),boing(t,.1+i*.08),x,1030)
        for i,(tx,b) in enumerate(lines): sz=138; W=ext.font('Anton',sz).getlength(tx)+sz*.55; sz=min(sz,sz*1500/W); strip(k,980+(-20 if i%2 else 20),150+i*180,tx,sz,boing(t,.05+i*.2),b,INK if b in(G,WH) else WH,-.02 if i%2==0 else .012)
        if extra: extra(k,t)
        tagw(k); endw(k)
    f.dur=(X['d']+.55) if X else 3; f.voice=(f'V_{vf}.wav',.15) if vf else None; f.fx=None; f.close=lambda:0; return f
def make(name,segs,music='shafin_main_bgm',moff=30):
    off=[];t=0
    for s in segs: off.append(t); t+=round(s.dur*30)/30
    tot=t; sr=48000; vo=np.zeros(int(tot*sr)+sr*2); fxa=np.zeros(int(tot*sr)+sr*2); rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(sr),'-'],capture_output=True,check=True).stdout,np.int16)/32768.
    for s,o in zip(segs,off):
        if s.voice: a=rd(s.voice[0]); r=np.sqrt(np.mean(a[np.abs(a)>.02]**2)); a=a*(.13/r); j=int((o+s.voice[1])*sr); vo[j:j+len(a)]+=a
        if s.fx: b=rd(s.fx)[:int(s.end*sr)]; j=int(o*sr); fxa[j:j+len(b)]+=b
    import scipy.io.wavfile as wf
    for n_,x in(('v',vo),('f',fxa)): wf.write(f'w_{n_}.wav',sr,(np.clip(x[:int(tot*sr)],-1,1)*32767).astype(np.int16))
    m=f'/home/claude/safin-ahmed-my/safin-videos/music/{music}.mp3'
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','w_v.wav','-ss',str(moff),'-stream_loop','-1','-i',m,'-i','w_f.wav','-filter_complex',f"[0:a]aformat=channel_layouts=stereo,asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-30:TP=-6,aresample=48000,afade=t=in:d=0.5,afade=t=out:st={tot-2}:d=2[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=30:release=350[m];[2:a]aformat=channel_layouts=stereo[f];[v][m][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]",'-map','[o]','-t',str(tot),f'{name}.wav'])
    print(name,'length',round(tot,1),'chapters',[(int(o//60),int(o%60)) for o in off],flush=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{WW}x{HH}','-r','30','-i','-','-i',f'{name}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-threads','2','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'tmp_{name}.mp4'],stdin=subprocess.PIPE)
    k=wk(); B=off[1:]
    for i,s in enumerate(segs):
        N=round(s.dur*30)
        for n in range(N):
            k.t=n/30; k.c.save(); s(k,n/30,n); T_=off[i]+n/30
            for b in B:
                if abs(T_-b)<.17: wipe(k,(T_-b)/.17)
            if T_>tot-.4: k.c.rectangle(0,0,WW,HH); k.f('#000000',min(1,(T_-tot+.4)/.4))
            k.c.restore(); k.sf.flush(); p.stdin.write(k.sf.get_data())
        s.close()
    p.stdin.close(); assert p.wait()==0; os.rename(f'tmp_{name}.mp4',f'{name}.mp4'); print('done',flush=True)
