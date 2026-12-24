import sys,json,subprocess,os,bisect,re
from stories import *
from scripts20 import S as SS
TL=json.load(open('tl.json')); TAIL=2.6
# cover text, highlight, character, mood, pose, colour | end card question
CV={1:('Was it really a joke?',('joke?',),'sara','sad','fold','#A82742','Who jokes like this in your life?'),2:('He adds too much salt. On purpose.',('purpose',),'daniel','sad','fold','#1F6E8C','Who will you call today?'),3:('Why the quiet man wins',('quiet','wins'),'calm','calm','fold','#1E7A66','Are you calm or loud?'),4:('He checked her phone',('phone',),'sana','shock','fold','#5B3BB0','Would you search, or ask?'),5:('They only call when it rains',('only','rains'),'guide','sad','fold','#3A6EA8','Who came to your mind?'),6:('Her last words: I hate you',('last','hate'),'maya','sad','fold','#A82742','Who needs a kind word today?'),7:('Stop explaining so much',('stop',),'oldm','talk','point','#8A5A1F','Do you explain too much?'),8:('Why the bully laughed',('bully',),'tariq','worry','none','#3A6EA8','Did someone hand you their pain?'),9:('Watch the first 2 seconds',('2','seconds'),'sara','shock','none','#C2572B','Whose eyes light up for you?'),10:('She stopped arguing. He relaxed.',('stopped',),'lena','sad','fold','#1F6E8C','Is it peace, or packing?'),11:('Always available? Be careful.',('available?',),'nina','tired','fold','#5B3BB0','How fast do you reply?'),12:('He was late for a reason',('late',),'sam','worry','up','#3A6EA8','Would you stop to help?'),13:('Is this sorry fake?',('sorry','fake'),'sara','angry','fold','#A82742','Which sorry did you get?'),14:('20 missed calls from home',('20',),'sis','worry','none','#A82742','Who is still waiting for you?'),15:('Loud is not confident',('not',),'nina','calm','fold','#1E7A66','Which sign do you have?'),16:('$900. And rent is due.',('$900',),'omar','shock','none','#8A5A1F','Would you give it back?'),17:('Wait 3 seconds. Hear the truth.',('3','truth'),'nina','calm','none','#5B3BB0','Try it today. What did you hear?'),18:('Why is his light always on?',('light',),'nina','worry','none','#2747A8','Who is awake because of you?'),19:('Why you are so tired',('tired',),'maya','tired','fold','#1F6E8C','What are you still holding?'),20:('Only one friend stayed',('one',),'yusuf','sad','fold','#A8612B','Who stayed with you?')}
def plan(i): X=TL[i-1]; E=[(.15+X['sent'][j]['s']-(.05 if j else X['sent'][0]['s']),f) for j,f in SCN[i]]; g=[];G=[]
def plan(i):
    X=TL[i-1]; E=[((.12 if n==0 else .12+X['sent'][j]['s']-.05),f) for n,(j,f) in enumerate(SCN[i])]; G=[];g=[]
    for w in X['words']:
        g.append((w['w'],.12+w['s'],.12+w['e']))
        if len(g)>=4 or w['w'][-1] in '.?!' or (w['w'][-1]==',' and len(g)>=2): G.append(g);g=[]
    if g: G.append(g)
    end=.12+X['d']; return E,G,end,end+TAIL
def cover(k,i):
    tx,hl,n,m,ar,g,_=CV[i]; k.t=1; k.neural(0,g=g,seed=i); k.glow(k.W/2,k.H*.66,620,YE,.22); c_(k,n,0,y=k.H*1.03,s=1.62,mood=m,look=(0,0),**AR[ar]); k.big(k.W/2,k.H*.235,tx.upper(),112 if len(tx)<26 else 98,1,hl); k.tag()
def endc(k,t,i):
    _,_,n,_,_,g,q=CV[i]; k.neural(t,g=g,seed=i); k.big(k.W/2,k.H*.23,q,92,pop(t,.05)); k.pill(k.W/2,k.H*.375,'SUBSCRIBE / FOLLOW',68,pop(t,.35)*(1+.04*math.sin(t*9)),YE,'#14204A'); k.text(k.W/2,k.H*.445,'a new hidden mind story every day',42,WH,stroke=6); c_(k,n,0,y=k.H*.95,s=1.12,mood='happy',look=(0,0),**AR['wave'])
def frame(k,t,n,i,P):
    E,G,end,tot=P; k.t=t
    if n<2: cover(k,i); return
    if t>=end+.05: endc(k,t-end-.05,i)
    else:
        e=max(0,bisect.bisect_right([a[0] for a in E],t)-1); u=max(0,t-E[e][0]); z=1+.04*(1-ez(u,0,.3)); k.c.save(); k.c.translate(k.W/2,k.H/2); k.c.scale(z,z); k.c.translate(-k.W/2,-k.H/2); E[e][1](k,u); k.c.restore()
        if u<.13 and e: k.c.rectangle(0,0,k.W,k.H); k.f(DEEP,.7*(1-u/.13))
        for g,nx in zip(G,G[1:]+[None]):
            if g[0][1]-.05<=t<min(g[-1][2]+.4,nx[0][1]-.05 if nx else 1e9): hi=max([j for j,w in enumerate(g) if w[1]<=t+.03] or [0]); k.cap2([w[0] for w in g],hi); break
    k.tag()
    if t>tot-.3: k.c.rectangle(0,0,k.W,k.H); k.f('#000000',min(1,(t-tot+.3)/.3))
if __name__=='__main__':
    i=int(sys.argv[1]); P=plan(i); W,H=1080,1920
    if len(sys.argv)>2:
        for j,t in enumerate(map(float,sys.argv[2:])): k=S(W,H); frame(k,t,int(t*30),i,P); k.save(f'st_{i}_{j}.jpg')
        sys.exit()
    if os.path.exists(f'OUT_{i}.mp4'): sys.exit()
    tot=P[3]; off=(i*37)%300
    m='/home/claude/safin-ahmed-my/safin-videos/music/shafin_sad_piano.mp3'
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',f'v{i}.wav','-ss',str(off),'-i',m,'-filter_complex',f'[0:a]loudnorm=I=-16:TP=-2,adelay=120:all=1,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={tot}[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},volume=3dB,afade=t=in:d=0.4,afade=t=out:st={tot-1.6}:d=1.6[m];[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]','-map','[o]',f'{i}.wav'])
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-i',f'{i}.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'tmp_{i}.mp4'],stdin=subprocess.PIPE)
    k=S(W,H)
    for n in range(int(tot*30)): k.c.save(); frame(k,n/30,n,i,P); k.c.restore(); k.sf.flush(); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename(f'tmp_{i}.mp4',f'OUT_{i}.mp4')
