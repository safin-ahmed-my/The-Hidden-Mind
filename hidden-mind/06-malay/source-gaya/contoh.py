# numbered sample of the styles: python3 contoh.py st 1 0.5 2 ... | python3 contoh.py render
import sys,json,subprocess,os,bisect
from gaya1 import *
from gaya2 import *
from gaya3 import *
def T_(v): return json.load(open(f'../my/tl_{v}.json'))
def phr(v,mx=20,mn=4):
    G=[];g=[]
    for w in T_(v)['words']:
        g.append((w['w'],w['s'],w['e'])); n=sum(len(z[0]) for z in g)
        if len(g)>=mn or n>=mx or w['w'][-1] in '.?!' or (w['w'][-1]==',' and len(g)>=2): G.append(g);g=[]
    return G+([g] if g else [])
def now(G,t):
    for g,n in zip(G,G[1:]+[None]):
        u=min(g[-1][2]+.45,n[0][1]-.04 if n else 1e9)
        if g[0][1]-.05<=t<u: return g,u
    return None,0
Pv={v:phr(v) for v in('my01','my10','my09','my04','my07','my02')}
def gaya_1(k,g,t):
    red=io(t,.7,.5)*(1-io(t,2.2,.2))+io(t,6.85,.2)*(1-io(t,7.95,.15)); n_bg(k,g,t,mix('#5B22F0','#E0143C',red),mix('#CDB6FF','#FFB0A0',red))
    if t<2.3: n_bal(k,g,t,t)
    elif t<4.05: n_search(k,g,t,t-2.3,'Apa perlu buat dulu?',1.22,type_=.95)
    elif t<8.02: n_rows(k,g,t-4.05,[('tel','Telefon kawan','ramai buat ini dulu'),('cari','Tanya di media sosial','masa terus berjalan'),('silang','Tunggu esok','duit makin jauh')],at=.12,bad=2.83,gap=.62)
    else: n_num(k,g,t-8.02,[('9',.55),('9',.98),('7',1.33)],sub='Pusat Respons Scam',subat=2.3)
    G_,u=now(Pv['my01'],t)
    if G_: kcap(k,t,G_,1430,82,WH,CY1,until=u)
def gaya_2(k,g,t):
    red=io(t,2.0,.8)*(1-io(t,4.05,.2)); c_bg(k,g,t,col=mix('#7BE03C','#E0402F',red))
    if t<1.5: q=e5(t,.1,1.0); c_num(k,g,t,2400*q,720,330,sub='Gaji masuk',z0=.8+.2*spr(t,0,.6))
    elif t<4.1:
        u=t-1.5; emit(k,g); c_bars(k,g,t,u,[1,.62,.31,.03],['Jum','Sab','Ahad','Isn'],1010,3); v=2400-2357*io(u,.2,1.7); g.glow(W/2,470,380,mix('#7BE03C','#FF3B2F',red),.3); emit(k,g,grain=0); txt(k,W/2,470,f'RM {v:,.0f}',170,mix('#D8FFB8','#FFC4BC',red),'D7',c2=mix('#4FA52B','#B8261C',red))
    elif t<9.1:
        u=t-4.1; emit(k,g); on=io(u,3.55,.15); hv=e3(u,2.7,.7); pr=1-.05*math.exp(-((u-3.5)/.07)**2)
        def f(q): q.rr(4,4,912,612,64,'#0C130C',.95); q.rr(4,4,912,612,64); q.st(LI,3.2,.55); q.glow(700,120,420,LI,.30); txt(q,64,104,'Dompet',54,'#C9DCC2','D5','lm'); txt(q,64,240,'RM 2,400',150,'#E9FFD8','D7','lm',c2='#6CC43D'); txt(q,64,350,'Otak: "Kita kaya!"',56,WH,'D6','lm'); b=mix('#1B3A14',LI,on); q.rr(64,430,792,132,66,b); q.rr(64,430,792,132,66); q.st(LI,4,.95); txt(q,460,496,'Tak apa, sekali-sekala',58,WH if on<.5 else '#0B110B','D7')
        P=warp(k,pnl(920,620,f),W/2,800,(.55+.45*spr(u,.02,.7))*pr,.22-.34*io(u,0,4),-.55+.72*io(u,0,3.6),-.03); 
        if hv>0: x,y=690,960; cx,cy=x+(1-hv)*420,y+(1-hv)*520; k.circ(cx,cy,46,'#17330F',.9); k.c.new_path(); k.c.arc(cx,cy,46,0,7); k.st(LI,5); ripple(k,x,y,u-3.5,LI,190)
    else:
        u=t-9.1; emit(k,g); R=[('kopi','Kopi mahal','sekali-sekala','− RM18',.1),('kotak','Beli online','sekali-sekala','− RM89',2.07),('mangkuk','Makan luar','sekali-sekala','− RM64',3.93)]; cam=.5*e3(u,1.9,.7)+.5*e3(u,3.8,.7); tot=18*io(u,1.0,.5)+89*io(u,3.0,.5)+64*io(u,4.7,.4)
        for i,(a,b,c,d,at) in enumerate(R):
            s=spr(u,at,.62)
            if s>0: on=io(u,at+.85,.15); y=1010+i*225-cam*300; c_beam(k,g,u-at-.8,-40,y+110,W+40,y+110-20,.5); warp(k,c_row(a,b,c,d,on,t*1.5),W/2+(1-s)*700,y,1.02,-.34,.20-.05*i,-.05,a=cl((u-at)/.12),mb=-60*(1-cl((u-at)/.25)))
        emit(k,g,grain=0); txt(k,W/2,400,f'RM {tot:,.0f}',190,'#FFD9D2','D7',c2='#E0402F') if tot>=1 else 0
        txt(k,W/2,540,'hilang tanpa sedar',56,'#C9DCC2','D5',a=io(u,1.2,.4))
    G_,u=now(Pv['my10'],t)
    if G_: kcap(k,t,G_,1450,82,WH,LI,until=u)
def gaya_3(k,g,t):
    bad=io(t,5.5,.15)*(1-io(t,6.62,.15)); h_bg(k,g,t,bad); emit(k,g)
    if t<6.62:
        mv=e3(t,3.75,.6)*125; k.c.save(); k.c.translate(0,-mv)
        h_msg(k,g,0,565,'aiman','Kenapa ni?',t-.35,1,84,.55,'worry',tick=2 if t>1.75 else 1,fc=(-1,0))
        if t<2.45: h_dots(k,t,845,t-1.55)
        else: h_msg(k,g,0,845,'hana','Tak ada apa-apa.',t-2.45,-1,78,.6,'sad',mw=560,fc=(-1,.6))
        if t>4.0: u=t-4.5; h_msg(k,g,0,1125,'aiman','Oh, okay.',u,1,84,.3,'shock' if bad>.5 else 'happy',sh=math.sin(t*70)*13*max(0,1-(t-5.6)/.5) if t>5.6 else 0,cols=(mix(CA[0],'#FF3355',bad),mix(CA[1],'#B3123A',bad)),fc=(0,1) if t<5.5 else (-1,0))
        k.c.restore()
        if t>5.6: z=spr(t,5.62,.45); k.lay(300,1080,z,-.12); k.circ(0,0,86,'#FF2B4A'); icon(k,'silang',0,0,140,WH,14); k.end()
        h_head(k,t,'hana','Sayang','dalam talian',t+.4,typing=1.5<t<2.45,mood='sad' if t>2.3 else 'calm')
    else:
        u=t-6.62; w2=u-2.35; h_flip(k,g,u,'"Tak ada apa-apa"','Saya terluka' if w2<1.0 else 'Saya terluka, tapi penat nak terangkan',800,at=2.05,sz=100 if w2<1.0 else 84)
        m='sad' if u<2.4 else 'tired'; s=spr(u,.05,.6); ava(k,'hana',W/2,440+8*math.sin(t*1.7),150*s,m,WH,CB[1],(0,.8)); 
        if u>.6: txt(k,W/2,1090,'maksud sebenar' if u>2.35 else 'apa maksudnya?',54,'#C9CFEA','D5',a=cl((u-.6)/.3))
    G_,u=now(Pv['my09'],t)
    if G_: kcap(k,t,G_,1450,86,WH,'#FFD60A',until=u,shade='#05060E')
def gaya_4(k,g,t):
    sw=6.68; wh=lambda c:max(0,1-abs(t-c)/.17)
    if t<sw: z=1.02+.10*e3(t,1.85,1.2)+.012*t; k_land(k,'kundasang',z,750+22*math.sin(t*.35)-60*io(t,6.4,.3),1010-90*e3(t,1.85,1.2),mb=wh(sw)*170 if wh(sw)>.05 else 0,soft=.55*(1-io(t,1.75,.4)))
    else: u=t-sw; z=1.04+.10*e3(u,2.6,1.2)+.012*u; k_land(k,'skymirror',z,810+60*(1-e3(u,0,.4))+18*math.sin(u*.4),1040-95*e3(u,2.6,1.2),mb=wh(sw)*170 if wh(sw)>.05 else 0,soft=.55*(1-io(u,2.62,.4)))
    if t<1.98: l_ask(k,t,'New Zealand?',660,.05,.75,1.42)
    elif t<sw: l_pin(k,0,330,0,'Kundasang','Sabah, Malaysia',t-1.98,.05,[('Ladang lembu',2.1),('Gunung Kinabalu',3.35)])
    elif t<9.3: l_ask(k,t-sw,'Bolivia?',660,.12,.6,1.78)
    else: l_pin(k,0,262,0,'Sky Mirror','Selangor, Malaysia',t-9.3,.05,[('Air surut',2.75),('Laut jadi cermin',3.6)])
    G_,u=now(Pv['my04'],t)
    if G_: l_cap(k,t,G_,1450,u)
def gaya_5(k,g,t):
    B=[0,2.5,4.72,7.7,9.32]; COL=['#FFB52E','#39B8F0','#B47CFF','#FF7A3C','#FF4B1F']; e=bisect.bisect_right(B,t)-1; u=t-B[e]; w_bg(k,t,COL[e],COL[max(0,e-1)],u); q=1-cl((t-(B+[12.4])[e+1]+.14)/.14)*.0
    if e==0: w_cab(k,W/2,900+4*math.sin(t*2),u-.12,.55)
    elif e==1:
        z=spr(u,0,.6); bagp(k,W/2,880,z*2.75,'#39B8F0',.05*math.sin(u*3)); [bagp(k,W/2+math.cos(i*1.256+.4)*(620*(1-e3(u,.35+i*.16,.5))+105),930+math.sin(i*1.256+.4)*(620*(1-e3(u,.35+i*.16,.5))+70),.92*spr(u,.35+i*.16,.4),('#FF5A4A','#FFB52E','#55D187','#B47CFF','#FF7FA2')[i],i*.7+.1*math.sin(u*4+i)) for i in range(5)]
    elif e==2: w_tub(k,W/2,900,u,9e9,.10*math.sin(u*5)*math.exp(-u*.6)+(.09*math.sin(u*16)*io(u,2.45,.4)))
    elif e==3: w_tub(k,W/2,930,u+1,1.10)
    else:
        if u<1.62:
            w_btn(k,W/2,900,'BUANG',u,110,'#FF6A4A','#E8361A',WH); m=e3(u,.35,.45); jx=26*math.sin(u*23)*io(u,.8,.1); curs(k,W/2+120+(1-m)*400+jx,950+(1-m)*500-60*io(u,.8,.2)*abs(math.sin(u*7)),1.9,col=WH)
        else: w_scale(k,W/2,900,u-1.62,.45)
    G_,x=now(Pv['my07'],t)
    if G_: w_words(k,t,G_,1420,104,until=x)
def gaya_6(k,g,t):
    T=t-15.0; E=ENV; f=int(t*30); a=float(E[min(max(f,0),len(E)-1)]); BL,BL2,PK,PK2='#3C8CFF','#6FE3FF','#FF5C93','#FFB36B'
    sil=io(t,15.3,.8)*(1-io(t,19.3,.4)); his=io(t,19.35,.3)*(1-io(t,21.7,.3)); bo=io(t,21.7,.7); al=.35 if t<16.6 else 1
    o_bg(k,g,t,'#2E6BFF','#FF3D7F',.55+.35*a)
    xs=W*.5-(250-0*bo)*1 if 1 else 0; hx=W/2-250+bo*70*io(t,23.0,1.2); wx=W/2+250-bo*70*io(t,23.0,1.2)
    dim=.30+.70*(1-sil); wife=io(t,16.55,.5); hr=235*(1-.32*sil)*(1+.10*his)*(1-.12*bo); wr=235*(1+.12*wife*(1-his))*(1-.12*bo)*(1-.22*his)
    orb(k,g,hx,700+60*sil-20*his,hr,t*(1-.6*sil) if 0 else t,a*his+.12*(1-sil)+a*.35*bo,BL,BL2,1-.8*his,max(dim,his),glow=.5*max(dim,his))
    orb(k,g,wx,700,wr,t+9,a*wife*(1-his)*(1-bo)+a*.35*bo,PK,PK2,1-.9*wife*(1-his)*(1-bo),1-.62*his,glow=.55*(1-.6*his))
    if bo>0: g.glow(W/2,700,420,'#FFE2C4',.42*io(t,23.0,1.2))
    wave(k,g,1105,t,E,f,mix(BL,PK,.0),PK,120); emit(k,g)
    for x,n,s in((hx,'SUAMI',max(dim,his)),(wx,'ISTERI',1-.5*his)): txt(k,x,384+(60*sil-20*his if n=='SUAMI' else 0),n,44,WH,'D7',a=.85*s)
    S_=[z for z in T_('my02')['sent']]; Wd=T_('my02')['words']
    for i,z in enumerate(S_):
        nx=S_[i+1]['s']-.12 if i+1<len(S_) else 99
        if z['s']-.22<=t<nx: ap=cl((t-z['s']+.22)/.18)*(1-cl((t-nx+.12)/.12)); dcap(k,t,[w for w in Wd if z['s']-.01<=w['s']<z['e']],1400,78,WH,'#59607A','D7',900,a=ap,acc='#FFD9A0')
ENV=env('my02')
SM=[('my01',0,12.35,gaya_1,'NEON'),('my10',0,14.45,gaya_2,'KAD 3D'),('my09',0,11.6,gaya_3,'CHAT'),('my04',0,14.7,gaya_4,'KACA'),('my07',0,12.45,gaya_5,'PUTIH'),('my02',15.12,25.05,gaya_6,'GELOMBANG')]
def still(i,ts):
    v,a,b,fn,n=SM[i-1]; g=GL(); I=[]
    for t in ts: k=S(W,H); k.t=t; k.D=2; fn(k,g,t); tagn(k); badge(k,i,9); I.append(Image.fromarray(arr(k)[...,[2,1,0]].copy()).resize((360,640),Image.LANCZOS))
    o=Image.new('RGB',(366*len(I),640)); [o.paste(x,(j*366,0)) for j,x in enumerate(I)]; o.save(f'st{i}.jpg',quality=90)
ty=lambda a,d,n: [(a+d*i/n,'tick',1+.12*((i*7)%5)) for i in range(n)]
EV=[ty(.55,1.2,24)+[(0,'whoosh'),(1.78,'imp'),(1.8,'err'),(2.2,'whoosh'),(3.52,'click'),(4.17,'pop'),(4.79,'pop',1.1),(5.41,'pop',1.2),(6.88,'err'),(6.88,'imp'),(8.57,'imp',.6),(9.0,'imp',.6),(9.35,'imp',.7),(10.3,'shim')]+ty(2.33,.95,18),
 ty(.1,1.,24)+[(0,'whoosh'),(1.1,'ding'),(1.4,'whoosh'),(4.0,'whoosh'),(7.6,'click'),(7.66,'ding'),(9.1,'whoosh',.35),(10.05,'ding'),(11.1,'whoosh',.35),(12.02,'ding',1.06),(12.95,'whoosh',.35),(13.88,'ding',1.12)]+ty(1.7,1.7,20),
 [(.35,'pop'),(1.55,'drop',.8),(2.45,'pop',.85),(4.5,'pop'),(5.55,'err'),(5.55,'imp',.45),(6.55,'whoosh'),(8.62,'whoosh',.6,.3),(9.0,'imp',.5),(9.7,'drop')]+ty(.45,.5,8)+ty(2.55,.6,10),
 ty(.05,.7,12)+[(0,'shim'),(1.42,'click'),(1.45,'err'),(1.9,'shim'),(4.08,'drop'),(5.33,'drop',1.12),(6.45,'whoosh',.5,.34),(8.46,'click'),(8.5,'err'),(9.3,'shim',1.1),(12.0,'drop'),(12.85,'drop',1.12)]+ty(6.8,.6,8),
 [(.12,'pop',.8),(.55,'whoosh',.35)]+[(.68+i*.07,'pop',.9+.12*(i%5),{'g':.55}) for i in range(9)]+[(2.5,'pop',.7)]+[(2.85+i*.16,'pop',1+.1*i,{'g':.7}) for i in range(5)]+[(4.72,'pop',.8),(7.1,'err',{'g':.4}),(7.8,'pop',.6),(7.8,'whoosh',.5,.3),(9.32,'pop'),(10.1,'click'),(10.4,'click'),(10.7,'click'),(10.95,'pop',.8),(11.4,'whoosh',.4)],
 [(1.2,'swell',1.6,98),(4.2,'swell',2.2,82),(6.5,'swell',1.6,110),(7.9,'shim',.75),(7.9,'swell',1.8,131)]]
def audio():
    import scipy.io.wavfile as wf; from bunyi import mixdown; V=[];X=[]
    for (v,a,b,fn,n),e in zip(SM,EV):
        x=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'../my/V_{v}.wav','-af','loudnorm=I=-16:TP=-2,aresample=48000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout; x=np.frombuffer(x,np.int16)/32768.; m=int((b-a)*30)/30; y=np.zeros(int(round(m*48000))); y[:min(len(x),len(y))]=x[:len(y)]; V.append(y); s=mixdown(e,m+.001); z=np.zeros_like(y); z[:min(len(s),len(z))]=s[:len(z)]; X.append(z)
    V=np.concatenate(V); X=np.concatenate(X); wf.write('v.wav',48000,(V.clip(-1,1)*32767).astype(np.int16)); wf.write('x.wav',48000,(X.clip(-1,1)*32767).astype(np.int16)); tot=len(V)/48000
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','v.wav','-ss','20','-i','/home/claude/safin-ahmed-my/safin-videos/music/shafin_main_bgm.mp3','-i','x.wav','-filter_complex',f"[0:a]aformat=channel_layouts=stereo,asplit[v][k];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-30:TP=-6,aresample=48000,afade=t=in:d=0.3,afade=t=out:st={tot-1}:d=1[m0];[m0][k]sidechaincompress=threshold=0.05:ratio=2.5:attack=30:release=350[m];[2:a]volume=0.55,aformat=channel_layouts=stereo[f];[v][m][f]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]",'-map','[o]','-t',str(tot),'A.wav']); return tot
def badge(k,i,u,light=0):
    s=1+1.6*(1-e5(u,.05,.55)); k.lay(W-100,178,s); k.circ(0,0,58,'#FFD60A'); txt(k,0,1,str(i),78,'#14161F','D9'); k.end()
def clip(i):
    v,a,b,fn,n=SM[i-1]; cv2.setNumThreads(1); g=GL(); k=S(W,H); k.D=2; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-threads','1','-g','60','-pix_fmt','yuv420p',f'tmp_{i}.mp4'],stdin=subprocess.PIPE)
    for f in range(int((b-a)*30)): random.seed(f); k.t=t=a+f/30; k.c.save(); fn(k,g,t); tagn(k); badge(k,i,f/30); k.c.restore(); k.sf.flush(); assert k.c.status()==0 and g.c.status()==0,(i,f); p.stdin.write(k.sf.get_data())
    p.stdin.close(); assert p.wait()==0; os.rename(f'tmp_{i}.mp4',f'g{i}.mp4'); print(i,n,'ok',flush=True)
if __name__=='__main__' and sys.argv[1]=='clip': [clip(int(i)) for i in sys.argv[2:]]
if __name__=='__main__' and sys.argv[1]=='join':
    print(audio()); open('l.txt','w').write(''.join(f"file 'g{i}.mp4'\n" for i in range(1,len(SM)+1))); subprocess.check_call('ffmpeg -v error -y -f concat -i l.txt -i A.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart contoh_6_gaya.mp4',shell=True)
if __name__=='__main__' and sys.argv[1]=='st': still(int(sys.argv[2]),list(map(float,sys.argv[3:])))
