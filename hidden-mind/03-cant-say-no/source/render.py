import sys,json,subprocess,os,re,bisect
from scenes import *
TL=json.load(open('tl.json')); GAP=.7
CL={'c1':([2],1,'You say YES before you think?',('yes',)),'c2':([3],2,"You fix everybody's mood?",('mood',)),'c3':([4],3,'Kind outside. Angry inside.',('angry','inside')),'c4':([5],4,'Everybody calls. Nobody cares?',('nobody',)),'c5':([6,7],5,'Scared to say NO?',('no',))}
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
    k.neural(0,g='#A82742' if job in('c3','c5') else '#2747A8')
    if job=='long':
        k.t=1; k.man(k.W*.27,k.H*1.03,1.22,lh=(-128,-560),rh=(150,-590),lean=10,mood='tired',fever=1,front='both'); k.sofa(k.W*.27+25,k.H*1.03-690*1.22,1.25,-.1)
        for i,(t,c) in enumerate((("WHY YOU",WH),("CAN'T SAY",WH),("NO",YE))): k.text(k.W*.71,k.H*(.20+i*.19)+(20 if i==2 else 0),t,150 if i<2 else 230,c,stroke=14)
        k.pill(k.W*.71,k.H*.84,'5 HIDDEN SIGNS',72)
    else:
        n=CL[job][1]; k.t=1; k.pill(k.W/2,k.H*.138,f'SIGN {n} OF 5',66); k.big(k.W/2,k.H*.285,CL[job][2].upper(),102,1,CL[job][3]); m={1:'happy',2:'worry',3:'angry',4:'sad',5:'shock'}[n]; k.man(k.W/2,k.H*.945,1.5,mood=m,lh=(-140,-470) if n in(1,5) else None,rh=(140,-470) if n in(1,5) else None)
    k.tag()
def endcard(k,t,job):
    if job=='long': 
        k.neural(t); k.big(k.W/2,k.H*.40,'THE HIDDEN MIND',130,pop(t,0),('mind',)); k.big(k.W/2,k.H*.58,'Subscribe for the next story',58,pop(t,.25)); return
    n=CL[job][1]; k.neural(t,g='#5B3BB0'); T={1:('NEXT: SIGN 2','Why does that alarm exist?'),2:('NEXT: SIGN 3','The one nobody talks about'),3:('NEXT: SIGN 4','The night nobody came'),4:('NEXT: SIGN 5','The one that changes your life'),5:('YOUR TURN','Who can you never say no to?')}[n]
    k.pill(k.W/2,k.H*.24,T[0],70,pop(t,0)); k.big(k.W/2,k.H*.36,T[1],92,pop(t,.2)); q=pop(t,.7)*(1+.04*math.sin(t*9)); k.pill(k.W/2,k.H*.52,'FOLLOW',92,q,YE,'#14204A'); k.text(k.W/2,k.H*.60,'The Hidden Mind',54,WH,stroke=6); bil(k,k.W/2,k.H*.955,.9,mood='happy',rh=(120,-520))
def frame(k,t,n,job,P):
    E,G,A,end,tot=P; k.t=t
    if n<2: cover(k,job); return
    if t>=end+.15: endcard(k,t-end-.15,job)
    else:
        i=bisect.bisect_right([e[0] for e in E],t)-1; i=max(0,i); u=t-E[i][0]; k.c.save(); z=1+.035*(1-ez(u,0,.35)); k.c.translate(k.W/2,k.H/2); k.c.scale(z,z); k.c.translate(-k.W/2,-k.H/2); E[i][1](k,max(0,u)); k.c.restore()
        if u<.16 and i: k.c.rectangle(0,0,k.W,k.H); k.f(DEEP,.75*(1-u/.16))
        for g,nx in zip(G,G[1:]+[None]):
            if g[0][1]-.05<=t<min(g[-1][2]+.45,nx[0][1]-.05 if nx else 1e9): hi=max([j for j,w in enumerate(g) if w[1]<=t+.03] or [0]); k.cap2([w[0] for w in g],hi); break
        if job!='long' and u>=0 and i>0: k.pill(k.W-165,179,f'SIGN {CL[job][1]} OF 5',34,1)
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
