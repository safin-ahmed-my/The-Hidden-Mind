# joins ten finished stories into one 16:9 video: the scene is redrawn without captions on the left and melts into its own blurred colours, big captions on the right
import sys
LG=sys.argv[1]; EN=LG=='en'
if EN: import hari4; from hari4 import *
else: from hari3 import *
WW,HH=1920,1080; CX=1450; O=['en21','en23','en22','en24','en25'] if EN else ['my21','my23','my22','my24','my25']
TT=dict(en21=['THE WRONG','TRANSFER'],en23=['SHE SAYS','"ANYTHING"'],en22=['ONLY','EGGS'],en24=['$5','A DAY'],en25=['KEEP','LEARNING'],my21=['RM500 MASUK','AKAUN'],my23=['"NAK MAKAN','APA?"'],my22=['BELI','TELUR SAJA'],my24=['RM5','SEHARI'],my25=['JANGAN HABIS','BELAJAR'])
CW=918; X0=80; Y0,Y1=112,1382
al=np.ones(CW,np.float32); q=np.linspace(0,1,62,dtype=np.float32); q=q*q*(3-2*q); al[:62]=q; al[-62:]=q[::-1]; AL=(np.repeat(al[None,:],HH,0)*255).astype(np.uint8); AL=cv2.merge([AL]*4)
RM={}; DY=0
def ramp(dk):
    if dk not in RM: x=np.arange(WW,dtype=np.float32); r=1-(1-dk)*np.clip((x-(X0+CW-60))/420,0,1); r=r*(1-(1-dk)*np.clip((X0+60-x)/200,0,1)); RM[dk]=cv2.merge([(np.repeat(r[None,:],HH,0)*255).astype(np.uint8)]*4)
    return RM[dk]
def comp(a,dk):
    """the scene melts into its own edge colours"""
    c=cv2.resize(a[Y0+DY:Y1+DY],(CW,HH),interpolation=cv2.INTER_AREA); s=cv2.resize(c,(15,18),interpolation=cv2.INTER_AREA); m=np.empty((18,32,4),np.uint8); m[:]=s.mean((0,1)); m[:,1:16]=s; m[:,0]=s[:,0]; e=cv2.GaussianBlur(s,(0,0),2.5,borderType=cv2.BORDER_REPLICATE)
    m[:,16:]=e[:,-1:]; m=cv2.GaussianBlur(m,(0,0),2.2,borderType=cv2.BORDER_REPLICATE); b=cv2.resize(m,(WW,HH),interpolation=cv2.INTER_CUBIC)
    r=b[:,X0:X0+CW]; b[:,X0:X0+CW]=cv2.add(cv2.multiply(c,AL,scale=1/255),cv2.multiply(r,255-AL,scale=1/255))
    if dk<1: b=cv2.multiply(b,ramp(dk),scale=1/255)
    b[...,3]=255; return b
def side(k,t,D,i,st,N):
    f=STY[st]; fg=f['fg']; k.lay(CX,0); k.c.translate(-W/2,0)
    s=spr(t,.10,.5)
    if s>0: k.lay(W/2,150,s); k.rr(-84,-44,168,88,44,f['acc'] if st!='putih' else '#FF4B1F'); txt(k,0,2,f'{i+1} / {N}',50,'#0B0B14' if st!='putih' else WH,'D8'); k.end()
    headl(k,TT[D.v],320,st,112,(1,),t-.12 if t<3 else 9)
    G_,u=D.cap(t)
    if st=='orb':
        for j,z in enumerate(D.S):
            a,b=z['s']+LEAD,z['e']+LEAD; nx=D.S[j+1]['s']+LEAD-.12 if j+1<len(D.S) else D.end+9
            if a-.22<=t<nx: dcap(k,t,[x for x in D.W if a-.01<=x['s']<b-.01],660,66,WH,'#7A829E','D7',760,a=cl((t-a+.22)/.18)*(1-cl((t-nx+.12)/.12)),acc=f['acc'])
    elif G_: w_words(k,t,G_,660,100,until=u,mw=770) if st=='putih' else kcap(k,t,G_,660,96,WH,f['acc'],'D8',mw=780,until=u,shade='#04060C')
    for j in range(N): k.circ(W/2+(j-(N-1)/2)*46,930,14 if j==i else 9,f['acc'] if j<=i and st!='putih' else '#FF4B1F' if j<=i else fg,1 if j<=i else .28)
    k.end()
def one(i,v,go=None):
    global DY; DY=70 if v=='my23' else 0
    D=Vd(v); st=VID[v]['st']; g=GL(); k=S(W,H); k.D=2; K=S(WW,HH); K.D=2; n1=int((D.end+.40)*30); T=[int(D.end*30*x) for x in go] if go else range(2,n1); I=[]; dk=1 if st=='putih' else .62; P=None if go else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{WW}x{HH}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-g','60','-pix_fmt','yuv420p',f'L_{v}.tmp.mp4'],stdin=subprocess.PIPE); b0=None
    for n in T:
        t=min(n/30,D.end-.01); random.seed(n); k.t=t; k.g_=g; k.c.save(); VID[v]['fn'](k,g,t,D); k.c.restore(); k.sf.flush(); K.sf.flush(); arr(K)[:]=comp(arr(k),dk); K.t=t; K.c.save(); side(K,t,D,i,st,len(O)); K.lay(CX-222,853); tagn(K) if st!='putih' else tagn(K,WH,'#14161F','#FFD60A',.92); K.end()
        z=max(1-(n-2)/7,(n-n1+8)/7 if n>n1-8 else 0,0)
        if z>0 and not go: K.c.rectangle(0,0,WW,HH); K.f('#000000',min(1,z))
        K.c.restore(); assert k.c.status()==0 and K.c.status()==0; K.sf.flush()
        if go: I.append(Image.fromarray(arr(K)[...,[2,1,0]].copy()).resize((640,360),Image.LANCZOS))
        else: P.stdin.write(K.sf.get_data())
    if go: return I
    P.stdin.close(); assert P.wait()==0; os.rename(f'L_{v}.tmp.mp4',f'L_{v}.mp4'); d=(n1-2)/30; subprocess.check_call(['ffmpeg','-v','error','-y','-ss',str(2/30),'-t',str(d),'-i',f'A_{v}.wav','-af',f'afade=t=out:st={d-.3}:d=0.3',f'L_{v}.wav']); print(v,'ok',flush=True)
def outro(go=0):
    global DY; DY=0
    c=dict(q=['WHICH ONE','IS YOU?'] if EN else ['YANG MANA','PALING KENA?']); g=GL(); k=S(W,H); k.D=2; K=S(WW,HH); K.D=2; tot=5.; P=None if go else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{WW}x{HH}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-g','60','-pix_fmt','yuv420p','L_akhir5'+LG+'.mp4'],stdin=subprocess.PIPE)
    for n in ([120] if go else range(150)):
        t=n/30; k.t=t; k.g_=g; k.c.save(); endcard(k,g,t,c,'neon',t); k.c.restore(); k.sf.flush(); K.sf.flush(); arr(K)[:]=comp(arr(k),.7); K.t=t; K.c.save()
        for i,v in enumerate(O):
            z=spr(t,.25+i*.12,.5); y=235+i*142
            if z>0: K.lay(1070,y,z); K.circ(44,0,48,CY1); txt(K,44,3,str(i+1),58,'#0B0B14','D8'); txt(K,120,2,' '.join(TT[v]),56,WH,'D8','lm'); K.end()
        ktx(K,1450,1015,'Write the number in the comments' if EN else 'Tulis nombor di komen',52,t-1.1,'#FFD60A','D7',stag=.012); z=max(1-n/7,(n-142)/7,0)
        if z>0 and not go: K.c.rectangle(0,0,WW,HH); K.f('#000000',min(1,z))
        K.c.restore(); assert k.c.status()==0 and K.c.status()==0; K.sf.flush()
        if go: Image.fromarray(arr(K)[...,[2,1,0]].copy()).save('lout'+LG+'.jpg',quality=88); return
        P.stdin.write(K.sf.get_data())
    P.stdin.close(); assert P.wait()==0; import scipy.io.wavfile as wf; x=mixdown([(0,'whoosh',.4),(.35,'pop')]+[(.25+i*.12,'pop',.8+.08*i) for i in range(5)]+[(1.35,'click'),(1.42,'ding')],tot); wf.write('x_akhir5.wav',48000,(x.clip(-1,1)*32767).astype(np.int16)); subprocess.check_call(['ffmpeg','-v','error','-y','-i','x_akhir5.wav','-ss','40','-i','/home/claude/safin-ahmed-my/safin-videos/music/shafin_main_bgm.mp3','-filter_complex',f'[0:a]volume=0.5,aformat=channel_layouts=stereo[a];[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-23:TP=-6,aresample=48000,afade=t=in:d=0.3,afade=t=out:st={tot-1}:d=1[b];[a][b]amix=inputs=2:normalize=0:duration=first[o]','-map','[o]','-t',str(tot),'L_akhir5'+LG+'.wav'])
if __name__=='__main__':
    if sys.argv[2]=='sh':
        R=[one(i,v,(.12,.38,.62,.88)) for i,v in enumerate(O)]; o=Image.new('RGB',(2560,360*len(R))); [o.paste(x,(640*a,360*b)) for b,r in enumerate(R) for a,x in enumerate(r)]; o.resize((1600,225*len(R))).save('leb'+LG+'.jpg',quality=88)
    elif sys.argv[2]=='out': outro(1)
    else:
        for v in sys.argv[3:]: outro() if v=='akhir' else one(O.index(v),v)
