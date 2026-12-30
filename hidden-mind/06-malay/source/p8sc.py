# my50-my53 scenes: full-bleed night pictures, one mystery each. a = phone in the fridge, b = four plates, c = fake voice, d = RM3 receipt
import p7sc as B
from p7sc import *
SC={}; PH={}; KU={}; NT=set()
def sc(p,j,ph=None,hi=(),at=None):
    def d(f): SC[p,j]=f; (PH.__setitem__((p,j),(ph,hi,at)) if ph else 0); NT.add((p,j)); return f
    return d
def isi(k,c): k.rr(-1600,-1700,4400,4400,0,c)
def fokus(k,t,q,x,y,z,d=.35):
    """quick push-in on (x,y) at time q"""
    m=1+(z-1)*e3(t,q,d); k.c.translate(x,y); k.c.scale(m,m); k.c.translate(-x,-y)
def goyang(k,t,q,a=14,d=.5): v=(t-q)/d; (k.c.translate(a*math.sin(t*70)*(1-v),a*.6*math.cos(t*83)*(1-v)) if 0<v<1 else 0)
def lantaig(k,c,y=1200): k.rr(-1600,y,4400,1700,0,c); pen(k,[(-1600+i*260,y) for i in range(18)],1,s=940,w=6)
def sinar(k,x,y,r,n=14,a=.16,col=WARM,t=0.):
    for i in range(n): q=i*6.2832/n+t*.12; k.poly([(x,y),(x+r*math.cos(q),y+r*math.sin(q)),(x+r*math.cos(q+.20),y+r*math.sin(q+.20))],col,a)
# ---------- kitchen
def dapur(k,t,f=0.):
    isi(k,mix('#23315F','#31477F',f)); [k.line([(-1600,-300+i*150),(2800,-300+i*150)],'#2C3D70',5) for i in range(11)]; [k.line([(-1500+i*190+(95 if r%2 else 0),-300+r*150),(-1500+i*190+(95 if r%2 else 0),-150+r*150)],'#2C3D70',5) for i in range(24) for r in range(10)]
    k.lay(180,560,1); k.rr(-120,-150,240,300,10,'#141D3F'); k.circ(40,-60,42,'#FFF1C4'); k.circ(58,-70,36,'#141D3F'); [k.circ(x,y,4,FW,.8) for x,y in ((-70,-90),(-40,40),(60,90),(-80,100))]; k.line([(0,-150),(0,150)],LN,8); k.line([(-120,0),(120,0)],LN,8); k.rr(-120,-150,240,300,10); k.st(LN,10); k.end(); lantaig(k,'#18224A')
def susun(k,z=1.,ph=1.):
    """things on the fridge shelves"""
    for y in (-520,-330,-150): k.rr(-158,y,316,12,3,'#8FB9D9')
    k.rr(-140,-620,58,100,8,FW); k.rr(-140,-620,58,100,8); k.st(LN,5); k.poly([(-140,-620),(-111,-650),(-82,-620)],'#8CC6EE'); [(k.ell(-40+i*42,-538,18,22,'#F3DCC0'),) for i in range(3)]; k.rr(94,-600,44,80,10,'#5FA84F'); k.rr(94,-600,44,80,10); k.st(LN,5)
    k.circ(-110,-176,28,RED); k.circ(-56,-174,25,RED); k.poly([(20,-150),(44,-230),(64,-150)],'#F28A2E'); k.poly([(70,-150),(92,-222),(112,-150)],'#F28A2E')
    if ph>0: k.lay(8,-392+(1-ph)*-120,.40*z,-.12); k.rr(-90,-160,180,320,28,'#10131C'); k.rr(-90,-160,180,320,28); k.st(LN,10); k.rr(-76,-140,152,280,16,'#2F7FD6'); k.circ(0,0,30,FW,.9); k.end()
def peti(k,x,y,z,op=0.,ph=1.,luk=0.,face=0):
    """fridge, bottom centre at x,y. op 0..1 door open; ph phone inside; luk = drawing on the door"""
    k.lay(x,y,z); k.rr(-196,-900,392,900,34,'#6E93B8'); k.rr(-196,-900,392,900,34); k.st(LN,12); k.rr(-196,-900,392,210,30,'#7FA5CA'); k.rr(-196,-900,392,210,30); k.st(LN,10); k.rr(140,-860,18,120,8,'#DCE8F4')
    if op>.03: k.rr(-172,-676,344,640,14,mix('#6E93B8','#FFF6D8',min(1,op*1.6))); k.c.save(); k.c.new_path(); k.c.rectangle(-172,-676,344,640); k.c.clip(); susun(k,1.,ph); k.c.restore(); k.rr(-172,-676,344,640,14); k.st(LN,8); w=150*op; k.poly([(-196,-684),(-196-w,-724),(-196-w,24),(-196,-24)],'#5B7FA4'); pen(k,[(-196,-684),(-196-w,-724),(-196-w,24),(-196,-24),(-196,-684)],1,s=941,sm=0,w=9)
    else: k.rr(-196,-684,392,684,30,'#7FA5CA'); k.rr(-196,-684,392,684,30); k.st(LN,10); k.rr(140,-640,18,230,8,'#DCE8F4'); [k.circ(a,b,15,c) for a,b,c in ((-130,-600,RED),(-80,-620,GO))]
    if luk>0 and op<=.03: k.lay(-30,-420,.40*luk,-.04); lukisan(k,0,0,1.,face); k.end()
    k.end()
def lukisan(k,x,y,z,face=0,u=9.):
    """a child's drawing of dad: face=0 phone instead of a head, 1 a real smiling face; u = seconds since it starts to be drawn"""
    if z<=0: return
    k.lay(x,y,z); k.rr(-330+12,-420+14,660,840,10,'#0C1230',.30); k.rr(-330,-420,660,840,10,'#FFFDF3'); k.rr(-330,-420,660,840,10); k.st(LN,7)
    C='#E8364A'; pen(k,[(-250,-330),(-210,-360),(-180,-330),(-210,-296),(-250,-330)],1,s=942,col='#F2A81D',w=10,fill='#FFD75E'); [k.line([(-214+52*math.cos(q),-328+52*math.sin(q)),(-214+78*math.cos(q),-328+78*math.sin(q))],'#F2A81D',8) for q in (0,.8,1.6,2.4,3.2,4,4.8,5.6)]
    pen(k,[(-300,330),(-150,318),(0,332),(150,320),(300,330)],1,s=943,col='#4CAF50',w=14); b=cl(u/.8)
    pen(k,[(0,-60),(4,60),(0,170)],b,s=944,col='#2F7FD6',w=16); pen(k,[(0,170),(-70,322)],cl(u/.8-.4),s=945,col='#2F7FD6',w=14); pen(k,[(0,170),(74,322)],cl(u/.8-.4),s=946,col='#2F7FD6',w=14); pen(k,[(2,0),(-120,70)],cl(u/.8-.6),s=947,col='#2F7FD6',w=14); pen(k,[(2,0),(124,60)],cl(u/.8-.6),s=948,col='#2F7FD6',w=14)
    m=cl((u-.9)/.7)
    if m>0:
        if not face: k.lay(0,-190,m); k.rr(-88,-150,176,290,24,'#2B2F3E'); k.rr(-88,-150,176,290,24); k.st(C,10); k.rr(-70,-120,140,220,8,'#9FD0F5'); k.circ(0,118,12,FW); k.end()
        else: k.lay(0,-170,m); k.circ(0,0,112,'#FFD9B0'); pen(k,[(112*math.cos(i*.42),112*math.sin(i*.42)) for i in range(16)],1,s=949,col=C,w=10); [k.circ(q,-24,13,LN) for q in (-40,40)]; pen(k,[(-56,30),(0,76),(56,30)],1,s=950,col=C,w=12); [k.line([(q,-108),(q+8,-150)],'#3B2A22',10) for q in range(-60,80,24)]; k.end(); hatid(k,190,-120,.36*m)
    txt(k,40,386 if 0 else 372,'AYAH',70,C,'D8') if m>.6 else 0; k.end()
@sc('a',0)
def _(k,g,t,u,L):
    o=1-e3(t,L.w('dalam')+.75,.4); s=e3(u,.35,.7); dapur(k,t); fokus(k,t,L.w('telefon')-.3,640,820,1.16,.6); basuh(k,650,800,560,'#FFF0B8',.75*o,5); peti(k,690,1200,1.02,o,cl((t-L.w('telefon')+.1)/.5)); org(k,300,1200,1.45,'saf',mood=0,ra=(150 if t>L.w('masukkan')-.3 and o>.3 else 60,-30 if o>.3 else 110),look=6)
    jamd(k,210,300,88,20,.01,spr(t,L.w('pukul')-.1,.4)) if t>L.w('pukul')-.1 else 0
@sc('a',1)
def _(k,g,t,u,L):
    q=L.w('siapa')-.2; dapur(k,t); peti(k,720,1200,.98); org(k,300,1200,1.4,'zoy',mood=0 if t<q else -2,look=6,ra=(96,-30) if t>q else (24,-6)); goyang(k,t,q,8)
    if t<q: k.lay(420,470,spr(t,L.t0+.4,.4)); txt(k,0,0,'?',200,WARM,'D9'); k.end()
    kbub(k,560,300,'Siapa yang awak sembunyikan?',spr(t,q,.4),74,-1,RED,mw=640)
@sc('a',2)
def _(k,g,t,u,L):
    q=L.w('pergi')-.3; dapur(k,t,.3); peti(k,820,1200,.92); lx=L2(620,330,e3(t,q,.8)); org(k,lx,1200,1.35,'saf',mood=1 if t<q+.6 else 2,face=-1 if t>q else 1,pose='st'); (org(k,130,1200-46*abs(math.sin(t*7)),1.35,'kid',mood=2,ra=(50,-50),la=(-50,-50)),k.circ(230+30*math.sin(t*5),1010-170*abs(math.sin(t*3.4)),40,RED),k.circ(230+30*math.sin(t*5),1010-170*abs(math.sin(t*3.4)),16,FW)) if t>q-.4 else 0
@sc('a',3,['TIADA KATA LALUAN'],(0,),'tak')
def _(k,g,t,u,L):
    q=L.w('ambil')-.2; w=L.w('kata')-.2 if 0 else L.w('laluan')-.7; dapur(k,t); basuh(k,620,820,520,'#FFF0B8',.75*e3(t,L.t0+.2,.4),5); fokus(k,t,q+.5,430,720,1.22,.6); peti(k,740,1200,1.,e3(t,L.t0+.2,.45),1-cl((t-q)/.25)); org(k,330,1200,1.45,'zoy',mood=0 if t<w else 3 if t<w+.0 else 0,ra=(120,-70) if t>q else (150,-20),look=6); (telefon(k,330+1.45*120,1200-1.45*424,.42*spr(t,q,.3),1,.12,lambda kk:(kk.circ(0,-30,60,'#2F7FD6'),txt(kk,0,120,'20:00',64,LN,'D9'))) if t>q else 0)
@sc('a',4)
def _(k,g,t,u,L):
    isi(k,'#101836'); basuh(k,540,820,620,'#4A78D8',.8,7); q=L.w('cuma')-.2; m=spr(t,q,.5)
    def f(kk):
        if t<q: txt(kk,0,-190,'Mesej',44,LN,'D9'); txt(kk,0,10,'0',190,'#B9C3D6','D9'); txt(kk,0,130,'kosong',44,'#8A97AE','D7')
        else: txt(kk,0,-190,'Galeri',44,LN,'D9'); kk.rr(-104,-140,208,270,12,'#FFE9A8'); kk.rr(-104,-140,208,270,12); kk.st(LN,5); txt(kk,0,0,'?',170,RED,'D9'); txt(kk,0,176,'1 gambar',40,LN,'D8')
    fokus(k,t,q+.5,540,820,1.35,max(.5,L.e-q-.5)); telefon(k,540,800,1.75,1,.02*math.sin(t*2),f)
@sc('a',5)
def _(k,g,t,u,L):
    q=L.w('dan')-.1; isi(k,'#1B2350'); sinar(k,540,760,1500,16,.10 if t<q else .22,WARM,t); basuh(k,540,780,640,WARM,.75*cl((t-q)/.4),9); goyang(k,t,q+1.05,16)
    fokus(k,t,q+1.0,540,560,1.14,.25); lukisan(k,540,720,1.04*spr(u,.05,.4),0,(t-L.w('lukis')+.1) if t<q else max(0,t-q)+.75) if t>q else (lukisan(k,540,720,1.04*spr(u,.05,.4),0,min(.88,max(0,t-L.w('lukis')+.2))))
@sc('a',6)
def _(k,g,t,u,L):
    q=L.w('dan')-.1; f=L.w('ayah')-.2; dapur(k,t,.4)
    if t<q: basuh(k,560,820,520,'#FFF0B8',.6,5); peti(k,560,1200,1.08,.85,1); [txt(k,700+i*56,700-i*70+8*math.sin(t*2+i),'z',60+i*24,FW,'D9',a=cl((u-.6-i*.3)/.3)) for i in range(3)]
    else: fokus(k,t,f-.2,540,700,1.22,.5); basuh(k,540,760,480,WARM,.8*e3(t,f,.5),9); peti(k,570,1200,1.12,0,1,1.25 if t>q else 0,1); (org(k,150,1200,1.2,'saf',mood=2),org(k,980,1200,1.15,'kid',mood=2,face=-1))
# ---------- four plates
def ruang(k,t,lamp=1.,rain=0):
    isi(k,'#2A2348'); [k.line([(-1500+i*120,-1000),(-1500+i*120,1200)],'#322A56',10) for i in range(36)]; lantaig(k,'#1C1735')
    sw=6*math.sin(t*1.1); k.poly([(440+sw,250),(640+sw,250),(1240,1300),(-160,1300)],WARM,.16*lamp); basuh(k,540,820,540,WARM,.70*lamp,3); k.line([(540,-900),(540+sw,170)],LN,8); k.poly([(500+sw,165),(580+sw,165),(660+sw,255),(420+sw,255)],'#D8533F'); pen(k,[(500+sw,165),(580+sw,165),(660+sw,255),(420+sw,255),(500+sw,165)],1,s=951,sm=0,w=8); k.ell(540+sw,258,60,18,'#FFF1C4')
PX_=(110,400,680,970)
def pinggan(k,x,y,z,isi_=0.,gl=0.,t=0.,ayam=0.):
    if z<=0: return
    (basuh(k,x,y-10,150*gl,WARM,.9,3) if gl>0 else 0); k.lay(x,y,z); k.ell(0,6,92,24,LN); k.ell(0,0,84,20,FW); k.ell(0,-1,54,11,'#D5DEEA')
    if isi_>0: k.c.save(); k.c.scale(1,isi_); k.poly([(-52,0),(-36,-34),(-8,-50),(24,-42),(50,0)],'#FFFFFF'); pen(k,[(-52,0),(-36,-34),(-8,-50),(24,-42),(50,0)],1,s=952,w=6); k.c.restore()
    if ayam>0: k.lay(34,-26,ayam); pen(k,[(-34,6),(-20,-24),(16,-26),(36,0),(16,20),(-20,20),(-34,6)],1,s=953,fill='#C97A2E',w=6); k.line([(34,-4),(62,-22)],'#F3E3CC',12); k.circ(66,-26,9,'#F3E3CC'); k.end()
    k.end()
def meja4(k,t,n=4,isi_=0.,gl=0.,ayam=0.,pop_=None):
    k.poly([(-120,1010),(1200,1010),(1280,1090),(-200,1090)],'#9A6238'); k.rr(-200,1088,1480,40,8,'#7A4B2C'); pen(k,[(-120,1010),(1200,1010),(1280,1090),(1280,1128),(-200,1128),(-200,1090),(-120,1010)],1,s=954,sm=0,w=9); [k.rr(x,1128,40,200,6,'#7A4B2C') for x in (-120,1160)]
    for i,x in enumerate(PX_[:n]): z=1.12*(1 if pop_ is None else spr(t,pop_+i*.16,.35)); pinggan(k,x,1048,z,isi_ if i<3 or gl else isi_,gl if i==3 else 0,t,ayam if i==3 else 0)
def orangm(k,t,mk=0,mm=0,mf=0,lk=0,kid=1):
    org(k,110,1290,1.35,'mom',pose='ch',mood=mm,look=lk,la=(-40,70),ra=(50,60)); org(k,400,1262,1.45,'kid',pose='ch',mood=mk,look=lk,la=(-40,60),ra=(40,60)) if kid else 0; org(k,680,1290,1.35,'dad',pose='ch',mood=mf,look=lk,la=(-46,66),ra=(46,66))
def kerusi(k,x,gl=0): k.rr(x-80,760,160,330,20,'#4B3A72'); k.rr(x-80,760,160,330,20); k.st(LN,8); k.line([(x-40,780),(x-40,1010)],LN,6); k.line([(x+40,780),(x+40,1010)],LN,6)
@sc('b',0,['4 PINGGAN'],(0,),'empat')
def _(k,g,t,u,L):
    q=L.w('empat')-.3; ruang(k,t); fokus(k,t,q+.3,760,980,1.14,.8); kerusi(k,970); orangm(k,t,0,0,0); meja4(k,t,3); pinggan(k,970,1048,1.12*spr(t,q,.35),0,1.15*cl((t-q)/.3),t)
    [ (txt(k,x,560,str(i+1),110,WARM,'D9') if t>L.w('tiga')-.5+i*.18 and t<q-.1 else 0) for i,x in enumerate(PX_[:3])]
@sc('b',1)
def _(k,g,t,u,L):
    q=L.w('siapa')-.2; ruang(k,t,.55+.25*math.sin(t*17)*(math.sin(t*5)>.3)); fokus(k,t,q,600,860,1.05,.5); kerusi(k,970); org(k,970,1262,1.35,'dad',pose='ch',a=.0) if 0 else 0; k.lay(970,900,1); k.circ(0,-120,58,'#0E0B22',.55); k.poly([(-86,150),(-74,-30),(0,-66),(74,-30),(86,150)],'#0E0B22',.55); k.end(); orangm(k,t,-1,0,0,9); meja4(k,t,4,0,.9); kbub(k,480,380,'Mak, siapa duduk di situ?',spr(t,q,.4),78,-.6,FW,mw=640)
@sc('b',2)
def _(k,g,t,u,L):
    n=L.w('nasi')-.3; a=L.w('lauk')-.1; isi(k,'#2A2348'); basuh(k,540,820,640,WARM,.85,3); k.rr(-1600,1010,4400,2000,0,'#9A6238'); pen(k,[(-1600+i*260,1010) for i in range(18)],1,s=955,w=8); [k.line([(-1500,1100+i*90),(2700,1112+i*90)],'#87522C',5) for i in range(9)]
    fokus(k,t,a,540,940,1.18,.4); pinggan(k,540,1010,3.4,spr(t,n,.4) if t>n else 0,0,t,spr(t,a,.4) if t>a else 0)
    if n-.4<t<n+.5: k.line([(860,560),(660,820)],'#C9D3DF',22); k.ell(640,840,70,44,'#C9D3DF')
    if t>a+.2: [k.line([(540+300*math.cos(q),850+240*math.sin(q)),(540+370*math.cos(q),850+300*math.sin(q))],GO,12) for q in (-2.7,-2.2,-1.57,-.95,-.45)]
@sc('b',3,['2 TAHUN'],(0,),'dua')
def _(k,g,t,u,L):
    q=L.w('dua')-.3; ruang(k,t,.8); n=int(cl((t-L.w('esok')+.3)/2.2)*24); kerusi(k,540); k.c.save(); k.c.translate(-430,0); meja4(k,t,0); pinggan(k,970,1048,1.35,0,1.2,t); k.c.restore()
    for i in range(24):
        if i<max(1,n): x=150+(i%6)*156; y=440+(i//6)*78; k.rr(x-62,y-32,124,64,8,FW); k.rr(x-62,y-32,124,16,6,RED); k.rr(x-62,y-32,124,64,8); k.st(LN,5); pen(k,[(x-20,y+8),(x-4,y+22),(x+24,y-8)],1,s=956,sm=0,col=RED,w=7)
def hujan(k,t,a=.7): [k.line([(x,y),(x-14,y+60)],'#A9C8F0',6,a) for i in range(70) for x,y in [((i*173)%2600-760,((t*1500+i*311)%2300)-420)]]
@sc('b',4)
def _(k,g,t,u,L):
    q=L.w('ketuk')-.1; isi(k,'#1A2248'); goyang(k,t,q,14,.8); fokus(k,t,q,560,800,1.15,.5); lantaig(k,'#121836'); basuh(k,560,880,440,WARM,.35,3); pintu(k,560,1200,2.05,0,WARM,1,None); hujan(k,t,.35) if 0 else 0
    fl=(.5<(u%2.1)<.62); k.lay(150,620,1); k.rr(-130,-170,260,340,10,'#5F78C9' if fl else '#0F1636'); k.c.save(); k.c.new_path(); k.c.rectangle(-130,-170,260,340); k.c.clip(); [k.line([(-120+(i*47)%250,-170+((t*700+i*83)%360)),(-128+(i*47)%250,-130+((t*700+i*83)%360))],'#A9C8F0',6) for i in range(14)]; k.c.restore(); k.rr(-130,-170,260,340,10); k.st(LN,10); k.line([(0,-170),(0,170)],LN,7); k.end()
    [txt(k,x,y,'TOK!',s_,WARM,'D9',a=1.) for i,(x,y,s_) in enumerate(((360,420,96),(640,330,120),(860,460,104))) if t>q+i*.22]
@sc('b',5)
def _(k,g,t,u,L):
    isi(k,'#1A2248'); lantaig(k,'#121836'); q=L.w('dia')-.1; hujan(k,t,.5); fokus(k,t,L.t0,560,720,1.14,.5); basuh(k,560,820,520,WARM,.8,3); k.rr(330,430,460,770,8,'#121B40'); k.c.save(); k.c.new_path(); k.c.rectangle(334,434,452,766); k.c.clip(); hujan(k,t,.9); k.c.restore(); k.rr(330,430,460,770,8); k.st(LN,14)
    org(k,560,1200,1.42,'bro',mood=1 if t<q+.5 else 2,la=(-54,110),ra=(60,-60)); k.lay(440,1140,1.1); k.rr(-60,-70,120,110,16,'#4F6FB0'); k.rr(-60,-70,120,110,16); k.st(LN,8); pen(k,[(-26,-70),(-20,-104),(20,-104),(26,-70)],1,s=957,w=8); k.end()
    org(k,130,1200-40*abs(math.sin(t*8)),1.35,'kid',mood=2,la=(-50,-60),ra=(50,-60)); org(k,960,1200,1.3,'mom',mood=-3 if t<q+.8 else 2,face=-1,la=(-30,-4),ra=(20,-4))
@sc('b',6)
def _(k,g,t,u,L):
    q=L.w('tunjuk')-.3; f=L.w('dah')-.1; ruang(k,t,1.05); fokus(k,t,f,540,960,1.07,1.); kerusi(k,970) if t<q else 0; orangm(k,t,2 if t>q else 1,1 if t<f else 2,1,9)
    org(k,970,1290,1.35,'bro',pose='ch',mood=1 if t<f+.6 else 2,face=-1,la=(-46,66),ra=(46,66)); meja4(k,t,4,1.,1.2*e3(t,q,.5),1.); (hatid(k,820,560,.7*spr(t,f+.5,.5)*(1+.06*math.sin(t*6))) if t>f+.5 else 0); (kbub(k,700,300,'Mak, ada lagi nasi?',spr(t,L.w('mak')-.1,.4),74,.8,FW,mw=640) if t<q+.1 else 0)
# ---------- fake voice
def merah(k,t,c='#3A1028',r=RED,p=1.): isi(k,c); basuh(k,540,800,700+30*math.sin(t*9)*p,r,.55,7)
def gelom(k,x,y,t,w=620,h=120,col=FW,n=26,a=1): [k.rr(x-w/2+i*w/n,y-v/2,w/n*.55,v,6,col,a) for i in range(n) for v in [18+h*abs(math.sin(t*7+i*.9)*math.sin(t*3.1+i*.37))]]
def tidur(k,x,y,z,t): 
    k.lay(x,y,z); k.rr(-420,-170,840,96,20,'#7F9CD0'); k.rr(-420,-170,840,96,20); k.st(LN,9); k.rr(-450,-340,42,340,10,'#8C6B4E'); k.rr(-450,-340,42,340,10); k.st(LN,8); k.rr(410,-240,38,240,10,'#8C6B4E'); k.rr(410,-240,38,240,10); k.st(LN,8); k.rr(-390,-236,220,82,36,FW); k.rr(-390,-236,220,82,36); k.st(LN,7)
    k.circ(-262,-246,66,SK); cr(k,-262,-246,66); k.st(LN,8); pen(k,[(-326,-250),(-316,-300),(-262,-322),(-208,-298),(-198,-252),(-236,-282),(-290,-282),(-326,-250)],1,s=958,fill='#3B2A22'); [k.circ(-262+q,-300,20,'#3B2A22') for q in (-70,70)]; [pen(k,[(-262+q-11,-244),(-262+q,-236),(-262+q+11,-244)],1,w=6,s=959,j=.3) for q in (-24,24)]; pen(k,[(-272,-214),(-262,-209),(-252,-214)],1,w=6,s=960,j=.3)
    b=5*math.sin(t*2); pen(k,[(-186,-170),(-150,-270-b),(60,-296-b),(320,-256-b),(410,-170),(-186,-170)],1,s=961,fill='#C9689A',w=8); k.end()
@sc('c',0,['"MAK, TOLONG!"'],(0,),'tolong')
def _(k,g,t,u,L):
    q=L.w('tolong')-.2; merah(k,t); [ (cr(k,540,800,260+((t*420+i*170)%680)),k.st(FW,8,.5*(1-((t*420+i*170)%680)/680))) for i in range(4)] if t<q else 0; goyang(k,t,L.t0,14,1.1); goyang(k,t,q,18,.9); fokus(k,t,q,540,780,1.12,.3)
    def f(kk): (kk.circ(0,-110,62,'#FFD9B0'),txt(kk,0,-110,':(' if t>q else ':)',64,LN,'D9'),txt(kk,0,0,'Anak',58,LN,'D9')); (gelom(kk,0,100,t,220,110,RED,12) if t>q else (kk.circ(-62,150,36,RED),kk.circ(62,150,36,'#2EB872')))
    telefon(k,540,800,1.75,1,.05*math.sin(t*42)*(t<q)+.02,f)
@sc('c',1)
def _(k,g,t,u,L):
    q=L.w('tidur')-.7; isi(k,'#1D2550'); lantaig(k,'#141A3C'); basuh(k,520,960,480,'#6F86E0',.6,3); org(k,190,1200,1.5,'mom',mood=3 if t<q else 0,ra=(70,-150),look=8) if 0 else 0; fokus(k,t,q,360,960,1.26,.6); tidur(k,560,1200,1.0,t); [txt(k,460+i*64,760-i*76+8*math.sin(t*2+i),'z',70+i*28,FW,'D9',a=cl((t-L.t0-.3-i*.25)/.3)) for i in range(3)]; s=spr(t,q+.6,.35); (k.lay(760,560,s,.08),txt(k,0,0,'?!',240,RED,'D9'),k.end()) if s>0 else 0
@sc('c',2,['SUARA TIRUAN AI'],(0,),'tiruan')
def _(k,g,t,u,L):
    v=L.w('video')-.8; c=L.w('beberapa')-.3; isi(k,'#14183A'); basuh(k,540,760,620,'#7A4BD8',.8,7); telefon(k,270,820,1.15,1,-.05,lambda kk:(kk.rr(-118,-230,236,400,14,'#8CC6EE'),kk.circ(0,-60,54,'#FFD9B0'),[kk.circ(q,-68,7,LN) for q in (-18,18)],pen(kk,[(-20,-40),(0,-24),(20,-40)],1,s=962,w=6),kk.rr(-60,0,120,110,20,'#C9689A'),txt(kk,0,206,'0:03',46,LN,'D9')))
    m=e3(t,c,.8); [k.circ(L2(440,660,((t*1.2+i*.2)%1)),820+26*math.sin(i*2+t*5),12,GO,m) for i in range(5)]
    k.lay(820,820,spr(t,c,.45)) if t>c else 0
    if t>c: k.rr(-150,-190,300,380,40,'#2B2F55'); k.rr(-150,-190,300,380,40); k.st('#B79BFF',8); [k.circ(q,-70,30,'#FF5A5A') for q in (-56,56)]; gelom(k,0,60,t,230,120,'#FF5A5A',12); k.line([(0,-190),(0,-240)],'#B79BFF',10); k.circ(0,-250,18,'#FF5A5A'); k.end()
@sc('c',3)
def _(k,g,t,u,L):
    W_=[(L.w('menangis')-.2,'"Tolong!"',310,330,110,-.06),(L.w('desak')-.2,'"CEPAT!"',760,500,130,.06),(L.w('duit')-.3,'"RM5,000! SEKARANG!"',540,680,82,-.03)]; merah(k,t,'#2C0B20'); [goyang(k,t,q,14,.4) for q,*_ in W_]; q=L.w('sempat')-.3
    [(k.lay(x,y,s,r),k.rr(-tw_(w_,'D9',sz)/2-30,-sz*.62,tw_(w_,'D9',sz)+60,sz*1.24,20,RED if i!=1 else GO),txt(k,0,3,w_,sz,FW if i!=1 else LN,'D9'),k.end()) for i,(q_,w_,x,y,sz,r) in enumerate(W_) for s in [spr(t,q_,.3)] if s>0]
    org(k,540,1330,1.0,'mom',mood=3 if t<q else -3,la=(-34,-20),ra=(34,-20)) 
@sc('c',4,['1  LETAK TELEFON'],(0,),'satu')
def _(k,g,t,u,L):
    a=L.w('letak')-.1; b=L.w('balik')-.3; isi(k,'#0F2E3A'); basuh(k,540,800,620,'#2FA98C',.7,7)
    def f(kk):
        if t<b: (kk.circ(0,-90,60,'#FFD9B0'),txt(kk,0,20,'Penipu?',50,LN,'D9'),kk.circ(0,140,58*(1-.18*(a<t<a+.25)),RED),kk.rr(-34,130,68,20,8,FW))
        else: txt(kk,0,-170,'Kenalan',44,LN,'D9'); kk.rr(-112,-120,224,86,14,'#D8F3E4'); txt(kk,0,-92,'Anak',46,LN,'D9'); txt(kk,0,-54,'nombor lama',30,'#4A5E78','D7'); kk.circ(0,110,62*(1+.06*math.sin(t*9)),'#2EB872'); txt(kk,0,196,'TELEFON',34,LN,'D9')
    goyang(k,t,a+.1,12,.35); telefon(k,540,850,1.65,1,.0,f); (silangb(k,540,850,250,cl((t-a-.2)/.3),RED,34) if a+.2<t<b-.1 else 0)
@sc('c',5,['2  KATA RAHSIA'],(0,),'dua')
def _(k,g,t,u,L):
    q=L.w('sesuatu')-.3; isi(k,'#0F2E3A'); basuh(k,540,820,620,GO,.55,7); lantaig(k,'#0B2029'); org(k,240,1200,1.18,'mom',mood=0 if t<q else 1,ra=(80,-20)); org(k,850,1200,1.25,'kid',mood=0 if t<q else 2,face=-1); kbub(k,400,430,'Nama kucing kita?',spr(t,L.w('tanya')-.1,.35),70,-1,FW,mw=520); kbub(k,770,680 if 0 else 690,'Si Tompok!',spr(t,q,.35),72,1,GRN,'#FFFFFF')
@sc('c',6,['3  TELEFON 997'],(0,),'telefon')
def _(k,g,t,u,L):
    q=L.w('telefon')-.2; f=L.w('dan')-.1; isi(k,'#0F2E3A' if t<f else '#2A2348'); basuh(k,540,820,640,RED if t<f else WARM,.6,7)
    if t<f: s=spr(t,q,.35); goyang(k,t,q+.1,12,.4); (k.lay(540,840,s*(1+.03*math.sin(t*9))),k.rr(-400,-190,800,380,70,FW),k.rr(-400,-190,800,380,70),k.st(LN,12),txt(k,0,8,'997',360,RED,'D9'),k.end()) if s>0 else txt(k,540,840,'RM?',300,FW,'D9')
    else: lantaig(k,'#1C1735'); org(k,330,1200,1.12,'mom',mood=1,ra=(90,60)); org(k,740,1200,1.25,'kid',mood=2,face=-1,la=(-80,20)); k.lay(540,450,spr(t,f+.2,.45)); k.rr(-300,-90,600,180,40,GO); k.rr(-300,-90,600,180,40); k.st(LN,9); txt(k,0,4,'* * * * * *',110,LN,'D9'); k.end()
# ---------- the receipt
def resit(k,x,y,z,rot=0,big=1,gl=0,t=0.,date=0.):
    if z<=0: return
    (basuh(k,x,y,430*z*gl,WARM,.9,3) if gl else 0); k.lay(x,y,z,rot); P_=[(-170,-250),(170,-250)]+[(170-i*34,250+(16 if i%2 else 0)) for i in range(11)]; k.poly([(a+10,b+12) for a,b in P_],'#0C1230',.3); k.poly(P_,'#FFF7E2'); pen(k,P_+[P_[0]],1,s=963,sm=0,w=6); txt(k,0,-200,'KEDAI MAMAK',36,LN,'D9'); txt(k,0,-150,date and '30/12/2015' or '- - / - - / - -',34 if not date else 34+16*cl(date),RED if date else '#8A97AE','D8'); k.line([(-140,-116),(140,-116)],'#B9A98A',5); txt(k,-140,-74,'1 Roti canai',32,LN,'D7','lm'); txt(k,-140,-24,'1 Teh tarik',32,LN,'D7','lm'); k.line([(-140,20),(140,20)],'#B9A98A',5); txt(k,0,110,'RM3',130,RED,'D9'); k.end()
def kotak(k,x,y,z,t):
    k.lay(x,y,z); k.poly([(-300,-40),(300,-40),(340,-330),(-340,-330)],'#7A2436'); pen(k,[(-300,-40),(300,-40),(340,-330),(-340,-330),(-300,-40)],1,s=964,sm=0,w=10); k.rr(-300,-60,600,250,20,'#A8324A'); k.rr(-300,-60,600,250,20); k.st(LN,10); k.rr(-40,30,80,70,12,GO); k.rr(-40,30,80,70,12); k.st(LN,7)
    k.ell(0,-60,290,44,'#5A1526'); [k.ell(q,-76,46,20,GO) for q in (-220,-150,190,240)]; [(k.c.new_path(),k.c.arc(q,-92,40,0,7),k.st('#F2A81D',14)) for q in (-190,205)]; [k.circ(-90+i*18,-72+10*math.sin(i),11,'#FFE48A') for i in range(11)]; k.end()
    [k.line([(x+a-s_,y+b),(x+a+s_,y+b)],'#FFF6C8',6) or k.line([(x+a,y+b-s_),(x+a,y+b+s_)],'#FFF6C8',6) for i,(a,b) in enumerate(((-250,-190),(230,-210),(-120,-140),(290,-90))) for s_ in [max(1,26*abs(math.sin(t*3+i*1.7)))]]
def kedai(k,t):
    P=('#241B45','#4A2D5E'); [k.rr(-1600,-500+i*60,4400,62,0,mix(P[0],P[1],i/28)) for i in range(29)]; [k.circ((i*197)%2400-700,-60+(i*83)%360,4,FW,.6) for i in range(22)]; k.rr(-1600,-1700,4400,1210,0,P[0]); lantaig(k,'#1C1735')
    k.poly([(-300,470),(1380,470),(1300,330),(-220,330)],'#D8533F'); [k.poly([(-300+i*168,470),(-216+i*168,470),(-150+i*152,330),(-226+i*152,330)],FW,.85) for i in range(10)]; pen(k,[(-300,470),(1380,470),(1300,330),(-220,330),(-300,470)],1,s=965,sm=0,w=9); k.rr(270,190,540,120,20,GO); k.rr(270,190,540,120,20); k.st(LN,9); txt(k,540,253,'KEDAI MAMAK',66,LN,'D9')
    for i in range(9): x=-160+i*180; y=560+26*math.sin(i*1.2); basuh(k,x,y,70,WARM,.8,3); k.circ(x,y,17,'#FFF1C4')
    k.line([(-200+i*100,520+30*math.sin(i*.65)) for i in range(16)],LN,5); basuh(k,540,900,560,WARM,.45,3)
def roti(k,x,y,z,n=1):
    k.lay(x,y,z); k.ell(0,8,110,26,LN); k.ell(0,0,102,22,'#C9D3DF'); [ (k.ell(q,-12-abs(q)*.0-i*14,66,19,'#E8B25A'),k.ell(q,-16-i*14,40,9,'#F6CE84')) for i,q in enumerate([-12,10][:1 if n==1 else 2])]; k.end()
def meja2(k): k.poly([(120,1010),(960,1010),(1030,1080),(50,1080)],'#B9743A'); k.rr(50,1078,980,36,8,'#8C5426'); pen(k,[(120,1010),(960,1010),(1030,1080),(1030,1114),(50,1114),(50,1080),(120,1010)],1,s=966,sm=0,w=9); k.rr(500,1114,80,190,8,'#8C5426')
def pasangan(k,ms,mz,la=(-46,70),t=0): org(k,220,1290,1.42,'saf',pose='ch',mood=ms,look=7,la=(-40,70),ra=(60,64)); org(k,860,1290,1.42,'zoy',pose='ch',mood=mz,face=-1,look=-7,la=(-60,64),ra=(40,70))
@sc('d',0,['RESIT RM3'],(0,),'tiga')
def _(k,g,t,u,L):
    q=L.w('jumpa')-.3; z=L.w('tiga')-.3; isi(k,'#2B1636'); sinar(k,540,980,1500,16,.12,GO,t); basuh(k,540,900,600,GO,.6,3); fokus(k,t,z,540,720,1.22,.4); kotak(k,540,1130,1.25,t); m=e3(t,q,.6); resit(k,540,L2(1040,740,m),.95*m,.05*math.sin(t*2),1,.9*m,t) if m>0 else 0
@sc('d',1)
def _(k,g,t,u,L): q=L.w('isteri')-.2; isi(k,'#2B1636'); lantaig(k,'#1B0E26'); basuh(k,540,860,560,GO,.4,3); fokus(k,t,q,800,760,1.2,.5); org(k,270,1200,1.45,'saf',mood=0,ra=(100,-20),look=7); resit(k,270+1.45*112,1200-1.45*392,.42,.1); org(k,830,1200,1.4,'zoy',mood=0 if t<q else 1,face=-1,look=-7); kbub(k,470,330,'Kenapa simpan ini, sama dengan emas?',spr(t,L.t0+.1,.4),66,-.6,FW,mw=640) if t<q+.2 else 0
@sc('d',2,['11 TAHUN LALU'],(0,),'sebelas')
def _(k,g,t,u,L):
    q=L.w('tarikhnya')-.1; m=L.w('malam')-.3; isi(k,'#2B1636'); basuh(k,540,800,620,GO,.6,3)
    if t<m: fokus(k,t,q,540,640,1.22,.6); resit(k,540,800,1.42,-.02,1,0,t,cl((t-q)/.3))
    else: kedai(k,t); fokus(k,t,m,540,800,1.1,.8); pasangan(k,1,1); meja2(k)
@sc('d',3)
def _(k,g,t,u,L):
    o=L.w('pesan')-.2; y=L.w('kenyang')-.9; kedai(k,t); fokus(k,t,o,840,950,1.16,.5) if t<y else fokus(k,t,y,300,880,1.22,.4); pasangan(k,0 if t<o else 1,1); meja2(k); roti(k,L2(300,840,e3(t,o+.5,.6)),1030,1.05*spr(t,o,.35)) if t>o else (k.lay(260,1010,1),[k.circ(q,8,17,'#C9D3DF') for q in (-40,0,40)],k.end()); kbub(k,400,640,'Saya dah kenyang.',spr(t,y,.35),70,-1,FW,mw=520)
@sc('d',4)
def _(k,g,t,u,L):
    q=L.w('perut')-.3; kedai(k,t); goyang(k,t,q,7,1.2); fokus(k,t,q,300,980,1.35,.5); pasangan(k,0 if t<q else 3 if t<q+.9 else 0,0 if t<q else 1); meja2(k); roti(k,840,1030,1.05)
    if t>q: [pen(k,[(300+i*46+8*math.sin(t*20),870+j*12-i*8) for j in range(-4,5)],1,s=967+i,col=GO,w=10) for i in range(3)]; k.lay(520,760,spr(t,q,.3),-.05+.03*math.sin(t*22)); txt(k,0,0,'KRUUUK~',104,GO,'D9'); k.end()
@sc('d',5)
def _(k,g,t,u,L): q=L.w('kahwin')-.4; isi(k,'#2B1636'); basuh(k,540,800,680,'#E8557A',.8,3); sinar(k,540,760,1500,16,.10*cl((t-q)/.4),'#FFC2D0',t); fokus(k,t,q,540,760,1.15,.4); org(k,540,1330,2.05,'zoy',mood=1 if t<q else 2,ra=(40,-10),la=(-46,110)); [hatid(k,x,y-26*math.sin(t*1.6+i),z*spr(t,q+i*.12,.45)) for i,(x,y,z) in enumerate(((160,560,.7),(910,520,.85),(860,820,.5),(190,860,.45)))] if t>q else 0
@sc('d',6,['DIA PESAN DUA'],(0,),'dua')
def _(k,g,t,u,L):
    o=L.w('dua')-.2; f=L.w('dan')-.1; kedai(k,t); fokus(k,t,f,300,860,1.25,.5); pasangan(k,1 if t<f else 1,1 if t<f+.9 else 2); meja2(k); (roti(k,330,1030,1.05*spr(t,o,.35),2),roti(k,770,1030,1.05*spr(t,o+.15,.35),2)) if t>o else 0; kbub(k,400,640,'Saya dah kenyang.',spr(t,L.w('kenyang')-.9,.35),70,-1,FW,mw=520); (hatid(k,560,880,.42*spr(t,f+.3,.5)*(1+.06*math.sin(t*6))) if t>f+.3 else 0)
# ---------- covers, sounds
class _S:
    def __init__(s,**m): s.m=m; s.t0=0; s.e=99; s.id=('a',0)
    def w(s,x,n=0): return s.m.get(x,0.)
def _k1(k,g): dapur(k,1.); basuh(k,560,900,640,'#FFF0B8',.9,5); peti(k,590,1290,1.10,1.,1); org(k,200,1290,1.45,'saf',mood=1,ra=(110,-20),look=6)
def _k2(k,g): ruang(k,1.,1.); kerusi(k,970); orangm(k,1.,-1,0,0,9); meja4(k,1.,4,0,1.3)
def _k3(k,g): SC['c',0](k,g,1.,1.,_S(tolong=.2))
def _k4(k,g): isi(k,'#2B1636'); sinar(k,540,980,1500,16,.14,GO,1.); basuh(k,540,960,600,GO,.6,3); kotak(k,540,1290,1.2,1.); resit(k,540,900,1.0,.05,1,.9,1.)
KU.update(p8c1=_k1,p8c2=_k2,p8c3=_k3,p8c4=_k4); CNT={'p8c1','p8c2','p8c3','p8c4'}
SFX={('a',0):[('click','telefon',0,()),('drop','dalam',0,())],('a',1):[('pop','siapa',0,())],('a',3):[('click','ambil',0,()),('shim','laluan',0,())],('a',4):[('imp','cuma',0,(.5,))],('a',5):[('imp','dan',0,(.8,))],('a',6):[('shim','ayah',0,())],('b',0):[('click','tiga',0,()),('imp','empat',0,(.7,))],('b',1):[('swell','siapa',0,(1.4,98))],('b',2):[('pop','lauk',0,())],('b',4):[('imp','ketuk',0,(.8,)),('click','ketuk',0,())],('b',5):[('shim','abang',0,())],('b',6):[('shim','dah',0,())],('c',0):[('ding','telefon',0,()),('imp','tolong',0,(.8,))],('c',1):[('swell','tidur',0,(1.4,98))],('c',2):[('err','tiruan',0,())],('c',3):[('pop','menangis',0,()),('pop','desak',0,()),('err','duit',0,())],('c',4):[('ding','satu',0,()),('drop','letak',0,())],('c',5):[('ding','dua',0,()),('pop','sesuatu',0,())],('c',6):[('ding','tiga',0,()),('imp','telefon',0,(.7,))],('d',0):[('shim','jumpa',0,()),('imp','tiga',0,(.6,))],('d',2):[('click','tarikhnya',0,())],('d',3):[('pop','kenyang',0,())],('d',4):[('drop','perut',0,())],('d',5):[('shim','kahwin',0,())],('d',6):[('ding','dua',0,()),('pop','kenyang',0,())]}
OZS={}
