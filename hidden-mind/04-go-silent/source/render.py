import sys,json,subprocess,os,re,bisect
from scenes import *
TL=json.load(open('tl.json')); GAP=.7
CL={'c1':([2],1,'Too hurt to talk?',('hurt',)),'c2':([3],2,'Who taught you to hide pain?',('hide','pain')),'c3':([4],3,'2 words that shut her door',('shut','door')),'c4':([5],4,'41 messages. None sent.',('41','none')),'c5':([6,7],5,'He heard a suitcase',('suitcase',))}
def plan(job):
    segs=list(range(1,9)) if job=='long' else CL[job][0]; t=.12; E=[];G=[];A=[]
    for n in segs:
        X=TL[n-1]; A.append((n,t))
        for i,f in SC[n]: E.append((t+X['sent'][i]['s']-(.06 if i else 0),f))
        N=7 if job=='long' else 4; g=[]
        for w in X['words']:
            g.append((w['w'],t+w['s'],t+w['e']))
            if len(g)>=N or re.search(r'[.?!]"?$',w['w']) and w['w'] not in('Mr.',) or (re.search(r',"?$',w['w']) and len(g)>=3): G.append(g);g=[]
        if g: G.append(g)
        t+=X['d']+GAP
    end=t-GAP; tail=2.0 if job=='long' else 2.8
    return E,G,A,end,end+tail
def cover(k,job):
    k.neural(0,g={'c1':'#1F6E8C','c2':'#A8612B','c3':'#5B3BB0','c4':'#1E7A66','c5':'#A82742'}.get(job,'#1F6E8C'),seed=9); k.t=1
    if job=='long':
        em(k,k.W*.25,y=k.H*1.36,s=2.0,mood='sad',look=(.5,.3)); k.lay(k.W*.435,k.H*.70,.60,.10); note(k,0,0,1,[('It hurt me.',1,1.),('Come and find me.',1,1.),('Ask one more time.',1,1.)],0,cnt=41); k.end()
        for i,(t,c) in enumerate((("WHY THEY",WH),("GO SILENT",YE))): k.text(k.W*.735,k.H*(.24+i*.20),t,142 if i==0 else 150,c,stroke=14)
        k.pill(k.W*.735,k.H*.70,'41 UNSENT MESSAGES',66)
    else:
        n=CL[job][1]; k.pill(k.W/2,k.H*.138,f'SILENCE {n} OF 5',62); k.big(k.W/2,k.H*.275,CL[job][2].upper(),100,1,CL[job][3])
        if n==1: em(k,k.W/2,y=k.H*.985,s=1.6,mood='worry',lh=(-70,-330),rh=(70,-330),front='both')
        elif n==2: kid(k,k.W/2,y=k.H*.96,s=1.45,mood='sad',lh=(-60,-330),rh=(60,-330),front='both')
        elif n==3: dr(k,k.W/2,k.H*.93,1080,.9); em(k,k.W/2+40,y=k.H*.93,s=1.42,mood='sad')
        elif n==4: note(k,k.W*.36,k.H*.60,1.05,[('You laughed.',1,1.),('I waited for you.',1,1.),('Ask one more time.',1,1.)],0,cnt=41); em(k,k.W*.80,y=k.H*.94,s=1.15,mood='sad',look=(-1,.3))
        else: ry(k,k.W*.35,y=k.H*.97,s=1.5,mood='shock',look=(1,.4)); suit(k,k.W*.74,k.H*.95,1.6)
    k.tag()
def endcard(k,t,job):
    if job=='long':
        k.neural(t); k.big(k.W/2,k.H*.40,'THE HIDDEN MIND',130,pop(t,0),('mind',)); k.big(k.W/2,k.H*.58,'A new story every week. Subscribe.',58,pop(t,.25),('subscribe',)); return
    n=CL[job][1]; k.neural(t,g='#5B3BB0'); T_={1:('NEXT: SILENCE 2','Where did Emma learn to hide?'),2:('NEXT: SILENCE 3','The 2 seconds he missed'),3:('NEXT: SILENCE 4','The 41 messages he never got'),4:('NEXT: SILENCE 5','The story Ryan never told her'),5:('YOUR TURN','Do you talk, or go silent?')}[n]
    k.pill(k.W/2,k.H*.20,T_[0],64,pop(t,0)); k.big(k.W/2,k.H*.315,T_[1],88,pop(t,.15)); q=pop(t,.5)*(1+.04*math.sin(t*9)); k.pill(k.W/2,k.H*.45,'SUBSCRIBE / FOLLOW',68,q,YE,'#14204A'); k.text(k.W/2,k.H*.525,"so you don't miss the ending" if n<5 else 'for a new story every week',46,WH,stroke=6); em(k,k.X(-190),k.H*.95,1.0,mood='happy',rh=(110,-500)); ry(k,k.X(200),k.H*.95,1.0,mood='happy',lh=(-110,-480))
def frame(k,t,n,job,P):
    E,G,A,end,tot=P; k.t=t
    if n<2: cover(k,job); return
    if t>=end+.15: endcard(k,t-end-.15,job)
    else:
        i=bisect.bisect_right([e[0] for e in E],t)-1; i=max(0,i); u=t-E[i][0]; k.c.save(); z=1+.035*(1-ez(u,0,.35)); k.c.translate(k.W/2,k.H/2); k.c.scale(z,z); k.c.translate(-k.W/2,-k.H/2); E[i][1](k,max(0,u)); k.c.restore()
        if u<.16 and i: k.c.rectangle(0,0,k.W,k.H); k.f(DEEP,.75*(1-u/.16))
        for g,nx in zip(G,G[1:]+[None]):
            if g[0][1]-.05<=t<min(g[-1][2]+.45,nx[0][1]-.05 if nx else 1e9): hi=max([j for j,w in enumerate(g) if w[1]<=t+.03] or [0]); k.cap2([w[0] for w in g],hi); break
        if job!='long' and u>=0 and i>0: k.pill(k.W-110,179,f'{CL[job][1]} OF 5',40,1)
    k.tag()
    if t>tot-.4: k.c.rectangle(0,0,k.W,k.H); k.f('#000000',min(1,(t-tot+.4)/.4))
if __name__=='__main__':
    job=sys.argv[1]; W,H=(1920,1080) if job=='long' else (1080,1920); P=plan(job)
    if sys.argv[2]=='still':
        for i,t in enumerate(map(float,sys.argv[3:])): k=S(W,H); frame(k,t,int(t*30),job,P); k.save(f'still_{job}_{i}.jpg')
        sys.exit()
    if sys.argv[2]=='audio':
        A=P[2]; tot=P[4]; inp=[];fc=''
        for j,(n,t) in enumerate(A): inp+=['-i',f'a{n}.mp3']; fc+=f'[{j}:a]adelay={int(t*1000)}:all=1[x{j}];'
        m='/home/claude/safin-ahmed-my/safin-videos/music/shafin_sad_piano.mp3'; j=len(A); inp+=['-i',m,'-i',m]
        fc+=''.join(f'[x{i}]' for i in range(j))+f'amix=inputs={j}:normalize=0:duration=longest,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={tot}[vo];[{j}:a][{j+1}:a]acrossfade=d=5,aresample=48000,aformat=channel_layouts=stereo,atrim={0 if job=="long" else CL[job][1]*22}:{tot+(0 if job=="long" else CL[job][1]*22)},asetpts=N/SR/TB,afade=t=in:d=0.4,afade=t=out:st={tot-2.5}:d=2.5[m];[vo][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]'
        subprocess.check_call(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[o]',f'{job}.wav']); sys.exit()
    a,b=int(sys.argv[2]),int(sys.argv[3]); F=int(P[4]*30); a,b=(F*a//12,F*b//12); out=f'{job}_{sys.argv[2]}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-g','60','-pix_fmt','yuv420p','tmp_'+out],stdin=subprocess.PIPE)
    k=S(W,H)
    for n in range(a,b): k.c.save(); frame(k,n/30,n,job,P); k.c.restore(); k.sf.flush(); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+out,out)
