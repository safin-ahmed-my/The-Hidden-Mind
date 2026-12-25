from hari1 import *
# ---------- light spheres: the one who always says "tak apa" ----------
def pilo(k,x,y,tx,s,col,a=1.,sz=54):
    if s<=.02 or a<=.02: return
    w=tw_(tx,'D7',sz)+76; k.lay(x,y,s); k.rr(-w/2,-52,w,104,52,'#10121E',.88*a); k.rr(-w/2,-52,w,104,52); k.st(col,4,.95*a); txt(k,0,1,tx,sz,WH,'D7',a=a); k.end()
def my16(k,g,t,D):
    a=D.amp(t); P_=D.w('Penat'); L=D.w('Lama'); I=D.w('Kalau'); H=D.w('Sebenarnya'); K_=D.w('Dan'); full=io(t,P_,L-P_)*(1-.0); rel=io(t,H-.1,.9); hot=full*(1-rel); c1,c2=mix('#3FD6C4','#5A63FF',hot),mix('#A8FFE0','#FF4F8A',hot); o_bg(k,g,t,mix('#0E7F8C','#3A2BD0',hot),mix('#2E6BFF','#C0245E',hot),.6+.35*a); x,y=W/2,720
    fam=1-io(t,P_-.3,.5); fam=max(fam,io(t,K_-.1,.6))
    if fam>.02:
        for i,(dx,dy,r) in enumerate(((-330,-250,110),(330,-250,110),(-350,190,95),(350,190,95))): orb(k,g,x+dx*(1+.4*(1-fam)),y+dy,r,t+i*3,.10+.15*a*(i%2),'#8C93B0','#E8ECFF',1,fam*(.75 if t<P_ else .9),300,.22)
    R=(250 if t<P_ else 250-62*hot)*(1+.16*rel*math.exp(-max(0,t-H)*.8)); jit=5*hot*math.sin(t*41); orb(k,g,x+jit,y,R,t,(.10+.5*a)*(.35+.65*(1-hot)+.9*hot),c1,c2,1-.9*hot,1,900,.65)
    if P_<=t<H:
        for i in range(int(3*full)+0): k.c.new_path(); k.c.arc(x,y,R+60+i*34+6*math.sin(t*5+i),0,7); k.st('#FF4F8A',3,.35*hot)
    if rel>0:
        for i in range(4):
            v=((t-H)*.55+i*.25)%1.; k.c.new_path(); k.c.arc(x,y,R+40+460*v,0,7); k.st('#A8FFE0',5,(1-v)*.5*rel)
    emit(k,g)
    if t<P_-.05: headl(k,['"TAK APA"'],1080,'orb',130,(0,),t-D.w('tak')) if t>D.w('tak') else 0
    elif t<L:
        for i,(w_,lb) in enumerate((('Penat','penat'),('Sedih','sedih'),('Orang','hari jadi dilupakan'))):
            s=D.w(w_); gt=D.w('tak',1+i); q=spr(t,s-.05,.45); v=io(t,gt-.05,.5); sx,sy=[(230,360),(850,430),(W/2,1100)][i]; pilo(k,sx+(x-sx)*v,sy+(y-sy)*v,lb,q*(1-.85*v),'#FF7FA2',1-v**3)
            if gt-.05<t<gt+.9: txt(k,x,1130 if i<2 else 340,'"tak apa"',88,'#FFD9A0','D8',a=cl((t-gt+.05)/.12)*(1-cl((t-gt-.6)/.3)))
    elif t<I: 
        z=D.w('Padahal'); txt(k,x,1090,'"dia memang tak pernah sedih"' if t<z else 'dia simpan di dalam',62,'#C9CFEA' if t<z else '#FFD9A0','D6',a=.95)
        if t>z: [pilo(k,x+math.cos(t*1.1+i*2.1)*(R*.35),y+math.sin(t*1.3+i*2.1)*(R*.38),q,.62*cl((t-z)/.4),'#FF7FA2',.92) for i,q in enumerate(('penat','sedih','sunyi'))]
    elif H-.1<=t<K_: headl(k,['"HARI INI','SAYA PENAT"'],1120,'orb',116,(),t-H+.1)
    elif t>=K_: x_=D.w('tanya'); (headl(k,['TANYA 2 KALI'],1120,'orb',128,(0,),t-x_) if t>x_ else 0)
def cv16(k,g): o_bg(k,g,1,'#3A2BD0','#C0245E'); orb(k,g,W/2,1180,330,1,.7,'#5A63FF','#FF4F8A',0,1); emit(k,g); headl(k,['DIA SELALU','KATA','"TAK APA"'],560,'orb',178,(2,))
# ---------- white: the neighbour's container ----------
def rumah(k,x,y,z,u,wall='#FFD9A8',roof='#E8562F',door='#2B6CB0',op=0.,n=None,mood='happy',look=(0,0)):
    s=spr(u,0,.6)*z; k.lay(x,y,s); shade(k,-210,150,420,60,30,40,.30,34,'#2A2440'); soft(k,-200,-110,400,310,22,wall,mix(wall,'#B98A5A',.35),sa=.12); k.poly([(-256,-92),(0,-292),(256,-92)],roof); k.poly([(-256,-92),(0,-292),(0,-250),(-196,-92)],WH,.18); k.rr(-70,-20,140,220,14,'#3A2418')
    if op>.05 and n: k.c.save(); k.rr(-70,-20,140,220,14); k.c.clip(); k.rr(-70,-20,140,220,1,'#FFE9B8'); ava(k,n,0,84,64,mood,'#FFE9B8',CH[n]['shirt'],look); k.ell(0,200,60,66,CH[n]['shirt']); k.c.restore()
    dw=140*max(.10,1-op*.9); k.rr(-70,-20,dw,220,10,door); k.circ(-70+dw-16,94,8,G); [ (k.rr(sx-38,-6,76,76,10,'#BFE6FF'),k.line([(sx,-6),(sx,70)],WH,5),k.line([(sx-38,32),(sx+38,32)],WH,5)) for sx in(-132,132)]; k.end()
def bekas(k,x,y,z,food='kari',rot=0,a=1):
    """clear food box with something in it"""
    k.lay(x,y,z,rot); shade(k,-140,40,280,50,24,30,.3,26,'#2A2440')
    if food:
        if food in('kari','rendang'): c1,c2=('#F29B1D','#C9680A') if food=='kari' else ('#8A4B22','#5E2F12'); k.poly([(-134,-34),(134,-34),(114,70),(-114,70)],c1); k.ell(0,-36,134,26,mix(c1,WH,.18)); [k.rr(-104+i*54,-74+(i%2)*10,50,44,15,c2) for i in range(4)]; [k.circ(-90+i*60,10+(i%2)*22,17,c2) for i in range(4)]
        elif food=='kuih': [k.rr(-112+i*48,-30+j*46,42,40,9,('#6CC46A','#FF9EC0','#FFF6E2','#8E5BD0','#FFB521')[(i+j*2)%5]) for j in range(2) for i in range(5)]; [k.rr(-104+i*54,-80+(i%2)*6,46,56,10,q) for i,q in enumerate(('#6CC46A','#FF9EC0','#FFFFFF','#8E5BD0'))]; [k.rr(-104+i*54,-52+(i%2)*6,46,24,8,'#FFF6E2') for i in range(4)]
        else: [k.circ(-84+i*56,24,32,q) for i,q in enumerate(('#7AC143','#F2742B','#E8362F','#FFB521'))]; [k.circ(-78+i*52,-52-(i%2)*14,34,q) for i,q in enumerate(('#E8362F','#FFB521','#7AC143','#F2742B'))]; [k.line([(-78+i*52,-84-(i%2)*14),(-70+i*52,-100-(i%2)*14)],'#4A7A2A',6) for i in range(4)]
    c=k.c; c.new_path(); c.move_to(-146,-50); c.line_to(146,-50); c.line_to(122,66); c.curve_to(118,80,-118,80,-122,66); c.close_path(); k.f('#CFE9FF',.30); c.new_path(); c.move_to(-146,-50); c.line_to(146,-50); c.line_to(122,66); c.curve_to(118,80,-118,80,-122,66); c.close_path(); k.st('#7FB4DE',5); k.rr(-156,-62,312,20,10,'#4FA3E0'); k.line([(-112,-24),(-96,50)],WH,10,.7); k.end()
def my17(k,g,t,D):
    P=[0,D.w('Ini'),D.w('Kenapa'),D.w('Satu'),D.w('Bila',1)]; b=max(i for i,x in enumerate(P) if t>=x-.05 or i==0); u=t-P[b]+.05; C_=['#39B8F0','#FFB52E','#B47CFF','#FF7FA2','#2BB673']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b in(0,1):
        far=9; op=.9*io(t,.3,.5); rumah(k,275,560,1.0,9 if b else u,'#FFD9A8','#E8562F','#2B6CB0',op,'mak','happy',(1,0)); rumah(k,805,1130,1.0,9 if b else u-.1,'#CDEBD8','#2F8F5B','#B5305F',op,'sofea','happy',(-1,0))
        def go(a_,d,f,rev=0):
            v=io(t,a_,d)
            if t<a_-.02 or t>a_+d+.55: return
            q=1-v if rev else v; x=360+q*360; y=700+q*330-190*math.sin(math.pi*v); bekas(k,x,y,.95*min(1,spr(t,a_-.05,.4)),f,.12*math.sin(math.pi*2*v))
        if b==0: go(D.w('hantar')-.1,.8,'kari'); x=D.w('jangan')-.1; go(x,1.5,None,1); z=spr(t,D.w('kosong')-.05,.45); (k.lay(W/2,850,z,-.08),k.rr(-290,-76,580,152,44,'#FF2B4A'),txt(k,0,2,'KOSONG ✗'.replace(' ✗',''),112,WH,'D9'),k.end()) if z>0 else 0
        else:
            z=spr(t,D.w('peraturan')-.1,.5); q=1-io(t,D.w('Hantar')-.25,.2)
            if z*q>.02: k.lay(W/2,850,z*q); soft(k,-400,-110,800,220,50,'#FFFFFF','#F1F3FA'); txt(k,0,-34,'PERATURAN',72,IK,'D9'); txt(k,0,46,'tak bertulis',60,'#FF4B1F','D8'); k.end()
            go(D.w('Hantar')-.05,.75,'kari'); go(D.w('balik')-.05,.75,'kuih',1); go(D.w('Hantar',1)-.05,.75,'rendang'); go(D.w('balik',1)-.05,.75,'buah',1)
    elif b==2:
        x=D.w('membalas')-.4; face(k,'mak',250,780,170,'happy',u,'#E2D4FF',(1,0)); face(k,'sofea',830,780,170,'happy',u-.1,'#C8F0DD',(-1,0)); bekas(k,W/2,800,1.0*spr(u,.2,.5),'kari' if t<x else 'buah',.06*math.sin(t*4))
        for i,(y,s,at,c1) in enumerate(((560,1,D.w('Bila'),'#FF4B1F'),(1020,-1,x,'#2BB673'))):
            v=e3(t,at,.7)
            if v>0: c=k.c; L=[(W/2+s*(-230+460*v*j/12),y+s*-70*math.sin(math.pi*v*j/12)) for j in range(13)]; k.line(L,c1,20); (dx,dy)=(L[-1][0]-L[-3][0],L[-1][1]-L[-3][1]); an=math.atan2(dy,dx); k.lay(L[-1][0],L[-1][1],1,an); k.poly([(40,0),(-22,-38),(-22,38)],c1); k.end(); txt(k,W/2,y+s*-125,'MEMBERI' if i==0 else 'MEMBALAS',66,c1,'D9',a=v)
    elif b==3:
        x=D.w('saudara')-.4; v=e3(t,x-.5,.8); rumah(k,250+70*v,900,1.05,u,'#FFD9A8','#E8562F','#2B6CB0',.9,'mak','happy',(1,0)); rumah(k,830-70*v,900,1.05,u-.1,'#CDEBD8','#2F8F5B','#B5305F',.9,'sofea','happy',(-1,0)); bekas(k,W/2,520,1.1*spr(t,D.w('bekas',1)-.1,.5)*(1-v),'kuih',.05*math.sin(t*4)); z=spr(t,x,.6); (k.lay(W/2,500,z*(1+.05*math.sin(t*7))),icon(k,'hati',0,0,340,'#FF3B5C'),k.end()) if z>0 else 0
    else:
        x=D.w('ketuk')-.1; op=.95*io(t,x+.75,.35); kn=9*math.sin(t*46) if x<t<x+.6 else 0; rumah(k,W/2+kn,900,1.9,u,'#CDEBD8','#2F8F5B','#B5305F',op,'sofea','happy',(-.4,0))
        if x<t<x+.8: [ktx(k,330+i*210,470-40*(i%2),'TOK!',96,t-x-i*.2,'#FF4B1F','D9',sprg=1) for i in range(3)]
def cv17(k,g): w_bg(k,1,'#39B8F0'); headl(k,['BEKAS JIRAN,','JANGAN PULANG','KOSONG!'],560,'putih',160,(2,)); rumah(k,270,1210,1.05,9,'#FFD9A8','#E8562F','#2B6CB0',.9,'mak','happy',(1,0)); rumah(k,810,1210,1.05,9,'#CDEBD8','#2F8F5B','#B5305F',.9,'sofea','happy',(-1,0)); bekas(k,W/2,1010,1.2,'kuih')
# ---------- chat: mother asks "bila balik?" ----------
def my18(k,g,t,D):
    m2=D.w('Minggu'); f=D.w('Anak',2); s_=D.w('Sebenarnya'); d=D.w('Satu'); j=D.w('Jadi'); dark=io(t,d-.1,.8)*(1-io(t,j-.1,.4)); h_bg(k,g,t,.25*dark,None); emit(k,g); b1,b2=D.w('Bila'),D.w('Bila',1)
    if t<s_-.05:
        mv=e3(t,b2-.7,.6)*330+e3(t,f-.1,.7)*0; k.c.save(); k.c.rectangle(0,428,W,H); k.c.clip(); k.c.translate(0,-mv); h_msg(k,g,0,560,'mak','Bila balik?',t-b1+.05,-1,88,.5,'happy',fc=(1,0)); a_=D.w('sibuk'); h_msg(k,g,0,860,'zul','Sibuk mak, nanti la',t-a_+.05,1,76,.8,'tired',mw=560,tick=2,fc=(0,1)); 
        if t<a_ and t>D.w('Anak'): h_dots(k,t,880,t-D.w('Anak'),1,'zul','tired')
        if t>m2-.05: q=cl((t-m2+.05)/.3); w_=tw_('Minggu depan','D6',44)+70; k.rr(W/2-w_/2,1150,w_,76,38,'#FFFFFF',.14*q); txt(k,W/2,1188,'Minggu depan',44,'#C9CFEA','D6',a=q)
        h_msg(k,g,0,1290,'mak','Bila balik?',t-b2+.05,-1,88,.5,'calm',tick=0,fc=(1,0)); k.c.restore(); h_head(k,t,'mak','Mak','dalam talian',t+.4,typing=b2-.8<t<b2 or t<b1,mood='calm')
        if D.w('sempat')-.2<t<f-.05: txt(k,W/2,1300,'dibaca, tiada balasan',56,'#FF8FA6','D7',a=cl((t-D.w('sempat')+.2)/.3))
        if t>f-.05: 
            u=t-f+.05; k.rr(0,0,W,H,1,'#0A0D1C',.72*cl(u/.25)); ava(k,'zul',W/2,560,150*spr(u,0,.5),'tired',WH,CH['zul']['shirt']); [pilo(k,W/2+(-1)**i*150*(i>0),820+i*120,'Bila balik?',spr(u,.35+i*.3,.4),'#FF8FA6',1,60) for i in range(3)]
    elif t<d-.05:
        u=t-s_+.05; r=D.w('rindu')-.45; h_flip(k,g,u,'Bila balik?','Mak rindu.',820,at=r-s_,col=('#FF7FA2','#B0336A'),sz=130); ava(k,'mak',W/2,430+7*math.sin(t*1.7),150*spr(u,0,.5),'calm' if t<r else 'sad',WH,'#6A4BB0'); txt(k,W/2,1110,'bukan tanya tarikh' if D.w('bukan')-.1<t<r else ('maksud sebenar' if t>r+.4 else ''),58,'#C9CFEA','D6') if t>D.w('bukan')-.1 and not r<t<r+.4 else 0
    elif t<j-.05:
        u=t-d+.05; k.rr(0,0,W,H,1,'#05060C',.75*cl(u/.6)); x=D.w('senyap')-.2; q=1-io(t,x,.6); h_head(k,t,'mak','Mak','terakhir dilihat lama dahulu',9,mood='calm'); s=spr(u,.1,.5); k.lay(W/2,860,s); k.rr(-330,-120,660,240,60,'#FFFFFF',.06+.05*q); k.rr(-330,-120,660,240,60); k.st(WH,3,.25); [k.circ(-70+i*70,0-18*q*max(0,math.sin(t*7-i)),18,WH,.25+.6*q) for i in range(3)]; k.end(); txt(k,W/2,1090,'tiada mesej baru',56,'#7F87A8','D6',a=io(t,x,.6))
    else:
        u=t-j+.05; x=D.w('Telefon') if D.w('Telefon')>j else D.w('telefon',1); 
        if t<x-.05: h_head(k,t,'mak','Mak','dalam talian',9,mood='happy'); z=spr(t,D.w('jangan')-.1,.5); (k.lay(W/2,800,z),k.rr(-400,-90,800,180,90,'#FFFFFF',.10),k.rr(-400,-90,800,180,90),k.st(WH,3,.35),txt(k,-20,0,'Taip mesej...',68,'#9BA3C4','D6'),k.lay(330,0,1),k.circ(0,0,52,'#FF3355'),icon(k,'silang',0,0,76,WH,13),k.end(),k.end()) if z>0 else 0
        else:
            q=t-x+.05; [ (k.c.new_path(),k.c.arc(W/2,700,190+260*((t*.7+i/3)%1),0,7),k.st('#2ED573',7,.6*(1-(t*.7+i/3)%1))) for i in range(3)]; ava(k,'mak',W/2,700,190*spr(q,0,.5),'happy',WH,'#6A4BB0',(0,0)); txt(k,W/2,985,'Mak',110,WH,'D9'); z=spr(q,.25,.5)*(1+.04*math.sin(t*12)); k.lay(W/2,1200,z); g.circ(W/2,1200,150,'#2ED573',.5); k.circ(0,0,100,'#2ED573'); icon(k,'tel',0,0,104,WH,9); k.end(); emit(k,g,grain=0)
def cv18(k,g): h_bg(k,g,1,.1); emit(k,g); headl(k,['MAK ASYIK','TANYA:'],440,'chat',178); h_msg(k,g,0,720,'mak','Bila balik?',9,-1,128,0,'sad',mw=760); headl(k,['SEBENARNYA...'],1250,'chat',130,(0,))
# ---------- neon: fake wedding card ----------
def jemput(k,x,y,s,rot=0,crack=0.):
    k.lay(x,y,s,rot); shade(k,-330,-440,660,880,46,40,.4); k.c.save(); k.rr(-330,-440,660,880,46); k.c.clip(); k.grad(-330,-440,660,880,mix('#FFF6E6','#4A0E1C',crack),mix('#F6DFC0','#23060E',crack)); [flower(k,sx*250,sy*350,70,q,1-.6*crack,i) for i,(sx,sy,q) in enumerate(((-1,-1,'#F7A6BE'),(1,-1,'#FFD0DC'),(-1,1,'#FFD0DC'),(1,1,'#F7A6BE')))]; [flower(k,sx*150,sy*400,46,q,1-.6*crack,i) for i,(sx,sy,q) in enumerate(((-1,-1,'#FFE3A0'),(1,1,'#FFE3A0')))]; k.c.restore(); k.rr(-300,-410,600,820,34); k.st(mix('#D9A441','#FF3355',crack),6)
    if crack<.5: txt(k,0,-150,'Jemputan',84,'#8A4B2A','D7'); txt(k,0,-52,'KAHWIN',128,'#B5305F','D9'); k.lay(0,70,1); icon(k,'hati',0,0,96,'#D9A441'); k.end(); k.rr(-200,190,400,110,55,'#B5305F'); txt(k,0,246,'Buka kad',58,WH,'D7')
    else: k.lay(0,-110,1); icon(k,'silang',0,0,250,'#FF3355',12); k.end(); txt(k,0,110,'KAD PALSU',104,WH,'D9'); txt(k,0,220,'fail .APK',72,'#FF8FA6','D7')
    k.end()
def notif(k,y,u,tx,sub,del_=9e9,t=0):
    s=spr(u,0,.5)
    if s<=0: return
    v=e3(t,del_,.45); 
    if v>=1: return
    x=110+v*1100; glass(k,x,y,860,150,44,'#11111C',.95*(1-v),.2); k.rr(x+30,y+32,86,86,26,CY1,1-v); icon(k,'kotak',x+73,y+75,60,'#0B0B14',11); txt(k,x+146,y+52,tx,48,WH,'D7','lm',1-v); txt(k,x+146,y+104,sub,38,'#A9AEC4','D5','lm',1-v)
def my19(k,g,t,D):
    kp=D.w('Kad',1); red=(io(t,D.w('duit')-.2,.4) if t<kp else 1)*(1-io(t,D.w('Ingat')-.1,.4)); n_bg(k,g,t,mix('#5B22F0','#D0143C',red*.9),mix('#CDB6FF','#FFB0A0',red)); jd=D.w('Jadi'); ig=D.w('Ingat'); kl=D.w('Kalau')
    if t<D.w('Esoknya')-.05:
        emit(k,g); x=D.w('tekan'); jemput(k,W/2,800+10*math.sin(t*1.8),.98*spr(t,.02,.6)*(1-.05*math.exp(-((t-x)/.08)**2)),-.03+.02*math.sin(t*1.2)); m=e3(t,x-.7,.6); curs(k,W/2+60+(1-m)*500,1060+(1-m)*500,1.7) if t>x-.7 else 0; ripple(k,W/2+20,1045,t-x,'#FF3355',240)
    elif t<kp-.05: n_bal(k,g,t,t-D.w('Esoknya')+.05,8600,.45,.75,lost=(3200,2900,2500))
    elif t<D.w('Bila')-.05: emit(k,g); x=D.w('palsu')-.05; c=1 if t>x else 0; sh=math.sin(t*66)*13*max(0,1-(t-x)/.4) if c else 0; jemput(k,W/2+sh,800,1.0,-.03 if not c else .02,c)
    elif t<jd-.05:
        emit(k,g); u=t-D.w('Bila')+.05; pd=D.w('padam'); headl(k,['PENIPU BOLEH'],330,'neon',100,(),u); txt(k,W/2,440,'baca' if t<pd-.05 else 'padam mesej bank',84,'#FF8FA6','D8',a=cl((t-D.w('baca')+.1)/.2)); [notif(k,560+i*176,u-.15-i*.18,'Mesej bank',q,pd+i*.16,t) for i,q in enumerate(('RM3,200 dipindahkan','RM2,900 dipindahkan','Kod OTP anda'))]
        z=spr(t,pd+.55,.45); (k.lay(W/2,800,z,-.05),k.rr(-330,-80,660,160,40,'#FF3355'),txt(k,0,2,'DIPADAM',120,WH,'D9'),k.end()) if z>0 else 0
    elif t<ig-.05: u=t-jd+.05; n_bal(k,g,t,u,8600,.25,1.5,'Baki (anda tak perasan)',lost=())
    elif t<kl-.05:
        emit(k,g); R=[('silang','Jangan pasang app','dari mesej atau pautan',D.w('Jangan') if D.w('Jangan')>ig else ig+1,'#FF3355'),('betul','Guna gedung rasmi','untuk muat turun aplikasi',D.w('Guna'),'#2ED573'),('silang','Jangan kongsi OTP','kepada sesiapa pun',D.w('Dan'),'#FF3355')]; headl(k,['INGAT 3 INI'],360,'neon',130,(0,),t-ig)
        for i,(ic,p,q,a_,col) in enumerate(R):
            s=spr(t,a_-.1,.5); v=cl((t-a_+.1)/.2)
            if v>0: y=520+i*236-50*(1-s); glass(k,80,y,920,204,52,mix('#0D0D17',col,.10),.95*v,.35,col); comet(k,g,80,y,920,204,52,t-a_,(col,PU),.34,a=.8*v); k.rr(118,y+42,120,120,36,col,v); icon(k,ic,178,y+102,82,WH,11); txt(k,276,y+74,p,62,WH,'D7','lm',v); txt(k,276,y+142,q,42,'#A9AEC4','D5','lm',v)
        emit(k,g,grain=0)
    else:
        x=D.w('sembilan'); 
        if t<x-.05: emit(k,g); nphone(k,g,W/2,850,.98*spr(t,kl-.05,.5),t,0,1,t,'Bank anda',1); emit(k,g,grain=0)
        else: n_num(k,g,t,[('9',x),('9',D.w('sembilan',1)),('7',D.w('tujuh'))],sub='Pusat Respons Scam',subat=D.w('tujuh')+.35)
def cv19(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); jemput(k,W/2,1230,.92,-.06); headl(k,['JANGAN','BUKA KAD INI!'],430,'neon',190,(1,))
# ---------- light spheres: who says sorry first ----------
def my20(k,g,t,D):
    a=D.amp(t); T1,T2,PK1,PK2='#19B7A6','#9CFFE8','#FFA23C','#FFE08A'; sf=D.w('Suami',1); i_=D.w('Isteri'); tp=D.w('Tapi'); mm=D.w('Minta'); t2=D.w('Tapi',1); ml=D.w('Malam'); far=1-io(t,mm,2.2); o_bg(k,g,t,'#0E8C80','#E0702A',.55+.35*a); dx=175+125*far; hx,wx=W/2-dx,W/2+dx; hs=sf-.05<t<i_-.05; ws=i_-.05<t<tp-.05; hurt=io(t,D.w('terluka')-.4,.4)*(1-io(t,mm,.6)); y=720; turn=(math.sin((t-t2)*3.2) if t2<t<ml else 0); hy,wy=y-60*max(0,turn),y-60*max(0,-turn)
    tense=(1-io(t,mm,.8)); orb(k,g,hx,hy,215*(1-.12*(ws))*(1+.08*max(0,turn)),t,(a if hs or t>mm else .08)+.05,T1,T2,1-.55*tense,1 if not ws else .55,800,.5); orb(k,g,wx,wy,215*(1-.12*hs-.30*hurt)*(1+.08*max(0,-turn)),t+7,(a if ws or t>mm else .08)+.05,PK1,PK2,1-.55*tense,(1 if not hs else .55)*(1-.35*hurt),800,.5)
    if t>mm: g.glow(W/2,y,430,'#FFF0D0',.45*io(t,mm+.8,1.4))
    if t<mm:   # a wall of silence between them
        q=1-io(t,mm-.3,.4); [k.line([(W/2,430+i*44),(W/2,452+i*44)],WH,7,.35*q) for i in range(14)]
    wave(k,g,1110,t-LEAD,D.E,int((t-LEAD)*30),T1,PK1,100); emit(k,g)
    txt(k,hx,hy-300,'SUAMI',44,WH,'D7',a=.85); txt(k,wx,wy-300,'ISTERI',44,WH,'D7',a=.85)
    for at,to,x,tx,c in((sf,tp,330,'Kalau mula, aku kalah',T2),(i_,tp,750,'Aku pun fikir begitu',PK2)):
        if at<t<to: pilo(k,x if 0 else W/2+(x-W/2)*.55,1010 if x<W/2 else 335,tx,spr(t,at+.1,.45),c,1-cl((t-to+.15)/.15),56)
    if D.w('menang')-.2<t<mm: q=spr(t,D.w('menang')-.2,.45); k.lay(W/2,1010,q); k.rr(-330,-62,660,124,40,'#10121E',.9); txt(k,-190,2,'SUAMI',46,T2,'D7'); txt(k,-60,2,'0',96,T2,'D9'); txt(k,0,-4,':',80,WH,'D9'); txt(k,60,2,'0',96,PK2,'D9'); txt(k,190,2,'ISTERI',46,PK2,'D7'); k.end()
    if mm<t<t2: e=D.w('ego')-.3; pilo(k,W/2,1010,'hubungan lebih penting',spr(t,D.w('hubungan')-.2,.45),'#FFD9A0',1,58)
    if t2<t<ml: pilo(k,W/2,1010,'giliran saya' ,spr(t,D.w('Gilir')-.2,.45),T2 if turn>0 else PK2,1,62)
    if t>=ml: headl(k,['SIAPA DULU?'],1010,'orb',120,(0,),t-D.w('siapa',2)+.1) if t>D.w('siapa',2)-.1 else 0
def cv20(k,g): o_bg(k,g,1,'#0E8C80','#E0702A'); orb(k,g,300,1200,235,1,.3,'#19B7A6','#9CFFE8',.4,1,800); orb(k,g,780,1200,235,8,.3,'#FFA23C','#FFE08A',.4,1,800); emit(k,g); headl(k,['LEPAS GADUH,','SIAPA MINTA','MAAF DULU?'],590,'orb',170,(2,))
V2=dict(
 my16=dict(st='orb',cv=cv16,fn=my16,q=['SIAPA ORANG','"TAK APA" ITU?'],mu='shafin_sad_piano',sfx=lambda D:[(.2,'swell',1.6,98),(D.w('tak'),'drop',.8)]+[(D.w('tak',i),'drop',.8-.08*i) for i in(1,2,3)]+[(D.w('Lama'),'swell',2.,82),(D.w('Padahal'),'swell',2.,73),(D.w('Sebenarnya')-.1,'shim',.75),(D.w('Sebenarnya'),'swell',2.,131),(D.w('tanya'),'shim')]),
 my17=dict(st='putih',cv=cv17,fn=my17,q=['BILA KALI AKHIR','TEGUR JIRAN?'],sfx=lambda D:[(.05,'pop',.8),(D.w('hantar')-.1,'whoosh'),(D.w('jangan'),'whoosh',.5),(D.w('kosong'),'err'),(D.w('peraturan')-.1,'pop')]+[(D.w(x,n)-.05,'whoosh',.4) for x,n in(('Hantar',0),('balik',0),('Hantar',1),('balik',1))]+[(D.w(x,n)+.7,'pop',p) for x,n,p in(('Hantar',0,.9),('balik',0,1.),('Hantar',1,1.1),('balik',1,1.2))]+[(D.w('Bila'),'whoosh'),(D.w('membalas')-.4,'whoosh'),(D.w('Satu'),'pop'),(D.w('saudara')-.4,'shim')]+[(D.w('ketuk')-.1+i*.2,'click') for i in range(3)]+[(D.w('ketuk')+.7,'ding')]),
 my18=dict(st='chat',cv=cv18,fn=my18,q=['DAH TELEFON','MAK HARI INI?'],mu='shafin_sad_piano',sfx=lambda D:[(D.w('Bila'),'pop',.85),(D.w('sibuk'),'pop'),(D.w('Bila',1),'pop',.85),(D.w('Anak',2),'whoosh'),(D.w('Sebenarnya'),'whoosh'),(D.w('rindu')-.45,'whoosh',.6),(D.w('rindu')-.1,'shim',.8),(D.w('Satu'),'swell',2.,73),(D.w('Jadi'),'pop'),(D.w('jangan'),'err',{'g':.5}),(D.w('Telefon')+.2,'swell',1.,440),(D.w('Telefon'),'ding')]),
 my19=dict(st='neon',cv=cv19,fn=my19,q=['PERNAH DAPAT','KAD MACAM INI?'],sfx=lambda D:[(0,'shim'),(D.w('tekan'),'click'),(D.w('tekan')+.05,'imp',.4)]+tyv(D,D.w('Esoknya')+.4,.75,16)+[(D.w('duit')+.4,'err'),(D.w('palsu')-.05,'imp',.7),(D.w('palsu')-.03,'err'),(D.w('Bila'),'whoosh'),(D.w('padam'),'whoosh'),(D.w('padam')+.16,'whoosh'),(D.w('padam')+.32,'whoosh'),(D.w('padam')+.6,'imp',.6)]+tyv(D,D.w('Jadi')+.2,1.4,24)+[(D.w('Ingat'),'whoosh'),(D.w('Jangan'),'pop',.8),(D.w('Guna'),'ding'),(D.w('Dan'),'pop',.8),(D.w('Kalau'),'whoosh'),(D.w('sembilan'),'imp',.6),(D.w('sembilan',1),'imp',.6),(D.w('tujuh'),'imp',.7)]),
 my20=dict(st='orb',cv=cv20,fn=my20,q=['SIAPA SELALU','MULA DULU?'],sfx=lambda D:[(.2,'swell',1.8,82),(D.w('Suami',1),'drop',.8),(D.w('Isteri'),'drop',1.),(D.w('menang')-.2,'pop',.7),(D.w('terluka')-.4,'swell',1.4,73),(D.w('Minta'),'shim',.75),(D.w('Minta'),'swell',2.4,131),(D.w('Gilir')-.2,'drop'),(D.w('siapa',2)-.1,'shim')]),
)
VID={**V1,**V2}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet if m=='sh' else render)(v,VID)
