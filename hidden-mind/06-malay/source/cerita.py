from pop import *
TEALC='#05668D'; MER='#C81D4E'; HIJ='#0B7A55'; UNG='#5B2A9D'
def ppl(k,t,n,x,mood='calm',arm='none',s=1.38,at=0,frm=None,look=(0,0),bob=1,shake=0,**a):
    """one character as a paper sticker that jumps in"""
    if t<at: return
    q=boing(t,at,.45) if frm is None else 1; dx=0 if frm is None else (frm-x)*(1-ez(t,at,.5))
    y=k.F+a.pop('dy',0); b=-abs(math.sin(t*3.2+x))*9*bob; j=math.sin(t*44)*6*shake
    stk(k,lambda z:body(z,n,x+dx+j,y+b,s,mood=mood,look=look,**{**AR[arm],**a}),q if frm is None else 1,x,y)
def money(k,x,y,z=1,rot=0,al=1): k.lay(x,y,z,rot); k.rr(-92,-50,184,100,10,'#2E9E63',al); k.rr(-80,-38,160,76,6); k.st('#BFF0CF',4,al); k.circ(0,0,27,'#BFF0CF',al); k.text(0,0,'RM',30,'#1C6B42','Arch'); k.end()
def fon(k,x,y,z,fn,rot=0,glow=1):
    def f(s): s.lay(x,y,z,rot); s.rr(-250,-440,500,880,64,INK); s.rr(-226,-416,452,832,46,'#F4F7FF'); s.rr(-60,-404,120,20,10,INK); fn(s); s.end()
    stk(k,f,1,x,y)
def bankhd(s,c='#1B4FA8'): s.rr(-226,-416,452,150,46,c); s.rr(-226,-320,452,54,1,c); s.rr(-60,-404,120,20,10,INK); s.text(0,-322,'BANK SAYA',42,WH,'Arch')
def key(k,x,y,t,q,col=G,z=1): stk(k,lambda s:(s.rr(x-120*z,y-140*z,240*z,280*z,50*z,col),s.rr(x-120*z,y+92*z,240*z,48*z,30*z,'#000000',.14),s.text(x,y-4,t,230*z,INK,'Anton')),q,x,y) if q>.02 else 0
def big_(k,t,tx,at,y,sz=200,col=G,rot=-.04):
    W=ext.font('Anton',sz).getlength(tx)+sz*.55; sz=min(sz,sz*k.W*.9/W); strip(k,k.W/2,y,tx,sz,boing(t,at),col,INK if col in(G,WH,CREAM) else WH,rot)
def end_strip(k): k.rr(0,k.H-90,k.W,90,1,'#8E1C3D'); songket(k,k.H-96,74,'#8E1C3D',G)
def think(k,x,y,fn,q,z=1):
    if q<=.02: return
    k.lay(x,y,q*z); [k.circ(a,b,r,INK) for a,b,r in((-130,10,98),(0,-46,128),(140,0,106),(40,44,110),(-60,50,98))]; [k.circ(a,b,r-9,WH) for a,b,r in((-130,10,98),(0,-46,128),(140,0,106),(40,44,110),(-60,50,98))]; fn(k); k.end()
# ================= 1. BANK =================
def a0(k,t):
    bg(k,t,'merah'); v=int(8450*max(0,1-max(0,t-.45)/1.1)); sh=math.sin(t*46)*9*(.4<t<1.7)
    for i in range(9):
        u=t-.5-i*.1
        if u>0: money(k,540+(-1)**i*(60+u*430)*(0.6+.12*i),860-u*620+u*u*210+i*8,1.05,u*3*(-1)**i)
    def f(s): bankhd(s); s.text(0,-190,'Baki akaun',40,'#5A6488','Arch'); s.text(0,-100,f'RM {v:,}',84,MER if v<4000 else INK,'Anton'); [s.rr(-190,-10+i*110,380,86,20,'#E3E9F7') for i in range(3)]; s.text(0,33,'Pindahan keluar',34,MER,'Arch')
    fon(k,540+sh,890,1.18,f,-.04)
    ttl(k,t,[('DUIT HILANG!',G)],.1,300,150)
def a1(k,t): bg(k,t,'merah'); ppl(k,t,'hana',540,'shock','face',1.5,shake=.4); [k.text(180+i*360,640+math.sin(t*4+i)*22,'?',200*boing(t,.15+i*.12),G if i%2==0 else WH,'Anton',stroke=10,sc=INK) for i in(0,2)]; ttl(k,t,[('APA PERLU',WH),('BUAT DULU?',G)],.05,290,124)
def a2(k,t): rmh(k,t,'ruang'); ppl(k,t,'aiman',330,'worry','face',look=(1,0),shake=.8); ppl(k,t,'zul',800,'calm','chin',1.2,at=.9,look=(-1,0)); bubl(k,700,430,'Bro, tolong! Duit aku hilang!',boing(t,.7),-1,50)
def a3(k,t): bg(k,t,'ungu'); ppl(k,t,'aiman',540,'sad','fold',1.35); q=boing(t,.05); stk(k,lambda s:(s.line([(320,560),(760,1120)],'#FF3B3B',74),s.line([(760,560),(320,1120)],'#FF3B3B',74)),q,540,840); big_(k,t,'SILAP BESAR',.2,340,150)
def a4(k,t): 
    bg(k,t,'teal'); [key(k,250+i*290,840,'997'[i],boing(t,[.55,1.0,1.4][i]),z=1.12) for i in range(3)]; ttl(k,t,[('TELEFON',WH)],.05,370,170); ppl(k,t,'hana',540,'talk','none',.62,dy=-60,at=.2) if 0 else 0
    q=boing(t,1.65); stk(k,lambda s:(s.rr(420,1110,240,120,60,'#19B45B'),s.text(540,1168,'HUBUNGI',44,WH,'Arch')),q*(1+.05*math.sin(t*9)),540,1170)
def a5(k,t):
    bg(k,t,'teal'); x,y=540,850
    def f(s): s.lay(x,y,2.0); c=s.c; c.new_path(); c.move_to(0,-190); c.curve_to(60,-150,120,-140,160,-140); c.curve_to(160,20,120,130,0,200); c.curve_to(-120,130,-160,20,-160,-140); c.curve_to(-120,-140,-60,-150,0,-190); s.f('#1B4FA8'); s.text(0,-30,'997',150,G,'Anton'); s.end()
    stk(k,f,boing(t,.05),x,y); ttl(k,t,[('PUSAT RESPONS',WH),('SCAM KEBANGSAAN',G)],.25,300,112)
def a6(k,t): bg(k,t,'biru'); stk(k,lambda s:clockf(s,540,860,290,t,7),boing(t,.02),540,860); big_(k,t,'24 JAM',.25,340,190); big_(k,t,'SETIAP HARI',.9,1260,110,WH,.03)
def a7(k,t):
    bg(k,t,'ungu'); on=ez(t,1.5,.25)
    def f(s): bankhd(s); s.text(0,-190,'Keselamatan',40,'#5A6488','Arch'); s.rr(-200,-120,400,220,30,'#FFE1E1'); s.text(0,-68,'KILL SWITCH',50,MER,'Arch'); s.rr(-80,-14,160,84,42,'#C9CFDF' if on<.5 else '#E5343D'); s.circ(-38+76*on,28,34,WH); [s.rr(-190,140+i*100,380,76,20,'#E3E9F7') for i in range(2)]
    fon(k,540,900,1.12,f,.03); X,Y=600+60*(1-ez(t,.6,.8)),1010+300*(1-ez(t,.6,.8)); stk(k,lambda s:(s.limb((X+250,Y+520),(X+190,Y+360),(X+130,Y+230),'#1D7F8C',150),s.limb((X+170,Y+300),(X+120,Y+200),(X+96,Y+150),'#D9A074',118),s.limb((X+96,Y+150),(X+50,Y+80),(X+10,Y+18),'#D9A074',58)),1,X,Y); ttl(k,t,[('CARI "KILL SWITCH"',G)],.1,300,118)
def a8(k,t):
    bg(k,t,'biru'); q=boing(t,.1); x,y=540,870
    def f(s): s.rr(x-190,y-60,380,320,50,G); s.c.new_path(); s.c.arc(x,y-70,120,3.14,6.283); s.st('#8FA3C9',50); s.circ(x,y+70,40,INK); s.rr(x-14,y+80,28,90,10,INK)
    stk(k,f,q,x,y); R=random.Random(3)
    for i in range(18): a=R.random()*6.28; d=300+R.random()*240; r=(18+R.random()*26)*ez(t,.2+i*.03,.3); [k.line([(x+math.cos(a)*d-math.cos(b)*r,y+math.sin(a)*d-math.sin(b)*r),(x+math.cos(a)*d+math.cos(b)*r,y+math.sin(a)*d+math.sin(b)*r)],WH,7,.9) for b in(0,1.05,2.1)] if r>2 else 0
    ttl(k,t,[('AKSES AKAUN',WH),('DIBEKUKAN',G)],.15,300,128)
def a9(k,t):
    bg(k,t,'oren'); k.rr(90,820,900,60,30,INK,.35); g=min(1,t/3.6); k.rr(90,820,900*max(.07,1-g),60,30,'#19B45B' if g<.5 else MER); k.text(540,760,'masa anda',50,WH,'Arch',stroke=6,sc=INK)
    x=140+g*560; [money(k,x-i*70,1040+math.sin(t*9+i)*16,1.1,-.1) for i in(2,1,0)]; ppl(k,t,'aiman',830-90*g,'angry','givel',1.0,dy=30,look=(-1,0)); ttl(k,t,[('LAGI CEPAT',G),('LAGI BESAR PELUANG',WH)],.05,300,122)
def a10(k,t):
    bg(k,t,'hijau')
    def f(s): s.rr(-226,-416,452,150,46,HIJ); s.rr(-226,-320,452,54,1,HIJ); s.rr(-60,-404,120,20,10,INK); s.text(0,-322,'KENALAN BARU',40,WH,'Arch'); s.circ(0,-160,74,'#CFE9DA'); s.text(0,-160,'!',110,HIJ,'Anton'); s.text(0,-26,'SCAM',56,INK,'Arch'); s.text(0,90,'997',170,MER,'Anton'); s.rr(-150,220,300,96,48,G); s.text(0,268,'SIMPAN',46,INK,'Arch')
    fon(k,540,900,1.15*(1+.015*math.sin(t*9)),f); ttl(k,t,[('SIMPAN SEKARANG',G)],.05,300,128)
def a11(k,t): rmh(k,t,'ruang'); ppl(k,t,'mak',330,'happy','give',look=(1,0)); ppl(k,t,'ayah',760,'happy','none',look=(-1,0),old=1,at=.15); heart(k,548,800,.55*boing(t,.6)*(1+.06*math.sin(t*8))); ttl(k,t,[('HANTAR KEPADA',WH),('MAK & AYAH',G)],.3,290,116) if t<9 else 0
# ================= 2. ISTERI NAK LEBIH =================
def sofaB(k,x=540,y=None): stk(k,lambda s:s.sofa(x,(y or k.F)-40,2.1))
def b0(k,t): rmh(k,t,'ruang'); sofaB(k); ppl(k,t,'aiman',330,'tired','none',look=(-1,.4)); ppl(k,t,'hana',700-30*math.sin(t*2.2),'happy','givel',look=(-1,0),lean=-16); [heart(k,[455,520,585][i],560-((t*110+i*80)%230),.26) for i in range(3)]
def b1(k,t): rmh(k,t,'ruang'); sofaB(k); ppl(k,t,'aiman',540,'tired','fold',1.5); k.lay(800,650,boing(t,.15)); k.rr(-110,-56,220,112,20,INK); k.rr(112,-24,18,48,6,INK); k.rr(-96,-42,192,84,12,WH); k.rr(-90,-36,34,72,8,'#FF3B3B'); k.end(); big_(k,t,'BATERI 5%',.25,340,140)
def b2(k,t): bg(k,t,'ungu'); ppl(k,t,'aiman',540,'worry','chin',1.45,look=(.6,-1)); bubl(k,560,350,'Aku ni tak cukup lelaki ke?',boing(t,1.0),-1,62,G,640)
def b3(k,t):
    bg(k,t,'oren'); ppl(k,t,'ayah',780,'talk','pointl',1.3,look=(-1,.4)); stk(k,lambda s:s.man(320,s.F,.92,mood='worry',look=(1,-.6),hair='boy',skin='#D9A074',shirt='#3FB8F0',pants='#26304F',plain=1),1,320,k.F); bubl(k,600,360,'Lelaki mesti sentiasa mahu!',boing(t,.7),1,54)
def b4(k,t):
    bg(k,t,'teal'); 
    for i,(x,h,c,n) in enumerate(((330,.42,'#3FB8F0','SUAMI'),(750,.82,'#FF6F91','ISTERI'))): 
        g=ez(t,.4+i*.35,.9)*h*640; k.rr(x-110,620,220,660,50,INK,.35); k.rr(x-96,1266-g-10,192,g,40,c); k.text(x,1310+20,n,54,WH,'Arch',stroke=6,sc=INK); stk(k,lambda s,x=x,g=g,n=n:s.head(x,1190-g,84,'happy' if n=='ISTERI' else 'calm',(0,0),'td_pink' if n=='ISTERI' else 'side',0,'#F2C9A2' if n=='ISTERI' else '#D9A074'))
    ttl(k,t,[('KEINGINAN',G),('TAK SAMA',WH)],.05,300,130)
def b5(k,t): rmh(k,t,'bilik'); ppl(k,t,'hana',400,'happy','point',1.5,look=(1,0)); ppl(k,t,'aiman',800,'calm','none',1.25,look=(-1,0),dy=10); ttl(k,t,[('KADANG-KADANG',WH),('ISTERI YANG LEBIH',G)],.05,290,112)
def b6(k,t): bg(k,t,'hijau'); stk(k,lambda s:s.check(540,860,240),boing(t,.02),540,860); big_(k,t,'ITU NORMAL',.08,360,170)
def b7(k,t): rmh(k,t,'bilik'); ppl(k,t,'aiman',790,'tired','fold',1.25,look=(1,.3)); ppl(k,t,'hana',330,'sad','face' if t>9 else 'fold',1.4,look=(-.4,.6)); bubl(k,470,350,'Dia dah tak sayang aku...',boing(t,1.4),-1,58,'#FFD6E2',640)
def b8(k,t): rmh(k,t,'bilik'); ppl(k,t,'hana',300,'sad','fold',1.2,look=(-1,.3),bob=0); ppl(k,t,'aiman',750,'sad','face',1.42,look=(0,1)); bubl(k,640,360,'Aku gagal...',boing(t,.55),1,72,'#CFEBFF')
def b9(k,t):
    bg(k,t,'malam'); ppl(k,t,'hana',260,'sad','fold',1.2,look=(1,.2)); ppl(k,t,'aiman',820,'sad','fold',1.2,look=(-1,.2)); g=ez(t,.3,.4)
    def f(s): 
        for sd in(-1,1): s.c.save(); s.c.translate(540+sd*34*g,640); s.c.rotate(sd*.16*g); s.c.rectangle(0 if sd>0 else -260,-260,260,520); s.c.clip(); hrt(s,0,0,1.5,'#FF3B5C'); s.c.restore()
    stk(k,f); ttl(k,t,[('BUKAN SALAH SESIAPA',G)],1.7,320,118) if t>1.6 else ttl(k,t,[('DUA-DUA TERLUKA',WH)],.1,320,128)
def cards3(k,t,items,at,y0=520):
    for i,(tx,fn,c) in enumerate(items):
        q=boing(t,at[i]); y=y0+i*265+110; stk(k,lambda s,y=y,tx=tx,fn=fn,c=c:(s.rr(130,y-108,820,216,44,WH),s.rr(130,y-108,230,216,44,c),fn(s,245,y),s.text(400,y,tx,74,INK,'Arch','lm')),q,540,y)
def ic_bed(s,x,y): s.rr(x-84,y+6,168,46,10,INK); s.rr(x-84,y-44,16,110,6,INK); s.circ(x-44,y-14,24,CREAM); s.rr(x-20,y-18,100,40,16,'#9FD8FF'); s.text(x+44,y-62,'z',46,INK,'Arch')
def ic_str(s,x,y): s.head(x,y+8,62,'worry',(0,0),'side',0,'#D9A074'); [s.line([(x-60+i*40,y-76),(x-44+i*40,y-58),(x-60+i*40,y-44)],MER,8) for i in range(4)]
def ic_pil(s,x,y): s.rr(x-46,y-46,92,112,16,'#F28C28'); s.rr(x-52,y-76,104,38,10,WH); s.rr(x-34,y-14,68,46,6,WH); s.text(x,y+9,'Rx',32,INK,'Arch')
def b10(k,t): bg(k,t,'biru'); (ppl(k,t,'aiman',540,'worry','chin',1.35,look=(.5,-1)) if t<k.D*.42 else 0); ttl(k,t,[('TURUN TIBA-TIBA?',G)],.05,340,136); D=k.D; cards3(k,t,[('kurang tidur',ic_bed,'#C7B8F5'),('tekanan',ic_str,'#FFC9C9'),('ubat',ic_pil,'#BFEBD5')],(D*.43,D*.62,D*.80))
def b11(k,t): rmh(k,t,'klinik'); ppl(k,t,'doktor',760,'happy','givel',1.4,look=(-1,0)); ppl(k,t,'aiman',300,'calm','none',1.3,look=(1,0)); ttl(k,t,[('BERLARUTAN?',WH),('JUMPA DOKTOR',G)],.1,290,122)
def b12(k,t): rmh(k,t,'bilik'); ppl(k,t,'aiman',360,'calm','none',look=(1,0)); ppl(k,t,'hana',760,'calm','fold',1.3,look=(-1,0)); ttl(k,t,[('CUBA SATU AYAT',G)],.1,310,132)
def pelukan(k,t,a='aiman',b='hana'): g=ez(t,0,.6); stk(k,lambda s:(body(s,a,540-130-150*(1-g),None,1.42,mood='happy',look=(1,0),rh=(140,-330),lean=16),body(s,b,540+110+150*(1-g),None,1.36,mood='happy',look=(-1,0),lh=(-140,-330),lean=-16)))
def b13(k,t): rmh(k,t,'bilik'); pelukan(k,t); bubl(k,500,338,'Abang penat, tapi abang tetap sayang.',boing(t,.1),-1,56,WH,720); heart(k,900,600,.7*boing(t,1.6)*(1+.07*math.sin(t*8)))
# ================= 3. SUAMI PUN NAK DIRINDUI =================
def c0(k,t): rmh(k,t,'bilik'); ppl(k,t,'aiman',540,'sad','fold',1.55,look=(.5,.5)); stk(k,lambda s:(s.rr(440,560+20,200,0.1,1,WH),),0); ttl(k,t,[('RAHSIA SUAMI',G)],.1,320,150)
def nope(k,t,p,fn,tx): bg(k,t,p); stk(k,fn,boing(t,.02),540,850); q=boing(t,.35); stk(k,lambda s:(s.line([(330,640),(750,1060)],'#FF3B3B',56),s.line([(750,640),(330,1060)],'#FF3B3B',56)),q,540,850); big_(k,t,tx,.08,350,140,WH)
def c1(k,t): nope(k,t,'hijau',lambda s:[money(s,540-60+i*50,850-60+i*50,2.0,-.12) for i in range(3)],'BUKAN DUIT')
def c2(k,t): nope(k,t,'oren',lambda s:(s.ell(540,960,300,80,WH),s.ell(540,948,220,50,'#E6ECF7'),s.ell(540,900,150,86,'#FFF6E0'),s.ell(620,930,70,34,MER),s.ell(450,940,60,28,'#2DA35A'),s.circ(560,846,40,'#FFC83D')),'BUKAN MASAKAN')
def c3(k,t): bg(k,t,'pink'); ppl(k,t,'aiman',540,'calm','none',1.45,look=(0,-1)); think(k,560,430,lambda s:(hrt(s,0,10,.75,'#FF3B5C')),boing(t,.3),1.15); big_(k,t,'DIRINDUI',1.2 if k.D>2 else .6,1210,140)
def c4(k,t): rmh(k,t,'ruang'); g=(math.sin(t*2.6)+1)/2; ppl(k,t,'hana',700,'calm','none',1.36,look=(1,.2)); ppl(k,t,'aiman',300+90*g,'happy','give',1.4,look=(1,0),lean=12); ttl(k,t,[('DIA PELUK DULU',G)],.1,310,136)
def c5(k,t): rmh(k,t,'ruang'); ppl(k,t,'aiman',330,'talk','none',1.4,look=(1,0)); ppl(k,t,'hana',780,'calm','none',1.3,look=(.8,.2)); bubl(k,430,360,'Sayang awak!',boing(t,.2),-1,72,'#FFD6E2')
def c6(k,t): bg(k,t,'malam'); [k.circ(k.W*((i*.137)%1),300+(i*97)%620,4+i%3,WH,.7) for i in range(26)]; ppl(k,t,'aiman',540,'sad','chin',1.5,look=(0,-1))
def c7(k,t): bg(k,t,'malam'); ppl(k,t,'aiman',540,'sad','none',1.35,look=(0,1)); bubl(k,560,330,'Kalau aku berhenti, ada sesiapa perasan?',boing(t,.1),-1,60,G,720)
def c8(k,t):
    bg(k,t,'merah'); ppl(k,t,'aiman',540,'calm','up',1.4); big_(k,t,'LELAKI LEMAH',.05,360,150,WH); g=ez(t,.7,.3); (k.line([(170,372),(170+740*g,348)],'#FF3B3B',26) if g>0 else 0)
def c9(k,t): bg(k,t,'teal'); [ppl(k,t,n,x,'happy',a,1.02,at=.1*i,dy=[0,-30,0,-30][i]) for i,(n,x,a) in enumerate((('mak',170,'none'),('zul',410,'up'),('sofea',670,'none'),('aiman',910,'up')))]; ttl(k,t,[('SEMUA ORANG',WH),('NAK DIPILIH',G)],.1,330,140)
def c10(k,t): rmh(k,t,'dapur'); ppl(k,t,'hana',540,'worry','fold',1.5,look=(.6,.3)); ttl(k,t,[('ISTERI ADA SEBAB',G)],.1,320,132)
def c11(k,t): D=k.D; bg(k,t,'pink'); ttl(k,t,[('MUNGKIN DIA...',WH)],.05,340,136); fc=lambda m:(lambda s,x,y:s.head(x,y+6,66,m,(0,0),'td_pink',0,'#F2C9A2')); cards3(k,t,[('malu',fc('happy'),'#FFD6E2'),('penat',fc('tired'),'#C7B8F5'),('tak tahu',fc('shock'),'#BFE6FF')],(D*.28,D*.5,D*.72))
def c12(k,t): bg(k,t,'ungu'); ppl(k,t,'aiman',540,'worry','chin',1.4); [k.text(200+i*340,620+math.sin(t*4+i)*24,'?',190*boing(t,.05+i*.08),G if i%2==0 else WH,'Anton',stroke=10,sc=INK) for i in(0,2)]; big_(k,t,'JANGAN TEKA',.05,350,160,'#FF3B3B')
def c13(k,t): rmh(k,t,'dapur'); stk(k,lambda s:table(s,540,520,h=260)); ppl(k,t,'aiman',250,'talk','none',1.3,look=(1,0)); ppl(k,t,'hana',830,'happy','none',1.28,look=(-1,0)); [k.cup(480+i*120,k.F-280,1.5,t+i) for i in(0,1)]; big_(k,t,'CAKAP BAIK-BAIK',.05,340,138)
def c14(k,t): rmh(k,t,'dapur'); stk(k,lambda s:table(s,540,520,h=260)); ppl(k,t,'aiman',250,'happy','none',1.3,look=(1,0)); ppl(k,t,'hana',830,'happy','none',1.28,look=(-1,0)); [k.cup(480+i*120,k.F-280,1.5,t+i) for i in(0,1)]; [stk(k,lambda s,x=x:s.check(x,560,60),boing(t,.7+i*.25),x,560) for i,x in enumerate((250,830))]; big_(k,t,'DUA-DUA SELESA',.1,340,138)
def c15(k,t): rmh(k,t,'bilik'); g=ez(t,k.D*.55,.6); ppl(k,t,'aiman',760,'calm' if g<.9 else 'shock','none',1.4,look=(1,.2)); ppl(k,t,'hana',260+300*g,'happy','give',1.38,look=(1,0),lean=14*g); ttl(k,t,[('PELUK DIA DULU',G)],k.D*.5,310,140)
def c16(k,t): bg(k,t,'pink'); pelukan(k,t+.6); heart(k,540,430,1.15*boing(t,.15)*(1+.06*math.sin(t*8)))
# ================= 4. TEMPAT CANTIK =================
def kundasang(k,t):
    def f(q):
        q.grad(0,0,q.W,1000,'#59B9F2','#D9F3FB'); q.poly([(0,900),(140,760),(250,640),(330,560),(380,600),(430,520),(500,560),(560,470),(620,540),(680,500),(760,610),(860,700),(1080,880),(1080,1100),(0,1100)],'#5C6E9A'); q.poly([(330,560),(380,600),(430,520),(500,560),(560,470),(620,540),(680,500),(710,560),(640,620),(560,580),(480,640),(400,640)],'#A9B6D6')
        q.poly([(0,960),(300,860),(700,930),(1080,850),(1080,1300),(0,1300)],'#4FB35B'); q.poly([(0,1120),(400,1010),(800,1100),(1080,1030),(1080,1920),(0,1920)],'#6CCB5F'); q.poly([(0,1400),(500,1300),(1080,1390),(1080,1920),(0,1920)],'#8BDB6B'); [q.line([(x,1390-(abs(x-540)*.0)),(x,1290)],WH,14) for x in range(30,1080,120)]; q.line([(0,1330),(1080,1330)],WH,12)
    cached(k,('kun',),f); [k.ell(((i*330+t*26)%1400)-160,430+i*90,130,40,WH,.8) for i in range(3)]
def cow(s,x,y,z,t=0,fl=1): 
    s.lay(x,y,z); s.c.scale(fl,1); [s.rr(-120+i*62,-20,28,100,10,'#F4F0EA') for i in(0,1,3)]; s.rr(96,-20,28,100,10,'#F4F0EA'); s.rr(-140,-130,290,140,60,WH); s.ell(-60,-80,50,36,INK); s.ell(60,-46,56,34,INK); s.rr(130,-190,110,110,46,WH); s.ell(150,-160,26,30,INK); s.rr(170,-124,84,48,24,'#F7B7B7'); s.circ(200,-160,8,INK); s.circ(196,-100,6,INK); s.circ(228,-100,6,INK); s.line([(-140,-100),(-176,-50+math.sin(t*5)*18)],WH,12); s.end()
def d0(k,t): kundasang(k,t); stk(k,lambda s:cow(s,340,1250+math.sin(t*3)*6,1.25,t)); ppl(k,t,'sofea',800,'happy','up',1.2,dy=20); ttl(k,t,[('INGAT INI',WH),('NEW ZEALAND?',G)],.05,300,136)
def salah(k,t,base,tx='SALAH!'): base(k,t+3); big_(k,t,tx,.02,860,240,'#FF3B3B',-.08)
def d1(k,t): salah(k,t,kundasang)
def pin(k,t,a,b,n,at=.05): stk(k,lambda s:(s.poly([(120,430),(210,590),(300,430)],MER),s.circ(210,390,104,MER),s.circ(210,390,62,WH),s.text(210,388,str(n),92,INK,'Anton')),boing(t,at),210,590); strip(k,660,350,a,min(118,118*620/(ext.font('Anton',118).getlength(a)+65)),boing(t,at+.1),G,INK,-.02); strip(k,640,480,b,74,boing(t,at+.25),INK,WH,.015)
def d2(k,t): kundasang(k,t+4); stk(k,lambda s:cow(s,760,1260,1.2,t,-1)); pin(k,t,'KUNDASANG','SABAH',1)
def d3(k,t): kundasang(k,t+6); [stk(k,lambda s,i=i:cow(s,170+i*350-t*10*(1 if i%2 else -1),1200+(i%2)*110,.85+.1*i,t+i,1 if i%2 else -1)) for i in range(2)]; ppl(k,t,'zul',880,'happy','wavel',.95,dy=110); q=boing(t,k.D*.55); strip(k,470,1000,'GUNUNG KINABALU',84,q,WH,INK,-.02); pin(k,t+3,'KUNDASANG','SABAH',1)
def skym(k,t):
    def f(q):
        q.grad(0,0,q.W,960,'#3B8FE8','#FFD9C2'); q.grad(0,960,q.W,960,'#FFD0BC','#3478C8'); q.rr(0,952,q.W,14,1,'#5C7FB0',.6)
        for x,y,r in((160,560,90),(270,530,120),(400,570,86),(760,700,100),(880,670,130),(1010,710,92)): q.ell(x,y,r*1.5,r*.55,WH,.9); q.ell(x,1920-y,r*1.5,r*.55,WH,.45)
    cached(k,('sky',9),f); [k.rr((i*217)%1000-40,1040+i*92,260,5,3,WH,.16+.12*math.sin(t*2+i)) for i in range(9)]
def mirrorp(k,t,n,x,mood,arm,s=.86):
    y=1130; body_=lambda z:body(z,n,x,y,s,mood=mood,**AR[arm]); stk(k,body_,1,x,y); q=S(k.W,k.H); q.t=k.t; body_(q); q.sf.flush(); a=np.frombuffer(q.sf.get_data(),np.uint8).reshape(k.H,-1,4)[y-700:y][::-1].copy(); a=cv2.convertScaleAbs(a,alpha=.42); k.c.set_source_surface(surf(a),0,y+8); k.c.paint()
def d4(k,t): skym(k,t); mirrorp(k,t,'sofea',360,'happy','up'); mirrorp(k,t,'zul',740,'happy','wave'); ttl(k,t,[('INGAT INI',WH),('BOLIVIA?',G)],.05,300,140)
def d5(k,t): skym(k,t+2); mirrorp(k,t,'sofea',360,'happy','up'); mirrorp(k,t,'zul',740,'happy','wave'); big_(k,t,'SALAH LAGI!',.02,700,200,'#FF3B3B',-.07)
def d6(k,t): skym(k,t+4); mirrorp(k,t,'zul',560,'happy','up',1.0); pin(k,t,'SKY MIRROR','SELANGOR',2)
def d7(k,t): skym(k,t+6); [mirrorp(k,t,n,x,'happy',a,.74) for n,x,a in(('mak',230,'none'),('ayah',480,'none'),('hana',740,'up'),('aiman',940,'up'))]; ttl(k,t,[('AIR SURUT',WH),('= CERMIN LANGIT',G)],.1,320,128)
def cave(k,t,z=1):
    def f(q):
        q.grad(0,0,q.W,q.H,'#2B2140','#0E0A1C'); q.glow(560,900,760,'#F2A33A',.75); q.poly([(180,1420),(150,1000),(260,700),(470,560),(690,560),(880,720),(950,1000),(920,1420)],'#F7C56B',.38)
        for x,h,w in((60,520,120),(200,380,90),(330,250,70),(760,280,80),(900,420,100),(1030,560,120)): q.poly([(x-w,0),(x+w,0),(x+8,h),(x-8,h)],'#171026')
        for x,h,w in((70,420,130),(230,240,80),(860,270,90),(1010,440,130)): q.poly([(x-w,1500),(x+w,1500),(x+10,1500-h),(x-10,1500-h)],'#171026')
        q.poly([(0,1400),(400,1370),(760,1410),(1080,1380),(1080,1920),(0,1920)],'#120C20')
    cached(k,('cave',),f); [k.circ((i*173+t*22)%1080,620+(i*89)%700+math.sin(t+i)*14,3,G,.5) for i in range(26)]
def plane(s,x,y,z,r=0): s.lay(x,y,z,r); s.rr(-150,-24,300,48,24,WH); s.poly([(-20,0),(70,0),(-40,110),(-80,110)],'#9FB4E0'); s.poly([(-10,-10),(60,-10),(-30,-90),(-64,-90)],'#C9D6F2'); s.poly([(-150,-10),(-100,-14),(-150,-80),(-178,-80)],MER); [s.circ(-60+i*34,-6,7,'#3FB8F0') for i in range(5)]; s.end()
def d8(k,t): cave(k,t); ppl(k,t,'zul',540,'shock','up',.5,dy=-30,bob=0); ttl(k,t,[('GUA INI',WH),('ANTARA TERBESAR DI DUNIA',G)],.1,320,120)
def d9(k,t): cave(k,t+3); ppl(k,t,'zul',470,'happy','point',.55,dy=-30,bob=0); ppl(k,t,'sofea',640,'happy','up',.53,dy=-30,bob=0); pin(k,t,'SARAWAK CHAMBER','MULU, SARAWAK',3)
def d10(k,t): bg(k,t,'biru'); ppl(k,t,'aiman',330,'happy','give',1.3,look=(1,-.4)); 
def d10(k,t):
    bg(k,t,'biru'); x=200+t*190; stk(k,lambda s:plane(s,x,560-t*26,1.5,-.12)); ppl(k,t,'aiman',360,'calm','give',1.25,look=(1,-1))
    stk(k,lambda s:(s.rr(620,k.F-330,300,320,50,'#FFB3C7'),s.rr(700,k.F-352,140,26,10,INK),s.text(770,k.F-170,'RM',120,MER,'Anton')),boing(t,.2),770,k.F); [money(k,770,k.F-430-((t*300+i*150)%300)*-1-300,.7) for i in range(2)]; 
def d11(k,t): bg(k,t,'hijau'); [stk(k,lambda s,i=i,c=c:(s.rr(110+i*300,640+(i%2)*50,270,420,20,WH),s.rr(126+i*300,656+(i%2)*50,238,300,10,c[0]),c[2](s,245+i*300,900+(i%2)*50),s.text(245+i*300,1005+(i%2)*50,c[1],40,INK,'Arch')),boing(t,.1+i*.2),245+i*300,860,rot=.04*(i-1)) for i,c in enumerate((('#8FD8F7','Sabah',lambda s,x,y:(s.poly([(x-110,y),(x-20,y-150),(x+30,y-110),(x+110,y)],'#5C6E9A'),s.rr(x-119,y-10,238,66,4,'#6CCB5F'))),('#FFD9C2','Selangor',lambda s,x,y:(s.rr(x-119,y-60,238,116,4,'#5FA8E8'),s.ell(x,y-130,70,22,WH),s.ell(x,y+10,70,14,WH,.6))),('#3A2C5C','Sarawak',lambda s,x,y:(s.ell(x,y-60,86,90,G,.8),s.ell(x,y-40,50,60,'#F28C28',.8)))))]; ttl(k,t,[('YANG CANTIK',WH),('DEKAT RUMAH',G)],.1,310,140)
def d12(k,t): d11(k,9) if 0 else bg(k,t,'oren'); ppl(k,t,'sofea',330,'talk','point',1.35,look=(1,0)); ppl(k,t,'zul',780,'happy','none',1.3,look=(-1,0)); ttl(k,t,[('MANA AWAK',WH),('NAK PERGI DULU?',G)],.05,300,128)
def d13(k,t): bg(k,t,'oren'); cards3(k,t,[('Kundasang',lambda s,x,y:s.text(x,y,'1',150,INK,'Anton'),'#BFEBD5'),('Sky Mirror',lambda s,x,y:s.text(x,y,'2',150,INK,'Anton'),'#BFE6FF'),('Mulu',lambda s,x,y:s.text(x,y,'3',150,INK,'Anton'),'#C7B8F5')],(.1,.45,.8)); ttl(k,t,[('TULIS DI KOMEN',G)],.05,340,136)
# ================= 5. ON THE WAY =================
def chat(k,t,ms,sh=0):
    def f(s):
        s.rr(-226,-416,452,150,46,HIJ); s.rr(-226,-320,452,54,1,HIJ); s.rr(-60,-404,120,20,10,INK); s.circ(-160,-326,34,'#F28C28'); s.text(-110,-326,'Zul',44,WH,'Arch','lm'); y=-220
        for tx,me,q in ms:
            if q>.02: w=ext.font('Arch',34).getlength(tx)+48; x0=200-w if me else -200; s.lay(x0+w/2,y+44,q); s.rr(-w/2,-44,w,88,28,'#C9F5C4' if me else '#E3E9F7'); s.text(0,0,tx,34,INK,'Arch'); s.end()
            y+=116
    fon(k,540+sh,890,1.2,f)
def e0(k,t): bg(k,t,'hijau'); chat(k,t,[('Bro!',0,boing(t,.15)),('Dah sampai mana?',0,boing(t,.6))],math.sin(t*50)*7*(t<.45)); ttl(k,t,[('KAWAN TANYA...',WH)],.05,290,120)
def e1(k,t): bg(k,t,'hijau'); chat(k,t,[('Bro!',0,1),('Dah sampai mana?',0,1),('Dah OTW!',1,boing(t,.6))]); ttl(k,t,[('"DAH ON THE WAY"',G)],.6,290,128)
def e2(k,t):
    rmh(k,t,'bilik')
    def f(s): s.rr(110,1130,860,220,40,'#C98B57'); s.rr(90,760,60,640,20,'#8A5230'); s.rr(130,1060,820,170,60,WH); s.rr(170,960,300,160,60,CREAM); s.head(330,960,120,'tired',(0,0),'side',-.25,'#D9A074',blink=1 if t<.7 else 0); s.rr(420,1010,540,230,70,'#3FB8F0'); [flower(s,520+i*130,1120+(i%2)*40,34,WH,.6) for i in range(4)]
    stk(k,f); [k.text(520+i*90,860-i*90-((t*50)%40),'Z',90+i*30,WH,'Anton',stroke=8,sc=INK) for i in range(3)] if t<1.2 else 0; ttl(k,t,[('BARU BANGUN!',G)],.15,320,150)
def e3(k,t): bg(k,t,'ungu'); [ppl(k,t,n,x,'worry' if i%2 else 'talk','up' if i%2 else 'none',1.02,at=.08*i,dy=[0,-30,0,-30][i]) for i,(n,x) in enumerate((('zul',180),('hana',420),('aiman',670),('sofea',910)))]; ttl(k,t,[('KENAPA KITA',WH),('SELALU MACAM INI?',G)],.05,320,126)
def e4(k,t): bg(k,t,'merah'); ppl(k,t,'aiman',540,'worry','up',1.45); ttl(k,t,[('BUKAN NAK TIPU',WH)],.05,330,142)
def e5(k,t):
    bg(k,t,'teal'); ppl(k,t,'aiman',540,'happy','none',1.42,look=(0,-1)); 
    def br(s): s.c.save(); s.c.translate(0,-4); [s.circ(a,b,r,'#FF9BB3') for a,b,r in((-80,0,62),(-30,-46,66),(40,-46,66),(86,0,62),(30,34,64),(-36,36,62))]; [s.limb((a,-60),(a+18,-20),(a-6,20),'#D9607F',10) for a in(-60,0,60)]; s.c.restore()
    think(k,560,430,br,boing(t,.15),1.25); big_(k,t,'"CEPAT SIAP LAH!"',k.D*.5,1220,104)
def tick3(k,t,tx,fn,p): bg(k,t,p); stk(k,fn,boing(t,.02),540,880); ttl(k,t,[(tx,G)],.08,340,150); 
def e6(k,t): tick3(k,t,'MANDI 5 MINIT',lambda s:(s.rr(500,560,180,40,20,'#8FA3C9'),s.rr(660,560,40,120,16,'#8FA3C9'),s.ell(680,690,110,34,'#8FA3C9'),[s.line([(600+i*32,740+((t*500+i*70)%300)),(596+i*32,780+((t*500+i*70)%300))],'#3FB8F0',12) for i in range(6)],s.head(660,1110,120,'happy',(0,0),'curly',0,'#C98A5E'),[s.circ(570+i*44,1010-(i%2)*24,34,WH) for i in range(5)]),'biru')
def car(s,x,y,z,c): s.lay(x,y,z); s.poly([(-90,-70),(-50,-140),(80,-140),(130,-70)],'#BFE6FF'); s.rr(-190,-80,390,100,40,c); [s.circ(a,24,42,INK) or s.circ(a,24,18,WH) for a in(-110,120)]; s.rr(170,-54,34,26,8,G); s.end()
def e7(k,t): bg(k,t,'hijau'); k.poly([(0,1120),(1080,1060),(1080,1300),(0,1340)],INK,.75); [k.poly([(((i*260-t*700)%1400)-160,1216),(((i*260-t*700)%1400),1208),(((i*260-t*700)%1400),1226),(((i*260-t*700)%1400)-160,1234)],WH) for i in range(6)]; stk(k,lambda s:car(s,500+math.sin(t*5)*16,1150+math.sin(t*22)*4,1.7,MER)); ttl(k,t,[('JALAN TAK JAM',G)],.08,340,150)
def e8(k,t): bg(k,t,'oren'); g=ez(t,.2,.7); k.rr(300,680,480,620,10,INK,.6); [k.rr(x,680,14,620,4,WH) for x in(300,766)]; stk(k,lambda s:(s.rr(420,520,240,240,40,'#1B4FA8'),s.text(540,638,'P',220,WH,'Anton')),1); stk(k,lambda s:car(s,540-900*(1-g),1190,1.15,'#3FB8F0')); ttl(k,t,[('PARKING MESTI ADA',G)],.08,340,136)
def e9(k,t):
    D=k.D; a=t<D*.55; bg(k,t,'teal' if a else 'merah'); u=t if a else t-D*.55
    if a: ppl(k,t,'aiman',540,'happy','up',1.4); ttl(k,u,[('RANCANGAN',WH),('PALING BAIK',G)],.05,310,140)
    else: ppl(k,u+1,'aiman',540,'shock','face',1.4,shake=.5); ttl(k,u,[('BUKAN YANG',WH),('PALING BETUL',G)],.05,310,140)
def e10(k,t): bg(k,t,'ungu'); stk(k,lambda s:clockf(s,540,900,250,t,9),boing(t,.05),540,900); ttl(k,t,[('PLANNING FALLACY',G),('SILAP MERANCANG',WH)],.15,320,130)
def e11(k,t): bg(k,t,'hijau'); q=boing(t,k.D*.4); big_(k,t,'LAIN KALI',.05,370,140,WH); strip(k,540,860,'+30',430,q,G,INK,-.05); strip(k,560,1190,'MINIT',180,boing(t,k.D*.6),MER,WH,.03)
def e12(k,t): bg(k,t,'biru'); chat(k,t,[('Dah sampai mana?',0,1),('Belum mandi',1,boing(t,k.D*.5)),('Haha jujur!',0,boing(t,k.D*.82))]); ttl(k,t,[('JUJUR SAJA',G)],.1,290,130)
def e13(k,t): bg(k,t,'pink'); ppl(k,t,'zul',330,'happy','point',1.35,look=(1,0)); ppl(k,t,'aiman',780,'worry','up',1.3,look=(-1,0)); ttl(k,t,[('HANTAR KEPADA',WH),('KAWAN "OTW"',G)],.05,300,136)
SC=dict(my01=[(i,globals()[f'a{i}']) for i in range(12)],my02=[(i,globals()[f'b{i}']) for i in range(14)],my03=[(i,globals()[f'c{i}']) for i in range(17)],my04=[(i,globals()[f'd{i}']) for i in range(14)],my05=[(i,globals()[f'e{i}']) for i in range(14)])
# cover: lines, character, mood, pose, colour, end question
CV=dict(my01=([('DUIT HILANG',WH),('DARI BANK?',G),('BUAT INI DULU','#FF3B3B')],'hana','shock','face','teal',('PERNAH KENA SCAM?','CERITA DI KOMEN'),'shafin_main_bgm'),
 my02=([('ISTERI NAK LEBIH',G),('SUAMI LETIH',WH),('SALAH SIAPA?','#FF3B3B')],'aiman','tired','fold','ungu',('SIAPA PATUT','MULA BERBINCANG?'),'shafin_sad_piano'),
 my03=([('SUAMI TAK PERNAH',WH),('CAKAP BENDA INI',G)],'aiman','sad','fold','pink',('BILA KALI TERAKHIR','AWAK PELUK DIA?'),'shafin_sad_piano'),
 my04=([('INI BUKAN',WH),('NEW ZEALAND!',G),('INI MALAYSIA',MER)],'sofea','happy','up','biru',('MANA PILIHAN','AWAK?'),'shafin_main_bgm'),
 my05=([('"DAH ON THE WAY"',G),('TAPI BELUM MANDI',WH)],'zul','worry','up','hijau',('SIAPA KAWAN','"OTW" AWAK?'),'shafin_main_bgm'))
