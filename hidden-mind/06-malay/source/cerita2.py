from cerita import *
import cerita as _c
def wal(k,x,y,z=1,col='#19B45B',tx='e-WALLET'): stk(k,lambda s:(s.rr(x-190*z,y-250*z,380*z,500*z,56*z,INK),s.rr(x-168*z,y-228*z,336*z,456*z,40*z,col),s.text(x,y-120*z,tx,54*z,WH,'Arch'),s.rr(x-120*z,y-40*z,240*z,150*z,24*z,WH),s.text(x,y+34*z,'RM',96*z,col,'Anton')),1,x,y)
def bnk(k,x,y,z=1,col='#1B4FA8',tx='BANK'): stk(k,lambda s:(s.poly([(x-240*z,y-120*z),(x,y-270*z),(x+240*z,y-120*z)],col),s.rr(x-240*z,y-120*z,480*z,50*z,6,'#143A80'),[s.rr(x-200*z+i*120*z,y-66*z,56*z,220*z,8,CREAM) for i in range(4)],s.rr(x-250*z,y+156*z,500*z,56*z,8,'#143A80'),s.text(x,y-166*z,'RM',70*z,G,'Anton'),s.text(x,y+184*z,tx,42*z,WH,'Arch')),1,x,y)
def shld(s,x,y,z,col): s.lay(x,y,z); c=s.c; c.new_path(); c.move_to(0,-190); c.curve_to(60,-150,120,-140,160,-140); c.curve_to(160,20,120,130,0,200); c.curve_to(-120,130,-160,20,-160,-140); c.curve_to(-120,-140,-60,-150,0,-190); s.f(col); s.end()
# 6. e-wallet
def f0(k,t): bg(k,t,'teal'); q=boing(t,.05); k.lay(290,880,q); k.c.translate(-290,-880); wal(k,290,880,1.15); k.end(); q=boing(t,k.D*.5); k.lay(790,900,max(q,.001)); k.c.translate(-790,-900); bnk(k,790,900,.95); k.end(); k.text(545,890,'=',200*boing(t,.6),G,'Anton',stroke=10,sc=INK); ttl(k,t,[('SAMA KE?',G)],.1,340,170)
def f1(k,t): bg(k,t,'merah'); wal(k,290,900,1.1); bnk(k,790,920,.92); q=boing(t,.45); stk(k,lambda s:(s.text(545,900,'≠',10,G,'Arch'),s.line([(480,860),(610,860)],G,34),s.line([(480,940),(610,940)],G,34),s.line([(590,790),(500,1010)],'#FF3B3B',34)),q,545,900); big_(k,t,'TAK SAMA!',.4,350,180,'#FF3B3B')
def f2(k,t):
    bg(k,t,'biru'); D=k.D; stk(k,lambda s:(shld(s,540,860,2.3,'#0B7A55'),s.text(540,760,'PIDM',150,G,'Anton')),boing(t,.05),540,860); q=boing(t,D*.32); strip(k,540,930,'RM250,000',150,q,WH,INK,-.02); ttl(k,t,[('DUIT DI BANK',WH),('DILINDUNGI',G)],.1,300,130); strip(k,540,1235,'setiap orang, setiap bank ahli',72,boing(t,D*.62),INK,WH,.012)
def f3(k,t): bg(k,t,'ungu'); fon(k,540,880,1.1,lambda s:(bankhd(s,'#5B2A9D'),s.text(0,-160,'Bank digital',54,INK,'Arch'),s.text(0,-60,'BERLESEN',84,'#5B2A9D','Anton'),s.lay(0,150,.62),shld(s,0,0,1,'#0B7A55'),s.check(0,-10,80),s.end())); ttl(k,t,[('BANK DIGITAL PUN SAMA',G)],.05,300,112)
def f4(k,t): bg(k,t,'oren'); wal(k,540,900,1.5,'#19B45B'); big_(k,t,'BUKAN DEPOSIT',.35,340,150,'#FF3B3B')
def f5(k,t): bg(k,t,'oren'); wal(k,400,920,1.25,'#19B45B'); q=boing(t,.1); stk(k,lambda s:(shld(s,790,900,1.15,'#8E8E9C'),s.line([(690,790),(890,1010)],'#FF3B3B',34),s.line([(890,790),(690,1010)],'#FF3B3B',34)),q,790,900); ttl(k,t,[('TAK DILINDUNGI',WH),('SECARA LANGSUNG',G)],.05,300,128)
def f6(k,t): bg(k,t,'ungu'); ppl(k,t,'hana',540,'talk','point',1.5); big_(k,t,'SATU LAGI...',.03,340,160)
def f7(k,t): bg(k,t,'biru'); w=math.sin(t*30)*6*(t<1.4); k.lay(540+w,900,1,.06*ez(t,.4,.6)); k.c.translate(-540,-900); bnk(k,540,900,1.4); k.end(); (k.line([(500,640),(560,760),(500,860),(570,980)],INK,12) if t>.5 else 0); ttl(k,t,[('HANYA KALAU',WH),('BANK GAGAL',G)],.05,300,140)
def f8(k,t): bg(k,t,'merah'); ppl(k,t,'aiman',330,'shock','face',1.3,shake=.5); stk(k,lambda s:(s.head(800,900,130,'angry',(-1,0),'none',0,'#D9A074'),s.poly([(640,880),(640,700),(960,700),(960,880),(900,850),(700,850)],INK),s.rr(660,860,280,56,20,INK),s.circ(745,888,12,WH),s.circ(855,888,12,WH)),boing(t,.2),800,900); [money(k,480+((t*260+i*110)%330),1130-i*30,.8,-.2) for i in range(3)]; ttl(k,t,[('KENA SCAM?',WH),('TAK DIGANTI','#FF3B3B')],.05,300,140)
def f9(k,t): bg(k,t,'hijau'); D=k.D; q=boing(t,D*.12); k.lay(290,900,max(q,.001)); k.c.translate(-290,-900); bnk(k,290,900,.95); k.end(); q=boing(t,D*.55); k.lay(800,900,max(q,.001)); k.c.translate(-800,-900); wal(k,800,900,.95); k.end(); strip(k,290,1190,'DUIT BESAR',80,boing(t,D*.25),G,INK,-.03); strip(k,800,1190,'BELANJA',80,boing(t,D*.65),WH,INK,.02); ttl(k,t,[('CARA SELAMAT',G)],.05,340,150)
def f10(k,t): rmh(k,t,'ruang'); [ppl(k,t,n,x,'happy','none',s,at=.08*i) for i,(n,x,s) in enumerate((('ayah',210,1.2),('mak',470,1.2),('aiman',720,1.2),('hana',930,1.1)))]; ttl(k,t,[('KONGSI DENGAN',WH),('KELUARGA',G)],.05,300,136)
# 7. plastik dalam plastik
def bag(s,x,y,z,c,fl=0): s.lay(x,y,z); s.c.new_path(); s.c.arc(-46,-110,44,3.14,6.283); s.st(c,16); s.c.new_path(); s.c.arc(46,-110,44,3.14,6.283); s.st(c,16); s.poly([(-110,-110),(110,-110),(130,120),(-130,120)],c); s.poly([(-110,-110),(-40,-110),(-60,120),(-130,120)],WH,.22); s.end()
CB=['#FF6B6B','#FFD60A','#3FB8F0','#5BD16A','#FF8FAB','#FFB52E']
def kab(k,t,op): stk(k,lambda s:(s.rr(150,560,780,640,20,'#8A5230'),s.rr(180,590,720,580,10,'#3B2418'),[bag(s,300+(i%4)*160,800+(i//4)*250,.72,CB[i%6]) for i in range(8)] if op>.2 else 0,s.rr(180,590,360*(1-op)+.1,580,6,'#C98B57'),s.rr(900-360*(1-op),590,360*(1-op)+.1,580,6,'#C98B57')))
def g0(k,t): rmh(k,t,'dapur'); kab(k,t,ez(t,k.D*.45,.5)); ttl(k,t,[('BUKA KABINET DAPUR',G)],.05,320,124)
def g1(k,t): bg(k,t,'hijau'); n=min(9,int(t/k.D*14)); stk(k,lambda s:(bag(s,540,980,2.7,'#FF6B6B'),[bag(s,400+(i%3)*140,820+(i//3)*110,.62,CB[(i+1)%6]) for i in range(n)])); ttl(k,t,[('PLASTIK',WH),('PENUH PLASTIK',G)],.05,300,146)
def tub(s,x,y,z,lid=1): s.lay(x,y,z); s.poly([(-190,-90),(190,-90),(160,150),(-160,150)],'#FFF1D6'); s.poly([(-184,-40),(184,-40),(172,60),(-172,60)],'#FF8FAB'); s.text(0,10,'AISKRIM',68,WH,'Arch'); (s.rr(-210,-140,420,60,24,'#C9416F') if lid else 0); s.end()
def g2(k,t): bg(k,t,'pink'); stk(k,lambda s:tub(s,540,900,1.7),boing(t,.05)*(1+.02*math.sin(t*12)),540,900); big_(k,t,'AISKRIM?!',.15,350,180)
def g3(k,t): bg(k,t,'pink'); ppl(k,t,'zul',330,'happy','up',1.3); stk(k,lambda s:tub(s,790,1100,1.0)); big_(k,t,'JANGAN GEMBIRA DULU',.05,340,120,'#FF3B3B')
def fish(s,x,y,z,r=0): s.lay(x,y,z,r); s.ell(0,0,120,40,'#9FB0C4'); s.poly([(100,0),(170,-46),(170,46)],'#7F92A8'); s.circ(-70,-8,9,INK); [s.line([(-20+i*36,-24),(-20+i*36,24)],'#7F92A8',5) for i in range(3)]; s.end()
def g4(k,t): bg(k,t,'malam'); q=boing(t,.15); stk(k,lambda s:([fish(s,430+i*110,720-(i%2)*70-60*q,1.15,-.9+i*.45) for i in range(3)],tub(s,540,980,1.7,0))); ppl(k,t,'zul',0,'sad') if 0 else 0; big_(k,t,'IKAN MASIN!',.1,340,180)
def g5(k,t): rmh(k,t,'dapur'); ppl(k,t,'hana',400,'worry','chin',1.45); stk(k,lambda s:bag(s,820,1210,1.4,'#FFD60A')); ttl(k,t,[('KENAPA SUSAH',WH),('NAK BUANG?',G)],.05,300,140)
def g6(k,t): bg(k,t,'ungu'); ppl(k,t,'hana',540,'worry','none',1.4,look=(0,-1)); think(k,560,430,lambda s:s.text(0,6,'RUGI!',120,MER,'Anton'),boing(t,.15),1.25)
def g7(k,t): rmh(k,t,'dapur'); ppl(k,t,'mak',400,'talk','point',1.45,look=(1,0)); stk(k,lambda s:bag(s,830,1230,1.3,'#5BD16A')); bubl(k,620,350,'Mana tahu, nanti guna!',boing(t,.3),-1,64,G)
def g8(k,t): bg(k,t,'oren',1); k.rr(0,0,k.W,k.H,1,'#6B3A1A',.28); stk(k,lambda s:s.man(380,s.F,1.0,mood='sad',look=(1,.3),hair='maya',skin='#E3B48A',shirt='#6A4BB0',pants='#5A3D8A',plain=1),1,380,k.F); stk(k,lambda s:(s.ell(780,1300,150,34,WH),s.ell(780,1286,90,24,'#FFF6E0')),boing(t,.4),780,1300); ttl(k,t,[('MAK MEMBESAR',WH),('WAKTU SUSAH',G)],.05,300,136)
def g9(k,t): bg(k,t,'hijau'); D=k.D; stk(k,lambda s:bag(s,300,900,1.7,'#FF6B6B'),boing(t,.05),300,900); k.text(540,880,'=',210*boing(t,D*.4),G,'Anton',stroke=10,sc=INK); [money(k,800+i*22,850+i*46,1.45*boing(t,D*.5+i*.1),-.12) for i in range(3)]; ttl(k,t,[('BUANG BARANG',WH),('= BUANG DUIT',G)],.05,300,136)
def g10(k,t): rmh(k,t,'dapur'); ppl(k,t,'aiman',760,'angry','fold',1.3,look=(-1,0)); ppl(k,t,'mak',330,'worry','none',1.35,look=(1,0)); big_(k,t,'JANGAN MARAH MAK',.05,340,132)
def g11(k,t): bg(k,t,'merah'); ppl(k,t,'mak',540,'calm','none',1.4); big_(k,t,'KEDEKUT',.03,360,170,WH); g=ez(t,.5,.25); (k.line([(250,376),(250+580*g,350)],'#FF3B3B',28) if g>0 else 0)
def g12(k,t): rmh(k,t,'dapur'); pelukan(k,t,'aiman','mak'); heart(k,540,440,1.0*boing(t,.3)*(1+.07*math.sin(t*8))); 
# 8. tiga benda
def rafl(s,x,y,z,r=0):
    s.lay(x,y,z,r)
    for i in range(5): a=i*1.2566-1.57; s.ell(math.cos(a)*170,math.sin(a)*170,150,118,'#D8433B',1,a); R=random.Random(i); [s.circ(math.cos(a)*170+R.uniform(-90,90),math.sin(a)*170+R.uniform(-70,70),R.uniform(9,18),'#FFC9B0') for _ in range(9)]
    s.circ(0,0,118,'#B02A26'); s.circ(0,0,86,'#6B1414'); [s.circ(math.cos(i*.9)*44,math.sin(i*.9)*44,9,'#FFC9B0') for i in range(7)]; s.end()
def hutan(k,t):
    def f(q):
        q.grad(0,0,q.W,q.H,'#BFF0C8','#0B5A3C')
        for j,(c,y,n) in enumerate((('#7FCF8F',520,7),('#3FA868',700,6),('#1F7F4F',900,5))):
            for i in range(n+1): x=i*q.W/n+(j%2)*70; q.rr(x-16,y,32,900,6,'#5A3A2A' if j else '#7FA07F'); q.circ(x,y-20,130+j*24,c); q.circ(x-90,y+50,90+j*20,c); q.circ(x+90,y+40,95+j*20,c)
        q.poly([(0,1330),(1080,1290),(1080,1920),(0,1920)],'#0B4A32')
    cached(k,('hutan',),f); [k.ell((i*260+t*40)%1200-60,560+i*170+math.sin(t*2+i)*20,9,6,G,.8) for i in range(6)]
def h0(k,t): bg(k,t,'biru'); [key(k,250+i*290,860,str(i+1),boing(t,.2+i*.25),[G,'#5BD16A','#FF8FAB'][i],1.1) for i in range(3)]; ttl(k,t,[('3 BENDA LUAR BIASA',G),('DI MALAYSIA',WH)],.05,300,126)
def h1(k,t): hutan(k,t); stk(k,lambda s:rafl(s,540,960,1.15,.05*math.sin(t*2)),boing(t,.05),540,960); pin(k,t,'RAFFLESIA','BUNGA GERGASI',1)
def h2(k,t): hutan(k,t+3); stk(k,lambda s:rafl(s,560,980,1.35,.05*math.sin(t*2)),1,560,980); ppl(k,t,'sofea',150,'shock','up',.62,dy=-30); big_(k,t,'PALING BESAR DI DUNIA',.05,340,116)
def h3(k,t): hutan(k,t+5); stk(k,lambda s:rafl(s,700,1060,.95),1,700,1060); ppl(k,t,'zul',270,'calm','none',1.05,look=(1,0),lean=22); big_(k,t,'BAUNYA?',.03,340,180,WH)
def h4(k,t): hutan(k,t+6); stk(k,lambda s:rafl(s,720,1060,.95),1,720,1060); [k.line([(600+i*110+math.sin(t*5+j*.6+i)*16,820-j*26) for j in range(9)],'#C6E84A',12,.85) for i in range(3)]; ppl(k,t,'zul',250,'shock','face',1.15,shake=1); big_(k,t,'DAGING BUSUK!',.05,340,150,'#FF3B3B')
def h5(k,t): hutan(k,t); ppl(k,t,'zul',400,'happy','point',1.0); ppl(k,t,'sofea',720,'happy','up',1.0,at=.15); pin(k,t,'TAMAN NEGARA','HUTAN HUJAN TROPIKA',2)
def h6(k,t): hutan(k,t+4); n=int(130*min(1,t/(k.D*.75))); strip(k,540,840,f'{n} JUTA',250,boing(t,.1),G,INK,-.04); strip(k,560,1080,'TAHUN LEBIH',130,boing(t,k.D*.55),INK,WH,.02); ttl(k,t,[('USIA HUTAN INI',WH)],.05,340,136)
def h7(k,t): bg(k,t,'hijau'); [stk(k,lambda s,x=x,h=h,c=c,n=n:(s.rr(x-24,1270-h,48,h,10,'#7A4A2B'),s.circ(x,1270-h,150*z,c),s.circ(x-90*z,1310-h,110*z,c),s.circ(x+90*z,1310-h,110*z,c)),boing(t,a),x,1270) for x,h,c,n,z,a in((310,620,'#1F7F4F','',1.0,.05),(780,380,'#7FCF8F','',.7,.3))]; k.text(310,1335,'Taman Negara',52,WH,'Arch',stroke=7,sc=INK); k.text(790,1335,'Amazon',52,WH,'Arch',stroke=7,sc=INK); ttl(k,t,[('LEBIH TUA',WH),('DARIPADA AMAZON',G)],.05,290,136)
def h8(k,t): kundasang(k,t); ppl(k,t,'aiman',360,'happy','up',1.1,dy=20); ppl(k,t,'hana',700,'happy','none',1.08,at=.15,dy=20); pin(k,t,'GUNUNG KINABALU','SABAH',3)
def h9(k,t): kundasang(k,t+4); n=int(4095*min(1,t/(k.D*.7))); strip(k,540,900,f'{n:,} m'.replace(',',' ') if 0 else f'{n:,} METER',190,boing(t,.05),G,INK,-.04); ttl(k,t,[('TERTINGGI DI MALAYSIA',WH)],.1,330,116)
def h10(k,t): bg(k,t,'biru'); [stk(k,lambda s,i=i:plane(s,((t*260+i*420)%1500)-200,520+i*190,1.1,-.06)) for i in range(3)]; ppl(k,t,'sofea',540,'happy','wave',1.0,dy=20); ttl(k,t,[('ORANG DATANG',WH),('DARI JAUH',G)],.05,290,140)
def h11(k,t): bg(k,t,'oren'); ppl(k,t,'zul',330,'worry','chin',1.35); ppl(k,t,'sofea',770,'talk','givel',1.3,look=(-1,0)); ttl(k,t,[('KITA PULA,',WH),('DAH PERGI KE BELUM?',G)],.05,300,126)
# 9. tak ada apa-apa
def i0(k,t): rmh(k,t,'ruang'); ppl(k,t,'aiman',760,'worry','none',1.38,look=(-1,0)); ppl(k,t,'hana',310,'sad','fold',1.35,look=(-1,.3)); bubl(k,680,370,'Kenapa ni?',boing(t,.3),1,72)
def i1(k,t): rmh(k,t,'ruang'); ppl(k,t,'aiman',780,'calm','none',1.25,look=(-1,0)); ppl(k,t,'hana',330,'sad','fold',1.45,look=(-1,.3)); bubl(k,480,340,'Tak ada apa-apa.',boing(t,.35),-1,72,'#FFD6E2',700)
def hpn(k,x,y,z=1): k.glow(x,y,230*z,CY,.45); k.lay(x,y,z,.12); k.rr(-52,-86,104,172,20,INK); k.rr(-42,-74,84,148,12,CY); k.end()
def i2(k,t): rmh(k,t,'ruang'); ppl(k,t,'hana',300,'sad','fold',1.3,look=(-1,.4)); ppl(k,t,'aiman',760,'happy','none',1.42,look=(0,1),lh=(-60,-330),rh=(60,-330),front='both'); hpn(k,760,k.F-490,1.0); ttl(k,t,[('SAMBUNG SCROLL...',WH)],.1,330,132)
def i3(k,t): bg(k,t,'merah'); ppl(k,t,'aiman',540,'shock','face',1.4,shake=.7); big_(k,t,'SILAP BESAR!',.03,340,170,'#FF3B3B')
def i4(k,t):
    bg(k,t,'ungu'); D=k.D; ppl(k,t,'hana',540,'sad','fold',1.2,dy=20); strip(k,540,330,'"TAK ADA APA-APA"',124,boing(t,.05),WH,INK,-.02); k.text(540,452,'maksudnya',54,WH,'Arch',stroke=6,sc=INK) if t>D*.25 else 0; strip(k,540,560,'SAYA TERLUKA',130,boing(t,D*.40),'#FF3B3B',WH,.015); strip(k,540,1240,'PENAT NAK TERANGKAN',100,boing(t,D*.70),G,INK,-.02)
def i5(k,t): bg(k,t,'oren'); ppl(k,t,'aiman',540,'worry','chin',1.4); [k.text(200+j*340,640+math.sin(t*4+j)*24,'?',190*boing(t,.05+j*.08),G if j%2==0 else WH,'Anton',stroke=10,sc=INK) for j in(0,2)]; ttl(k,t,[('BUKAN NAK SURUH TEKA',WH)],.05,330,112)
def i6(k,t): rmh(k,t,'bilik'); ppl(k,t,'hana',540,'worry','none',1.5,look=(.5,-.6)); q=boing(t,.35); think(k,560,436,lambda s:(hrt(s,-60,10,.55,'#FF3B5C'),s.text(80,6,'?',150,INK,'Anton')),q,1.2)
def i7(k,t): rmh(k,t,'ruang'); g=ez(t,.25,.5); ppl(k,t,'aiman',420,'calm','give',1.4,look=(1,.6)); stk(k,lambda s:table(s,790,360,h=230)); hpn(k,600+190*g,k.F-480+190*g,1-.1*g); big_(k,t,'LETAK TELEFON',.05,340,150)
def i8(k,t): rmh(k,t,'ruang'); sofaB(k); ppl(k,t,'hana',330,'sad','fold',1.2,look=(-.5,.4),dy=-30); ppl(k,t,'aiman',690,'calm','none',1.25,look=(-1,0),frm=1200,dy=-30); ttl(k,t,[('DUDUK SEBELAH DIA',G)],.1,320,128)
def i9(k,t): rmh(k,t,'ruang'); sofaB(k); ppl(k,t,'hana',330,'calm','none',1.2,look=(1,0),dy=-30); ppl(k,t,'aiman',690,'happy','givel',1.25,look=(-1,0),dy=-30); bubl(k,600,390,'Saya ada di sini.',boing(t,.25),1,66,G)
def i10(k,t): rmh(k,t,'ruang'); sofaB(k); ppl(k,t,'hana',360,'happy','give',1.22,look=(1,0),dy=-30); ppl(k,t,'aiman',690,'happy','givel',1.25,look=(-1,0),dy=-30); heart(k,530,520,.9*boing(t,.35)*(1+.07*math.sin(t*8)))
def i11(k,t): bg(k,t,'teal'); ppl(k,t,'aiman',800,'calm','none',1.2,look=(-1,0)); ppl(k,t,'hana',340,'talk','point',1.42,look=(1,0)); ttl(k,t,[('ISTERI PUN,',WH),('CAKAP TERUS TERANG',G)],.05,300,122)
def i12(k,t):
    bg(k,t,'malam'); ppl(k,t,'aiman',540,'worry','none',1.3,look=(0,1),lh=(-120,-300),rh=(120,-300),front='both'); k.glow(540,k.F-430,300,'#C7B8F5',.6); k.circ(540,k.F-430,120,'#B79AF0',.92); k.circ(505,k.F-470,30,WH,.6); k.text(540,k.F-425,'?',130,INK,'Anton'); big_(k,t,'BUKAN AHLI NUJUM',.05,340,136)
# 10. gaji
def kal(k,x,y,d,q,col): stk(k,lambda s:(s.rr(x-190,y-190,380,400,36,WH),s.rr(x-190,y-190,380,110,36,col),s.rr(x-190,y-120,380,40,1,col),s.text(x,y-132,d,60,WH,'Arch'),s.text(x,y+66,'RM' if col!=MER else 'RM 7',150 if col!=MER else 120,INK,'Anton')),q,x,y)
def j0(k,t): bg(k,t,'hijau'); kal(k,330,900,'JUMAAT',boing(t,.05),HIJ); ppl(k,t,'zul',770,'happy','up',1.2); [money(k,600+((i*97)%460),((t*520+i*190)%900)+330,.9,math.sin(t*3+i)) for i in range(6)]; big_(k,t,'GAJI MASUK!',.1,340,170)
def j1(k,t): bg(k,t,'malam'); kal(k,330,900,'ISNIN',boing(t,.05),MER); ppl(k,t,'zul',770,'tired','fold',1.2); [fish(k,300+i*250,1290+math.sin(t*5+i)*16,.8,.2) for i in range(2)]; big_(k,t,'NYAWA-NYAWA IKAN',.3,340,132,'#FF3B3B')
def j2(k,t): bg(k,t,'ungu'); ppl(k,t,'zul',540,'worry','up',1.4); big_(k,t,'KENAPA?',.02,340,200)
def j3(k,t): bg(k,t,'oren'); ppl(k,t,'zul',540,'happy','fold',1.45); q=boing(t,.4); stk(k,lambda s:(s.poly([(420,620),(440,500),(500,570),(540,470),(580,570),(640,500),(660,620)],G),s.circ(540,470,14,'#FF3B5C')),q,540,620); ttl(k,t,[('OTAK RASA KAYA',WH)],.05,320,140)
def j4(k,t): bg(k,t,'pink'); ppl(k,t,'zul',430,'talk','point',1.45); bubl(k,610,350,'Tak apa, sekali-sekala!',boing(t,.35),-1,66,G)
def sk(k,t,p,fn,tx,n): bg(k,t,p); stk(k,fn,boing(t,.02),540,880); ttl(k,t,[(tx,WH)],.03,330,146); strip(k,560,1230,'sekali-sekala',110,boing(t,k.D*.45),G,INK,-.03)
def j5(k,t): sk(k,t,'teal',lambda s:(s.poly([(400,700),(680,700),(640,1080),(440,1080)],WH),s.poly([(415,800),(665,800),(648,960),(432,960)],'#7A4A2B'),s.rr(380,650,320,60,24,'#5A3420'),s.line([(560,650),(610,520)],MER,22)),'KOPI MAHAL',1)
def j6(k,t): sk(k,t,'ungu',lambda s:(s.rr(350,700,380,360,16,'#C98B57'),s.rr(350,700,380,80,16,'#A9683C'),s.rr(510,700,60,360,2,G),s.text(450,940,'!',150,INK,'Anton')),'BELI ONLINE',2)
def j7(k,t): sk(k,t,'merah',lambda s:(s.ell(540,960,290,80,WH),s.ell(540,946,210,50,'#E6ECF7'),s.ell(540,890,150,96,'#C98B57'),s.ell(640,920,50,30,'#5BD16A'),s.circ(470,880,34,MER),s.line([(250,760),(250,1040)],WH,20),s.line([(830,760),(830,1040)],WH,20)),'MAKAN LUAR',3)
def j8(k,t): bg(k,t,'malam'); n=min(7,int(t/k.D*10)+1); [strip(k,540+(-1)**i*70,470+i*118,'sekali-sekala',86,boing(t,i*k.D/10,.35),[G,WH,'#FF8FAB'][i%3],INK,(-1)**i*.05) for i in range(n)]; big_(k,t,'SETIAP HARI!',k.D*.6,340,160,'#FF3B3B')
def j9(k,t): bg(k,t,'teal'); ppl(k,t,'hana',540,'happy','point',1.5); big_(k,t,'CUBA CARA INI',.03,340,160)
def j10(k,t): bg(k,t,'hijau'); D=k.D; stk(k,lambda s:(s.poly([(400,800),(680,800),(730,900),(730,1180),(350,1180),(350,900)],'#BFE6FF'),s.rr(400,740,280,70,16,INK),s.text(540,1040,'SIMPAN',74,INK,'Arch'),[s.rr(370,1170-34*i,340,30,4,'#2E9E63') for i in range(int(1+3*min(1,t/D)))]),1); y=440+290*ez(t,D*.55,.5); money(k,540,y+60,1.5,.05); strip(k,820,620,'RM50',120,boing(t,D*.68),G,INK,.06); ttl(k,t,[('ASINGKAN DULU',G)],.05,300,140)
def j11(k,t): bg(k,t,'oren'); [key(k,280+i*510,880,str(i+1),boing(t,.05+i*.25),['#5BD16A',G][i],1.1) for i in(0,1)]; k.text(280,1090,'simpan',66,WH,'Arch',stroke=8,sc=INK); k.text(790,1090,'belanja',66,WH,'Arch',stroke=8,sc=INK); ttl(k,t,[('BARU BELANJA',G)],.05,330,150)
def j12(k,t): bg(k,t,'ungu'); ppl(k,t,'zul',540,'happy','fold',1.4); heart(k,860,640,.6*boing(t,.3)); big_(k,t,'BAYAR DIRI DULU',.03,340,146)
def j13(k,t): bg(k,t,'hijau'); ppl(k,t,'zul',330,'happy','up',1.3); kal(k,800,900,'HUJUNG',boing(t,.1),HIJ); [money(k,730+i*60,1230-i*16,.9,.1*i) for i in range(3)] if t>.5 else 0; ttl(k,t,[('HUJUNG BULAN',WH),('MASIH ADA DUIT!',G)],.1,300,136)
for v,c,n in(('my06','f',11),('my07','g',13),('my08','h',12),('my09','i',13),('my10','j',14)): SC[v]=[(i,globals()[f'{c}{i}']) for i in range(n)]
CV.update(my06=([('DUIT DALAM',WH),('e-WALLET',G),('SELAMAT KE?','#FF3B3B')],'aiman','worry','chin','teal',('AWAK SIMPAN DUIT','DI MANA?'),'shafin_main_bgm'),
 my07=([('RUMAH AWAK PUN',WH),('ADA BENDA INI?',G)],'mak','happy','point','hijau',('RUMAH AWAK','ADA TAK?'),'shafin_main_bgm'),
 my08=([('3 BENDA',G),('LUAR BIASA',WH),('DI MALAYSIA',MER)],'sofea','shock','up','biru',('DAH PERNAH','PERGI KE?'),'shafin_main_bgm'),
 my09=([('BILA ISTERI KATA',WH),('"TAK ADA APA-APA"',G)],'hana','sad','fold','ungu',('ISTERI AWAK PUN','CAKAP MACAM NI?'),'shafin_sad_piano'),
 my10=([('GAJI BARU MASUK',WH),('DAH HABIS?!',G)],'zul','shock','face','merah',('GAJI AWAK TAHAN','BERAPA HARI?'),'shafin_main_bgm'))
