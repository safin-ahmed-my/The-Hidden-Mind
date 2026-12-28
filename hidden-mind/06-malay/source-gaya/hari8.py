# Tue 29 Dec: my38 she wants to be heard (spheres), my39 the quiet husband (line art), my40 "it's nothing" (chat), my41 fake child (neon), my42 one plate (white), my43 two phones (cards)
from hari7 import *
import hari6 as h6
from hari6 import umb,rain,ground,rays,ring_,pen,girl
HB,HB2,WB,WB2='#2E8BFF','#9CD8FF','#FF7A9C','#FFD0A8'
def fd(t,a,d=.25): return cl((t-a)/d)
# ---------- spheres: she wants to be heard ----------
def my38(k,g,t,D):
    P=[0,X_(D,'Suami',1)-.05,X_(D,'Isteri',1)-.05,X_(D,'Sebab')-.05,X_(D,'Suami',3)-.05,X_(D,'Jadi')-.05]; b,u=now(P,t); a=D.amp(t); sad=io(t,P[2],.5)*(1-io(t,P[3],.6)); o_bg(k,g,t,mix('#2E6BFF','#1E2A6A',sad),mix('#C93A7A','#3A2050',sad),.5+.3*a); w1,w2=mix(WB,'#6A7090',sad),mix(WB2,'#A8AEC4',sad)
    if b==0:
        c=X_(D,'Isteri')-.1; m=io(t,c,.6); orb(k,g,-120+390*e3(t,-.3,1.),820,170,t,.10,HB,HB2,1,1,700,.5); orb(k,g,790,820,L2(150,215,m),t+3,.1+.55*a*m,WB,WB2,1,1,900,.6); emit(k,g); txt(k,270,1045,'suami',56,HB2,'D7',a=fd(t,.6)*(t<D.w('harga')-.2)); txt(k,790,1090,'isteri',56,WB2,'D7',a=fd(t,.6)*(t<D.w('harga')-.2)); pilo(k,W/2,400,'suami baru balik',spr(t,.15,.45)*(t<c),HB2,1,66)
        for i,(w_,l) in enumerate((('anak','pasal anak'),('jiran','pasal jiran'),('harga','harga ikan naik!'))):
            q=t-D.w(w_)+.15
            if q>0: v=e3(q,0,1.3); pilo(k,L2(790,(330,650,430)[i],v),L2(820,(400,510,1180)[i],v),l,spr(q,0,.45),WB,1,66)
    elif b==1:
        j=X_(D,'Kalau')-.08; hf=D.w('separuh')-.1; orb(k,g,300,870,L2(180,225,io(t,j,.5)),t,.1+.5*a*(t>j),HB,HB2,1,1,900,.6); orb(k,g,800,870,190,t+3,.10,WB,WB2,1,1,800,.5); emit(k,g)
        if t<j: s=spr(t,hf,.45); k.lay(W/2,440,s); k.rr(-330,-34,660,68,34,WH,.14); k.rr(-330,-34,330,68,34,HB2) if s>0 else 0; k.end(); txt(k,W/2,540,'dengar 50%',72,WH,'D8',a=fd(t,hf+.1))
        else: headl(k,['"BUAT MACAM','INI LAH"'],410,'orb',150,(1,),t-j)
    elif b==2:
        h=X_(D,'Suami',2)-.05; j=D.w('jawapan')-.35; q=D.w('kenapa')-.05; z=io(t,P[2],.5); orb(k,g,300,880,200,t,.1+.35*a*(t>h),HB,HB2,1-.4*io(t,h,.4),1,800,.55); orb(k,g,L2(800,850,z),880+40*z,L2(190,135,z),t+3,.03,w1,w2,1,1,700,.25); emit(k,g)
        if t<h: txt(k,W/2,430,'. . .',190,'#C9CFEA','D9',a=fd(t,P[2]+.1))
        elif t<q: pilo(k,W/2-60,470,'"Saya dah bagi jawapan"',spr(t,j-.6 if j-.6>h else h+.1,.45),HB2,1,66)
        else: headl(k,['KENAPA DIA','MERAJUK?'],410,'orb',150,(1,),t-q)
    elif b==3:
        s=D.w('simpan')-.25; e=D.w('seorang')-.3; m=io(t,e,.9); orb(k,g,L2(W/2,760,m),860,L2(250,200,m),t+3,.1+.3*a,WB,WB2,1,1,1000,.6); 
        if m>0: orb(k,g,L2(-150,280,m),860,200,t,.12,HB,HB2,1,1,800,.55); g.line([(L2(760,440,m),860),(620,860)],'#FFD9A0',30,.5*m)
        emit(k,g)
        if t<s: headl(k,['BUKAN','CARI JAWAPAN'],395,'orb',135,(1,),t-D.w('bukan')+.1) if t>D.w('bukan')-.1 else 0
        for i,l in enumerate(('pagi','tengah hari','petang')):
            q=t-s-i*.32
            if q>0: v=e3(q,0,.7); xc=L2(W/2,760,m); pilo(k,L2((160,900,W/2)[i],xc+(-70,70,0)[i]*(1-m*.4),v),L2((470,470,1210)[i],860+(-80,0,80)[i],v),'cerita '+l,spr(q,0,.4)*L2(1,.72,v)*(1-.35*m),'#FFD9A0',1,58)
        headl(k,['UNTUK','SEORANG SAJA'],395,'orb',130,(1,),t-e) if t>e else 0
    elif b==4:
        s=D.w('selesaikan')-.15; y=D.w('tanda')-.15; orb(k,g,W/2,880,245*(1+.08*spr(t,y,.5)),t,.1+.45*a,HB,HB2,1,1,1000,.7); emit(k,g)
        if t<s: headl(k,['BUKAN','TAK SAYANG'],400,'orb',150,(1,),t-P[4]-.3) if t>P[4]+.3 else 0
        else: pilo(k,W/2,410,'selesaikan masalah',spr(t,s,.45),HB2,1,76); txt(k,W/2,520,'=',100,WH,'D8',a=fd(t,y)); z=spr(t,y,.5)*(1+.06*math.sin(t*6)); (k.lay(W/2,880,z),icon(k,'hati',0,0,250,'#FF5C7E'),k.end()) if z>0 else 0; txt(k,W/2,1190,'cara dia tunjuk sayang',66,'#FFD9A0','D7',a=fd(t,y+.15))
    else:
        q=X_(D,'Tanya')-.05; d1=D.w('dengar',1)-.2 if D.w('dengar',1)>q else q+1.; d2=D.w('tolong')-.2
        if t<q: v=io(t,D.w('letak')-.1,.9); orb(k,g,270,760,180,t,.1,HB,HB2,1,1,700,.5); orb(k,g,810,760,180,t+3,.1,WB,WB2,1,1,700,.5); emit(k,g); k.lay(W/2,L2(720,1140,v),1.25,L2(0,1.57,v)); k.rr(-90,-160,180,320,34,'#10121E'); k.rr(-90,-160,180,320,34); k.st(WH,5,.8); k.rr(-74,-136,148,272,18,mix('#4FD8FF','#1A1E30',v)); k.end()
        else:
            for i,(s,l1,l2,c_) in enumerate(((d1,'NAK SAYA','DENGAR?',WB),(d2,'NAK SAYA','TOLONG?',HB))): z=spr(t,s,.5); xx=290+i*500; orb(k,g,xx,960,175*max(.35,z),t+i*3,.1+.4*a*(z>0),*((WB,WB2) if i==0 else (HB,HB2)),1,.35+.65*cl(z),800,.55); 
            emit(k,g); headl(k,['TANYA DIA:'],420,'orb',140,(),t-q)
            for i,(s,l1,l2,c_) in enumerate(((d1,'NAK SAYA','DENGAR?',WB),(d2,'NAK SAYA','TOLONG?',HB))): z=spr(t,s,.5); xx=290+i*500; (k.lay(xx,670,z),txt(k,0,-44,l1,60,WH,'D7'),txt(k,0,40,l2,98,'#FFD9A0','D9'),k.end()) if z>0 else 0
def cv38(k,g): o_bg(k,g,1,'#2E6BFF','#C93A7A'); orb(k,g,270,1180,190,1,.1,HB,HB2,1,1,800,.55); orb(k,g,800,1180,225,4,.7,WB,WB2,1,1,900,.6); emit(k,g); headl(k,['KENAPA ISTERI','CERITA PANJANG','BILA SUAMI BALIK?'],560,'orb',160,(1,))
# ---------- line art: the quiet husband ----------
def lelaki(k,x,y,s=1.,la=(-60,112),ra=(60,112),ll=(-24,0),rl=(24,0),face=1,mood=0,u=1,look=0,a=1,rot=0,tear=0):
    """man in shirt and trousers; feet at (x,y)"""
    k.lay(x,y,s,rot); kw=dict(w=7,a=a); hd=-366
    for sg,(fx,fy) in ((-1,ll),(1,rl)): pen(k,[(sg*22,-160),((sg*22+fx)/2+5*face,-80),(fx,fy)],u,s=400+sg,**kw); pen(k,[(fx,fy),(fx+face*28,fy+1)],u,s=403+sg,**kw)
    pen(k,[(-46,-296),(-42,-150),(42,-150),(46,-296),(-46,-296)],u,s=406,sm=0,fill='#0B0D12',**kw); pen(k,[(-16,-296),(0,-272),(16,-296)],u,s=407,sm=0,w=5,a=a); pen(k,[(0,-272),(0,-156)],u,s=408,w=4,a=a*.5)
    for sg,(hx,hy) in ((-1,la),(1,ra)): pen(k,[(sg*44,-284),(sg*44+hx*.5+sg*24,-284+hy*.55),(sg*44+hx,-284+hy)],u,s=409+sg,**kw)
    k.circ(0,hd,58,'#050608',a); ring_(k,0,hd,58,u=u,s=412,**kw); pen(k,[(-58,hd-6),(-60,hd-44),(-34,hd-70),(4,hd-74),(40,hd-64),(60,hd-38),(58,hd-6),(44,hd-30),(8,hd-40),(-30,hd-32),(-58,hd-6)],u,s=413,fill='#2A2F3A',w=6,a=a)
    if u>.8:
        o=face*11+look; bl=(h6.TT[0]%2.9)<.13
        for sg in (-1,1): pen(k,[(o+sg*19-9,hd+8),(o+sg*19,hd+(16 if mood!=2 else 0)),(o+sg*19+9,hd+8)],1,s=414,w=5,j=.4,a=a) if mood in(2,-2) or bl else k.circ(o+sg*19,hd+8,6.5,WH,a)
        c={0:0,1:8,2:12,-1:-8,-2:-9}[mood]; pen(k,[(o-14,hd+32),(o,hd+32+c),(o+14,hd+32)],1,s=415,w=5,j=.4,a=a)
        for i in range(2):
            if tear>0: p=(h6.TT[0]*.7+i*.5)%1; k.circ(o+(-19 if i else 19),hd+18+58*p,6,'#BFD8FF',tear*(1-p))
    k.end()
def cawan(k,x,y,z,t): k.lay(x,y,z); pen(k,[(-46,-70),(-38,0),(38,0),(46,-70),(-46,-70)],1,w=7,s=420,sm=0,col=GO,fill='#1A1406'); pen(k,[(44,-56),(76,-52),(70,-18),(40,-16)],1,w=6,s=421,col=GO); [pen(k,[(-20+i*20,-86),(-28+i*20+8*math.sin(t*3+i),-112),(-14+i*20,-136),(-22+i*20+8*math.sin(t*3+i),-162)],1,w=4,s=422+i,a=.7) for i in range(3)]; k.end()
def duduk(k,y): k.c.rectangle(0,y,W,1310-y); k.f('#050608')
def my39(k,g,t,D):
    h6.TT[0]=t; P=[0,X_(D,'Tapi')-.05,X_(D,'Isteri')-.05,X_(D,'Bukan')-.05,X_(D,'Esoknya')-.05,X_(D,'Kali')-.05]; b,u=now(P,t); gbgk(k,g,t); en=lambda d=.55,a=0:e3(u,a,d); mj=1010
    if b==0:
        s=X_(D,'saya')-.1; mk=D.w('makan')-.1; hy=70+20*math.sin(t*7)*(mk<t<s-.2); g.glow(W/2,700,460,GO,.22); lelaki(k,W/2,1230,1.55,la=(-40,96),ra=(20,hy),mood=1 if t>s else 0); duduk(k,mj+4); meja(k,mj); pinggan(k,W/2+40,mj-22,1.1); kata(k,780 if 0 else 770,470,'Saya okey.',spr(t,s,.4),84)
    elif b==1:
        q=[D.w('Sewa')-.15,D.w('kereta')-.15,D.w('yuran')-.15]; n=en(.6)
        pen(k,[(700,300),(930,300),(930,560),(700,560),(700,300)],n,w=7,s=430,sm=0); pen(k,[(815,300),(815,560)],n,w=5,s=431); pen(k,[(870,350),(840,380),(850,430),(890,440),(858,410),(870,350)],n,w=6,s=432,col=GO,fill='#1A1406'); g.glow(865,400,240,GO,.35)
        pen(k,[(90,1210),(90,960),(150,960),(150,1090),(990,1090),(990,1210),(90,1210)],n,w=8,s=433,sm=0); pen(k,[(160,1088),(170,1010),(330,1000),(350,1088)],n,w=7,s=434); k.lay(300,1000,1.05,-1.25); k.circ(0,0,58,'#050608'); ring_(k,0,0,58,s=435); pen(k,[(-58,-6),(-60,-44),(-34,-70),(4,-74),(40,-64),(60,-38),(58,-6),(44,-30),(8,-40),(-30,-32),(-58,-6)],1,s=436,fill='#2A2F3A',w=6); [k.circ(12+sg*19,8,7,WH) if (t%2.6)>.14 else pen(k,[(12+sg*19-9,8),(12+sg*19+9,8)],1,w=5,s=437) for sg in (-1,1)]; pen(k,[(-2,34),(12,28),(26,34)],1,w=5,s=438,j=.4); k.end(); pen(k,[(380,1090),(400,1010),(560,975),(760,985),(960,1020),(985,1090)],n,w=8,s=439,fill='#0B0D12')
        for i,(a,l) in enumerate(zip(q,('SEWA','KERETA','YURAN ANAK'))):
            z=spr(t,a,.45); w_=(270,320,440)[i]
            if z>0: k.lay((250,470,410)[i]+0,(860,690,520)[i]+8*math.sin(t*2+i)-40,z,(-.05,.04,-.03)[i]); pen(k,[(-w_/2,-50),(w_/2,-50),(w_/2,50),(-w_/2,50),(-w_/2,-50)],1,w=7,s=440+i,sm=0,col=GO,fill='#1A1406'); txt(k,0,2,l,60,WH,'D8'); k.end()
    elif b==2:
        q=X_(D,'Dia',1)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Dia'])>1 else P[2]+2; q=X_(D,'Dia',2)-.05 if q<P[2] else q; ground(k,1290); lelaki(k,760,1290,1.4,la=(-10,60),ra=(20,100),face=1,mood=-1,look=8); girl(k,290,1290,1.25,la=(-60,112),ra=(30,30),face=1,mood=0,look=6,pig=0); s=spr(t,q,.5); [k.circ(330+i*18,800-i*42,9+i*4,WH,.8) for i in range(3)] if s>.4 else 0; k.lay(430,520,s); pen(k,[(300*math.cos(i*.3927)*(1+.05*(i%2)),130*math.sin(i*.3927)*(1+.07*(i%2))) for i in range(17)],1,w=7,s=450,fill='#0B0D12'); txt(k,0,-32,'Dia marah',70,WH,'D7'); txt(k,0,44,'saya ke?',70,GO,'D8'); k.end(); headl(k,[],0,'garis') if 0 else 0
        if t<q: k.lay(870,600,spr(u,.5,.45)); [k.circ((i-1)*44,0,11+3*math.sin(t*5-i),WH,.8) for i in range(3)]; k.end()
    elif b==3:
        q=D.w('takut')-.2; h=D.w('satu')-.15; m=io(t,q,.7); n=en(.7); ground(k,1290); umb(k,L2(260,540,m),L2(1290,1130,m),L2(1.0,1.95,m),1); pen(k,[(330,1288),(330,1010),(540,880),(750,1010),(750,1288)],n,w=8,s=460,sm=0,fill='#0B0903'); pen(k,[(290,1032),(540,872),(790,1032)],n,w=8,s=461,sm=0,col=GO); g.glow(540,1130,300,GO,.35)
        for i,(xx,yy) in enumerate(((430,1150),(540,1120),(650,1150))): z=spr(t,h+i*.14,.4); (ring_(k,xx,yy,42,s=462+i,w=6),[k.circ(xx+sg*13,yy-2,5,WH) for sg in(-1,1)],pen(k,[(xx-10,yy+20),(xx,yy+(12 if t>D.w('risau')-.1 else 26)),(xx+10,yy+20)],1,w=4,s=466,j=.3)) if z>.3 else 0
        lelaki(k,150,1290,1.12,la=(-40,100),ra=(70,-10),face=1,mood=-1,look=6); rain(k,t,60,1020,300,1280,46,.9*m,skip=lambda x,y:190<x<890 and y>560)
        headl(k,['BUKAN MARAH.'],330,'garis',120,(),u) if t<q else headl(k,['DIA TAKUT'],330,'garis',140,(0,),t-q)
    elif b==4:
        c=D.w('kopi')-.4; q=D.w('kita')-.1; m=io(t,c-.3,1.); g.glow(L2(420,560,m),mj-90,360,GO,.55); lelaki(k,760,1230,1.4,la=(-44,96),ra=(20,96),face=-1,mood=-1 if t<q else 0,look=-6); girl(k,270,1230,1.42,la=(-56,100),ra=(L2(60,130,m*(1-io(t,c+1.0,.5))),64),face=1,mood=1,look=6,pig=0); duduk(k,mj+4); meja(k,mj); cawan(k,L2(400,590,m),mj-4,1.35,t); kata(k,430,480,'Kita hadap sama-sama.',spr(t,q,.4),76)
    else:
        q=X_(D,'Orang')-.05; s=D.w('duduk')-.35; m=io(t,q,.8); g.glow(W/2,640,620,GO,.30+.12*m); rays(k,W/2,800,400,520,m,24,t=t,a=.45); lelaki(k,L2(640,632,m),1230,1.5,la=(-60,90),ra=(24,96),face=-1,mood=-2 if t<s else 1,tear=1-io(t,s,.6),rot=-.06*m); girl(k,L2(320,388,m),1230,1.5,la=(-50,100),ra=(80,40),face=1,mood=1,look=6,pig=0,rot=.05*m); duduk(k,mj+4); meja(k,mj); cawan(k,W/2+230,mj-4,1.0,t); z=spr(t,s,.5); hatig(k,W/2,385,.72*z*(1+.05*math.sin(t*5))) if z>0 else 0
def my39g(k,g,t,D): my39(k,g,t,D); emit(k,g)
def cv39(k,g): h6.TT[0]=1; gbgk(k,g,1.); g.glow(W/2,1000,460,GO,.45); lelaki(k,W/2,1500,1.6,la=(-44,96),ra=(20,96),mood=-1); k.c.rectangle(0,1290,W,H-1290); k.f('#050608'); meja(k,1270); cawan(k,W/2+250,1266,1.1,1); emit(k,g); headl(k,['KENAPA SUAMI','DIAM BILA ADA','MASALAH?'],520,'garis',165,(1,))
# ---------- chat: "it's nothing" ----------
def almari(k,x,y,z,op):
    k.lay(x,y,z); shade(k,-330,250,660,90,40,40,.4); k.rr(-320,-330,640,640,26,'#8A5634'); k.rr(-296,-306,592,592,14,'#2E1A10'); [k.rr(-250+i*92,-280,66,300+30*(i%2),14,('#FF7FA2','#39B8F0','#FFD23F','#55D187','#B47CFF','#F4F6FB')[i]) for i in range(6)]
    for sg in (-1,1): w=296*max(.06,abs(math.cos(op*1.3))); x0=-296 if sg<0 else 296-w; k.rr(x0,-306,w,592,12,'#C98B57'); k.rr(x0+w*.12,-270,w*.76,520,10,'#DDA06A'); k.circ(x0+(w*.88 if sg<0 else w*.12),0,13,'#5E3A1E')
    k.end()
def my40(k,g,t,D):
    P=[0,X_(D,'Suami',1)-.05,X_(D,'Silap')-.05,X_(D,'Sebenarnya')-.05,X_(D,'Isteri',1)-.05,X_(D,'Dan')-.05]; b,u=now(P,t); an=io(t,P[2],.4)*(1-io(t,P[4],.6)); h_bg(k,g,t,an); emit(k,g); TA='Tak ada apa-apa'
    if b==0: a=.25; j=D.w('tak')-.1; h_head(k,t,'hana','Isteri Tersayang','dalam talian',u+.3,typing=a+.6<t<j); h_msg(k,g,0,560,'aiman','Awak kenapa?',t-a,1,100,.4,'worry',mw=660,tick=2 if t>j else 0,fc=(-1,0)); h_msg(k,g,0,880,'hana',TA,t-j,-1,100,.4,'calm' if t<j+.8 else 'sad',mw=660)
    elif b==1:
        o=X_(D,'Okey')-.08; q=D.w('bola')-.35
        if t<o: ava(k,'aiman',W/2,820,250*spr(u,0,.5),'happy',WH,CA[1]); headl(k,['FUH, LEGA!'],430,'chat',160,(0,),u-.15)
        else: h_msg(k,g,0,350,'aiman','Okey! Saya tengok bola dulu',t-o,1,72,.6,'happy',mw=640,fc=(-1,0)); z=spr(t,q,.5); k.lay(W/2,945,z); k.rr(-380,-230,760,460,30,'#0B0F1E'); k.rr(-356,-206,712,412,16,'#1F8A4A'); [k.rr(-356+i*142,-206,71,412,2,'#26A058') for i in range(5)]; k.line([(0,-206),(0,206)],WH,5,.7); k.c.new_path(); k.c.arc(0,0,74,0,7); k.st(WH,5,.7); bx,by=240*math.sin(t*2.1),110*math.sin(t*3.3); k.circ(bx,by,24,WH); k.circ(bx+3,by-2,9,'#14161F'); k.rr(-90,230,180,34,10,'#2A3358'); k.end(); ava(k,'hana',880,1210,120*spr(t,q+.35,.45),'sad',WH,CB[1],(-1,-.5))
    elif b==2:
        j=X_(D,'Tiga')-.05; c=D.w('ditutup')-.1; hit=c+.28
        if t<j: stamp(k,W/2,760,'SILAP BESAR!',u,128)
        elif t<c-.5: headl(k,['3 JAM','KEMUDIAN...'],760,'chat',190,(0,),t-j)
        else: op=1-e3(t,c,.28); sh=22*math.exp(-max(0,t-hit)*7)*math.sin(t*80)*(t>hit); almari(k,W/2+sh,880,1.2,op); stamp(k,W/2,440,'PAM!!',t-hit,210,'#FF3355') if t>hit else 0; ava(k,'aiman',900,1230,110*spr(t,hit+.2,.4),'shock',WH,CA[1],(-1,-1))
    elif b==3:
        m=D.w('maksudnya')+.15; q=X_(D,'Tapi')-.1; txt(k,W/2,400,'KAMUS ISTERI',84,'#FFD60A','D9',a=fd(t,P[3])); h_flip(k,g,t,TA,'Ada sesuatu!',740,m,sz=104); z=spr(t,q+.3,.5); (k.lay(W/2,1150,z),k.rr(-450,-80,900,160,60,'#FFD60A'),txt(k,0,3,'Tanya sekali lagi',88,'#0B0B14','D9'),k.end()) if z>0 else 0; ava(k,'hana',W/2,0,1,'sad') if 0 else 0
    elif b==4:
        a1=X_(D,'Saya')-.08; a2=X_(D,'Saya',1)-.08; s=X_(D,'Suami',len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Suami'])-1)-.05
        if t<s: headl(k,['CAKAP TERUS'],390,'chat',140,(0,),u-.1); h_msg(k,g,0,560,'hana','Saya penat',t-a1,-1,116,.25,'tired',mw=660); h_msg(k,g,0,860,'hana','Saya terasa',t-a2,-1,116,.25,'sad',mw=660)
        else: v=t-s; ava(k,'aiman',W/2,900,230*spr(v,0,.5),'worry',WH,CA[1],(.4*math.sin(t*3),-.6)); [txt(k,W/2+(i-1)*250,560-24*math.sin(t*3+i*1.4),'?',(150,200,150)[i],'#FFD60A','D9',a=fd(v,.1+i*.15)) for i in range(3)]; pilo(k,W/2,1240,'bukan boleh baca fikiran',spr(t,D.w('baca')-.3,.45),'#FFD60A',1,72) if t>D.w('baca')-.3 else 0
    else:
        a=P[5]+.15; q=X_(D,'Selalunya')-.1; r=D.w('jawapan')-.2; h_head(k,t,'hana','Isteri Tersayang','dalam talian',9,typing=q+.3<t<r); h_msg(k,g,0,470,'aiman','Awak kenapa?',t-a,1,72,.25,'calm',mw=600,fc=(-1,0)); h_msg(k,g,0,660,'hana',TA,t-a-.6,-1,72,.2,'calm',mw=600); h_msg(k,g,0,840,'aiman','Betul ni? Saya dengar.',t-q,1,68,.4,'happy',mw=720,fc=(-1,0)); h_msg(k,g,0,1030,'hana','Sebenarnya, saya penat...',t-r,-1,72,.5,'happy',mw=560,cols=('#FFB52E','#E0702A'))
def cv40(k,g): h_bg(k,g,1,.6); emit(k,g); headl(k,['BILA ISTERI','KATA...'],430,'chat',170); h_msg(k,g,0,720,'hana','Tak ada apa-apa',9,-1,132,0,'calm',mw=720); ava(k,'aiman',800,1300,190,'shock',WH,CA[1],(-1,-1)); headl(k,['BAHAYA!'],1240,'chat',130,(0,)) if 0 else stamp(k,340,1290,'BAHAYA!',9,110)
# ---------- neon: the fake child ----------
def mesej(k,g,y,u,tx,t,name='+60 1X-XXX XXXX',col=CY1,sz=76,h=300):
    s=spr(u,0,.5)
    if s<=0: return
    k.lay(W/2,y+h/2,s); k.c.translate(-W/2,-y-h/2); glass(k,80,y,920,h,56,'#0D0D17',.95,.3,col); k.circ(176,y+92,52,'#2A2F45'); k.circ(176,y+78,18,'#8C90A8'); k.ell(176,y+122,30,20,'#8C90A8'); txt(k,256,y+72,name,46,'#A9AEC4','D6','lm'); txt(k,256,y+118,'nombor tidak dikenali',34,'#FF8FA6','D5','lm'); n=int(len(tx)*cl((u-.15)/.7)); txt(k,130,y+h-74,tx[:n],sz,WH,'D7','lm'); k.end()
def my41(k,g,t,D):
    P=[0,X_(D,'Mesej')-.05,X_(D,'Lepas')-.05,X_(D,'Jangan')-.05,X_(D,'Telefon',1)-.05,X_(D,'Dah')-.05]; b,u=now(P,t); red=io(t,P[2]+1.2,.7)*(1-io(t,P[4],.5)); n_bg(k,g,t,mix(mix('#5B22F0','#D0143C',red*.9),'#127A4A',io(t,P[4],.6)*.8),mix('#CDB6FF','#FFB0A0',red))
    if b==0:
        x=X_(D,'Telefon')-.1; emit(k,g); txt(k,W/2,380,'MESEJ BARU',90,WH,'D9',a=fd(t,.05)); mesej(k,g,520,t+.35,'Mak, ini nombor baru saya',t,sz=68); mesej(k,g,870,t-x,'Telefon lama saya dah rosak',t,sz=62)
    elif b==1:
        q=D.w('Siap' if 0 else 'panggil')-.35; emit(k,g); ava(k,'mak',W/2,800,230*spr(u,0,.5),'happy' if t<q else 'worry',WH,CB[1],(0,1)); pilo(k,W/2,430,'"Eh, ini anak saya!"',spr(u,.35,.45),CY1,1,76); tagh(k,W/2,1190,spr(t,q,.45),'DIA PANGGIL "MAK"','#5B22F0',88,-.03) if t>q else 0
    elif b==2:
        m=X_(D,'Mak',1)-.1; r=D.w('lapan')-.15; kc=X_(D,'Kecemasan')-.1; emit(k,g); headl(k,['LEPAS ITU...'],430,'neon',120,(),u) if t<m else mesej(k,g,360,t-m,'Mak, tolong pindahkan dulu',t,sz=66,col='#FF3355'); z=spr(t,r,.5); (k.lay(W/2,850,z*(1+.03*math.sin(t*12))),txt(k,0,0,'RM800',270,WH,'D9',c2='#FF5570'),k.end()) if z>0 else 0; tagh(k,W/2,1130,spr(t,kc,.4),'KECEMASAN!','#FF3355',120) if t>kc else 0
    elif b==3:
        q=X_(D,'Ini')-.05; mv=D.w('menyamar')-.1
        if t<q: emit(k,g); headl(k,['JANGAN','PINDAHKAN','LAGI!'],760,'neon',210,(2,),u)
        else:
            v=io(t,mv,.7); emit(k,g); headl(k,['TAKTIK PENIPU'],400,'neon',140,(0,),t-q); w_=abs(math.cos(v*math.pi)); k.lay(W/2,820,1); k.c.scale(max(.03,w_),1); ava(k,'zul' if v<.5 else 'zul',0,0,240,'happy',WH,CA[1]) if v<.5 else (k.circ(0,0,258,'#FF3355'),k.circ(0,0,240,'#1A0610'),k.c.save(),k.c.new_path(),k.c.arc(0,0,240,0,7),k.c.clip(),orang(k,0,70,1.45,'#3A0A18'),k.circ(-34,-30,13,'#FF3355'),k.circ(34,-30,13,'#FF3355'),k.c.restore()); k.end(); txt(k,W/2,1170,'"anak"' if v<.5 else 'BUKAN ANAK KITA',90,WH if v<.5 else '#FF8FA6','D9')
    elif b==4:
        a=P[4]+.05; q=D.w('soalan')-.3; n=X_(D,'Nama')-.08; emit(k,g); 
        if t<n: headl(k,['CARA SEMAK'],390,'neon',150,(0,),u); kad(k,540,t-a-.1,'tel','Telefon nombor LAMA','nombor yang anda simpan','#2ED573',250,sz=66); kad(k,840,t-q,'cari','Tanya soalan rahsia','keluarga saja yang tahu','#4FD8FF',250,sz=66)
        else: kucing(k,W/2,960,2.1*spr(t,n,.5)); headl(k,['"NAMA KUCING','KITA APA?"'],470,'neon',140,(1,),t-n)
    else:
        bk=D.w('bank')-.4; s=D.w('sembilan')-.1; c=X_(D,'Hantar')-.05; s2=D.w('sembilan',1)-.05; s3=D.w('tujuh')-.05
        if t<s: emit(k,g); headl(k,['DAH TERLANJUR','BAYAR?'],440,'neon',140,(1,),u); kad(k,700,t-bk,'tel','Telefon bank','minta sekat transaksi','#4FD8FF',250,sz=80)
        elif t<c: n_num(k,g,t-s,[('9',0),('9',s2-s),('7',s3-s)],760,430,'Pusat Respons Scam, 24 jam',s3-s+.2)
        else: emit(k,g); [ava(k,n,330+i*420,820,170*spr(t,c+.1+i*.12,.5),'happy',WH,(CB[1],CA[1])[i]) for i,n in enumerate(('mak','ayah'))]; headl(k,['HANTAR PADA','MAK & AYAH'],440,'neon',150,(1,),t-c); z=spr(t,c+.4,.5); (k.circ(W/2,1130,92*z,'#2ED573'),icon(k,'hantar',W/2+8,1130,116*z,WH)) if z>0 else 0
def cv41(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); headl(k,['"MAK, INI NOMBOR','BARU SAYA"'],440,'neon',150,()); k.circ(W/2,940,258,'#FF3355'); k.circ(W/2,940,240,'#1A0610'); k.c.save(); k.c.new_path(); k.c.arc(W/2,940,240,0,7); k.c.clip(); orang(k,W/2,1010,1.45,'#3A0A18'); k.circ(W/2-34,910,13,'#FF3355'); k.circ(W/2+34,910,13,'#FF3355'); k.c.restore(); stamp(k,W/2,1290,'SCAM!',9,170,'#FF3355')
# ---------- white: one plate ----------
PC=('#39B8F0','#FF7FA2','#FFB52E','#55D187','#B47CFF')
def pgn(k,x,y,z,c='#39B8F0',rot=0,dirt=1): k.lay(x,y,z,rot); k.ell(0,8,120,34,'#C9CEDD'); k.ell(0,0,120,34,WH); k.ell(0,0,100,26,mix(WH,c,.35)); k.ell(0,2,78,18,'#F6F8FC'); (k.ell(-22,2,26,7,'#C9803A'),k.ell(26,4,16,5,'#8A5A35')) if dirt else 0; k.end()
def kuali(k,x,y,z,rot=0): k.lay(x,y,z,rot); k.rr(130,-24,190,34,17,'#3A3F50'); c=k.c; c.new_path(); c.move_to(-150,-20); c.curve_to(-140,110,140,110,150,-20); c.close_path(); k.f('#2A2F3D'); k.ell(0,-20,150,34,'#4A5066'); k.ell(0,-18,128,25,'#1C202B'); k.end()
def sinki(k,x,y,z,n,u=9,pan=1,t=0,busa=0):
    k.lay(x,y,z*spr(u,0,.55)); shade(k,-430,40,860,270,40,44,.28,36,'#2A2440'); k.rr(-20+240,-430,36,330,18,'#AEB5CB'); k.rr(90,-430,166,36,18,'#AEB5CB'); k.rr(90,-430,34,80,14,'#AEB5CB')
    k.rr(-440,-60,880,64,24,'#E3E7F0'); k.rr(-390,-46,780,40,18,'#8E96AE')
    k.c.save(); k.c.rectangle(-500,-700,1000,664); k.c.clip(); kuali(k,-210,-50,1.0,-.5) if pan else 0
    for i in range(n): r=random.Random(i*7+3); pgn(k,-90+(i%3-1)*170+r.uniform(-16,16)+60,-40-(i//3)*44,1.12,PC[i%5],r.uniform(-.09,.09))
    k.c.restore(); k.c.save(); k.rr(-400,-30,800,300,60); k.c.clip(); k.grad(-400,-30,800,300,'#F4F6FB','#C3CADB'); k.c.restore(); k.rr(-397,-27,794,294,58); k.st(WH,6,.9)
    [k.circ(-330+i*66,-36-((t*40+i*37)%60)*(busa),26+i%3*8,WH,.9) for i in range(11)] if busa else 0
    k.end()
def bunga(k,x,y,z,t=0): k.lay(x,y,z,.05*math.sin(t*2)); [ (k.line([(0,170),((i-1)*70,-20)],'#3FAE5A',12),[k.circ((i-1)*70+34*math.cos(j*1.257),-40+34*math.sin(j*1.257),26,('#FF7FA2','#FF5A4A','#FFB52E')[i]) for j in range(5)],k.circ((i-1)*70,-40,18,'#FFE3A0')) for i in range(3)]; k.poly([(-70,60),(70,60),(26,190),(-26,190)],'#B47CFF'); k.end()
def my42(k,g,t,D):
    P=[0,X_(D,'Dia',1)-.05,X_(D,'Isteri')-.05,X_(D,'Isteri',1)-.05,X_(D,'Suami',1)-.05,X_(D,'Isteri',2)-.05]; b,u=now(P,t); C_=['#39B8F0','#FFB52E','#FF7FA2','#B47CFF','#2BB673','#FF7A3C']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        s=X_(D,'Dia')-.05; e=X_(D,'Pinggan')-.1; sinki(k,W/2,1060,.96,18 if t<s else 17,u+.3,1,t); 
        if t<s: face(k,'aiman',W/2,480,150,'worry',t-.35,'#9FD8E8',(0,1))
        else: v=t-s; k.lay(W/2,560,1); [k.circ(-190+i*76+12*math.sin(t*4+i),70+18*math.cos(t*3+i*2),30+i%3*9,WH,.95) for i in range(6)] if v<1.4 else 0; k.end(); pgn(k,W/2,530,2.1*spr(v,0,.5),'#39B8F0',.16*math.sin(t*9)*(v<1.4),v<.9); stamp(k,W/2,345,'1 SAHAJA',t-e,110,'#FF4B1F',-.04) if t>e else 0
    elif b==1: q=X_(D,'Sayang')-.08; face(k,'aiman',W/2,920,240,'happy',u,'#9FD8E8'); wbub(k,W/2,450,'Saya dah basuh pinggan!',t-q,112,mw=880) if t>q else stamp(k,W/2,450,'BANGGA!',t-D.w('bangga')+.1,140,'#2BB673',-.05); pgn(k,840,1190,1.1*spr(t,q+.3,.4),'#39B8F0',-.2,0)
    elif b==2:
        n=D.w('dua')-.1; q=X_(D,'Kuali')-.1; sinki(k,W/2,1060,.96,17,9,1 if t>q else 0,t); face(k,'hana',215,520,125,'shock' if t>n else 'calm',u,'#FFC2D4',(.6,1)); z=spr(t,n,.5); c=int(20*cl((t-n)/.6)); (k.lay(620,470,z),txt(k,0,0,f'{c}',290,'#FF4B1F','D9'),k.end(),txt(k,925,560,'lagi!',84,IK,'D9',a=fd(t,n+.4))) if t>n else 0; stamp(k,300,790,'+ KUALI',t-q,84,'#FF2B4A',-.1) if t>q else 0
    elif b==3:
        q=D.w('tarik')-.15; v=max(0,t-q); br=.5-.5*math.cos(min(1,v/1.9)*math.pi*2); [ (k.c.new_path(),k.c.arc(W/2,800,270+i*46+130*br,0,7),k.st('#B47CFF',7,.5-.14*i)) for i in range(3)] if t>q else 0; face(k,'hana',W/2,800,225*(1+.09*br),'calm' if t<q else 'tired',u,'#FFC2D4'); headl(k,['TAK MARAH...'],400,'putih',130,(),u) if t<q else wbub(k,W/2,1210,'Hhhhhhhh...',t-q,96,'#B47CFF','#7A4FD6')
    elif b==4:
        s=D.w('satu',1)-.2 if D.w('satu',1)>P[4] else P[4]+1.4; h=X_(D,'Habiskan')-.05; m=X_(D,'Itu')-.05
        if t<h: pgn(k,W/2,860,2.6*spr(u,0,.5),'#39B8F0',0,0); x=e3(t,s,.3); headl(k,['JANGAN','TOLONG SATU'],460,'putih',150,(1,),u); (k.line([(330,700),(330+420*x,700+320*x)],'#FF2B4A',34),k.line([(750,700),(750-420*cl(x*2-1),700+320*cl(x*2-1))],'#FF2B4A',34) if x>.5 else 0) if x>0 else 0
        elif t<m: n=int(17*(1-io(t,h+.2,max(.8,m-h-.7)))); sinki(k,W/2,1060,.96,n,9,1 if n>8 else 0,t,1); k.lay(W/2,470,1); txt(k,0,0,f'{n}' if n else 'KOSONG!',240 if n else 190,'#2BB673','D9'); k.end()
        else: v=t-m; bunga(k,290,820,1.35*spr(v,0,.5),t); pgn(k,790,830,1.75*spr(v,.35,.5),'#39B8F0',0,0); txt(k,W/2,820,'<',190,'#FF4B1F','D9',a=fd(v,.55)); [k.line([(790+150*math.cos(a_),770+110*math.sin(a_)),(790+(190+16*math.sin(t*6))*math.cos(a_),770+(145+12*math.sin(t*6))*math.sin(a_))],'#FFB52E',12) for a_ in (-2.4,-1.95,-1.5,-1.05,-.6)] if v>.7 else 0; headl(k,['LEBIH MANIS','DARIPADA BUNGA'],440,'putih',130,(1,),v-.1); txt(k,790,1010,'sinki kosong',56,IK,'D8',a=fd(v,.6))
    else:
        q=D.w('basuh',len([1 for z in D.W if re.sub(r'\W','',z['w']).lower()=='basuh'])-1)-.3; e=X_(D,'Esok')-.05
        if t<e: face(k,'hana',W/2,900,225,'calm' if t<q else 'worry',u,'#FFC2D4'); headl(k,['JANGAN BASUH','SEMULA!'],460,'putih',145,(1,),t-q) if t>q else headl(k,['ISTERI PULA...'],440,'putih',120,(),u); pgn(k,W/2,1180,1.7*spr(t,q,.4),'#39B8F0',0,0) if t>q else 0
        else: v=t-e; face(k,'aiman',300,830,185,'happy',v,'#9FD8E8',(1,0)); face(k,'hana',780,830,185,'happy',v-.08,'#FFC2D4',(-1,0)); z=spr(v,.25,.5)*(1+.06*math.sin(t*6)); (k.lay(W/2,1120,z),icon(k,'hati',0,0,190,'#FF5A6E'),k.end()) if z>0 else 0; headl(k,['ESOK DIA','TOLONG LAGI'],440,'putih',150,(1,),v)
def cv42(k,g): w_bg(k,1,'#39B8F0'); headl(k,['"SAYA DAH','BASUH PINGGAN!"'],430,'putih',155,(1,)); sinki(k,W/2,1200,1.02,18,9,1,1); face(k,'aiman',215,760,130,'happy',9,'#9FD8E8',(1,.4)); face(k,'hana',865,760,130,'tired',9,'#FFC2D4',(-1,.6))
# ---------- cards: one bed, two phones ----------
def tel_(k,x,y,z,rot,ic,l,c,on=1.):
    k.lay(x,y,z,rot); shade(k,-130,-230,260,470,44,30,.45); k.rr(-130,-240,260,480,46,'#0B110B'); k.rr(-130,-240,260,480,46); k.st(mix(c,WH,.3),5,.9); k.c.save(); k.rr(-112,-220,224,440,30); k.c.clip(); k.grad(-112,-220,224,440,mix(mix(c,WH,.1),'#10140F',1-on),mix(mix(c,'#000000',.6),'#0A0C0A',1-on)); k.c.restore()
    if on>.4: icon(k,ic,0,-50,130,WH,9); txt(k,0,90,l,50,WH,'D8'); [k.rr(-80,140+i*30,160-50*i,14,7,WH,.4) for i in range(2)]
    k.end()
def katil(k,x,y,z,u=9):
    s=spr(u,0,.55)*z; k.lay(x,y,s); shade(k,-460,60,920,250,50,40,.5); k.rr(-460,-280,920,330,50,'#5E3A1E'); k.rr(-430,-250,860,280,36,'#7A4A28'); k.rr(-460,0,920,250,50,'#E6F2DC'); [k.rr(-400+i*430,-70,370,130,54,WH) for i in range(2)]; k.rr(-460,110,920,160,46,'#4FA52B'); k.rr(-460,110,920,40,20,'#8FE653'); k.end()
def mrow(k,D,t): pass
def my43(k,g,t,D):
    P=[0,X_(D,'Sekarang')-.05,X_(D,'Kita')-.05,X_(D,'Cuba')-.05,X_(D,'Enam')-.05,X_(D,'Malam')-.05]; b,u=now(P,t); c_bg(k,g,t,col=mix('#7BE03C','#FF7FA2',io(t,P[4],.6)))
    if b==0:
        x=D.w('dua')-.25; q=X_(D,'Tak')-.05; emit(k,g); ava(k,'aiman',250,930,165*spr(u,-.2,.5),'talk' if int(t*3)%2 else 'happy',WH,CA[1],(1,0)); ava(k,'hana',830,930,165*spr(u,-.1,.5),'happy' if int(t*3)%2 else 'talk',WH,CB[1],(-1,0))
        for i in range(7): p=(t*.75+i/7)%1; sg=(-1)**i; icon(k,'hati',L2(420,660,p if sg>0 else 1-p),930-90*math.sin(p*math.pi)+(i%3-1)*30,44+10*(i%3),mix('#FF7FA2','#FFD0A8',i/7)) if 0<p<1 else 0
        if t>x: k.lay(W/2,470,spr(t,x,.5)); txt(k,0,0,'2:00 PAGI',190,'#D8FFB8','D9',c2='#4FA52B'); k.end()
        else: headl(k,['DULU...'],450,'kad',170,(),u-.05)
        pilo(k,W/2,1200,'tak habis-habis cerita',spr(t,q,.45),'#9CF25A',1,70) if t>q else 0
    elif b==1:
        r=D.w('resipi')-.35; q=D.w('kereta')-.35; g.glow(W/2,900,520,'#7BE03C',.2); emit(k,g); katil(k,W/2,900,1.0,u); ava(k,'hana',300,800,120*spr(u,.1,.45),'calm',WH,CB[1],(-1,.6)); ava(k,'aiman',780,800,120*spr(u,.2,.45),'calm',WH,CA[1],(1,.6)); headl(k,['1 KATIL,','2 TELEFON'],450,'kad',150,(1,),t-D.w('dua',1)+.15) if t>D.w('dua',1)-.15 else headl(k,['SEKARANG...'],450,'kad',150,(),u)
        tel_(k,170,1150,.8*spr(t,r,.5),-.14,'mangkuk','Resipi','#FF7A3C'); tel_(k,910,1150,.8*spr(t,q,.5),.14,'cari','Kereta','#39B8F0')
    elif b==2:
        j=X_(D,'Kita',1)-.05; a=D.w('dia')-.2; emit(k,g); s=spr(t,P[2],.55)
        warp(k,c_row('hati','Dah tak sayang?','','BUKAN',0,t*1.5,1),W/2+(1-s)*700,560,1.0,-.2,.12,-.02,a=fd(t,P[2],.12)) if s>0 else 0; s=spr(t,j,.55); warp(k,c_row('betul','Dah terbiasa','','YA',1,t*1.5),W/2+(1-s)*700,800,1.0,-.2,.08,-.02,a=fd(t,j,.12)) if s>0 else 0
        if t>a: ava(k,'aiman',330,1110,130*spr(t,a,.5),'calm',WH,CA[1],(-1,0)); ava(k,'hana',750,1110,130*spr(t,a+.1,.5),'calm',WH,CB[1],(1,0)); txt(k,W/2,1290,'"dia memang ada"',58,'#C9DCC2','D6',a=fd(t,a+.2))
    elif b==3:
        s=D.w('sepuluh')-.1; y=D.w('setahun')-.1; r=D.w('enam')-.35 if D.w('enam')>P[3] else y+1; 
        if t<y: emit(k,g); k.lay(W/2,720,spr(t,s,.5)); txt(k,0,0,'10',430,'#D8FFB8','D9',c2='#4FA52B'); k.end(); txt(k,W/2,990,'minit berbual sehari',72,WH,'D7',a=fd(t,s+.2)); txt(k,W/2,430,'CUBA KIRA',96,'#9CF25A','D9',a=fd(t,P[3]))
        else: v=cl((t-y)/max(.6,r-y+.3)); c_num(k,g,u,60*v**1.3,740,430,'SETAHUN'); txt(k,W/2,1050,'JAM',130,'#D8FFB8','D9'); txt(k,W/2,1190,f'hari ke-{max(1,int(365*v))}',62,'#A9C2A0','D6')
    elif b==4:
        q=D.w('orang')-.2; g.glow(W/2,860,520,'#FF7FA2',.35); emit(k,g); headl(k,['60 JAM'],470,'kad',230,(0,),u); s=spr(t,q,.5); ava(k,'aiman',W/2-L2(330,175,io(t,q,.7)),900,170*spr(u,.1,.5),'happy',WH,CA[1],(1,0)); ava(k,'hana',W/2+L2(330,175,io(t,q,.7)),900,170*spr(u,.2,.5),'happy',WH,CB[1],(-1,0)); (k.lay(W/2,1130,s*(1+.06*math.sin(t*6))),icon(k,'hati',0,0,170,'#FF5A6E'),k.end()) if s>0 else 0; txt(k,W/2,1245,'orang yang awak pilih sendiri',62,WH,'D7',a=fd(t,D.w('pilih')-.2))
    else:
        l=D.w('letak')-.1; q=X_(D,'Hari')-.08; v=io(t,l+.3,1.1); emit(k,g)
        if t<q: katil(k,W/2,900,1.0,9); ava(k,'hana',L2(300,400,v),800,130,'calm' if v<.7 else 'happy',WH,CB[1],(L2(-1,1,v),0)); ava(k,'aiman',L2(780,680,v),800,130,'calm' if v<.7 else 'happy',WH,CA[1],(L2(1,-1,v),0)); tel_(k,L2(170,-160,v),L2(1150,1250,v),.8,-.14-v,'mangkuk','Resipi','#FF7A3C',1-v); tel_(k,L2(910,1240,v),L2(1150,1250,v),.8,.14+v,'cari','Kereta','#39B8F0',1-v); headl(k,['MALAM INI:'],440,'kad',150,(),u); pilo(k,W/2,1210,'satu soalan saja',spr(t,X_(D,'Tanya')-.05,.45),'#9CF25A',1,72) if t>X_(D,'Tanya')-.05 else 0
        else: w1=D.w('apa')-.1; headl(k,['"HARI INI,','APA YANG BUAT','AWAK SENYUM?"'],620,'kad',150,(2,),t-q); ava(k,'aiman',340,1080,150*spr(t,q+.2,.5),'happy',WH,CA[1],(1,0)); ava(k,'hana',740,1080,150*spr(t,q+.3,.5),'happy',WH,CB[1],(-1,0))
def cv43(k,g): c_bg(k,g,1); emit(k,g); headl(k,['1 KATIL,','2 TELEFON'],470,'kad',200,(1,)); katil(k,W/2,1100,1.0); ava(k,'hana',300,1000,130,'calm',WH,CB[1],(-1,.6)); ava(k,'aiman',780,1000,130,'calm',WH,CA[1],(1,.6)); tel_(k,150,1330,.72,-.14,'mangkuk','Resipi','#FF7A3C'); tel_(k,930,1330,.72,.14,'cari','Kereta','#39B8F0')
L_=lambda D,x:len([1 for z in D.W if re.sub(r'\W','',z['w'])==x])
V8=dict(
 my38=dict(st='orb',cv=cv38,fn=my38,q=['DENGAR','ATAU TOLONG?'],mu='shafin_sad_piano',sfx=lambda D:[(.05,'swell',1.2,98),(D.w('anak')-.15,'pop'),(D.w('jiran')-.15,'pop',1.1),(D.w('harga')-.15,'pop',1.2),(X_(D,'Kalau')-.1,'imp',.5),(X_(D,'Isteri',1),'err'),(D.w('kenapa')-.05,'pop',.8),(X_(D,'Sebab'),'shim',.9)]+[(D.w('simpan')-.2+i*.32,'drop',.9+.1*i) for i in range(3)]+[(D.w('seorang')-.3,'swell',1.4,131),(D.w('tanda')-.15,'shim'),(D.w('letak')+.6,'imp',.4),(D.w('dengar',1)-.2,'ding',.9),(D.w('tolong')-.2,'ding',1.1)]),
 my39=dict(st='garis',cv=cv39,fn=my39g,q=['SIAPA DUDUK','DI SEBELAH AWAK?'],mu='shafin_sad_piano',sfx=lambda D:[(X_(D,'saya')-.1,'pop',.8),(X_(D,'Tapi'),'swell',2.,73),(D.w('Sewa')-.15,'imp',.4),(D.w('kereta')-.15,'imp',.4),(D.w('yuran')-.15,'imp',.4),(X_(D,'Isteri')+.5,'drop',.8),(X_(D,'Bukan'),'whoosh',.5),(D.w('takut')-.2,'swell',1.6,87),(D.w('kopi')-.2,'shim',.8),(D.w('kita')-.1,'pop',.9),(X_(D,'Kali'),'swell',2.2,98),(D.w('duduk')-.35,'shim',1.)]),
 my40=dict(st='chat',cv=cv40,fn=my40,q=['SIAPA SELALU','CAKAP BEGINI?'],sfx=lambda D:[(D.w('awak')-.1,'pop'),(D.w('tak')-.1,'pop',.85),(X_(D,'Okey')-.08,'pop',1.1),(D.w('bola')-.35,'whoosh',.5),(X_(D,'Silap')-.05,'err'),(X_(D,'Tiga')-.05,'whoosh'),(D.w('ditutup')+.16,'imp',.9),(D.w('maksudnya')+.3,'whoosh'),(X_(D,'Tapi')+.2,'ding'),(X_(D,'Saya')-.08,'pop'),(X_(D,'Saya',1)-.08,'pop',.9),(X_(D,'Dan'),'pop'),(X_(D,'Selalunya')-.1,'pop',1.1),(D.w('jawapan')-.2,'shim')]),
 my41=dict(st='neon',cv=cv41,fn=my41,q=['HANTAR PADA','MAK AYAH'],sfx=lambda D:[(.05,'ding',1.1),(X_(D,'Telefon')-.1,'ding',1.2),(X_(D,'Mesej')+.35,'pop'),(D.w('panggil')-.35,'pop',.8),(X_(D,'Mak',1)-.1,'ding',1.1),(D.w('lapan')-.15,'imp',.7),(X_(D,'Kecemasan')-.1,'err'),(X_(D,'Jangan')-.05,'imp',.8),(D.w('menyamar')-.1,'whoosh'),(D.w('menyamar')+.3,'err'),(X_(D,'Telefon',1)+.1,'pop'),(D.w('soalan')-.3,'pop',1.1),(X_(D,'Nama')-.08,'shim'),(D.w('bank')-.4,'pop'),(D.w('sembilan')-.1,'imp',.6),(D.w('sembilan',1)-.05,'imp',.6),(D.w('tujuh')-.05,'imp',.8),(X_(D,'Hantar'),'shim')]),
 my42=dict(st='putih',cv=cv42,fn=my42,q=['SUAMI AWAK','BASUH BERAPA?'],sfx=lambda D:[(.05,'drop'),(X_(D,'Dia'),'whoosh',.5),(X_(D,'Dia')+.5,'drop',1.2),(X_(D,'Dia')+.9,'drop',1.4),(X_(D,'Pinggan')-.1,'ding'),(D.w('bangga')-.1,'shim'),(X_(D,'Sayang')-.08,'pop',1.1)]+tyv(D,D.w('dua')-.1,.6,12)+[(X_(D,'Kuali')-.1,'imp',.8),(D.w('tarik')-.1,'swell',1.8,87),(X_(D,'Suami',1)+1.4,'err')]+[(X_(D,'Habiskan')+.2+i*.2,'drop',.8+.08*i) for i in range(8)]+[(X_(D,'Itu'),'shim'),(X_(D,'Isteri',2),'pop'),(X_(D,'Esok'),'ding',1.1)]),
 my43=dict(st='kad',cv=cv43,fn=my43,q=['MALAM INI,','BERBUAL JOM'],sfx=lambda D:[(.05,'pop'),(D.w('dua')-.25,'imp',.5),(X_(D,'Tak')-.05,'pop',1.1),(X_(D,'Sekarang'),'whoosh'),(D.w('resipi')-.35,'click'),(D.w('kereta')-.35,'click'),(X_(D,'Kita'),'err'),(X_(D,'Kita',1),'ding'),(D.w('sepuluh')-.1,'imp',.5)]+tyv(D,D.w('setahun')-.1,1.6,20)+[(X_(D,'Enam')-.05,'imp',.6),(D.w('orang')-.2,'shim'),(D.w('letak')+.3,'whoosh'),(X_(D,'Hari')-.08,'ding')]),
)
VID={**V3,**V6,**V7,**V8}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet(v,VID,24) if m=='sh' else render(v,VID))
