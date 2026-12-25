from hari import *
from alam import *
import alam
# ---------- night river with fireflies ----------
def sungai():
    w,h=WW,HH; Y,X=np.mgrid[0:h,0:w].astype(np.float32); hz=1180; im=vg(w,h,[(0,'#040A20'),(.30,'#0A1C40'),(.52,'#1E4A66'),(.57,'#3F7C86'),(1,'#3F7C86')]); r=np.random.default_rng(3); c=fbm(w,h,700,260,5,5); im+=np.clip(c-.5,0,1)[...,None]*rgb('#5A7FC0')*.9
    for i in range(420): x,y=r.integers(4,w-4),int(r.random()**1.4*900)+4; b=r.random()**3*.9+.15; im[y-1:y+1,x-1:x+1]+=b
    d=np.abs(np.arange(w)-750)/750; top=hz-(70+760*d**1.25)-(fbm(w,8,120,8,7,4,.6)[4]-.5)*260*(.3+d); n=fbm(w,h,60,46,11,5,.62); m=np.clip((Y-top[None]-(n-.5)*120)/4,0,1)*(Y<hz); l=np.clip(.15+(n-.45)*1.5-(Y-top[None])/1500,0,1)[...,None]; im=im*(1-m[...,None])+(rgb('#06131A')*(1-l)+rgb('#1C4A44')*l)*m[...,None]
    dn=im[:hz][::-1][:h-hz].copy(); yy=np.arange(h-hz,dtype=np.float32)[:,None].repeat(w,1); rip=fbm(w,h-hz,260,16,27,4,.6)-.5; mp=(np.tile(np.arange(w,dtype=np.float32),(h-hz,1))+rip*(12+yy*.12)).astype(np.float32); dn=cv2.remap(dn,mp,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*.62+rgb('#0A2434')*.25; im=np.concatenate([im[:hz],dn]); P=[]
    while len(P)<330:
        x=int(r.integers(10,w-10)); y=int(top[x]+r.random()**1.5*(hz-top[x]-20)+16)
        if y<hz-12: P.append((x,y,r.random(),r.random()))
    np.save('flies.npy',np.array(P)); return im
if not os.path.exists('land_sungai.npy'): np.save('land_sungai.npy',(np.clip(sungai(),0,1)[...,::-1]*255).astype(np.uint8))
FL=np.load('flies.npy')
def flies(k,g,t,z,cx,cy,on=1.,sync=0.):
    if on<=0: return
    for x,y,p,q in FL:
        if q>on: continue
        ph=(t*1.15+(p*(1-sync)))%1; b=max(0,1-ph/.34)**1.3 if ph<.34 else (max(0,(ph-.93)/.07) if sync>.5 else 0); b=.10+.90*b; sx,sy=(x-cx)*z+W/2,(y-cy)*z+H/2; r=(3.2+3.4*p)*z
        if -20<sx<W+20 and -20<sy<H: g.circ(sx,sy,r*3.6,'#C8FF4A',.85*b); k.circ(sx,sy,r,'#F6FFC2',min(1,b*1.1)); ry=(2*1180-y-cy)*z+H/2+7*math.sin(t*2+x); g.ell(sx+5*math.sin(t*1.6+y),ry,r*2.0,r*5,'#A8E63A',.30*b)
def boat(k,x,y,s,t,n=3,tel=0):
    k.lay(x,y+6*math.sin(t*1.4),s,.012*math.sin(t*1.1)); IN='#050B12'
    for i in range(n): px=-110+i*(220/max(1,n-1)); k.circ(px,-96,25,IN); k.rr(px-30,-74,60,80,22,IN)
    k.line([(180,-100),(216,60)],IN,9); k.circ(168,-126,24,IN); k.rr(140,-104,56,100,20,IN); k.c.new_path(); k.c.move_to(-260,-22); k.c.curve_to(-190,60,190,60,270,-30); k.c.line_to(-260,-22); k.c.close_path(); k.f(IN); k.line([(-256,-22),(266,-30)],'#2E5A66',4,.8); k.end()
def bug(k,g,x,y,s,b):
    g.glow(x,y+70*s,210*s,'#C8FF4A',.9*b); k.lay(x,y,s); [k.ell(sx*46,-10,34,86,'#D9E8E0',.35,sx*.45) for sx in(-1,1)]; k.ell(0,0,40,88,'#2A2A33'); k.ell(0,-86,30,26,'#C46A3A'); k.ell(0,58,33,42,mix('#5A6A2A','#F2FF8A',b)); [k.line([(sx*10,-106),(sx*34,-150)],'#2A2A33',6) for sx in(-1,1)]; [k.circ(sx*14,-92,6,'#0B0B12') for sx in(-1,1)]; k.end()
def my11(k,g,t,D):
    e=D.sen(t); a=D.w('kelip'); z=1.0+.010*t+.10*e3(t,D.B[3],1.2); cx,cy=750+30*math.sin(t*.25),1000; on=.30*io(t,.2,1.)+.70*io(t,a,1.0); sy=io(t,D.w('serentak')-.3,.8); k_land(k,'sungai',z,cx,cy); flies(k,g,t,z,cx,cy,on,sy)
    if e in(4,5,6,7,8,9): boat(k,W*.5+(-300+42*(t-D.B[4]) if e<20 else 0),1290,1.05,t,3)
    emit(k,g,1.1,.8)
    if t<a: 
        if t>D.w('Ini')-.1: l_ask(k,t-D.w('Ini')+.1,'Lampu?',600,.02,.35,D.w('lampu')+.1-D.w('Ini')+.1)
    elif e<=2: u=t-a; headl(k,['KELIP-KELIP!'],470,'kaca',170,(0,),u)
    if D.B[3]<=t<D.w('Yang'): l_pin(k,0,300,0,'Kg. Kuantan','Kuala Selangor',t-D.B[3],.05,[('Pokok berembang',D.w('berembang')-D.B[3]-.2)],940)
    if D.w('Yang')-.05<=t<D.w('Nak'):
        u=t-D.w('Yang')+.05; s=spr(u,0,.6); kaca(k,90,330,900,500,70,cl(u/.2),dark=.35); fl=max(0,1-((t*1.15)%1)/.34)**1.3; q=io(t,D.w('pikat')-.2,.5); g.used=0; bug(k,g,330+60*q,560,1.25*s,.15+.85*fl); bug(k,g,750-60*q,570,1.05*s*q,.15+.85*fl) if q>0 else 0; emit(k,g,grain=0); txt(k,330+60*q,780,'JANTAN',46,WH,'D7',a=cl(u/.3)); txt(k,750-60*q,780,'BETINA',46,WH,'D7',a=q)
    if D.w('Nak')-.05<=t<D.w('Kadang'):
        L=[('Waktu malam',D.w('waktu')),('Bulan gelap',D.w('bulan')),('Naik bot',D.w('Naik')),('Tutup lampu telefon',D.w('tutup'))]
        for i,(x,a_) in enumerate(L):
            q=spr(t,a_-.1,.5)
            if q>0: y=290+i*150; k.lay(W/2,y+60,q); k.c.translate(-W/2,-y-60); kaca(k,150,y,780,122,60,min(1,q),dark=.25); k.circ(216,y+61,34,WH); icon(k,'betul',216,y+61,50,'#0E7F5A',14); txt(k,280,y+61,x,58,WH,'D7','lm'); k.end()
    if t>=D.w('Awak')-.05: headl(k,['BAWA SIAPA','KE SINI?'],480,'kaca',150,(1,),t-D.w('Awak')+.05)
def cv11(k,g): k_land(k,'sungai',1.06,750,1000); flies(k,g,0,1.06,750,1000,1,1); boat(k,540,1330,1.25,0,3); emit(k,g,1.1,.8); headl(k,['POKOK INI','MENYALA','SENDIRI?!'],620,'kaca',180,(1,))
def bg11(k,g,t): z=1.1; k_land(k,'sungai',z,750,1000); flies(k,g,t,z,750,1000,1,1); boat(k,540,1400,1.1,t,3); emit(k,g,1.1,.8)
# ---------- white: "dah makan?" ----------
def plate(k,x,y,z,u,egg=1,t=0):
    s=spr(u,0,.6)*z; k.lay(x,y,s); shade(k,-330,60,660,120,60,50,.35,40,'#2A2440'); k.ell(0,60,360,150,'#DDE3F0'); k.ell(0,48,360,150,'#FFFFFF'); k.ell(0,50,262,104,'#EDF1F8'); k.ell(-30,0,176,96,'#FFFDF6'); [k.ell(-150+((i*97)%250),-52+((i*53)%104),13,7,'#E9E3D2',1,i) for i in range(30)]
    if egg: k.ell(70,-34,96,52,'#FFFFFF'); k.ell(72,-46,40,30,'#FFB521'); k.ell(62,-54,12,8,'#FFE3A0')
    [k.rr(168+i*26,20+i*8,92,22,11,'#3FAE5A') for i in range(3)]; k.ell(-214,46,44,26,'#D8341F'); k.ell(-220,38,14,7,'#FF8A6A')
    for i in range(3): p=(t*.5+i*.33)%1; c=k.c; c.new_path(); c.move_to(-90+i*90,-110-90*p); c.curve_to(-120+i*90,-150-90*p,-60+i*90,-190-90*p,-90+i*90,-230-90*p); k.st('#B9C1D6',13,.55*math.sin(math.pi*p))
    k.end()
def wbub(k,x,y,tx,u,sz=92,a='#FF7A4A',b='#E8361A',side=-1,fg=WH,mw=720):
    s=spr(u,0,.5)
    if s<=0: return
    L=k.wrap(tx,sz,mw,'D8'); w=max(tw_(l,'D8',sz) for l in L)+110; h=len(L)*sz*1.16+76; k.lay(x,y,s); k.poly([(side*w*.22,h/2-14),(side*w*.36,h/2+62),(side*w*.08,h/2-14)],b); soft(k,-w/2,-h/2,w,h,56,a,b,rim=0); [txt(k,0,(i-(len(L)-1)/2)*sz*1.16,l,sz,fg,'D8') for i,l in enumerate(L)]; k.end()
def face(k,n,x,y,r,mood,u,bgc='#FFD9C4',look=(0,0)):
    s=spr(u,0,.5)
    if s>0: shade(k,x-r*s,y-r*s,2*r*s,2*r*s,r*s,34,.25,28,'#2A2440'); ava(k,n,x,y,r*s,mood,WH,bgc,look)
def tk(D,t): return 'talk' if D.amp(t)>.3 else 'calm'
def my12(k,g,t,D):
    e=D.sen(t); m=[0,0,1,1,1,2,2,3,3,4,4]; C_=['#FFB52E','#39B8F0','#B47CFF','#FF7A3C','#2BB673']; b=0
    for i,x in enumerate([0,D.w('Mak'),D.w('Nampak'),D.w('Dalam'),D.w('Jadi')]): b=i if t>=x-.05 else b
    st=[0,D.w('Mak'),D.w('Nampak'),D.w('Dalam'),D.w('Jadi')][b]; u=t-st+.05; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        x=D.w('Kita'); face(k,'aiman',300,900,170,'calm',u,'#9FD8E8',(1,0)); face(k,'hana',780,900,170,'happy' if t>x else 'calm',u-.1,'#FFC2D4',(-1,0)); 
        if t<x: wbub(k,W/2,520,'Saya sayang awak',t-D.w('saya'),88,'#C9CEDD','#AEB5CB'); (k.lay(W/2,520,spr(t,x-.35,.4),-.08),icon(k,'silang',0,0,300,'#FF2B4A',10),k.end()) if t>x-.35 else 0
        else: wbub(k,W/2,520,'Dah makan?',t-D.w('dah'),130)
    elif b==1:
        for i,(n,x,lb) in enumerate((('mak',D.w('Mak'),'MAK'),('zul',D.w('Kawan'),'KAWAN'),('sofea',D.w('Suami'),'ISTERI'))):
            y=430+i*300; q=t-x+.05
            if q>0: sx=230 if i%2==0 else 850; face(k,n,sx,y,116,'happy',q,'#FFE0B8',(1 if i%2==0 else -1,0)); wbub(k,620 if i%2==0 else 460,y-10,'Dah makan?',t-D.w('dah',i+1),84,['#FF7A4A','#39B8F0','#B47CFF'][i],['#E8361A','#1B7FC0','#7A45D0'][i],-1 if i%2==0 else 1)
    elif b==2:
        x=D.w('awak',1)-.1; v=io(t,x-.45,.6); f=v<.5; an=math.pi*v
        def fn(q,f=f): q.grad(0,0,900,360,*(('#FF7A4A','#E8361A') if f else ('#3FD08A','#17915A'))); q.rr(0,0,900,360,1,WH,0); txt(q,450,180,'Dah makan?' if f else 'Awak okey tak?',106 if not f else 126,WH,'D9')
        q=pcache(('mk',f),900,360,lambda q:(q.rr(0,0,900,360,60),q.c.clip(),fn(q))); shade(k,110,560,860,330,60,50,.3,40,'#2A2440'); warp(k,q,W/2,740,.6+.4*spr(u,0,.6),.06,an if f else an-math.pi,.02*math.sin(t)); txt(k,W/2,1010,'yang dia cakap' if f else 'yang dia maksudkan',58,'#6A7090','D6',a=cl(u/.3))
    elif b==3: plate(k,W/2,880,1.25,u,1,t); x=D.w('pinggan')-.3; hz=spr(t,x,.6); (k.lay(W/2-20,700,hz*(1+.05*math.sin(t*7))),icon(k,'hati',0,0,330,'#FF3B5C'),k.end()) if hz>0 else 0
    else:
        x=D.w('Tanya'); face(k,'mak',290,720,190,'happy' if t>D.w('Tanya')+1.2 else 'calm',u,'#E2D4FF',(1,.2)); face(k,'aiman',790,1010,170,tk(D,t) if t>x else 'calm',u-.1,'#9FD8E8',(-1,-.2)); wbub(k,650,560,'Dah.',t-D.w('dah',4),100,'#C9CEDD','#AEB5CB') if t<x else wbub(k,740,480,'Mak dah makan?',t-x-.35,104,'#3FD08A','#17915A',1)
def cv12(k,g): w_bg(k,1,'#FFB52E'); plate(k,W/2,1210,1.15,9,1,1); headl(k,['"DAH MAKAN?"','= SAYA','SAYANG AWAK'],600,'putih',150,(0,))
# ---------- neon: three sentences of a scammer ----------
def nphone(k,g,x,y,s,u,call=1,off=0,t=0,name='No. tidak dikenali',out=0):
    """own simple phone with an incoming call"""
    sh=math.sin(t*55)*7*(1 if call and (t*1.3)%1<.55 and not off else 0); k.lay(x+sh,y,s); g.lay(x+sh,y,s); g.line([tuple(p) for p in rrpts(-250,-470,500,940,76,120)],mix('#FF3355','#4FD8FF',off),26,.8); g.end(); k.end(); emit(k,k.g_,grain=0); k.lay(x+sh,y,s); g.lay(x+sh,y,s); k.rr(-250,-470,500,940,76,'#0B0B14'); k.rr(-250,-470,500,940,76); k.st(mix('#FF3355','#4FD8FF',off),6,.9); k.rr(-60,-446,120,26,13,'#1C1C2B')
    k.circ(0,-210,92,'#1E1E30'); k.circ(0,-236,34,'#8C90A8'); k.ell(0,-160,58,36,'#8C90A8'); txt(k,0,-70,name,44,WH,'D6'); txt(k,0,-14,'menghubungi...' if out else 'sedang memanggil' if not off else 'panggilan tamat',34,'#9BA0B8','D5'); 
    for sx,c in(((0,'#FF3355'),) if out else ((-1,'#FF3355'),(1,'#2ED573'))): pr=1-.12*off if sx<0 else 1; k.circ(sx*120,280,70*pr,c,1 if out or sx<0 or not off else .25); k.lay(sx*120,280,1,2.35 if out or sx<0 else 0); icon(k,'tel',0,0,66,WH,9); k.end()
    k.end(); g.end()
def qcard(k,g,y,n,tx,u,h=300,acc='#FF3355',sz=70,sub=None):
    s=spr(u,0,.55)
    if s<=0: return
    k.lay(W/2,y+h/2,.8+.2*s); g.lay(W/2,y+h/2,.8+.2*s); k.c.translate(-W/2,-y-h/2); g.c.translate(-W/2,-y-h/2); glass(k,70,y,940,h,56,'#140A14',.96,.2); comet(k,g,70,y,940,h,56,u,(acc,'#FF7A3C'),.36,a=cl(u/.3)); emit(k,g,grain=0); k.circ(180,y+h/2,68,acc); txt(k,180,y+h/2+2,str(n),92,WH,'D9'); L=k.wrap(tx,sz,690,'D7'); [ktx(k,284,y+h/2+(i-(len(L)-1)/2)*sz*1.2,l,sz,u-.12-i*.16,WH,'D7','lm',stag=.012) for i,l in enumerate(L)]; k.end(); g.end()
def my13(k,g,t,D):
    red=1-io(t,D.w('Ingat')-.1,.4)*(1-0); n_bg(k,g,t,mix('#5B22F0','#D0143C',red*.9),mix('#CDB6FF','#FFB0A0',red))
    a,b,c=D.w('Satu'),D.w('Dua'),D.w('Tiga'); T0=D.w('tiga')
    if t<a-.05:
        off=1 if t>D.w('letak')-.02 else 0; nphone(k,g,W/2,860,.98+.02*math.sin(t*3),t,1,off,t); emit(k,g); x=D.w('letak')
        m=e3(t,x-.7,.6); curs(k,W/2-120+(1-m)*600,1150+(1-m)*400,1.7) if t>x-.7 else 0; ripple(k,W/2-120,1135,t-x,'#FF3355',220)
    elif t<D.w('Ingat')-.05:
        emit(k,g); mv=0; qcard(k,g,330,1,'"Akaun anda terlibat kes jenayah"',t-a+.05); qcard(k,g,670,2,'"Jangan beritahu sesiapa"',t-b+.05); qcard(k,g,1010,3,'"Pindahkan duit ke akaun selamat"',t-c+.05)
    elif t<D.w('Penipu')-.05:
        u=t-D.w('Ingat')+.05; emit(k,g); ktx(k,W/2,430,'BANK NEGARA',118,u-.2,WH,'D9',c2='#9D7BFF'); x=D.w('pernah')-.15; z=spr(t,x,.45)
        if z>0: g.glow(W/2,640,420,'#FF3355',.6); emit(k,g,grain=0); k.lay(W/2,640,z,-.05); w_=tw_('TAK PERNAH','D9',150)+90; k.rr(-w_/2,-105,w_,210,40,'#FF3355'); txt(k,0,4,'TAK PERNAH',150,WH,'D9'); k.end()
        x=D.w('pindahkan',1)-.1; q=spr(t,x,.55)
        if q>0: k.lay(W/2,960,q); glass(k,-430,-120,860,240,52,'#0D0D17',.95,.2); txt(k,-370,-36,'Minta pindah duit',62,WH,'D7','lm'); txt(k,-370,44,'"untuk disimpan"',50,'#A9AEC4','D5','lm'); k.circ(330,0,62,'#FF3355'); icon(k,'silang',330,0,100,WH,13); k.end()
    elif t<D.w('Dah')-.05:
        u=t-D.w('Penipu')+.05; emit(k,g); lw=D.w('letak',1); headl(k,['PENIPU MENANG BILA'] if t<lw-.1 else ['JADI, LAWAN BALIK'],330,'neon',92,(0,) if t>=lw-.1 else (),u if t<lw-.1 else t-lw+.1); R=[('silang','Takut','penipu menang',D.w('takut')),('silang','Tergesa-gesa','penipu menang',D.w('tergesa')),('tel','Letak telefon','anda selamat',D.w('letak',1)),('betul','Bincang dengan keluarga','anda selamat',D.w('bincang'))]
        for i,(ic,p,q,a_) in enumerate(R):
            s=spr(t,a_-.1,.5); v=cl((t-a_+.1)/.2); col='#FF3355' if i<2 else '#2ED573'
            if v>0: y=440+i*200-50*(1-s); glass(k,90,y,900,178,48,mix('#0D0D17',col,.10),.95*v,.35,col); k.rr(124,y+36,106,106,32,col,v); icon(k,ic,177,y+89,72,WH,11); txt(k,266,y+66,p,58,WH,'D7','lm',v); txt(k,266,y+128,q,40,'#A9AEC4','D5','lm',v)
    else: u=t-D.w('Dah'); emit(k,g) if t<D.w('sembilan')-.05 else 0; (nphone(k,g,W/2,860,.9,t,0,1,t),emit(k,g,grain=0)) if t<D.w('sembilan')-.05 else n_num(k,g,t,[('9',D.w('sembilan')),('9',D.w('sembilan',1)),('7',D.w('tujuh'))],sub='Hantar kepada mak ayah',subat=D.w('Hantar'))
def cv13(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); nphone(k,g,W/2,1420,1.1,9,0,0,.7,'Bank Negara?'); emit(k,g); headl(k,['3 AYAT','PENIPU'],480,'neon',230,(1,))
# ---------- chat: K ----------
LONG='Hari ni penat sangat. Bos marah, anak demam, dan saya rindu nak borak dengan awak...'
def my14(k,g,t,D):
    a=D.w('Suami'); kk=D.w('K'); b1=D.w('Bagi'); b2=D.w('Dua'); c=D.w('Cuba'); f=D.w('Ambil'); bad=io(t,kk+.1,.2)*(1-io(t,b1-.05,.2)); h_bg(k,g,t,bad); emit(k,g)
    if t<b1-.05:
        h_msg(k,g,0,520,'hana',LONG,t-.15,-1,62,max(1.2,a-1.0),'tired' if t<kk else 'sad',mw=590,fc=(1,0)); 
        if a-.1<t<kk-.05: h_dots(k,t,1050,t-a+.1,1,'aiman','calm')
        if t>kk-.05: h_msg(k,g,0,1040,'aiman','K',t-kk+.05,1,110,0,'happy',tick=2,fc=(0,1),sh=math.sin(t*70)*12*max(0,1-(t-kk-.1)/.4) if t>kk+.1 else 0,cols=(mix(CA[0],'#FF3355',bad),mix(CA[1],'#B3123A',bad)))
        h_head(k,t,'aiman','Abang','dalam talian',t+.4,typing=a<t<kk,mood='calm')
    elif t<b2-.05:
        y2=D.w('isteri',1) if False else D.w('Bagi',1); 
        for i,(n,x,at,tx,cl_,s_) in enumerate((('aiman',W/2,b1,'Okey, saya faham',CA,D.w('okey')),('hana',W/2,y2,'Saya tak peduli',CB,D.w('saya',1)))):
            s=spr(t,at-.05,.55); y=440+i*430
            if s>0: k.lay(W/2,y+160,s); shade(k,-450,-160,900,320,60,40,.4); k.c.save(); k.rr(-450,-160,900,320,60); k.c.clip(); k.grad(-450,-160,900,320,*cl_); k.c.restore(); ava(k,n,-300,0,104,'happy' if i==0 else 'sad',WH,cl_[1]); txt(k,-160,-74,'"K" =',74,WH,'D9','lm',.85); q=t-s_; [ktx(k,-160,18+j*82,l,70,q-j*.12,WH,'D8','lm') for j,l in enumerate(k.wrap(tx,70,560,'D8'))]; k.end()
    elif t<c-.05:
        u=t-b2+.05; x=D.w('Mesej'); v=D.w('selalunya'); g.glow(W/2,760,420,'#FF7FA2',.4); emit(k,g,grain=0); s=spr(u,0,.5); k.lay(W/2,760,s); k.rr(-420,-230,840,460,80,'#FFFFFF',.09); k.rr(-420,-230,840,460,80); k.st(WH,3,.3); txt(k,0,-130,'nada suara',64,'#C9CFEA','D6')
        for i in range(25): q=(1-io(t,x+.3,.5))*(.3+.7*abs(math.sin(i*1.3+t*9))); xx=-324+i*27; k.line([(xx,60-90*q-4),(xx,60+90*q+4)],mix('#FFD60A','#6A7090',io(t,x+.3,.5)),13)
        k.end()
        if t>v-.1: z=spr(t,v-.1,.5); k.lay(W/2,1120,z,-.03); k.rr(-410,-66,820,132,66,'#FF3355'); txt(k,0,2,'otak isi yang buruk',74,WH,'D8'); k.end()
    elif t<f-.05:
        x=D.w('Okey') if D.w('Okey')>c else D.w('okey',1); h_msg(k,g,0,520,'hana',LONG[:41]+'...',t-c+.3,-1,62,0,'calm',mw=590); h_msg(k,g,0,850,'aiman','Okey sayang, nanti balik kita cerita',t-x+.05,1,76,1.7,'happy',mw=600,tick=2 if t>x+1.9 else 0,fc=(-1,0)); z=spr(t,x+2.0,.5); (k.lay(330,870,z*(1+.05*math.sin(t*8)),-.15),k.circ(0,0,62,WH),icon(k,'hati',0,4,84,'#FF3B5C'),k.end()) if z>0 else 0; h_head(k,t,'aiman','Abang','dalam talian',9,mood='happy')
    else:
        u=t-f+.05; x=D.w('Suami',1) if len([1 for z in D.W if z['w']=='Suami'])>1 else f+2; p=cl(u/max(.6,x-f)); c_=k.c
        if t<x: c_.new_path(); c_.arc(W/2,800,250,0,7); k.st(WH,26,.12); c_.new_path(); c_.arc(W/2,800,250,-1.571,-1.571+6.283*p); k.st('#FFD60A',26); txt(k,W/2,780,str(max(1,5-int(p*5))),280,WH,'D9'); txt(k,W/2,930,'saat',62,'#C9CFEA','D6')
        else: headl(k,['SUAMI AWAK','PUN "K"?'],560,'chat',150,(1,),t-x); ava(k,'aiman',W/2,1000,170*spr(t,x+.2,.5),'shock',WH,CA[1])
def cv14(k,g): h_bg(k,g,1,.7); emit(k,g); headl(k,['SUAMI','BALAS'],430,'chat',200); h_msg(k,g,0,700,'aiman','K',9,1,330,0,'happy'); ava(k,'hana',300,1330,250,'sad',WH,CB[1],(1,-.6))
# ---------- 3D cards: small monthly payments ----------
def my15(k,g,t,D):
    b=D.w('Telefon'); s_=D.w('Satu'); y_=D.w('setahun') if any(x['w'].startswith('setahun') for x in D.W) else D.B[4]; y0=D.w('Dalam'); o=D.w('Otak'); j=D.w('Jadi'); red=io(t,y0,.6)*(1-io(t,j-.1,.3)); c_bg(k,g,t,col=mix('#7BE03C','#E0402F',red)); V=[40,30,25,50]; A=[D.w('empat',1) if False else D.w('Telefon'),D.w('Kasut'),D.w('Baju'),D.w('Set')]
    if t<b-.05:
        q=e5(t,.05,.7); c_num(k,g,t,40*q,700,440,sub='sebulan sahaja',z0=.8+.2*spr(t,0,.6)); x=D.w('perangkap')-.2; z=spr(t,x,.45)
        if z>0: k.lay(W/2,1190,z,-.06); k.rr(-330,-72,660,144,40,'#FF5A4A'); txt(k,0,2,'PERANGKAP!',104,WH,'D9'); k.end()
    elif t<y0-.05:
        emit(k,g); R=[('tel','Telefon'),('kotak','Kasut'),('silang','Baju'),('mangkuk','Set dapur')]; fold=e3(t,D.w('Campur')-.2,.7); tot=sum(v*io(t,a+.35,.4) for v,a in zip(V,A))
        for i,((ic,n),a) in enumerate(zip(R,A)):
            s=spr(t,a-.05,.6)
            if s>0: ic='kotak' if ic=='silang' else ic; c_beam(k,g,t-a-.1,-40,700+i*200,W+40,690+i*200,.5); warp(k,c_row(ic,n,'sebulan',f'RM{V[i]}',0,t*1.5),W/2+(1-s)*700,(672+i*188)*(1-fold)+(1040-i*26)*fold,1.0-.05*fold*(3-i)*.5,-.30,.16-.03*i,-.03,a=cl((t-a+.05)/.12),mb=-60*(1-cl((t-a)/.25)))
        emit(k,g,grain=0); big=1+.25*fold; txt(k,W/2,362+98*fold,f'RM {tot:,.0f}',230*big if tot<100 else 210*big,'#D8FFB8','D7',c2='#4FA52B') if tot>=1 else 0; txt(k,W/2,516+134*fold,'setiap bulan',60,'#C9DCC2','D5',a=io(t,A[0]+.4,.4))
    elif t<o-.05:
        u=t-y0; v=145+1595*io(t,D.w('seribu')-.1,1.4); c_num(k,g,u,v,720,330,red=red,sub='setahun',z0=1+.04*math.sin(t*2)); x=.2; z=spr(u,x,.5); k.lay(W/2,1130,z); k.rr(-300,-62,600,124,62,'#1A0B0A'); k.rr(-300,-62,600,124,62); k.st('#FF6A52',4); txt(k,0,2,'RM145 × 12 bulan',66,WH,'D7'); k.end()
    elif t<j-.05:
        u=t-o+.05; emit(k,g); x=D.w('bukan')
        for i,(n,v,c1,at) in enumerate((('harga bulanan','RM 145',LI,o),('jumlah penuh','RM 1,740','#FF6A52',x))):
            def f(q,n=n,v=v,c1=c1,i=i): q.rr(4,4,892,372,64,'#0C130C',.96); q.rr(4,4,892,372,64); q.st(c1,4,.8); q.glow(700,90,360,c1,.28); txt(q,64,96,n,54,'#C9DCC2','D5','lm'); txt(q,64,230,v,160,WH,'D8','lm',c2=c1); icon(q,'betul' if i==0 else 'silang',790,110,96,c1,13)
            s=spr(t,at-.05,.6); 
            if s>0: warp(k,pcache(('hb',i),900,380,f),W/2,560+i*430,(.6+.4*s)*(1 if i==0 else 1),.12,(-.16 if i==0 else .16)+.05*math.sin(t+i),0,a=cl((t-at+.05)/.15)*(1 if i==0 else .55+.45*(math.sin(t*9)>0)))
    else:
        u=t-j+.05; emit(k,g); x=D.w('bayar',1) if len([1 for z in D.W if z['w'].lower().startswith('bayar')])>1 else j; kl=D.w('Kalau'); pr=1-.06*math.exp(-((u-.9)/.07)**2)
        if t<kl-.05:
            def f(q): q.rr(4,4,892,292,146,LI); q.rr(4,4,892,292,146); q.st(WH,5,.6); txt(q,450,150,'Bayar kemudian',112,'#0B110B','D8')
            warp(k,pnl(900,300,f),W/2,760,(.6+.4*spr(u,0,.6))*pr,.16,.12*math.sin(t*1.4)); m=e3(u,.3,.6); hx,hy=730+(1-m)*400,860+(1-m)*500; curs(k,hx,hy,1.8); (k.lay(W/2,1100,spr(t,D.w('tanya')-.1,.5)),txt(k,0,0,'TANYA DULU',120,'#FFD60A','D9'),k.end()) if t>D.w('tanya')-.1 else 0
        else: headl(k,['BAYAR PENUH','HARI INI,','AKU BELI TAK?'],720,'kad',150,(2,),t-kl)
def cv15(k,g): c_bg(k,g,1,col='#E0402F'); emit(k,g); headl(k,['RM40 SEBULAN','= PERANGKAP!'],520,'kad',170,(1,)); warp(k,c_row('tel','Telefon','sebulan','RM40',0,1),W/2,980,1.02,-.30,.18,-.05); warp(k,c_row('kotak','Kasut','sebulan','RM30',0,2),W/2,1210,1.02,-.30,.14,-.05); warp(k,c_row('mangkuk','Set dapur','sebulan','RM50',0,3),W/2,1440,1.02,-.30,.10,-.05)
def tyv(D,x,d,n): return [(x+d*i/n,'tick',1+.12*((i*7)%5)) for i in range(n)]
V1=dict(
 my11=dict(st='kaca',cv=cv11,fn=my11,bg=bg11,q=['BAWA SIAPA','KE SINI?'],mu='shafin_sad_piano',sfx=lambda D:[(0,'swell',1.8,98),(D.w('Ini')-.05,'shim'),(D.w('lampu')+.1,'click'),(D.w('lampu')+.13,'err'),(D.w('kelip'),'shim',1.1),(D.B[3],'shim'),(D.w('berembang')-.2,'drop'),(D.w('Yang'),'drop',.9),(D.w('pikat')-.2,'drop',1.1),(D.w('waktu')-.1,'drop'),(D.w('bulan')-.1,'drop',1.06),(D.w('Naik')-.1,'drop',1.12),(D.w('tutup')-.1,'drop',1.18),(D.w('Awak'),'shim',1.1)]),
 my12=dict(st='putih',cv=cv12,fn=my12,q=['HARI INI, MAK','DAH MAKAN?'],sfx=lambda D:[(.05,'pop'),(D.w('saya')-.02,'pop',.8),(D.w('Kita')-.35,'err'),(D.w('dah'),'pop',.7),(D.w('dah',1),'pop',.9),(D.w('dah',2),'pop',1.),(D.w('dah',3),'pop',1.1),(D.w('Nampak'),'pop',.8),(D.w('awak',1)-.5,'whoosh',.6),(D.w('awak',1)-.1,'ding'),(D.w('Dalam'),'pop',.7),(D.w('pinggan')-.3,'shim'),(D.w('Jadi'),'pop'),(D.w('Tanya')+.35,'pop',.8)]),
 my13=dict(st='neon',cv=cv13,fn=my13,q=['DAH PERNAH','KENA CALL INI?'],sfx=lambda D:[(0,'whoosh'),(.2,'swell',1.2,220),(D.w('letak'),'click'),(D.w('letak')+.02,'imp',.4),(D.w('Satu'),'imp',.5),(D.w('Dua'),'imp',.5),(D.w('Tiga'),'imp',.6),(D.w('Ingat'),'whoosh'),(D.w('pernah')-.12,'imp',.7),(D.w('pindahkan',1)-.1,'err'),(D.w('takut')-.1,'pop',.7),(D.w('tergesa')-.1,'pop',.7),(D.w('letak',1)-.1,'ding'),(D.w('bincang')-.1,'ding',1.1),(D.w('sembilan'),'imp',.6),(D.w('sembilan',1),'imp',.6),(D.w('tujuh'),'imp',.7),(D.w('Hantar'),'shim')]),
 my14=dict(st='chat',cv=cv14,fn=my14,q=['SUAMI AWAK','BALAS APA?'],sfx=lambda D:tyv(D,.3,2.2,26)+[(D.w('Suami'),'drop',.8),(D.w('K'),'pop',.7),(D.w('K')+.12,'err'),(D.w('Bagi'),'pop'),(D.w('Bagi',1),'pop',.8),(D.w('Dua'),'whoosh'),(D.w('selalunya')-.1,'err'),(D.w('Cuba'),'whoosh'),(D.w('Cuba')+1.6,'pop'),(D.w('Ambil'),'drop')]),
 my15=dict(st='kad',cv=cv15,fn=my15,q=['BERAPA ANSURAN','AWAK SEKARANG?'],sfx=lambda D:tyv(D,.05,.6,14)+[(0,'whoosh'),(.7,'ding'),(D.w('perangkap')-.2,'imp',.6),(D.w('perangkap')-.18,'err')]+[(D.w(x)-.05,'whoosh',.35) for x in('Telefon','Kasut','Baju','Set')]+[(D.w(x)+.4,'ding',p) for x,p in(('Telefon',1),('Kasut',1.06),('Baju',1.12),('Set',1.18))]+[(D.w('Campur')-.2,'whoosh'),(D.w('Dalam'),'imp',.5)]+tyv(D,D.w('seribu')-.1,1.4,26)+[(D.w('seribu')+1.3,'imp',.6),(D.w('Otak'),'pop'),(D.w('bukan'),'err'),(D.w('Jadi'),'whoosh'),(D.w('Jadi')+.85,'click'),(D.w('Kalau'),'imp',.5)]),
)
