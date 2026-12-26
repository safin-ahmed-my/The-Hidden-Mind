from hari2 import *
# ---------- neon: money that "came by mistake" ----------
def baki(k,g,y,val,u,plus=9e9,label='Baki akaun'):
    s=.86+.14*spr(u,0,.5); q=io(u,plus,.3); k.lay(W/2,y+190,s); g.lay(W/2,y+190,s); k.c.translate(-W/2,-y-190); g.c.translate(-W/2,-y-190); glass(k,90,y,900,380,54,'#0D0D17',.94); comet(k,g,90,y,900,380,54,u,(mix(CY1,'#2ED573',q),PU),.34); emit(k,g,grain=0); txt(k,154,y+84,label,50,'#A9AEC4','D5','lm'); txt(k,W/2,y+226,f'RM {val:,.2f}',140,WH,'D7',c2=mix('#BFEFFF','#7CFFB0',q)); k.end(); g.end()
def my21(k,g,t,D):
    a=D.w('Lepas'); b=D.w('Jangan'); c=D.w('Jangan',1); d=D.w('Kalau'); e=D.w('Talian'); red=io(t,a-.1,.4)*(1-io(t,c-.1,.4)); n_bg(k,g,t,mix('#5B22F0','#D0143C',red*.85),mix('#CDB6FF','#FFB0A0',red)); emit(k,g)
    if t<a-.05:
        x=D.w('lima')-.05; v=320+500*io(t,x,.8); baki(k,g,640,v,t,x); z=spr(t,x+.1,.5); q=e3(t,x+.1,.9)
        if t>x+.1: k.lay(W/2,500-30*q,z); g.glow(W/2,480,300,'#2ED573',.6); k.rr(-280,-82,560,164,82,'#123A22'); k.rr(-280,-82,560,164,82); k.st('#2ED573',5); txt(k,0,2,'+ RM 500.00',84,'#9CFFC0','D8'); k.end(); emit(k,g,grain=0)
        w_=D.w('akaun'); txt(k,W/2,1130,'daripada siapa?',64,'#C9CFEA','D6',a=cl((t-w_)/.3))
    elif t<b-.05:
        u=t-a+.05; nphone(k,g,W/2,690,.88*spr(u,0,.5),u,1,0,t); pilo(k,330,1120,'"Tersalah hantar"',spr(t,D.w('tersalah')-.1,.45),'#FF7FA2',1,58); pilo(k,690,1250,'"Pulangkan SEKARANG"',spr(t,D.w('pulangkan')-.1,.45)*(1+.03*math.sin(t*16)),'#FF3355',1,58)
    elif t<c-.05:
        u=t-b+.05; x=D.w('perangkap')-.15; s=spr(u,.05,.55); sh=math.sin(t*66)*13*max(0,1-(t-x)/.4) if t>x else 0; k.lay(W/2+sh,860,s); glass(k,-420,-240,840,480,60,'#0D0D17',.95,.3); txt(k,-350,-150,'Pindah wang',56,'#A9AEC4','D5','lm'); txt(k,-350,-30,'RM 500.00',130,WH,'D8','lm'); k.rr(-350,90,700,110,55,mix('#5B22F0','#5A5F78',io(t,x,.2))); txt(k,0,146,'Hantar sekarang',58,WH,'D7'); k.end(); headl(k,['JANGAN!'],470,'neon',190,(0,),u)
        if t>x: z=spr(t,x,.4); k.lay(W/2,870,z*1.0,-.12); k.rr(-400,-100,800,200,44,'#FF2B4A'); k.rr(-388,-88,776,176,36); k.st(WH,5,.8); txt(k,0,4,'PERANGKAP',138,WH,'D9'); k.end()
    elif t<d-.05:
        R=[('silang','Jangan guna duit itu','bukan duit anda',c,'#FF3355'),('tel','Telefon bank anda','nombor di belakang kad',D.w('Telefon'),CY1),('betul','Biar bank uruskan','jangan pulangkan sendiri',D.w('biar'),'#2ED573')]; headl(k,['BUAT 3 INI'],360,'neon',140,(0,),t-c)
        for i,(ic,p,q,a_,col) in enumerate(R):
            s=spr(t,a_-.1,.5); v=cl((t-a_+.1)/.2)
            if v>0: y=520+i*236-50*(1-s); glass(k,80,y,920,204,52,mix('#0D0D17',col,.10),.95*v,.35,col); comet(k,g,80,y,920,204,52,t-a_,(col,PU),.34,a=.8*v); k.rr(118,y+42,120,120,36,col,v); icon(k,ic,178,y+102,82,WH,11); txt(k,276,y+74,p,60,WH,'D7','lm',v); txt(k,276,y+142,q,42,'#A9AEC4','D5','lm',v)
        emit(k,g,grain=0)
    elif t<e-.05:
        x=D.w('letak'); off=io(t,x,.15); nphone(k,g,W/2,720,.92*spr(t-d+.05,0,.5),t,1,off,t); q=1-off
        for i,(tx,w_) in enumerate((('Cepat!','paksa'),('Saya lapor polis!','ugut'))): pilo(k,(300,720)[i],(1170,1290)[i],tx,spr(t,D.w(w_)-.1,.45)*(q if q>.05 else 0),'#FF3355',1,60)
        if off>.5: z=spr(t,x+.1,.45); k.lay(W/2,1230,z); k.rr(-300,-76,600,152,76,'#2ED573'); txt(k,0,2,'LETAK SAHAJA',74,'#06210F','D9'); k.end()
    else: n_num(k,g,t,[('9',D.w('sembilan')),('9',D.w('sembilan',1)),('7',D.w('tujuh'))],sub='Pusat Respons Scam, 24 jam',subat=D.w('tujuh')+.3)
def cv21(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); baki(k,g,1080,820,9,0); headl(k,['RM500 MASUK','AKAUN ANDA?','JANGAN PULANGKAN!'],540,'neon',170,(2,)); k.lay(W/2,960,1,-.05); k.rr(-280,-82,560,164,82,'#123A22'); k.rr(-280,-82,560,164,82); k.st('#2ED573',6); txt(k,0,2,'+ RM 500.00',88,'#9CFFC0','D8'); k.end()
# ---------- white: went out for eggs ----------
def telur(k,x,y,z=1,rot=0,a=1): k.lay(x,y,z,rot); shade(k,-70,20,140,80,40,22,.25,30,'#2A2440'); k.ell(0,0,78,100,'#F3D3AE'); k.ell(-6,-8,66,86,'#FBE6CB'); k.ell(-26,-38,16,24,WH,.8); k.end()
def roti(k,x,y,z=1,rot=0): k.lay(x,y,z,rot); shade(k,-130,-40,260,130,40,24,.25,26,'#2A2440'); k.rr(-140,-80,280,170,60,'#C9803A'); k.rr(-128,-70,256,120,50,'#E6A65C'); [k.line([(-70+i*70,-52),(-96+i*70,-8)],'#F8D9A6',13) for i in range(3)]; k.rr(-140,20,280,56,12,'#FFFFFF',.9); txt(k,0,49,'ROTI',48,'#C9562B','D9'); k.end()
def biskut(k,x,y,z=1,rot=0): k.lay(x,y,z,rot); shade(k,-100,-60,200,180,30,24,.25,26,'#2A2440'); k.rr(-106,-110,212,230,26,'#7A45D0'); k.rr(-106,-110,212,70,26,'#9C6BEA'); txt(k,0,-74,'BISKUT',44,WH,'D9'); k.circ(0,34,62,'#D99A4E'); [k.circ(26*math.cos(i*1.26),34+26*math.sin(i*1.26),9,'#6B3F18') for i in range(5)]; k.circ(0,34,9,'#6B3F18'); k.end()
def sabun(k,x,y,z=1,rot=0): k.lay(x,y,z,rot); shade(k,-80,-90,160,200,30,24,.25,26,'#2A2440'); k.rr(-34,-150,68,50,12,'#1B7FC0'); k.rr(-84,-106,168,226,44,'#39B8F0'); k.rr(-66,-40,132,110,20,WH,.95); txt(k,0,16,'SABUN',38,'#1B7FC0','D9'); k.circ(-44,-76,10,WH,.7); k.end()
def bakul(k,x,y,z,front=0):
    k.lay(x,y,z); c=k.c
    if not front: shade(k,-300,110,600,80,40,36,.3,40,'#2A2440'); c.new_path(); c.arc(0,-60,250,3.3,6.12); k.st('#C22B20',26); k.rr(-330,-80,660,90,30,'#8E1C14')
    else:
        c.new_path(); c.move_to(-330,-50); c.line_to(330,-50); c.line_to(270,210); c.curve_to(262,236,-262,236,-270,210); c.close_path(); k.f('#E8362F'); k.rr(-346,-84,692,60,30,'#FF5A4A')
        for i in range(7): k.rr(-250+i*76,14,40,150,16,'#B5241C')
    k.end()
def my22(k,g,t,D):
    P=[0,D.w('Nampak'),D.w('Sampai'),D.w('Balik'),D.w('Lain')]; b=max(i for i,x in enumerate(P) if t>=x-.05 or i==0); u=t-P[b]+.05; C_=['#FFB52E','#39B8F0','#FF7FA2','#B47CFF','#2BB673']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        x=D.w('Beli'); face(k,'zul',W/2,790,200,'talk' if D.amp(t)>.3 else 'happy',u,'#9FD8E8'); wbub(k,W/2,420,'Sekejap je!',t-D.w('sekejap')+.1,110) if t<x-.05 else wbub(k,W/2,400,'Telur SAHAJA',t-x+.05,116,'#3FD08A','#17915A')
        if t>x: telur(k,W/2+(0),1170+10*math.sin(t*3),1.25*spr(t,D.w('telur')-.15,.5),.08*math.sin(t*2.4))
    elif b==1:
        A=[('roti',roti,D.w('roti'),-150,0),('biskut',biskut,D.w('biskut'),20,-40),('sabun',sabun,D.w('sabun'),160,0),('sabun',sabun,D.w('ambil',2),90,-60)]; bakul(k,W/2,1020,1.15*spr(u,0,.5))
        for i,(n,fn,a_,dx,dy) in enumerate(A):
            v=t-a_+.1
            if v>0: q=e3(v,0,.3); f=io(v,.38,.35); yy=560+(930+dy-560)*f; xx=W/2+dx*f; k.c.save(); fn(k,xx,yy,(1.25*spr(v,0,.4))*(1-.22*f),.12*math.sin(t*3+i)*(1-f)+(-.2,.1,.18,-.1)[i]*f); k.c.restore()
        bakul(k,W/2,1020,1.15*spr(u,0,.5),1)
        x=D.w('promosi') if D.w('promosi') else 0; z=spr(t,x-.1,.45) if t>x-.1 else 0
        if z>0: k.lay(860,440,z,.12+.04*math.sin(t*8)); k.circ(0,0,130,'#FF2B4A'); txt(k,0,-22,'BELI 2',56,WH,'D9'); txt(k,0,38,'JIMAT!',50,'#FFE14A','D9'); k.end()
    elif b==2:
        x=D.w('jumlahnya'); y=D.w('tujuh'); v=78*io(t,y-.1,.8); k.lay(W/2,820,spr(u,0,.5)); soft(k,-330,-390,660,800,30,'#FFFFFF','#F3F5FB'); txt(k,0,-320,'RESIT',70,IK,'D9'); L=[('Roti','8.90'),('Biskut','12.50'),('Sabun x2','31.80'),('Lain-lain','24.80')]
        for i,(p,q) in enumerate(L):
            a=cl((u-.2-i*.17)/.12); txt(k,-270,-216+i*84,p,52,'#4A5068','D6','lm',a); txt(k,270,-216+i*84,q,52,'#4A5068','D6','rm',a)
        k.line([(-280,128),(280,128)],'#C9CEDD',5); txt(k,-270,210,'JUMLAH',58,IK,'D9','lm'); k.end()
        if t>y-.1: z=1+.5*(1-e5(t,y-.1,.4)); k.lay(W/2,1140,z,-.05); k.rr(-280,-96,560,192,50,'#FF4B1F'); txt(k,0,4,f'RM {v:,.0f}',160,WH,'D9'); k.end()
    elif b==3:
        x=D.w('Telurnya'); face(k,'hana',300,820,180,'calm' if t<x else 'talk' if D.amp(t)>.3 else 'calm',u,'#FFC2D4',(1,0)); face(k,'zul',790,820,180,'happy' if t<x+.4 else 'sad',u-.1,'#9FD8E8',(-1,0) if t<x+.4 else (0,1)); wbub(k,420,480,'Telurnya mana?',t-x+.05,112,'#FF7FA2','#D8437A')
        if t>x+.75: z=t-x-.75; telur(k,790+30*math.sin(z*5),1120,.0001+spr(z,0,.4)*.9); (k.lay(790,1120,spr(z,.1,.4)),icon(k,'silang',0,0,260,'#FF2B4A',12),k.end())
    else:
        x=D.w('Kalau'); k.lay(W/2,790,spr(u,0,.5),-.03); soft(k,-340,-330,680,680,34,'#FFF8D8','#FFEBA0'); [k.circ(-250+i*100,-330,16,'#C9CEDD') for i in range(6)]; txt(k,0,-240,'SENARAI',84,IK,'D9')
        for i,(p,a_) in enumerate((('Telur',D.w('tulis')),('Telur',D.w('senarai')),('Telur!!',D.w('dulu')))): a=cl((t-a_)/.15); y=-110+i*140; k.rr(-270,y-40,80,80,20); k.st('#2BB673',8,a); icon(k,'betul',-230,y,76*spr(t,a_+.1,.4)+.01,'#2BB673',16); txt(k,-150,y,p,92,IK,'D8','lm',a)
        k.end()
        if t>x: z=spr(t,D.w('kedai')-.1,.5); k.lay(W/2,1240,z); k.rr(-420,-70,840,140,50,'#FF4B1F'); txt(k,0,2,'JANGAN IKUT KEDAI',78,WH,'D9'); k.end()
def cv22(k,g): w_bg(k,1,'#FFB52E'); bakul(k,W/2,1370,1.15); roti(k,400,1230,1.05,-.2); biskut(k,560,1180,1.0,.05); sabun(k,720,1230,1.0,.18); bakul(k,W/2,1370,1.15,1); headl(k,['BELI TELUR JE.','BALIK RM78!'],500,'putih',170,(1,)); telur(k,W/2,880,1.5,.1); k.lay(W/2,880,1); icon(k,'silang',0,0,330,'#FF2B4A',11); k.end()
# ---------- chat: "ikut awaklah" ----------
def my23(k,g,t,D):
    a=D.w('Nasi'); b=D.w('Habis'); c=D.w('Mungkin'); d=D.w('Jadi'); bad=io(t,a,.4)*(1-io(t,c-.1,.4)); h_bg(k,g,t,.7*bad); emit(k,g)
    if t<b-.05:
        i_=D.w('ikut'); h_=D.w('nak'); sc=e3(t,a-.35,.5)*0
        k.c.save(); k.c.rectangle(0,428,W,1000); k.c.clip()
        if t<a-.15:
            q=1-io(t,a-.4,.22); (h_dots(k,t,560,t-.1,1,'aiman','happy') if t<h_-.05 else 0); k.c.translate(0,-900*(1-q)); h_msg(k,g,0,560,'aiman','Nak makan apa?',t-h_+.05,1,82,.4,'happy',fc=(0,0)); h_dots(k,t,860,t-D.w('Isteri'),-1,'hana','calm') if D.w('Isteri')<t<i_-.05 else 0; h_msg(k,g,0,860,'hana','Ikut awaklah',t-i_+.05,-1,92,.3,'happy',fc=(1,0))
        else:
            R=[('Nasi ayam?',D.w('Nasi')),('Tak nak',D.w('Tak')),('Burger?',D.w('Burger')),('Tak nak',D.w('Tak',1)),('Mi goreng?',D.w('Mi')),('Semalam dah makan',D.w('Semalam'))]
            for j,(tx,at) in enumerate(R): s=-1 if j%2 else 1; h_msg(k,g,0,448+j*158,'hana' if j%2 else 'aiman',tx,t-at+.08,s,62,0,('calm' if j<5 else 'happy') if j%2 else ('happy','calm','tired')[j//2],fc=(1,0) if j%2 else (-1,0),sh=math.sin(t*60)*9*max(0,1-(t-at)/.35) if j%2 and t>at else 0)
        k.c.restore(); h_head(k,t,'hana','Sayang','dalam talian',t+.4,typing=D.w('Isteri')<t<i_,mood='calm')
    elif t<c-.05:
        u=t-b+.05; x=D.w('Ikut'); h_msg(k,g,0,520,'aiman','Habis tu, nak makan apa?',u,1,80,.7,'tired',mw=620); z=t-x+.05
        if z>0: k.lay(W/2,1080,1+.03*math.sin(t*9)); ww=tw_('Ikut awaklah','D9',118)+90; s=spr(z,0,.45); k.lay(0,0,s); k.rr(-ww/2,-110,ww,220,60,'#D8437A'); k.rr(-ww/2+8,-102,ww-16,204,54); k.st(WH,5,.6); txt(k,0,2,'Ikut awaklah',118,WH,'D9'); k.end(); k.end(); ava(k,'hana',W/2,900,92*s,'happy',WH,CB[1])
    elif t<d-.05:
        u=t-c+.05; x=D.w('penat')-.15; lv=1-.85*io(t,x,1.6); ava(k,'hana',W/2,760,190*spr(u,0,.5),'calm' if t<x else 'tired',WH,CB[1])
        for i,(tx,px,py) in enumerate((('Anak pakai baju apa?',330,440),('Bil mana dulu?',800,540),('Kerja mana siap dulu?',360,1050),('Nak masak apa?',800,960))): pilo(k,px+8*math.sin(t*2+i),py+8*math.cos(t*1.7+i),tx,spr(u,.35+i*.32,.45),'#FF7FA2',1,48)
        k.lay(W/2,1230,spr(u,.1,.5)); k.rr(-200,-52,400,104,30,'#10121E',.9); k.rr(-200,-52,400,104,30); k.st(WH,6,.8); k.rr(208,-22,18,44,8,WH,.8); k.rr(-186,-38,372*lv,76,20,mix('#FF3355','#2ED573',lv)); k.end()
    else:
        u=t-d+.05; x=D.w('Bagi'); n1=D.w('Nasi',1); n2=D.w('tomyam')
        if t<x-.05: s=spr(u,.05,.5); k.lay(W/2,800,s); k.rr(-430,-120,860,240,60,'#FFFFFF',.10); k.rr(-430,-120,860,240,60); k.st(WH,3,.35); txt(k,0,2,'Nak makan apa?',104,WH,'D8'); k.end(); z=spr(t,D.w('soalan')-.1,.4); (k.lay(W/2,800,z),icon(k,'silang',0,0,420,'#FF3355',9),k.end()) if z>0 else 0
        else:
            headl(k,['2 PILIHAN SAJA'],430,'chat',130,(0,),t-x)
            for i,(tx,at,cl_,ic) in enumerate((('NASI AYAM',n1,CA,0),('TOMYAM',n2,('#FFB03A','#E8561F'),1))):
                s=spr(t,x+.25+i*.18,.5); on=spr(t,at-.05,.4) if t>at-.05 else 0; y=740+i*330; k.lay(W/2,y,s*(1+.08*on)); shade(k,-420,-130,840,260,64,34,.4); k.c.save(); k.rr(-420,-130,840,260,64); k.c.clip(); k.grad(-420,-130,840,260,*cl_); k.c.restore(); (k.rr(-416,-126,832,252,60),k.st('#FFD60A',10)) if on>.3 else 0; k.lay(-316,0,1); icon(k,'mangkuk',0,0,140,WH,9); k.end(); txt(k,70,2,tx,96,WH,'D9'); k.end()
def cv23(k,g): h_bg(k,g,1,.35); emit(k,g); headl(k,['"NAK MAKAN','APA?"'],430,'chat',178); h_msg(k,g,0,680,'hana','Ikut awaklah',9,-1,104,0,'happy',mw=760); h_msg(k,g,0,960,'aiman','Nasi ayam?',9,1,84,0,'happy'); h_msg(k,g,0,1200,'hana','Tak nak',9,-1,130,0,'calm')
# ---------- card: RM5 a day ----------
def my24(k,g,t,D):
    a=D.w('Tapi'); b=D.w('Setahun'); c=D.w('Bukan'); d=D.w('Cuba'); red=io(t,b,.5)*(1-io(t,c-.1,.3)); c_bg(k,g,t,col=mix('#7BE03C','#E0402F',red))
    if t<a-.05: c_num(k,g,t,5*e5(t,.05,.5),620,430,sub='sehari',z0=.8+.2*spr(t,0,.6)); s=spr(t,.35,.6); warp(k,c_row('kopi','Kopi & jajan','setiap hari','RM5',0,t*1.5),W/2+(1-s)*600,1100,.99,-.28,.14+.05*math.sin(t),-.03,a=cl((t-.35)/.15)); (txt(k,W/2,1270,'"tak ada apa-apa"',62,'#C9DCC2','D6',a=cl((t-D.w('Rasa'))/.3)))
    elif t<b-.05:
        emit(k,g); m=D.w('Sebulan'); headl(k,['RM5 x HARI'],380,'kad',120,(0,),t-a)
        for i,(p,q,btn,at) in enumerate((('Seminggu','7 hari','RM35',D.w('seminggu')),('Sebulan','30 hari','RM150',m))):
            s=spr(t,at-.05,.6)
            if s>0: c_beam(k,g,t-at-.1,-40,640+i*300,W+40,620+i*300,.5); warp(k,c_row('kopi',p,q,btn,1 if t>at+.6 else 0,t*1.5),W/2+(1-s)*700,660+i*300,1.0,-.26,.14-.04*i,-.03,a=cl((t-at+.05)/.12),mb=-60*(1-cl((t-at)/.25)))
        emit(k,g,grain=0)
    elif t<c-.05:
        u=t-b+.05; x=D.w('seribu')-.1; c_num(k,g,u,150+1675*io(t,x,1.5),530,270,red=red,sub='setahun',z0=1+.03*math.sin(t*2)); V=[min(1,(i+1)/6)*io(t,x+i*.2,.5) for i in range(6)]; c_bars(k,g,t,u,V,['Feb','Apr','Jun','Ogos','Okt','Dis'],y=1035,red=3)
    elif t<d-.05:
        u=t-c+.05; emit(k,g); x=D.w('Cuma'); s=spr(u,0,.55)
        k.lay(W/2,640,s); g.glow(W/2,640,360,'#7BE03C',.5); k.circ(0,0,190,'#13260F'); k.c.new_path(); k.c.arc(0,0,190,0,7); k.st(LI,7,.8); icon(k,'kopi',0,8,250,'#D8FFB8',7); k.end(); emit(k,g,grain=0)
        if t<x-.05: z=spr(t,D.w('boleh')-.1,.45); k.lay(W/2+170,490,z); k.circ(0,0,74,LI); icon(k,'betul',0,0,104,'#0B110B',14); k.end(); txt(k,W/2,950,'Kopi? Boleh.',104,WH,'D8',a=cl(u/.3))
        else: headl(k,['KE MANA','DUIT PERGI?'],1040,'kad',150,(1,),t-x)
    else:
        u=t-d+.05; emit(k,g); x=D.w('tunggu'); y=D.w('Kalau'); p=io(t,x,max(.5,y-x-.1)); s=spr(u,0,.5)
        if t<y-.05:
            k.lay(W/2,780,s); k.circ(0,0,300,'#0C130C',.95); k.c.new_path(); k.c.arc(0,0,300,0,7); k.st(WH,16,.12); k.c.new_path(); k.c.arc(0,0,300,-math.pi/2,-math.pi/2+2*math.pi*(1-p)+.001); k.st(LI,24); r=int(600*(1-p)); txt(k,0,-10,f'{r//60:02d}:{r%60:02d}',190,'#D8FFB8','D8'); txt(k,0,130,'tunggu dulu',56,'#A9C2A0','D6'); k.end(); headl(k,['PERATURAN 10 MINIT'],380,'kad',96,(0,),t-x) if t>x-.02 else headl(k,['CUBA 7 HARI'],380,'kad',130,(0,),u)
        else: z=D.w('belilah'); headl(k,['MASIH NAK?'],660,'kad',150,(),t-y); (headl(k,['BELILAH!'],900,'kad',210,(0,),t-z) if t>z-.02 else 0)
def cv24(k,g): c_bg(k,g,1,col='#E0402F'); emit(k,g); headl(k,['RM5 SEHARI','= RM1,825','SETAHUN?!'],580,'kad',180,(1,)); warp(k,c_row('kopi','Kopi & jajan','setiap hari','RM5',0,1),W/2,1090,1.04,-.28,.16,-.04); warp(k,c_row('kopi','Kopi & jajan','365 hari','RM1,825',0,2,red=1),W/2,1330,1.04,-.28,.12,-.04)
# ---------- neon: learning after school ----------
def buku(k,g,x,y,z,t,flip=0.):
    """open book with turning pages"""
    k.lay(x,y,z); g.lay(x,y,z); g.glow(0,-60,420,CY1,.55); g.glow(0,-20,260,PU,.5); g.end(); k.end(); emit(k,k.g_,grain=0); k.lay(x,y,z); shade(k,-390,90,780,90,40,40,.5); c=k.c
    for s in(-1,1):
        for i in range(3): c.new_path(); c.move_to(0,-120+i*12); c.curve_to(s*130,-190+i*12,s*280,-170+i*12,s*370,-130+i*12); c.line_to(s*370,130+i*14); c.curve_to(s*280,90+i*14,s*130,80+i*14,0,150+i*12); c.close_path(); k.f(mix('#F6F4FF','#B9B2DA',(2-i)*.35) if i==2 else '#5B22F0' if i==0 else '#D8D2F2')
        for j in range(6): yy=-84+j*34; c.new_path(); c.move_to(s*54,yy+6); c.curve_to(s*140,yy-34,s*240,yy-34,s*320,yy-8); k.st('#8C86A8',7,.55)
    if flip>0:
        p=flip%1; a=math.pi*p; wx=math.cos(a)*370; hh=-90*math.sin(a); c.new_path(); c.move_to(0,-96); c.curve_to(wx*.35,-166+hh,wx*.75,-146+hh,wx,-106+hh); c.line_to(wx,154+hh*.6); c.curve_to(wx*.75,114+hh*.6,wx*.35,104+hh*.6,0,174); c.close_path(); k.f('#FFFFFF',.96); k.st('#C9C2EA',3) if 0 else 0
    k.line([(0,-98),(0,172)],'#8C86A8',5,.7); k.end()
def my25(k,g,t,D):
    a=D.w('Sekolah'); b=D.w('Contohnya'); c=D.w('Baca'); d=D.w('Tak',0) if False else D.w('kira')-.2; n_bg(k,g,t,'#5B22F0','#CDB6FF')
    if t<a-.05:
        emit(k,g); x=D.w('bukan')-.05; headl(k,['HABIS SEKOLAH'],560,'neon',130,(),t); s=spr(t,.15,.55); glass(k,W/2-200*s,680,400*s,250*s,30,'#1A1530',.95,.4,CY1) if s>.05 else 0; (txt(k,W/2,680+90*s,'SIJIL',84*s,WH,'D9'),icon(k,'betul',W/2,680+180*s,90*s,'#2ED573',13)) if s>.3 else 0
        if t>x: q=t-x; headl(k,['BUKAN HABIS','BELAJAR'],1140,'neon',140,(1,),q)
    elif t<b-.05:
        emit(k,g)
        for i,(p,q,ic,at,col) in enumerate((('Sijil','sekolah yang bagi','betul',D.w('sijil'),'#2ED573'),('Rasa ingin tahu','kita jaga sendiri','cari',D.w('ingin')-.2,CY1))):
            s=spr(t,(a if i==0 else at)-.05,.55); v=cl((t-(a if i==0 else at)+.05)/.2)
            if v>0: y=480+i*390; k.lay(W/2,y+150,s); g.lay(W/2,y+150,s); k.c.translate(-W/2,-y-150); g.c.translate(-W/2,-y-150); glass(k,80,y,920,300,60,mix('#0D0D17',col,.10),.95*v,.35,col); comet(k,g,80,y,920,300,60,t-at,(col,PU),.36,a=.9*v); emit(k,g,grain=0); k.circ(214,y+150,92,col,v); icon(k,ic,214,y+150,124,'#0B0B14',11); txt(k,344,y+112,p,82,WH,'D8','lm',v); txt(k,344,y+206,q,52,'#A9AEC4','D5','lm',v); k.end(); g.end()
    elif t<c-.05:
        u=t-b+.05; x=D.w('Kalau'); r=D.w('minit')
        n_search(k,g,t,u,'paip sinki bocor',max(1.5,D.w('Cari')-b+.3),430,1.0,max(.9,D.w('Cari')-b-.2)); n_rows(k,g,t-r+.1,[('betul','Tutup injap air dulu','langkah pertama'),('betul','Periksa getah paip','getah boleh haus'),('betul','Bila perlu tukang paip','kalau masih bocor')],660,0,9e9,.22) if t>r-.1 else 0
        if t>x: z=spr(t,D.w('nak')-.15,.5); pilo(k,W/2,1300,'"Berapa kos tukar getah paip?"',z,'#2ED573',1,56)
    elif t<d-.05:
        u=t-c+.05; x=D.w('Dalam'); buku(k,g,W/2,1090,.95*spr(u,0,.55),t,t*1.5); v=10 if t<x else 10+3640*io(t,x+.1,1.5); txt(k,W/2,540,f'{v:,.0f}',330 if v<1000 else 290,WH,'D9',c2='#9D7BFF'); txt(k,W/2,740,'muka surat sehari' if t<x else 'muka surat setahun',68,'#C9CFEA','D6')
    else:
        u=t-d+.05; emit(k,g); x=D.w('hari')-.1
        if t<x: [ (lambda s,i=i,n=n:(k.lay(W/2+(i-1)*300,760,s),k.circ(0,0,128,('#5B22F0','#D8437A','#0E8C80')[i]),k.c.new_path(),k.c.arc(0,0,128,0,7),k.st(WH,6,.7),txt(k,0,2,n,120,WH,'D9'),k.end()) if s>.02 else 0)(spr(u,.05+i*.16,.5)) for i,n in enumerate(('18','35','60'))]; txt(k,W/2,960,'umur berapa pun',66,'#C9CFEA','D6',a=cl((u-.4)/.3))
        else: headl(k,['MULA','HARI INI'],760,'neon',230,(1,),t-x)
def cv25(k,g): n_bg(k,g,1,'#5B22F0','#CDB6FF'); emit(k,g); buku(k,g,W/2,1240,1.15,1,.3); headl(k,['HABIS SEKOLAH,','JANGAN HABIS','BELAJAR!'],560,'neon',160,(2,))
V3=dict(
 my25=dict(st='neon',cv=cv25,fn=my25,q=['HARI INI AWAK','BELAJAR APA?'],sfx=lambda D:[(0,'shim'),(.15,'pop'),(D.w('bukan')-.05,'imp',.6),(D.w('Sekolah'),'whoosh'),(D.w('sijil'),'ding'),(D.w('ingin')-.2,'shim')]+tyv(D,D.w('Contohnya')+.1,1.2,16)+[(max(D.w('Contohnya')+1.5,D.w('Cari')+.3),'click'),(D.w('minit'),'pop'),(D.w('minit')+.22,'pop',1.1),(D.w('minit')+.44,'pop',1.2),(D.w('nak')-.15,'ding'),(D.w('Baca'),'whoosh')]+tyv(D,D.w('Dalam')+.1,1.5,26)+[(D.w('Dalam')+1.6,'imp',.5),(D.w('kira')-.2,'pop'),(D.w('hari')-.1,'imp',.6),(D.w('hari')-.05,'shim')]),
 my21=dict(st='neon',cv=cv21,fn=my21,q=['PERNAH KENA','MACAM INI?'],sfx=lambda D:[(0,'shim'),(D.w('lima'),'ding'),(D.w('lima')+.1,'pop'),(D.w('Lepas'),'swell',1.2,220),(D.w('tersalah')-.1,'pop',.8),(D.w('pulangkan')-.1,'imp',.4),(D.w('Jangan'),'imp',.6),(D.w('perangkap')-.15,'imp',.7),(D.w('perangkap')-.13,'err'),(D.w('Jangan',1),'whoosh'),(D.w('Telefon'),'pop'),(D.w('biar'),'ding'),(D.w('paksa'),'pop',.7),(D.w('letak'),'click'),(D.w('letak')+.02,'imp',.4),(D.w('sembilan'),'imp',.6),(D.w('sembilan',1),'imp',.6),(D.w('tujuh'),'imp',.7)]),
 my22=dict(st='putih',cv=cv22,fn=my22,q=['PERNAH LUPA','BENDA UTAMA?'],sfx=lambda D:[(.05,'pop',.8),(D.w('sekejap')-.1,'pop'),(D.w('Beli'),'pop',1.1),(D.w('telur')-.15,'drop'),(D.w('Nampak'),'whoosh')]+[(D.w(x)+.35,'pop',p) for x,p in(('roti',.8),('biskut',.95),('sabun',1.1))]+[(D.w('ambil',2)+.3,'pop',1.2),(D.w('promosi')-.1,'ding'),(D.w('Sampai'),'whoosh')]+tyv(D,D.w('tujuh')-.1,.8,14)+[(D.w('tujuh')+.7,'imp',.6),(D.w('Balik'),'whoosh'),(D.w('Telurnya'),'pop',.8),(D.w('Telurnya')+.85,'err'),(D.w('Lain'),'whoosh'),(D.w('tulis')+.1,'click'),(D.w('senarai')+.1,'click'),(D.w('dulu')+.1,'ding'),(D.w('kedai',1)-.1,'pop')]),
 my23=dict(st='chat',cv=cv23,fn=my23,q=['ISTERI AWAK','PUN MACAM INI?'],sfx=lambda D:[(D.w('nak'),'pop'),(D.w('ikut'),'pop',.8),(D.w('Nasi')-.3,'whoosh')]+[(D.w(x,n),'pop',p) for x,n,p in(('Nasi',0,1.),('Burger',0,1.05),('Mi',0,1.1))]+[(D.w('Tak'),'err'),(D.w('Tak',1),'err'),(D.w('Semalam'),'err'),(D.w('Habis'),'pop'),(D.w('Ikut'),'imp',.5),(D.w('Ikut')+.03,'pop',.7),(D.w('Mungkin'),'swell',2.,82)]+[(D.w('Mungkin')+.35+i*.32,'drop',.8+.08*i) for i in range(4)]+[(D.w('Jadi'),'whoosh'),(D.w('soalan')-.1,'err'),(D.w('Bagi'),'ding'),(D.w('Nasi',1),'pop'),(D.w('tomyam'),'shim')]),
 my24=dict(st='kad',cv=cv24,fn=my24,q=['DUIT KECIL AWAK','HABIS KE MANA?'],sfx=lambda D:[(0,'whoosh'),(.4,'ding'),(D.w('seminggu')-.05,'whoosh'),(D.w('seminggu')+.6,'ding'),(D.w('Sebulan')-.05,'whoosh'),(D.w('Sebulan')+.6,'ding',1.1),(D.w('Setahun'),'imp',.5)]+tyv(D,D.w('seribu')-.1,1.5,28)+[(D.w('seribu')+1.4,'imp',.6),(D.w('Bukan'),'whoosh'),(D.w('boleh')-.1,'ding'),(D.w('Cuma'),'pop'),(D.w('Cuba'),'whoosh')]+tyv(D,D.w('tunggu'),2.,12)+[(D.w('Kalau'),'pop'),(D.w('belilah'),'shim')]),
)
VID={**VID,**V3}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet if m=='sh' else render)(v,VID)
