# Mon 28 Dec: my32 parcel scam (neon), my33 five more minutes (white), my34 last piece of chicken (line art), my35 plastic bags (cards), my36 Mulu (glass), my37 lent RM50 (chat)
from hari6 import *
import hari6 as h6
from hari1 import *
def Pz(D,*a): return [0]+[D.B[i] for i in range(1,len(D.B)) if i in a]
def SS(D,*ids):
    """scene starts: index of the sentence that opens each clip"""
    return [0]+[D.B[i] for i in ids]
# ---------- neon: the parcel nobody ordered ----------
def botol(k,x,y,z,rot=0): k.lay(x,y,z,rot); shade(k,-70,-150,140,330,40,24,.35); k.rr(-34,-206,68,56,14,'#2A2F45'); k.rr(-70,-160,140,340,46,'#39B8F0'); k.rr(-70,-160,40,340,30,WH,.25); k.rr(-70,-30,140,110,8,WH,.92); txt(k,0,26,'AIR',54,'#1B7FC0','D9'); k.end()
def parcel(k,x,y,z,rot=0,op=0.,lab=1):
    k.lay(x,y,z,rot); shade(k,-250,150,500,60,30,40,.45); k.rr(-240,-150,480,330,18,'#C98F55'); k.grad(-240,-150,480,330,'#D9A468','#A86F3C')
    if op>0: k.poly([(-240,-150),(240,-150),(200,-196),(-200,-196)],'#5E3A1E'); [k.poly([(sg*240,-150),(sg*20*(1-op)+sg*240*op,-150-(0+70*op)),(sg*(60+300*op),-190-60*op),(sg*250,-150)],'#C08850') for sg in (-1,1)]
    else: k.poly([(-240,-150),(240,-150),(206,-196),(-206,-196)],'#E8B77D'); k.rr(-34,-196,68,376,4,'#F0D9A8',.85)
    if lab: k.rr(-206,-60,230,170,14,WH); txt(k,-186,-22,'KEPADA:',28,'#6B7188','D7','lm'); txt(k,-186,18,'Nama anda',36,'#14161F','D8','lm'); [k.rr(-186+i*13,56,(4,8,5,9)[i%4],38,1,'#14161F') for i in range(14)]
    k.end()
def tagh(k,x,y,s,t_,col='#FF3355',sz=100,rot=-.06):
    if s>0: w=tw_(t_,'D9',sz)+90; k.lay(x,y,s,rot); shade(k,-w/2,-sz*.8,w,sz*1.6,sz*.4,26,.4); k.rr(-w/2,-sz*.8,w,sz*1.6,sz*.4,col); txt(k,0,3,t_,sz,WH,'D9'); k.end()
def my32(k,g,t,D):
    P=[0,X_(D,'Mak')-.05,X_(D,'Bila')-.05,X_(D,'Inilah')-.05,X_(D,'Jadi')-.05,X_(D,'Hantar')-.05]; b,u=now(P,t); red=io(t,P[2],.6)*(1-io(t,P[4],.5)); n_bg(k,g,t,mix(mix('#5B22F0','#D0143C',red*.9),'#127A4A',io(t,P[4],.6)*.8),mix('#CDB6FF','#FFB0A0',red))
    if b==0:
        x=D.w('Abang')-.1; y=D.w('enam')-.15; h=e3(t,.05,.45); bn=abs(math.sin(cl((t-.5)/.5)*math.pi))*60; g.glow(W/2,900,520,'#B45CFF',.5); emit(k,g); parcel(k,W/2,960-(1-h)*900-bn,1.35*(1-.08*io(t,x,.4))+.0,.04*math.sin(t*2)); 
        [ktx(k,W/2,440,'DING DONG!',130,t-.35,WH,'D9',c2='#B45CFF')] if t<x else 0
        if t>x: ava(k,'helper',260,460,120*spr(t,x,.5),'talk' if D.amp(t)>.3 else 'calm',WH,'#2E6BFF',(1,1)); pilo(k,680,460,'"Kena bayar ya"',spr(t,x+.4,.45),'#4FD8FF',1,60)
        tagh(k,W/2+60,1230,spr(t,y,.45),'BAYAR RM69','#FF3355',112) if t>y else 0
    elif b==1:
        y=D.w('bayar',1)-.1; m=D.w('mesti')-.1; emit(k,g); ava(k,'mak',W/2,700,210*spr(u,0,.5),'talk' if D.amp(t)>.3 else 'happy',WH,CB[1],(0,1)); pilo(k,W/2,1010,'"Mesti anak yang pesan"',spr(t,m,.45),'#FF7FA2',1,66) if t>m else 0; parcel(k,W/2-250,1240,.52,-.05); v=e3(t,y,.6)
        if t>y: [ (k.lay(W/2+230-440*max(0,v-i*.1),1120+130*v-160*math.sin(v*math.pi)+i*22,1,-.12+i*.08),k.rr(-120,-62,240,124,14,('#2ED573','#24B863')[i%2]),k.circ(0,0,38,WH,.35),txt(k,0,2,'RM',48,WH,'D9'),k.end()) for i in range(3)]; tagh(k,W/2+230,1290,spr(t,y+.5,.4),'DIBAYAR','#2ED573',84,.05)
    elif b==2:
        o=D.w('dalamnya')-.15; s=X_(D,'Tak')-.05; v=e3(t,o,.6)
        if t<s: g.glow(W/2,760,460,'#4FD8FF',.5*v); emit(k,g); botol(k,W/2,880-250*spr(t,o,.6),1.15*v+.01,.10*math.sin(t*3)) if t>o else 0; parcel(k,W/2,1110,1.35,0,v); tagh(k,W/2,400,spr(t,D.w('botol')-.1,.45),'BOTOL AIR JE?!','#5B22F0',112,-.03)
        else:
            emit(k,g); headl(k,['SIAPA PESAN?'],400,'neon',150,(0,),t-s)
            for i,(n,nm) in enumerate((('ayah','Ayah'),('mak','Mak'),('sofea','Kakak'))): q=t-s-.25-i*.3; xx=200+i*340; ava(k,n,xx,760,130*spr(q,0,.45),'shock' if i%2 else 'worry',WH,CB[1] if i else CA[1]); txt(k,xx,950,nm,50,WH,'D7',a=cl(q/.2)); z=spr(q,.3,.4); (k.circ(xx+92,866,48*z,'#FF3355'),icon(k,'silang',xx+92,866,64*z,WH,14)) if z>0 else 0
            tagh(k,W/2,1190,spr(t,s+1.2,.45),'TAK ADA!','#FF3355',130)
    elif b==3:
        n=D.w('nama')-.15; al=D.w('alamat')-.15; r=D.w('sebab')-.05; emit(k,g); headl(k,['SCAM','PARCEL'],480,'neon',230,(1,),t-D.w('scam')+.15) if t<n else 0
        if t>=n: 
            txt(k,W/2,390,'DATA ANDA DI TANGAN MEREKA',60,'#FF8FA6','D8',a=cl((t-n)/.3)); kad(k,480,t-n,'betul','Nama anda','sudah ada','#FF3355'); kad(k,720,t-al,'pin','Alamat anda','sudah ada','#FF3355')
            if t>r: z=spr(t,r,.5); k.lay(W/2,1150,z); glass(k,-440,-130,880,260,56,'#140A14',.95,.3,'#FF3355'); txt(k,0,-44,'Mereka harap orang rumah',58,WH,'D7'); txt(k,0,44,'terus bayar tanpa tanya',58,'#FFD60A','D8'); k.end()
        else: parcel(k,W/2,1080,1.05,.05*math.sin(t*3))
    elif b==4:
        j=D.w('jangan')-.1; to=X_(D,'Tolak')-.1; m=D.w('marah')-.3; emit(k,g); headl(k,['TAK PESAN?'],390,'neon',150,(0,),u); kad(k,520,t-j,'silang','Jangan bayar','walaupun RM69 saja','#FF3355',230,sz=74); kad(k,790,t-to,'betul','Tolak parcel itu','kurier akan pulangkan','#2ED573',230,sz=74); kad(k,1060,t-m,'hati','Jangan marah rider','dia cuma buat kerja','#FF7FA2',230,sz=66)
    else:
        q=X_(D,'Tak',1)-.05; emit(k,g)
        if t<q:
            headl(k,['1 PERATURAN','SEKELUARGA'],400,'neon',140,(0,),t-D.w('Buat' if 0 else 'satu')+.1) if t>D.w('satu')-.1 else txt(k,W/2,440,'GROUP KELUARGA',90,WH,'D9',a=cl(u/.2)); C0=(W/2,960); z=spr(u,.1,.5); k.circ(*C0,96*z,'#2ED573'); icon(k,'hantar',C0[0]+8,C0[1],120*z,WH)
            for i,n in enumerate(('mak','ayah','sofea','aiman','hana')): an=-1.57+i*1.2566+t*.15; v=spr(u,.3+i*.14,.5); xx,yy=C0[0]+300*math.cos(an),C0[1]+300*math.sin(an); k.line([(C0[0]+110*math.cos(an),C0[1]+110*math.sin(an)),(C0[0]+200*math.cos(an),C0[1]+200*math.sin(an))],'#2ED573',8,cl(v)); ava(k,n,xx,yy,82*v,'happy',WH,CB[1] if n in('mak','hana','sofea') else CA[1])
        else: headl(k,['TAK TANYA,','TAK BAYAR'],780,'neon',190,(1,),t-q)
def cv32(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); parcel(k,W/2,1130,1.35,-.04); headl(k,['PARCEL SAMPAI','TAPI TAK','PERNAH PESAN?'],520,'neon',165,(2,)); tagh(k,W/2+200,1330,1,'RM69','#FF3355',120)
# ---------- white: five more minutes ----------
def jam(k,x,y,r,m,s=1.):
    """clock face, m = minutes gone"""
    if s<=0: return
    k.lay(x,y,s); shade(k,-r,-r,2*r,2*r,r,36,.20,28,'#2A2440'); k.circ(0,0,r,WH); k.circ(0,0,r*.93,'#F3F5FB'); [k.line([(r*.80*math.cos(i*.5236),r*.80*math.sin(i*.5236)),(r*.88*math.cos(i*.5236),r*.88*math.sin(i*.5236))],IK,8 if i%3 else 14) for i in range(12)]
    c=k.c; c.new_path(); c.move_to(0,0); c.arc(0,0,r*.72,-1.571,-1.571+6.283*min(1,m/60)); c.close_path(); k.f('#FF7A3C',.30); a=-1.571+6.283*m/60; k.line([(0,0),(r*.40*math.cos(a/12-.9),r*.40*math.sin(a/12-.9))],IK,20); k.line([(0,0),(r*.68*math.cos(a),r*.68*math.sin(a))],'#FF4B1F',14); k.circ(0,0,18,IK); k.end()
def kunci(k,x,y,z,rot): k.lay(x,y,z,rot); k.c.new_path(); k.c.arc(0,-60,46,0,7); k.st('#AEB5CB',16); k.rr(-12,-20,24,130,8,'#AEB5CB'); k.rr(8,60,34,16,4,'#AEB5CB'); k.rr(8,88,26,16,4,'#AEB5CB'); k.rr(-90,-30,64,110,20,'#2A2F45'); k.circ(-58,4,14,'#FF4B1F'); k.end()
def kasut(k,x,y,z,c='#FF5A4A',f=1): k.lay(x,y,z); k.c.scale(f,1); shade(k,-100,20,210,50,20,22,.25,18,'#2A2440'); c2=k.c; c2.new_path(); c2.move_to(-90,-70); c2.line_to(-10,-70); c2.curve_to(10,-20,100,-20,110,34); c2.line_to(-96,34); c2.close_path(); k.f(c); k.rr(-100,28,216,26,12,WH); [k.line([(-2+i*24,-42+i*13),(-30+i*24,-28+i*13)],WH,8) for i in range(3)]; k.end()
def my33(k,g,t,D):
    P=[0,X_(D,'Lima')-.05,X_(D,'Dia')-.05,X_(D,'Empat')-.05,X_(D,'Tapi')-.05,X_(D,'Jadi')-.05]; b,u=now(P,t); C_=['#39B8F0','#FF7FA2','#FFB52E','#B47CFF','#2BB673','#FF7A3C']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        x=D.w('Kunci')-.1; s=D.w('Sayang')-.05; face(k,'aiman',W/2,900,240,'talk' if D.amp(t)>.3 else 'happy',u,'#9FD8E8'); kunci(k,850,1160,1.25*spr(t,x,.45),.25*math.sin(t*7)*math.exp(-max(0,t-x)*.8)) if t>x else 0; wbub(k,W/2,430,'Dah siap belum?',t-s,124) if t>s else stamp(k,W/2,430,'DAH SIAP!',t-D.w('siap')+.1,130,'#2BB673',-.04)
    elif b==1: face(k,'hana',W/2,900,240,'talk',u,'#FFC2D4'); wbub(k,W/2,440,'5 minit lagi!',u,150,'#FF7FA2','#D8437A')
    elif b==2:
        A=[X_(D,'Dia')-.1,X_(D,'Dia',1)-.1,X_(D,'Dia',2)-.1]; m=8*e3(t,A[0]+.2,1.)+12*e3(t,A[1],1.)+20*e3(t,A[2],1.6); jam(k,W/2,590,220,m,spr(u,0,.5)); txt(k,W/2,860,f'{int(m)} minit',96,'#FF4B1F','D9')
        for i,(a,l,mo) in enumerate(zip(A,('Sofa','Kereta','1 episod'),('calm','tired','sad'))): q=t-a; xx=205+i*335; face(k,'aiman',xx,1080,118,mo,q,('#9FD8E8','#C9D2EE','#D9C2F0')[i],(.5,-1)) if q>0 else 0; txt(k,xx,1258,l,58,IK,'D8',a=cl(q/.2)) if q>0 else 0
    elif b==3:
        j=X_(D,'Jom')-.08; z=X_(D,'Kenapa')-.05
        if t<j: headl(k,['40 MINIT','KEMUDIAN...'],760,'putih',200,(0,),u)
        else: face(k,'hana',310,900,205,'talk' if D.amp(t)>.3 else 'happy',t-j,'#FFC2D4',(1,0)); face(k,'aiman',790,900,190,'tired' if t<z+.3 else 'shock',t-j-.05,'#9FD8E8',(-1,0)); wbub(k,W/2,440,'JOM!',t-j,190,'#FF7FA2','#D8437A') if t<z else wbub(k,W/2,440,'Kenapa abang lambat?',t-z,112,'#FF7FA2','#D8437A',mw=760)
    elif b==4:
        R=[('Mandikan anak',15,D.w('mandikan')),('Cari baju anak',10,D.w('cari')),('Siapkan beg',10,D.w('siapkan')),('Diri sendiri',5,D.w('diri'))]; s=spr(u,0,.5); k.lay(W/2,820,s); soft(k,-440,-470,880,960,64,'#FFFFFF','#F3F5FB'); txt(k,-370,-376,'DALAM 40 MINIT ITU',56,'#2BB673','D9','lm'); k.end()
        for i,(l,m,a) in enumerate(R):
            q=spr(t,a-.12,.45); y=590+i*170
            if q>0: c='#FF4B1F' if i==3 else '#2BB673'; k.lay(W/2,y,q); k.rr(-390,-68,780,136,34,mix(WH,c,.12)); k.circ(-326,0,40,c); icon(k,'betul',-326,2,56,WH,14); txt(k,-262,2,l,54,IK,'D8','lm'); txt(k,356,2,f'{m} min',56,c,'D9','rm'); k.end()
        ava(k,'hana',900,390,92*spr(u,.3,.5),'tired',WH,CB[1],(-1,1))
    else:
        q=X_(D,'Tolong')-.1
        if t<q: k.lay(W/2,760,spr(u,0,.5)); k.end(); kereta(k,g,W/2,960,.95,0,0) if 0 else face(k,'aiman',W/2,940,220,'worry',u,'#9FD8E8'); stamp(k,W/2,470,'JANGAN TUNGGU SAJA',t-D.w('jangan')+.1,72) if t>D.w('jangan')-.1 else 0
        else: v=t-q; headl(k,['SARUNGKAN','KASUT ANAK'],480,'putih',165,(1,),v); face(k,'aiman',290,880,175,'happy',v,'#9FD8E8',(1,.6)); face(k,'tariq',780,900,150,'happy',v-.1,'#FFE3A8',(-1,.4)); kasut(k,430,1215-70*abs(math.sin(v*4))*math.exp(-v),1.25*spr(v,.15,.45)); kasut(k,700,1215,1.25*spr(v,.3,.45))
def cv33(k,g): w_bg(k,1,'#FF7FA2'); headl(k,['"LIMA MINIT','LAGI"'],470,'putih',180,(1,)); jam(k,W/2,930,230,40); face(k,'aiman',240,1230,150,'tired',9,'#9FD8E8',(1,-1)); face(k,'hana',840,1230,150,'happy',9,'#FFC2D4',(-1,-1))
# ---------- line art: mother is full ----------
def ayam(k,x,y,z,rot=0,bone=0.,col=GO):
    if z<=0: return
    k.lay(x,y,z,rot)
    if bone<1: P=[(26,50),(-30,30),(-76,-14),(-74,-66),(-26,-92),(24,-66),(44,-10),(44,34),(26,50)]; q=1-bone; pen(k,[(a*q,b*q+(1-q)*30) for a,b in P],1,w=7,col=col,s=300,fill='#1A1406'); pen(k,[(-34*q,-40*q),(-10*q,-64*q)],1,w=5,col=col,s=301)
    pen(k,[(8,30),(44,78)],1,w=9,col=WH,s=302); pen(k,[(44,78),(66,72),(66,92),(50,100),(38,88),(44,78)],1,w=6,s=303,fill='#050608'); (pen(k,[(8,30),(-12,16),(-24,-2),(-6,-8),(6,-24),(18,-6),(8,30)],1,w=6,s=304,fill='#050608') if bone>.6 else 0); k.end()
def pinggan(k,x,y,z=1.,u=1): k.lay(x,y,z); pen(k,[(150*math.cos(i*.3927),34*math.sin(i*.3927)) for i in range(17)],u,w=7,s=310,fill='#0B0D12'); pen(k,[(96*math.cos(i*.3927),18*math.sin(i*.3927)) for i in range(17)],u,w=4,s=311,a=.6); k.end()
def meja(k,y,u=1,x0=110,x1=W-110): pen(k,[(x0,y),(x1,y),(x1,y+34),(x0,y+34),(x0,y)],u,w=8,s=320,sm=0,fill='#050608'); [pen(k,[(x,y+34),(x+d,1300)],u,w=8,s=321+i) for i,(x,d) in enumerate(((x0+70,-20),(x1-70,20)))]
def ibu(k,x,y,s=1.,la=(-60,110),ra=(60,110),face=1,mood=0,u=1,look=0,a=1):
    """mother: headscarf and long baju kurung"""
    k.lay(x,y,s); kw=dict(w=7,a=a); hd=-372; pen(k,[(-34,-300),(-84,-10),(84,-10),(34,-300),(-34,-300)],u,s=330,sm=0,fill='#050608',**kw); pen(k,[(-70,-96),(70,-96)],u,s=331,w=4,a=a*.6)
    for sg,(hx,hy) in ((-1,la),(1,ra)): pen(k,[(sg*30,-280),(sg*30+hx*.5+sg*22,-280+hy*.55),(sg*30+hx,-280+hy)],u,s=332+sg,**kw)
    k.circ(0,hd,66,'#050608',a); pen(k,[(0,hd-74),(-58,hd-46),(-72,hd+14),(-62,hd+66),(-86,hd+118),(0,hd+134),(86,hd+118),(62,hd+66),(72,hd+14),(58,hd-46),(0,hd-74)],u,s=335,fill='#0B0D12',**kw); pen(k,[(46*math.cos(i*.3927),hd+8+50*math.sin(i*.3927)) for i in range(17)],u,s=336,w=5,a=a)
    if u>.8:
        o=face*9+look; bl=(h6.TT[0]%2.7)<.13
        for sg in (-1,1): pen(k,[(o+sg*17-8,hd+6),(o+sg*17,hd+(12 if mood!=2 else -2)),(o+sg*17+8,hd+6)],1,s=337,w=5,j=.4,a=a) if mood==2 or bl else k.circ(o+sg*17,hd+6,6,WH,a)
        c={0:0,1:8,2:12,-1:-8}[mood]; pen(k,[(o-13,hd+28),(o,hd+28+c),(o+13,hd+28)],1,s=338,w=5,j=.4,a=a)
    k.end()
def kata(k,x,y,t_,s,sz=58,tail=-1):
    if s<=0: return
    L=k.wrap(t_,sz,520,'D7'); w=max(tw_(l,'D7',sz) for l in L)+96; h=len(L)*sz*1.22+58; k.lay(x,y,s); pen(k,[(-w/2,-h/2+20),(-w/2+20,-h/2),(w/2-20,-h/2),(w/2,-h/2+20),(w/2,h/2-20),(w/2-20,h/2),(tail*w*.10+30,h/2),(tail*w*.34,h/2+56),(tail*w*.10-30,h/2),(-w/2+20,h/2),(-w/2,h/2-20),(-w/2,-h/2+20)],1,w=6,s=340,sm=0,j=1.2,fill='#0B0D12'); [txt(k,0,(i-(len(L)-1)/2)*sz*1.22,l,sz,WH,'D7') for i,l in enumerate(L)]; k.end()
def hatig(k,x,y,z,u=1,col=GO,fill=None): k.lay(x,y,z); [pen(k,h6.heart(sg),u,w=6/max(z,.3)*.8,s=350+sg,col=col) for sg in (-1,1)]; k.end()
def my34(k,g,t,D):
    h6.TT[0]=t; P=[0,X_(D,'Mak')-.05,X_(D,'Esoknya')-.05,X_(D,'Bila')-.05,X_(D,'Baru')-.05,X_(D,'Kalau')-.05]; b,u=now(P,t); gbgk(k,g,t); en=lambda d=.55,a=0:e3(u,a,d); mj=1010
    if b==0:
        x=D.w('ayam')-.2; n=1 if t<.1 else 1; ibu(k,290,1290,1.12,ra=(70,96),mood=0,look=4); girl(k,820,1290,1.0,la=(-60,60),face=-1,mood=1,look=-4); meja(k,mj); pinggan(k,W/2,mj-24,1.15); z=spr(t,x,.5); g.glow(W/2,mj-110,380,GO,.55*z); ayam(k,W/2,mj-72,1.15*z,.05*math.sin(t*2)); rays(k,W/2,mj-90,150,230,z,16,t=t,a=.7) if z>0 else 0
    elif b==1:
        q=D.w('tolak')-.2; m=io(t,q,1.1); mk=D.w('Makanlah')-.05; x=L2(W/2-60,W/2+90,m); ibu(k,280,1290,1.12,ra=(L2(70,170,m*(1-io(t,mk+.4,.5))),70),mood=1,look=6); girl(k,840,1290,1.0,la=(-70,56),face=-1,mood=1 if m>.5 else 0,look=-6); meja(k,mj); g.glow(x,mj-100,340,GO,.5); pinggan(k,x,mj-24,1.15); ayam(k,x,mj-72,1.15); kata(k,430,560,'Makanlah.' if t<X_(D,'Mak',1)-.1 else 'Mak dah kenyang.',spr(t,mk,.4) if t<X_(D,'Mak',1)-.1 else spr(t,X_(D,'Mak',1)-.1,.4),76)
    elif b==2:
        l=X_(D,'Lusa')-.05; a=X_(D,'Anak')-.05
        if t<a:
            d=t-(D.B and P[2] if t<l else l); m=io(d,.15,.7); ibu(k,280,1290,1.12,ra=(L2(70,150,m),70),mood=1,look=6); girl(k,840,1290,1.0,la=(-70,56),face=-1,mood=1,look=-6); meja(k,mj); x=L2(W/2-90,W/2+90,m); g.glow(x,mj-100,320,GO,.45); pinggan(k,x,mj-24,1.15); ayam(k,x,mj-72,1.15); s=spr(d,0,.4); k.lay(W/2,480,s,-.03); pen(k,[(-170,-90),(170,-90),(170,100),(-170,100),(-170,-90)],1,w=7,s=360,sm=0,fill='#0B0D12'); pen(k,[(-170,-40),(170,-40)],1,w=6,s=361,col=GO); txt(k,0,34,'ESOK' if t<l else 'LUSA',84,WH,'D9'); k.end()
        else:
            girl(k,W/2,1290,1.25,mood=0,look=0,la=(-60,112),ra=(60,20)); ground(k,1290); z=spr(t,a+.3,.5); k.lay(W/2+40,560,z); pen(k,[(230*math.cos(i*.3927)*(1+.06*(i%2)),150*math.sin(i*.3927)*(1+.08*(i%2))) for i in range(17)],1,w=7,s=370,fill='#0B0D12'); ayam(k,0,0,1.15); q=e3(t,D.w('tak',0)-.1 if D.w('tak',0)>a else a+1.2,.35); pen(k,[(-110,-100),(110,100)],q,w=13,s=371,col='#FF6B5E'); pen(k,[(110,-100),(-110,100)],cl(q*2-1),w=13,s=372,col='#FF6B5E'); k.end(); [k.circ(W/2+50+i*12,755+i*34,18-i*4,WH,.8) for i in range(3)] if z>.5 else 0
    elif b==3:
        q=X_(D,'Mak',2)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Mak'])>2 else P[3]+2.6; q=max(q,P[3]+1.5); l=D.w('licin')-.9; bn=io(t,l,.9); n=en(.7); pen(k,[(W/2,190),(W/2,330)],n,w=6,s=380); pen(k,[(W/2-120,430),(W/2-70,330),(W/2+70,330),(W/2+120,430),(W/2-120,430)],n,w=7,s=381,col=GO); g.glow(W/2,520,520,GO,.38*n); ibu(k,290,1290,1.12,ra=(96,40+26*math.sin(t*5)*(t<l+.8)) if t>q else (70,90),mood=1 if t<l+.8 else 2,look=5); girl(k,810,1290,1.18,la=(-60,60),face=-1,mood=1,look=-5,pig=0); meja(k,mj)
        for i,xx in enumerate((445,W/2+110)): pinggan(k,xx,mj-20,.72); 
        ayam(k,445,mj-58,.72,0,bn if t>q else 0); ayam(k,W/2+110,mj-58,.72); 
        kata(k,430,560,'Sedapnya!',spr(t,l+.8,.4),76) if t>l+.8 else 0
    elif b==4:
        a=X_(D,'Mak',3)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Mak'])>3 else P[4]+1.1; c=D.w('cuma')-.2; m=io(t,c,1.1); ibu(k,280,1290,1.12,ra=(L2(-30,130,m),L2(40,60,m)),mood=1 if m>.2 else 0,look=6); girl(k,840,1290,1.0,la=(-70,56),face=-1,mood=0 if m<.6 else 1,look=-6); meja(k,mj); pinggan(k,330,mj-24,.85) if 0 else 0; x=L2(W/2-60,W/2+100,m); g.glow(x,mj-100,330,GO,.3+.3*m); pinggan(k,x,mj-24,1.15); ayam(k,x,mj-72,1.15); s=spr(t,a,.5); hatig(k,W/2,560,1.35*s*(1+.05*math.sin(t*5)),1) if s>0 else 0; g.glow(W/2,560,420,GO,.5*s)
    else:
        q=X_(D,'Kalau',1)-.05; m=io(t,q,.6)
        if t<q: ibu(k,330,1290,1.12,ra=(76,70),mood=2,look=5); girl(k,760,1290,1.18,la=(-70,66),face=-1,mood=2,pig=0); meja(k,mj); [ (pinggan(k,xx,mj-20,.72),ayam(k,xx,mj-58,.72)) for xx in (460,W/2+100)]; hatig(k,W/2,520,1.0*spr(u,.4,.5)*(1+.05*math.sin(t*5))); g.glow(W/2,620,560,GO,.5)
        else: g.glow(W/2,430,560,GO,.65*m); rays(k,W/2,400,70,230,m,14,t=t); ring_(k,W/2,400,40,u=m,w=7,col=GO,s=395); ground(k,1290); girl(k,W/2,1290,1.45,la=(-6,-34),ra=(6,-34),mood=2,pig=0); [k.circ(W/2+170*math.sin(i*2.4+t*.5),1000-((t*60+i*90)%520),4,GO,.7) for i in range(9)]
def my34g(k,g,t,D): my34(k,g,t,D); emit(k,g)
def cv34(k,g): h6.TT[0]=1; gbgk(k,g,1.); g.glow(W/2,900,420,GO,.6); ibu(k,280,1330,1.12,ra=(150,70),mood=1,look=6); girl(k,840,1330,1.0,la=(-70,56),face=-1,mood=1,look=-6); meja(k,1050); pinggan(k,W/2+60,1026,1.15); ayam(k,W/2+60,978,1.2); emit(k,g); headl(k,['"MAK','DAH KENYANG"'],450,'garis',180,(1,))
# ---------- cards: a bag full of bags ----------
BC=('#FF5A4A','#39B8F0','#FFB52E','#55D187','#B47CFF')
def sos(k,x,y,z,rot=0,c='#E0402F'): k.lay(x,y,z,rot); k.rr(-52,-74,104,148,10,c); k.rr(-52,-74,104,20,4,mix(c,'#000000',.25)); k.rr(-52,54,104,20,4,mix(c,'#000000',.25)); k.ell(0,0,38,42,WH,.92); txt(k,0,2,'SOS',34,c,'D9'); k.end()
def getah(k,x,y,r,c,rot=0): k.lay(x,y,1,rot); k.c.save(); k.c.scale(1,.62); k.c.new_path(); k.c.arc(0,0,r,0,7); k.c.restore(); k.st(mix(c,'#000000',.3),17); k.c.save(); k.c.scale(1,.62); k.c.new_path(); k.c.arc(0,-4,r,0,7); k.c.restore(); k.st(c,12); k.end()
def tub(k,x,y,z,lab,c,ry=0.): k.lay(x,y,z*max(.02,1)); w=abs(math.cos(ry)); shade(k,-230,120,460,60,30,36,.4); c2=k.c; c2.save(); c2.new_path(); c2.move_to(-240,-130); c2.line_to(240,-130); c2.line_to(196,150); c2.curve_to(180,172,-180,172,-196,150); c2.close_path(); k.f('#F4F6FB'); c2.restore(); k.ell(0,-130,240,46,'#DDE3F0'); k.ell(0,-128,214,36,c); k.lay(0,34,1); k.c.scale(max(.03,w),1); k.rr(-160,-56,320,112,24,c); txt(k,0,3,lab,60,WH,'D9'); k.end(); k.end()
def my35(k,g,t,D):
    P=[0,X_(D,'Beg')-.05,X_(D,'Getah')-.05,X_(D,'Bekas')-.05,X_(D,'Kita')-.05,X_(D,'Satu')-.05]; b,u=now(P,t); c_bg(k,g,t,col=mix('#7BE03C','#FFB52E',io(t,P[2],.5)*(1-io(t,P[4],.5)))); g.glow(W/2,820,520,'#7BE03C',.25); emit(k,g)
    if b==0:
        x=D.w('Dalamnya')-.1; q=D.w('penuh')-.1; s=spr(t,.02,.6); z=3.3*s*(1+.04*math.sin(t*3)+.10*spr(t,q,.5)); 
        if t>x:
            for i in range(14): v=t-x-i*.09; 
            for i in range(9):
                v=spr(t,x+i*.10,.45); xx=W/2-190+(i%3)*190; yy=1060-(i//3)*150; bagp(k,xx,yy+6*math.sin(t*5+i),1.05*v,BC[i%5],.2*math.sin(i*2.3+t*2)) if v>0 else 0
        bagp(k,W/2,900,z,'#F4F6FB' if 0 else '#FF5A4A',.02*math.sin(t*2)) if t<x else (k.c.save(),bagp(k,W/2,900,z,'#D94236',.0),k.c.restore(),[bagp(k,W/2-170+(i%3)*170,1060-(i//3)*160+8*math.sin(t*5+i),1.0*spr(t,x+i*.12,.45),BC[(i+1)%5],.2*math.sin(i*2.3+t*2)) for i in range(9) if t>x+i*.12])
        headl(k,['BEG DALAM BEG'],390,'kad',120,(0,),t-q) if t>q else 0
    elif b==1:
        A=[(X_(D,'Beg')-.1,'Beg pasar malam','ada lubang sikit'),(X_(D,'Beg',1)-.1,'Beg kedai runcit','masih elok'),(X_(D,'Nanti')-.1,'Nanti boleh guna','entah bila')]
        for i,(a,p,q) in enumerate(A):
            s=spr(t,a,.55); on=1 if t>a+.55 else 0
            if s>0: warp(k,c_row('kotak' if i<2 else 'betul',p,q,'SIMPAN' if i<2 else '',on,t*1.5),W/2+(1-s)*700,620+i*250,1.0,-.22,.12-.05*i,-.02,a=cl((t-a+.05)/.12))
        headl(k,['SIMPAN DULU!'],390,'kad',130,(0,),u-.2)
    elif b==2:
        s=X_(D,'Sos')-.1
        if t<s: [getah(k,W/2+230*math.cos(i*2.4)*(.3+.7*((i*37)%10)/10),900-i*7+130*math.sin(i*2.4)*((i*53)%10)/10-(1-e3(u,i*.05,.35))*900,96+(i*31)%50,('#E0402F','#FFD23F','#55D187','#39B8F0')[i%4],i*.7) for i in range(26) if u>i*.05]; headl(k,['GETAH?','SIMPAN!'],480,'kad',150,(1,),u-.3)
        else:
            v=t-s; n=int(24*cl(v/1.5)); k.lay(W/2,930,spr(v,0,.5)); k.rr(-420,-270,840,560,30,'#5A3B22'); k.rr(-390,-240,780,500,20,'#2E1C0E'); [sos(k,-310+(i%6)*124+((i*7)%5)*4,-150+(i//6)*118-(1-e3(v,i*.06,.25))*500,.95,.25*math.sin(i*1.9),('#E0402F','#C22F22','#E8562F')[i%3]) for i in range(n)]; k.rr(-440,230,880,120,24,'#A8703F'); k.circ(0,290,20,'#5A3B22'); k.end(); headl(k,['1 LACI PENUH!'],440,'kad',130,(0,),t-D.w('laci')+.2) if t>D.w('laci')-.2 else 0
    elif b==3:
        q=D.w('sambal')-.35; l=X_(D,'Tudungnya')-.1; v=io(t,q,.6); f=v<.5; tub(k,W/2,960,1.55*spr(u,0,.5),'TOMYAM' if f else 'SAMBAL','#FF7A3C' if f else '#D0143C',math.pi*v)
        if t<l: pilo(k,W/2,450,'dulu: tomyam' if f else 'sekarang: sambal',spr(t,P[3]+.2 if f else q+.35,.4),'#FF7A3C' if f else '#FF5A4A',1,74)
        else: r=t-l; an=r*3; k.lay(W/2+330*math.sin(r*1.6)*cl(r),660-40*abs(math.sin(r*2.2)),.8,an*.12); k.ell(0,0,250,64,'#5C7FC0'); k.ell(0,-8,250,62,'#8FB2EE'); k.ell(0,-8,200,44,'#79A0E2'); k.end(); headl(k,['TUDUNG','MANA?'],400,'kad',140,(1,),r) if r>.2 else 0
    elif b==4:
        q=D.w('mak')-.15; m=D.w('membazir')-.5
        if t<q: [ava(k,n,230+i*310,820+20*math.sin(t*6+i),140*spr(u,i*.1,.45),'happy',WH,CA[1] if i%2 else CB[1]) for i,n in enumerate(('hana','aiman','sofea'))]; ktx(k,W/2,480,'HAHAHA!',170,u,'#D8FFB8','D9')
        else: ava(k,'mak',330,860,180*spr(t,q,.5),'happy',WH,CB[1],(1,0)); ava(k,'ayah',750,860,180*spr(t,q+.15,.5),'happy',WH,CA[1],(-1,0)); z=spr(t,q+.4,.5)*(1+.05*math.sin(t*6)); k.lay(W/2,1120,z); icon(k,'hati',0,0,170,'#FF5A6E'); k.end(); headl(k,['TAK SUKA','MEMBAZIR'],470,'kad',160,(1,),t-m) if t>m else 0
    else:
        s=D.w('sepuluh')-.6; r=X_(D,'Di',1)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Di'])>1 else D.end-2.4; n=1+int(9*cl((t-s)/1.0)) if t>s else 1
        if t<r: bagp(k,W/2,930,2.7*spr(u,0,.5)*(1+.06*math.sin(n*3.14+t*6)),BC[n%5],.05*math.sin(t*4)); k.lay(W/2,440,1+.12*max(0,1-((t-s)%.11)/.11)*(s<t<s+1)); txt(k,0,0,f'{n}x',230,'#D8FFB8','D9',c2='#4FA52B'); k.end()
        else: v=t-r; headl(k,['DI MANA?'],420,'kad',170,(0,),v); [(kad(k,560+i*230,v-.25-i*.22,ic,a,'',('#7BE03C','#FFB52E','#39B8F0')[i])) for i,(ic,a) in enumerate((('kotak','Bawah sinki'),('tong','Belakang pintu'),('betul','Dalam laci dapur')))]
def cv35(k,g): c_bg(k,g,1); g.glow(W/2,1000,560,'#7BE03C',.35); emit(k,g); bagp(k,W/2,1060,3.2,'#D94236'); [bagp(k,W/2-170+(i%3)*170,1220-(i//3)*160,1.0,BC[(i+1)%5],.2*math.sin(i*2.3)) for i in range(9)]; headl(k,['BEG PLASTIK','DALAM BEG PLASTIK'],440,'kad',150,(1,))
# ---------- glass: Mulu ----------
def gua():
    w,h=WW,HH; Y,X=np.mgrid[0:h,0:w].astype(np.float32); im=vg(w,h,[(0,'#7CC4F2'),(.26,'#BFE6F8'),(.42,'#E6F6D0'),(1,'#7FB85A')])
    for bs,am,sd,c1,c2 in ((900,90,3,'#7DB27A','#CFEBA0'),(1040,110,5,'#3F8A4A','#A8DB62'),(1200,90,8,'#1F6630','#6FBF45')):
        tp=ridge(w,bs,am,sd,.5,420)+(fbm(w,8,40,8,sd+9,4,.6)[4]-.5)*70; n=fbm(w,h,40,34,sd+20,5,.65); m=np.clip((Y-tp[None])/4,0,1); l=np.clip(.55+(n-.5)*2.4-(Y-tp[None])/700,0,1)[...,None]; im=over(im,rgb(c1)*(1-l)+rgb(c2)*l,m)
    d=np.hypot((X-760)/250,(Y-560)/300); im+=np.exp(-d**1.6)[...,None]*rgb('#FFF6D0')*.18
    a=np.arctan2(Y-900,X-750); r=np.hypot((X-750)/430,(Y-880)/560); ed=1+(fbm(w,h,190,170,41,5,.6)-.5)*.55+.05*np.sin(a*3+1); rk=np.clip((r-ed)*14,0,1); tx=fbm(w,h,120,60,51,6,.62); st=fbm(w,h,34,260,57,5,.6); lt=np.clip(1.25-(r-ed)*1.25,0,1)*np.clip((tx*.6+st*.6-.28)*1.9,0,1); rock=rgb('#0B0F16')*(1-lt[...,None])+rgb('#8B7A62')*lt[...,None]; rim=np.exp(-np.clip(r-ed,0,9)*16)[...,None]*rgb('#FFE9B0')*.35; im=over(im,rock+rim*lt[...,None],rk)
    fl=np.clip((Y-1420-(fbm(w,8,220,8,61,5,.6)[4]-.5)[None]*150)/30,0,1); f2=np.clip(1.0-(Y-1420)/620,0,1)*np.clip((fbm(w,h,90,30,63,5,.65)-.25)*1.8,0,1)*np.exp(-((X-750)/520)**2); im=over(im,rgb('#0A0D12')*(1-f2[...,None])+rgb('#A8956E')*f2[...,None],fl)
    for i in range(5): an=-.35+i*.17; dd=np.abs((X-760)*math.cos(an)-(Y-420)*math.sin(an)); im+=(np.exp(-(dd/38)**2)*np.clip((Y-500)/500,0,1)*np.clip(1-(Y-900)/800,0,1)*.13)[...,None]*rgb('#FFF3C8')
    return im
def senja():
    w,h=WW,HH; Y,X=np.mgrid[0:h,0:w].astype(np.float32); im=vg(w,h,[(0,'#26357F'),(.25,'#7A5BB5'),(.45,'#F0869A'),(.58,'#FFC27A'),(.66,'#FFE9B0'),(1,'#FFE9B0')]); c=fbm(w,h,620,130,75,6,.58); im=over(im,rgb('#FFB59A'),np.clip((c-.53)*5,0,1)*np.clip(Y/900,0,1)*.7)
    xs=np.arange(w); tp=1180-620*np.clip((xs-820)/520,0,1)**.75+(fbm(w,8,120,8,81,6,.6)[4]-.5)*170; m=np.clip((Y-tp[None])/3,0,1); n=fbm(w,h,60,170,83,6,.62); l=np.clip(.25+(n-.42)*2-(Y-tp[None])/1500,0,1)[...,None]; im=over(im,rgb('#2A2147')*(1-l)+rgb('#A56A78')*l,m)
    e=np.hypot((X-1130)/120,(Y-1010)/95)+(fbm(w,h,70,70,85,4)-.5)*.5; im=over(im,rgb('#0C0818'),np.clip((1-e)*8,0,1))
    for bs,am,sd,c1,c2 in ((1270,80,87,'#1C2A45','#56607F'),(1420,90,89,'#0D1B26','#2E4A4A')):
        tp=ridge(w,bs,am,sd,.5,400)+(fbm(w,8,36,8,sd+3,4,.62)[4]-.5)*90; n=fbm(w,h,36,30,sd+5,5,.65); l=np.clip(.3+(n-.45)*2-(Y-tp[None])/500,0,1)[...,None]; im=over(im,rgb(c1)*(1-l)+rgb(c2)*l,np.clip((Y-tp[None])/4,0,1))
    return im
for _n,_f in (('gua',gua),('senja',senja)):
    if not os.path.exists(f'land_{_n}.npy'): np.save(f'land_{_n}.npy',(np.clip(_f(),0,1)[...,::-1]*255).astype(np.uint8))
def jet(k,x,y,z,rot=0,a=1):
    k.lay(x,y,z,rot); c=k.c; c.new_path(); c.move_to(0,-100); c.curve_to(16,-90,16,-40,16,-26); c.line_to(104,34); c.line_to(104,52); c.line_to(16,26); c.line_to(12,72); c.line_to(40,94); c.line_to(40,106); c.line_to(0,96); c.line_to(-40,106); c.line_to(-40,94); c.line_to(-12,72); c.line_to(-16,26); c.line_to(-104,52); c.line_to(-104,34); c.line_to(-16,-26); c.curve_to(-16,-40,-16,-90,0,-100); c.close_path(); k.f(WH,a); k.rr(-5,-84,10,14,4,'#2E6BFF',a); k.end()
def kelawar(k,t,x0,y0,n=520,on=1.,z=1.):
    """a ribbon of bats that leaves the cave and winds through the sky"""
    for i in range(int(n*on)):
        r=random.Random(i); p=(r.random()+t*.085)%1; an=p*7.2+.6; R=60+330*p; x=x0-900*p+R*.55*math.sin(an+t*.5)+(r.random()-.5)*(26+110*p); y=y0-760*p+R*.42*math.cos(an*1.2+t*.35)+(r.random()-.5)*(22+90*p); s=(5+9*p)*z*(.7+.6*r.random()); f=math.sin(t*16+i)*.7
        k.line([(x-s,y-s*f),(x,y),(x+s,y-s*f)],'#140C22',2.6+1.6*p,.9)
def gelap(k,a): k.c.rectangle(0,0,W,H); k.f('#06101C',a); k.gl=.42
def my36(k,g,t,D):
    P=[0,X_(D,'Ini')-.05,D.B[3]-.0 if 0 else X_(D,'Tak')-.05,X_(D,'Bila')-.05,X_(D,'Mulu',1)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Mulu'])>1 else X_(D,'Mulu')-.05,X_(D,'Cantiknya')-.05]; b,u=now(P,t)
    if b in (0,1,2,5): k_land(k,'gua',1.02+.012*t if b<3 else 1.1+.02*u,750+30*math.sin(t*.25),960,0,.0 if b in(0,5) else .55*io(u,0,.4))
    if b in (0,1,2,5): gelap(k,(.20,.42,.42,0,0,.34)[b])
    else: k_land(k,'senja',1.05+.01*(t-P[3]),860-40*io(t,P[3],6),1040,0,0 if b==3 else .5*io(u,0,.4))
    [k.circ((i*173+t*14*(1+i%3))%W,(i*311-t*18)%1400,2.4+i%3,'#FFF3C8',.35) for i in range(26)] if b<3 or b==5 else 0
    if b==0:
        x=D.w('empat')-.2; n=46*cl((t-x)/2.2) if t>x else 0
        for i in range(40):
            if i<n: v=e3(n-i,0,5); jet(k,150+(i%8)*111+(i//8%2)*0,610+(i//8)*150+(1-v)*300,.46*spr((n-i)/20,0,.35)+.001,.06*math.sin(t+i),.95)
        kaca(k,W/2-330,330,660,170,80,cl((t-x)/.2),dark=.25) if t>x else 0; txt(k,W/2,416,f'{min(40,int(n))} JUMBO JET',88,WH,'D9') if t>x else 0
    elif b==1: l_pin(k,0,470,0,'Dewan Sarawak','Mulu, Sarawak',u,.05,(('panjang 600 m',D.w('Antara')-P[1]-.1),('lebar 415 m',D.w('paling')-P[1]-.1)),sz=80)
    elif b==2:
        q=D.w('tiga')-.15; l_pin(k,0,380,0,'Gua Rusa','Taman Negara Mulu',u,.05)
        if t>q: v=3*e3(t,q,1.1); kaca(k,120,800,840,420,90,cl((t-q)/.2),dark=.28); txt(k,W/2,960,f'{v:.0f} JUTA',210,WH,'D9',c2='#FFE14A'); txt(k,W/2,1120,'ekor kelawar',76,'#FFF3C8','D7')
    elif b==3: kelawar(k,t-P[3]+2,820,900,560,cl(u/1.2)); 
    elif b==4:
        s=spr(u,.05,.6); kelawar(k,t-P[3]+2,820,900,300,1,.9); k.lay(W/2,760,s); k.c.translate(-W/2,-760); kaca(k,120,480,840,560,90,1,dark=.30); k.circ(W/2,630,86,'#0E7F5A'); icon(k,'betul',W/2,632,130,WH,13); txt(k,W/2,800,'TAPAK WARISAN DUNIA',68,WH,'D9'); txt(k,W/2,912,'UNESCO  ·  sejak 2000',62,'#FFE14A','D7'); k.end()
    else: l_ask(k,t-D.w('Kalau')+.1,'Nak ajak siapa?',620,btn='Jawab') if t>D.w('Kalau')-.1 else headl(k,['CANTIKNYA','MALAYSIA'],640,'kaca',190,(1,),u)
    emit(k,g,1.1,.8)
def cv36(k,g): k_land(k,'gua',1.04,750,960); gelap(k,.36); [jet(k,250+(i%4)*195,860+(i//4)*200,.8,0) for i in range(8)]; emit(k,g,1.1,.8); headl(k,['GUA INI BOLEH MUAT','40 KAPAL TERBANG?'],540,'kaca',165,(1,))
def bg36(k,g,t): k_land(k,'gua',1.08,750,960); gelap(k,.45); emit(k,g,1.1,.8)
# ---------- chat: the RM50 ----------
def foto(k,x,y,z,kind,cap,rot=0):
    if z<=0: return
    k.lay(x,y,z,rot); shade(k,-210,-260,420,520,34,34,.4); k.rr(-210,-260,420,520,34,WH); k.c.save(); k.rr(-186,-236,372,372,22); k.c.clip(); k.grad(-186,-236,372,372,*(('#FFB06A','#C9582E') if kind=='kopi' else ('#6FB7FF','#2C52C9'))); 
    if kind=='kopi': k.rr(-70,-130,140,230,26,'#F4EFE6'); k.rr(-82,-150,164,34,14,'#5A3B22'); k.rr(-70,-40,140,80,2,'#8A5A34'); k.circ(0,0,24,WH)
    else: kasut(k,-10,-30,1.45,'#FF3B5C')
    k.c.restore(); txt(k,-180,186,cap,44,'#14161F','D7','lm'); icon(k,'hati',160,188,56,'#FF3B5C'); k.end()
def my37(k,g,t,D):
    P=[0,X_(D,'Jumaat',1)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Jumaat'])>1 else D.B[2],X_(D,'Lepas')-.05,X_(D,'Yang')-.05,X_(D,'Cuba')-.05,X_(D,'Dan')-.05]; b,u=now(P,t); bad=io(t,P[1],.6)*(1-io(t,P[4],.5)); h_bg(k,g,t,.7*bad); emit(k,g)
    if b==0: j=X_(D,'Jumaat')-.1; h_msg(k,g,0,520,'zul','Bro, boleh pinjam RM50?',t-.1,-1,92,.9,'talk' if D.amp(t)>.3 else 'happy',mw=600); h_msg(k,g,0,965,'zul','Jumaat nanti aku bayar',t-j,-1,80,.8,'happy',mw=600) if t>j else 0; h_head(k,t,'zul','Kawan Baik','dalam talian',9,mood='happy')
    elif b==1:
        q=D.w('senyap')-.1; r=X_(D,'Kita')-.05
        if t<q: s=spr(u,0,.5); k.lay(W/2,780,s,-.03); shade(k,-280,-290,560,600,50,40,.4); k.rr(-280,-290,560,600,50,WH); k.rr(-280,-290,560,170,50,'#FF5C8A'); k.rr(-280,-180,560,60,1,'#FF5C8A'); txt(k,0,-200,'HARI INI',72,WH,'D9'); txt(k,0,90,'JUMAAT',112,'#14161F','D9'); k.end()
        else:
            h_msg(k,g,0,520,'zul','Jumaat nanti aku bayar',9,-1,72,0,'calm',mw=600); txt(k,W/2,820,'...senyap...',84,'#AEB6D4','D7',a=cl((t-q)/.3)*(1-cl((t-r)/.2))); h_head(k,t,'zul','Kawan Baik','dilihat 2 jam lalu',9)
            if t>r: tx='Bro, RM50 tu...'; v=t-r; n=int(len(tx)*cl(v/.7)) if v<1.1 else int(len(tx)*(1-cl((v-1.1)/.5))); k.lay(W/2,1150,spr(v,0,.4)); k.rr(-440,-76,880,152,76,'#1B2240'); k.rr(-440,-76,880,152,76); k.st(WH,3,.25); txt(k,-380,2,tx[:n],66,WH,'D6','lm') if n else txt(k,-380,2,'Taip mesej',60,'#6A7396','D5','lm'); k.rr(-374+tw_(tx[:n],'D6',66),-36,6,72,2,'#FF5C8A') if t%.6<.35 else 0; k.end(); ava(k,'aiman',860,960,92*spr(v,.2,.4),'worry',WH,CA[1],(-1,1))
    elif b==2: a=D.w('gambar')-.1; c=D.w('kasut')-.1; ktx(k,460,430,'Status Kawan Baik',74,u,WH,'D8'); foto(k,330,840,1.05*spr(t,a,.5),'kopi','Kopi RM18',-.06+.02*math.sin(t*2)); foto(k,770,930,1.05*spr(t,c,.5),'kasut','Kasut baru!',.06+.02*math.sin(t*2)); ava(k,'aiman',900,430,78*spr(u,.2,.4),'shock' if t>c else 'worry',WH,CA[1],(-.6,1))
    elif b==3:
        r=X_(D,'Yang',1)-.05
        for i,(n,a,l1,l2,c_,mo) in enumerate((('zul',P[3],'YANG HUTANG','relaks saja',('#2BB6A0','#0E6E8C'),'happy'),('aiman',r,'YANG BAGI PINJAM','rasa bersalah nak minta',('#FF5470','#8A1F5C'),'worry'))):
            s=spr(t,a,.5); y=600+i*440
            if s>0: k.lay(W/2,y,s); shade(k,-460,-180,920,360,60,36,.4); k.c.save(); k.rr(-460,-180,920,360,60); k.c.clip(); k.grad(-460,-180,920,360,*c_); k.c.restore(); ava(k,n,-300,0+6*math.sin(t*(2 if i==0 else 14)),118,mo,WH,c_[1]); txt(k,-150,-46,l1,62 if i==0 else 54,WH,'D9','lm'); txt(k,-150,40,l2,56 if i==0 else 46,WH,'D6','lm',.9); k.end()
    elif b==4:
        m=X_(D,'Bro',1)-.05 if len([1 for z in D.W if re.sub(r'\W','',z['w'])=='Bro'])>1 else P[4]+1.2; h_msg(k,g,0,520,'aiman','Bro, yang RM50 hari itu, boleh bagi bila senang?',t-m,1,76,1.4,'happy',mw=600,tick=2 if t>m+1.6 else 0,fc=(-1,0)) if t>m else headl(k,['CUBA CAKAP','MACAM INI'],760,'chat',150,(1,),u); r=m+1.8
        h_msg(k,g,0,980,'zul','Eh sorry bro, lupa!',t-r,-1,82,.4,'shock',mw=600) if t>r else 0; h_head(k,t,'zul','Kawan Baik','dalam talian',9,typing=m+1.3<t<r) if t>m else 0
        pilo(k,W/2,1270,'+ RM50 diterima',spr(t,r+.55,.4),'#2ED573',1,70) if t>r+.55 else 0
    else:
        q=X_(D,'Duit')-.05; w_=X_(D,'Kawan')-.05
        y=D.w('bayar',1)-.15 if P[5]<D.w('bayar',1)<q else P[5]+1.2
        if t<y: headl(k,['KALAU KITA','YANG PINJAM...'],740,'chat',150,(),u)
        elif t<q: headl(k,['BAYAR','SEBELUM DIA','TANYA'],740,'chat',185,(1,),t-y)
        else: v=t-q; k.lay(W/2,540,spr(v,0,.5)); k.rr(-230,-90,460,180,40,'#2ED573'); txt(k,0,3,'RM50',130,WH,'D9'); k.end(); txt(k,W/2,690,'boleh dicari',62,'#AEB6D4','D6',a=cl(v/.3)); z=t-w_; (ava(k,'aiman',340,970,150*spr(z,0,.5),'happy',WH,CA[1],(1,0)),ava(k,'zul',740,970,150*spr(z,.1,.5),'happy',WH,CB[1],(-1,0)),k.lay(W/2,970,spr(z,.3,.5)*(1+.06*math.sin(t*6))+.001),icon(k,'hati',0,0,120,'#FF3B5C'),k.end(),txt(k,W/2,1210,'susah nak ganti',72,'#FFD60A','D8',a=cl((z-.5)/.3))) if z>0 else 0
def cv37(k,g): h_bg(k,g,1,.5); emit(k,g); headl(k,['KAWAN PINJAM','RM50...'],470,'chat',165,(1,)); h_msg(k,g,0,760,'zul','Jumaat nanti aku bayar',9,-1,100,0,'happy',mw=620); ava(k,'aiman',820,1230,170,'worry',WH,CA[1],(-1,-1))
V7=dict(
 my32=dict(st='neon',cv=cv32,fn=my32,q=['TAK TANYA,','TAK BAYAR'],sfx=lambda D:[(.45,'imp',.8),(.4,'ding',1),(.7,'ding',.8),(D.w('Abang')-.1,'pop'),(D.w('enam')-.15,'imp',.7),(D.w('mesti')-.1,'pop'),(D.w('bayar',1)-.1,'whoosh'),(D.w('bayar',1)+.4,'ding'),(D.w('dalamnya')-.15,'whoosh'),(D.w('botol')-.1,'pop',.8)]+[(X_(D,'Tak')+.5+i*.3,'err') for i in range(3)]+[(D.w('scam')-.1,'imp',.9),(D.w('nama')-.15,'pop'),(D.w('alamat')-.15,'pop',1.1),(D.w('jangan')-.1,'err'),(X_(D,'Tolak')-.1,'ding'),(D.w('marah')-.3,'shim',.8),(X_(D,'Hantar'),'whoosh'),(X_(D,'Tak',1),'imp',.8)]),
 my33=dict(st='putih',cv=cv33,fn=my33,q=['BERAPA LAMA','AWAK TUNGGU?'],sfx=lambda D:[(D.w('siap')-.1,'pop'),(D.w('Kunci')-.1,'shim',1.3),(D.w('Sayang')-.05,'pop',.9),(X_(D,'Lima')-.05,'pop',1.2)]+tyv(D,X_(D,'Dia')+.1,5.5,22)+[(X_(D,'Empat')-.05,'imp',.8),(X_(D,'Jom')-.08,'pop',1.2),(X_(D,'Kenapa')-.05,'err'),(X_(D,'Tapi')-.05,'whoosh'),(D.w('mandikan')-.1,'ding',.9),(D.w('cari')-.1,'ding',1.),(D.w('siapkan')-.1,'ding',1.1),(D.w('diri')-.1,'pop'),(D.w('jangan')-.1,'imp',.5),(X_(D,'Tolong')-.1,'shim')]),
 my34=dict(st='garis',cv=cv34,fn=my34g,q=['MAK','DAH MAKAN?'],mu='shafin_sad_piano',sfx=lambda D:[(D.w('ayam')-.2,'shim',.8),(D.w('tolak')-.2,'whoosh',.4),(D.w('Makanlah')-.05,'pop',.8),(X_(D,'Mak',1)-.1,'pop',.9),(X_(D,'Esoknya')-.05,'pop',.8),(X_(D,'Lusa')-.05,'pop',.8),(X_(D,'Anak')+.3,'drop',.8),(X_(D,'Bila'),'swell',2.,98),(D.w('licin'),'ding',.9),(X_(D,'Baru'),'swell',1.8,73),(D.w('cuma')-.2,'shim',.9),(X_(D,'Kalau'),'shim',.8),(X_(D,'Kalau',1),'swell',2.4,131)]),
 my35=dict(st='kad',cv=cv35,fn=my35,q=['BEG PLASTIK AWAK','DI MANA?'],sfx=lambda D:[(.05,'whoosh')]+[(D.w('Dalamnya')-.1+i*.12,'pop',.8+.06*i) for i in range(9)]+[(X_(D,'Beg')-.1,'whoosh',.5),(X_(D,'Beg')+.45,'click'),(X_(D,'Beg',1)-.1,'whoosh',.5),(X_(D,'Beg',1)+.45,'click'),(X_(D,'Nanti')-.1,'ding')]+[(X_(D,'Getah')+i*.12,'drop',.9+.05*(i%4)) for i in range(9)]+tyv(D,X_(D,'Sos'),1.5,16)+[(D.w('laci')-.2,'imp',.5),(D.w('sambal')-.35,'whoosh'),(X_(D,'Tudungnya')-.1,'err'),(X_(D,'Kita'),'pop',1.2),(D.w('mak')-.15,'shim'),(D.w('membazir')-.5,'imp',.5),(X_(D,'Satu')-.05,'pop')]+tyv(D,D.w('sepuluh')-.6,1.,9)),
 my36=dict(st='kaca',cv=cv36,fn=my36,bg=bg36,q=['NAK AJAK','SIAPA?'],sfx=lambda D:[(0,'swell',1.8,98)]+tyv(D,D.w('empat')-.1,2.,30)+[(X_(D,'Ini'),'shim'),(D.w('Antara')-.1,'pop'),(D.w('paling')-.1,'pop',1.1),(X_(D,'Tak'),'shim',.9),(D.w('tiga')-.15,'imp',.6),(X_(D,'Bila'),'swell',2.6,73),(D.w('keluar')-.2,'whoosh'),(X_(D,'Cantiknya'),'shim',1.1),(D.w('Kalau'),'pop')]),
 my37=dict(st='chat',cv=cv37,fn=my37,q=['PERNAH KENA','MACAM INI?'],sfx=lambda D:[(.05,'pop'),(X_(D,'Jumaat')-.1,'pop',1.1),(X_(D,'Jumaat',1)-.05,'imp',.5),(D.w('senyap')-.1,'err')]+tyv(D,X_(D,'Kita'),.7,9)+[(D.w('Minum')-.1,'click'),(D.w('kasut')-.1,'click'),(X_(D,'Yang')-.05,'pop'),(X_(D,'Yang',1)-.05,'pop',.8)]+tyv(D,X_(D,'Bro',1),1.4,20)+[(X_(D,'Bro',1)+1.75,'pop',1.1),(X_(D,'Bro',1)+2.3,'ding'),(D.w('sebelum')-.1,'imp',.5),(X_(D,'Duit'),'ding',1.1),(X_(D,'Kawan'),'shim')]),
)
VID={**V3,**V6,**V7}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet(v,VID,24) if m=='sh' else render(v,VID))
