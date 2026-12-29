# video-06 scenes, one per spoken line. stage: x 0..1080 (16:9 shows about -640..1720), ground y=1200
from p6kit import *
SC={}; PH={}
def sc(p,j,ph=None,hi=(),at=None):
    def d(f): SC[p,j]=f; (PH.__setitem__((p,j),(ph,hi,at)) if ph else 0); return f
    return d
FW='#FFFFFF'
def tear(*a): pass
# ---------- objects ----------
def koin(k,x,y,z,flat=1.,rot=0):
    if z<=0: return
    k.lay(x,y,z,rot); k.c.scale(max(.08,abs(flat)),1); k.circ(0,0,74,LN); k.circ(0,0,67,'#F4B62C'); k.circ(0,0,52,'#FFD261'); k.c.new_path(); k.c.arc(0,0,52,0,7); k.st('#C98A12',5); txt(k,0,3,'1',78,'#9A6608','D9'); k.end()
def meja(k,x0=-60,x1=1140,y=1000,n=5,fill='#FFFFFF',plates=1):
    pen(k,[(x0,y),(x1,y),(x1+14,1200),(x0-14,1200),(x0,y)],1,s=700,sm=0,fill=fill); [k.poly([(x0+40+i*120,y+44),(x0+80+i*120,y+44),(x0+80+i*120,y+64),(x0+40+i*120,y+64)],'#E9B9A8',.8) for i in range(int((x1-x0)/120))]
    for i in range(n if plates else 0): x=x0+(x1-x0)*(i+.5)/n; k.ell(x,y-5,62,15,LN); k.ell(x,y-7,57,11,FW); k.ell(x,y-9,34,7,('#E8A23C','#7DB65A','#D9694A')[i%3])
def gelas(k,x,y,z,rot=0,w=1): k.lay(x,y,z,rot); (k.poly([(-22,-34),(22,-34),(18,0),(-18,0)],'#8CC6EE',.8) if w else 0); pen(k,[(-26,-64),(-19,0),(19,0),(26,-64)],1,s=702,sm=0,w=6); k.end()
def tapak(k,x,y,z,mark=0,rot=0,coin=0,shake=0,sleeve='#23958B',flip=1):
    """open right hand, palm up to us, fingers up; mark = red circle strength"""
    if z<=0: return
    k.lay(x+shake,y,z,rot); k.c.scale(flip,1); F=[((-92,-70),(-128,-236)),((-34,-96),(-46,-290)),((28,-96),(36,-296)),((86,-76),(112,-250))]; T=[(120,60),(188,-10),(214,-84)]
    for col,w in ((LN,74),(SK,58)):
        [k.line([a,b],col,w-(0 if i<3 else 6)) for i,(a,b) in enumerate(F)]; k.line(T,col,w)
        q=8 if col==LN else 0; k.rr(-132-q,-120-q,264+2*q,270+2*q,86,col)
        k.rr(-84-q,120,168+2*q,150,30,col)
    for i,(a,b) in enumerate(F): k.line([a,((a[0]*3+b[0])/4,(a[1]*3+b[1])/4)],SK,58 if i<3 else 52)
    k.line([(100,60),(150,28)],SK,58); pen(k,[(-94,30),(-20,10),(60,34),(104,72)],1,w=5,s=704,a=.35); pen(k,[(-96,-20),(-10,-44),(90,-28)],1,w=5,s=705,a=.35)
    k.rr(-104,196,208,120,16,LN); k.rr(-96,204,192,110,12,sleeve)
    if mark>0: k.circ(0,40,72,'#E4452F',.22*mark); k.c.new_path(); k.c.arc(0,40,62,0,7); k.st('#D32F1E',11,.9*mark); k.c.new_path(); k.c.arc(0,40,46,0,7); k.st('#D32F1E',4,.6*mark)
    if coin>0: k.c.scale(flip,1); koin(k,0,40,.92*coin)
    k.end()
def genggam(k,x,y,z,rot=0,sleeve='#23958B',c=0):
    """closed fist, front"""
    k.lay(x,y,z,rot); q=8
    k.rr(-104,96,208,190,18,LN); k.rr(-96,104,192,180,12,sleeve)
    if c: koin(k,0,-128,.95)
    k.rr(-150,-110,300,236,80,LN); k.rr(-142,-102,284,220,74,SK)
    [ (k.rr(-146+i*73,-122,74,150,34,LN),k.rr(-140+i*73,-116,62,138,30,SK)) for i in range(4)]; k.line([(-120,76),(30,58)],LN,72); k.line([(-120,76),(30,58)],SK,56); k.end()
def api(k,x,y,z,t,a=1):
    if z<=0: return
    k.lay(x,y,z); f=lambda q,p: q+14*math.sin(t*9+p)
    for sc_,c in ((1,'#EC6A2C'),(.66,'#FFB33A'),(.34,'#FFE48A')): P=[(-90*sc_,0),(f(-104,0)*sc_,-90*sc_),(f(-56,1)*sc_,-190*sc_),(f(-40,2)*sc_,-130*sc_),(f(0,3)*sc_,-280*sc_),(f(44,4)*sc_,-140*sc_),(f(70,5)*sc_,-200*sc_),(f(108,6)*sc_,-84*sc_),(90*sc_,0),(-90*sc_,0)]; k.poly(crv(P),c,a); (pen(k,P,1,s=706,a=a) if sc_==1 else 0)
    k.end()
def jantungm(k,x,y,z,v,lab=1):
    """tall gauge, v 0..1; red line at .7"""
    if z<=0: return
    k.lay(x,y,z); k.rr(-46,-420,92,440,46,FW); c=mix('#3FA7D6','#E4452F',cl(v*1.25-.1)); k.circ(0,30,72,c); k.rr(-30,-400+(1-v)*370,60,420-(1-v)*370,30,c); k.rr(-46,-420,92,440,46); k.st(LN,8); k.c.new_path(); k.c.arc(0,30,76,0,7); k.st(LN,8); hatid(k,0,30,.27,1,FW,FW); [k.line([(52,-380+i*70),(76,-380+i*70)],LN,6) for i in range(6)]
    if lab: k.line([(-64,-290),(110,-290)],RED,9); txt(k,168,-290,'100',62,RED,'D9')
    k.end()
def coret(k,x,y,z,u,col=RED,s=720,w=11): pen(k,[(x+z*(18*i-90+34*math.sin(i*2.4)),y+z*(-30*math.cos(i*1.9)+20*math.sin(i*3.1))) for i in range(12)],u,w=w,col=col,s=s,j=4)
def motor(k,x,y,z,t=0):
    k.lay(x,y,z); [ (k.circ(q,-62,64,LN),k.circ(q,-62,48,FW),[k.line([(q,-62),(q+48*math.cos(t*3+i*1.05),-62+48*math.sin(t*3+i*1.05))],LN,4) for i in range(6)],k.circ(q,-62,12,LN)) for q in (-150,160)]
    pen(k,[(-150,-62),(-70,-150),(50,-160),(110,-190),(160,-62)],1,w=13,s=722,sm=0); pen(k,[(-90,-150),(-30,-206),(70,-206),(100,-150),(20,-96),(-60,-100),(-90,-150)],1,s=723,fill='#D8483A'); pen(k,[(-190,-176),(-60,-168),(-50,-196),(-170,-206),(-190,-176)],1,s=724,fill='#3A4458'); pen(k,[(110,-190),(92,-262),(50,-272)],1,w=11,s=725); k.circ(128,-196,24,'#FFD261'); k.end()
def beg(k,x,y,z,rot=0): k.lay(x,y,z,rot); pen(k,[(-34,-150),(-34,-186),(34,-186),(34,-150)],1,s=727,sm=0,w=9); pen(k,[(-100,0),(-100,-150),(100,-150),(100,0),(-100,0)],1,s=728,sm=0,fill='#A9713C'); [k.rr(q,-150,18,150,0,'#7A4D24') for q in (-66,48)]; k.end()
def kereta(k,x,y,z,t,on=1):
    k.lay(x,y,z); k.poly([(330,-96),(760,-30),(760,20),(330,-50)],'#FFE48A',.45*on); pen(k,[(-360,-50),(-350,-150),(-230,-170),(-150,-300),(130,-300),(230,-170),(340,-140),(356,-50),(-360,-50)],1,s=730,sm=0,fill='#3E7FB8'); pen(k,[(-130,-280),(-10,-280),(-10,-176),(-196,-176),(-130,-280)],1,s=731,sm=0,fill='#CDE8F7',w=6); pen(k,[(16,-280),(118,-280),(190,-176),(16,-176),(16,-280)],1,s=732,sm=0,fill='#CDE8F7',w=6)
    [ (k.circ(q,-46,66,LN),k.circ(q,-46,30,'#C9D3DF'),k.line([(q-24*math.cos(t*7),-46-24*math.sin(t*7)),(q+24*math.cos(t*7),-46+24*math.sin(t*7))],LN,6)) for q in (-220,220)]; k.circ(340,-110,16,'#FFE48A'); k.end()
def jalan(k,t,v=360): k.rr(-1400,1196,3900,420,0,'#6B7486'); [k.rr(-1400+i*260-((t*v)%260),1262,130,16,6,FW,.9) for i in range(16)]; pen(k,[(-1300+i*260,1196) for i in range(15)],1,s=733)
def kepala(k,x,y,z,col=LN,fill=None,flip=1):
    """head in profile, open for drawings inside"""
    k.lay(x,y,z); k.c.scale(flip,1); pen(k,[(-40,210),(-60,130),(-170,110),(-215,30),(-200,-70),(-150,-150),(-60,-200),(50,-205),(150,-165),(205,-80),(215,-10),(244,40),(212,58),(206,104),(160,132),(120,134),(130,210)],1,s=735,w=9,col=col,fill=fill or '#FFF3E2'); k.end()
def telb(k,z=1.,lit=1): 
    def f(kk): txt(kk,0,-196,'Bilal',44,LN,'D9'); [ (kk.rr(-112,-160+i*31,224,25,8,'#EDF2F8'),icon(kk,'tel',-92,-148+i*31,20,GRN),txt(kk,-70,-147+i*31,('10:02','10:09','10:20','10:41','11:03','11:26','11:58','12:31','1:10','1:52','2:37')[i]+(' PM' if i<7 else ' AM'),20,LN,'D7','lm'),txt(kk,104,-147+i*31,'no answer',16,'#8A97AE','D6','rm')) for i in range(11)]
    return f
def bangku(k,x,s=1.3): y=1200-122*s+12; pen(k,[(x-62,y),(x+62,y)],1,w=12,s=690); pen(k,[(x-50,y),(x-58,1200)],1,s=691); pen(k,[(x+50,y),(x+58,1200)],1,s=692)
def ruang(k,win=1): lantai(k); (tingkap(k,120,560,.86,win) if win else 0)
def hosp(k,x,y,z,t=0): k.lay(x,y,z); pen(k,[(-230,0),(-230,-150)],1,s=740); pen(k,[(230,0),(230,-90)],1,s=741); pen(k,[(-240,-60),(240,-60),(240,-20),(-240,-20),(-240,-60)],1,s=742,sm=0,fill='#C9DDEE'); k.rr(-216,-104,110,46,20,FW); k.rr(-216,-104,110,46,20); k.st(LN,6); org(k,-120,-46,.0001,'dad'); k.circ(-150,-116,40,SK); k.c.new_path(); k.c.arc(-150,-116,40,0,7); k.st(LN,7); pen(k,[(-186,-128),(-176,-156),(-140,-162),(-114,-134)],1,s=743,fill='#C9CED8'); [pen(k,[(q-7,-116),(q,-111),(q+7,-116)],1,w=5,s=744,j=.3) for q in (-162,-138)]; pen(k,[(-110,-60),(-100,-104),(60,-112),(230,-84),(236,-60),(-110,-60)],1,s=745,fill='#8DB9DA'); k.end()
def nombor(k,n,u,x=150,y=470): s=spr(u,0,.5); (k.circ(x,y,90*s,LN),k.circ(x,y,82*s,GO),txt(k,x,y+4,str(n),max(6,int(120*s)),LN,'D9')) if s>.05 else 0
def marah(k,x,y,z,t): [k.line([(x+z*70*math.cos(a),y+z*70*math.sin(a)),(x+z*(100+14*math.sin(t*14+a*3))*math.cos(a),y+z*(100+14*math.sin(t*14+a*3))*math.sin(a))],RED,9*z) for a in (-2.6,-2.1,-1.57,-1.04,-.54)]
def orangmeja(k,L_,y=1200): [org(k,x,y,s,kd,mood=m,look=lk,face=f,la=(-40,100),ra=(40,100)) for x,s,kd,m,lk,f in L_]
KEL=[(-330,.98,'mom'),(-170,1.02,'fr'),(10,.98,'fr2'),(180,1.02,'dad'),(560,.94,'bro'),(890,1.,'zoy'),(1060,1.,'fr'),(1230,.98,'mom'),(1400,1.,'fr')] if LB else [(60,.86,'fr2'),(200,.9,'dad'),(890,.9,'zoy'),(1030,.88,'bro')]
MX=(-460,1540) if LB else (-60,1140)
def keluarga(k,look=0,mood=0,n=99): [org(k,x,1200,s,kd,mood=mood,face=1 if x<540 else -1,look=look,la=(-30,100),ra=(30,100)) for x,s,kd in KEL[:n]]
# ---------- part a
@sc('a',0)
def _(k,g,t,u,L):
    q=L.w('and')-.1; nyala(k,g,400,640,420,RED,.8*cl((t-q)/.3)); keluarga(k,mood=0 if t<q else -1); org(k,400,1160,1.2,'bil',mood=0 if t<q else 3,la=(-70,-20) if t>q else (-40,90),ra=(80,-50+8*math.sin(t*18)) if t>q else (40,90),lean=8 if t>q else 0); org(k,720,1200,1.02,'saf',mood=0,face=-1,la=(-30,100),ra=(30,100)); meja(k,*MX,n=8 if LB else 5); marah(k,408,640,1.35,t) if t>q else 0
@sc('a',1)
def _(k,g,t,u,L):
    h=L.w('hits')-.05; f=L.w('glass')-.05; v=cl((t-f)/.55); sh=9*math.exp(-max(0,t-h)*5)*math.sin(t*60)*(t>h); k.c.save(); k.c.translate(0,sh); nyala(k,g,400,700,420,RED,.7); org(k,330,1160,1.45,'bil',mood=3,la=(-60,40),ra=(120,-70+(200*cl((t-h+.12)/.12) if t>h-.12 else 0)),lean=16); meja(k,*MX,n=8 if LB else 4,y=1020); k.c.restore()
    x=790+90*v; y=1014+176*v*v if t>f else 1014; (gelas(k,x,y,1.3,1.9*v,1-v) if v<1 else [k.poly([(900+i*34-70,1196),(916+i*34-70,1160-10*(i%3)),(930+i*34-70,1196)],'#8CC6EE',.9) for i in range(5)]+[pen(k,[(900+i*34-70,1196),(916+i*34-70,1160-10*(i%3)),(930+i*34-70,1196)],1,w=5,s=750+i) for i in range(5)]); (marah(k,900,1150,.8,t) if h<t<h+.5 else 0)
@sc('a',2,['EVERYBODY','IS WAITING'],(1,),'looking')
def _(k,g,t,u,L):
    q=L.w('safin')-.2; m=e3(t,q,.6); nyala(k,g,540,820,430,'#5B9BD8',.6*m)
    for i,(x,kd) in enumerate(((60,'fr2'),(220,'dad'),(860,'zoy'),(1020,'bro'))): org(k,x,1200,1.0,kd,mood=-1,face=1 if x<540 else -1,look=10 if x<540 else -10,la=(-30,110),ra=(30,110)); panah(k,(x+(50 if x<540 else -50),800),(540+(-90 if x<540 else 90),840),e3(t,q+i*.12,.4),RED,8,-60)
    org(k,540,1200,1.3,'saf',mood=0)
@sc('a',3,['6 BREATHS'],(0,),'six')
def _(k,g,t,u,L):
    p=L.w('puts')-.1; b=L.w('breathes')-.1; lantai(k); br=.5+.5*math.sin((t-b)*2.4) if t>b else 0; nyala(k,g,540,860,330+120*br,'#4FA8C9',.75); org(k,540,1200,1.5,'saf',mood=0 if t<b else 2,ra=(56,130) if t<p else (24,150),la=(-46,128)); 
    if t>p: k.lay(540+36,882,1); pen(k,[(-30,-18),(36,-18),(30,46),(-24,46),(-30,-18)],1,s=755,sm=0,fill='#1B7A72'); k.end()
    if t>b: [pen(k,[(640+i*50,790-30*i+20*math.sin(t*2)),(700+i*50,770-30*i),(760+i*50,800-30*i)],1,w=8,col='#4FA8C9',s=756+i,a=.3+.6*br) for i in range(3)]
@sc('a',4)
def _(k,g,t,u,L):
    q=L.w('quiet')-.7; keluarga(k,mood=0 if t<q else 0,look=0); org(k,400,1160,1.15,'bil',mood=-2 if t<q else 0,la=(-50,60),ra=(40,90)); org(k,720,1180,1.12,'saf',mood=1,face=-1,la=(-60,40),ra=(30,100)); meja(k,*MX,n=8 if LB else 5); s=spr(u,.3,.45)*(1-e3(t,q+.3,.4)); nyala(k,g,540,800,460,'#4FB08A',.6*cl((t-q)/.6))
    if s>.02: k.lay(700,560,s); k.rr(-240,-70,480,140,50,FW); k.rr(-240,-70,480,140,50); k.st(LN,7); [k.rr(-206+i*70,-12,54,24,10,'#23958B') for i in range(6)]; k.end()
@sc('a',5)
def _(k,g,t,u,L):
    nyala(k,g,540,720,470,GO,.6)
    for i in range(6): s=spr(u,.12*i,.45); xx=540+((i%3)-1)*330; yy=620+(i//3)*230; k.lay(xx,yy,s,.03*math.sin(t*2+i)); k.rr(-140,-80,280,160,26,FW); k.rr(-140,-80,280,160,26); k.st(LN,7); txt(k,0,4,'?',110,RED,'D9'); k.end()
@sc('a',6,['IT COST HIM','4 YEARS'],(1,),'cost')
def _(k,g,t,u,L):
    q=L.w('because')-.1; nyala(k,g,540,780,460,GO,.65); genggam(k,540,830+6*math.sin(t*3),1.35,.02*math.sin(t*2)); [k.line([(540+300*math.cos(a),760+300*math.sin(a)),(540+(350+16*math.sin(t*6))*math.cos(a),760+(350+16*math.sin(t*6))*math.sin(a))],GO,10,cl((t-q)/.3)) for a in [i*.5236+3.4 for i in range(6)]]; (txt(k,540,790,'?',190,LN,'D9',a=.0) if 0 else 0)
# ---------- part b
@sc('b',0,['BILAL','THE BROTHER'],(1,),'older')
def _(k,g,t,u,L): lantai(k); q=L.w('older')-.2; nyala(k,g,380,820,360,'#E8743B',.55); org(k,360,1200,1.35,'bil',mood=-2 if t<q else -1,la=(-50,110),ra=(50,110)); s=spr(t,q,.5); org(k,770,1200,1.25*s,'saf',mood=0,face=-1); pen(k,[(440,720),(560,660),(690,720)],e3(t,q+.3,.5),s=760,col=RED,w=9)
@sc('b',1,['"NOTHING','TOUCHES HIM"'],(1,),'nothing')
def _(k,g,t,u,L):
    lantai(k); q=L.w('nothing')-.2; org(k,540,1200,1.3,'saf',mood=0); m=spr(t,q,.5); [org(k,x,1200,.95,kd,mood=1,face=1 if x<540 else -1,ra=(70,-10) if x<540 else (30,110),la=(-70,-10) if x>540 else (-30,110)) for x,kd in ((90,'fr2'),(990,'bro'))]; kbub(k,250,560,'So calm!',spr(t,L.w('calm')-.2,.4),58,-1); 
    if m>0: k.c.new_path(); k.c.arc(540,900,270*m,0,7); k.f('#8CC6EE',.22); k.c.new_path(); k.c.arc(540,900,270*m,0,7); k.st('#5B9BD8',9,.8); [ (k.circ(540+(290+80*abs(math.sin(t*3+i)))*math.cos(a),900+(290+80*abs(math.sin(t*3+i)))*math.sin(a),13,RED)) for i,a in enumerate((-2.7,-2.2,-.9,-.4))]
@sc('b',2)
def _(k,g,t,u,L): lantai(k); nyala(k,g,360,860,380,'#C9436B',.4); org(k,360,1200,1.4,'zoy',mood=-1,look=8,la=(-40,110),ra=(20,-10)); org(k,800,1200,1.3,'saf',mood=0,face=1); s=spr(u,.3,.45); kbub(k,370,480,'He feels nothing.',s,58,-1,mw=460)
@sc('b',3)
def _(k,g,t,u,L):
    q=L.w("don't")-.15; k.rr(-1400,-200,3900,1400,0,'#26365C',.90); [k.circ((i*197)%2300-600,140+(i*83)%420,3+i%3,FW,.5+.4*math.sin(t*2+i)) for i in range(34)]; k.circ(880,360,60,'#FFF1C4'); [ (k.rr(x-7,640,14,560,3,'#4C5B7E'),k.circ(x+40,646,26,'#FFE48A'),k.poly([(x+20,660),(x+60,660),(x+150,1196),(x-70,1196)],'#FFE48A',.13)) for i in range(6) for x in (-900+i*560-((t*300)%560),)]; jalan(k,t)
    kereta(k,520,1236+3*math.sin(t*9),1.3,t); [ (k.circ(520+x*1.3,1236-1.3*222,42,SK),k.c.new_path(),k.c.arc(520+x*1.3,1236-1.3*222,42,0,7),k.st(LN,6)) for x in (-76,84)]; pen(k,[(520-1.3*76-40,942),(520-1.3*76-50,900),(520-1.3*76,888),(520-1.3*76+44,908),(520-1.3*76+30,930)],1,s=762,fill='#3A2430'); pen(k,[(520+1.3*84-40,940),(520+1.3*84-34,898),(520+1.3*84+10,888),(520+1.3*84+42,918)],1,s=763,fill='#2B2430')
    kbub(k,430,640,'He insulted you!' if t<q else "Don't you feel anything?",spr(u,.5,.4) if t<q else spr(t,q,.4),66,0,mw=560)
@sc('b',4)
def _(k,g,t,u,L):
    q=L.w('opened')-.15; nyala(k,g,540,800,470,'#5B9BD8',.6); genggam(k,540,860,1.4) if t<q else tapak(k,540,840,1.35*(.9+.1*spr(t,q,.4)),0,shake=2*math.sin(t*31))
@sc('b',5,['A DEEP','RED CIRCLE'],(1,),'deep')
def _(k,g,t,u,L): q=L.w('deep')-.2; m=e3(t,q,.6); nyala(k,g,540,840,470,RED,.55*m); tapak(k,540,840,1.42,m,shake=2*math.sin(t*31))
@sc('b',6,['HE WAS HOLDING','A COIN'],(1,),'coin')
def _(k,g,t,u,L):
    q=L.w('holding')-.2; nyala(k,g,540,800,470,GO,.6); s=e3(t,L.w('coin')-.3,.5); tapak(k,540,840,1.40,1,shake=2*math.sin(t*31)) if t<q else genggam(k,540,860,1.4+.05*math.sin(t*12),c=0); koin(k,540,896-440*s if t<q else 420,1.25*s,math.cos((1-s)*6)) if s>0 else 0; (marah(k,540,740,2.6,t) if t>L.w('hard')-.2 else 0)
@sc('b',7)
def _(k,g,t,u,L): ruang(k,0); sh=5*math.sin(t*38); org(k,300,1200,1.35,'zoy',mood=-1,look=9,la=(-40,110),ra=(50,40)); org(k,700,1200,1.3,'saf',mood=-1,face=-1,la=(-70+sh,20),ra=(40,120)); q=L.w('shaking')-.4; [pen(k,[(576+sg*(40+i*20),776-16),(576+sg*(50+i*20),776),(576+sg*(40+i*20),792)],1,w=6,col=RED,s=765+i,a=cl((t-q)/.2)) for sg in (-1,1) for i in range(2)]; nyala(k,g,576,790,230,RED,.6*cl((t-q)/.4))
@sc('b',8,['THEY FEEL','EVERYTHING'],(1,),'everything')
def _(k,g,t,u,L):
    q=L.w('everything')-.5; d=L.w('just')-.2; lantai(k); org(k,540,1200,1.5,'saf',mood=0 if t<d else 1,la=(-50,120),ra=(50,120)); m=e3(t,q,.6); z=.5*(1-e3(t,d+.6,1.)*.55); 
    if m>0: nyala(k,g,540,800,320,'#EC6A2C',.7*m); k.circ(540,796,104*m,FW,.75); k.c.new_path(); k.c.arc(540,796,104*m,0,7); k.st(LN,6); api(k,540,860,z*m*1.0,t)
# ---------- part c
@sc('c',0,['THE','OPPOSITE'],(1,),'opposite')
def _(k,g,t,u,L):
    q=L.w('safin')-.15; m=io(t,q,.5); lantai(k); org(k,540,1200,1.4,'saf',mood=2 if m<.5 else 3,la=(-60,60-120*m),ra=(60,60-120*m),lean=6*m*math.sin(t*20)); nyala(k,g,540,700,440,RED,.7*m); (marah(k,540,600,1.5,t) if m>.6 else 0)
@sc('c',1,['9 YEARS','AGO'],(0,),'nine')
def _(k,g,t,u,L):
    lantai(k); q=L.w('loudest')-.3; pen(k,[(120,1200),(120,620),(540,380),(960,620),(960,1200)],1,s=770,sm=0,fill='#FFF3DC'); org(k,540,1200,1.15,'saf',mood=3 if t>q else 0,la=(-80,-40) if t>q else (-50,120),ra=(80,-40) if t>q else (50,120)); 
    if t>q: [ (k.c.new_path(),k.c.arc(540,790,130+i*80+80*((t*1.6)%1),sg-.6,sg+.6),k.st(RED,10,.8-.22*i)) for i in range(3) for sg in (0,3.1416)]
@sc('c',2,['SOMETHING','VERY SMALL'],(1,),'something')
def _(k,g,t,u,L):
    lantai(k); q=L.w('something')-.1; z=L2(1.5,.72,io(t,q,.7)); m=L.w('motorbike')-.3; org(k,120,1200,1.25,'saf',mood=-2,ra=(80,0)); org(k,960,1200,1.3,'bil',mood=-2,face=-1,la=(-80,0)); motor(k,540,1200,z*spr(t,m,.5),0) if t>m else kbub(k,540,620,'...',spr(u,.4,.4),90,0); nyala(k,g,540,1090,300,'#E9855A',.5)
@sc('c',3)
def _(k,g,t,u,L):
    lantai(k); a=L.w('always')-.35; b=L.w('never')-.5; org(k,240,1200,1.35,'saf',mood=3 if a<t<b else -2,ra=(90,-10),lean=8); org(k,840,1200,1.4,'bil',mood=3 if t>b else -2,face=-1,la=(-90,-10),lean=-8); kbub(k,262,430,'You ALWAYS do this!',spr(t,a,.35),66,-1,mw=420); kbub(k,822,450,'And you NEVER listen!',spr(t,b,.35),66,1,mw=420); nyala(k,g,540,900,320,RED,.6)
@sc('c',4)
def _(k,g,t,u,L):
    a=L.w('always')-.1; b=L.w('never')-.1; q=L.w('suddenly')-.1; nyala(k,g,540,800,480,RED,.35+.35*cl((t-q)/.4)); m=e3(t,q,.8)
    for i,(w_,s0,x) in enumerate((('ALWAYS',a,540),('NEVER',b,540))): s=spr(t,s0,.4); k.lay(x,560+i*220,s*(1+.25*m)*(1 if LB else .94),(-.05,.04)[i]+.02*math.sin(t*20)*m); ww=tw_(w_,'D9',170); k.rr(-ww/2-44,-102,ww+88,204,30,LN); k.rr(-ww/2-34,-92,ww+68,184,24,RED); txt(k,0,4,w_,170,FW,'D9'); k.end()
    motor(k,540,1200,.75*(1-m)+.0001,0) if m<.98 else 0; api(k,300,1200,1.0*m,t); api(k,780,1200,1.1*m,t+2)
@sc('c',5)
def _(k,g,t,u,L):
    lantai(k); q=L.w('i',0)-.15 if 0 else L.w('wish')-.3; org(k,240,1200,1.45,'saf',mood=3 if t>q else -2,ra=(100,-20),lean=10); org(k,870,1200,1.4,'bil',mood=-2 if t<q+1.4 else -1,face=-1); kbub(k,420,470,'I wish you were not my brother.',spr(t,q,.35),84,-1,RED,mw=640); m=e3(t,L.e-.5,.4); pen(k,[(560,760),(520,840),(590,900),(530,990),(580,1080),(540,1190)],m,w=12,col=RED,s=775)
@sc('c',6,['3 SECONDS'],(0,),'three')
def _(k,g,t,u,L): nyala(k,g,540,800,430,RED,.5); q=L.w('three')-.2; jamd(k,540,820,250,12,0,spr(u,0,.5)); v=e3(t,q,.8); k.c.new_path(); k.c.move_to(540,820); k.c.arc(540,820,206,-1.571,-1.571+.314*v); k.c.close_path(); k.f(RED,.75); txt(k,540,940,'3 sec',84,LN,'D9',a=v)
@sc('c',7)
def _(k,g,t,u,L):
    lantai(k); p=L.w('packed')-.2; d=L.w('door')-.2; c=L.w('coin')-.45; pintu(k,900,1200,1.45,.8*e3(t,d,.6),'#8FB4E8',1,g)
    if t<d: org(k,440,1200,1.4,'bil',mood=-1,ra=(80,60) if t>p else (50,120)); beg(k,620,1200,1.35*spr(t,p,.5),0) if t>p else 0
    else:
        x=L2(440,700,cl((t-d)/.9)); org(k,x,1200,1.4,'bil',mood=-1,pose='walk' if t<d+.9 else 'st',ph=t*8,face=1 if t<c-.1 else -1,la=(-100,30) if t>c-.1 else (-46,110),ra=(50,110)); beg(k,x+90,1200,1.05); pen(k,[(170,1000),(520,1000),(520,1026),(170,1026),(170,1000)],1,s=778,sm=0,fill='#C98F55'); [pen(k,[(x_,1026),(x_,1200)],1,s=779) for x_ in (200,490)]; s=spr(t,c+.2,.4); koin(k,440,972,.40*s,1) if s>0 else 0
@sc('c',8,['"I OWE YOU','NOTHING"'],(1,),'nothing')
def _(k,g,t,u,L):
    nyala(k,g,540,900,440,GO,.6); pen(k,[(-300,1090),(1400,1090),(1400,1130),(-300,1130),(-300,1090)],1,s=780,sm=0,fill='#C98F55'); m=cl(u/1.6); sp=math.cos(u*14*(1-m)**1.2) if m<1 else 1; k.ell(540,1090,150,20,'#8A5A2A',.6); koin(k,540,880,2.5*spr(u,0,.4),sp)
@sc('c',9,['4 YEARS OF','SILENCE'],(1,),'four')
def _(k,g,t,u,L):
    q=L.w('four')-.2; lantai(k); org(k,130,1200,1.2,'saf',mood=-1,face=-1); org(k,950,1200,1.25,'bil',mood=-1,face=1)
    for i in range(4): s=spr(t,q+i*.32,.4); k.lay(540+((i%2)-.5)*260,700+(i//2)*270,s,(-.04,.03,.04,-.03)[i]); k.rr(-112,-118,224,236,20,FW); k.rr(-112,-118,224,236,20); k.st(LN,7); k.rr(-112,-118,224,64,20,RED); txt(k,0,-84,'YEAR',38,FW,'D9'); txt(k,0,32,str(i+1),130,LN,'D9'); k.end()
@sc('c',10,['HE KEPT','THE COIN'],(1,),'kept')
def _(k,g,t,u,L):
    f=L.w('four')-.1; q=L.w('safin')-.2; 
    if t<q: k.lay(540,800,1); a=min(.16,.16*cl(u/.6)) if t<f else .16-.32*e3(t,f,.8); k.c.rotate(-a); k.rr(-420,-8,840,16,8,LN); k.end(); pen(k,[(540,800),(460,1110),(620,1110),(540,800)],1,s=785,sm=0,fill='#C98F55'); ca,sa=math.cos(a),math.sin(a); xs,ys=540-400*ca,800+400*sa; xb,yb=540+400*ca,800-400*sa; k.circ(xs,ys-60,74,FW); k.c.new_path(); k.c.arc(xs,ys-60,74,0,7); k.st(LN,7); txt(k,xs,ys-58,'3 s',56,LN,'D9'); s=spr(t,f,.45); (k.lay(xb,yb-110*s,s),k.rr(-150,-90,300,180,30,RED),k.rr(-150,-90,300,180,30),k.st(LN,7),txt(k,0,4,'4 years',74,FW,'D9'),k.end()) if s>0 else 0
    else: nyala(k,g,540,800,440,GO,.6); tapak(k,540,840,1.42,0,coin=spr(t,q+.1,.5))
# ---------- part d
@sc('d',0,['THE','PSYCHOLOGY'],(1,),'psychology')
def _(k,g,t,u,L): nyala(k,g,540,780,480,'#8E7BD6',.7); kepala(k,540,840,1.75); api(k,520,900,.72*spr(u,.4,.6),t)
@sc('d',1,['ONLY WORDS'],(0,),'only')
def _(k,g,t,u,L):
    lantai(k); org(k,820,1200,1.35,'saf',mood=-1,face=-1,la=(-70,-20),ra=(50,60)); q=L.w('only')-.2
    for i,w_ in enumerate(('YOU!','WRONG!','ALWAYS!')): v=((t*.8+i/3)%1); x=60+560*v; y=680+i*130+30*math.sin(v*6); k.lay(x,y,.8+.4*v,-.05); (txt(k,0,0,w_,92,RED if t<q else '#8A97AE','D9',a=min(1,v*5)*(1-cl((v-.85)/.15)))); k.poly([(tw_(w_,'D9',92)/2+16,-30),(tw_(w_,'D9',92)/2+66,0),(tw_(w_,'D9',92)/2+16,30)],RED if t<q else '#8A97AE',1-cl((v-.85)/.15)); k.end()
def harimau(k,x,y,z,t,a=1):
    k.lay(x,y,z); P=[(-150,-40),(-170,-190),(-90,-150),(0,-168),(90,-150),(170,-190),(150,-40),(120,80),(0,130),(-120,80),(-150,-40)]; pen(k,P,1,s=790,fill='#F09A3A',a=a); [pen(k,q,1,w=11,s=791+i) for i,q in enumerate(([(0,-160),(0,-100)],[(-46,-150),(-34,-100)],[(46,-150),(34,-100)],[(-146,0),(-96,8)],[(146,0),(96,8)],[(-136,44),(-92,40)],[(136,44),(92,40)]))]; [ (k.ell(q,-34,26,20,FW),k.circ(q,-32,11,LN),k.line([(q-30*(1 if q<0 else -1)*1,-66),(q+26*(1 if q<0 else -1),-50)],LN,9)) for q in (-56,56)]; k.ell(0,22,24,16,LN); op=16+10*abs(math.sin(t*4)); k.ell(0,76,62,op+14,'#7A1F1F'); [k.poly([(q-12,64),(q+12,64),(q,92)],FW) for q in (-34,34)]; k.end()
@sc('d',2,['THERE IS','NO TIGER'],(1,),'no')
def _(k,g,t,u,L):
    ti=L.w('tiger')-.6; n=L.w('no')-.3; b=L.w('brother')-.5; lantai(k); org(k,270,1200,1.4,'saf',mood=-1,la=(-60,-40) if t>1 else (-50,100),ra=(60,-40),lean=4*math.sin(t*26)*(t<n)); m=e3(t,n,.5)
    if t<ti: hatid(k,760,740,1.05*(1+.14*max(0,math.sin(t*11)))); nyala(k,g,760,760,300,RED,.6)
    elif t<n+.5: harimau(k,800,900,1.35*spr(t,ti,.4)*(1-m),t); nyala(k,g,800,880,360,'#EC6A2C',.7)
    if t>b: org(k,800,1200,1.4*spr(t,b,.45),'bil',mood=-1,face=-1)
    elif t>n+.3: [pen(k,[(700+i*60,900),(710+i*60,870)],1,w=6,s=799+i,a=1-cl((t-n-.5)/.6)) for i in range(4)]
@sc('d',3,['FLOODING'],(0,),'flooding')
def _(k,g,t,u,L):
    q=L.w('flooding')-.5; m=e3(t,q,1.1); kepala(k,540,820,1.75); k.c.save(); k.c.new_path(); P=crv([(540+1.75*a,820+1.75*b) for a,b in [(-60,130),(-170,110),(-215,30),(-200,-70),(-150,-150),(-60,-200),(50,-205),(150,-165),(205,-80),(215,-10),(244,40),(212,58),(206,104),(160,132)]]); [k.c.line_to(*p) for p in P]; k.c.clip(); y=1060-620*m; k.poly([(100,1300)]+[(100+i*45,y+16*math.sin(t*4+i*.9)) for i in range(22)]+[(1100,1300)],'#4C93D9',.85); [k.circ(300+i*70,y+80+((i*67-t*60)%240),9,FW,.7) for i in range(8)]; k.c.restore(); 
    if m<.05: [org(k,(290,390,590,690)[i],940,.60*spr(u,.2+i*.15,.4),('fr','fr2','bro','zoy')[i],mood=0,face=1 if i%2==0 else -1) for i in range(4)]
@sc('d',4,['ABOVE 100','YOU STOP HEARING'],(1,),'hundred')
def _(k,g,t,u,L):
    h=L.w('hundred')-.2; r=L.w('hear')-.1; v=.35+.62*e3(t,h-.9,1.2); jantungm(k,250,1080,1.35,min(.98,v+.02*math.sin(t*14))); nyala(k,g,250,900,280,RED,.6*cl((v-.7)/.2)); org(k,780,1200,1.25,'saf',mood=-1,lean=3*math.sin(t*22)*(t>h)); W_=('listen','please','I was','alone')
    if t>r: [txt(k,600+(i%2)*260+14*math.sin(t*5+i),420+(i//2)*90,('bla','#!?','bla bla','@&!')[i],74,'#8A97AE','D9',a=.8) for i in range(4)]
@sc('d',5,['EXPLODE','OR SWALLOW'],(1,),'two')
def _(k,g,t,u,L):
    lantai(k); a=L.w('explode')-.2; b=L.w('swallow')-.2; org(k,260,1200,1.3,'bil',mood=3 if t>a else 0,la=(-70,-60) if t>a else (-50,120),ra=(70,-60) if t>a else (50,120)); api(k,260,572,.55*spr(t,a,.4),t); org(k,820,1200,1.3,'saf',mood=0,ra=(-6,10) if t>b else (50,120)); (k.circ(820,850,66*spr(t,b,.4),FW,.8),api(k,820,892,.30*spr(t,b,.4),t),pen(k,[(822,686),(812,730),(822,775)],e3(t,b,.5),w=8,col=RED,s=802)) if t>b else 0
@sc('d',6,['LOOKS CALM.','IS NOT CALM.'],(1,),'not')
def _(k,g,t,u,L):
    lantai(k); q=L.w('not')-.2; m=e3(t,q,.5); org(k,540,1200,1.55,'saf',mood=0); 
    if m>0: nyala(k,g,540,780,320,RED,.7*m); k.circ(540,784,122*m,FW,.88); k.c.new_path(); k.c.arc(540,784,122*m,0,7); k.st(LN,7); api(k,540,862,.52*m,t); k.line([(622,872),(704,966)],LN,18,m)
@sc('d',7,['THEIR PARTNER','FELT IT TOO'],(1,),'blood')
def _(k,g,t,u,L):
    h=L.w('hide')-.2; r=L.w('relax')-.5; b=L.w('blood')-.2; lantai(k); pen(k,[(260,1050),(820,1050)],1,s=804,w=9); pen(k,[(540,1050),(540,1200)],1,s=805,w=9); bangku(k,240); bangku(k,850); org(k,240,1200,1.25,'fr2',pose='ch',mood=-1 if t<h else 0,la=(-20,90),ra=(50,80)); org(k,850,1200,1.25,'fr',pose='ch',face=-1,mood=0 if t<b else -1,la=(-50,80),ra=(20,90))
    if t>h: s=spr(t,h,.4); k.lay(268,824,s); k.rr(-70,-70,140,140,50,'#EAF0F6'); k.rr(-70,-70,140,140,50); k.st(LN,6); [k.circ(q,-12,8,LN) for q in (-26,26)]; k.line([(-24,30),(24,30)],LN,6); k.end()
    if t>r: jantungm(k,480,720,.62*spr(t,r,.4),.62+.3*e3(t,r,1.)+.02*math.sin(t*13),0)
    if t>b: jantungm(k,690,720,.62*spr(t,b,.4),.40+.45*e3(t,b,1.4)+.02*math.sin(t*12),0); 
@sc('d',8,['A FROZEN FACE','IS NOT PEACE'],(1,),'frozen')
def _(k,g,t,u,L):
    lantai(k); q=L.w('storm')-.5; org(k,330,1200,1.12,'saf',mood=0); org(k,870,1200,1.12,'zoy',mood=-1,face=-1,la=(-40,40)); m=e3(t,q,.6); 
    cloud_(k,330,520 if LB else 556,1.15*spr(u,.3,.5),1,1,'#8492A8'); [k.line([(210+i*40,600+((t*300+i*47)%180)),(206+i*40,626+((t*300+i*47)%180))],BLU,6,m) for i in range(7)] if m>0 else 0; (pen(k,[(480,560),(440,640),(490,640),(450,730)],1 if int(t*5)%3 else .01,w=11,col=GO,s=808)) if m>.5 else 0; [ (k.c.new_path(),k.c.arc(330,820,300+i*70+70*((t*.9)%1),-.35,.35),k.st('#8492A8',9,m*(.8-.25*i))) for i in range(3)]
@sc('d',9,['A SMALL SPACE'],(0,),'small')
def _(k,g,t,u,L):
    q=L.w('small')-.3; m=io(t,q,.9); nyala(k,g,540,800,420*m+1,'#4FB08A',.7*m); d=L2(150,330,m); 
    for sg,w_,c in ((-1,'FEELING',RED),(1,'ANSWER',BLU)): k.lay(540+sg*d,800,1); k.rr(-150,-110,300,220,34,LN); k.rr(-142,-102,284,204,28,c); txt(k,0,4,w_,58,FW,'D9'); k.end()
    if m>.3: org(k,540,1060,.70*spr(t,q+.4,.5),'saf',mood=2,pose='sit',la=(-30,100),ra=(60,100)); pen(k,[(400,640),(540,590),(680,640)],m,w=8,s=810,col=GRN)
# ---------- part e
@sc('e',0,['5 HABITS'],(0,),'five')
def _(k,g,t,u,L):
    q=L.w('five')-.3; lantai(k); nyala(k,g,540,840,430,'#4FB08A',.6); org(k,540,1200,1.25,'saf',mood=1); [ (lambda x,y,s:(k.circ(x,y,84*s,LN),k.circ(x,y,76*s,GO),txt(k,x,y+3,str(i+1),max(6,int(104*s)),LN,'D9')) if s>.05 else 0)(540+390*math.cos(a),900+390*math.sin(a),spr(t,q+i*.13,.45)) for i,a in enumerate((-2.95,-2.26,-1.57,-.88,-.19))]
@sc('e',1,['1  NOTICE','THE BODY'],(1,),'notice')
def _(k,g,t,u,L): lantai(k); org(k,540,1200,1.55,'saf',mood=0,look=0); q=L.w('body')-.3; m=cl((t-q)/.4); [k.circ(x,y,r*(1+.12*math.sin(t*6)),RED,.38*m) for x,y,r in ((456,545,38),(624,545,38),(540,740,66),(420,866,40),(660,866,40))]; nyala(k,g,540,900,400,'#E9855A',.4)
@sc('e',2,['A WARNING','LIGHT'],(1,),'warning')
def _(k,g,t,u,L):
    a,b,c,w=L.w('hot')-.1,L.w('tight')-.1,L.w('fast')-.1,L.w('warning')-.3
    if t<w:
        lantai(k); org(k,540,1200,1.7,'saf',mood=-1); sm=math.sin(t*8)
        if t>a: [pen(k,[(540+sg*(130+i*24),500+10*sm),(540+sg*(144+i*24),470),(540+sg*(128+i*24),442-10*sm)],1,w=9,col=RED,s=812+i) for sg in (-1,1) for i in range(2)]; [k.circ(540+sg*92,480,24,RED,.7) for sg in (-1,1)]
        if t>b: [k.line([(540+sg*74,548),(540+sg*112,572)],RED,9) for sg in (-1,1)]
        if t>c: hatid(k,540,745,.36*(1+.16*max(0,math.sin(t*13))))
    else: s=spr(t,w,.5); on=.5+.5*math.sin(t*9); nyala(k,g,540,760,480,RED,.3+.5*on); k.lay(540,860,1.5*s); pen(k,[(-110,120),(-110,60),(110,60),(110,120),(-110,120)],1,s=815,sm=0,fill='#5A6478'); pen(k,[(-84,60),(-84,-40),(-50,-104),(0,-120),(50,-104),(84,-40),(84,60),(-84,60)],1,s=816,fill=mix('#F08A7A','#E4452F',on)); [k.line([(150*math.cos(a_),-40+150*math.sin(a_)),(200*math.cos(a_),-40+200*math.sin(a_))],RED,12,on) for a_ in (-2.9,-2.3,-1.57,-.85,-.25)]; k.end()
@sc('e',3,['2  SKIP THE','FIRST SENTENCE'],(1,),'answer')
def _(k,g,t,u,L): lantai(k); org(k,250,1200,1.35,'bil',mood=3 if t<L.e-.6 else -2,ra=(90,-20)); org(k,840,1200,1.35,'saf',mood=0,face=-1); v=(t*.75)%1; kbub(k,L2(330,760,v),500,'YOU ALWAYS...',cl(v*5)*(1-cl((v-.8)/.2))+.001,58,0,RED,mw=420)
@sc('e',4,['WAIT FOR','THE SECOND'],(1,),'wait')
def _(k,g,t,u,L):
    q=L.w('second')-.4; w=L.w('wait')-.2; lantai(k); org(k,170,1200,1.15,'saf',mood=0,look=8); 
    s=spr(u,.1,.45); k.lay(640,L2(700,640,cl((t-w)/.6)),s,-.03); k.rr(-290,-90,580,180,30,LN); k.rr(-280,-80,560,160,24,RED); txt(k,0,-26,'1st',44,FW,'D8'); txt(k,0,34,'"You never care!"',56,FW,'D8'); k.end(); s=spr(t,q,.5); 
    if s>0: k.lay(640,930,s,.02); k.rr(-290,-90,580,180,30,LN); k.rr(-280,-80,560,160,24,GRN); txt(k,0,-26,'2nd',44,FW,'D8'); txt(k,0,34,'"I needed you."',56,FW,'D8'); k.end(); nyala(k,g,640,930,360,'#4FB08A',.6)
@sc('e',5,['3  HEAR THE PAIN','UNDER THE WORDS'],(1,),'pain')
def _(k,g,t,u,L):
    q=L.w('pain')-.3; m=e3(t,q,.8); k.poly([(-1400,760)]+[(-1400+i*100,760+12*math.sin(t*2+i)) for i in range(40)]+[(2600,2600),(-1400,2600)],'#8CC6EE',.55); P=[(380,760),(450,600),(540,540),(620,610),(700,760),(380,760)]; pen(k,P,1,s=820,sm=0,fill=RED); txt(k,540,690,'ANGER',62,FW,'D9'); Q=[(300,776),(780,776),(860,920),(720,1130),(540,1200),(340,1110),(230,920),(300,776)]; pen(k,Q,m,s=821,sm=0,fill='#3D74B8'); txt(k,540,950,'PAIN',150,FW,'D9',a=cl((m-.7)/.3))
@sc('e',6)
def _(k,g,t,u,L):
    q=L.w('mean')-.1; lantai(k); org(k,280,1200,1.35,'zoy',mood=-2 if t<q else -1,ra=(70,-10) if t<q else (40,110)); org(k,840,1200,1.3,'saf',mood=0 if t<q+1 else -1,face=-1); kbub(k,400,470,'You are always late!',spr(u,.05,.4),70,-1,RED,mw=460) if t<q else (kbub(k,400,470,'I was alone. I was worried.',spr(t,L.w('alone')-.4,.4),70,-1,GO,mw=480),nyala(k,g,400,500,400,GO,.6))
@sc('e',7,['4  VOICE','GOES DOWN'],(1,),'down')
def _(k,g,t,u,L):
    a=L.w('up')-.3; b=L.w('down')-.4; lantai(k); org(k,200,1200,1.3,'bil',mood=3,ra=(80,-30)); org(k,880,1200,1.3,'saf',mood=1,face=-1,la=(-60,40)); h=60+110*cl((t-a)/.6); d=70-52*cl((t-b)/.6); X=[(270+i*5,800+h*math.sin(i*.42-t*14)*math.sin(i*.055)) for i in range(58)]; k.line(X,RED,11); X=[(560+i*5,800+d*math.sin(i*.22+t*5)*math.sin(i*.062)) for i in range(51)]; k.line(X,BLU,11)
@sc('e',8,['NO MORE','WOOD'],(1,),'stop')
def _(k,g,t,u,L):
    q=L.w('stop')-.2; m=io(t,q,2.2); lantai(k); nyala(k,g,540,980,420*(1-.5*m),'#EC6A2C',.75*(1-.7*m)); [k.lay(540,1180,1.5,r_) or k.rr(-120,-16,240,32,14,LN) or k.rr(-114,-10,228,20,10,'#8A5A34') or k.end() for r_ in (.25,-.25)]; api(k,540,1170,1.45*(1-.72*m),t); org(k,110,1200,1.15,'saf',mood=1,ra=(70,30) if t<q else (46,120)); [ (k.lay(200,990-i*0,1,.1),k.rr(-60,-14,120,28,12,'#8A5A34'),k.rr(-60,-14,120,28,12),k.st(LN,6),k.end()) for i in range(1) if t<q]; [k.circ(540+30*math.sin(t+i),800-i*70-30*((t*.8)%1),20+i*8,'#9AA7BC',.35*m) for i in range(3)]
@sc('e',9,['5  LET GO OF','THE LAST WORD'],(1,),'last')
def _(k,g,t,u,L):
    q=L.w('last')-.2; m=io(t,q,1.2); lantai(k); org(k,270,1200,1.4,'saf',mood=1,ra=(100,-30)); k.line([(270+1.4*128,1200-1.4*376),(620,740-240*m)],LN,5,1); k.lay(740,640-300*m,1+.04*math.sin(t*3),.05*math.sin(t*2)); pen(k,[(-150,0),(-110,-100),(0,-140),(110,-100),(150,0),(110,100),(0,140),(-110,100),(-150,0)],1,s=825,fill='#E4452F'); txt(k,0,-24,'LAST',62,FW,'D9'); txt(k,0,40,'WORD',62,FW,'D9'); k.end()
@sc('e',10)
def _(k,g,t,u,L):
    a=L.w('win')-.3; b=L.w('keep')-.4; lantai(k); org(k,540,1200,1.2,'saf',mood=0,look=-8 if t<b else 8); s=spr(t,a,.5); k.lay(170,760,s); pen(k,[(-90,-110),(90,-110),(70,20),(0,60),(-70,20),(-90,-110)],1,s=828,sm=0,fill=GO); pen(k,[(-90,-90),(-140,-80),(-120,-20),(-76,-6)],1,s=829); pen(k,[(90,-90),(140,-80),(120,-20),(76,-6)],1,s=830); pen(k,[(0,60),(0,110)],1,s=831,w=14); k.rr(-60,108,120,30,6,LN); k.end(); txt(k,170,980,'WIN?',92,LN if t<b else '#9AA7BC','D9',a=s if s<1 else 1); s=spr(t,b,.5); (org(k,900,1200,1.2*s,'bil',mood=1,face=-1),hatid(k,900,390,.34*s*(1+.05*math.sin(t*6))),txt(k,900,510,'KEEP?',92,RED,'D9',a=cl(s)),nyala(k,g,900,860,380,'#E9855A',.6)) if s>0 else 0
# ---------- part f
@sc('f',0)
def _(k,g,t,u,L):
    q=L.w('one')-.2; keluarga(k,mood=-1); org(k,400,1160,1.2,'bil',mood=-2,la=(-60,40),ra=(50,60)); org(k,720,1180,1.1,'saf',mood=0,face=-1,la=(-30,100),ra=(20,130)); meja(k,*MX,n=8 if LB else 5); [pen(k,[(500+i*30,1290-60),(514+i*30,1190-60+30),(526+i*30,1230)],1,w=6,s=835+i,col='#5B9BD8') for i in range(5)] if t>q else 0
@sc('f',1)
def _(k,g,t,u,L):
    h=L.w('hospital')-.8; f=L.w('forgot')-.3; lantai(k); org(k,250,1200,1.5,'bil',mood=3,ra=(90,-30),lean=8); nyala(k,g,250,760,330,RED,.55); s=spr(t,h,.5); (k.lay(790,960,s*.90),k.rr(-330,-300,660,470,34,FW),k.rr(-330,-300,660,470,34),k.st(LN,7),hosp(k,0,130,1.15,t),k.rr(170,-250,90,90,12,RED),k.rr(207,-238,16,66,2,FW),k.rr(182,-213,66,16,2,FW),k.end()) if t<f else kbub(k,760,560,'You all forgot me!',spr(t,f,.4),84,-1,RED,mw=500)
@sc('f',2,['NOBODY','KNEW THIS'],(1,),'nobody')
def _(k,g,t,u,L): nyala(k,g,540,800,430,'#5B9BD8',.6); s=spr(u,.1,.5); telefon(k,540,840,1.4*s,0,.03*math.sin(t*2)); k.lay(540,860,s); k.rr(-90,-40,180,150,26,LN); k.rr(-80,-30,160,130,20,GO); k.c.new_path(); k.c.arc(0,-44,56,3.14,6.29); k.st(LN,22); k.circ(0,24,20,LN); k.rr(-7,28,14,40,5,LN); k.end()
@sc('f',3,['11 CALLS','IN ONE NIGHT'],(0,),'eleven')
def _(k,g,t,u,L):
    q=L.w('eleven')-.2; nyala(k,g,540,820,470,'#5B9BD8',.6); telefon(k,540,850,1.65,1,0,telb(k)); n=int(11*cl((t-q)/1.4)) if t>q else 0; k.lay(900,520,spr(t,q,.4)); k.circ(0,0,112,LN); k.circ(0,0,102,RED); txt(k,0,4,str(max(1,n)),130,FW,'D9'); k.end()
@sc('f',4,['HE COULD WIN','IN 10 SECONDS'],(1,),'won')
def _(k,g,t,u,L):
    q=L.w('put')-.1; lantai(k); meja(k,*MX,n=0,y=1040); org(k,240,1200,1.4,'saf',mood=0,ra=(110,30),look=8); meja(k,*MX,n=0,y=1040); s=spr(t,q,.5); telefon(k,L2(420,720,s),L2(900,940,s),.52*(.7+.3*s),1,.10,telb(k)); nyala(k,g,720,880,330,GO,.7*s); [k.line([(720+230*math.cos(a),900+230*math.sin(a)),(720+290*math.cos(a),900+290*math.sin(a))],GO,11,s if s<1 else 1) for a in (-2.8,-2.2,-1.57,-.95,-.35)]
@sc('f',5,['HE WOULD','HAVE LOST'],(1,),'lost')
def _(k,g,t,u,L):
    q=L.w('lost')-.4; m=e3(t,q,.7); lantai(k); [org(k,x,1200,1.0,kd,mood=-2,face=1 if x<540 else -1,ra=(80,0) if x<540 else (30,110),la=(-80,0) if x>540 else (-30,110)) for x,kd in ((30,'fr2'),(190,'dad'),(890,'zoy'),(1050,'bro'))]; org(k,540,1200,L2(1.35,.62,m),'bil',mood=-1 if m<.5 else -3); nyala(k,g,540,980,300,'#5E6B80',.6*m)
@sc('f',6)
def _(k,g,t,u,L):
    S_=[L.w('one')-.1,L.w('two')-.1,L.w('three')-.1]; n=sum(t>q for q in S_); br=.5-.5*math.cos(max(0,t-S_[0])*3.2); nyala(k,g,540,800,340+130*br,'#4FA8C9',.75); koin(k,540,760,2.1+.12*br,math.cos(max(0,t-S_[0])*3.2*.5) if t>S_[0] else 1); [ (k.circ(420+i*120,1080,38,LN),k.circ(420+i*120,1080,31,'#4FA8C9' if i<n else FW)) for i in range(3)]
@sc('f',7)
def _(k,g,t,u,L):
    r=L.w('real')-.2; i_=L.w('not')-.6; f=L.w('forgive')-.9; nyala(k,g,540,840,470,'#5B9BD8',.6*cl((t-r)/.5)); lantai(k); org(k,540,1200,1.4,'bil',mood=3 if t<r else -3,la=(-60,-10) if t<r else (-30,110),ra=(60,-10) if t<r else (30,110)); [txt(k,150+i*250,500+(i%2)*110,w_,86,RED,'D9',a=(1-cl((t-r)/.5))*(.7+.3*math.sin(t*9+i))) for i,w_ in enumerate(('NOBODY!','YOU!','NEVER!','WHY?!'))] if t<r+.5 else 0
    if t>i_: kbub(k,540,470,'I was not there when he needed me.' if t<f else 'I cannot forgive myself.',spr(t,i_ if t<f else f,.45),68,0,mw=700)
@sc('f',8,['6 WORDS'],(0,),'six')
def _(k,g,t,u,L): lantai(k); q=L.w('said')-.3; org(k,540,1200,1.55,'saf',mood=0 if t<q else 1,la=(-46,120),ra=(24,150)); k.lay(584,872,1); pen(k,[(-34,-20),(40,-20),(34,50),(-28,50),(-34,-20)],1,s=840,sm=0,fill='#1B7A72'); k.rr(-20,-50,42,44,8,LN); k.end(); nyala(k,g,540,840,430,'#4FB08A',.6)
@sc('f',9)
def _(k,g,t,u,L):
    W_=[w for w,_,_ in L.W]; S_=[a for _,a,_ in L.W]; nyala(k,g,540,780,560,GO,.75); R=[(0,1),(2,3),(4,5)] if 1 else 0
    for j,r in enumerate(((0,1),(2,3),(4,5))):
        x=540-(sum(tw_(W_[i],'D9',190) for i in r)+50)/2
        for i in r: ww=tw_(W_[i],'D9',190); s=spr(t,S_[i]-.08,.45); (k.lay(x+ww/2,560+j*230,s),(k.rr(-ww/2-24,-104,ww+48,204,26,RED) if i==5 else 0),txt(k,0,0,W_[i],190,LN if i!=5 else FW,'D9'),k.end()) if s>0 else 0; x+=ww+50
    [k.circ(300+i*96,1170,24,GO if t>S_[i] else FW) or k.c.new_path() or k.c.arc(300+i*96,1170,24,0,7) or k.st(LN,6) for i in range(6)]
@sc('f',10)
def _(k,g,t,u,L):
    q=L.w('hurt')-.6; a=spr(u,.3,.45); b=spr(t,q,.45); s2=e3(t,L.w('two')-.2,.5) if 0 else 0
    for x,s,l,c,y in ((540,a,('You are right.',),'#9AA7BC',610),(540,b,('You are right','to be hurt.'),GRN,930)):
        if s>0: h=130 if len(l)==1 else 210; k.lay(x,y,s); k.rr(-430,-h/2-14,860,h+28,40,LN); k.rr(-420,-h/2-4,840,h+8,34,c); [txt(k,0,(i-(len(l)-1)/2)*96+3,z,84,FW,'D9') for i,z in enumerate(l)]; k.end()
    m=e3(t,L.w('not')-.1,.4); silangb(k,540,610,150,m*(1 if t<q else 1),RED,15); nyala(k,g,540,930,420,'#4FB08A',.6*cl(b))
@sc('f',11)
def _(k,g,t,u,L):
    n=L.w('nothing')-.2; s=L.w('sat')-.3; c=L.w('covered')-.3; lantai(k); m=io(t,s,.6); nyala(k,g,480,900,400,'#5B9BD8',.5*m); org(k,420,1200,1.45,'bil',pose='ch' if m>.5 else 'st',mood=3 if t<n else -1 if t<c else -3,la=(-50,70 if m>.5 else 110),ra=(50,70 if m>.5 else 110)); (pen(k,[(330,1040),(510,1040)],1,s=842,w=10),pen(k,[(340,1040),(340,1200)],1,s=843),pen(k,[(330,1040),(330,860)],1,s=844)) if m>.5 else 0; org(k,860,1200,1.35,'saf',mood=-1,face=-1,la=(-60,60) if t>c else (-46,120)); v=e3(t,c,.4); [ (k.line([(420+sg*70,L2(960,850,v)),(420+sg*30,L2(900,712,v))],LN,26,v),k.line([(420+sg*70,L2(960,850,v)),(420+sg*30,L2(900,712,v))],'#E8743B',14,v),k.ell(420+sg*30,L2(900,700,v),33,42,LN,v),k.ell(420+sg*30,L2(900,700,v),27,36,SK,v)) for sg in (-1,1)] if t>c else 0
# ---------- part g
def tangga(k,n,u): [ (pen(k,[(140+i*270,1200),(140+i*270,1200-150*(i+1)),(410+i*270,1200-150*(i+1)),(410+i*270,1200)],e3(u,i*.18,.5),s=635+i,sm=0,fill=('#8CC6EE','#F6C65B','#F08A6A')[i]),txt(k,275+i*270,1200-150*(i+1)+76,str(i+1),100,LN,'D9',a=cl((u-i*.18-.2)/.3))) for i in range(3)]
@sc('g',0,['3 STEPS'],(0,),'three')
def _(k,g,t,u,L): lantai(k); tangga(k,3,u); org(k,30,1200,.95,'saf',mood=1,ra=(60,-30)); nyala(k,g,800,640,330,GO,.6)
@sc('g',1,['1  FIND YOUR','WARNING LIGHT'],(1,),'find')
def _(k,g,t,u,L):
    a,b,c=L.w('hot')-.1,L.w('tight')-.1,L.w('fast')-.1; nyala(k,g,540,840,440,RED,.4); 
    for i,(s0,l) in enumerate(((a,'hot face'),(b,'tight hands'),(c,'fast words'))):
        s=spr(t,s0,.45); x,y=540,600+i*230
        if s<=0: continue
        k.lay(x,y,s,(-.02,.02,-.015)[i]); k.rr(-380,-94,760,188,40,FW); k.rr(-380,-94,760,188,40); k.st(LN,7); txt(k,-160,3,l,78,LN,'D8','lm'); k.c.save(); k.c.translate(-270,0)
        if i==0: k.circ(0,0,62,mix(SK,RED,.4+.2*math.sin(t*8))); k.c.new_path(); k.c.arc(0,0,62,0,7); k.st(LN,6); [k.circ(q,-4,6,LN) for q in (-20,20)]; k.line([(-18,28),(18,28)],LN,6)
        elif i==1: genggam(k,0,-14+2*math.sin(t*30),.40,sleeve='#23958B')
        else: k.rr(-66,-44,132,84,34,RED); k.poly([(-30,34),(10,34),(-40,66)],RED); [k.line([(-40+q*8,-16+q*20),(44-(t*160+q*30)%40,-16+q*20)],FW,9) for q in range(3)]
        k.c.restore(); k.end()
@sc('g',2,['2  BUY TIME'],(0,),'buy')
def _(k,g,t,u,L):
    q=L.w('want')-.3; r=L.w('give')-.2; lantai(k); org(k,250,1200,1.4,'saf',mood=0 if t<q else 1,ra=(80,-10)); org(k,880,1200,1.3,'zoy',mood=-2 if t<r else 0,face=-1); kbub(k,430,478,'I want to answer you well.' if t<r else 'Give me 20 minutes.',spr(t,q if t<r else r,.45),72,-1,GO,mw=560) if t>q else jamd(k,560,600,120,12,20,spr(u,.4,.5))
@sc('g',3,['20 MINUTES'],(0,),'twenty')
def _(k,g,t,u,L): m=cl((u-.4)/max(1,L.e-L.t0-.8)); jamd(k,360,820,210,12,int(20*m)+.01,spr(u,0,.5)); k.c.new_path(); k.c.move_to(360,820); k.c.arc(360,820,176,-1.571,-1.571+2.094*m); k.c.close_path(); k.f('#4FA8C9',.4); jantungm(k,820,1060,1.15,.92-.62*io(m,.1,.9),1); nyala(k,g,820,900,300,mix(RED,'#4FA8C9',m),.6)
@sc('g',4,['LIKE A DIFFERENT','PERSON'],(1,),'different')
def _(k,g,t,u,L):
    s=L.w('stopped')-.2; r=L.w('read')-.3; a=L.w('after')-.1; lantai(k); md=3 if t<s else 0 if t<a else 1; F=t>r and t<a; bangku(k,290,1.35); bangku(k,800,1.35); org(k,290,1200,1.35,'fr2',pose='ch',mood=md if md!=3 else 3,la=(20,50) if F else (-40,90),ra=(60,50) if F else (80,-10) if t<s else (50,90)); org(k,800,1200,1.35,'fr',pose='ch',face=-1,mood=md if md!=3 else 3,la=(-60,50) if F else (-80,-10) if t<s else (-50,90),ra=(-20,50) if F else (40,90))
    if F: [ (k.lay(x,905,spr(t,r,.4)),k.poly([(-84,-54),(0,-40),(84,-54),(84,54),(0,66),(-84,54)],c),pen(k,[(-84,-54),(0,-40),(84,-54),(84,54),(0,66),(-84,54),(-84,-54)],1,s=846,sm=0),k.line([(0,-40),(0,66)],LN,5),k.end()) for x,c in ((350,'#F6C65B'),(740,'#8CC6EE'))]
    if t<s: marah(k,540,700,1.2,t); nyala(k,g,540,800,350,RED,.6)
    if s<t<r: k.lay(545,560,spr(t,s,.4)); k.poly([(110*math.cos(i*.7854+.39),110*math.sin(i*.7854+.39)) for i in range(8)],RED); txt(k,0,3,'STOP',64,FW,'D9'); k.end()
    if t>a: hatid(k,545,700,.55*spr(t,a,.5)); nyala(k,g,545,820,380,'#4FB08A',.6)
@sc('g',5,['SAY WHEN YOU','WILL COME BACK'],(1,),'when')
def _(k,g,t,u,L):
    q=L.w('punishment')-.5; b=L.w('return')-.6; lantai(k); pintu(k,800,1200,1.45,(1-e3(t,b,.5))*.9,GO,1,g); org(k,300,1200,1.35,'zoy',mood=0 if t<b else -3,look=8); (org(k,800,1200,1.1,'saf',mood=1,face=-1,la=(-70,-50)),kbub(k,560,470,'Back at 8:30.',spr(u,.5,.4),72,1,GO)) if t<b else kbub(k,420,480,'...',spr(t,b+.5,.4),100,-1,'#E3E8F0')
@sc('g',6,['3  NAME','THE FEELING'],(1,),'name')
def _(k,g,t,u,L):
    S_=[L.w('angry')-.3,L.w('hurt')-.3,L.w('scared')-.3]; lantai(k); org(k,190,1200,1.35,'saf',mood=0 if t<S_[2] else -1,ra=(70,0)); 
    for i,(w_,c) in enumerate((('angry',RED),('hurt','#5B7FD0'),('scared to lose you','#8E7BD6'))):
        s=spr(t,S_[i],.45); (k.lay(690,600+i*200,s,(-.02,.02,-.01)[i]),k.rr(-310,-76,620,152,30,LN),k.rr(-301,-67,602,134,24,c),k.circ(-256,0,16,FW),txt(k,24,3,w_,72 if i<2 else 52,FW,'D9'),k.end()) if s>0 else 0
@sc('g',7,['THE ALARM','GETS QUIETER'],(1,),'alarm')
def _(k,g,t,u,L):
    q=L.w('alarm')-.2; w=L.w('words')-.3; m=io(t,q,1.6); kepala(k,540,820,1.75); s=1-.6*m; on=.5+.5*math.sin(t*(16-11*m)); nyala(k,g,500,820,300*s,RED,.7*s); k.lay(480,830,.85*s+.12); k.circ(0,0,90,LN); k.circ(0,0,80,mix('#F3B6A8',RED,on*s)); [k.line([(120*math.cos(a),120*math.sin(a)),((160+20*on)*math.cos(a),(160+20*on)*math.sin(a))],RED,12,on*s) for a in [i*.7854 for i in range(8)]]; k.end(); kbub(k,800,540,'I am hurt.',spr(t,w,.45),66,-1,GO)
@sc('g',8,['CALM IS NOT','ACCEPTING ALL'],(1,),'not')
def _(k,g,t,u,L): lantai(k); org(k,440,1200,1.5,'saf',mood=0,la=(-46,120),ra=(110,-30)); k.lay(760,820,spr(u,.4,.5)); k.poly([(150*math.cos(i*.7854+.39),150*math.sin(i*.7854+.39)) for i in range(8)],LN); k.poly([(140*math.cos(i*.7854+.39),140*math.sin(i*.7854+.39)) for i in range(8)],RED); txt(k,0,4,'STOP',88,FW,'D9'); k.end(); nyala(k,g,760,820,300,RED,.45)
@sc('g',9,['LEAVE, AND','ASK FOR HELP'],(0,1),'leave')
def _(k,g,t,u,L):
    q=L.w('calmest')-.2; h=L.w('help')-.4; lantai(k); pintu(k,800,1200,1.5,e3(t,q,.7),'#FFD98A',1,None); nyala(k,g,800,850,420,GO,.7*cl((t-q)/.6)); x=L2(260,640,cl((t-q-.3)/1.8)); org(k,x,1200,1.3,'zoy',mood=-3 if t<q else 0,pose='walk' if q+.3<t<q+2.1 else 'st',ph=t*7,ra=(50,110),lean=4*math.sin(t*18)*(t<q)); [ (coret(k,110+i*150,400+(i%2)*70,1.1,1,'#5E6B80',s=850+i)) for i in range(3)] if t<q else 0
    if t>h: org(k,1040,1200,1.2*spr(t,h,.45),'fr2',mood=1,face=-1,la=(-90,0)); hatid(k,930,560,.36*spr(t,h+.3,.4))
@sc('g',10,['CALM IS NOT','A WEAPON'],(1,),'weapon')
def _(k,g,t,u,L):
    a=L.w('look')-.2; h=L.w('another')-.2; lantai(k); org(k,250,1200,1.4,'fr',mood=1,ra=(80,10)); org(k,860,1200,L2(1.3,1.1,e3(t,h,.5)),'fr2',mood=-1 if t<h else -3,face=-1); kbub(k,420,460,'I am so calm. YOU are crazy.',spr(t,a,.45),70,-1,'#E3E8F0',mw=520) if t>a else 0
    if t>h: v=cl((t-h)/.4); k.lay(L2(420,700,v),840,1.3); k.poly([(-120,-16),(50,-16),(50,-50),(130,0),(50,50),(50,16),(-120,16)],RED); pen(k,[(-120,-16),(50,-16),(50,-50),(130,0),(50,50),(50,16),(-120,16),(-120,-16)],1,s=855,sm=0); k.end()
@sc('g',11,['THEY COME BACK','AND SAY SORRY'],(1,),'come')
def _(k,g,t,u,L):
    c=L.w('come')-.2; s=L.w('sorry')-.4; lantai(k); org(k,860,1200,1.35,'zoy',mood=-3 if t<s else 0 if t<L.e-.8 else 1,face=-1 if t>c else 1); 
    if t<c: org(k,300,1200,1.4,'saf',mood=3 if u<1.6 else -1,ra=(80,-30),lean=4*math.sin(t*20)*(u<1.6)); api(k,300,760,.7*(1-e3(u,1.4,.6)),t); nyala(k,g,300,760,330,RED,.55)
    else: x=L2(-100,470,e3(t,c,1.1)); org(k,x,1200,1.4,'saf',mood=-1,pose='walk' if t<c+.9 else 'st',ph=t*8,ra=(60,50),lean=8); kbub(k,470,470,'I am sorry. That was not fair.',spr(t,s,.45),68,-1,GO,mw=540) if t>s else 0
# ---------- part h
def pintuluar(k,g): lantai(k); pintu(k,900,1200,1.5,.9,'#33477A',1,None); k.circ(930,640,26,'#FFF1C4'); [k.circ(880+i*34,720+(i*53)%90,4,FW) for i in range(4)]
@sc('h',0)
def _(k,g,t,u,L): pintuluar(k,g); org(k,590,1200,1.4,'bil',mood=-1,face=-1); org(k,200,1200,1.3,'saf',mood=0) if u>1.2 else 0; nyala(k,g,590,860,330,GO,.45)
@sc('h',1)
def _(k,g,t,u,L): pintuluar(k,g); org(k,600,1200,1.4,'bil',mood=-1,face=-1,la=(-90,20)); org(k,200,1200,1.4,'saf',mood=0,ra=(24,150)); kbub(k,500,470,'What was in your pocket?',spr(u,.05,.45),70,1,mw=480); k.lay(234,960,.86); pen(k,[(-34,-20),(40,-20),(34,50),(-28,50),(-34,-20)],1,s=840,sm=0,fill='#1B7A72'); k.end(); nyala(k,g,240,970,200,GO,.7*(.6+.4*math.sin(t*4)))
@sc('h',2)
def _(k,g,t,u,L):
    q=L.w('coin')-.3; nyala(k,g,540,840,480,GO,.7); tapak(k,540,840,1.42,0,sleeve='#E8743B',flip=-1); y=L2(330,897,e3(t,q,.6)); koin(k,540,y,1.30,1 if t>q+.5 else math.cos((t-q)*12)) if t>q-.1 else tapak(k,540,500,.0001)
@sc('h',3,['9 YEARS'],(0,),'nine')
def _(k,g,t,u,L): lantai(k); org(k,540,1200,1.5,'bil',mood=-1,la=(34,70),ra=(-10,70)); koin(k,558,790,.55); nyala(k,g,558,790,280,GO,.7); kbub(k,540,340,'You kept this?',spr(u,.05,.4),76,0) if t<L.w('nine')-.3 or not LB else 0
@sc('h',4,['MY MOST','EXPENSIVE COIN'],(1,),'expensive')
def _(k,g,t,u,L):
    q=L.w('four')-.3; nyala(k,g,540,760,480,GO,.75); koin(k,540,760,2.6*spr(u,0,.5),1); s=spr(t,q,.5); 
    if s>0: k.lay(760,1010,s,-.08); pen(k,[(-230,-70),(170,-70),(240,0),(170,70),(-230,70),(-230,-70)],1,s=860,sm=0,fill=FW); k.circ(178,0,14,LN); txt(k,-20,3,'4 YEARS',84,RED,'D9'); k.end(); pen(k,[(938,1000),(860,900),(700,860)],1,s=861)
@sc('h',5)
def _(k,g,t,u,L):
    q=L.w('closed')-.3; p=L.w('put')-.2; nyala(k,g,540,840,470,GO,.6)
    if t<q: tapak(k,540,840,1.42,0,coin=1,sleeve='#E8743B',flip=-1)
    elif t<p: genggam(k,540,840,1.4*(.94+.06*spr(t,q,.3)),sleeve='#E8743B')
    else: lantai(k); org(k,330,1200,1.4,'saf',mood=0); org(k,760,1200,1.45,'bil',mood=-3,face=-1,la=(-116 if 0 else -118,110)); k.lay(384,942,1); pen(k,[(-34,-20),(40,-20),(34,50),(-28,50),(-34,-20)],1,s=840,sm=0,fill='#1B7A72'); k.end(); v=e3(t,p+.2,.8); koin(k,L2(560,392,v),L2(850,930,v),.36*(1-.6*cl((v-.8)/.2)))
@sc('h',6)
def _(k,g,t,u,L): q=L.w('next')-.4; pintuluar(k,g); org(k,610,1200,1.45,'bil',mood=1,face=-1,la=(-80,0)); org(k,200,1200,1.4,'saf',mood=1 if t>q else 0); kbub(k,470,460,'Keep it.' if t<L.w('you')-.2 else 'You will need it, the next time I shout.',spr(u,.05,.4) if t<L.w('you')-.2 else spr(t,L.w('you')-.2,.4),70,1,GO,mw=620)
@sc('h',7,['THEY','LAUGHED'],(1,),'laughed')
def _(k,g,t,u,L):
    q=L.w('laughed')-.3; m=cl((t-q)/.4); lantai(k); pintu(k,540,1200,1.75,1.,'#FFD98A',1,None); nyala(k,g,540,840,620,GO,.55+.35*m); b=8*abs(math.sin(t*9))*m; org(k,400,1200-b,1.4,'saf',mood=1 if m<.5 else 2,ra=(110,10),la=(-46,110),lean=6,tilt=.06*math.sin(t*9)*m); org(k,680,1200-8*abs(math.sin(t*9+1))*m,1.45,'bil',mood=1 if m<.5 else 2,face=-1,la=(-60,60),ra=(50,110),lean=-6,tilt=-.06*math.sin(t*9)*m); [txt(k,x,y-20*((t*1.4+i*.3)%1),'ha!',74,RED,'D9',a=m*(1-((t*1.4+i*.3)%1))) for i,(x,y) in enumerate(((180,640),(920,620),(540,470)))]
@sc('h',8,['WAIT','6 BREATHS'],(1,),'six')
def _(k,g,t,u,L):
    q=L.w('six')-.2; br=.5-.5*math.cos(t*1.9); nyala(k,g,540,780,330+130*br,'#4FA8C9',.75); koin(k,540,720,1.7+.14*br); [ (k.circ(540+(i-2.5)*120,1060,42,LN),k.circ(540+(i-2.5)*120,1060,35,'#4FA8C9' if t>q+i*.22 else FW)) for i in range(6)]
@sc('h',9)
def _(k,g,t,u,L):
    q=L.w('bilal')-.4; nyala(k,g,540,840,470,'#E9855A',.6); pr=.5+.5*math.sin(t*5)
    def f(kk): txt(kk,0,-150,'Bilal' if t>q else 'Comments',46,LN,'D9'); (kk.circ(0,-30,76,'#F6C9A2'),kk.c.new_path(),kk.c.arc(0,-30,76,0,7),kk.st(LN,6),[kk.circ(z,-40,7,LN) for z in (-24,24)],kk.c.new_path(),kk.c.arc(0,-24,30,.4,2.74),kk.st(LN,6),kk.circ(0,140,50+6*pr,GRN),icon(kk,'tel',0,140,54,FW)) if t>q else [ (kk.circ(-92,-86+i*78,22,('#23958B','#C9436B','#E8743B','#7C62B8')[i]),kk.rr(-58,-104+i*78,(150,110,160,120)[i]*cl((u-.3-i*.2)/.3)+1,34,14,'#E3EAF3')) for i in range(4)]
    telefon(k,540,840,1.65,1,.02*math.sin(t*(30 if t>q else 2))*(1 if t>q else .5),f)
# ---------- covers
KU={}
def _c1(k,g): basuh(k,560,860,470,RED,.55,3); org(k,330,1190,1.5,'bil',mood=3,ra=(110,-60),lean=12); org(k,830,1200,1.35,'saf',mood=2,face=-1,la=(-30,110),ra=(20,150)); meja(k,-40,1140,1060,4); marah(k,342,548,1.65,1)
def _cl(k,g): basuh(k,560,820,520,GO,.8,3); org(k,300,1210,1.35,'bil',mood=3,ra=(100,-60),lean=10); marah(k,310,632,1.5,1); org(k,880,1210,1.4,'saf',mood=2,face=-1,la=(-30,110),ra=(40,110)); k.circ(580,560,206,LN); k.circ(580,560,196,FW); tapak(k,572,600,.62,1); pen(k,[(700,720),(806,900)],1,w=9,s=870,col=RED)
def _c2(k,g): basuh(k,540,900,460,GO,.8,3); koin(k,540,960,2.4)
def _c3(k,g): basuh(k,540,900,460,'#4FB08A',.7,3); org(k,540,1230,1.6,'saf',mood=2); [ (k.circ(540+400*math.cos(a),960+400*math.sin(a),70,LN),k.circ(540+400*math.cos(a),960+400*math.sin(a),62,GO),txt(k,540+400*math.cos(a),963+400*math.sin(a),str(i+1),88,LN,'D9')) for i,a in enumerate((-2.95,-2.5,-.64,-.19,.25)) if 1]
def _c4(k,g): basuh(k,540,900,460,RED,.55,3); org(k,540,1240,1.9,'saf',mood=0); k.circ(540,730,130,FW,.9); k.c.new_path(); k.c.arc(540,730,130,0,7); k.st(LN,8); api(k,540,815,.56,1.)
def _c5(k,g): basuh(k,540,900,460,RED,.55,3); org(k,300,1230,1.5,'saf',mood=-2); jantungm(k,760,1130,1.5,.93)
KU.update(p6long=_cl,p6c1=_c1,p6c2=_c2,p6c3=_c3,p6c4=_c4,p6c5=_c5)
SFX={('a',1):[('imp','hits',0,(1.,)),('err','glass',0,())],('a',3):[('swell','breathes',0,(2.2,98))],('a',4):[('shim','quiet',0,())],('a',6):[('imp','cost',0,(.7,))],('b',5):[('imp','circle',0,(.6,))],('b',6):[('ding','coin',0,())],('b',8):[('swell','everything',0,(1.8,98))],('c',0):[('imp','opposite',0,(.7,))],('c',4):[('imp','always',0,(.8,)),('imp','never',0,(.8,))],('c',5):[('imp','wish',0,(.9,))],('c',7):[('drop','door',0,()),('ding','coin',0,())],('c',9):[('drop','four',0,())],('c',10):[('imp','four',0,(.8,)),('shim','kept',0,())],('d',2):[('err','tiger',0,()),('pop','no',0,()),('pop','brother',0,())],('d',4):[('err','hundred',0,())],('d',5):[('imp','explode',0,(.7,)),('drop','swallow',0,())],('d',6):[('err','not',0,())],('e',1):[('ding','one',0,())],('e',2):[('err','warning',0,())],('e',3):[('ding','two',0,())],('e',5):[('ding','three',0,())],('e',7):[('ding','four',0,())],('e',9):[('ding','five',0,())],('e',10):[('pop','win',0,()),('shim','keep',0,())],('f',3):[('ding','eleven',0,())],('f',5):[('drop','lost',0,())],('f',9):[('pop','you',0,()),('pop','right',0,()),('shim','hurt',0,())],('f',11):[('swell','sat',0,(2.4,98))],('g',1):[('pop','hot',0,()),('pop','tight',0,()),('pop','fast',0,())],('g',6):[('pop','angry',0,()),('pop','hurt',0,()),('pop','scared',0,())],('g',7):[('shim','quieter',0,())],('g',10):[('imp','another',0,(.8,))],('h',2):[('ding','coin',0,())],('h',4):[('imp','four',0,(.6,))],('h',5):[('swell','closed',0,(2.,131))],('h',7):[('shim','laughed',0,())]}

OZS={i:.80 for i in [('b',2),('c',3),('c',5),('e',3),('e',6),('f',1),('f',7),('g',2),('g',10),('g',11),('h',1),('h',6)]}; OZS['g',5]=.86
if not LB: PH.pop(('h',3))
