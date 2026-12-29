# video-07 scenes ("sit in the car"), one per spoken line. stage: x 0..1080 (16:9 shows about -660..1740; with a headline -1120..1270), ground y=1200
import p6sc as A
from p6sc import *
SC={}; PH={}; KU={}; NT=set()
def sc(p,j,ph=None,hi=(),at=None,nt=0):
    def d(f): SC[p,j]=f; (PH.__setitem__((p,j),(ph,hi,at)) if ph else 0); (NT.add((p,j)) if nt else 0); return f
    return d
def cr(k,x,y,r): k.c.new_path(); k.c.arc(x,y,r,0,7)
WARM='#FFD98A'; CAR='#D8533F'
# ---------- sky, house, car ----------
def senja(k,t,night=0,ground=1):
    P=('#33437C','#5A69A4','#8792C4') if night else ('#4C5BA0','#A678AE','#F6AE84'); n=34; k.rr(-1500,-1600,4200,1200,0,P[0])
    for i in range(n): q=i/(n-1); k.rr(-1500,-420+i*50,4200,52,0,mix(P[0],P[1],q*2) if q<.5 else mix(P[1],P[2],q*2-1))
    if night: k.circ(150,300,54,'#FFF1C4'); k.circ(172,288,46,mix(P[0],P[1],.8))
    [k.circ((i*197)%2500-700,20+(i*83)%(430 if night else 260),3+i%3,FW,(.55 if night else .35)+.35*math.sin(t*2+i)) for i in range(34)]
    if not night: [k.ell(x+((t*6)%60),y,w_,26,'#FFD9C2',.35) for x,y,w_ in ((-300,520,190),(160,430,150),(860,500,210),(1300,400,160))]
    if ground: k.rr(-1500,1196,4200,1500,0,'#38456B'); pen(k,[(-1500+i*260,1196) for i in range(17)],1,s=900,w=6)
def jendela(k,x,y,z,who=1,open_=.35,t=0.,look=-8,mood=0):
    """lit window with curtain; wife looks out from behind it"""
    k.lay(x,y,z); k.rr(-150,-170,300,340,10,WARM); k.c.save(); k.c.new_path(); k.c.rectangle(-146,-166,292,332); k.c.clip()
    if who: org(k,-6,560,1.15,'zoy',mood=mood,look=look,ra=(40,30))
    for sg in (-1,1): w_=150*(1-open_)+(16 if sg>0 else 0); k.poly([(sg*150,-170),(sg*(150-w_),-170),(sg*(150-w_*.72),170),(sg*150,170)],'#E88A74'); [k.line([(sg*(150-w_*q),-170),(sg*(150-w_*q*.8),170)],'#B85C4A',4,.7) for q in (.3,.62,1.)]
    k.c.restore(); k.rr(-150,-170,300,340,10); k.st(LN,10); k.rr(-168,164,336,22,6,LN); k.end()
def rumah(k,x,y,z,t=0.,who=1,op=.35,lamp=1,door=0.):
    k.lay(x,y,z); pen(k,[(-300,0),(-300,-430),(300,-430),(300,0),(-300,0)],1,s=901,sm=0,fill='#F2DDBE'); pen(k,[(-350,-420),(0,-640),(350,-420),(-350,-420)],1,s=902,sm=0,fill='#A8503F'); pen(k,[(150,-600),(150,-690),(210,-690),(210,-560)],1,s=903,sm=0,fill='#8C6B4E')
    k.end(); jendela(k,x-120*z,y-230*z,z*.86,who,op,t); k.lay(x,y,z)
    k.rr(110,-280,140,280,6,mix('#7A4B2C',WARM,door)); k.rr(110,-280,140,280,6); k.st(LN,8); (k.circ(228,-140,8,GO) if door<.5 else 0); k.circ(180,-330,17,'#FFE48A' if lamp else '#C9CED8'); cr(k,180,-330,17); k.st(LN,5); k.end()
WB=[(-132,-282),(-12,-282),(-12,-178),(-204,-178)]; WF=[(16,-282),(120,-282),(196,-178),(16,-178)]
def mobil(k,x,y,z,t,who=(),lamp=0,dome=0,spin=0,flip=1,fill=CAR):
    """side view, nose to the right. who = list of (kind,dx,mood,look) seen through the windows"""
    k.lay(x,y,z); k.c.scale(flip,1)
    if lamp: k.poly([(330,-110),(900,-40),(900,30),(330,-60)],'#FFE9A8',.45*lamp)
    k.ell(0,2,390,18,'#1A2340',.45)
    pen(k,[(-366,-50),(-360,-150),(-236,-178),(-156,-306),(136,-306),(236,-178),(346,-146),(360,-50),(-366,-50)],1,s=905,sm=0,fill=fill,w=8); gl=mix('#22305C','#FFE3A0',dome)
    for W_ in (WB,WF):
        k.poly(W_,gl); k.c.save(); k.c.new_path(); [k.c.line_to(*p) for p in W_]; k.c.clip()
        for kd,dx,md,lk in who: k.c.save(); k.c.scale(flip,1); org(k,flip*dx,142 if kd!='kid' else 34,.88,kd,mood=md,look=lk,la=(-20,40),ra=(20,40)); k.c.restore()
        k.c.restore(); (k.poly(W_,'#1B2750',.20) if not dome else 0); pen(k,W_+[W_[0]],1,s=906,sm=0,w=7)
    k.line([(2,-176),(2,-62)],LN,5); k.rr(30,-140,44,12,6,LN); k.rr(-180,-140,44,12,6,LN); k.line([(-350,-104),(352,-104)],'#FFFFFF',5,.35)
    for q in (-226,226): k.circ(q,-46,68,LN); k.circ(q,-46,32,'#C9D3DF'); [k.line([(q,-46),(q+30*math.cos(spin+a),-46+30*math.sin(spin+a))],LN,5) for a in (0,2.09,4.19)]
    k.circ(346,-116,16,'#FFE48A' if lamp else '#E9EEF5'); cr(k,346,-116,16); k.st(LN,5); k.rr(-372,-130,18,34,5,RED); k.end()
def dalam(k,t,who=(),dome=0.,wheel=1,mir=1):
    """inside the car seen through the windscreen: driver on the left of the picture"""
    k.rr(-1500,-420,4200,2700,0,'#2E3A66'); k.rr(-330,290,1740,900,120,mix('#4A5892','#C99A5E',dome*.75)); k.rr(-330,290,1740,900,120); k.st(LN,14)
    [k.circ(-250+i*170,360+(i*53)%150,4,FW,.5*(1-dome)) for i in range(11)]
    if dome: basuh(k,540,560,620,WARM,.9*dome,17)
    for x in (300,790): k.rr(x-95,470,190,150,44,'#6B4A55'); k.rr(x-95,470,190,150,44); k.st(LN,7); k.rr(x-165,600,330,520,60,'#7E5964'); k.rr(x-165,600,330,520,60); k.st(LN,7)
    for f in who: f()
    k.poly([(-1500,1010),(-330,1000),(540,972),(1410,1000),(2700,1010),(2700,2300),(-1500,2300)],'#27304F'); pen(k,[(-1500,1010),(-330,1000),(540,972),(1410,1000),(2700,1010)],1,s=907,w=8)
    if wheel: k.c.new_path(); k.c.arc(300,1096,150,3.25,6.17); k.st(LN,34); k.c.new_path(); k.c.arc(300,1096,150,3.25,6.17); k.st('#4B587F',20)
    if mir: k.line([(545,292),(545,330)],LN,12); k.rr(430,322,230,74,30,'#C7DDF2'); k.rr(430,322,230,74,30); k.st(LN,9)
def duduk(k,kd,mood=0,look=0,la=(-50,96),ra=(50,96),x=None,tilt=0,dy=0,lean=0):
    x=(300 if kd=='saf' else 790) if x is None else x; org(k,x,1190+dy,1.42,kd,pose='ch',mood=mood,look=look,la=la,ra=ra,tilt=tilt,lean=lean,face=1 if x<540 else -1)
TRK=lambda l:l
def kertas(k,x,y,z,T,rot=0,sz=66,col=LN,red=(),a=None,fill='#FFFDF3',w=640,deco=None,n=None):
    """a small handwritten paper; T list of lines; red = line numbers in red; n = letters shown so far"""
    if z<=0: return
    T=[TRK(l) for l in T]; sz*=min(1,(w-118)/max(1,max(tw_(l,'D7',sz) for l in T)))
    h=len(T)*sz*1.32+150; k.lay(x,y,z,rot); k.rr(-w/2+10,-h/2+14,w,h,10,'#1A2340',.22); k.rr(-w/2,-h/2,w,h,10,fill); k.rr(-w/2,-h/2,w,h,10); k.st(LN,6); k.line([(-w/2+64,-h/2+6),(-w/2+64,h/2-6)],'#F2A8A0',4); [k.line([(-w/2+12,-h/2+100+i*sz*1.32),(w/2-12,-h/2+100+i*sz*1.32)],'#BFD3EC',3) for i in range(len(T)+1)]; c=0
    for i,l in enumerate(T):
        s=l if n is None else l[:max(0,int(n)-c)]; c+=len(l)
        if s: txt(k,-w/2+90,-h/2+100+i*sz*1.32-sz*.40+sz*1.32*.0+sz*.72-8,s,sz,RED if i in red else col,'D7','lm')
    (deco(k,h) if deco else 0); k.end()
def pena(k,x,y,z,rot=.6): k.lay(x,y,z,rot); k.rr(-13,-190,26,170,10,'#2F7FD6'); k.rr(-13,-190,26,170,10); k.st(LN,5); k.poly([(-13,-22),(13,-22),(0,14)],'#F0D5A8'); pen(k,[(-13,-22),(13,-22),(0,14),(-13,-22)],1,s=908,sm=0,w=5); k.end()
def laci(k,x,y,z,op,n,g=None,glow=1.):
    """glove box: op 0..1 flap, n papers inside"""
    k.lay(x,y,z); k.rr(-470,-300,940,640,60,'#3A4670'); k.rr(-470,-300,940,640,60); k.st(LN,10); k.rr(-360,-190,720,380,34,'#1C2440'); 
    if op>.05:
        k.rr(-350,-180,700,360,28,mix('#1C2440',WARM,.75*op*glow)); R=random.Random(4)
        for i in range(int(n)): xx=-290+(i*97)%580; yy=150-(i//8)*44-(i%3)*10; k.lay(xx,yy,1,R.uniform(-.5,.5)); k.rr(-62,-40,124,80,6,('#FFFDF3','#FFF6DC','#F3F7FF')[i%3]); k.rr(-62,-40,124,80,6); k.st(LN,4); [k.line([(-44,-16+q*16),(44-14*(q%2),-16+q*16)],'#8FA3C4',4) for q in range(3)]; k.end()
        k.poly([(-360,190),(360,190),(400,190+190*op),(-400,190+190*op)],'#556396'); pen(k,[(-360,190),(360,190),(400,190+190*op),(-400,190+190*op),(-360,190)],1,s=909,sm=0)
    else: k.rr(-360,-190,720,380,34,'#556396'); k.rr(-70,-160,140,40,18,LN)
    k.rr(-360,-190,720,380,34); k.st(LN,9); k.end()
def ketuk(k,x,y,t,on): [k.line([(x+sg*(50+i*22)*.5,y-60-i*18),(x+sg*(80+i*22)*.62,y-96-i*22)],GO,9,.5+.5*math.sin(t*26+i)) for sg in (-1,0,1) for i in range(1)] if on else 0
def secawan(k,x,y,z,t): k.lay(x,y,z); k.poly([(-52,-60),(52,-60),(38,30),(-38,30)],FW); pen(k,[(-52,-60),(52,-60),(38,30),(-38,30),(-52,-60)],1,s=911,sm=0); pen(k,[(50,-40),(88,-26),(42,6)],1,s=912); k.rr(-46,-58,92,14,4,'#B9743A'); [pen(k,[(q+8*math.sin(t*3+q+i),-84-i*26) for i in range(4)],1,w=6,s=913+q,a=.55) for q in (-20,14)]; k.end()
def bata(k,x,y,rows,col='#C9705A'):
    for r in range(int(rows)):
        for c in range(2 if r%2==0 else 3): xx=x-90+(c*90 if r%2==0 else c*90-45); w_=84 if r%2==0 or c==1 else 40; xx=xx+(45 if r%2 and c==0 else 0); k.rr(xx,y-(r+1)*50,w_,44,5,col); k.rr(xx,y-(r+1)*50,w_,44,5); k.st(LN,5)
def awan(k,x,y,z,col='#8492A8'): cloud_(k,x,y,z,1,1,col)
def malamrumah(k,t,cx,lamp,who,dome=0,wx=900,**z): senja(k,t); rumah(k,wx,1200,.92,t,**z); mobil(k,cx,1232,.92,t,who,lamp,dome)
# ---------- part a
@sc('a',0,nt=1)
def _(k,g,t,u,L):
    x=L2(-1250,210,e3(u,0,max(1.6,L.e-L.t0-.7))); senja(k,t); rumah(k,890,1200,.92,t,who=0,op=.2); mobil(k,x,1236,.92,t,[('saf',74,0,4)],1,0,x/60); s=spr(t,L.w('seven')-.2,.45); jamd(k,170,560,128,19,10,s)
@sc('a',1,nt=1)
def _(k,g,t,u,L):
    e=L.w('engine')+.35; l=L.w('lights')+.3; q=L.w('nobody')-.1; senja(k,t); mobil(k,560,1236,1.32,t,[('saf',74,0 if t<q else -1,4)],1-e3(t,l,.15)); [k.circ(40-60*((u*1.3+i*.4)%1),1170-50*((u*1.3+i*.4)%1),16+22*((u*1.3+i*.4)%1),'#C9CED8',.5*(1-((u*1.3+i*.4)%1))) for i in range(3)] if t<e else 0
    if t>q: s=spr(t,q+.2,.45); k.lay(900,690,s,.03*math.sin(t*2)); txt(k,0,0,'?',230,WARM,'D9'); k.end()
@sc('a',2,nt=1)
def _(k,g,t,u,L):
    k.rr(-1500,-420,4200,2700,0,'#5D5A86'); [k.line([(-1500,-300+i*110),(2700,-300+i*110)],'#4E4B75',5) for i in range(24)]; jendela(k,540,960,1.55,1,.62,t,-9,-1 if t>L.w('fifteen') else 0); S_=[L.w('five'),L.w('ten'),L.w('fifteen')]
    for i,(q,n) in enumerate(zip(S_,(5,10,15))): s=spr(t,q-.15,.45); (jamd(k,190+i*350,455,104,19,10+n,s),) if s>0 else 0; (k.lay(190+i*350,595,s),k.rr(-104,-36,208,72,34,RED if i==2 else LN),txt(k,0,3,f'{n} min',50,FW,'D9'),k.end()) if s>0 else 0
@sc('a',3,['HE IS HOME.','WHY NOT COME IN?'],(1,),'why',1)
def _(k,g,t,u,L):
    q=L.w('why')-.2; senja(k,t); rumah(k,900,1200,.92,t,who=1,op=.45); mobil(k,200,1236,.88,t,[('saf',74,-1,4)]); m=e3(t,q,.8); [k.circ(L2(420,840,i/7),1150-70*math.sin(i/7*3.14),11,WARM,cl(m*8-i)) for i in range(8)]
@sc('a',4,['212','SMALL PAPERS'],(1,),'two',1)
def _(k,g,t,u,L):
    o=L.w('glove')-.3; dalam(k,t,wheel=0,mir=0); laci(k,540,880,1.12,e3(t,o,.6),40*cl((t-o-.2)/.8)); q=L.w('two')-.1; n=int(212*cl((t-q)/1.3)); s=spr(t,q,.4); (k.lay(860,520,s),k.circ(0,0,120,LN),k.circ(0,0,109,RED),txt(k,0,4,str(max(1,n)),108,FW,'D9'),k.end()) if s>0 else 0
@sc('a',5,nt=1)
def _(k,g,t,u,L):
    c=L.w('cry')-.5; k.c.translate(-250,0); dalam(k,t,[lambda:duduk(k,'zoy',-1 if t<c else -3,-6,(-30,60),(20,60))],.55,0); kertas(k,782,962,.40,['','',''],-.04)
# ---------- part b
@sc('b',0,nt=1)
def _(k,g,t,u,L):
    a=L.w('safin')-.2; b=L.w('woman')-.2; senja(k,t); mobil(k,170,1240,1.15,t,[('saf',74,0,4)],0,.0); jendela(k,860,880,1.05,1,.6,t,-9)
    for q,x,y,w_ in ((a,240,770,'SAFIN'),(L.w('zoya')-.2,860,630,'ZOYA')): s=spr(t,q,.45); (k.lay(x,y,s,-.02),k.rr(-130,-46,260,92,22,RED),txt(k,0,3,w_,66,FW,'D9'),k.end()) if s>0 else 0
@sc('b',1,['9 YEARS','MARRIED'],(1,),'nine')
def _(k,g,t,u,L):
    m=L.w('milk')-.4; nyala(k,g,540,840,460,'#E9855A',.55); lantai(k); org(k,340,1200,1.35,'saf',mood=1,ra=(104,-6) if t>m else (56,110)); org(k,780,1200,1.3,'zoy',mood=1 if t<m else 2,face=-1); hatid(k,560,500,.5*spr(u,.4,.5)*(1+.05*math.sin(t*5)))
    if t>m: k.lay(340+1.35*132,1200-1.35*376,1.1*spr(t,m,.4)); k.rr(-40,-110,80,110,6,FW); k.rr(-40,-110,80,110,6); k.st(LN,6); k.poly([(-40,-110),(0,-146),(40,-110)],'#8CC6EE'); pen(k,[(-40,-110),(0,-146),(40,-110),(-40,-110)],1,s=915,sm=0,w=6); txt(k,0,-50,'MILK',28,BLU,'D9'); k.end()
@sc('b',2,['ALONE,','IN THE DARK'],(1,),'alone',1)
def _(k,g,t,u,L): senja(k,t,1); mobil(k,540,1236,1.42,t,[('saf',74,-1,2)]); k.rr(-1500,-420,4200,2700,0,'#0E1636',.34*cl((t-L.w('alone')+.2)/.8))
@sc('b',3)
def _(k,g,t,u,L): lantai(k); tingkap(k,140,640,.8,1); org(k,340,1200,1.4,'zoy',mood=1,ra=(80,-20)); org(k,850,1200,1.35,'saf',mood=0,face=-1); kbub(k,470,470,'Do you love that car more than me?',spr(t,L.w('do')-.2,.45),72,-1,GO,mw=640)
@sc('b',4)
def _(k,g,t,u,L):
    q=L.w('not')-.4; lantai(k); org(k,540,1200,1.55,'saf',mood=2 if t<q else -1,tilt=.05*math.sin(t*9)*(t<q)); [txt(k,x,y-20*((t*1.4+i*.3)%1),'ha!',74,RED,'D9',a=(1-((t*1.4+i*.3)%1))) for i,(x,y) in enumerate(((250,640),(820,620)))] if t<q else kbub(k,790,470,'...',spr(t,q+.1,.4),110,-1,'#E3E8F0')
@sc('b',5)
def _(k,g,t,u,L):
    lantai(k); org(k,540,1200,1.25,'zoy',mood=-1,la=(-40,110),ra=(26,-6)); nyala(k,g,540,820,420,'#8E7BD6',.6)
    for q,x,y,w_ in ((L.w('talking')-.4,150,640,'Talking to someone?'),(L.w('hiding')-.4,930,640,'Hiding something?'),(L.w('tired')-.4,540,410,'Tired of me?')): kbub(k,x,y+8*math.sin(t*2+x),w_,spr(t,q,.45),58,1 if x<540 else -1 if x>540 else 0,RED if x==540 else '#FFFFFF',mw=330 if x!=540 else 500)
@sc('b',6,['THE MIND WRITES','THE WORST STORY'],(1,),'worst')
def _(k,g,t,u,L):
    w_=L.w('writes')-.2; b=L.w('worst')-.4; kepala(k,540,830,1.75); m=cl((t-w_)/1.4); k.lay(520,800,1); k.rr(-150,-170,300,330,12,'#FFFDF3'); k.rr(-150,-170,300,330,12); k.st(LN,6); [k.line([(-116,-120+i*52),(-116+232*cl(m*5-i),-120+i*52)],LN if t<b else RED,9) for i in range(5)]; k.end(); (pena(k,520-116+232*((m*5)%1),800-112+min(4,int(m*5))*52,.8) if m<1 else 0); nyala(k,g,520,800,330,RED,.7*cl((t-b)/.4)); awan(k,520,470,1.2*spr(t,b,.5),'#5E6B80') if t>b else 0
@sc('b',7,nt=1)
def _(k,g,t,u,L):
    q=L.w('walked')-.3; senja(k,t,1); rumah(k,960,1200,.92,t,who=0,op=.7,door=1.); x=L2(960+150,470,cl((t-L.w('slippers')+.1)/2.2)); mobil(k,60,1236,.92,t,[('saf',74,-1,2)]); org(k,x,1230,.92,'zoy',mood=0,face=-1,pose='walk' if t>L.w('slippers')-.1 and x>474 else 'st',ph=t*7,slip=1)
# ---------- part c
@sc('c',0,['NOT ON','THE PHONE'],(1,),'phone',1)
def _(k,g,t,u,L):
    dalam(k,t,[lambda:duduk(k,'saf',-1,2)]); q=L.w('phone')-.3; s=spr(t,q,.45); telefon(k,790,760,.62*s,0,.05); silangb(k,790,760,120,cl((t-q-.35)/.35),RED,20)
def cermin(k,t,mood,look=0,tilt=0,jit=0.):
    dalam(k,t,wheel=0,mir=0); k.line([(540,250),(540,470)],LN,30); k.rr(20,450,1040,560,170,LN); k.rr(44,474,992,512,150,'#A9C6E6'); k.c.save(); k.rr(44,474,992,512,150); k.c.clip(); k.rr(44,474,992,512,0,'#7F9CC9',.35); org(k,540+jit,1540,2.05,'saf',mood=mood,look=look,tilt=tilt); k.poly([(120,474),(300,474),(60,986),(-120,986)],FW,.14); k.c.restore(); k.rr(44,474,992,512,150); k.st('#DCE6F2',7)
@sc('c',1,['PRACTISING','A SMILE'],(1,),'practising',1)
def _(k,g,t,u,L): q=L.w('practising')+.1; cermin(k,t,0 if t<q else 1)
@sc('c',2,nt=1)
def _(k,g,t,u,L):
    f=L.w('fall')-.2; r=L.w('try')-.2; cermin(k,t,1 if t<f else -1 if t<r else 1,jit=2.5*math.sin(t*24)*(t>r)); v=(t-f)/.7
    if 0<v<1: k.lay(560,760+v*v*300,2.05,.5*v); pen(k,[(-13,0),(0,13),(13,0)],1,s=916,w=6); k.end()
@sc('c',3,nt=1)
def _(k,g,t,u,L):
    q=L.w('knocked')-.1; j=L.w('jumped')-.1; o=L.w('opened')
    if t<o: senja(k,t,1); mobil(k,360,1240-10*max(0,math.sin((t-j)*9))*(j<t<j+.35),1.42,t,[('saf',74,0 if t<j else 3 if t<j+.6 else 0,6)]); org(k,860,1240,1.45,'zoy',mood=0,face=-1,la=(-112,-6+10*math.sin(t*22)*(t<j)),slip=1); ketuk(k,660,880,t,q<t<j+.2)
    else: v=e3(t,o+.1,.7); dalam(k,t,[lambda:duduk(k,'saf',0,8,ra=(86,40)),lambda:duduk(k,'zoy',0,-8,x=L2(1250,790,v))],.45*v)
@sc('c',4,nt=1)
def _(k,g,t,u,L): q=L.w('quiet')-.7; dalam(k,t,[lambda:duduk(k,'saf',0 if t<q else -1,8 if t<q else -4),lambda:duduk(k,'zoy',0,-8)],.45,mir=0); kbub(k,700,420,'What do you do here, every night?',spr(u,.05,.45),66,.5,mw=560) if t<q else kbub(k,320,440,'...',spr(t,q+.2,.4),110,0,'#E3E8F0')
@sc('c',5,nt=1)
def _(k,g,t,u,L): q=L.w('opened')-.1; dalam(k,t,wheel=0,mir=0); laci(k,540,860,1.18,e3(t,q,.6),40*cl((t-q-.1)/.7))
@sc('c',6,['ONE WORRY','STAYS HERE'],(1,),'leave',1)
def _(k,g,t,u,L):
    w_=L.w('write')-.2; l=L.w('leave')-.4; dalam(k,t,wheel=0,mir=0)
    if t<l: m=cl((t-w_)/2.2); kertas(k,540,800,1.12,['','',''],-.02); [pen(k,[(300+i*26,744+j*98+(12*math.sin(i*1.9+j))) for i in range(18)],cl(m*3-j),w=9,s=917+j) for j in range(3)]; j=min(2,int(m*3)); pena(k,300+442*((m*3)%1 if m<1 else 1),744+j*98,1.15) if m<1 else 0
    else: laci(k,540,900,1.12,1,34); v=e3(t,l+.1,.8); kertas(k,540,L2(420,880,v),.34*(1-.35*v),['','',''],.2*v)
def kt(T,red=(),sz=66,rot=-.02,deco=None,dome=.35):
    def f(k,g,t,u,L): dalam(k,t,wheel=0,mir=0,dome=dome); s=spr(u,0,.45); kertas(k,540,L2(1500,790,min(1,s)),1.18,T,rot+.01*math.sin(t*1.4),sz,red=red,deco=deco)
    return f
sc('c',7,nt=1)(kt(['The boss','shouted at me','in front of','everyone.'],(1,),78))
def _kasut(k,h): k.lay(228,h/2-52,.74,-.06); pen(k,[(-90,30),(-86,-20),(-30,-6),(30,-34),(66,-70),(86,-60),(80,30),(66,30),(62,-10),(20,30),(-90,30)],1,s=920,sm=0,fill='#C9436B',w=6); k.end()
sc('c',8,nt=1)(kt(['I could not buy','the shoes she liked.','I said they','were ugly.'],(3,),60,.02,_kasut))
sc('c',9,nt=1)(kt(['My back hurts.','I told them','I am fine.'],(2,),80,-.025))
@sc('c',10,nt=1)
def _(k,g,t,u,L):
    q=L.w('lied')-.15; b=L.w('asked')-.5; dalam(k,t,wheel=0,mir=0,dome=.45); T=['Zoya asked if','I am okay.','I said yes.','']; s=spr(u,.1,.5); kertas(k,540,790,1.2*s,T,.012*math.sin(t),82); z=spr(t,q,.4)
    if z>0: k.lay(470,1003,z*1.2,-.03); txt(k,0,0,'I lied.',104,RED,'D9'); k.end()
@sc('c',11,nt=1)
def _(k,g,t,u,L): dalam(k,t,[lambda:duduk(k,'saf',-1,8,ra=(96,60)),lambda:duduk(k,'zoy',-3,-4,(-20,64),(14,64))],.5); kertas(k,790,985,.34,['','',''],.04)
# ---------- part d
@sc('d',0,['THE','PSYCHOLOGY'],(1,),'psychology')
def _(k,g,t,u,L): nyala(k,g,540,780,480,'#4FA8C9',.7); kepala(k,540,840,1.75); mobil(k,510,930,.62*spr(u,.35,.55),t,[('saf',74,0,2)],0,.9)
@sc('d',1,['THE MIND','TAKES LONGER'],(1,),'mind')
def _(k,g,t,u,L):
    q=L.w('mind')-.2; lantai(k); rumah(k,900,1200,.72,t,who=0,op=.6); x=L2(-60,610,cl(u/max(1.2,q-L.t0-.3))); org(k,x,1200,1.15,'saf',mood=0,pose='walk' if x<606 else 'st',ph=t*7); s=spr(t,q,.5); mx=140+60*math.sin(t*.7)
    if s>0: k.lay(mx,760,s); kepala(k,0,0,.72); k.end(); coret(k,mx,740,.62*s,1,RED); [k.circ(mx+130+i*70,800+i*52,9,LN,.6*s if s<1 else .6) for i in range(5)]; nyala(k,g,mx,760,240,RED,.5)
@sc('d',2,['YOU NEED','A DOOR'],(1,),'door')
def _(k,g,t,u,L):
    h=L.w('home')-.2; d=L.w('door')-.3; lantai(k); org(k,170,1200,1.25,'saf',mood=0,la=(-50,110),ra=(50,110)); pen(k,[(158,776),(182,776),(190,862),(170,884),(150,862),(158,776)],1,s=922,sm=0,fill=RED,w=5); s=spr(t,h,.5); org(k,920,1200,1.25*s,'saf',mood=1,face=-1,la=(-70,-10)) if s>0 else 0; z=spr(t,d,.5); pintu(k,545,1200,1.35*z,.8*e3(t,d+.3,.7),GO,1,g) if z>0 else 0
@sc('d',3,['"ROLE','TRANSITION"'],(1,),'transition')
def _(k,g,t,u,L):
    c=L.w('car')-.3; lantai(k); k.rr(-20,620,230,580,8,'#9FB4CF'); k.rr(-20,620,230,580,8); k.st(LN,8); [k.rr(14+c_*66,660+r*96,42,56,4,'#FFE48A' if (r*3+c_)%4 else '#5E6B80') for r in range(5) for c_ in range(3)]; rumah(k,960,1200,.62,t,who=0,op=.6); v=e3(t,c,.8); mobil(k,L2(-300,560,v),1222,.70,t,[('saf',74,2,2)],0,.8,v*9); (nyala(k,g,560,1080,300,GO,.7*v),(txt(k,560,900,'shh...',74,LN,'D8',a=cl((t-c-.8)/.4))))
@sc('d',4,['3 DAYS'],(0,),'three')
def _(k,g,t,u,L):
    a=L.w('air')-.3; w_=L.w('wives')-.2; lantai(k); org(k,250,1200,1.25,'fr',mood=0,ra=(90,10)); s=spr(t,a,.5)
    if s>0: k.lay(570,850,s); k.circ(0,0,170,LN); k.circ(0,0,156,'#16402F'); [(k.c.new_path(),k.c.arc(0,0,r,0,7),k.st('#4FD08A',4,.7)) for r in (52,104,150)]; an=t*2.2; k.poly([(0,0),(150*math.cos(an-.35),150*math.sin(an-.35)),(150*math.cos(an),150*math.sin(an))],'#4FD08A',.45); [k.circ(x,y,9,'#D8FFE6') for x,y in ((-60,-70),(70,-30),(20,90))]; k.end(); k.lay(570,560,s,-.35); k.poly([(-90,-9),(70,-9),(100,0),(70,9),(-90,9)],FW); pen(k,[(-90,-9),(70,-9),(100,0),(70,9),(-90,9),(-90,-9)],1,s=923,sm=0,w=5); pen(k,[(10,0),(-40,70),(-14,70),(44,0)],1,s=924,sm=0,w=5,fill=FW); pen(k,[(10,0),(-40,-60),(-14,-60),(44,0)],1,s=925,sm=0,w=5,fill=FW); k.end()
    org(k,900,1200,1.2*spr(t,w_,.45),'fr2',mood=0,face=-1) if t>w_ else 0
@sc('d',5,['MORE QUIET.','LESS ANGER.'],(1,),'less')
def _(k,g,t,u,L):
    s=L.w('supportive')-.3; q=L.w('quiet')-.2; r=L.w('less')-.2; lantai(k); bangku(k,300,1.35); org(k,300,1200,1.35,'fr',pose='ch',mood=-1 if t<q else 0,la=(-30,90),ra=(50,86)); org(k,760,1200,1.3,'fr2',mood=0 if t<s else 1,face=-1,la=(-70,30) if t>s else (-40,110)); hatid(k,560,620,.42*spr(t,s,.5)); m=e3(t,r,1.2); k.lay(980,1080,spr(t,r-.3,.4)) if t>r-.3 else 0
    if t>r-.3: k.rr(-34,-360,68,360,30,FW); k.rr(-26,-352+230*m,52,344-230*m,22,mix(RED,'#4FA8C9',m)); k.rr(-34,-360,68,360,30); k.st(LN,7); k.end(); api(k,980,1160,.34,t)
@sc('d',6,['NOT A WALL.','A FILTER.'],(1,),'filter')
def _(k,g,t,u,L):
    f=L.w('filter')-.3; s=L.w('storm')-.4; lantai(k); org(k,880,1200,1.05,'zoy',mood=1 if t>s else 0,face=-1); org(k,1040,1200,.95,'kid',mood=1 if t>s else 0,face=-1); m=e3(t,f,.6)
    if m<1: bata(k,560,1200,12*(1-m)+.01)
    if m>0: k.lay(560,900,m); k.rr(-46,-310,92,600,40,'#CDE8F7',.9); k.rr(-46,-310,92,600,40); k.st(LN,8); [k.line([(-34,-270+i*44),(34,-270+i*44)],LN,4,.6) for i in range(13)]; k.end()
    awan(k,190,620,1.2,'#5E6B80'); [k.line([(90+i*44,700+((t*330+i*61)%360)),(84+i*44,734+((t*330+i*61)%360))],BLU,7) for i in range(6)]; pen(k,[(230,690),(180,790),(236,790),(190,900)],1 if int(t*5)%3 else .01,w=12,col=GO,s=926)
    [k.line([(260+q*220,840+i*70),(330+q*220,840+i*70)],'#5E6B80',9,1-q) for i in range(4) for q in [((t*.8+i*.27)%1)]]
@sc('d',7,['9 MINUTES','FASTER'],(1,),'nine')
def _(k,g,t,u,L):
    s=L.w('sleep')-.3; f=L.w('five')-.6; n=L.w('nine')-.3; lantai(k); tingkap(k,880,560,.8,1); k.rr(140,1030,800,90,20,'#C9DDEE'); k.rr(140,1030,800,90,20); k.st(LN,8); k.rr(110,860,40,340,10,'#8C6B4E'); k.rr(110,860,40,340,10); k.st(LN,7); k.rr(930,960,36,240,10,'#8C6B4E'); k.rr(930,960,36,240,10); k.st(LN,7); k.rr(170,966,210,76,34,FW); k.rr(170,966,210,76,34); k.st(LN,6)
    k.lay(300,960,1.0,-.12); k.circ(0,0,62,SK); cr(k,0,0,62); k.st(LN,8); pen(k,[(-60,-8),(-50,-48),(0,-72),(48,-44),(60,-10),(24,-34),(-24,-34),(-60,-8)],1,s=927,fill='#3B2A22'); [pen(k,[(q-10,2),(q,9),(q+10,2)],1,w=6,s=928,j=.3) if t>n else k.circ(q,4,7,LN) for q in (-22,22)]; pen(k,[(-12,28),(0,34),(12,28)],1,w=6,s=929,j=.3); k.end(); pen(k,[(380,1030),(420,940),(620,920),(860,950),(930,1030),(380,1030)],1,s=930,fill='#7FA8D8')
    z=spr(t,f,.5)*(1-e3(t,n,.5)); 
    if z>0.02: k.lay(600,720,z); k.rr(-130,-170,260,330,10,'#FFFDF3'); k.rr(-130,-170,260,330,10); k.st(LN,6); [(k.rr(-104,-130+i*56,26,26,5),k.st(LN,5),k.line([(-62,-117+i*56),(-62+160*cl((t-f-.3-i*.3)/.3),-117+i*56)],LN,8)) for i in range(5)]; k.end()
    if t>n: [txt(k,400+i*70,880-i*80+10*math.sin(t*2+i),'z',70+i*26,LN,'D9',a=cl((t-n-i*.25)/.3)) for i in range(3)]; nyala(k,g,540,900,420,'#8E7BD6',.6)
@sc('d',8,['PAPER HOLDS','THE WORRY'],(1,),'stop')
def _(k,g,t,u,L): q=L.w('paper')-.6; m=io(t,q,1.1); kepala(k,340,800,1.35); kertas(k,840,960,.66,['','','',''],.05); coret(k,L2(330,846,m),L2(790,950,m)-160*math.sin(m*3.14),L2(1.15,.95,m),1,RED if m<1 else LN); nyala(k,g,340,800,300,'#4FB08A',.7*m); (hatid(k,330,790,.42*spr(t,L.w('stop')-.1,.5),1) if t>L.w('stop')-.1 else 0)
# ---------- part e
@sc('e',0,['BUT THERE','IS A LINE'],(1,),'line')
def _(k,g,t,u,L): c=L.w('crossed')-.3; lantai(k); k.line([(560,1200),(470,1420)] if 0 else [(560,520),(560,1200)],RED,14,e3(u,.2,.4)); x=L2(330,800,cl((t-c)/1.)); org(k,x,1200,1.35,'saf',mood=0 if t<c+.6 else -1,pose='walk' if c<t<c+1 else 'st',ph=t*7); nyala(k,g,860,860,330,RED,.5*cl((t-c)/.8))
@sc('e',1,['9 YEARS OF','"I AM FINE"'],(1,),'nine')
def _(k,g,t,u,L):
    n=L.w('nine')-.2; lo=L.w('loneliness')-.4; lantai(k)
    if t<n: nyala(k,g,540,840,420,'#4FB08A',.65); org(k,430,1200,1.35,'saf',mood=2); secawan(k,760,1190,1.6,t); jamd(k,800,680,130,19,10,spr(u,.2,.5))
    else: [ (k.rr(x-190,640,380,570,24,'#DCE3EE'),k.rr(x-190,640,380,570,24),k.st(LN,8)) for x in (300,790)]; org(k,300,1200,1.15,'saf',mood=-1,face=-1); org(k,790,1200,1.15,'zoy',mood=-1,face=1); (kbub(k,300,560,'I am fine.',spr(t,n+.2,.4),54,0),kbub(k,790,560,'I am fine.',spr(t,lo,.4),54,0)); nyala(k,g,540,900,480,'#5E6B80',.45)
@sc('e',2)
def _(k,g,t,u,L):
    q=L.w('wrong')-.7; lantai(k); tingkap(k,860,600,.85,1); org(k,330,1200,1.3,'zoy',mood=-1,la=(-30,90),ra=(24,-6) if t>q else (50,90)); pen(k,[(480,1010),(1000,1010),(1000,1040),(480,1040),(480,1010)],1,s=932,sm=0,fill='#C98F55'); [pen(k,[(x,1040),(x,1200)],1,s=933) for x in (520,960)]; [(k.ell(x,1002,70,16,LN),k.ell(x,1000,63,12,FW),k.ell(x,998,38,8,'#E8A23C')) for x in (620,850)]; kbub(k,470,450,'What did I do wrong?',spr(t,q,.45),72,-1,GO,mw=560)
@sc('e',3,['3 SIGNS'],(0,),'three')
def _(k,g,t,u,L): lantai(k); org(k,200,1200,1.2,'saf',mood=-1,face=1); org(k,900,1200,1.15,'zoy',mood=-1,face=-1); bata(k,550,1200,min(12,1+u*4.2)); nyala(k,g,550,900,330,'#5E6B80',.5)
@sc('e',4,['THE MINUTES','KEEP GROWING'],(1,),'growing')
def _(k,g,t,u,L):
    lantai(k); nombor(k,1,u,120,560); q=L.w('growing')-.7
    for i,(n,h) in enumerate(((10,150),(20,270),(40,430),(60,590))): v=e3(t,q+i*.28,.5); (k.rr(260+i*200,1196-h*v,150,h*v,10,mix('#F6C65B',RED,i/3)),k.rr(260+i*200,1196-h*v,150,h*v,10),k.st(LN,8),txt(k,335+i*200,1196-h*v-44,f'{n} min',46,LN,'D9')) if v>.02 else 0
@sc('e',5,['"I AM FINE!"','TOO FAST'],(1,),'fast')
def _(k,g,t,u,L): q=L.w('fine')-.5; lantai(k); nombor(k,2,u,60,560); org(k,300,1200,1.25,'zoy',mood=0,ra=(60,20)); org(k,830,1200,1.25,'saf',mood=0 if t<q else 1,face=-1,lean=-6*(t>q)); kbub(k,350,470,'How are...',spr(u,.4,.4),58,-1); kbub(k,770,500 if LB else 520,'I am fine!',spr(t,q,.25),72,1,RED)
@sc('e',6,['THEY SEE IT.','NOBODY EXPLAINS.'],(1,),'reason')
def _(k,g,t,u,L): lantai(k); nombor(k,3,u,585,455); org(k,300,1200,1.3,'saf',mood=-1); awan(k,300,520,1.1*spr(u,.3,.5),'#5E6B80'); [k.line([(210+i*40,600+((t*300+i*47)%90)),(206+i*40,620+((t*300+i*47)%90))],BLU,6) for i in range(5)]; org(k,730,1200,1.2,'zoy',mood=-1,face=-1,look=-6); org(k,930,1200,1.05,'kid',mood=-1,face=-1,look=-6); q=L.w('reason')-.5; [txt(k,x,y+10*math.sin(t*3+x),'?',120,RED,'D9',a=cl((t-q)/.3)) for x,y in ((720,620),(930,780))]
@sc('e',7,['PLEASE TALK','TO SOMEONE'],(1,),'talk')
def _(k,g,t,u,L):
    q=L.w('talk')-.4; d=L.w('doctor')-.4; lantai(k); org(k,440 if t>q else 540,1200,1.3,'saf',mood=-1 if t<q+1 else 0); (awan(k,540,520,1.3,'#5E6B80') if t<q else 0)
    if t>q: org(k,150,1200,1.2*spr(t,q,.45),'bro',mood=1,ra=(110,20)); nyala(k,g,540,860,460,'#4FB08A',.65); hatid(k,300,590,.36*spr(t,q+.4,.5))
    if t>d: org(k,860,1200,1.25*spr(t,d,.45),'doc',mood=1,face=-1,la=(-80,20))
# ---------- part f
@sc('f',0,['4 SMALL','THINGS'],(0,),'four')
def _(k,g,t,u,L): q=L.w('four')-.3; lantai(k); nyala(k,g,540,840,430,GO,.6); org(k,540,1200,1.25,'saf',mood=1); [ (lambda x,y,s:(k.circ(x,y,88*s,LN),k.circ(x,y,80*s,GO),txt(k,x,y+3,str(i+1),max(6,int(108*s)),LN,'D9')) if s>.05 else 0)(540+390*math.cos(a),900+390*math.sin(a),spr(t,q+i*.14,.45)) for i,a in enumerate((-2.8,-1.98,-1.16,-.34))]
@sc('f',1,['1  NAME','YOUR QUIET'],(1,),'name')
def _(k,g,t,u,L): q=L.w('need')-.4; y=L.w('yours')-.7; lantai(k); org(k,270,1200,1.3,'saf',mood=0 if t<y else 1,ra=(80,-10)); org(k,850,1200,1.25,'zoy',mood=0 if t<q+.6 else 1,face=-1); kbub(k,460,500,'I need 10 minutes.' if t<y else 'Then I am yours.',spr(t,q if t<y else y,.45),68,-1,GO,mw=600) if t>q else 0
@sc('f',2,['2  LEAVE ONE','THING IN THE CAR'],(1,),'leave')
def _(k,g,t,u,L): w_=L.w('write')-.3; c=L.w('close')-.1; v=e3(t,c-.8,.7); laci(k,540,900,1.05,1-e3(t,c+.1,.4),14); kertas(k,540,L2(520,900,v),.50*(1-.4*v),['','',''],.1*v) if t<c+.05 else 0; (pen(k,[(400+i*17,470+10*math.sin(i*1.9)) for i in range(17)],cl((t-w_)/.9),w=7,s=934),pena(k,400+272*cl((t-w_)/.9),474,.7)) if w_<t<c-.85 else 0; nyala(k,g,540,880,470,GO,.6)
@sc('f',3,['3  BRING ONE','TRUE SENTENCE'],(1,),'true')
def _(k,g,t,u,L): q=L.w('today')-.3; lantai(k); pintu(k,250,1200,1.45,.9,'#33477A',1,None); org(k,L2(250,420,e3(u,.2,1.2)),1200,1.3,'saf',mood=-1,pose='walk' if .2<u<1. else 'st',ph=t*7); org(k,860,1200,1.25,'zoy',mood=0 if t<q+.8 else 1,face=-1,la=(-70,30) if t>q+.8 else (-40,110)); kbub(k,560,510,'Today was hard.',spr(t,q,.45),76,-1,GO,mw=640); nyala(k,g,640,860,400,GO,.5*cl((t-q)/.5))
@sc('f',4,['KNOCK WITH','A CUP OF TEA'],(1,),'tea',1)
def _(k,g,t,u,L):
    q=L.w('tea')-.7; senja(k,t,1); mobil(k,330,1240,1.40,t,[('saf',74,-1 if t<q+.6 else 1,6)],0,.0 if t<q else .8); org(k,880,1240,1.4,'zoy',mood=0 if t<q else 1,face=-1,la=(-106,0),slip=1); secawan(k,880-1.4*136,1240-1.4*372,.95*spr(t,q,.45),t) if t>q else (ketuk(k,690,890,t,1),txt(k,700,700,'?',150,WARM,'D9'))
@sc('f',5)
def _(k,g,t,u,L):
    a=L.w('wrong')-.6; b=L.w('talk')-.6; lantai(k); org(k,540,1200,1.1,'zoy',mood=0 if t<b else 1,la=(-60,40),ra=(60,40)); s=spr(t,a,.45); kbub(k,540,420,'What is wrong with you?',s,70,0,RED,mw=900); silangb(k,540,420,120,cl((t-a-.9)/.4),LN,16); kbub(k,540,610,'Do you want to talk, or quiet?',spr(t,b,.45),66,0,GRN,'#FFFFFF',mw=700); nyala(k,g,540,900,400,'#4FB08A',.6*cl((t-b)/.4))
@sc('f',6,['4  20 MINUTES','TOGETHER'],(1,),'twenty')
def _(k,g,t,u,L):
    b=L.w('bills')-.3; m=L.w('mistakes')-.3; lantai(k); nyala(k,g,540,860,460,'#E9855A',.6); k.rr(150,1010,780,120,40,'#5B7FB8'); k.rr(150,1010,780,120,40); k.st(LN,8); org(k,370,1200,1.3,'saf',pose='ch',mood=1,ra=(70,40),look=6); org(k,710,1200,1.25,'zoy',pose='ch',mood=1,face=-1,la=(-60,40),look=-6); k.rr(130,980,60,220,24,'#5B7FB8'); k.rr(130,980,60,220,24); k.st(LN,8); k.rr(890,980,60,220,24,'#5B7FB8'); k.rr(890,980,60,220,24); k.st(LN,8); mm=20*cl((t-L.w('twenty'))/1.6); jamd(k,540,560,104,20,mm+.01,spr(t,L.w('twenty')-.3,.5)); k.c.new_path(); k.c.move_to(540,560); k.c.arc(540,560,84,-1.571,-1.571+.10472*mm); k.c.close_path(); k.f('#4FA8C9',.45)
    for q,x,f in ((b,60,0),(m,1020,1)):
        s=spr(t,q,.4)
        if s>0: k.lay(x,820,s); k.rr(-70,-90,140,180,8,FW); k.rr(-70,-90,140,180,8); k.st(LN,6); txt(k,0,0,'$' if not f else '!',110,'#8A97AE','D9'); k.end(); silangb(k,x,820,80,cl((t-q-.2)/.3),RED,14)
# ---------- part g
@sc('g',0,nt=1)
def _(k,g,t,u,L): dalam(k,t,[lambda:duduk(k,'saf',-1,6),lambda:duduk(k,'zoy',-3,-4)],.4)
@sc('g',1,nt=1)
def _(k,g,t,u,L):
    p=L.w('paper')-.4; e=L.w('pen')-.3; w_=L.w('wrote')-.3; dalam(k,t,[lambda:duduk(k,'saf',0,10),lambda:duduk(k,'zoy',0,-2,(-30,64),(10+10*math.sin(t*9)*(t>w_),58))],.55); s=spr(t,p,.45); kertas(k,770,970,.44*s,['','',''],-.03); pena(k,800+14*math.sin(t*9)*(t>w_),956,.62*spr(t,e,.4),.5) if t>e else 0
@sc('g',2,nt=1)
def _(k,g,t,u,L):
    q=L.w('read')-.7
    if t<q: v=e3(t,L.w('put')-.1,.8); dalam(k,t,wheel=0,mir=0,dome=.4); laci(k,540,900,1.12,1,38); kertas(k,540,L2(380,850,v),.42*(1-.3*v),['','',''],.25*v)
    else: dalam(k,t,[lambda:duduk(k,'saf',0,0,(-20,58),(20,58)),lambda:duduk(k,'zoy',-1,-10)],.55,wheel=0); kertas(k,300,950,.44,['','',''],.03)
@sc('g',3,nt=1)
def _(k,g,t,u,L):
    a=L.w('kitchen')-1.; f=L.w('fine')-.5; dalam(k,t,wheel=0,mir=0,dome=.5); kertas(k,540,790,1.18*spr(u,0,.45),['I hide in','the kitchen.','I also say','that I am fine.'],-.02+.01*math.sin(t*1.4),80,col='#8A2A4A',red=(3,) if t>f else ())
@sc('g',4,nt=1)
def _(k,g,t,u,L):
    q=L.w('laugh')-.6; m=cl((t-q)/.4); b=lambda p:-8*abs(math.sin(t*9+p))*m; dalam(k,t,[lambda:duduk(k,'saf',-1 if t<L.w('looked')+.6 else 1 if m<.5 else 2,8,(-46,90),(60,60),tilt=.06*math.sin(t*9)*m,dy=b(0)),lambda:duduk(k,'zoy',-1 if t<L.w('looked')+.6 else 1 if m<.5 else 2,-8,(-60,60),(46,90),tilt=-.06*math.sin(t*9+1)*m,dy=b(1))],.45+.4*m,mir=0); [txt(k,x,y-20*((t*1.4+i*.3)%1),'ha!',80,FW,'D9',a=m*(1-((t*1.4+i*.3)%1))) for i,(x,y) in enumerate(((90,470),(990,470),(545,420)))]
@sc('g',5,nt=1)
def _(k,g,t,u,L):
    d=L.w('daughter')-.4; q=L.w('knock')-.1; senja(k,t,1); mobil(k,300,1240,1.42,t,[('zoy',60,0 if t>d else 1,6),('saf',138,0 if t>d else 1,6)],0,.9); x=L2(1240,850,e3(t,d-.2,.7)) if t>d-.2 else 1400; org(k,x,1240,1.35,'kid',mood=1,face=-1,la=(-80,-20),ra=(50,40)); (kertas(k,x+74,1010,.24,['','',''],.1) if t>d+.4 else 0); ketuk(k,640,880,t,q<t<d+.6)
@sc('g',6,nt=1)
def _(k,g,t,u,L):
    q=L.w('can')-.2; dalam(k,t,wheel=0,mir=0,dome=.75)
    def dc(k,h): mobil(k,60,h/2-24,.52,t,[],0,.6); hatid(k,262,h/2-86,.24)
    kertas(k,540,800,1.18*spr(u,.05,.45),['','','',''],.02*math.sin(t*1.4),92,deco=dc); s=spr(t,q,.45)
    if s>0: k.lay(560,690,s,-.025); [txt(k,x_,y_,w_,132,c,'D9') for x_,y_,w_,c in ((0,-70,'Can I',RED),(0,72,'come too?',BLU))]; k.end()
@sc('g',7,nt=1)
def _(k,g,t,u,L): e=L.w('engine')+.3; x=L2(-1250,210,e3(u,0,1.8)); senja(k,t); rumah(k,890,1200,.92,t,who=0,op=.6,door=.9); mobil(k,x,1236,.92,t,[('saf',74,0,4)],1-e3(t,e,.15),0,x/60); jamd(k,170,560,128,19,10,spr(u,.2,.45))
@sc('g',8,['NOW THERE','ARE 3'],(1,),'three',1)
def _(k,g,t,u,L):
    l=L.w('light')-.1; h=L.w('three')-.2; senja(k,t,1); m=e3(t,l,.5); basuh(k,540,980,620,WARM,1.1*m,6); mobil(k,540,1240,1.55,t,[('zoy',60,2 if t>h+.5 else 1,6),('saf',138,2 if t>h+.5 else 1,-4)]+([('kid',-92,2,4)] if t>h else []),0,m); hatid(k,540,620,.42*spr(t,h+.4,.5)*(1+.05*math.sin(t*6)))
@sc('g',9,['WHAT DID YOU','NEVER SAY?'],(1,),'never')
def _(k,g,t,u,L): nyala(k,g,540,800,470,GO,.7); kertas(k,540,820,1.1*spr(u,0,.5),['','','',''],.02*math.sin(t*1.5)); k.lay(560,820,1+.05*math.sin(t*4)); txt(k,0,0,'?',330,RED,'D9'); k.end(); pena(k,820,1080,1.4,.6+.05*math.sin(t*3))
@sc('g',10)
def _(k,g,t,u,L):
    nyala(k,g,540,840,470,'#E9855A',.6)
    def f(kk): txt(kk,0,-196,'Comments',42,LN,'D9'); [ (kk.rr(-104,-150+i*88,208,72,8,('#FFFDF3','#FFF1CF','#EAF3FF','#FFE9E4')[i]),kk.rr(-104,-150+i*88,208,72,8),kk.st(LN,4),[kk.line([(-84,-128+i*88+q*24),(-84+(150-50*q)*cl((u-.4-i*.35)/.5),-128+i*88+q*24)],LN,6) for q in range(2)]) for i in range(4) if u>.2+i*.35]
    telefon(k,540,840,1.65,1,.015*math.sin(t*2),f); q=L.w('someone')-.2; [ (kertas(k,x,y+12*math.sin(t*2+x),.34*spr(t,q+i*.15,.5),['','',''],r)) for i,(x,y,r) in enumerate(((90,640,-.12),(990,640,.12),(80,1010,.1),(1000,1010,-.1)))]
# ---------- covers
def _cl(k,g): senja(k,1.,1); basuh(k,560,960,560,WARM,.7,3); mobil(k,640 if LB else 540,1250,1.50 if LB else 1.42,1.,[('saf',74,-1,0)],0,.55)
def _c1(k,g): _cl(k,g)
def _c2(k,g): dalam(k,1.,wheel=0,mir=0,dome=.4); laci(k,540,930,1.15,1,40)
def _c3(k,g): basuh(k,540,900,460,'#4FA8C9',.7,3); kepala(k,540,900,1.8); mobil(k,510,990,.66,1.,[('saf',74,0,2)],0,.9)
def _c4(k,g): basuh(k,540,900,460,'#5E6B80',.6,3); org(k,190,1230,1.3,'saf',mood=-1); org(k,900,1230,1.25,'zoy',mood=-1,face=-1); bata(k,550,1230,12)
class _L: 
    w=staticmethod(lambda *a:0.)
def _c5(k,g): senja(k,1.,1); SC['f',4](k,g,1.,1.,_L)
KU.update(p7long=_cl,p7c1=_c1,p7c2=_c2,p7c3=_c3,p7c4=_c4,p7c5=_c5)
CNT={'p7long','p7c1','p7c2','p7c5'}
SFX={('a',0):[('ding','seven',0,())],('a',1):[('drop','engine',0,()),('click','lights',0,())],('a',2):[('click','five',0,()),('click','ten',0,()),('click','fifteen',0,())],('a',4):[('click','glove',0,()),('swell','two',0,(1.6,98))],('a',5):[('imp','cry',0,(.5,))],('b',5):[('pop','talking',0,()),('pop','hiding',0,()),('pop','tired',0,())],('b',6):[('err','worst',0,())],('c',0):[('err','phone',0,())],('c',2):[('drop','fall',0,())],('c',3):[('click','knocked',0,()),('pop','jumped',0,())],('c',5):[('click','opened',0,())],('c',10):[('imp','lied',0,(.8,))],('d',2):[('shim','door',0,())],('d',6):[('shim','filter',0,())],('d',7):[('shim','nine',0,())],('d',8):[('shim','stop',0,())],('e',1):[('imp','nine',0,(.7,))],('e',4):[('ding','growing',0,())],('e',5):[('pop','fine',0,())],('f',4):[('ding','tea',0,())],('f',5):[('err','wrong',0,()),('ding','talk',0,())],('g',2):[('click','put',0,())],('g',3):[('imp','fine',0,(.5,))],('g',4):[('shim','laugh',0,())],('g',5):[('click','knock',0,()),('ding','daughter',0,())],('g',6):[('shim','can',0,())],('g',7):[('drop','engine',0,())],('g',8):[('shim','light',0,()),('swell','three',0,(2.,98))]}
OZS={i:.82 for i in [('b',3),('b',4),('e',2),('e',5),('f',1),('f',3),('f',5)]}

if not LB:
    def _kecil(f,z):
        def h(k,g,t,u,L): k.c.save(); k.c.translate(540,1200); k.c.scale(z,z); k.c.translate(-540,-1200); f(k,g,t,u,L); k.c.restore()
        return h
    for i,z in {('a',0):.78,('a',3):.80,('b',0):.86,('b',7):.78,('c',3):.84,('f',4):.82,('g',5):.82,('g',7):.78,('a',1):.86,('g',8):.88}.items(): SC[i]=_kecil(SC[i],z)
