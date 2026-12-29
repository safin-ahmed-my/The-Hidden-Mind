# Wed 30 Dec: my44 the only door she can lock (line art), my45 asleep at the TV (white), my46 saved RM210 (chat), my47 he only hears snacks (spheres), my48 mum pretends to forget (cards), my49 like-a-video job scam (neon)
from hari8 import *
from hari7 import *
import hari6 as h6
from hari6 import umb,rain,ground,rays,ring_,pen,girl
import hari8 as h8
from hari8 import fd,lelaki,cawan,mesej,tel_,katil,pgn,HB,HB2,WB,WB2
_K=type(None)
import neo as _neo
KK=_neo.K; _hd=KK.head
def head5(s,x,y,r,mood='calm',*a,**kw):
    if mood=='tidur': mood='calm'; kw['blink']=1
    return _hd(s,x,y,r,mood,*a,**kw)
KK.head=head5
n_=lambda D,x:len([1 for z in D.W if re.sub(r'\W','',z['w'])==x])
def lastX(D,x): return X_(D,x,n_(D,x)-1)
def tear2(k,x,y,z,t,a=1):
    for i in range(2): p=(t*.7+i*.5)%1; k.circ(x+(14+(-19 if i else 19))*z,y+(16+56*p)*z,6*z,'#BFD8FF',a*(1-p))
# ---------- line art: the only door she can lock ----------
def pintu(k,x,y,z,u=1,lock=0,lit=0,g=None):
    k.lay(x,y,z)
    if lit and g: pass
    pen(k,[(-170,0),(-170,-660),(170,-660),(170,0)],u,w=9,s=500,sm=0,fill='#08090D'); pen(k,[(-140,0),(-140,-628),(140,-628),(140,0)],u,w=7,s=501,sm=0); [pen(k,[(-96,y0),(96,y0),(96,y1),(-96,y1),(-96,y0)],u,w=5,s=502+i,sm=0,a=.6) for i,(y0,y1) in enumerate(((-580,-350),(-300,-50)))]
    k.circ(108,-318,13,GO,cl(u*2-1))
    if lit: k.line([(-138,-3),(138,-3)],GO,10,lit)
    if lock>0: k.lay(0,-330,lock); pen(k,[(-50,-30),(-50,-86),(-26,-118),(26,-118),(50,-86),(50,-30)],1,w=14,s=506,col=GO); k.rr(-78,-34,156,124,22,'#1A1406'); k.rr(-78,-34,156,124,22); k.st(GO,9); k.circ(0,18,15,GO); k.line([(0,18),(0,56)],GO,11); k.end()
    k.end()
def my44(k,g,t,D):
    h6.TT[0]=t; P=[0,X_(D,'Sebab')-.05,X_(D,'Di')-.05,X_(D,'Dalam')-.05,X_(D,'Malam')-.05,X_(D,'Dia',2)-.05]; b,u=now(P,t); gbgk(k,g,t); en=lambda d=.55,a=0:e3(u,a,d)
    if b==0:
        q=D.w('dua')-.15; g.glow(330,1240,260,GO,.4); ground(k,1290); pintu(k,330,1290,1.12,e3(t,-.3,.8),0,1); lelaki(k,790,1290,1.3,la=(-30,104),ra=(30,-40) if t>D.w('hairan')-.3 else (40,104),face=-1,mood=0 if t<D.w('hairan')-.2 else -1,look=-7)
        if t<q: z=spr(t,D.w('hairan')-.25,.45); txt(k,800,640,'?',230*max(.01,z),GO,'D9') if z>0 else 0
        else: s=spr(t,q,.5); k.lay(790,450,s); ring_(k,0,0,104,s=510,w=9,col=GO); a_=-1.57+(t-q)*5; k.line([(0,0),(68*math.cos(a_),68*math.sin(a_))],WH,9); k.line([(0,0),(0,-50)],WH,11); k.end(); txt(k,790,622,'20 MINIT!',84,WH,'D9',a=fd(t,q+.15))
    elif b==1:
        s=D.w('satu')-.15; l=D.w('kunci')-.3; g.glow(W/2,900,560,GO,.2+.35*io(t,l,.5)); ground(k,1300); pintu(k,W/2,1300,1.22,en(.6),1.35*spr(t,l,.5),1); headl(k,['1 PINTU SAJA'],330,'garis',150,(0,),t-s) if t>s else 0
    elif b==2:
        q=[X_(D,'Mak',i)-.1 for i in range(3)]; g.glow(840,1240,240,GO,.35); ground(k,1290); pintu(k,840,1290,1.05,1,0,1); kn=abs(math.sin(t*9)); lelaki(k,240,1290,.86,la=(-40,90),ra=(40,90) if t<q[1] else (56,-30),face=1,mood=0,look=8); girl(k,510,1290,.92,la=(-50,80),ra=(110-16*kn,-46),face=1,mood=0,look=8)
        for i,(l,xx,yy) in enumerate((('Mak, adik ambil mainan!',440,390),('Mak, mana stokin?',400,560),('Mak, buat apa tu?',560,730))): z=spr(t,q[i],.4); (k.lay(xx,yy,z,(-.03,.03,-.02)[i]),k.rr(-15.5*len(l)-32,-54,31*len(l)+64,108,30,'#0B0D12'),k.rr(-15.5*len(l)-32,-54,31*len(l)+64,108,30),k.st(WH,6),txt(k,0,3,l,64,(WH,GO,WH)[i],'D8'),k.end()) if z>0 else 0
    elif b==3:
        q=D.w('duduk')-.2; l=D.w('Lima')-.1 if 0 else X_(D,'Lima')-.1; g.glow(W/2,980,520,GO,.3+.12*math.sin(t*1.6)); ground(k,1290); pen(k,[(150,1288),(150,420),(930,420),(930,1288)],en(.7),w=7,s=520,sm=0,a=.7); k.rr(420,1150,240,140,16,'#0B0D12'); pen(k,[(420,1290),(420,1150),(660,1150),(660,1290)],1,w=8,s=521,sm=0); girl(k,W/2,1290,1.42,la=(-34,86),ra=(34,86),ll=(-44,0),rl=(44,0),squat=62,face=1,mood=2 if t>q else 0,pig=0)
        for i in range(3): z=spr(t,q+.3+i*.25,.4); k.circ(760+i*46,700-i*50,10+5*i,WH,.7) if z>.3 else 0
        headl(k,['5 MINIT'],545,'garis',190,(0,),t-l) if t>l else 0
    elif b==4:
        c=X_(D,'Dia',1)-.05; m=io(t,P[4]+.2,1.8); wk=math.sin(t*9)*26*(m<1); ground(k,1290); g.glow(840,900,380,GO,.3+.2*io(t,c,.6)); x0=L2(560,250,m); lelaki(k,x0,1290,1.25,la=(-70,90),ra=(66,96),ll=(-24-wk,0),rl=(24+wk,0),face=-1,mood=1,look=-6); girl(k,x0-150,1290,.72,la=(-50,90),ra=(70,-40),ll=(-20+wk*.6,0),rl=(20-wk*.6,0),face=-1,mood=2,look=-6); girl(k,x0+190,1290,.66,la=(-70,-36),ra=(50,80),ll=(-20-wk*.6,0),rl=(20+wk*.6,0),face=-1,mood=1,look=-6); girl(k,850,1290,1.22,la=(-60,-40) if t<c+1 else (-50,110),ra=(50,110),face=-1,mood=0 if t<c+.6 else 1,look=-6,pig=0); kata(k,430,450,'Awak rehat.',spr(t,D.w('rehat')-.3,.4),100); z=spr(t,X_(D,'Satu')-.05,.45); (k.lay(W/2+110,690,z),k.rr(-300,-60,600,120,60,GO),txt(k,0,3,'1 jam ini, awak punya',58,'#15120A','D9'),k.end()) if z>0 else 0
    else:
        s=lastX(D,'Sebab')-.1; h=D.w('perasan')-.4; g.glow(W/2,820,600,GO,.35+.25*io(t,s,.8)); rays(k,W/2,860,400,540,io(t,s,.9),24,t=t,a=.45); ground(k,1290); k.rr(400,1130,280,160,16,'#0B0D12'); pen(k,[(400,1290),(400,1130),(680,1130),(680,1290)],1,w=8,s=521,sm=0); girl(k,W/2,1290,1.55,la=(-30,84),ra=(24,84),ll=(-44,0),rl=(44,0),squat=62,face=1,mood=0 if t<X_(D,'Bukan')-.1 else 1,pig=0); tear2(k,W/2,1290+(-286+4)*1.55,1.55,t,1-.4*io(t,s,.6)); z=spr(t,h,.5); hatig(k,W/2,560,1.0*z*(1+.05*math.sin(t*5))) if z>0 else 0; headl(k,['ADA ORANG','PERASAN'],320,'garis',120,(1,),t-h) if t>h else 0
def my44g(k,g,t,D): my44(k,g,t,D); emit(k,g)
def cv44(k,g): h6.TT[0]=1; gbgk(k,g,1.); g.glow(W/2,1150,460,GO,.5); ground(k,1560); pintu(k,W/2,1560,1.05,1,1.1,1); emit(k,g); headl(k,['KENAPA ISTERI','LAMA DALAM','BILIK AIR?'],480,'garis',165,(2,))
# ---------- white: asleep at the TV ----------
def tv(k,x,y,z,t,on=1.):
    k.lay(x,y,z); shade(k,-360,190,720,60,30,34,.3); k.rr(-370,-220,740,430,34,'#1E2333'); k.c.save(); k.rr(-346,-196,692,382,18); k.c.clip(); k.rr(-346,-196,692,382,18,'#0C0F18')
    if on>.02:
        h=382*on; k.c.save(); k.c.rectangle(-346,-5-h/2,692,h); k.c.clip(); k.grad(-346,-196,692,382,'#2E8BFF','#8A3DF0'); k.circ(210,-110,50,'#FFD23F'); [k.rr(-346+((i*170-t*220)%860)-90,60-(i%3)*34,120,240,8,('#1C2C6A','#24357E','#1A2560')[i%3]) for i in range(6)]; ph=t*9
        for i,xx in enumerate((-110,80)): s_=math.sin(ph+i); k.circ(xx,20,24,WH); k.line([(xx,44),(xx+14,104)],WH,14); k.line([(xx+14,104),(xx+14+34*s_,160)],WH,12); k.line([(xx+14,104),(xx+14-34*s_,160)],WH,12); k.line([(xx+6,60),(xx+40,80-20*s_)],WH,11)
        k.c.restore()
        if on<.4: k.rr(-346*on*2.4,-9,692*on*2.4,8,4,WH)
    k.c.restore(); k.rr(-120,210,240,26,12,'#2A3044'); k.end()
def sofa(k,x,y,z,u=9): k.lay(x,y,z*spr(u,0,.55)); shade(k,-430,130,860,80,40,40,.3,30,'#2A2440'); k.rr(-400,-190,800,300,70,'#E8663A'); k.rr(-330,-20,660,150,40,'#FF8A54'); k.rr(-460,-80,130,250,56,'#D9552B'); k.rr(330,-80,130,250,56,'#D9552B'); k.rr(-6,-10,8,130,4,'#E8663A'); k.end()
def selimut(k,x,y,z,v): 
    if v<=0: return
    k.lay(x,y,z); k.c.save(); k.c.rectangle(-470,L2(260,-60,v),940,560); k.c.clip(); k.rr(-390,-50,780,240,60,'#2BB673'); [k.rr(-390+i*130,-50,60,240,2,'#4FD08E') for i in range(6)]; k.rr(-390,-50,780,44,22,'#E9FBF2'); k.c.restore(); k.end()
def zzz(k,x,y,t,a=1,c='#6B7BFF'): [txt(k,x+60*p+16*math.sin(t*3+i),y-190*p,'Z',L2(60,130,p),c,'D9',a=a*min(1,p*5)*(1-p)) for i in range(3) for p in (((t*.55+i/3)%1),)]
def my45(k,g,t,D):
    P=[0,X_(D,'Isteri')-.05,X_(D,'Terus')-.05,X_(D,'Isteri',1)-.05,X_(D,'Dia',2)-.05 if n_(D,'Dia')>3 else X_(D,'Dia',1)-.05,X_(D,'Jadi')-.05]; b,u=now(P,t); C_=['#5B8CFF','#B47CFF','#FF4B1F','#FFB52E','#2BB673','#2BB673']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        z=X_(D,'Lima')-.1; q=D.w('berdengkur')-.55; tv(k,W/2,520,1.0,t); sofa(k,W/2,1130,1.0,u+.3); sl=t>z+.6; face(k,'aiman',W/2+(40 if sl else 0),960+(16 if sl else 0),150,'happy' if t<z else 'tidur',u+.2,'#9FD8E8',(0,-1) if not sl else (0,1)); (zzz(k,W/2+170,900,t,fd(t,q))) if t>q else 0; stamp(k,250,820,'5 MINIT',t-z,86,'#5B8CFF',-.08) if t>z else 0
    elif b==1:
        c=X_(D,'Dia',1)-.05 if n_(D,'Dia')>3 else D.w('tutup')-.3; of=1-e3(t,D.w('tutup')-.05,.35); tv(k,W/2,520,1.0,t,of); sofa(k,W/2,1130,1.0); face(k,'aiman',W/2+40,976,150,'tidur',9,'#9FD8E8',(0,1)); zzz(k,W/2+210,900,t); m=io(t,P[1],1.4); xx=L2(-160,190,m); face(k,'hana',xx,1100,140,'calm',9,'#FFC2D4',(1,-.6)); k.lay(xx+165,1010,m,-.5); k.rr(-34,-90,68,180,24,'#1E2333'); k.circ(0,-52,15,'#FF4B4B'); [k.circ(-14+28*(i%2),-10+30*(i//2),8,'#8E96AE') for i in range(6)]; k.end(); txt(k,250,860,'shhh...',74,'#7A4FD6','D8',a=fd(t,P[1]+.7)*(of>.5))
    elif b==2:
        e=X_(D,'Eh')-.08; q=X_(D,'Saya')-.08; v=t-e; sh=18*math.exp(-max(0,v)*4)*math.sin(t*50)*(v>0); sofa(k,W/2,1170,1.0); face(k,'aiman',W/2+sh,930-(60*math.exp(-max(0,v)*3) if v>0 else 0),220,'tidur' if v<0 else 'shock',9,'#9FD8E8'); (stamp(k,W/2,470,'EH!!',v,250,'#FF2B4A',-.06) if t<q else wbub(k,W/2,440,'Saya tengah tengok tu!',t-q,112,mw=880)) if v>0 else 0
    elif b==3:
        a=D.w('cerita')-.15; s=X_(D,'Suami',1)-.05; p=X_(D,'Pasal')-.1; face(k,'hana',270,860,170,'calm',u,'#FFC2D4',(1,0)); face(k,'aiman',800,860,170,'happy' if t<s else 'worry',u-.08,'#9FD8E8',(-1,0) if t<s else (math.sin(t*5),-.8)); wbub(k,W/2,480,'Okey, cerita pasal apa?',t-a,100,'#B47CFF','#7A4FD6',mw=860) if t>a and t<p else 0; [k.ell(930-i*22,740+((t*150+i*50)%150),9,14,'#5CC8F5',.9) for i in range(2)] if t>s else 0; wbub(k,W/2,480,'"Orang... kejar orang."',t-p,100,side=1,mw=860) if t>p else (txt(k,800,1120,'. . .',150,IK,'D9',a=fd(t,s+.1)) if t>s else 0)
    elif b==4:
        q=D.w('suka')-.2; d_=D.w('dekat')-.2; k.lay(W/2,880,spr(u,0,.6)); k.poly([(-430,-120),(0,-440),(430,-120)],'#FFB52E'); k.rr(-370,-130,740,560,30,WH); k.rr(-370,-130,740,560,30); k.st('#FFB52E',10); k.end(); face(k,'aiman',W/2,1010,140,'tidur',u,'#9FD8E8',(0,1)); zzz(k,W/2+110,930,t,.8)
        for i,(l,c,xx,yy) in enumerate((('anak ketawa','#FF7FA2',320,830),('bunyi dapur','#2BB673',760,830),('TV','#5B8CFF',320,1200))): z=spr(t,d_+i*.35,.45); (k.lay(xx,yy,z*(1+.04*math.sin(t*6+i))),k.rr(-150,-42,300,84,42,c),txt(k,0,2,l,46,WH,'D8'),k.end()) if z>0 else 0
        headl(k,['DIA SUKA DEKAT'],330,'putih',118,(),t-q) if t>q else 0
    else:
        q=X_(D,'Ambil')-.05; w=X_(D,'Siapa')-.05; v=e3(t,q+.2,.9); tv(k,W/2,460 if t<w else 460,.62,t) if t<q else headl(k,['AMBIL','SELIMUT SAJA'],440,'putih',150,(1,),t-q); sofa(k,W/2,1045,1.05); face(k,'aiman',W/2+20,865,160,'tidur' if v<.6 else 'happy',9,'#9FD8E8',(0,1)); selimut(k,W/2,1075,1.05,v); zzz(k,W/2+190,800,t) if t<w or 1 else 0; z=spr(t,q+1.0,.5); (k.lay(850,965,z*(1+.05*math.sin(t*6))),icon(k,'hati',0,0,130,'#FF5A6E'),k.end()) if z>0 else 0
def cv45(k,g): w_bg(k,1,'#5B8CFF'); headl(k,['"SAYA TENGAH','TENGOK TU!"'],430,'putih',160,(1,)); tv(k,W/2,820,.82,1,1); sofa(k,W/2,1390,1.0); face(k,'aiman',W/2,1230,150,'tidur',9,'#9FD8E8',(0,1)); zzz(k,W/2+170,1160,1.3)
# ---------- chat: saved RM210 ----------
def beg(k,x,y,z,c='#FF7A3C',rot=0): k.lay(x,y,z,rot); shade(k,-150,90,300,70,30,30,.35); k.c.new_path(); k.c.arc(0,-90,78,math.pi,0); k.st(mix(c,'#000000',.35),20); k.c.new_path(); k.c.move_to(-130,-90); k.c.line_to(130,-90); k.c.line_to(170,150); k.c.line_to(-170,150); k.c.close_path(); k.f(c); k.rr(-150,-6,300,14,7,mix(c,WH,.35)); k.rr(-34,-24,68,58,12,'#FFD60A'); k.circ(0,6,9,'#8A5A10'); k.end()
def barr(k,y,u,l,v,c,ok): 
    s=spr(u,0,.5)
    if s>0: k.lay(W/2,y,s); k.rr(-450,-92,900,184,46,'#151A30'); k.rr(-450,-92,900,184,46); k.st(c,6); txt(k,-400,2,l,72,WH,'D7','lm'); txt(k,262,2,v,96 if len(v)<6 else 72,c,'D9','mm'); k.circ(405,-86,44,c); icon(k,'betul' if ok else 'silang',405,-86,50,WH,11); k.end()
def my46(k,g,t,D):
    P=[0,X_(D,'Suami')-.05,X_(D,'Beg')-.05,X_(D,'Suami',1)-.05,X_(D,'Isteri')-.05,X_(D,'Kalau')-.05]; b,u=now(P,t); an=io(t,P[3]+.8,.6)*(1-io(t,P[5],.6)); h_bg(k,g,t,an); emit(k,g)
    if b==0: q=D.w('dua')-.2; h_head(k,t,'hana','Isteri Tersayang','dalam talian',u+.3); h_msg(k,g,0,470,'hana','Abang!',t+.2,-1,130,.15,'happy',mw=660); z=spr(t,q,.5); (k.lay(W/2,960,z*(1+.03*math.sin(t*10)),-.04),k.rr(-430,-170,860,340,60,'#2ED573'),txt(k,0,-84,'SAYA JIMAT',92,WH,'D9'),txt(k,0,58,'RM210!',210,'#FFF27A','D9'),k.end()) if z>0 else 0
    elif b==1: q=X_(D,'Wah')-.08; m=X_(D,'Macam')-.08; ava(k,'aiman',W/2,1080,190*spr(u,0,.5),'happy',WH,CA[1]); h_msg(k,g,0,400,'aiman','Wah, pandainya isteri saya!',t-q,1,86,.4,'happy',mw=640,fc=(-1,0)); h_msg(k,g,0,680,'aiman','Macam mana?',t-m,1,86,.2,'happy',mw=640,fc=(-1,0)) if t>m else 0
    elif b==2:
        a=D.w('tiga')-.2; d_=X_(D,'Diskaun')-.05; p=X_(D,'Saya',1)-.05 if n_(D,'Saya')>1 else D.w('bayar')-.2; beg(k,W/2,760,1.55*spr(u,0,.55),'#FF7A3C',.05*math.sin(t*2)); z=spr(t,a,.45)
        if z>0: k.lay(W/2,400,z); txt(k,0,0,'RM300',170,WH if t<d_ else '#8C93B5','D9'); x=e3(t,d_,.3); k.line([(-270,20),(-270+540*x,-20)],'#FF3355',20) if x>0 else 0; k.end()
        stamp(k,800,620,'-70%',t-D.w('tujuh')+.1,130,'#FF3355',.12) if t>D.w('tujuh')-.1 else 0; z=spr(t,D.w('sembilan')-.2,.5) if t>p else 0; (k.lay(W/2,1170,z),k.rr(-390,-105,780,210,60,'#FFD60A'),txt(k,0,4,'RM90 saja!',122,'#0B0B14','D9'),k.end()) if z>0 else 0
    elif b==3:
        j=X_(D,'Jadi')-.05; q=X_(D,'Kita')-.1; ava(k,'aiman',W/2,1140,170*spr(u,0,.5),'talk' if t<j else 'worry',WH,CA[1],(0,-1)); txt(k,W/2,460,'kira... kira... kira...',84,'#FFD60A','D8',a=fd(t,P[3]+.2)) if t<j else 0; barr(k,520,t-j,'Jimat','RM210','#FF3355',0); barr(k,790,t-q,'Belanja','RM90','#2ED573',1)
    elif b==4:
        q=X_(D,'Malam')-.05
        if t<q: v=t-P[4]; ava(k,'hana',W/2,820,280*spr(v,0,.5),'sad',WH,CB[1],(-1,0)); headl(k,['. . .'],420,'chat',200,(),v-.2)
        else: v=t-q; s=spr(v,0,.55); k.lay(W/2,880,s); shade(k,-330,30,660,120,60,40,.4); k.ell(0,30,370,150,'#DDE3F2'); k.ell(0,14,370,150,WH); k.ell(0,10,280,104,'#EEF2FA'); r=random.Random(4); [k.ell(x_,24-(125*math.cos(x_/215*1.45))*r.random(),17,9,('#E8A23C','#F0B850','#D98E2C','#F0B850','#6BBF4A','#E8A23C','#E8663A')[i%7]) for i in range(420) for x_ in (r.uniform(-200,200),)]; k.end(); headl(k,['NASI GORENG'],430,'chat',140,(0,),v); e=D.w('telur')-.35; z=spr(t,e,.45); (k.lay(W/2,740,z),[(k.c.new_path(),k.c.arc(0,0,92,i*.4488,i*.4488+.26),k.st('#FF3355',9)) for i in range(14)],k.end(),stamp(k,W/2,1210,'TANPA TELUR!',t-e,110,'#FF3355',-.04)) if z>0 else 0
    else:
        q=X_(D,'Kalau',1)-.05; j=X_(D,'Tapi')-.05
        if t<j: barr(k,560,t-P[5]-.05,'Memang perlu','JIMAT','#2ED573',1); barr(k,840,t-q,'Tak perlu','BELANJA','#FF3355',0)
        else: v=t-j; ava(k,'hana',W/2,960,240*spr(v,.1,.5),'happy' if v>1.4 else 'sad',WH,CB[1]); headl(k,['JANGAN KIRA','DEPAN ISTERI!'],470,'chat',140,(1,),v)
def cv46(k,g): h_bg(k,g,1,.2); emit(k,g); headl(k,['"ABANG, SAYA','JIMAT RM210!"'],440,'chat',155,(1,)); beg(k,W/2,960,1.9); stamp(k,800,740,'-70%',9,140,'#FF3355',.12); ava(k,'hana',230,1290,160,'happy',WH,CB[1],(1,-1)); ava(k,'aiman',850,1290,160,'shock',WH,CA[1],(-1,-1))
# ---------- spheres: he only hears snacks ----------
def gelung(k,x,y,t,n,r0,dr,c,a=1.,sp=1.6,w=8):
    for i in range(n): p=((t*sp+i/n)%1); k.c.new_path(); k.c.arc(x,y,r0+dr*p,0,7); k.st(c,w*(1-p)+1,a*(1-p)*.8)
def my47(k,g,t,D):
    P=[0,X_(D,'Kali')-.05,X_(D,'Kemudian')-.05,X_(D,'Dari')-.05,X_(D,'Telinga')-.05,X_(D,'Jadi')-.05]; b,u=now(P,t); a=D.amp(t); hot=io(t,P[3],.3)*(1-io(t,P[4],.5)); o_bg(k,g,t,mix('#2E6BFF','#FFB52E',hot),'#C93A7A',.5+.35*a)
    X1,X2=270,820
    if b==0:
        k1=D.w('abang')-.1; n1=X_(D,'Tak')-.05; k2=X_(D,'Abang')-.08; n2=X_(D,'Tak',1)-.05; sp_=(k1<t<n1) or (k2<t<n2); orb(k,g,X1,880,185,t,.06,HB,HB2,1,1,800,.45); orb(k,g,X2,880,190,t+3,.1+.6*a*sp_,WB,WB2,1,1,900,.6); emit(k,g); gelung(k,X2,880,t,4,200,260,WB2,.9) if sp_ else 0; txt(k,X1,1110,'suami',56,HB2,'D7',a=fd(t,.2)); txt(k,X2,1110,'isteri',56,WB2,'D7',a=fd(t,.2))
        if t<n1: headl(k,['"ABANG!"'],450,'orb',170,(),t-k1)
        elif t<k2: headl(k,['TAK DENGAR'],450,'orb',140,(0,),t-n1)
        elif t<n2: headl(k,['"TOLONG BUANG','SAMPAH!"'],420,'orb',130,(),t-k2)
        else: headl(k,['TAK DENGAR','JUGA'],420,'orb',140,(0,),t-n2)
    elif b==1:
        q=X_(D,'Abang',1)-.08; s=lastX(D,'Suami')-.05; bg=(t>q)*(t<s); orb(k,g,X1,880,185,t,.05,HB,HB2,1,1,800,.45); orb(k,g,X2,880,L2(190,290,io(t,q,.2)*(1-io(t,s,.5))),t+3,.1+.9*a*bg,'#FF4B5C' if bg else WB,WB2,1,1,1000,.7); emit(k,g); gelung(k,X2,880,t,6,240,520,'#FF8F9C',1.,2.4,14) if bg else 0; headl(k,['KALI KE-3...'],440,'orb',130,(),u) if t<q else headl(k,['"ABANGGG!"'],430,'orb',200,(0,),t-q) if t<s else 0
        if t>s: z=spr(t,s,.5); k.lay(X1,860,z,.06*math.sin(t*2)); k.rr(-80,-140,160,280,30,'#10121E'); k.rr(-80,-140,160,280,30); k.st(WH,6); k.rr(-64,-118,128,236,14,'#4FD8FF'); [k.rr(-50,-108+((i*56-t*60)%168),100,40,8,WH,.6) for i in range(3)]; k.end(); headl(k,['MASIH TENGOK','TELEFON'],430,'orb',125,(1,),t-s)
    elif b==2:
        q=D.w('keropok')-.3; r=X_(D,'Perlahan')-.05; orb(k,g,X1,880,180,t,.05,HB,HB2,1,1,800,.4); orb(k,g,X2,900,170,t+3,.06,WB,WB2,1,1,800,.45); emit(k,g); z=spr(t,q,.5); k.lay(X2,850,z,.05*math.sin(t*22)*(t>r)); shade(k,-90,70,180,60,20,24,.4); k.poly([(-100,-120),(100,-120),(88,130),(-88,130)],'#FFB52E'); [k.poly([(-100+i*25,-120),(-87+i*25,-142),(-75+i*25,-120)],'#FFB52E') for i in range(8)]; k.rr(-70,-56,140,72,16,'#FF4B1F'); txt(k,0,-19,'KEROPOK',32,WH,'D9'); k.circ(0,66,34,'#FFE3A0'); k.end(); [txt(k,X2-150-90*p,760-60*p,'krup',L2(40,62,p),'#FFE3A0','D7',a=(1-p)*min(1,p*5)) for i in range(3) for p in (((t*.9+i/3)%1),)] if t>r else 0; txt(k,W/2,430,'perlahan saja...',84,WH,'D7',a=fd(t,r))
    elif b==3:
        q=X_(D,'Makan')-.1; m=io(t,P[3],.25); orb(k,g,L2(X1,W/2,m),900,L2(180,330,io(t,q,.3)),t,.15+.9*a,'#FFB52E','#FFF1C2',1,1,1300,.9); emit(k,g); gelung(k,W/2,900,t,5,340,420,'#FFE3A0',.9,2.,12) if t>q else 0; headl(k,['"MAKAN','APA TU?"'],400,'orb',190,(1,),t-q) if t>q else 0
    elif b==4:
        f=X_(D,'Bila')-.05; s=X_(D,'Suara')-.05; orb(k,g,W/2,960,200,t,.1+.3*a,HB,HB2,1,1,900,.6); emit(k,g)
        if t<f: headl(k,['TELINGA','TAK ROSAK'],430,'orb',150,(1,),u); k.lay(W/2,960,spr(u,.3,.45)); icon(k,'betul',0,0,190,'#2ED573',34); k.end()
        else:
            headl(k,['OTAK TAPIS','BUNYI LAIN'],400,'orb',135,(1,),t-D.w('tapis')+.2) if t>D.w('tapis')-.2 else 0; k.c.new_path(); k.c.arc(W/2,960,285,0,7); k.st('#4FD8FF',10,.8)
            for i,(l,sx,sy,ok,s0) in enumerate((('telefon',-300,700,1,f+.1),('isteri panggil',1400,900,0,s-.1),('anak panggil',-320,1230,0,s+.3))): 
                q=t-s0
                if q>0: p=e3(q,0,1.2); d0=math.hypot(sx-W/2,sy-960); r_=L2(d0,0 if ok else 390,p); an=math.atan2(sy-960,sx-W/2); pilo(k,max(230,min(850,W/2+r_*math.cos(an))),960+r_*math.sin(an),l,1,'#2ED573' if ok else '#FF8F9C',1 if ok else .9,58)
    else:
        q=X_(D,'Pergi')-.05; h=D.w('sentuh')-.2; o=X_(D,'Atau')-.05; m=io(t,q,1.2); orb(k,g,L2(X1,370,m),900,185,t,.1+.2*a*(t>h),HB,HB2,1,1,800,.5); orb(k,g,L2(X2,700,m),900,190,t+3,.12+.3*a,WB,WB2,1,1,900,.6); emit(k,g)
        if t<q: headl(k,['JANGAN','JERIT'],420,'orb',160,(0,),u)
        elif t<o: headl(k,['PERGI DEKAT,','SENTUH BAHU'],420,'orb',130,(1,),t-q); z=spr(t,h+.2,.5); (k.lay(535,900,z*(1+.06*math.sin(t*6))),icon(k,'hati',0,0,150,'#FF5C7E'),k.end()) if z>0 else 0
        else: v=t-o; headl(k,['ATAU...','BUKA KEROPOK'],420,'orb',135,(1,),v); k.lay(535,900,1.25*spr(v,.3,.5),.06*math.sin(t*14)); k.poly([(-100,-120),(100,-120),(88,130),(-88,130)],'#FFB52E'); [k.poly([(-100+i*25,-120),(-87+i*25,-142),(-75+i*25,-120)],'#FFB52E') for i in range(8)]; k.rr(-70,-56,140,72,16,'#FF4B1F'); txt(k,0,-19,'KEROPOK',32,WH,'D9'); k.circ(0,66,34,'#FFE3A0'); k.end()
def cv47(k,g): o_bg(k,g,1,'#2E6BFF','#C93A7A'); orb(k,g,270,1200,200,1,.06,HB,HB2,1,1,800,.5); orb(k,g,810,1200,240,4,.9,'#FF4B5C',WB2,1,1,1000,.7); emit(k,g); gelung(k,810,1200,.3,5,260,420,'#FF8F9C',1.,1,12); headl(k,['PANGGIL 3 KALI,','DIA TAK DENGAR.','TAPI BILA...'],520,'orb',140,(2,))
# ---------- cards: mum pretends to forget ----------
def bunga2(k,x,y,z,c): k.lay(x,y,z); [k.circ(30*math.cos(j*1.257),30*math.sin(j*1.257),23,c) for j in range(5)]; k.circ(0,0,16,'#FFE3A0'); k.end()
def galeri(k,x,y,z,t,n,rot=0):
    k.lay(x,y,z,rot); shade(k,-250,-380,500,800,70,44,.5); k.rr(-250,-440,500,880,70,'#0B110B'); k.rr(-250,-440,500,880,70); k.st('#D8FFB8',7,.9); k.c.save(); k.rr(-226,-416,452,832,50); k.c.clip(); k.rr(-226,-416,452,832,50,'#15201A'); C=('#FF7FA2','#39B8F0','#FFD23F','#55D187','#B47CFF','#FF9A4A')
    for i in range(min(n,15)):
        xx,yy=-146+(i%3)*146,-320+(i//3)*150; c=C[(i*5+i//3)%6]; k.rr(xx-66,yy-66,132,132,20,mix(c,'#000000',.35)); bunga2(k,xx,yy,1.05,c) if i%2==0 else (k.circ(xx,yy-12,26,'#F2C79A'),k.ell(xx,yy+48,46,34,c))
    k.c.restore(); k.end()
def my48(k,g,t,D):
    P=[0,X_(D,'Anak')-.05,X_(D,'Minggu')-.05,X_(D,'Penuh')-.05,X_(D,'Mak',lambda_i(D,'senyum'))-.05,X_(D,'Kalau')-.05]; b,u=now(P,t); c_bg(k,g,t,col=mix('#7BE03C','#FF7FA2',io(t,P[4],.6)))
    if b==0:
        q=D.w('macam')-.2; l=X_(D,'Mak',1)-.05; emit(k,g); r=.06*math.sin(t*34)*(t<q); gelung(k,W/2,860,t,3,260,220,'#9CF25A',.8) if t<q else 0; ava(k,'mak',W/2,860,240*spr(t,-.3,.5),'happy' if t<l else 'calm',WH,CB[1],(0,0),tilt=r); headl(k,['MAK TELEFON','LAGI...'],430,'kad',145,(1,),u+.1) if t<q else headl(k,['"MACAM MANA NAK','HANTAR GAMBAR?"'],440,'kad',112,(1,),t-q); pilo(k,W/2,1200,'"Mak lupa lah..."',spr(t,l,.45),'#9CF25A',1,80) if t>l else 0
    elif b==1:
        s=D.w('semalam')-.15; q=X_(D,'Dah')-.1; emit(k,g); ava(k,'sofea',W/2,1080,190*spr(u,0,.5),'tired' if t<s else 'worry',WH,CB[1]); n=1+int(cl((t-s)/max(.4,q-s))*2.99) if t>s else 0
        for i in range(3): z=spr(t,s+i*max(.25,(q-s)/3),.45); (k.lay(W/2+(i-1)*300,600,z,(-.06,0,.06)[i]),k.rr(-130,-160,260,320,44,'#1B3313'),k.rr(-130,-160,260,320,44),k.st('#9CF25A',6),txt(k,0,-40,str(i+1),160,'#D8FFB8','D9'),txt(k,0,90,'dah ajar',52,WH,'D7'),k.end()) if z>0 else 0
        headl(k,['3 KALI!'],340,'kad',130,(0,),t-q) if t>q else 0
    elif b==2:
        q=X_(D,'Dia')-.05; m=io(t,P[2],1.2); emit(k,g)
        if t<q: k.lay(W/2,960,1); k.poly([(-280,-60),(0,-280),(280,-60)],'#E8663A'); k.rr(-230,-70,460,300,20,'#FFE9C4'); k.rr(-50,60,100,170,10,'#8A5634'); [k.rr(sx-45,-10,90,80,10,'#5CC8F5') for sx in(-140,140)]; [k.rr(-230+i*92,230,30,60,6,'#8A5634') for i in range(6)]; k.end(); ava(k,'sofea',L2(-150,250,m),1130,120,'happy',WH,CB[1],(1,0)); ava(k,'mak',850,1130,120,'happy',WH,CB[1],(-1,0)); headl(k,['BALIK KAMPUNG'],440,'kad',130,(0,),u)
        else: v=t-q; galeri(k,W/2,860,.95*spr(v,0,.55),t,0,.03*math.sin(t*2)); ava(k,'sofea',190,1200,130*spr(v,.3,.45),'calm',WH,CB[1],(1,-.6)); txt(k,W/2,860,'...',150,'#9CF25A','D9',a=fd(v,.6))
    elif b==3:
        q=X_(D,'Rupanya')-.05; n=int(15*cl((t-P[3])/max(.8,q-P[3]-.4))); g.glow(W/2,860,520,'#7BE03C',.3); emit(k,g); galeri(k,W/2,880,.92,t,n,.03*math.sin(t*2)); ava(k,'sofea',180,1210,130,'calm' if n<6 else 'shock',WH,CB[1],(1,-.8)); headl(k,['RUPANYA,','MAK PANDAI!'],400,'kad',130,(1,),t-q) if t>q else pilo(k,820,480,'hantar dalam group',spr(t,X_(D,'Siap')-.05,.45),'#9CF25A',1,48) if t>X_(D,'Siap')-.05 else 0
    elif b==4:
        a=X_(D,'Mak',lambda_i(D,'senyum')+1)-.05; q=D.w('cuma')-.3; g.glow(W/2,860,560,'#FF7FA2',.35); emit(k,g); ava(k,'mak',W/2,900,250*spr(u,0,.5),'happy',WH,CB[1],(-.6,.6) if t<q else (0,0)); headl(k,['"MAK TAHU."'],440,'kad',140,(),t-a) if a<t<q else headl(k,['"MAK NAK DENGAR','SUARA KAMU"'],440,'kad',112,(1,),t-q) if t>=q else 0; z=spr(t,D.w('suara')-.1,.5); (k.lay(770,1110,z*(1+.06*math.sin(t*6))),icon(k,'hati',0,0,170,'#FF5A6E'),k.end()) if z>0 else 0
    else:
        j=D.w('jangan')-.1; q=X_(D,'Kadangkadang')-.05; emit(k,g); g.glow(W/2,900,500,'#FF7FA2',.25)
        s=spr(u,0,.55); warp(k,c_row('cari','Mak dah lupa?','','BUKAN',0,t*1.5,1),W/2+(1-s)*700,520,1.0,-.2,.1,-.02); s=spr(t,q,.55); warp(k,c_row('hati','Mak rindu','','YA',1,t*1.5),W/2+(1-s)*700,760,1.0,-.2,.08,-.02,a=fd(t,q,.12)) if s>0 else 0; m=io(t,q,.8); ava(k,'mak',W/2-L2(260,130,m),1090,150,'happy',WH,CB[1],(1,0)); ava(k,'sofea',W/2+L2(260,130,m),1090,150,'worry' if t<j else 'happy',WH,CB[1],(-1,0))
def lambda_i(D,w):
    """index of the 'Mak' that stands right before the word w"""
    i=-1; W_=[re.sub(r'\W','',z['w']) for z in D.W]
    for a_,b_ in zip(W_,W_[1:]):
        if a_=='Mak': i+=1
        if a_=='Mak' and b_==w: return i
    return 0
def cv48(k,g): c_bg(k,g,1); emit(k,g); headl(k,['KENAPA MAK','ASYIK LUPA','GUNA TELEFON?'],500,'kad',160,(2,)); galeri(k,790,1270,.62,1,15,.08); ava(k,'mak',320,1270,210,'happy',WH,CB[1],(1,0))
# ---------- neon: the like-a-video job ----------
def duit(k,x,y,z,l,c='#2ED573',rot=0): k.lay(x,y,z,rot); shade(k,-210,-60,420,190,24,30,.4); k.rr(-220,-110,440,220,28,c); k.rr(-196,-86,392,172,18); k.st(WH,5,.6); txt(k,0,3,l,110,WH,'D9'); k.end()
def kail(k,x,y,z,t): k.lay(x,y,z,.08*math.sin(t*2)); k.line([(0,-1400),(0,-160)],WH,7,.8); k.circ(0,-150,22,'#C9D2E6'); k.c.new_path(); k.c.move_to(0,-130); k.c.line_to(0,70); k.c.curve_to(0,220,-190,220,-190,70); k.st('#C9D2E6',24); k.poly([(-190,20),(-240,100),(-168,88)],'#C9D2E6'); k.end()
def my49(k,g,t,D):
    P=[0,X_(D,'Dia')-.05,X_(D,'Lepas')-.05,X_(D,'Kemudian')-.05,X_(D,'Duit')-.05,X_(D,'Dah')-.05]; b,u=now(P,t); red=io(t,P[3],.6)*(1-io(t,P[5],.5)); n_bg(k,g,t,mix(mix('#127A4A','#D0143C',red*.9),'#1E5BD8',io(t,P[5],.6)),mix('#BFFFD8','#FFB0A0',red))
    if b==0:
        q=X_(D,'Tekan')-.05; s=D.w('sepuluh')-.2; emit(k,g); headl(k,['KERJA DARI','RUMAH!'],430,'neon',160,(1,),u+.15); v=t-q
        if v>0: z=spr(v,0,.5); k.lay(W/2,900,z); k.rr(-400,-190,800,380,50,'#0D0D17'); k.rr(-400,-190,800,380,50); k.st('#2ED573',5); k.rr(-360,-150,380,300,26,'#2A3358'); k.poly([(-210,-60),(-210,60),(-110,0)],WH); p=1+.18*math.exp(-((t*1.4)%1)*6); k.circ(210,-30,96*p,'#2E8BFF'); icon(k,'hati',210,-26,110*p,WH); txt(k,210,120,'LIKE',64,WH,'D9'); k.end()
        z=spr(t,s,.45); (k.lay(W/2,1190,z),txt(k,0,0,'= RM10',150,'#7CFFB2','D9'),k.end()) if z>0 else 0
    elif b==1:
        q=X_(D,'Betul')-.05; pc=lastX(D,'Dia')-.05 if 0 else D.w('percaya')-.4; emit(k,g); ava(k,'zul',W/2,910,220*spr(u,0,.5),'calm' if t<q else 'happy',WH,CA[1],(0,1) if t<q else (0,0)); z=spr(t,q,.5); duit(k,W/2,440,1.3*z,'+RM10',rot=-.05) if z>0 else txt(k,W/2,480,'cuba dulu...',88,WH,'D7',a=fd(t,P[1]+.1)); tagh(k,W/2,1210,spr(t,pc,.45),'DIA PERCAYA','#127A4A',100,-.03) if t>pc else 0
    elif b==2:
        a=D.w('seratus')-.3; c=X_(D,'Dapat')-.05; e=X_(D,'Seronok')-.05; emit(k,g); headl(k,['DEPOSIT'],380,'neon',130,(),u); z=spr(t,a,.5); duit(k,W/2,600,1.3*z,'RM100','#2E6BFF',-.04) if z>0 else 0; z=spr(t,c+.3,.5); ((k.lay(W/2,770,spr(t,c,.4)),k.poly([(-44,-24),(44,-24),(0,30)],WH),k.end()),duit(k,W/2,975,1.4*z,'RM130','#2ED573',.04)) if t>c else 0; tagh(k,W/2,1230,spr(t,e,.45),'SERONOK KAN?','#127A4A',96,-.03) if t>e else 0
    elif b==3:
        a=D.w('lima')-.2; q=D.w('duit')-.1 if D.w('duit')>P[3] else P[3]+2.5; h=D.w('pulang')-.45; emit(k,g); z=spr(t,a,.5); v=e3(t,h,.9)
        if z>0 and v<1: k.lay(W/2,820-500*v,z*(1-.75*v),.5*v); txt(k,0,0,'RM5,000',205,mix(WH,'#FF5570',v),'D9',c2='#FF8FA6',a=1-v); k.end()
        headl(k,['KEMUDIAN...'],420,'neon',120,(),u) if t<a+.5 else 0; headl(k,['HILANG!'],820,'neon',260,(0,),t-h-.35) if t>h+.35 else 0
    elif b==4:
        q=D.w('umpan')-.3; r=X_(D,'Kerja',1)-.05; w=X_(D,'Bukan')-.05
        if t<r: emit(k,g); m=e3(t,P[4],.7); kail(k,W/2+90,L2(200,900,m),1.25,t); duit(k,W/2-150,1000-L2(700,0,m),.8,'RM10','#2ED573',.08*math.sin(t*2)); headl(k,['UMPAN!'],470,'neon',220,(0,),t-q) if t>q else 0
        else: emit(k,g); kad(k,560,t-r,'betul','Betul: dia bayar KITA','gaji masuk, tanpa deposit','#2ED573',250,sz=66); kad(k,880,t-w,'silang','Palsu: KITA kena bayar','deposit dulu, untung nanti','#FF3355',250,sz=66)
    else:
        bk=D.w('bank')-.4; s=D.w('sembilan')-.1; c=X_(D,'Hantar')-.05; s2=D.w('sembilan',1)-.05; s3=D.w('tujuh')-.05
        if t<s: emit(k,g); headl(k,['DAH TERKENA?'],440,'neon',140,(0,),u); kad(k,640,t-bk,'tel','Telefon bank','minta sekat transaksi','#4FD8FF',250,sz=80)
        elif t<c: n_num(k,g,t-s,[('9',0),('9',s2-s),('7',s3-s)],760,430,'Pusat Respons Scam, 24 jam',s3-s+.2)
        else: emit(k,g); [ava(k,n,330+i*420,820,170*spr(t,c+.1+i*.12,.5),'happy',WH,(CA[1],CB[1])[i]) for i,n in enumerate(('zul','sofea'))]; headl(k,['HANTAR PADA','KAWAN AWAK'],440,'neon',150,(1,),t-c); z=spr(t,c+.4,.5); (k.circ(W/2,1130,92*z,'#2ED573'),icon(k,'hantar',W/2+8,1130,116*z,WH)) if z>0 else 0
def cv49(k,g): n_bg(k,g,1,'#127A4A','#BFFFD8'); emit(k,g); kail(k,W/2+90,1130,1.2,0); duit(k,W/2-140,1230,.85,'RM10','#2ED573',-.06); headl(k,['LIKE VIDEO,','DAPAT RM10?'],470,'neon',170,(1,)); stamp(k,W/2,1500 if 0 else 830,'SCAM!',9,150,'#FF3355')
V9=dict(
 my44=dict(st='garis',cv=cv44,fn=my44g,q=['BERI DIA','1 JAM MINGGU INI'],mu='shafin_sad_piano',sfx=lambda D:[(D.w('hairan')-.25,'pop',.8),(D.w('dua')-.15,'ding',.9),(X_(D,'Sebab'),'swell',1.6,87),(D.w('kunci')-.25,'imp',.7)]+[(X_(D,'Di')+.3+i*.22,'drop',.7) for i in range(3)]+[(X_(D,'Mak',i)-.1,'pop',1+.12*i) for i in range(3)]+[(X_(D,'Dalam'),'swell',2.4,73),(X_(D,'Lima')-.1,'shim',.8),(X_(D,'Malam'),'whoosh',.5),(X_(D,'Satu')-.05,'ding',1.1),(X_(D,'Dia',2),'swell',2.2,98),(D.w('perasan')-.4,'shim')]),
 my45=dict(st='putih',cv=cv45,fn=my45,q=['SIAPA MACAM INI','DI RUMAH AWAK?'],sfx=lambda D:[(.05,'pop'),(X_(D,'Lima')-.1,'ding'),(D.w('berdengkur')-.5,'swell',1.2,65),(X_(D,'Isteri'),'whoosh',.4),(D.w('tutup')-.05,'click'),(X_(D,'Eh')-.08,'err'),(X_(D,'Saya')-.08,'pop'),(D.w('cerita')-.15,'pop',1.1),(X_(D,'Suami',1),'drop',.7),(X_(D,'Pasal')-.1,'pop',.8),(D.w('suka')-.2,'shim',.8)]+[(D.w('dekat')-.2+i*.35,'pop',1+.1*i) for i in range(3)]+[(X_(D,'Ambil'),'whoosh',.5),(X_(D,'Ambil')+1.,'shim')]),
 my46=dict(st='chat',cv=cv46,fn=my46,q=['DISKAUN ITU','JIMAT KE?'],sfx=lambda D:[(.05,'pop'),(D.w('dua')-.2,'shim'),(X_(D,'Wah')-.08,'pop',1.1),(X_(D,'Macam')-.08,'pop'),(X_(D,'Beg'),'whoosh',.5),(X_(D,'Diskaun'),'err'),(D.w('tujuh')-.1,'imp',.6),(D.w('bayar')-.1,'ding')]+tyv(D,X_(D,'Suami',1)+.2,.8,8)+[(X_(D,'Jadi'),'err'),(X_(D,'Kita')-.1,'ding',.9),(X_(D,'Isteri'),'imp',.8),(X_(D,'Malam'),'whoosh'),(D.w('telur')-.35,'err'),(X_(D,'Kalau'),'pop'),(X_(D,'Kalau',1),'pop',.85),(X_(D,'Tapi'),'imp',.5)]),
 my47=dict(st='orb',cv=cv47,fn=my47,q=['TELINGA SUAMI','AWAK MACAM MANA?'],sfx=lambda D:[(D.w('abang')-.1,'pop'),(X_(D,'Tak')-.05,'drop',.6),(X_(D,'Abang')-.08,'pop',1.1),(X_(D,'Tak',1)-.05,'drop',.5),(X_(D,'Abang',1)-.08,'imp',.9),(lastX(D,'Suami'),'drop',.6)]+[(X_(D,'Perlahan')+i*.16,'tick',1.3+.1*(i%3)) for i in range(7)]+[(X_(D,'Dari'),'whoosh'),(X_(D,'Makan')-.1,'imp',.8),(X_(D,'Telinga')+.3,'ding'),(D.w('tapis')-.2,'whoosh',.5),(X_(D,'Suara'),'drop'),(X_(D,'Pergi'),'swell',1.4,131),(D.w('sentuh'),'shim'),(X_(D,'Atau')+.3,'pop')]),
 my48=dict(st='kad',cv=cv48,fn=my48,q=['DAH TELEFON MAK','HARI INI?'],mu='shafin_sad_piano',sfx=lambda D:[(.02,'ding',1.2),(.35,'ding',1.2),(D.w('macam')-.2,'pop'),(X_(D,'Mak',1),'pop',.8),(D.w('semalam')-.15,'click'),(X_(D,'Dah')-.1,'imp',.5),(X_(D,'Minggu'),'whoosh',.5),(X_(D,'Dia'),'pop')]+tyv(D,X_(D,'Penuh'),1.5,14)+[(X_(D,'Rupanya'),'shim'),(D.w('cuma')-.3,'swell',2.,98),(D.w('suara')-.1,'shim',.9),(X_(D,'Kalau'),'err'),(X_(D,'Kadangkadang'),'ding')]),
 my49=dict(st='neon',cv=cv49,fn=my49,q=['KAWAN AWAK','TENGAH CARI KERJA?'],sfx=lambda D:[(.05,'pop'),(X_(D,'Tekan'),'click'),(D.w('sepuluh')-.2,'ding'),(X_(D,'Betul'),'shim'),(D.w('percaya')-.4,'pop'),(D.w('seratus')-.3,'pop',.9),(X_(D,'Dapat')+.3,'ding',1.1),(X_(D,'Seronok'),'pop'),(D.w('lima')-.2,'imp',.8),(D.w('pulang')-.45,'whoosh'),(D.w('pulang')-.1,'err'),(X_(D,'Duit'),'whoosh',.5),(D.w('umpan')-.3,'imp',.8),(X_(D,'Kerja',1),'ding'),(X_(D,'Bukan'),'err'),(D.w('bank')-.4,'pop'),(D.w('sembilan')-.1,'imp',.6),(D.w('sembilan',1)-.05,'imp',.6),(D.w('tujuh')-.05,'imp',.8),(X_(D,'Hantar'),'shim')]),
)
VID={**V3,**V6,**V7,**h8.V8,**V9}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet(v,VID,24) if m=='sh' else render(v,VID))
