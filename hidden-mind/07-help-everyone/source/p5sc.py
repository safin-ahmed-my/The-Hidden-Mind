# video-05 scenes, one per spoken line. stage: x 0..1080, ground y=1200
from p5kit import *
SC={}; PH={}
def sc(p,j,ph=None,hi=(),at=None):
    def d(f): SC[p,j]=f; (PH.__setitem__((p,j),(ph,hi,at)) if ph else 0); return f
    return d
def talk(L,t): return 1 if (t*7)%2<1 else 0
def sakit(k,x,y,u): [k.line([(x+34*math.cos(a),y+34*math.sin(a)),(x+(58+8*math.sin(h6.TT[0]*9))*math.cos(a),y+(58+8*math.sin(h6.TT[0]*9))*math.sin(a))],'#FF5A5A',6,cl(u*3)) for a in (-2.6,-1.9,-1.2,-.5)]
def ayesit(k,x=560,s=1.25,**z): z={**dict(pose='sit',cast=1,mood=-1,la=(-30,120)),**z}; org(k,x,1200,s,'aye',**z)
# ---- part a
@sc('a',0)
def _(k,g,t,u,L): nyala(k,g,540,700,560,'#6FA0FF',.45); [k.circ((i*197)%1500-200,420+(i*83)%420,3+i%3,WH,.5+.4*math.sin(t*2+i)) for i in range(26)]; k.circ(820,470,74,'#FFF1C4'); k.circ(850,452,66,BGC[0]); txt(k,540,800,'2:14' if (t%1)<.62 else '2 14',330,WH,'D9',c2='#8FB4FF'); txt(k,540,1010,'AM',90,GO,'D8',a=e3(u,.3,.4))
@sc('a',1)
def _(k,g,t,u,L): dapur(k); nyala(k,g,250,620,360,'#8FB4FF',.35); ayesit(k,face=1,mood=-3 if u>2 else -1); q=L.w('broken')-.15; sakit(k,560,1200-1.25*150,t-q) if t>q else 0
def hpl(k,x,y,t,lit): 
    k.lay(x,y,1,.12+(.05*math.sin(t*40) if lit else 0)); k.rr(-70,-14,140,26,8,'#10131C'); k.rr(-70,-14,140,26,8); k.st(WH,5); (k.rr(-62,-20,124,10,4,'#BFE0FF') if lit else 0); k.end()
@sc('a',2)
def _(k,g,t,u,L):
    dapur(k); q=L.w('phone')-.1; lit=t>q; ayesit(k,470,face=1,mood=-1,look=12 if lit else 0); hpl(k,860,1184,t,lit); nyala(k,g,860,1100,300,'#8FC8FF',.6*cl((t-q)/.3)); b=L.w('can')-.1; kbub(k,810,640,'Can you help me move house today?',spr(t,b,.45),56,1,mw=440) if t>b else 0
@sc('a',3)
def _(k,g,t,u,L):
    q=L.w('of',0)-.1; nyala(k,g,540,800,480,'#8FC8FF',.4)
    def f(kk): kk.rr(-112,-190,190,112,22,'#DDE4F0'); txt(kk,-96,-160,'Can you help',26,INK[0],'D6','lm'); txt(kk,-96,-128,'me move house',26,INK[0],'D6','lm'); txt(kk,-96,-96,'today?',26,INK[0],'D6','lm'); (kk.rr(-60,-40,172,64,22,'#2E7BFF'),txt(kk,26,-7,'Of course.'[:int((t-q)*16)],30,WH,'D7')) if t>q else 0; kk.rr(-112,170,224,50,25,'#E2E8F2')
    telefon(k,640,830,1.55,fn=f); k.lay(280,900,1.5); k.line([(-90,60),(40,10)],'#CFE3FF',64); k.line([(-90,60),(40,10)],WH,50); [k.line([(-60+i*30,24-i*12),(-52+i*30,72-i*12)],'#9DB4D0',5) for i in range(3)]; [pen(k,[(40+i*2,-6+i*10),(74+i*3,-14+i*12),(92-i*4,-8+i*13)],1,w=9,s=500+i) for i in range(4)]; k.end(); sakit(k,300,830,u)
@sc('a',4,['SHE TOLD','NO ONE'],(1,),'did')
def _(k,g,t,u,L):
    dapur(k); ayesit(k,520,1.15,mood=-1,look=-6); b=spr(u,.05,.45); k.lay(760,680,b); pen(k,[(-190,-80),(190,-80),(190,80),(-190,80),(-190,-80)],1,s=505,sm=0,w=5,a=.7); txt(k,0,2,'My wrist is broken',44,WH,'D6',a=.85); k.end(); q=L.w('mention'); pen(k,[(570,720),(640,640),(700,725),(770,640),(840,725),(900,645),(955,715)],e3(t,q,.7),w=11,col='#FF5A5A',s=506)
@sc('a',5,['EVERYBODY','CALLS YOU'],(1,),'everybody')
def _(k,g,t,u,L):
    q=L.w('but')-.1; org(k,540,1200,1.2,'aye',la=(-40,110),ra=(60,20),mood=0 if t<q else -1); nyala(k,g,540,850,420,GO,.25); P=[(120,560),(300,450),(540,410),(780,450),(960,560),(90,840),(990,840)]
    for i,(x,y) in enumerate(P):
        s=spr(u,.3+i*.16,.4); telefon(k,x,y,.34*s,fn=lambda kk: txt(kk,0,0,'HELP?',74,INK[0],'D9')); dx,dy=540-x,820-y; d=math.hypot(dx,dy); a=(x+dx/d*105,y+dy/d*105); b=(540-dx/d*170,820-dy/d*150); panah(k,a,b,e3(u,.6+i*.16,.4),al=1 if t<q else .35)
    if t>q: v=(t-q); panah(k,(620,870),(840,1080),e3(t,q+.1,.5),'#9AA7BC',8,al=1-cl((v-.9)/.8)); txt(k,900,1110,'...',90,GY,'D8',a=1-cl((v-.9)/.8))
@sc('a',6,['WHAT SHE','FINDS...'],(1,),'what')
def _(k,g,t,u,L):
    q=L.w('notebook')-.4; lantai(k); pen(k,[(230,1000),(850,1000),(850,1030),(230,1030),(230,1000)],1,s=510,sm=0,fill=BGC[0]); [pen(k,[(x,1030),(x,1200)],1,s=511+i) for i,x in enumerate((280,800))]; m=e3(t,q,.8); nyala(k,g,540,840,460,GO,.2+.45*m); rays(k,540,820,250,380,m,20,t=t,a=.6); buku(k,540,830,.85+.1*m,0,-.06+.02*math.sin(t*2))
# ---- part b
@sc('b',0,['8:00 AM'],(0,),'eight')
def _(k,g,t,u,L): lantai(k); x=200+u*120; [kotakb(k,880,1200-i*122,1.0) for i in range(3)]; org(k,x,1200,1.2,'aye',la=(70,60),pose='walk',ph=t*8,cast=1,mood=-1); kotakb(k,x+70,940,.95,-.05); jamd(k,900,560,90,8,0,spr(u,.2,.5))
@sc('b',1)
def _(k,g,t,u,L): lantai(k); org(k,330,1200,1.2,'aye',cast=1,mood=1); org(k,800,1200,1.2,'fr',la=(-60,40),ra=(50,110),face=-1,mood=-1); kotakb(k,1030,1200,1.1); b=L.w('nothing')-.35; kbub(k,400,450,"It's nothing. Just a small sprain.",spr(t,b,.45),56,-1,mw=460)
@sc('b',2,['12:00 PM'],(0,),'noon')
def _(k,g,t,u,L):
    lantai(k); b=L.w('money')-.2; org(k,270,1200,1.2,'aye',la=(-30,-30),cast=1,mood=0); org(k,830,1200,1.2,'bro',la=(-70,20),ra=(30,-40),face=-1,mood=0 if t<L.w('sent') else 1); kbub(k,790,455,'I need money until Friday',spr(t,b,.45),50,1,mw=360); q=L.w('sent')-.2
    if t>q: [duitk(k,360+380*cl(e3(t,q+i*.12,.8)),930-150*math.sin(cl(e3(t,q+i*.12,.8))*math.pi)+i*14,1,.2*math.sin(t*5+i)) for i in range(4)]
@sc('b',3,['4:00 PM'],(0,),'four')
def _(k,g,t,u,L): lantai(k); org(k,540,1200,1.2,'aye',cast=1,mood=-1,look=8*math.sin(t*4),la=(-70,-60)); [org(k,540+R_*math.cos(t*1.7+q),1200+20*math.sin(t*1.7+q),.8,'kid',pose='walk',ph=t*12+q,face=1 if math.sin(t*1.7+q)<0 else -1,mood=2,la=(-70,-40),ra=(70,-40)) for R_,q in ((370,0.),(360,3.1))]; [pen(k,[(300+i*160,700),(320+i*160,660),(340+i*160,700)],1,s=515+i,w=5,col=GO,a=.6+.4*math.sin(t*6+i)) for i in range(4)]
@sc('b',4,['ALL GOOD','HERE'],(1,),'all')
def _(k,g,t,u,L):
    q=L.w('everything')-.6; r=L.w('all')-.1; nyala(k,g,640,800,460,'#8FC8FF',.4)
    def f(kk): kk.rr(-130,-244,260,70,28,'#1D6A6E'); kk.rr(-130,-210,260,36,2,'#1D6A6E'); txt(kk,0,-206,'Safin',34,WH,'D8'); (kk.rr(-112,-140,190,92,22,'#DDE4F0'),txt(kk,-96,-112,'Is everything',27,INK[0],'D6','lm'),txt(kk,-96,-78,'okay?',27,INK[0],'D6','lm')) if t>q else 0; (kk.rr(-78,-20,190,66,22,'#2E7BFF'),txt(kk,17,14,'All good here',27,WH,'D7')) if t>r else 0; (txt(kk,60,74,'9 km away' if 0 else 'seen',22,'#8A97AE','D6') if t>r+.7 else 0)
    telefon(k,720,810,1.5,fn=f); org(k,270,1200,1.25,'aye',cast=1,mood=-1,la=(60,30),look=8)
@sc('b',5,['9:00 PM'],(0,),'nine')
def _(k,g,t,u,L):
    q=L.w('sat')-.3
    if t<q: lantai(k); pintu(k,760,1200,1.35,e3(u,.8,.8)*.9,'#6F86B8',1,g); x=1000-260*cl(u/ max(.5,q-L.t0)); org(k,max(330,760-150*cl((u-1.2)/1.5)),1200,1.2,'aye',cast=1,mood=-1,face=-1,pose='walk',ph=t*6); jamd(k,250,560,90,9,0,spr(u,.2,.5))
    else: dapur(k); v=e3(t,q,.5); ayesit(k,540,1.25,mood=-3)
@sc('b',6)
def _(k,g,t,u,L): dapur(k); ayesit(k,540,1.35,mood=-2,la=(-10,90)); q=L.w('angry')-.3; nyala(k,g,540,780,420,'#FF4A3D',.55*cl((t-q)/.4)); pen(k,[(470+18*i+30*math.sin(i*2.4),610-20*math.cos(i*1.9)-i*3) for i in range(10)],e3(t,q,.6),w=9,col='#FF5A5A',s=520,j=4)
@sc('b',7,['NOT ONE','PERSON ASKED'],(1,),'not')
def _(k,g,t,u,L):
    org(k,540,1200,1.15,'aye',cast=1,mood=-1 if t<L.w('not') else -3); q=L.w('not')-.1
    for i,(x,kd) in enumerate(((60,'fr'),(230,'bro'),(850,'fr2'),(1020,'mom'))): s=spr(u,.1+i*.12,.45); org(k,x,1200,.82*s,kd,mood=1,face=1 if x<540 else -1); y=640+30*(i%2); panah(k,(540+(-60 if x<540 else 60),760),(x,820),e3(u,.5+i*.2,.6),GO,8,-160,al=1 if t<q else .3); hatid(k,x,760,.28*spr(u,.9+i*.2,.4),1,GO,'#C08A2A')
    if t>q: kbub(k,540,540,'And my hand?',spr(t,q+.1,.45),62,0,'#FF7A6B',WH)
@sc('b',8,['HALF OF','THE TRUTH'],(1,),'half')
def _(k,g,t,u,L):
    q=L.w('half')-.2; m=e3(t,q,.7); k.circ(540,800,250,'#0A0F1E'); c=k.c; c.new_path(); c.arc(540,800,238,-1.5708-math.pi*(1-.0),1.5708-0*m) if 0 else c.arc(540,800,238,1.5708,4.7124+3.1416*(1-m)); c.close_path(); k.f(GO,.9); ring_(k,540,800,250,s=525,w=9); nyala(k,g,480,800,420,GO,.4); (txt(k,430,800,'TRUE',84,INK[0],'D9'),txt(k,660,800,'?',190,WH,'D9',a=m)) if m>.3 else txt(k,540,800,'TRUE',130,INK[0],'D9')
# ---- part c
@sc('c',0,['25 YEARS','AGO'],(0,),'twenty')
def _(k,g,t,u,L): jamd(k,540,800,270,9-u*7,(-u*420)%60,spr(u,0,.5)); nyala(k,g,540,800,520,GO,.4); [pen(k,[(540+(330+20*i)*math.cos(-t*1.4+i*1.6+z*.12),800+(330+20*i)*math.sin(-t*1.4+i*1.6+z*.12)) for z in range(8)],1,w=5,col=GO,a=.6,s=530+i) for i in range(4)]
def rumah(k): lantai(k); pen(k,[(60,1200),(60,520),(1020,520),(1020,1200)],1,s=535,sm=0,a=.35,w=5); tingkap(k,540,680,.7,0); 0
@sc('c',1)
def _(k,g,t,u,L):
    rumah(k); org(k,760,1200,1.25,'mom',la=(10,96),ra=(-16,96),pose='ch',face=-1,mood=2 if t>L.w('tired')-.2 else -1); pen(k,[(700,1060),(840,1060),(840,1200)],1,s=537,sm=0); pen(k,[(840,1060),(850,860)],1,s=538); bayi(k,752,962+4*math.sin(t*2),.9); s=spr(u,.1,.5); org(k,300,1200,1.15*s,'kid',mood=0,look=8); txt(k,300,700,'9',120,GO,'D9',a=cl((u-.3)/.3)); [txt(k,860+i*34,700-i*42-10*math.sin(t*2+i),'z',50+i*12,WH,'D7',a=.7) for i in range(3)] if t>L.w('tired') else 0
@sc('c',2)
def _(k,g,t,u,L):
    lantai(k); pintu(k,430,1200,1.5,1.,'#6B451A',1,None); nyala(k,g,430,860,520,GO,.4); org(k,470,1200,1.25,'kid',la=(20,70),ra=(-10,70),mood=0,look=8); k.lay(470,1020,1); k.rr(-52,-36,104,76,6,'#3F7ACB'); k.rr(-52,-36,104,76,6); k.st(WH,5); k.line([(0,-36),(0,40)],WH,4); k.end(); b=L.w('mama')-.1; kbub(k,760,680,'Mama, can you help me?',spr(t,b,.45),58,-1,mw=360)
@sc('c',3,['MY STRONG','GIRL'],(1,),'strong')
def _(k,g,t,u,L):
    rumah(k); q=L.w('closes')-.2; n=L.w('not',1)-.1 if t<9e9 else 0; n=max(q+.6,L.w('now')-.35); s=L.w('you')-.1; org(k,800,1200,1.45,'mom',la=(20,96),ra=(-10,96),pose='ch',face=-1,mood=-1 if t<q else 2); pen(k,[(730,1030),(890,1030),(890,1200)],1,s=537,sm=0); bayi(k,790,930,1.0); org(k,250,1200,1.15,'kid',mood=0 if t<n else -1,look=8,la=(10,80),ra=(10,80))
    kbub(k,540,500,'Not now.',spr(t,n,.4),66,1) if n<t<s else kbub(k,520,480,'You are my strong girl.',spr(t,s,.4),62,1,GO,mw=420) if t>s else 0
@sc('c',4)
def _(k,g,t,u,L):
    lantai(k); nyala(k,g,640,760,420,GO,.45); pen(k,[(340,1010),(860,1010),(860,1040),(340,1040),(340,1010)],1,s=540,sm=0,fill='#4A3018'); [pen(k,[(x,1040),(x,1200)],1,s=541+i) for i,x in enumerate((380,820))]; org(k,520,1200,1.2,'kid',pose='st',la=(30,50),ra=(60,50),mood=-1,look=6); pen(k,[(340,1010),(860,1010),(860,1040),(340,1040),(340,1010)],1,s=540,sm=0,fill='#4A3018'); k.lay(620,988,1); k.rr(-70,-14,140,20,4,'#F7EED8'); k.end(); pen(k,[(770,1010),(770,860),(720,800)],1,s=543); pen(k,[(690,760),(660,840),(750,850),(735,775),(690,760)],1,s=544,col=GO,fill='#C08A2A'); tingkap(k,250,640,.9)
@sc('c',5)
def _(k,g,t,u,L):
    rumah(k); q=L.w('folded')-.2; m=L.w('smiled')-.4; x=250+240*cl((u-.2)/2.); org(k,x,1200,1.15,'kid',la=(40,50),ra=(70,40),pose='walk' if u<2.2 else 'st',ph=t*8,mood=1,look=6); cawan(k,x+92,985,.9); 
    for i in range(3): v=spr(t,q+i*.2,.4); k.lay(620,1186-i*30,v); pen(k,[(-70,0),(-70,-24),(70,-24),(70,0),(-70,0)],1,s=545+i,sm=0,fill=('#C9B6F2','#F2C9D6','#BFE3F2')[i],w=5); k.end()
    org(k,850,1200,1.3,'mom',la=(10,96),ra=(-10,96),pose='ch',face=-1,mood=-1 if t<m else 2); pen(k,[(785,1050),(930,1050),(930,1200)],1,s=537,sm=0); nyala(k,g,840,820,380,GO,.55*cl((t-m)/.4)); [pen(k,[(840+R_*math.cos(a)*1.0,720+R_*math.sin(a)) for R_ in (110,150)],cl((t-m)/.4),w=6,col=GO,s=548) for a in (-2.6,-2.1,-1.57,-1.,-.5)] if t>m else 0
def kadr(k,x,y,s,no,col,fn=None):
    if s<=0: return
    k.lay(x,y,s); k.rr(-210,-300,420,600,40,'#120C08',.9); k.rr(-210,-300,420,600,40); k.st(col,7); k.circ(0,-300,52,col); txt(k,0,-298,no,64,INK[0],'D9'); (fn() if fn else 0); k.end()
@sc('c',6,['2 RULES'],(0,),'two')
def _(k,g,t,u,L): q=L.w('two')-.2; kadr(k,290,800,spr(t,q,.5),'1','#FF7A6B',lambda: txt(k,0,0,'?',240,WH,'D9',a=.8)); kadr(k,790,800,spr(t,q+.25,.5),'2',GO,lambda: txt(k,0,0,'?',240,WH,'D9',a=.8))
@sc('c',7,['NEEDING =','PROBLEM'],(1,),'problem')
def _(k,g,t,u,L): lantai(k); nyala(k,g,540,850,440,'#FF5A5A',.35); org(k,540,1200,1.35,'kid',la=(-30,-70),ra=(30,-70),mood=-1); kbub(k,540,560,'Help?',spr(u,.1,.4),76,0); silangb(k,540,560,110,e3(t,L.w('problem')-.2,.5))
@sc('c',8,['HELPING =','LOVE'],(1,),'loved')
def _(k,g,t,u,L): lantai(k); nyala(k,g,540,800,500,GO,.5); org(k,540,1200,1.35,'kid',la=(30,50),ra=(60,40),mood=2); cawan(k,612,960,1.); hatid(k,540,590,.95*spr(u,.15,.45)*(1+.04*math.sin(t*6)))
@sc('c',9,['25 YEARS'],(0,),'twenty')
def _(k,g,t,u,L):
    pen(k,[(-900+i*200,1200-40*math.sin(i*.6)) for i in range(16)],1,s=550,w=6); L_=[(170,.85,'kid',.34),(470,1.05,'aye',.62),(840,1.25,'aye',1.)]
    for i,(x,s,kd,z) in enumerate(L_): v=spr(u,.2+i*.8,.5); y=1200-40*math.sin((x+900)/200*.6); org(k,x,y,s*v,kd,pose='walk',ph=t*5+i,mood=(1,0,-1)[i],la=(-20,-70),ra=(20,-70),lean=10*i); k.lay(x+14*i,y-(430 if kd=='aye' else 330)*s*v-60*z,z*v); pen(k,[(q*1.3,w_*1.3) for q,w_ in STO],1,s=552+i,fill='#4A4F5E'); k.end()
# ---- part d
def otak(k,x,y,z,u=1,col=WH): 
    k.lay(x,y,z); P=[(-40,210),(-60,130),(-170,110),(-215,30),(-200,-70),(-150,-150),(-60,-200),(50,-205),(150,-165),(205,-80),(205,10),(160,80),(130,140),(130,210)]
    pen(k,P,u,s=560,w=8/max(z,.4)*1.,col=col); k.end()
@sc('d',0,['THE','PSYCHOLOGY'],(1,),'psychology')
def _(k,g,t,u,L): nyala(k,g,540,760,520,'#9A74F0',.5); otak(k,540,820,1.7,e3(u,0,1.)); pintu(k,540,900,.72,e3(u,.7,.8)*.8,GO,1,g)
@sc('d',1,['COMPULSIVE','SELF-RELIANCE'],(1,),'compulsive')
def _(k,g,t,u,L):
    q=L.w('compulsive')-.1; s=spr(u,.05,.5); k.lay(540,760,s); k.rr(-330,-250,660,500,14,'#F7EED8'); k.rr(-330,-250,660,500,14); k.st(WH,8); k.rr(-4,-250,8,500,2,'#CDBE9A'); txt(k,-165,-150,'JOHN',62,'#201238','D9'); txt(k,-165,-86,'BOWLBY',62,'#201238','D9'); txt(k,-165,-20,'psychiatrist',38,'#6B5A8A','D6'); [k.line([(-290,50+i*38),(-50,50+i*38)],'#CDBE9A',6) for i in range(5)]; [k.line([(50,-180+i*38),(290-60*(i%3==2),-180+i*38)],'#CDBE9A',6) for i in range(11) if not(3<i<7)]; m=e3(t,q,.8); k.rr(40,-30,260*m,72,8,GO); (txt(k,170,6,'I need no one',38,'#201238','D8') if m>.6 else 0); k.end()
@sc('d',2,['ALWAYS GIVES,','NEVER RECEIVES'],(1,),'never')
def _(k,g,t,u,L):
    lantai(k); q=L.w('never')-.1; org(k,540,1200,1.25,'aye',la=(-100,-10),ra=(100,-10),mood=0); [hatid(k,540+sg*(120+260*((t*.5+i/3)%1)),900-140*math.sin(((t*.5+i/3)%1)*math.pi),.30,1,GO,'#C08A2A',a=1-((t*.5+i/3)%1)**3) for sg in (-1,1) for i in range(3)]; org(k,90,1200,.95,'fr',mood=1,ra=(80,20)); org(k,990,1200,.95,'fr2',mood=1,face=-1,la=(-80,20))
    if t>q: v=(t-q)*1.2; hatid(k,540,420+min(200,v*260),.42,1,CO,'#C2364A',a=cl(3-v*1.5)); pen(k,[(400,700),(470,610),(540,585),(610,610),(680,700)],e3(t,q,.4),w=11,col='#8FC8FF',s=565)
@sc('d',3)
def _(k,g,t,u,L):
    lantai(k); q=L.w('instead')-9 if 0 else L.w('child',0)-.2; a=t>q; m=io(t,q,.8); org(k,300,1200,1.15,'mom',mood=1,la=(20,30),ra=(20,30)) if 0 else 0
    kd_=1; org(k,540,1200,1.3,'kid',la=(-46,-78),ra=(46,-78),mood=-1,lean=3*math.sin(t*6)); y=L2(300,775,m); k.lay(540,y,1,.05*math.sin(t*3)); org(k,0,0,1.0,'mom',pose='sit',mood=2,la=(-40,100),ra=(40,100)); k.end(); [pen(k,[(330-i*22,1120-i*26),(300-i*22,1150-i*26)],1,w=6,s=566+i,col='#FF7A6B') for i in range(2)]; [pen(k,[(750+i*22,1120-i*26),(780+i*22,1150-i*26)],1,w=6,s=568+i,col='#FF7A6B') for i in range(2)]
@sc('d',4,['INDEPENDENT','CAN ASK'],(1,),'ask')
def _(k,g,t,u,L): lantai(k); q=L.w('ask')-.2; pintu(k,760,1200,1.45,e3(t,q,.7)*.95,GO,1,g); org(k,380,1200,1.3,'saf',mood=1,la=(-40,110),ra=(76,-40),look=8); kbub(k,350,450,'I could ask...',spr(t,q,.45),52,-1) if t<L.w('chooses')-.1 else kbub(k,350,450,"...but I'm okay.",spr(t,L.w('chooses')-.1,.45),52,-1)
@sc('d',5,['NO CHOICE'],(0,),'choice')
def _(k,g,t,u,L):
    lantai(k); pintu(k,760,1200,1.45,0); org(k,380,1200,1.3,'aye',mood=-1,look=8,la=(-40,110),ra=(40,110)); s=spr(u,.4,.5); [k.line([(560+0*i,760+i*150),(960,820+i*150)],'#8A93A8',20,s) or k.line([(560,820+i*150),(960,760+i*150)],'#8A93A8',20,s) for i in range(2)]; k.lay(760,890,1.3*s); k.rr(-52,-30,104,88,16,GO); k.c.new_path(); k.c.arc(0,-34,32,3.14,6.29); k.st(GO,13); k.circ(0,8,12,INK[0]); k.end()
@sc('d',6,['ASKING FEELS','DANGEROUS'],(1,),'dangerous')
def _(k,g,t,u,L):
    lantai(k); nyala(k,g,540,840,500,'#FF4A3D',.25+.2*max(0,math.sin(t*9))); org(k,330,1200,1.3,'aye',mood=-1,la=(-20,60),ra=(70,-10+4*math.sin(t*30)),look=6); telefon(k,450+3*math.sin(t*40),770,.36,1,.1); hatid(k,760,620,.7*(1+.12*max(0,math.sin(t*9)))); X=[]
    for i in range(60): p=i/60; v=(p*3-t*1.6)%1; X.append((540+p*520,900+(-110 if .40<v<.46 else 80 if .46<=v<.52 else 0)))
    k.line(X,'#FF7A6B',8)
@sc('d',7,['NOBODY LOOKS AT','YOUR WOUNDS'],(1,),'nobody')
def _(k,g,t,u,L):
    lantai(k); q=L.w('nobody')-.1; org(k,540,1200,1.3,'aye',la=(-104,-6),ra=(104,-6),mood=1 if t<q else -1); [kotakg(k,540+sg*150,850+6*math.sin(t*4),.8,(GO,'#8FC8FF')[sg>0]) for sg in (-1,1)]; org(k,60,1200,1.,'fr',mood=2,ra=(90,10)); org(k,1020,1200,1.,'fr2',mood=2,face=-1,la=(-90,10))
    if t>q: m=e3(t,q,.5); pen(k,[(540,800),(520,840),(556,870),(524,910),(548,950)],m,w=9,col='#FF5A5A',s=570); nyala(k,g,540,870,220,'#FF4A3D',.6*m)
def kotakg(k,x,y,z,col=GO): k.lay(x,y,z); k.rr(-60,-50,120,110,10,mix(col,'#000000',.35)); k.rr(-60,-50,120,110,10); k.st(WH,6); k.rr(-10,-50,20,110,2,col); k.rr(-70,-70,140,34,8,mix(col,'#000000',.15)); k.rr(-70,-70,140,34,8); k.st(WH,6); pen(k,[(0,-70),(-40,-110),(-46,-76),(0,-70),(46,-76),(40,-110),(0,-70)],1,s=575,col=col,w=6); k.end()
@sc('d',8,['A HIDING','PLACE'],(1,),'hiding')
def _(k,g,t,u,L): lantai(k); q=L.w('hiding')-.3; m=io(t,q,.7); nyala(k,g,540,800,520,'#FF6B7E',.35); org(k,L2(540,540,m),1200,1.05,'aye',pose='sit' if m>.4 else 'st',mood=1 if m<.4 else -1,look=8*math.sin(t*2)); hatid(k,540,L2(470,985,m),L2(.8,1.85,m)*(1+.02*math.sin(t*5)),1,a=L2(1,.93,m)); (k.circ(505,950,9,WH),k.circ(565,950,9,WH)) if m>.9 else 0
# ---- part e
def nombor(k,g,n,u,x=150,y=470): s=spr(u,0,.5); nyala(k,g,x,y,200,GO,.4*s); k.circ(x,y,84*s,GO); txt(k,x,y+4,str(n),max(6,int(120*s)),INK[0],'D9') if s>.05 else 0
@sc('e',0,['5 SIGNS'],(0,),'five')
def _(k,g,t,u,L):
    q=L.w('five')-.3; [ (k.circ(540+330*math.cos(-1.57+i*1.2566),800+330*math.sin(-1.57+i*1.2566),76*spr(t,q+i*.12,.45),GO),txt(k,540+330*math.cos(-1.57+i*1.2566),804+330*math.sin(-1.57+i*1.2566),str(i+1),100,INK[0],'D9',a=cl((t-q-i*.12)/.2))) for i in range(5)]; org(k,540,1010,.80,'aye',mood=0); nyala(k,g,540,820,460,'#4FC48A',.35)
@sc('e',1,['"I\'M FINE"'],(0,),"i'm")
def _(k,g,t,u,L): lantai(k); nombor(k,g,1,u); org(k,300,1200,1.25,'aye',mood=2,la=(-60,-10)); org(k,800,1200,1.25,'fr',mood=0,face=-1,la=(-60,40)); kbub(k,830,455,'Are you ok—',spr(u,.5,.4),54,1); b=L.w("i'm")-.1; kbub(k,420,455,"I'm fine!",spr(t,b,.35),86,-1,GO)
@sc('e',2,['YOU GIVE WHAT','YOU WISH FOR'],(1,),'wish')
def _(k,g,t,u,L): lantai(k); nombor(k,g,2,u); org(k,360,1200,1.25,'aye',mood=1,ra=(100,0),la=(-40,110)); org(k,820,1200,1.25,'fr2',mood=2,face=-1,la=(-90,10)); kotakg(k,590,880+5*math.sin(t*4),.95); q=L.w('wish')-.1; v=spr(t,q,.5); [k.circ(420+i*18,690-i*36,8+i*4,WH,.8*v) for i in range(3)]; k.lay(560,500,v); k.ell(0,0,190,110,WH,.14); pen(k,[(190*math.cos(i*.3927)*(1+.05*(i%2)),110*math.sin(i*.3927)*(1+.07*(i%2))) for i in range(17)],1,s=580,w=5); kotakg(k,0,16,.9,'#8FC8FF'); k.end()
@sc('e',3)
def _(k,g,t,u,L):
    b=L.w('check')-.4; q=L.w('then')-.1
    if t<b: nyala(k,g,540,800,460,GO,.45); k.lay(540,900,1.7*spr(u,0,.5)); pen(k,[(-150,80),(-150,-30),(150,-30),(150,80),(-150,80)],1,s=585,sm=0,fill='#7A3B52'); pen(k,[(-150,-10),(-110,20),(-70,-8),(-30,22),(10,-8),(50,20),(90,-8),(150,14)],1,s=586,col='#FFD9E4'); [ (k.line([(x,-30),(x,-90)],WH,12),k.ell(x,-112+3*math.sin(t*12+x),10,20,GO)) for x in (-80,0,80)]; k.end(); txt(k,540,540,'Happy birthday!',80,WH,'D8')
    elif t<q: lantai(k); nyala(k,g,540,860,420,GO,.4); k.lay(540,1200,1.5); pen(k,[(-150,0),(-150,-190),(150,-190),(150,0)],1,s=588,sm=0,fill='#24445A'); pen(k,[(-190,-180),(0,-330),(190,-180),(-190,-180)],1,s=589,sm=0,fill='#7A3B32'); k.rr(-36,-110,72,110,4,GO,.9); k.rr(70,-140,50,50,4,GO,.8); k.end(); kbub(k,540,520,'Home safe?',spr(t,b,.4),70,0); icon(k,'betul',800,520,110*spr(t,b+.7,.4),'#4FE08A',14)
    else: lantai(k); org(k,330,1200,1.25,'aye',mood=-1,la=(50,20),ra=(60,20),look=6); telefon(k,740,800,1.15,1,0,lambda kk:(txt(kk,0,-60,'0',150,'#9AA7BC','D8'),txt(kk,0,40,'new messages',32,'#9AA7BC','D6')))
@sc('e',4,['A SECRET','SCORE'],(1,),'secret')
def _(k,g,t,u,L): nombor(k,g,3,u); nyala(k,g,540,800,420,GO,.3); buku(k,540,820,1.25,1,-.04,lambda kk:(turus(kk,-290,-120,min(15,int(u*9)),.72,'#B23A48'),turus(kk,-290,10,max(0,min(15,int(u*9)-15)),.72,'#B23A48'),turus(kk,50,-120,max(0,min(15,int(u*9)-22)),.72,'#B23A48')))
@sc('e',5)
def _(k,g,t,u,L):
    lantai(k); q=L.w('but')-.1; r=L.w('tired')-.3; org(k,540,1200,1.35,'aye',mood=2 if t<q else -2 if t<r else -3,la=(-60,-20) if t<q else (-40,110)); kbub(k,560,430,"It's nothing!",spr(u,0,.4),74,-1) if t<q else (turus(k,250,440,min(25,3+int((t-q)*9)),1.05,'#FF7A6B'),nyala(k,g,540,520,380,'#FF4A3D',.3))
@sc('e',6,['A GIFT','= A DEBT'],(1,),'pay')
def _(k,g,t,u,L):
    lantai(k); nombor(k,g,4,u); b=L.w('someone')-.1; q=L.w('planning')-.3; org(k,330,1200,1.25,'aye',mood=-1,la=(-30,110),ra=(60,20)); org(k,830,1200,1.25,'fr',mood=1,face=-1,la=(-96,6)); s=spr(t,b,.5); k.lay(600,930,s); pen(k,[(-90,0),(90,0),(60,34),(-60,34),(-90,0)],1,s=590,fill='#E9EEF6'); pen(k,[(-66,-4),(-40,-54),(20,-60),(66,-4)],1,s=591,fill='#B5762F'); k.end(); kbub(k,490,450,"I'll pay you back tomorrow!",spr(t,q,.4),52,-1,mw=400) if t>q else 0
    if t>q: m=e3(t,q+.2,.5); [k.c.new_path() or k.c.arc(600+i*0,990+i*34,13,0,7) or k.st('#9AA7BC',6,m) for i in range(4)]; k.circ(600,1150,48*m,'#4A4F5E'); txt(k,600,1152,'IOU',34,WH,'D9',a=m)
@sc('e',7,['ONLY AFTER','THE STORM'],(1,),'after')
def _(k,g,t,u,L):
    lantai(k); m=io(t,L.w('over')-.6,.9); nombor(k,g,5,u) if m<.15 else 0; nyala(k,g,860,560,460,GO,.6*m); k.circ(860,560,80*m,GO); rays(k,860,560,110,190,m,12,t=t); cloud_(k,L2(540,130,m),560,1.35,1,1,'#39435C'); rain(k,t,L2(330,-60,m),L2(780,300,m),640,1190,30,.8*(1-.8*m)); org(k,560,1200,1.25,'aye',mood=L_(m),la=(-50,110),ra=L_2(m))
def L_(m): return -3 if m<.5 else 1
def L_2(m): return (50,110) if m<.5 else (60,-70)
@sc('e',8)
def _(k,g,t,u,L): lantai(k); q=L.w('and')-.1; org(k,220,1200,1.2,'aye',mood=1 if t<q else -1); org(k,690,1200,1.15,'fr',mood=0 if t<q else -1,face=-1,la=(-60,0) if t>q else (-50,120)); org(k,930,1200,1.1,'fr2',mood=0 if t<q else -1,face=-1); kbub(k,330,455,'Last month was hard...',spr(u,0,.4),54,-1,mw=350) if t<q else kbub(k,740,450,"Why didn't you tell us?",spr(t,q+.5,.4),62,1,mw=420)
@sc('e',9,['AN OLD WAY OF','STAYING SAFE'],(1,),'old')
def _(k,g,t,u,L):
    lantai(k); q=L.w('old')-.4; m=io(t,q,1.); nyala(k,g,540,850,500,GO,.25+.35*m); org(k,430,1200,1.25,'aye',mood=-1 if m<.5 else 1,ra=(L2(50,84,m),L2(120,60,m)),look=6*m); 
    if m>0: org(k,660,1200,1.05*m,'kid',mood=1,face=-1,la=(-60,-10)); pen(k,[(540,380),(720,440),(700,640),(540,740),(380,640),(360,440),(540,380)],m,s=595,sm=0,w=8,col=GO) if 0 else 0
    if m<1: k.lay(450,440,1-m); [k.line([(-200,-70+i*70),(200*1,-70+i*70)],WH,5,.35) for i in range(3)]; [icon(k,'betul',-150+0*i,-70+i*70,70*spr(u,.6+i*.35,.4)+.01,GO,14) for i in range(3)]; k.end()
# ---- part f
@sc('f',0)
def _(k,g,t,u,L): lantai(k); pintu(k,740,1200,1.45,0); org(k,360,1200,1.3,'aye',cast=1,mood=-1); txt(k,740,520 if 0 else 420,'?',170,GO,'D9',a=cl((u-.2)/.3)) if 0 else 0; nyala(k,g,740,900,360,'#E07A98',.3)
@sc('f',1)
def _(k,g,t,u,L):
    lantai(k); q=L.w('saw')-.1; pintu(k,830,1200,1.45,.95,GO,1,g); x=L2(830,590,cl((u-.3)/1.4)); org(k,x,1200,1.3,'saf',pose='walk' if u<1.5 else 'st',ph=t*7,face=-1,mood=1 if t<q else -1,ra=(40,120)); k.lay(x+100,1200,1); pen(k,[(-50,0),(-50,-110),(50,-110),(50,0),(-50,0)],1,s=600,sm=0,fill='#7A5230'); pen(k,[(-20,-110),(-20,-140),(20,-140),(20,-110)],1,s=601,sm=0); k.end(); org(k,240,1200,1.3,'aye',cast=1,mood=1 if t<q else -1); sakit(k,225,860,t-q) if t>q else 0
@sc('f',2)
def _(k,g,t,u,L):
    lantai(k); d=L.w('drawer')-.5; n=L.w('put')-.1; pen(k,[(330,960),(940,960),(940,1200),(330,1200),(330,960)],1,s=602,sm=0,fill='#4A3018'); m=e3(t,d,.5)*(1-e3(t,n+.6,.5)); k.lay(640,1050+26*m,1+.05*m); pen(k,[(-190,-50),(190,-50),(190,50),(-190,50),(-190,-50)],1,s=603,sm=0,fill='#6B4726'); k.circ(0,0,11,GO); k.end(); org(k,170,1200,1.3,'saf',mood=-1,ra=(90,60) if t>d else (40,120),look=8); s=spr(t,n,.5); buku(k,640,L2(1000,790,s),.80*s,0,-.08); nyala(k,g,640,800,340,GO,.55*s)
@sc('f',3,['WRITE DOWN EVERY TIME','SHE NEEDS YOU'],(1,),'write')
def _(k,g,t,u,L): lantai(k); nyala(k,g,540,760,520,GO,.4); org(k,290,1200,1.3,'dad',mood=1,ra=(90,10)); org(k,800,1200,1.3,'saf',mood=1,face=-1,la=(-80,20)); buku(k,545,900,.55,0,.05); hatid(k,545,560,.6*spr(u,.4,.5)*(1+.04*math.sin(t*5)),1,GO,'#C08A2A')
@sc('f',4)
def _(k,g,t,u,L):
    m=e3(u,.2,.5); nyala(k,g,540,800,480,GO,.4); D_=['3 March','18 April','2 May','9 June','27 June','14 July','1 Aug','30 Sept','11 Oct','25 Nov','6 Dec','19 Dec']
    buku(k,540,820,1.4,1 if u>.2 else 0,0,lambda kk:[txt(kk,-300 if i<6 else 40,-172+(i%6)*62,D_[i],40,'#5A1F1C','D7','lm',a=cl((u-.4-i*.12)/.2)) for i in range(12)])
def rekod(d,l1,l2,w1,w2,a,b):
    def f(k,g,t,u,L):
        q=L.w(a)-.15; r=L.w(b)-.1; nyala(k,g,540,820,480,GO,.35)
        def pg(kk):
            txt(kk,-300,-172,d,52,'#B23A48','D9','lm'); [txt(kk,-300,-100+i*56,l,33,'#2A1A18','D6','lm',a=cl((t-L.w(w)+.1)/.25)) for i,(l,w) in enumerate(l1)]; (kk.rr(-306,84,250,66,12,GO,e3(t,r,.3)),txt(kk,-181,118,"\"I'm fine.\"",44,'#2A1A18','D8')) if t>r else 0
            kk.rr(20,-222,302,446,10,'#2C1420'); kk.lay(172,196,.62); l2(kk,t,q,r); kk.end()
        buku(k,540,820,1.45,1,0,pg)
    return f
def v1(k,t,q,r): org(k,-110,0,1.,'aye',mood=-3); org(k,130,0,1.,'saf',mood=-1,face=-1,la=(-80,30) if t>q else (-50,120))
def v2(k,t,q,r): k.rr(-250,-120,330,110,20,'#8FA6D8'); org(k,-130,0,.95,'aye',pose='sit',mood=-1); k.rr(-210,-110,260,120,24,'#5E7FC4'); org(k,190,0,.95,'saf',mood=-1,face=-1)
SC['f',5]=rekod('3 MARCH',[('She was crying','crying'),('in the kitchen.','kitchen'),('I asked.','asked')],v1,'','','asked',"i'm")
SC['f',6]=rekod('9 JUNE',[('She was sick.','sick'),('I wanted to','wanted'),('stay home.','stay')],v2,'','','wanted',"i'm")
@sc('f',7,['61 TIMES'],(0,),'sixty')
def _(k,g,t,u,L):
    q=L.w('sixty')-.2; n=int(61*cl((t-q)/1.6)) if t>q else 0; nyala(k,g,540,800,520,GO,.4); buku(k,540,960,1.0,1,0,lambda kk:[txt(kk,x,-170+i*62,"I'm fine.",38,'#7A2F2A','D7',a=.85) for i in range(6) for x in (-168,168)]); [k.poly([(540,724),(540+330*math.cos(a),730-300*math.sin(a)),(540+330*math.cos(a),1190-300*math.sin(a)),(540,1184)],'#EDE0C0',.9) for a in [((t*1.9+i*.33)%1)*math.pi for i in range(3)]] if t<q else (k.lay(540,560,spr(t,q,.4)*(1+.03*math.sin(t*20)*(n<61))),txt(k,0,0,str(n),330,GO,'D9',c2='#FF9F4A'),k.end())
@sc('f',8)
def _(k,g,t,u,L): nyala(k,g,540,820,480,GO,.4); buku(k,540,820,1.45,1,0,lambda kk:pen(kk,[(40,10),(110,4),(180,12),(250,6),(300,10)],e3(u,.6,1.2),w=5,col='#2A1A18',s=610))
@sc('f',9,None)
def _(k,g,t,u,L):
    W_=[w for w,_,_ in L.W]; S_=[a for _,a,_ in L.W]; nyala(k,g,540,800,520,GO,.45); k.lay(540,790,1.0); k.rr(-450,-270,900,540,16,'#F7EED8'); k.rr(-450,-270,900,540,16); k.st('#CDBE9A',6); R,Ls,sp=wraps(W_,'D8',74,800)
    for j,r in enumerate(R):
        x=-(sum(Ls[i] for i in r)+sp*(len(r)-1))/2
        for i in r: txt(k,x,(j-(len(R)-1)/2)*98,W_[i],74,'#B23A48' if i>=len(W_)-3 else '#2A1A18','D8','lm',a=cl((t-S_[i]+.1)/.2)); x+=Ls[i]+sp
    k.end()
@sc('f',10)
def _(k,g,t,u,L): lantai(k); nyala(k,g,540,820,440,'#8FB4FF',.35); org(k,540,1200,1.6,'aye',cast=0,mood=-3,la=(30,60),ra=(-10,60)); buku(k,550,900,.42,0,0)
@sc('f',11,['TIRED OF BEING','LOCKED OUT'],(1,),'locked')
def _(k,g,t,u,L): lantai(k); q=L.w('locked')-.4; org(k,280,1200,1.3,'aye',cast=1,mood=-3); org(k,800,1200,1.3,'saf',mood=-1,face=-1,la=(-80,20)); (k.lay(540,900,spr(t,q,.5)),k.rr(-52,-30,104,88,16,GO),k.c.new_path(),k.c.arc(0,-34,32,3.14,6.29),k.st(GO,13),k.circ(0,8,12,INK[0]),k.end(),nyala(k,g,540,900,240,GO,.5)) if t>q else hatid(k,540,900,.5*spr(u,.3,.5))
@sc('f',12,['SOMEONE','DID COME'],(1,),'someone')
def _(k,g,t,u,L):
    lantai(k); n=L.w('knocked')-.2; h=L.w('nobody',1)-.2 if len([1 for w,_,_ in L.W if w.lower().startswith('nobody')])>1 else L.e-1.2; s=L.w('someone')-.2; k.rr(520,430,40,770,4,'#2A2230'); pen(k,[(520,430),(560,430),(560,1200),(520,1200),(520,430)],1,s=615,sm=0); k.circ(574,840,10,GO); org(k,270,1200,1.25,'aye',pose='sit',mood=-1,face=-1); 
    if t>s: x=L2(1050,770,e3(t,s,.8)); org(k,x,1200,1.25,'saf',mood=-1 if t>h else 1,face=-1,la=(-104+10*max(0,math.sin((t-n)*16))*(n<t<n+1.6),-40)); [pen(k,[(600+i*0,640-i*34),(640+i*20,610-i*40)],1,w=7,col=GO,s=616+i,a=max(0,math.sin((t-n)*16))) for i in range(3)] if n<t<n+1.7 else 0
    kbub(k,280,620,"Nobody's home.",spr(t,h,.4),56,0) if t>h else 0; nyala(k,g,800,760,420,GO,.35*cl((t-s)/.5))
@sc('f',13,['WE TAUGHT','THEM'],(1,),'taught')
def _(k,g,t,u,L):
    lantai(k); org(k,540,1200,1.05,'aye',mood=-1); m=cl((t-L.w('taught')+.4)/1.6); P=[(x,y) for y in range(6) for x in (-1,1)]
    for sg in (-1,1):
        for r in range(6):
            if (r*2+(sg>0))/12<m: k.rr(540+sg*200-74,1200-(r+1)*62,148,56,6,'#8A4B3A'); k.rr(540+sg*200-74,1200-(r+1)*62,148,56,6); k.st(WH,4,.7)
    for i,(x,kd) in enumerate(((40,'fr'),(190,'bro'),(890,'fr2'),(1040,'saf'))): org(k,x if x<540 else x,1200,.95,kd,mood=1 if m<.5 else -1,face=1 if x<540 else -1,ra=(70,10) if x<540 else (50,120),la=(-50,120) if x<540 else (-70,10)); nyala(k,g,x,820,170,GO,.35)
# ---- part g
def orang10(k,n,u,col=GO,y=1010,z=.52):
    for i in range(10): x=90+i*100; on=i<n; org(k,x,y,z*spr(u,i*.05,.4),'fr2' if i%3==0 else 'fr' if i%3==1 else 'bro',mood=2 if on else 0,la=(-50,-90) if on else (-50,120)); (k.circ(x,y+44,16,col) if on else k.circ(x,y+44,16,'#3A465C'))
@sc('g',0)
def _(k,g,t,u,L): nyala(k,g,540,740,520,GO,.55); k.lay(540,740,1.5*spr(u,0,.6)); pen(k,[(-46,110),(-60,50),(-110,-10),(-104,-90),(-50,-140),(0,-152),(50,-140),(104,-90),(110,-10),(60,50),(46,110)],1,s=620,col=GO,fill='#C08A2A'); [pen(k,[(-40,y),(40,y)],1,s=621,w=8) for y in (124,146)]; pen(k,[(-34,30),(-16,-40),(0,0),(16,-40),(34,30)],1,s=623,col=GO); k.end(); rays(k,540,720,270,360,e3(u,.3,.5),18,t=t)
@sc('g',1,['HOW MANY','SAY YES?'],(1,),'guess')
def _(k,g,t,u,L): lantai(k); org(k,540,1200,1.2,'aye',mood=0,ra=(40,-60)); [org(k,60+i*130+(310 if i>2 else 0),1200,.85*spr(u,.3+i*.1,.4),('fr','bro','fr2','fr','bro','fr2')[i],mood=0,face=1 if i<3 else -1) for i in range(6)]; q=L.w('likely')-.3; [txt(k,60+i*130+(310 if i>2 else 0),738,'?',90,GO,'D9',a=cl((t-q-i*.1)/.2)) for i in range(6)]; kbub(k,540,470,'Can you help me?',spr(t,L.w('asked',1) if len([1 for w,_,_ in L.W if w.lower().startswith('asked')])>1 else L.t0+5,.4),58,0)
@sc('g',2,['FAR TOO LOW'],(0,),'far')
def _(k,g,t,u,L):
    q=L.w('others')-.1; a=e3(t,L.w('far')-.3,.6); b=e3(t,q+.4,.9); lantai(k); nyala(k,g,760,820,420,GO,.45*b); k.rr(230,1200-250*a,230,250*a+1,14,'#5E7FC4'); k.rr(620,1200-560*b,230,560*b+1,14,GO); txt(k,345,1200-250*a-50,'GUESS',56,WH,'D8',a=a); txt(k,735,1200-560*b-50,'REAL',62,GO,'D9',a=b); [ (k.circ(300+i*45,1100,13,INK[0],a)) for i in range(3)]; [k.circ(680+(i%3)*55,1130-(i//3)*90,16,INK[0],cl(b*8-i)) for i in range(6)]
@sc('g',3,['HELPERS FELT','HAPPIER'],(1,),'happier')
def _(k,g,t,u,L): lantai(k); q=L.w('happier')-.2; m=e3(t,q,.6); org(k,320,1200,1.25,'aye',mood=0); org(k,780,1200,1.25,'saf',mood=1 if m<.4 else 2,face=-1,la=(-50,120) if m<.4 else (-70,-80),ra=(50,120) if m<.4 else (70,-80)); nyala(k,g,780,760,460,GO,.6*m); [hatid(k,780+150*math.cos(i*1.05+t*.4),640-120*abs(math.sin(i*1.05+t*.4)),.24*m,1,GO,'#C08A2A') for i in range(6)]
@sc('g',4,['THE CHANCE','TO LOVE YOU BACK'],(1,),'chance')
def _(k,g,t,u,L):
    lantai(k); q=L.w('chance')-.2; m=io(t,q,.8); pen(k,[(540,480),(540,1200)],1,w=16,s=630,col='#8A93A8',a=1-m); org(k,250,1200,1.25,'aye',mood=-1 if m<.6 else 1,cast=1); org(k,830,1200,1.25,'saf',mood=-1 if m<.6 else 1,face=-1,la=(-84,10)); v=(t*.6)%1; x=L2(720,600,v) if m<=0 else L2(640,400,m); hatid(k,x,800-30*math.sin(v*3.14),.46); nyala(k,g,x,800,260,'#FF6B7E',.5)
def tangga(k,n,u): [ (pen(k,[(140+i*270,1200),(140+i*270,1200-150*(i+1)),(410+i*270,1200-150*(i+1)),(410+i*270,1200)],e3(u,i*.18,.5),s=635+i,sm=0,fill='#173A52' if i>=n else '#C08A2A',col=WH),txt(k,275+i*270,1200-150*(i+1)+76,str(i+1),100,GO if i<n else WH,'D9',a=cl((u-i*.18-.2)/.3))) for i in range(3)]
@sc('g',5,['3 SMALL','STEPS'],(0,),'three')
def _(k,g,t,u,L): lantai(k); tangga(k,0,u); org(k,40,1200,.9,'aye',mood=1,ra=(60,-30)); nyala(k,g,820,640,360,GO,.45)
@sc('g',6,['1  ASK FOR ONE','SMALL THING'],(1,),'ask')
def _(k,g,t,u,L):
    lantai(k); b=L.w('can')-.1; org(k,330,1200,1.3,'aye',mood=0 if t<b else 1,ra=(70,-10)); s=spr(u,.5,.5); k.lay(790,1200,1.35*s); pen(k,[(-80,0),(-80,-190),(-40,-250),(40,-250),(80,-190),(80,0),(-80,0)],1,s=640,sm=0,fill='#E9EEF6',col='#8FC8FF'); pen(k,[(-80,-190),(80,-190)],1,s=641,col='#8FC8FF'); txt(k,0,-95,'MILK',58,'#2E6BC4','D9'); k.end(); nyala(k,g,790,1010,300,'#8FC8FF',.35); kbub(k,460,455,'Can you pick up some milk?',spr(t,b,.4),58,-1,mw=440) if t>b else 0
@sc('g',7,['SAY IT','CLEARLY'],(1,),'clearly')
def _(k,g,t,u,L): lantai(k); nyala(k,g,540,700,440,'#8FC8FF',.35); otak(k,520,760,1.5); q=L.w('nobody')-.1; txt(k,520,700,'help me',92,GO,'D8',a=.5+.4*math.sin(t*5)) ; [pen(k,[(300+i*26,520+i*6),(276+i*26,470+i*6)],1,w=5,s=645,a=0) for i in range(1)]; org(k,1010,1200,1.0,'saf',mood=0,face=-1); txt(k,1010,640,'?',120,WH,'D9',a=cl((t-q)/.3))
@sc('g',8,None)
def _(k,g,t,u,L):
    lantai(k); q=L.w('say',1)-.1; org(k,250,1200,1.25,'aye',mood=0 if t<q else 1,ra=(60,-10)); org(k,880,1200,1.2,'fr2',mood=0 if t<q+2 else 2,face=-1); kbub(k,470,440,"I'm so busy these days...",spr(u,.5,.4),52,-1,'#C4CCDA',mw=420,rot=0) if t<q else kbub(k,520,425,'Can you take the children for one hour on Saturday?',spr(t,q,.4),58,-1,GO,mw=560); silangb(k,470,440,110,e3(t,q-.55,.4)) if t<q else 0
@sc('g',9,['2  ONE TRUE','SENTENCE'],(1,),'one')
def _(k,g,t,u,L):
    lantai(k); b=L.w('today')-.1; org(k,330,1200,1.3,'aye',mood=1 if t<b else -1,ra=(40,20)); org(k,830,1200,1.25,'saf',mood=0 if t<b+.8 else 1,face=-1); 
    if t<b: kbub(k,430,460,"I'm fine.",spr(u,.2,.4),72,-1); silangb(k,430,460,110,e3(t,L.w('fine')+.2,.5))
    else: kbub(k,440,450,'Today was heavy.',spr(t,b,.4),76,-1,GO,mw=460); nyala(k,g,440,480,380,GO,.4)
@sc('g',10,['3  SAY','"THANK YOU"'],(1,),'thank')
def _(k,g,t,u,L):
    lantai(k); b=L.w('thank')-.1; q=L.w('pay')-.6; org(k,300,1200,1.3,'aye',mood=0 if t<b else 2,la=(40,60),ra=(30,60)); org(k,850,1200,1.25,'fr',mood=1,face=-1,la=(-60,60)); cawan(k,372,995,1.05); kbub(k,400,455,'Thank you.',spr(t,b,.4),80,-1,GO) if t>b else 0
    if t>q: duitk(k,690,820,1.2*spr(t,q,.4)); silangb(k,690,820,90,e3(t,q+.3,.5))
@sc('g',11,['UNCOMFORTABLE','= NEW'],(1,),'new')
def _(k,g,t,u,L):
    q=L.w('new')-.5; m=io(t,q,.6); lantai(k); org(k,540,1200,1.3,'aye',mood=-1 if m<.5 else 1,la=(-56,40),ra=(56,40),lean=5*math.sin(t*9)*(1-m)); s=e3(u,.2,.6); [pen(k,[(540+sg*(120+30*i),760+90*i),(540+sg*(150+30*i),800+90*i),(540+sg*(120+30*i),840+90*i)],s*(1-m),s=650+i,w=6,col='#FF7A6B') for sg in (-1,1) for i in range(3)]; nyala(k,g,540,1000,440,GO,.55*m); [ (pen(k,[(300+i*240,1200),(300+i*240,1200-120*m),(300+i*240+(-1)**i*40,1200-170*m)],1,s=655+i,col='#4FE08A',w=8),k.circ(300+i*240+(-1)**i*40,1200-175*m,14*m,GO)) for i in range(3) if m>.02 and i!=1]
@sc('g',12,['SOME PEOPLE','ONLY TAKE'],(1,),'some')
def _(k,g,t,u,L):
    lantai(k); s=L.w('some')-.2; q=L.w('start')-.1; A_=((170,'#8A93A8'),(540,GO),(910,'#8A93A8'))
    for i,(x,c) in enumerate(A_): op=e3(t,q,.7)*.95 if i==1 else 0; pintu(k,x,1200,1.12,op,GO,e3(u,i*.15,.5),g)
    if s<t<q: org(k,910-40,1200,.95,'bro',mood=1,face=-1,la=(-104,-20)); [duitk(k,700-60*((t*1.2+i/3)%1),860-40*i,.7,.3*math.sin(t*4+i)) for i in range(0)]; silangb(k,170,880,90,e3(t,s+.2,.5)); silangb(k,910,880,90,e3(t,s+.6,.5))
    if t>q+.3: org(k,540,1200,.98*spr(t,q+.3,.5),'saf',mood=1,la=(-50,110)); hatid(k,540,560,.42*spr(t,q+.8,.4),1,GO,'#C08A2A')
@sc('g',13,['TELLING','THE TRUTH'],(1,),'simply')
def _(k,g,t,u,L): lantai(k); q=L.w('simply')-.1; m=io(t,q,.6); org(k,540,1200,1.4,'aye',mood=0 if m<.5 else 1,la=(-40,110),ra=(-10,60)); hatid(k,540,880,.5*m*(1+.05*math.sin(t*6))) ; nyala(k,g,540,880,420,GO,.55*m); [ (kbub(k,x,470,w_,spr(t,L.w(tr)-.2,.4),46,-sg,'#C4CCDA',mw=300),silangb(k,x,470,90,e3(t,L.w(tr)+.4,.4))) for x,w_,tr,sg in ((230,'Do you love me?','test',-1),(860,'You never help!','guilty',1)) if t<q]
@sc('g',14)
def _(k,g,t,u,L): lantai(k); org(k,300,1200,1.25,'aye',pose='ch',mood=-1 if u<4 else 1,la=(30,90),ra=(20,90)); pen(k,[(230,1048),(370,1048)],1,s=660); pen(k,[(230,1200),(230,860)],1,s=661); org(k,800,1200,1.25,'doc',pose='ch',face=-1,mood=1,la=(-60,60)); pen(k,[(730,1048),(870,1048)],1,s=662); pen(k,[(870,1200),(870,860)],1,s=663); s=spr(t,L.w('doctor')-.2,.5); k.lay(550,620,s); k.circ(0,0,88,'#E9EEF6'); k.rr(-18,-54,36,108,6,'#E04A5A'); k.rr(-54,-18,108,36,6,'#E04A5A'); k.end(); nyala(k,g,550,620,300,'#8FE0FF',.45); [pen(k,[(1000,1200),(1000,1100),(960+i*40,1040-20*(i%2))],1,s=664+i,col='#4FE08A',w=7) for i in range(3)]
# ---- part h
@sc('h',0)
def _(k,g,t,u,L): dapur(k); ayesit(k,540,1.3,mood=-1); nyala(k,g,250,620,360,'#8FB4FF',.35)
def dua(k): k.rr(610,400,26,800,2,'#4A3A2A'); pen(k,[(610,400),(636,400),(636,1200),(610,1200),(610,400)],1,s=670,sm=0,w=5); lantai(k)
@sc('h',1)
def _(k,g,t,u,L): dua(k); q=L.w('called')-.2; tingkap(k,190,600,.8); org(k,300,1200,1.2,'aye',pose='sit',mood=-1,la=(-30,120),ra=(40,-60)); telefon(k,374,905,.22,1,.2); org(k,870,1200,1.15,'saf',pose='ch',mood=0,la=(-30,90),ra=(-20,90),face=-1); pen(k,[(810,1060),(950,1060),(950,1200)],1,s=671,sm=0); [ (k.c.new_path(),k.c.arc(400,890,60+i*70+60*((t*1.2)%1),-.6,.3),k.st(GO,6,(1-i*.25)*cl((t-q)/.3))) for i in range(3)]; nyala(k,g,870,840,340,GO,.4)
@sc('h',2,None)
def _(k,g,t,u,L):
    q=L.w('can')-.1; dapur(k); org(k,420,1200,1.7,'aye',pose='sit',mood=-3 if t<q else -1,la=(-30,120),ra=(60+3*math.sin(t*28),-60)); telefon(k,560,790,.32,1,.2); jamd(k,880,560,96,2,(u*14)%60,spr(u,.1,.5)) if t<q else kbub(k,800,600,'Can you help me?',spr(t,q,.5),80,-1,GO,mw=360); nyala(k,g,800,620,360,GO,.5*cl((t-q)/.4))
@sc('h',3,['4 SECONDS'],(0,),'four')
def _(k,g,t,u,L): dapur(k); v=cl(u/1.3); x=L2(1250,760,1-(1-v)**2); org(k,x,1200,1.3,'saf',face=-1,pose='walk' if v<1 else 'st',ph=t*14,mood=-1,la=(-90,10),ra=(40,90),lean=-18*(1-v),slip=1); [k.line([(x+90+i*26,800+i*90),(x+240+i*50,800+i*90)],WH,6,.6*(1-v)) for i in range(4)]; ayesit(k,270,1.25,mood=-1,look=10); q=L.w('slipper')-.4; (pen(k,[(x+20,1130),(x+150,1060)],e3(t,q,.3),w=5,col=GO,s=675),txt(k,x+170,1030,'1 slipper',46,GO,'D7',a=cl((t-q)/.3))) if t>q else 0
@sc('h',4)
def _(k,g,t,u,L): dapur(k); q=L.w('sat')-.3; m=t>q; ayesit(k,390,1.3,mood=-1,look=6); org(k,700,1200,1.3,'saf',pose='sit' if m else 'st',face=1 if m else -1,mood=-1 if not m else 1,la=(-60,100),ra=(40,100)); nyala(k,g,540,960,440,GO,.4*cl((t-q)/.6))
@sc('h',5)
def _(k,g,t,u,L): dapur(k); q=L.w('put')-.2; m=io(t,q,.8); nyala(k,g,540,900,560,GO,.35+.3*m); org(k,650,1200,1.4,'saf',pose='sit',mood=2,la=(-90,60),ra=(40,100),tilt=-.10*m); org(k,430,1200,1.4,'aye',pose='sit',cast=1,mood=-1 if m<.5 else -3,la=(-30,120),lean=34*m,tilt=.34*m)
@sc('h',6,['LESS THAN','5 MINUTES'],(1,),'less')
def _(k,g,t,u,L):
    q=L.w('less')-.2; lantai(k); nyala(k,g,540,900,520,GO,.45); k.lay(540,1200,2.0); pen(k,[(-190,0),(-190,-210),(190,-210),(190,0)],1,s=680,sm=0,fill='#3A2A1C'); pen(k,[(-230,-200),(0,-360),(230,-200),(-230,-200)],1,s=681,sm=0,fill='#7A3B32'); k.rr(-120,-170,240,150,8,'#FFCE7A'); k.end(); org(k,480,1180,.62,'aye',pose='sit',mood=2,lean=20,tilt=.2); org(k,590,1180,.62,'saf',pose='sit',mood=2)
@sc('h',7)
def _(k,g,t,u,L): q=L.w('wrote')-.3; nyala(k,g,540,820,500,GO,.45); m=e3(t,q,1.); buku(k,540,820,1.45,1,0,lambda kk:([txt(kk,-168,-170+i*62,"I'm fine.",36,'#A8886A','D6',a=.8) for i in range(6)],[txt(kk,168,-170+i*62,"I'm fine.",36,'#A8886A','D6',a=.8) for i in range(4)],pen(kk,[(50,136),(110,130),(170,138),(230,131),(290,136)],m,w=6,col='#B23A48',s=685),kk.line([(50+240*m,130),(84+240*m,60)],'#2E6BC4',12) if m>0 else 0))
@sc('h',8,None)
def _(k,g,t,u,L): lantai(k); o=e3(u,.3,.8); nyala(k,g,540,800,700,GO,.75*o); pintu(k,540,1200,1.6,o,'#FFE0A0',1,g); rays(k,540,820,430,620,o,24,t=t,a=.5); org(k,540,1200,1.1*o,'aye',mood=2,la=(-84,-60),ra=(84,-60)) if o>.3 else 0; txt(k,540,470 if 0 else 380,'',10)
@sc('h',9,['WHO COULD YOU','CALL TONIGHT?'],(1,),'who')
def _(k,g,t,u,L):
    nyala(k,g,540,800,500,GO,.45); telefon(k,540,810,1.55,1,.0,lambda kk:(txt(kk,0,-196,'Contacts',34,INK[0],'D8'),[(kk.circ(-84,-118+i*88,30,('#C9D3E4','#C9D3E4','#C9D3E4',GO)[i]),kk.rr(-40,-132+i*88,(120,90,140,110)[i],28,14,'#DDE4F0' if i<3 else GO),(txt(kk,-84,-117+i*88,'?',44,INK[0],'D9') if i==3 else 0)) for i in range(4)],kk.rr(-116,102,232,92,24)or kk.st(GO,6,.5+.5*math.sin(t*5))))
@sc('h',10,['ASK THEM','TWICE'],(1,),'twice')
def _(k,g,t,u,L):
    lantai(k); q=L.w('and')-.1; b=L.w('maybe')-.1; org(k,310,1200,1.3,'fr2',mood=1,ra=(84,0)); org(k,800,1200,1.3,'aye',mood=2 if t<b else -1 if t<L.w('twice') else 1,face=-1); nyala(k,g,540,760,460,GO,.4)
    if t<q: k.lay(540,620,1.2*spr(u,0,.5)); k.rr(-120,-80,240,150,40,WH); k.poly([(-60,60),(0,60),(-66,116)],WH); [k.circ(-56+i*56,-4,14+3*math.sin(t*7-i),INK[0]) for i in range(3)]; k.end()
    elif t<b: kbub(k,820,460,"I'm fine!",spr(t,q,.4),66,1)
    else: kbub(k,400,450,'Are you really okay?',spr(t,b+.3,.4),66,-1,GO,mw=400)

