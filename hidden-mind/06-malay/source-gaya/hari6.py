# style "garis": hand-drawn white lines on black, one gold light. my31 "Kamu sedang dibina" (our own girl character)
from hari5 import *
from hari3 import STY,VID as V3
GO='#FFC94D'; TT=[0.]
STY['garis']=dict(fg=WH,acc=GO,btn=('#FFC94D','#C97A12'),bg=lambda k,g,t:(gbgk(k,g,t),emit(k,g)))
def gbgk(k,g,t,a=.16,x=W/2,y=760):
    k.c.rectangle(0,0,W,H); k.f('#050608'); g.glow(x,y,620,'#8FA6C8',a)
    for i in range(26): r=random.Random(i); xx=(r.random()*W+t*(6+8*r.random()))%W; yy=(r.random()*H-t*(10+14*r.random()))%H; k.circ(xx,yy,1.4+1.8*r.random(),WH,.10+.12*r.random())
def crv(p,n=9):
    if len(p)<3: a,b=p; m=max(2,int(math.dist(a,b)/22)); return [(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m+1)]
    q=[p[0]]+list(p)+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for j in range(n): t=j/n; o.append(tuple(.5*(2*b[z]+(c[z]-a[z])*t+(2*a[z]-5*b[z]+4*c[z]-d[z])*t*t+(3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in (0,1)))
    return o+[p[-1]]
def pen(k,p,u=1,w=7,col=WH,a=1,s=0,j=1.7,sm=1,fill=None):
    """one hand-drawn stroke: slight wobble that changes 7 times a second, u = part already drawn"""
    if u<=0 or a<=0: return
    q=crv(p) if sm else [z for m,n in zip(p,p[1:]) for z in crv([m,n])]
    if fill and u>=1: k.poly(q,fill,1)
    r=random.Random(s*997+int(TT[0]*7)*31+len(q)); f1,f2=r.random()*6,r.random()*6
    q=[(x+j*math.sin(i*.55+f1),y+j*math.sin(i*.47+f2)) for i,(x,y) in enumerate(q)]
    if u<1: q=q[:max(2,int(len(q)*u))]
    k.line(q,col,w,a)
def ring_(k,x,y,rx,ry=None,u=1,**z): ry=ry or rx; pen(k,[(x+rx*math.cos(i*.3927-1.5),y+ry*math.sin(i*.3927-1.5)) for i in range(17)],u,**z)
def L2(a,b,t): return a+(b-a)*t
def girl(k,x,y,s=1.,la=(-62,120),ra=(62,120),ll=(-26,0),rl=(26,0),face=1,mood=0,u=1,rot=0,squat=0,a=1,w=7,look=0,col=WH,pig=1):
    """little girl with two pigtails; feet at (x,y). hands relative to the shoulders, feet relative to the ground point"""
    if u<=0 or a<=0: return
    k.lay(x,y,s,rot); hy=-150+squat; sh=hy-120; hd=sh-78; kw=dict(w=w,a=a,col=col)
    for sg,(fx,fy) in ((-1,ll),(1,rl)):
        hx=sg*22; kx=(hx+fx)/2+face*squat*.45+(6*face); ky=(hy+fy)/2-squat*.30; pen(k,[(hx,hy),(kx,ky),(fx,fy)],u,s=sg+3,**kw); pen(k,[(fx,fy),(fx+face*24,fy+1)],u,s=sg+6,**kw)
    pen(k,[(-24,sh),(-58,hy+22),(58,hy+22),(24,sh),(-24,sh)],u,s=9,sm=0,fill='#050608',**kw)
    for sg,(hx,hy_) in ((-1,la),(1,ra)):
        sx=sg*24; d=math.hypot(hx,hy_)+.01; b=sg*max(0,1-d/150)*46+sg*8; mx=sx+hx/2-hy_/d*b*(-1 if hy_<0 else 1)*-1*0+b; pen(k,[(sx,sh+8),(mx,sh+8+hy_/2),(sx+hx,sh+8+hy_)],u,s=sg+12,**kw)
    if not pig: [pen(k,[(sg*40,hd-44),(sg*68,hd+10),(sg*60,hd+74),(sg*74,hd+104)],u,s=sg+20,**kw) for sg in (-1,1)]
    for sg in (-1,1) if pig else (): pen(k,[(sg*46,hd-18),(sg*88,hd-34),(sg*104,hd+10),(sg*92,hd+52)],u,s=sg+20,**kw); k.circ(sg*50,hd-20,8,GO,a) if u>=1 else 0
    k.circ(0,hd,58,'#050608',a); ring_(k,0,hd,58,u=u,s=30,**kw); pen(k,[(-50,hd-26),(-18,hd-22),(6,hd-44),(30,hd-24),(51,hd-24)],u,s=31,**kw)
    if u>.8:
        o=face*12+look; bl=(TT[0]%3.1)<.13
        for sg in (-1,1):
            if mood==2 or bl: pen(k,[(o+sg*20-9,hd+4),(o+sg*20,hd+(12 if mood!=2 else -4)),(o+sg*20+9,hd+4)],1,s=33,w=5,j=.5,a=a,col=col)
            else: k.circ(o+sg*20,hd+4,6.5,col,a)
        c={0:0,1:9,2:14,-1:-10}[mood]; pen(k,[(o-15,hd+28),(o,hd+28+c),(o+15,hd+28)],1,s=34,w=5,j=.5,a=a,col=col)
    k.end()
def cloud_(k,x,y,z,u=1,a=1,fill='#050608',w=7):
    P=[(-190,40),(-215,-10),(-165,-60),(-120,-62),(-90,-125),(-10,-140),(50,-95),(110,-110),(165,-65),(160,-30),(215,0),(190,42),(90,50),(-60,50),(-190,40)]
    pen(k,[(x+p*z,y+q*z) for p,q in P],u,w=w,a=a,s=41,fill=fill if a>.7 else None)
def rain(k,t,x0,x1,y0,y1,n=34,a=.8,sl=.14,skip=None):
    for i in range(n):
        r=random.Random(i+5); p=(r.random()+t*(1.3+.5*r.random()))%1; x=x0+r.random()*(x1-x0); y=y0+p*(y1-y0); l=34+26*r.random()
        if skip and skip(x,y): continue
        k.line([(x,y),(x-l*sl,y+l)],WH,3.2,a*(.35+.5*r.random())*min(1,(1-p)*6))
def ground(k,y,u=1,x0=70,x1=W-70,a=.9): pen(k,[(L2(x0,x1,i/8),y+5*math.sin(i*2.1)) for i in range(9)],u,w=6,a=a,s=50)
def rays(k,x,y,r0,r1,u,n=18,col=GO,a=.8,t=0):
    for i in range(n): an=i*2*math.pi/n+t*.10; q=r1*(.82+.18*(i%2)); k.line([(x+r0*math.cos(an),y+r0*math.sin(an)),(x+L2(r0,q,u)*math.cos(an),y+L2(r0,q,u)*math.sin(an))],col,5,a*u)
def cat_(k,x,y,s,u=1):
    k.lay(x,y,s); pen(k,[(-46,0),(-58,-52),(-30,-92),(30,-92),(58,-52),(46,0),(-46,0)],u,w=6,s=60,fill='#050608'); k.circ(0,-120,42,'#050608'); pen(k,[(-40,-108),(-42,-172),(-16,-156),(16,-156),(42,-172),(40,-108),(18,-82),(-18,-82),(-40,-108)],u,w=6,s=61,sm=0)
    if u>.8: k.circ(-15,-122,5,WH); k.circ(15,-122,5,WH); pen(k,[(-8,-106),(0,-101),(8,-106)],1,w=4,s=62,j=.4)
    pen(k,[(50,-14),(92,-22),(100,-64+8*math.sin(TT[0]*3))],u,w=6,s=63); k.end()
def umb(k,x,y,s,u=1):
    k.lay(x,y,s); pen(k,[(0,0),(0,-250)],u,w=7,s=70); P=[(-190,-215),(-150,-310),(0,-370),(150,-310),(190,-215),(127,-238),(63,-215),(0,-238),(-63,-215),(-127,-238),(-190,-215)]
    pen(k,P,u,w=7,s=71,col=GO,fill='#1A1406'); [pen(k,[(0,-370),(d*.7,-300),(d,-215)],u,w=4,s=72,col=GO,a=.7) for d in (-63,63)]; k.end()
def hook(k,g,t,u=1,cv=0):
    ground(k,1190); cloud_(k,W/2-20,470,1.35,u) if not cv else 0; s=lambda x,y:(560<x<960 and y>880) or y>1180
    rain(k,t,200,900,540,1200,46,.9*u,skip=s); girl(k,430,1190,1.15,la=(-50,118),ra=(150,26),mood=0 if u<1 else 1,u=u,look=8); umb(k,760,1200,1.02,u) ; cat_(k,770,1190,.95,u); g.glow(765,980,260,GO,.30*u)
def gift(k,x,y,s,u=1):
    k.lay(x,y,s); pen(k,[(-190,0),(-190,-250),(190,-250),(190,0),(-190,0)],u,w=8,s=80,sm=0,fill='#050608',col=GO); pen(k,[(-215,-250),(-215,-330),(215,-330),(215,-250),(-215,-250)],u,w=8,s=81,sm=0,fill='#050608',col=GO)
    pen(k,[(0,0),(0,-330)],u,w=8,s=82,col=GO); pen(k,[(0,-330),(-110,-430),(-140,-350),(0,-330),(140,-350),(110,-430),(0,-330)],u,w=8,s=83,col=GO); k.end()
def heart(sg): return [(0,-70),(sg*40,-130),(sg*110,-140),(sg*160,-80),(sg*145,0),(sg*80,85),(0,160)]
ZZ=[(0,-70),(-30,-30),(26,10),(-22,55),(18,100),(0,160)]
STO=[(-62,20),(-54,-40),(0,-66),(56,-44),(66,14),(30,52),(-34,50),(-62,20)]
def stone(k,x,y,s,r=0,col=WH,u=1): k.lay(x,y,s,r); pen(k,STO,u,w=7,s=90,fill='#050608',col=col); pen(k,[(-20,-30),(6,-12),(-4,14)],u,w=4,s=91,col=col,a=.6); k.end()
def step(i): return 150+i*150,1200-i*92
def stairs(k,n,t0=None,t=0,col=GO):
    for i in range(6):
        u=1 if t0 is None else e3(t,t0+i*.16,.4)
        if i<n and u>0: x,y=step(i); y+=-(1-u)*160; pen(k,[(x-75,y),(x+75,y),(x+75,y+92),(x-75,y+92),(x-75,y)],u,w=7,s=100+i,sm=0,col=col)
def my31(k,g,t,D):
    TT[0]=t; b=D.sen(t); u=t-D.B[b]; c=(D.B[b+1] if b+1<len(D.B) else D.end)-t; w=D.w; gbgk(k,g,t); en=lambda d=.55,a=0:e3(u,a,d)
    if b==0:
        hook(k,g,t+1,1); q=w('diuji')-.1
        if t>q: f=max(0,1-(t-q)/.22)+max(0,1-abs(t-q-.36)/.12)*.7; k.c.rectangle(0,0,W,H); k.f(WH,.30*min(1,f)); pen(k,[(300,560),(250,690),(320,690),(262,830)],io(t,q,.14),w=10,col=GO,s=7,sm=0,a=1-cl((t-q-1.)/.4))
    elif b==1:
        q=w('Dia')-.1; r=w('berdiri')-.15; z=w('walaupun')-.1
        if t<q:
            n=en(.8,.1); g.glow(W/2+130,560,520,GO,.45*n); rays(k,W/2+130,570,300,560,e3(u,w('besar')-D.B[b]-.2,.6),20,t=t); gift(k,W/2+130,750+8*math.sin(t*2),1.05,n); pen(k,[(150,1190),(380,1110),(560,960),(700,790)],en(.9,.2),w=4,a=.5,s=8); girl(k,240,1200,.80,ra=(74,-78),mood=1,look=8); ground(k,1200)
        else:
            m=io(t,r-.25,.75); d=1-io(t,z,.7)*.45; ground(k,1200,1); up=cl((t-q)/.6); 
            if up<1: gift(k,W/2+130,750-900*up**2,1.05)
            g.glow(W/2,1010,380,GO,.10+.24*m); hop=abs(math.sin(cl((t-r)/.6)*math.pi))*0
            girl(k,W/2,1200-hop,1.45*d,la=(-70+10*m,L2(40,110,m)),ra=(70-10*m,L2(40,110,m)),squat=(1-m)*84,ll=(-44+14*m,0),rl=(44-14*m,0),mood=-1 if m<.5 else 0)
            if m>.9: pen(k,[(W/2-130*d,860),(W/2-170*d,820)],1,w=5,col=GO,s=3); pen(k,[(W/2+130*d,860),(W/2+170*d,820)],1,w=5,col=GO,s=4)
    elif b==2:
        q=w('hilang')-.15; m=cl((t-q)/1.1); ground(k,1200); n=en(.7); A=[[(330,1160),(330,900),(400,880),(400,1040),(720,1040),(720,880),(790,900),(790,1160),(330,1160)],[(400,900),(410,660),(560,610),(710,660),(720,900)],[(400,1040),(560,1015),(720,1040)],[(360,1160),(350,1200)],[(760,1160),(770,1200)],[(470,700),(560,680),(650,700)]]
        for i,p in enumerate(A):
            if m<=0: pen(k,p,n,w=8,s=110+i,sm=i not in(0,3,4))
            else:
                for j,(x,y) in enumerate(crv(p,7) if i not in(0,3,4) else [z for a_,b_ in zip(p,p[1:]) for z in crv([a_,b_])]): r=random.Random(i*99+j); v=cl(m*1.7-r.random()*.7); k.circ(x+v*(r.random()-.3)*260,y-v*v*(200+300*r.random()),4.2*(1-.5*v),GO if j%7==0 else WH,1-v)
        if m<.35: girl(k,560,1185,1.0,la=(-92,44),ra=(92,44),ll=(-30,-46),rl=(30,-46),squat=0,mood=2,u=n)
        else: v=e3(m,.35,.5); girl(k,560,1200,1.0,la=(-64,L2(60,112,v)),ra=(64,L2(60,112,v)),squat=60*(1-v)+4,mood=-1)
        g.glow(560,900,330,GO,.25*(1-m))
    elif b==3:
        q=w('tak',1)-.15; n=en(.7); m=cl((t-q)/.9); ground(k,1200)
        for sg in (-1,1):
            k.lay(W/2+100+sg*190*io(m,0,1)*1.0,760+250*m*m,1,sg*.55*m); a=1-cl((m-.8)/.2); P=[(0,-230),(sg*300,-230),(sg*300,230),(0,230)]; Z=[(0,230),(14,140),(-16,70),(14,0),(-14,-80),(10,-150),(0,-230)]
            pen(k,P,n,w=7,s=120+sg,sm=0,a=a,fill='#080B12'); pen(k,Z,1,w=5,s=122,sm=0,a=a) if m>0 else 0
            pen(k,[(0,-150),(sg*150,-40),(sg*120,-40),(sg*120,150),(0,150)],e3(u,.25,.7),w=7,s=123+sg,sm=0,col=GO,a=a); pen(k,[(sg*30,20),(sg*88,20),(sg*88,78),(sg*30,78),(sg*30,20)],e3(u,.5,.5),w=5,s=125+sg,sm=0,col=GO,a=a); k.end()
        girl(k,170,1200,.85,la=(-46,100),ra=(L2(80,50,m),L2(-60,104,m)),mood=1 if m<.2 else -1,look=8)
    elif b==4:
        m=io(t,w('marah')-.35,1.1); g.glow(W/2,560,560,GO,.5*m); k.circ(W/2,560,118*m+.1,'#050608'); ring_(k,W/2,560,118,u=m,w=9,col=GO,s=130); rays(k,W/2,560,150,310,m,16,t=t)
        cloud_(k,W/2-60-330*m,540,1.45,en(.5)); cloud_(k,W/2+120+330*m,625,1.15,en(.5)); rain(k,t,240,860,680,1190,26,.8*(1-m)); girl(k,W/2,1200,1.05,la=(-60,112),ra=(L2(62,60,m),L2(110,-96,m)),mood=1 if m>.4 else 0); ground(k,1200)
    elif b==5:
        n=io(t,D.B[b]+.1,1.7); sw=math.sin(t*3.2)*.10*(1.2-n)+.05; ground(k,1200); rain(k,t,120,620,420,1190,24,.55,.3); hh=560*n
        P=[(620+sw*hh*(i/8)**1.8,1200-hh*i/8) for i in range(9)]; pen(k,P,1,w=9,s=140) if n>.03 else k.circ(620,1196,9,GO)
        for i in range(2,8):
            v=e3(n,i/9,.16); x,y=P[i]; sg=(-1)**i; l=(120-i*7)*v; pen(k,[(x,y),(x+sg*l*.5,y-l*.55),(x+sg*l,y-l*.38),(x+sg*l*.6,y+l*.02),(x,y)],1,w=6,s=141+i,col=GO,fill='#1A1406') if v>.05 else 0
        if n>.92: x,y=P[8]; [ring_(k,x+34*math.cos(i*1.257),y-10+34*math.sin(i*1.257),20,w=5,col=GO,s=150+i) for i in range(5)]
        g.glow(620,1200-hh,300,GO,.35*n); girl(k,270,1200,.95,ra=(120,30),la=(-50,112),mood=1,look=10); k.lay(415,995,1,.32); pen(k,[(-60,-34),(-60,40),(50,40),(50,-34),(-60,-34)],1,w=6,s=160,sm=0,fill='#050608'); pen(k,[(50,24),(104,-34),(118,-22)],1,w=6,s=161); k.end()
        for i in range(7): p=(t*1.7+i/7)%1; k.circ(530+60*p,975+215*p*p,5,'#BFD8FF',.9*(1-p*.4))
    elif b==6:
        q=w('buat')-.15; m=io(t,q,.7); wl=t*7*(1-m); x=L2(330,560,cl(u/(q-D.B[b]+.01))); ground(k,1200); g.glow(560,700,460,GO,.42*m); 
        y=L2(1200-150-120-70,1200-452,m)
        girl(k,x,1200,1.15,la=(L2(-40,-70,m),L2(-84,-150,m)),ra=(L2(40,70,m),L2(-84,-150,m)),ll=(-30+34*math.sin(wl)*(1-m),-14*max(0,math.cos(wl))*(1-m)),rl=(30-34*math.sin(wl)*(1-m),-14*max(0,-math.cos(wl))*(1-m)),squat=(1-m)*56,mood=-1 if m<.5 else 1)
        dy=L2(-352,-520,m); [stone(k,x+dx*1.0+(3*math.sin(t*9+dx) if m<.9 else 0),1200+dy*1.15+y_,z,r) for dx,y_,z,r in ((-74,0,1.05,.2),(70,6,1.0,-.3),(0,-92,.95,.1))]
        if t>w('esok')-.2: rays(k,560,560,240,400,e3(t,w('esok')-.2,.5),18,t=t)
    elif b==7:
        n=en(.5); k.lay(W/2,800,1,-.05+.03*math.sin(t*5)); pen(k,[(-230,-250),(230,-250),(230,260),(-230,260),(-230,-250)],n,w=8,s=170,sm=0,fill='#050608'); pen(k,[(-230,-150),(230,-150)],n,w=8,s=171); [pen(k,[(x,-290),(x,-215)],n,w=9,s=172) for x in (-120,120)]
        cloud_(k,0,20,.72,n); [k.line([(x,80+((t*160+x*3)%120)),(x-8,118+((t*160+x*3)%120))],WH,4,.8) for x in (-90,-30,30,90)]; X=e3(u,.35,.3); pen(k,[(-190,-110),(190,220)],X,w=12,s=173,col='#FF6B5E'); pen(k,[(190,-110),(-190,220)],e3(u,.5,.3),w=12,s=174,col='#FF6B5E'); k.end()
    elif b==8:
        v=io(t,w('pergi')-.55,1.9); ground(k,1200); girl(k,350,1200,1.1,ra=(L2(84,96,v),L2(60,10,v)),mood=-1 if v>.1 else 1,look=8); x=L2(640,1000,v); wl=t*8*(v>0); k.lay(x,1200,1-.12*v); o=1-.75*v
        ring_(k,0,-348,58,w=7,s=180,a=o); pen(k,[(-46,-380),(-10,-412),(40,-396),(56,-360)],1,w=7,a=o,s=181); pen(k,[(-34,-280),(34,-280),(34,-140),(-34,-140),(-34,-280)],1,w=7,a=o,s=182,sm=0); pen(k,[(-34,-265),(L2(-150,-60,v),L2(-210,-150,v))],1,w=7,a=o,s=183); pen(k,[(34,-265),(66,-150)],1,w=7,a=o,s=184)
        for sg in (-1,1): d=30*math.sin(wl)*sg; pen(k,[(sg*16,-140),(sg*18+d*.5,-70),(sg*20+d,0)],1,w=7,a=o,s=185+sg)
        k.end()
    elif b==9:
        m=e3(t,w('pecah')-.12,.45); pu=1+.05*math.sin(t*9)*(1-m); g.glow(W/2,820,360,'#FF6B5E',.30*(1-.6*m))
        for sg in (-1,1): k.lay(W/2+sg*62*m,820+20*m,1.75*pu,sg*.20*m); pen(k,heart(sg),en(.4),w=5.5,s=190+sg); pen(k,ZZ,1,w=5,s=192,sm=0) if m>0 else 0; k.end()
    elif b==10:
        m=io(t,D.B[b]+.05,.9); n=e3(t,w('sedikit')-.15,.7); n2=e3(t,w('demi')-.1,.8); k_=1+.03*math.sin(t*4); g.glow(W/2,820,470,GO,.15+.45*n2)
        for sg in (-1,1): k.lay(W/2+sg*62*(1-m),820+20*(1-m),1.75*k_,sg*.20*(1-m)); pen(k,heart(sg),1,w=5.5,s=190+sg); pen(k,ZZ,1,w=5,s=192,sm=0,a=1-n) if n<1 else 0; k.end()
        k.lay(W/2,820,1.75*k_); pen(k,ZZ,n,w=8,s=193,sm=0,col=GO); [pen(k,p,n2,w=5.5,s=194+i,sm=0,col=GO) for i,p in enumerate(([(26,10),(80,-20),(118,-80)],[(-30,-30),(-84,-44),(-120,-100)],[(-22,55),(-74,40),(-112,34)],[(18,100),(50,70),(92,62)]))]; k.end(); rays(k,W/2,840,330,430,n2,22,t=t,a=.6)
    elif b==11:
        ground(k,1292,1,40,1040); stairs(k,6,D.B[b]-.1,t); p=min(4.99,max(0,(u-.25)*2.6)); i=int(p); f=p-i; x0,y0=step(i); x1,y1=step(min(5,i+1)); x=L2(x0,x1,f); y=L2(y0,y1,min(1,f*1.6))-26*math.sin(f*math.pi); wl=t*11; g.glow(900,560,460,GO,.45); rays(k,920,520,110,210,en(.7),16,t=t); ring_(k,920,520,84,u=en(.7),w=8,col=GO,s=200)
        girl(k,x,y,.86,la=(-70,60+30*math.sin(wl)),ra=(72,56-30*math.sin(wl)),ll=(-24+22*math.sin(wl),0),rl=(24-22*math.sin(wl),0),mood=1)
    elif b==12:
        q=w('jatuh')+.02; m=io(t,q,.62); an=math.pi*(1-m); g.glow(W/2,L2(1000,600,m),420,GO,.5*m); v=(t*900)
        for i in range(16): r=random.Random(i); x=120+r.random()*840; y=(r.random()*1500+ v)%1300+250; k.line([(x,y),(x,y+90+80*r.random())],GO if m>.5 else WH,4,.45) if abs(x-W/2)>150 else 0
        k.lay(W/2,820,1.25,an); girl(k,0,190,1.,la=(-78,-84),ra=(78,-104),ll=(-34,-6),rl=(30,-34),mood=2 if m>.5 else -1); pen(k,[(-24,-85),(-88-14*math.sin(t*12),30),(-54,120+10*math.sin(t*9)),(-10,20)],1,w=6,col=GO,s=210); k.end()
    else:
        n=en(.9); g.glow(W/2,520,620,GO,.6*n); rays(k,W/2,600,250,620,n,26,t=t,a=.55); ground(k,1280,1,40,1040)
        for r in range(5):
            y=1280-(r+1)*76; N=6-r
            for i in range(N): v=e3(u,(r*N+i)*.018,.3); x=W/2+(i-(N-1)/2)*132; pen(k,[(x-62,y-(1-v)*90),(x+62,y-(1-v)*90),(x+62,y+70-(1-v)*90),(x-62,y+70-(1-v)*90),(x-62,y-(1-v)*90)],v,w=6,s=220+r*7+i,sm=0,col=GO,fill='#0B0903') if v>0 else 0
        girl(k,W/2,900,1.0,la=(-84,-112),ra=(84,-112),mood=2)
def cv31(k,g):
    TT[0]=1; gbgk(k,g,1.); hook(k,g,1.4,1,1); emit(k,g); k.c.rectangle(0,0,W,H); k.f('#000000',.12); headl(k,['KENAPA','ORANG BAIK','SELALU DIUJI?'],470,'garis',172,(2,))
_m31=my31
def my31g(k,g,t,D): _m31(k,g,t,D); emit(k,g)
V6=dict(my31=dict(st='garis',cv=cv31,fn=my31g,q=['KAMU SEDANG','DIBINA'],mu='shafin_sad_piano',sfx=lambda D:[(D.w('diuji')-.1,'imp',.8),(X_(D,'Sebelum')+.05,'shim',.8),(D.w('besar')-.2,'swell',1.4,98),(D.w('Dia')-.1,'whoosh',.5),(D.w('berdiri')-.1,'pop',.8),(D.w('hilang')-.15,'whoosh',.8),(X_(D,'Rancangan')+.2,'pop'),(D.w('tak',1)-.15,'whoosh'),(D.w('marah')-.3,'shim'),(D.w('melatih')-.5,'swell',1.6,131),(D.w('buat')-.1,'imp',.5),(D.w('esok')-.2,'shim'),(D.w('teruk')-.1,'err'),(D.w('pergi')-.4,'swell',1.3,73),(D.w('pecah')-.12,'imp',.8),(D.w('sedikit')-.15,'ding',.8),(D.w('demi')-.1,'ding',1.)]+[(X_(D,'Jadi')+.2+i*.3,'pop',.8+.07*i) for i in range(5)]+[(D.w('jatuh'),'whoosh',.6),(D.w('dibina')-.3,'shim',1.1),(D.w('dibina'),'imp',.4)]))
VID={**V3,**V6}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet(v,VID,32) if m=='sh' else render(v,VID))
