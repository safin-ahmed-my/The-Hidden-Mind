# Sun 27 Dec: my26 socks (white), my27 mule account (neon), my28 family group (chat), my29 Kenyir (glass), my30 ten minutes in the car (spheres)
from hari3 import *
from alam import *
def X_(D,w,n=0): L=[a['s'] for a in D.W if re.sub(r'\W','',a['w'])==w]; assert L,(D.v,w); return L[min(n,len(L)-1)]
def now(P,t): b=max(i for i,x in enumerate(P) if t>=x or i==0); return b,t-P[b]
def stamp(k,x,y,t_,u,sz=110,col='#FF2B4A',rot=-.08,fg=WH):
    z=spr(u,0,.42)
    if z>0: w=tw_(t_,'D9',sz)+90; h=sz*1.5; k.lay(x,y,z,rot); shade(k,-w/2,-h/2,w,h,h*.28,30,.35); k.rr(-w/2,-h/2,w,h,h*.28,col); txt(k,0,sz*.03,t_,sz,fg,'D9'); k.end()
def ring(k,x,y,r,p,col,w=22,base=.14): k.c.new_path(); k.c.arc(x,y,r,0,7); k.st(WH,w*.7,base); k.c.new_path(); k.c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*max(.001,p)); k.st(col,w)
def kad(k,y,u,ic,t1,t2,col,h=204,x=80,w=920,sz=60):
    s=spr(u,0,.5); v=cl(u/.2)
    if s>0: k.lay(W/2,y+h/2,.8+.2*s); k.c.translate(-W/2,-y-h/2); shade(k,x,y,w,h,52,30,.35*v); k.rr(x,y,w,h,52,mix('#141A33',col,.16),.96*v); k.rr(x,y,w,h,52); k.st(col,4,.8*v); k.rr(x+38,y+h/2-60,120,120,36,col,v); icon(k,ic,x+98,y+h/2,82,WH if col!='#FFD60A' else '#0B0B14',11); txt(k,x+196,y+h/2-(28 if t2 else 0),t1,sz,WH,'D7','lm',v); txt(k,x+196,y+h/2+42,t2,42,'#AEB6D4','D5','lm',v) if t2 else 0; k.end()
# ---------- white: the missing socks ----------
def stokin(k,x,y,z=1,rot=0,lipat=0,c1='#2B6CB0',c2='#FFD60A'):
    k.lay(x,y,z,rot); c=k.c
    if lipat: shade(k,-90,-50,180,120,50,22,.28,24,'#2A2440'); k.ell(0,6,96,66,c1); k.ell(-10,-6,70,40,mix(c1,WH,.18)); k.ell(48,2,34,50,c2); k.ell(52,2,20,34,mix(c2,'#7A5200',.35))
    else:
        shade(k,-80,-120,200,240,40,22,.22,24,'#2A2440'); c.new_path(); c.move_to(-62,-130); c.line_to(48,-130); c.line_to(50,20); c.curve_to(60,50,150,56,156,98); c.curve_to(158,140,120,146,60,146); c.curve_to(-30,146,-66,120,-62,50); c.close_path(); k.f(c1); k.rr(-70,-146,126,48,16,c2); [k.rr(-62,-70+i*44,111,18,2,c2) for i in range(2)]; k.ell(118,112,36,30,c2)
    k.end()
def laci(k,x,y,z,u,op,sk=0.,t=0):
    """chest of drawers, the middle one slides open; sk = socks visible"""
    k.lay(x,y,spr(u,0,.55)*z); shade(k,-330,220,660,80,40,40,.32,36,'#2A2440'); k.rr(-330,-300,660,580,34,'#C98B57'); k.rr(-350,-326,700,56,22,'#A86C3E'); [k.rr(a,276,54,40,10,'#8A5430') for a in(-290,236)]
    for i,yy in enumerate((-250,-70,110)):
        if i==1 and op>.02:
            d=op; k.rr(-300,yy,600,150,16,'#4A2A18'); k.c.save(); k.rr(-300,yy-70*d,600,150+20*d,16); k.c.clip(); [k.rr(-280+j*142,yy-34*d+8*(j%2),130,150,26,q) for j,q in enumerate(('#FF7FA2','#8C6BE8','#F4F6FB','#39B8F0'))]; k.c.restore()
            if sk>0: stokin(k,18,yy-10*d-30*sk,.95*sk,.1*math.sin(t*4),1)
            k.rr(-316,yy+44*d,632,150,20,'#E3A56C'); k.rr(-316,yy+44*d,632,40,20,WH,.16); k.circ(0,yy+44*d+76,20,'#8A5430')
        else: k.rr(-300,yy,600,150,20,'#DDA06A'); k.rr(-300,yy,600,40,20,WH,.14); k.circ(0,yy+76,20,'#8A5430')
    k.end()
def my26(k,g,t,D):
    P=[0,D.w('Dia')-.05,X_(D,'Isteri')-.05,X_(D,'Suami',1)-.05,D.w('Kadang')-.05,D.w('Jadi')-.05]; b,u=now(P,t); C_=['#39B8F0','#FF7A3C','#2BB673','#FFB52E','#B47CFF','#FF7FA2']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        op=.5+.5*math.sin(t*5.2); laci(k,W/2,960,1.0,u,op*.8); face(k,'aiman',300+60*math.sin(t*2.6),430,150,'worry',u,'#9FD8E8',(math.sin(t*2.6),1)); x=D.w('sepuluh')-.1; q=spr(t,x,.45)
        if q>0: v=e3(t,x,.8); k.lay(745,430,q); k.circ(0,0,136,WH); shade(k,-130,-130,260,260,130,24,.12,20); k.circ(0,0,136,WH); ring(k,0,0,112,v,'#FF4B1F',20,.0); txt(k,0,-14,f'{int(10*v)}',120,IK,'D9'); txt(k,0,62,'minit',42,'#6B7188','D7'); k.end()
        z=D.w('jumpa')-.15; stamp(k,W/2,1200,'TAK JUMPA!',t-z,120) if t>z else 0
    elif b==1:
        x=D.w('Sayang')-.05; q=t-x; face(k,'aiman',W/2+(8*math.sin(t*50) if 0<q<.7 else 0),1010,220,'talkangry' if D.amp(t)>.25 and q>0 else 'shock',u,'#9FD8E8'); 
        if q>0: [ (k.c.new_path(),k.c.arc(W/2,1040,270+300*((q*1.1+i/3)%1),0,7),k.st('#FF4B1F',10,.45*(1-(q*1.1+i/3)%1))) for i in range(3)]; wbub(k,W/2,420,'SAYANG!',q,170) if t<D.w('stokin')-.1 else wbub(k,W/2,460,'Stokin saya hilang!',t-D.w('stokin')+.1,124,mw=760)
    elif b==2:
        x=D.w('buka')-.1; j=X_(D,'Dua')-.1; jm=D.w('jumpa',1)-.15; op=io(t,x,.35); sk=spr(t,jm,.5); laci(k,W/2,980,1.0,u,op,sk,t); face(k,'hana',W/2-250+250*io(t,P[2],.6)-200,440,160,'calm' if t<jm else 'happy',u,'#FFC2D4',(.6,1))
        if t>j: q=spr(t,j,.4); k.lay(770,440,q); k.circ(0,0,140,'#2BB673'); txt(k,0,-14,'2',170,WH,'D9'); txt(k,0,84,'saat',50,WH,'D8'); k.end()
        stamp(k,W/2,1215,'JUMPA!',t-jm-.1,140,'#2BB673',-.05) if t>jm+.1 else 0
    elif b==3:
        x=D.w('Tadi')-.05; stokin(k,W/2,1150,1.7*spr(u,.1,.5),.06*math.sin(t*4),1); face(k,'aiman',310,830,185,'shock' if t<x or D.amp(t)<.3 else 'talk',u,'#9FD8E8',(1,.6)); face(k,'hana',780,830,175,'calm',u-.1,'#FFC2D4',(-1,0)); wbub(k,W/2,440,'Tadi memang TAK ADA!',t-x,104,mw=760) if t>x else 0
    elif b==4:
        a=D.w('mata')-.1; h=D.w('kepala')-.4; l=D.w('Kalau')-.05; n=D.w('nampak')-.25
        for i,(yy,at,hd,c1) in enumerate(((560,P[4]+.25,'DALAM KEPALA','#5B6BFF'),(1010,l,'DALAM LACI','#FF4B1F'))):
            s=spr(t,at,.5)
            if s>0: k.lay(W/2,yy,s); soft(k,-420,-190,840,380,60,'#FFFFFF','#F3F5FB'); txt(k,-370,-120,hd,58,c1,'D9','lm'); stokin(k,170,20,1.05 if i==0 else 1.25,.07*math.sin(t*3),i); k.end()
        if t>n: q=spr(t,n,.42); k.lay(W/2,788,q); k.circ(0,0,92,'#FF2B4A'); [k.rr(-46,yy,92,18,9,WH) for yy in(-30,14)]; k.line([(30,-58),(-30,58)],WH,16); k.end()
    else:
        x=D.w('berapa')-.1; e=D.end; 
        if t<x: q=D.w('gaduh')-.1; face(k,'aiman',330,800,190,'happy',u,'#9FD8E8',(1,0)); face(k,'hana',750,800,190,'happy',u-.1,'#FFC2D4',(-1,0)); z=spr(t,q,.5); (k.lay(W/2,520,z*(1+.05*math.sin(t*8))),icon(k,'hati',0,0,240,'#FF3B5C'),k.end()) if z>0 else 0
        else:
            v=(t-x)/max(.8,e-x); n=int(1+26*cl(v*1.15)**1.4); face(k,'hana',W/2,880,210,'tired',9,'#FFC2D4',(math.sin(t*3),-.3)); Q=[(230,420),(820,470),(250,1190),(850,1190),(180,790),(905,800)]
            for i,(xx,yy) in enumerate(Q): wbub(k,xx,yy,'Sayang!',t-x-i*.22,62,'#39B8F0','#1B7FC0',1 if xx<500 else -1)
            k.lay(W/2,520,1+.10*max(0,math.sin(t*16))); txt(k,0,0,f'{n}x',190,'#FF4B1F','D9'); k.end()
def cv26(k,g): w_bg(k,1,'#39B8F0'); headl(k,['STOKIN','SAYA HILANG!'],470,'putih',190,(1,)); laci(k,W/2,1230,1.15,9,1.,1.,1); face(k,'aiman',215,860,150,'shock',9,'#9FD8E8',(1,1)); face(k,'hana',865,860,150,'tired',9,'#FFC2D4',(-1,0))
# ---------- neon: do not lend your account ----------
def orang(k,x,y,z,col='#0B0B12',a=1.): k.lay(x,y,z); k.c.new_path(); k.c.move_to(-120,130); k.c.curve_to(-120,10,-60,-10,0,-10); k.c.curve_to(60,-10,120,10,120,130); k.c.close_path(); k.f(col,a); k.ell(0,-70,66,76,col,a); k.rr(-52,-92,104,30,15,'#FF3355',a); [k.circ(sx*24,-77,8,WH,a) for sx in(-1,1)]; k.end()
def kadb(k,g,x,y,z,u,rot=0.):
    s=spr(u,0,.5)*z
    if s>0: k.lay(x,y,s,rot); shade(k,-300,-180,600,360,44,40,.4); k.c.save(); k.rr(-300,-180,600,360,44); k.c.clip(); k.grad(-300,-180,600,360,'#7A4BFF','#2A1A7A'); k.circ(230,-150,210,WH,.08); k.c.restore(); k.rr(-250,-70,96,72,14,'#FFD98A'); txt(k,-250,-126,'BANK ANDA',46,WH,'D8','lm'); txt(k,-250,60,'•••• •••• •••• 1234',50,WH,'D6','lm'); txt(k,-250,130,'NAMA ANDA',44,'#D9CEFF','D6','lm'); k.end()
def my27(k,g,t,D):
    P=[0,D.w('Bunyinya')-.05,D.w('Tapi')-.05,X_(D,'Ini')-.05,D.w('Kad',0)-.05,D.w('Dah')-.05]; b,u=now(P,t); red=io(t,P[2]-.1,.5)*(1-io(t,P[5],.5)); n_bg(k,g,t,mix('#5B22F0','#D0143C',red*.9),mix('#CDB6FF','#FFB0A0',red)); emit(k,g)
    if b==0:
        x=D.w('tiga')-.15; y=D.w('pinjam')-.2; s=spr(t,.02,.55); glass(k,90,430,900,470*s,60,'#0D0D17',.95,.3); comet(k,g,90,430,900,470,60,t,('#2ED573',PU),.36,a=s); emit(k,g,grain=0); txt(k,154,520,'TAWARAN MUDAH',56,'#9CFFC0','D8','lm',cl(t/.3)); v=300*io(t,x,.6); txt(k,W/2,690,f'+ RM{v:,.0f}',176,WH,'D9',c2='#7CFFB0'); txt(k,W/2,826,'sebulan, tanpa kerja',58,'#A9AEC4','D6',a=io(t,D.w('sebulan')-.1,.2))
        if t>y: pilo(k,W/2,990,'"Pinjam akaun bank saja"',spr(t,y,.45),'#FF7FA2',1,60); kadb(k,g,W/2,1240,.62,t-D.w('akaun')+.1,-.05)
    elif b==1:
        x=D.w('duit')-.4; v=300*(1+int(cl((t-x)/1.3)*3)) if t>x else 0; baki(k,g,600,120+v,u,x); txt(k,W/2,460,'SENANG SANGAT...',96,WH,'D9',a=cl(u/.2)); [pilo(k,W/2,1090+i*120,f'+ RM300',spr(t,x+i*.42,.4),'#2ED573',1,60) for i in range(3)]
    elif b==2:
        mg=D.w('mangsa')-.5; nm=D.w('Nama')-.1; cx,cy=W/2,800
        for i,(n,xx) in enumerate((('mak',210),('ayah',W/2),('sofea',870))): ava(k,n,xx,420,92*spr(u,.05+i*.1,.5),'sad','#FF8FA6',CH[n]['shirt'],(0,1))
        txt(k,W/2,560,'MANGSA SCAM',48,'#FF8FA6','D8',a=cl((t-mg)/.25)); s=spr(u,.3,.5); k.lay(cx,cy,s); k.rr(-330,-92,660,184,50,'#12121E'); k.rr(-330,-92,660,184,50); k.st('#FFD60A',6); txt(k,0,-28,'AKAUN ANDA',84,WH,'D9'); txt(k,0,46,'duit lalu di sini',46,'#FFD98A','D6'); k.end(); orang(k,cx,1160,.95*spr(u,.5,.5),'#3A0A18'); txt(k,cx,1336,'PENIPU',50,'#FF6A84','D8',a=cl((u-.6)/.3))
        for i in range(12):
            p=((t*.9+i/12)%1)
            if u>.5 and (p<.5 or i%3==1): sx=(210,W/2,870)[i%3]; xx,yy=(sx+(cx-sx)*p*2,575+130*p*2) if p<.5 else (cx,905+125*(p-.5)*2); g.circ(xx,yy,22,'#2ED573',.5); k.circ(xx,yy,20,'#2ED573'); txt(k,xx,yy+1,'RM',20,'#06210F','D9')
        emit(k,g,grain=0)
        if t>nm: stamp(k,cx,800,'NAMA: ANDA',t-nm,128,'#FF2B4A',-.06)
    elif b==3:
        x=D.w('dipenjara')-.15; y=D.w('tujuh')-.2; headl(k,['KELDAI','AKAUN'],520,'neon',220,(1,),t-D.w('keldai')+.15) if t>D.w('keldai')-.15 else txt(k,W/2,520,'INI DIPANGGIL...',100,WH,'D9',a=cl(u/.2)) 
        if t>x:
            f=e3(t,x,.35); k.c.save(); k.rr(140,800,800,430,50); k.c.clip(); k.rr(140,800,800,430,50,'#1A0A12'); ava(k,'zul',W/2,1060,150,'sad','#FF8FA6','#3A1420',(0,1)); [k.rr(196+i*124,800-440*(1-f),30,430,10,'#8C93B0') for i in range(6)]; k.rr(140,800-440*(1-f),800,30,4,'#6A7090'); k.c.restore(); k.rr(140,800,800,430,50); k.st('#FF3355',6)
        if t>y: stamp(k,W/2,1290,'HINGGA 7 TAHUN',t-y,104,'#FF2B4A',-.03)
    elif b==4:
        headl(k,['JANGAN BAGI'],350,'neon',130,(0,),t-D.w('Jangan')+.1) if t>D.w('Jangan')-.1 else txt(k,W/2,350,'3 BENDA INI',110,WH,'D9',a=cl(u/.2)); kad(k,470,t-P[4],'kotak','Kad bank','ATM atau debit','#FF3355'); kad(k,700,t-D.w('nombor')+.1,'silang','Nombor PIN','atau kata laluan','#FF3355'); kad(k,930,t-D.w('akaun',3)+.1,'cari','Akaun bank','walaupun kosong','#FF3355'); pilo(k,W/2,1250,'walaupun kawan sendiri',spr(t,D.w('walaupun')-.1,.45),'#FFD60A',1,62)
    else:
        x=D.w('Telefon')-.1; y=D.w('laporan')-.3; headl(k,['DAH TERLANJUR?'],440,'neon',124,(),u); kad(k,600,t-x,'tel','Telefon bank anda','minta bekukan akaun','#2ED573',240,sz=66) if t>x else 0; kad(k,890,t-y,'betul','Buat laporan polis','jangan tunggu esok','#4F8CFF',240,sz=66) if t>y else 0
def cv27(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); headl(k,['PINJAM AKAUN','RM300 SEBULAN?','BOLEH PENJARA!'],520,'neon',170,(2,)); kadb(k,g,W/2,1090,1.0,9,-.07); k.lay(W/2,1090,1,.06); [k.rr(-330+i*126,-230,26,460,10,'#C9CEDD') for i in range(6)]; k.end()
# ---------- chat: the flower picture every morning ----------
def gbunga(k,g,x,y,z,u,rot=0.,a=1.,tx='Selamat Pagi',mati=0.):
    s=spr(u,0,.5)*z
    if s<=0: return
    k.lay(x,y,s,rot); shade(k,-290,-210,580,420,44,34,.4); k.rr(-296,-216,592,432,46,WH); k.c.save(); k.rr(-280,-200,560,400,36); k.c.clip(); k.grad(-280,-200,560,400,mix('#FFE8A8','#8A90A8',mati),mix('#FF9EC0','#5A6078',mati)); k.circ(200,-140,90,mix('#FFF3C0','#A8AEC4',mati)); 
    for i,(fx,fy,r,q) in enumerate(((-210,130,66,'#FF4F8A'),(-100,160,56,'#FFFFFF'),(10,140,70,'#FF7A3C'),(120,160,58,'#FFFFFF'),(220,130,68,'#E0457B'),(-250,20,40,'#FFFFFF'),(250,30,40,'#FFD0DC'))): k.line([(fx,fy),(fx+8,fy+110)],mix('#3F9A4A','#5A6078',mati),9); flower(k,fx,fy,r,mix(q,'#9AA0B8',mati),1,i*.5)
    txt(k,3,-65,tx,80,'#7A1F4A','D9',a=.35,lv=2); txt(k,0,-70,tx,80,WH,'D9'); txt(k,0,8,'Semoga sihat selalu',42,WH,'D7'); k.c.restore(); k.end()
def kucing(k,x,y,z):
    k.lay(x,y,z); O='#F2A33A'; [k.poly([(sx*30,-86),(sx*104,-150),(sx*106,-34)],O) for sx in(-1,1)]; [k.poly([(sx*52,-88),(sx*92,-122),(sx*92,-58)],'#FFC9A8') for sx in(-1,1)]; k.ell(0,0,122,104,O); k.ell(0,40,66,46,'#FFF1DC'); [k.line([(i*26,-96),(i*20,-62)],'#B86A1A',10) for i in(-1,0,1)]
    for sx in(-1,1): k.ell(sx*46,-10,19,25,'#1A1620'); k.circ(sx*40,-20,7,WH); [k.line([(sx*52,34+j*12),(sx*140,26+j*24)],WH,4,.8) for j in(0,1)]
    k.poly([(-13,20),(13,20),(0,36)],'#E0457B'); k.c.new_path(); k.c.arc(-15,38,15,0,3.14); k.st('#7A3A1A',6); k.c.new_path(); k.c.arc(15,38,15,0,3.14); k.st('#7A3A1A',6); k.end()
def my28(k,g,t,D):
    r_=D.w('Rupanya')-.05; P=[0,D.w('Mak')-.05,D.w('Kita')-.05,D.w('Satu')-.05,r_,D.w('Baru')-.05]; b,u=now(P,t); sd=io(t,P[3],.6)*(1-io(t,P[5],.6)); h_bg(k,g,t,.35*sd if b<5 else 0); emit(k,g); GRP=lambda st,typ=0: h_head(k,t,'ayah','Keluarga Kita',st,9 if b else t+.3,typing=typ,mood='happy' if b!=3 else 'calm')
    if b==0:
        x=D.w('gambar')-.3; GRP('Ayah, Mak, Pak Long, anda'); z=spr(t,.05,.5); k.rr(W/2-130,456,260,70,35,WH,.14*z); txt(k,W/2,491,'7:00 pagi',42,'#C9CFEA','D6',a=z); 
        if t>x: ava(k,'ayah',118,1090,74*spr(t,x,.5),'happy',WH,CB[1],(1,0)); gbunga(k,g,560,900,1.18,t-x,.012*math.sin(t*2))
        elif t>.3: h_dots(k,t,960,t-.3,-1,'ayah','happy')
        if t>D.w('Selamat')-.05: pilo(k,W/2,1250,'"Selamat pagi semua"',spr(t,D.w('Selamat')-.05,.45),'#FFD60A',1,62)
    elif b==1:
        x=D.w('Pak')-.1; GRP('Ayah, Mak, Pak Long, anda'); h_msg(k,g,0,510,'mak','Minum air suam waktu pagi, bagus untuk badan',u,-1,74,.6,'happy',mw=640,fc=(1,0))
        if t>x: q=spr(t,x,.5); ava(k,'oldm' if 'oldm' in CH else 'ayah',118,1240,74*q,'happy',WH,CB[1],(1,0)); k.lay(500,1100,q); shade(k,-250,-190,500,380,44,30,.35); k.rr(-256,-196,512,392,46,WH); k.rr(-240,-180,480,360,36,'#8FD6F2'); k.end(); kucing(k,500,1110+6*math.sin(t*6),1.05*q)
    elif b==2:
        x=D.w('Baca')-.05; y=D.w('Tak')-.05; z=D.w('senyapkan')-.25
        if t<z:
            GRP('Ayah, Mak, Pak Long, anda'); gbunga(k,g,W/2,760,1.05,9); [ (k.line([(W/2-60+i*40,1066),(W/2-36+i*40,1092),(W/2+10+i*40,1036)],'#4FA8FF',13) if t>x else 0) for i in(0,1)]; txt(k,W/2,1170,'Dibaca',72,'#AEB6D4','D7',a=cl((t-x)/.2)) if t<y else stamp(k,W/2,1190,'TAK BALAS',t-y,110,'#FF2B4A',-.04)
        else:
            q=t-z; on=io(t,z+.35,.25); s=spr(q,0,.5); k.lay(W/2,760,s); k.rr(-420,-230,840,460,64,'#1B2240'); k.rr(-420,-230,840,460,64); k.st(WH,3,.2); txt(k,-350,-120,'Keluarga Kita',70,WH,'D8','lm'); txt(k,-350,60,'Senyapkan group',64,'#C9CFEA','D6','lm'); k.rr(186,14,180,92,46,mix('#4A5068','#FF3355',on)); k.circ(232+88*on,60,38,WH); k.end(); txt(k,W/2,1090,'tiada bunyi',66,'#FF8FA6','D7',a=on)
    elif b==3:
        x=D.w('tak',1)-.1; s2=D.w('sunyi')-.4; GRP('tiada mesej baru'); hh=7+int(min(2,max(0,(t-P[3])/1.2))); k.rr(W/2-150,456,300,76,38,WH,.12); txt(k,W/2,494,f'{hh}:00 pagi',46,'#C9CFEA','D6'); q=spr(u,.1,.5); k.lay(W/2,820,q); k.rr(-330,-240,660,480,50,WH,.04); k.rr(-330,-240,660,480,50); k.st('#8C93B0',5,.7); txt(k,0,-10,'?',230,'#8C93B0','D8',a=.7) ; k.end(); txt(k,W/2,1160,'tiada gambar bunga',64,'#FF8FA6','D7',a=cl((t-x)/.25)); 
    elif b==4:
        x=D.w('Tapi')-.05
        if t<x:
            s=spr(u,0,.5); sh=7*math.sin(t*40)*math.exp(-u*3); k.lay(W/2+sh,790,s,-.06); shade(k,-210,-370,420,740,60,40,.45); k.rr(-210,-370,420,740,60,'#0B0E1C'); k.rr(-210,-370,420,740,60); k.st('#5A6284',8); k.rr(-184,-330,368,660,34,'#151A30'); [k.line([(20,-60),(p,q_)],'#C9D2F0',6,.85) for p,q_ in((-180,-250),(-60,-330),(140,-320),(182,-120),(180,90),(60,320),(-120,300),(-182,60))]; k.line([(-90,-160),(40,-200),(110,-60),(70,90),(-70,110),(-90,-160)],'#C9D2F0',5,.7); k.end(); ava(k,'ayah',250,1210,110*s,'worry',WH,'#2F8F5B',(1,-1)); pilo(k,660,1210,'telefon rosak',spr(u,D.w('rosak')-P[4]-.1,.45),'#FF7FA2',1,64)
        else:
            GRP('semua sedang menaip...'); h_msg(k,g,0,480,'mak','Ayah mana?',t-x,-1,80,0,'worry',fc=(1,0)); h_msg(k,g,0,690,'zul','Tak angkat telefon',t-x-.45,1,70,0,'worry',mw=740,fc=(-1,0)); h_msg(k,g,0,900,'sofea','Siapa di rumah?',t-x-.95,-1,76,0,'worry',mw=740,fc=(1,0)); h_msg(k,g,0,1110,'zul','Saya balik sekarang!',t-x-1.5,1,68,0,'shock',mw=760)
    else:
        s1=D.w('Selamat',1)-.1; m=D.w('maksudnya')-.1; h1=D.w('sihat')-.1; i1=D.w('ingat')-.15; e=D.w('Esok')-.05
        if t<m: headl(k,['BARU FAHAM'],560,'chat',130,(),u) if t<s1 else gbunga(k,g,W/2,800,1.35,t-s1,.01*math.sin(t*2))
        elif t<e: ava(k,'ayah',W/2,520,170*spr(t,m,.5),'happy',WH,'#2F8F5B',(0,.3)); kad(k,770,t-h1,'betul','Ayah sihat','hari ini pun','#2ED573',210,sz=74) if t>h1 else 0; kad(k,1020,t-i1,'hati','Ayah ingat kamu','setiap pagi','#FF5C8A',210,sz=74) if t>i1 else 0
        else: GRP('dalam talian'); gbunga(k,g,430,740,.95,9); ava(k,'ayah',100,930,66,'happy',WH,CB[1],(1,0)); h_msg(k,g,0,1070,'zul','Selamat pagi, ayah!',t-e-.15,1,88,.5,'happy',mw=640); [ (lambda p:(k.lay(720+60*math.sin(i*2+t*3),1050-420*p,.8),icon(k,'hati',0,0,90,'#FF5C8A') if p<.9 else 0,k.end()))(((t-e)*.6+i*.2)%1) for i in range(5)] if t>e+.6 else 0
def cv28(k,g): h_bg(k,g,1,.1); emit(k,g); headl(k,['KENAPA AYAH','HANTAR BUNGA','TIAP PAGI?'],500,'chat',170,(1,)); gbunga(k,g,W/2,1130,1.4,9,-.05); ava(k,'ayah',190,1420,130,'happy',WH,'#2F8F5B',(1,-1))
# ---------- glass: Lake Kenyir, the water rises over the hills ----------
def _keny():
    if os.path.exists('keny_0.npy'): return
    w,h=WW,HH; Y,X=np.mgrid[0:h,0:w].astype(np.float32); im=vg(w,h,[(0,'#2B7FD4'),(.22,'#7CC3F0'),(.40,'#FFF0CC'),(1,'#FFF0CC')]); c=fbm(w,h,560,210,13,6,.55); m=np.clip((c-.5)*5,0,1)*np.clip(1-(Y/h-.32)*7,0,1); im=over(im,rgb('#FFFFFF'),m*.85); d=np.hypot(X-360,Y-520); im+=np.exp(-(d/240)**1.2)[...,None]*rgb('#FFE09A')*.55; np.save('keny_0.npy',np.dstack([np.clip(im,0,1)[...,::-1]*255,np.full((h,w),255)]).astype(np.uint8))
    x=np.arange(w,dtype=np.float32); L=[(870,[(120,150,150),(420,190,190),(760,140,150),(1080,210,200),(1400,150,150)],'#5F93A8','#8FBFC4',.35),(1010,[(40,190,170),(560,250,190),(1010,170,140),(1330,270,190)],'#2F7A66','#7FBF86',.6),(1170,[(250,300,190),(800,210,140),(1180,330,200)],'#1F6A3A','#86C552',.9),(1420,[(-20,360,230),(620,190,150),(1500,420,260)],'#134A26','#5FA83C',1.2)]
    for i,(base,B,c1,c2,st) in enumerate(L):
        top=np.full(w,base+190.,np.float32)
        for cx,hh,sw in B: top=np.minimum(top,base+190-(hh+150)*np.exp(-((x-cx)/sw)**2*.9))
        top+=(fbm(w,8,60,8,60+i,4,.6)[4]-.5)*(26+14*i); n=fbm(w,h,40+14*i,34+10*i,70+i,5,.66); big=fbm(w,h,300,200,90+i,3); m=np.clip((Y-top[None]-(n-.5)*(20+16*i))/2.5,0,1); l=np.clip(.55+(big-.5)*1.6+(n-.5)*st-np.clip((Y-top[None])/700,0,.5),0,1)[...,None]; col=rgb(c1)*(1-l)+rgb(c2)*l; col+=np.exp(-np.clip(Y-top[None],0,999)/16)[...,None]*.25*rgb('#FFF3B0'); a=m[...,None]; np.save(f'keny_{i+1}.npy',np.dstack([np.clip(col,0,1)[...,::-1]*a*255,a*255]).astype(np.uint8))
    n=fbm(w,900,240,13,5,5,.62); r=np.clip((n-.54)*5,0,1)[...,None]; y=np.linspace(0,1,900)[:,None,None]; wt=(rgb('#7FE0CF')*(1-y)+rgb('#0B6E78')*y)*(1-.0*r)+r*.22*rgb('#EFFFF6'); np.save('keny_w.npy',np.dstack([np.clip(np.broadcast_to(wt,(900,w,3)),0,1)[...,::-1]*255,np.full((900,w),255)]).astype(np.uint8))
_ky={}
def ksurf(n):
    if n not in _ky: _ky[n]=surf(np.ascontiguousarray(np.load(f'keny_{n}.npy')))
    return _ky[n]
YW=(900,1040,1215,1480)
def kenyir(k,t,z,cx,cy,lv):
    """lv 0 = the valley before the dam, 1 = the lake of today"""
    _keny(); c=k.c; c.save(); c.translate(W/2-cx*z,H/2-cy*z); c.scale(z,z); c.set_source_surface(ksurf(0),0,0); c.paint()
    for i in range(1,5):
        c.set_source_surface(ksurf(i),0,0); c.paint(); yw=YW[i-1]+(1-lv)*430
        if yw<2060:
            c.save(); c.rectangle(0,yw,WW,HH-yw+400); c.clip(); off=18*math.sin(t*.5+i); 
            for j in(0,1): c.set_source_surface(ksurf('w'),0,yw+j*898); c.paint()
            c.save(); c.translate(0,2*yw); c.scale(1,-1); c.set_source_surface(ksurf(i),off*.3,0); c.paint_with_alpha(.42); c.restore()
            for j in range(5): p=(t*.10+j*.2)%1; xx=(j*331+i*211)%WW; yy=yw+16+p*170; c.new_path(); c.move_to(xx-90,yy); c.line_to(xx+90,yy); k.st(WH,3,.35*math.sin(math.pi*p))
            c.restore(); c.new_path(); c.move_to(0,yw); c.line_to(WW,yw); k.st('#EFFFF0',4,.45)
    c.restore()
    for y0,y1,a0,a1 in((0,760,.46,0),(1230,1920,0,.52)): lg=cairo.LinearGradient(0,y0,0,y1); lg.add_color_stop_rgba(0,.02,.12,.22,a0); lg.add_color_stop_rgba(1 if a0 else .3,.02,.12,.22,a1); c.set_source(lg); c.rectangle(0,y0,W,y1-y0); c.fill()
    k.sf.flush(); q=cv2.GaussianBlur(cv2.resize(arr(k),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9); q=np.ascontiguousarray(cv2.add(cv2.convertScaleAbs(q,alpha=.90),np.full_like(q,16))); q[...,3]=255; k._q=q; k.fr=surf(q)
def botrumah(k,x,y,s,t):
    k.lay(x,y+5*math.sin(t*1.3),s,.008*math.sin(t)); k.ell(0,66,300,20,'#083A44',.35); k.rr(-280,20,560,50,24,'#F4F1E8'); k.rr(-280,44,560,26,12,'#C9562B'); k.rr(-230,-80,430,104,14,'#FFF6E2'); [k.rr(-206+i*82,-56,58,50,8,'#2F6E86') for i in range(5)]; k.rr(-256,-102,486,30,12,'#C9562B'); k.rr(-190,-170,330,72,10,'#FFF6E2',.95); [k.rr(-166+i*78,-152,54,36,6,'#2F6E86') for i in range(4)]; k.rr(-212,-190,376,26,10,'#8A3A1E'); k.end()
def ikan(k,x,y,z,t,col='#E8A53A'):
    k.lay(x,y,z,.06*math.sin(t*3)); w_=14*math.sin(t*7); k.poly([(-96,0),(-168,-52+w_),(-150,0),(-168,52+w_)],mix(col,'#B5451F',.4)); k.ell(0,0,116,50,col); k.ell(-6,-14,96,30,WH,.25); [k.c.new_path() or k.c.arc(-56+i*30,4,17,-1.2,1.2) or k.st('#B5651F',4,.6) for i in range(4)]; k.poly([(-26,-44),(34,-44),(-10,-84)],mix(col,'#B5451F',.4)); k.circ(74,-8,11,WH); k.circ(77,-8,6,'#14161F'); k.end()
def my29(k,g,t,D):
    du=D.w('Dulu')-.1; P=[0,X_(D,'Ini')-.05,D.w('Bila')-.05,D.w('Yang')-.05,X_(D,'Di')-.05,D.w('Kalau')-.05]; b,u=now(P,t); ar=D.w('naik')-.35; lv=1-io(t,du,1.5); lv=max(lv,io(t,P[1]-.1,.5)); lv=min(lv,1-io(t,P[2]-.05,.5)) if b>=2 else lv
    if b>=2: lv=max(1-io(t,P[2]-.05,.6),io(t,ar,2.3))
    z=1.02+.008*t+(.10*e3(t,P[3],1.)*(1-io(t,P[4],1.)) if b>=3 else 0); cx=750+46*math.sin(t*.22); kenyir(k,t,z,cx,1010,lv)
    if b>=4: botrumah(k,W*.5+(-420+(t-P[4])*74),1215,.92,t)
    emit(k,g,1.1,.8)
    if b==0: (headl(k,['INI PULAU?'],400,'kaca',150,(0,),t) if t<du else 0,headl(k,['PUNCAK BUKIT!'],400,'kaca',130,(0,),t-D.w('puncak')+.15) if t>D.w('puncak')-.15 else 0)
    elif b==1: l_pin(k,0,300,0,'Tasik Kenyir','Terengganu',u,.05,[('Terbesar di Malaysia',D.w('paling')-P[1]-.1)],940)
    elif b==2:
        n=D.w('sembilan')-.1; s=spr(t,n,.5)
        if s>0: v=int(1978+7*io(t,n,1.4)); k.lay(W/2,400,s); k.c.translate(-W/2,-400); kaca(k,240,290,600,220,70,1,dark=.35); txt(k,W/2,372,f'{v}',150,WH,'D9'); txt(k,W/2,468,'empangan siap' if v==1985 else 'empangan dibina',46,'#EFFFF6','D6'); k.end()
        if t>ar: pilo(k,W/2,610,'air naik...',spr(t,ar,.45),'#7FE0CF',1,64)
    elif b==3:
        x=D.w('tiga')-.1; s=spr(t,x,.5)
        if s>0: v=340*io(t,x,1.3); k.lay(W/2,430,s); k.c.translate(-W/2,-430); kaca(k,190,290,700,290,80,1,dark=.35); txt(k,W/2,400,f'± {v:,.0f}',190,WH,'D9'); txt(k,W/2,524,'pulau',64,'#EFFFF6','D7'); k.end()
        else: headl(k,['PUNCAK BUKIT','JADI PULAU'],420,'kaca',130,(1,),u)
    elif b==4:
        for i,(x,a_) in enumerate((('Air terjun',D.w('air')),('Gua',D.w('gua')),('Ikan kelah',D.w('ikan')),('Rumah bot',D.w('rumah')))):
            q=spr(t,a_-.1,.5)
            if q>0: y=270+i*150; k.lay(W/2,y+60,q); k.c.translate(-W/2,-y-60); kaca(k,150,y,780,122,60,min(1,q),dark=.28); k.circ(216,y+61,34,WH); icon(k,'betul',216,y+61,50,'#0E7F5A',14); txt(k,280,y+61,x,60,WH,'D7','lm'); (ikan(k,800,y+61,.62,t) if i==2 else 0); k.end()
    else: headl(k,['PERGI DENGAN','SIAPA?'],480,'kaca',150,(1,),u)
def cv29(k,g): kenyir(k,1,1.05,750,1010,1); botrumah(k,540,1330,1.1,0); emit(k,g,1.1,.8); headl(k,['SEMUA PULAU INI','DULUNYA','PUNCAK BUKIT!'],560,'kaca',165,(2,))
def bg29(k,g,t): kenyir(k,t,1.08,750,1010,1); botrumah(k,540,1600,1.05,t); emit(k,g,1.1,.8)
# ---------- light spheres: ten minutes in the car ----------
def _krt(c): c.new_path(); c.move_to(-400,110); c.curve_to(-420,20,-390,-10,-300,-24); c.curve_to(-230,-130,-180,-190,-60,-196); c.curve_to(90,-200,160,-170,232,-40); c.curve_to(330,-28,400,-10,404,50); c.line_to(400,110); c.close_path()
def kereta(k,g,x,y,z,t,on=0.,c1='#2E8BFF',c2='#9CD8FF',amp=.1,a=1.,r=150):
    """a glass car with one light sphere at the wheel"""
    k.lay(x,y,z); _krt(k.c); k.f('#0B0F1E',.80*a); k.end(); orb(k,g,x-20*z,y-62*z,r*z,t,amp,c1,c2,1,1,700,.75); emit(k,g); k.lay(x,y,z); _krt(k.c); k.st('#DCE4FF',7,.95*a); k.line([(-296,-24),(-190,-22)],'#C9D4FF',4,.6*a); k.line([(150,-38),(232,-40)],'#C9D4FF',4,.6*a); [ (k.circ(sx,112,76,'#070A14',a),k.c.new_path(),k.c.arc(sx,112,76,0,7),k.st('#DCE4FF',7,.9*a),k.circ(sx,112,26,'#C9D4FF',.5*a)) for sx in(-240,240)]; k.rr(366,18,36,36,12,mix('#4A5270','#FFF0B0',on),a); k.end()
    if on>.02: g.glow(x+430*z,y+40*z,260*z,'#FFF0B0',.7*on)
    emit(k,g,grain=0)
def my30(k,g,t,D):
    P=[0,D.w('Sepuluh')-.05,X_(D,'Isteri')-.05,D.w('Padahal')-.05,X_(D,'Isteri',1)-.05,D.w('Jadi')-.05]; b,u=now(P,t); a=D.amp(t); T1,T2,K1,K2='#2E8BFF','#9CD8FF','#FF7A9C','#FFD0A8'; ps=D.w('Padahal')-.05; ok=io(t,ps+.4,2.6); hc1,hc2=mix('#6A7090',T1,ok),mix('#A8AEC4',T2,ok); o_bg(k,g,t,mix('#1E2A6A','#2E6BFF',ok),mix('#3A2050','#C93A7A',.4+.6*ok),.55+.3*a)
    if b in(0,1,3):
        en=D.w('Enjin')-.1; on=1-io(t,en+.35,.4) if b==0 else 0; cx=W/2-560*(1-e3(t,-.2,1.)) if b==0 else W/2; cy=880; kereta(k,g,cx,cy,1.08,t,on,hc1,hc2,.08+.3*a*(b==3),r=150*(1+.10*ok*(b==3)))
        if b==0:
            pilo(k,W/2,440,'dah sampai rumah',spr(t,D.w('sampai')-.1,.45)*(t<en),'#9CD8FF',1,66); pilo(k,W/2,440,'enjin: MATI',spr(t,en,.45),'#8C93B0',1,66) if en<=t<D.w('duduk')-.2 else 0; headl(k,['MASIH DUDUK'],450,'orb',130,(),t-D.w('duduk')+.2) if t>D.w('duduk')-.2 else 0
        elif b==1:
            p=cl(u/max(1.,P[2]-P[1]-.3)); r=int(600*p); txt(k,W/2,470,f'{r//60:02d}:{r%60:02d}',230,WH,'D8'); k.rr(190,610,700,16,8,WH,.15); k.rr(190,610,max(16,700*p),16,8,'#FFD9A0'); txt(k,W/2,1180,'cuma diam',66,'#C9CFEA','D6',a=cl((t-D.w('Cuma')+.1)/.3))
        else:
            L=('bos marah','jalan sesak','kerja tak siap','bil bulan ini')
            for i,l in enumerate(L):
                q=t-ps-.5-i*.55
                if q>0: v=cl(q/2.4); xx=W/2+(-1)**i*(120+230*v); yy=700-360*v; pilo(k,xx,yy,l,spr(q,0,.4)*(1-.25*v),'#8C93B0',(1-v**2.5)*(1-cl((t-D.w('Supaya')+.2)/.2)),56)
            if t>D.w('Supaya')-.05: headl(k,['PENAT TINGGAL','DI LUAR'],430,'orb',110,(1,),t-D.w('Supaya')+.05)
    elif b==2:
        s=spr(u,0,.55); f=D.w('fikir')-.2; q=D.w('Dia',1)-.05 if D.w('Dia',1)>f else f+.6; k.lay(W/2,760,s); k.rr(-300,-330,600,660,30,'#1A1030',.7); k.end(); orb(k,g,W/2,800,190*s,t,.10+.4*a,K1,K2,1-.4*io(t,f,.5),1,900,.55); emit(k,g); k.lay(W/2,760,s); k.rr(-300,-330,600,660,30); k.st('#FFD9A0',14,.9); k.line([(0,-330),(0,330)],'#FFD9A0',10,.55); k.line([(-300,0),(300,0)],'#FFD9A0',10,.55); k.poly([(-300,-330),(-300,330),(-210,250),(-236,-330)],'#C93A7A',.55); k.poly([(300,-330),(300,330),(210,250),(236,-330)],'#C93A7A',.55); k.rr(-340,330,680,34,12,'#FFD9A0'); k.end(); pilo(k,W/2,1250,'"Dia tak nak balik ke?"',spr(t,q,.45),K1,1,66) if t>q else 0
    elif b==4:
        s=spr(u,0,.55); x=D.w('bilik')-.2; m=D.w('masa')-.2; k.lay(W/2,790,s); k.rr(-250,-380,500,760,26,'#1A1030',.75); k.end(); orb(k,g,W/2,830,165*s,t,.10+.35*a,K1,K2,1,1,900,.6); emit(k,g); k.lay(W/2,790,s); k.rr(-250,-380,500,760,26); k.st('#9CD8FF',12,.9); k.circ(196,40,18,'#9CD8FF'); k.end(); pilo(k,W/2,360,'bilik air',spr(t,x,.45),'#9CD8FF',1,66) if x<t<m else 0; [k.circ(W/2+(i*137%380)-190,1130-((t*90+i*113)%560),10+i%3*7,'#CFEFFF',.35) for i in range(12)] if t>x else 0; headl(k,['MASA SENDIRI'],350,'orb',116,(0,),t-m) if t>m else 0
    else:
        x=D.w('Lepas')-.05; q=D.w('Hari')-.1; n=io(t,x,1.2); d=300-130*n; orb(k,g,W/2-d,790,200,t,(.1+.4*a*(t>q)),T1,T2,1,1,800,.55); orb(k,g,W/2+d,790,200,t+5,.12,K1,K2,1,1,800,.55); g.glow(W/2,790,420,'#FFF0D0',.4*n); emit(k,g)
        if t<x: headl(k,['BAGI 10 MINIT'],440,'orb',130,(0,),t-D.w('sepuluh')+.15) if t>D.w('sepuluh')-.15 else 0
        else: headl(k,['"HARI INI,','PENAT TAK?"'],1180,'orb',130,(1,),t-q) if t>q else pilo(k,W/2,440,'satu soalan',spr(t,x+.3,.45),'#FFD9A0',1,70)
def cv30(k,g): o_bg(k,g,1,'#2E6BFF','#C93A7A'); emit(k,g); kereta(k,g,W/2,1180,1.18,1,0); headl(k,['KENAPA SUAMI','DUDUK LAMA','DALAM KERETA?'],560,'orb',165,(2,))
V5=dict(
 my26=dict(st='putih',cv=cv26,fn=my26,q=['BERAPA KALI','SEHARI?'],sfx=lambda D:[(.05,'pop',.8)]+[(.2+i*.6,'whoosh',.3) for i in range(5)]+[(D.w('jumpa')-.15,'err'),(D.w('Sayang')-.05,'imp',.6),(D.w('stokin',1)-.1,'pop'),(D.w('buka')-.1,'whoosh'),(X_(D,'Dua')-.1,'pop'),(D.w('jumpa',1)-.1,'ding'),(D.w('Tadi')-.05,'imp',.5),(D.w('mata')-.1,'pop'),(D.w('Kalau')-.05,'pop',.85),(D.w('nampak')-.25,'err'),(D.w('gaduh')-.1,'shim')]+[(D.w('berapa')-.1+i*.22,'pop',.8+.08*i) for i in range(6)]),
 my27=dict(st='neon',cv=cv27,fn=my27,q=['PERNAH DAPAT','TAWARAN INI?'],sfx=lambda D:[(0,'shim')]+tyv(D,D.w('tiga')-.15,.6,12)+[(D.w('tiga')+.45,'ding'),(D.w('pinjam')-.2,'pop',.8)]+[(D.w('duit')-.4+i*.42,'ding',1+.08*i) for i in range(3)]+[(D.w('Tapi'),'imp',.6),(D.w('Nama')-.1,'imp',.8),(D.w('Nama')-.05,'err'),(D.w('keldai')-.15,'whoosh'),(D.w('dipenjara')-.15,'imp',.9),(D.w('tujuh')-.2,'imp',.7),(D.w('Kad'),'pop'),(D.w('nombor')-.1,'pop',.9),(D.w('akaun',3)-.1,'pop',.8),(D.w('Jangan')-.1,'err'),(D.w('Dah'),'whoosh'),(D.w('Telefon')-.1,'ding'),(D.w('laporan')-.3,'ding',1.1)]),
 my28=dict(st='chat',cv=cv28,fn=my28,q=['DAH BALAS','AYAH HARI INI?'],mu='shafin_sad_piano',sfx=lambda D:[(D.w('gambar')-.3,'pop'),(D.w('Selamat')-.05,'drop'),(D.w('Mak'),'pop',.9),(D.w('Pak')-.1,'pop',1.1),(D.w('Baca'),'click'),(D.w('Tak'),'err'),(D.w('senyapkan')+.1,'click'),(D.w('Satu'),'swell',2.,73),(D.w('sunyi')-.4,'swell',1.6,65),(D.w('Rupanya'),'imp',.6),(D.w('Tapi'),'pop'),(D.w('Tapi')+.45,'pop',1.1),(D.w('Tapi')+.95,'pop',.95),(D.w('Tapi')+1.5,'pop',1.15),(D.w('Selamat',1)-.1,'shim'),(D.w('sihat')-.1,'ding'),(D.w('ingat')-.15,'shim',.9),(D.w('Esok')+.1,'pop'),(D.w('Esok')+.7,'shim',1.1)]),
 my29=dict(st='kaca',cv=cv29,fn=my29,bg=bg29,q=['PERGI DENGAN','SIAPA?'],sfx=lambda D:[(0,'swell',1.6,131),(D.w('Dulu')-.1,'swell',1.8,82),(D.w('puncak')-.15,'imp',.5),(X_(D,'Ini'),'shim'),(D.w('paling')-.1,'drop')]+tyv(D,D.w('sembilan')-.1,1.4,14)+[(D.w('naik')-.35,'swell',2.4,98),(D.w('puncak',1)-.1,'whoosh')]+tyv(D,D.w('tiga')-.1,1.3,24)+[(D.w('tiga')+1.2,'ding'),(D.w('air')-.1,'pop'),(D.w('gua')-.1,'pop',1.06),(D.w('ikan')-.1,'pop',1.12),(D.w('rumah')-.1,'pop',1.18),(D.w('Kalau'),'shim')]),
 my30=dict(st='orb',cv=cv30,fn=my30,q=['HARI INI,','PENAT TAK?'],mu='shafin_sad_piano',sfx=lambda D:[(.1,'whoosh',.5),(D.w('sampai')-.1,'pop',.8),(D.w('Enjin')+.3,'drop',.7),(D.w('duduk')-.2,'swell',1.8,82),(D.w('Sepuluh'),'whoosh',.4)]+tyv(D,D.w('Sepuluh')+.1,2.,10)+[(X_(D,'Isteri'),'whoosh',.4),(D.w('fikir'),'swell',1.6,73),(D.w('Padahal'),'shim',.8)]+[(D.w('Padahal')+.5+i*.55,'drop',.9-.06*i) for i in range(4)]+[(D.w('Supaya'),'imp',.4),(D.w('bilik')-.2,'pop',.8),(D.w('masa')-.2,'shim'),(D.w('sepuluh')-.1,'ding'),(D.w('Lepas'),'swell',2.,131),(D.w('Hari')-.1,'shim',1.1)]),
)
VID={**VID,**V5}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet if m=='sh' else render)(v,VID)
