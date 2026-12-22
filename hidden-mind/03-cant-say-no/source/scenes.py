from ext import *
GRN='#3FA877';PNK='#E86A9A';BRN='#8C6A4A';PUR='#8B6FD6';TEA='#4CC3E8'
def bil(k,x,y=None,s=None,**a): k.ell(x,(y or k.F)+2,110*(s or k.z),14*(s or k.z),'#000000',.25); k.man(x,y or k.F,s or k.z,**a)
def zoya(k,x,**a): bil(k,x,s=k.z*.94,shirt=PNK,hair='zoya',pants='#5A2E58',**a)
def fr(k,x,**a): a.setdefault('hair','cap'); a.setdefault('shirt',GRN); bil(k,x,**a)
def rah(k,x,**a): bil(k,x,s=k.z*.97,shirt=BRN,hair='old',pants='#4B4A5E',**a)
def title(n,txt,hl,art):
    def f(k,t):
        G=['','#C2572B','#2747A8','#A82742','#1F6E8C','#5B3BB0'][n]; k.neural(t,g=G)
        if k.v: ax,ay=k.W/2,k.F; tx,ty=k.W/2,k.H*.215
        else: ax,ay=k.W*.235,k.F; tx,ty=k.W*.71,k.H*.44
        art(k,t,ax,ay); k.pill(tx,ty-(210 if not k.v else 150),f'SIGN {n}',58 if not k.v else 62,pop(t,.05)); k.big(tx,ty+30,txt,88 if not k.v else 78,pop(t,.35),hl,mw=k.W*(.47 if not k.v else .86))
    return f
def a1(k,t,x,y): bil(k,x,y,mood='shock' if t<1 else 'happy',lh=(-140,-500),rh=(140,-500+math.sin(t*9)*14)); k.bub(x+(200 if not k.v else 250),y-(800 if not k.v else 740)*k.z*.86,'YES!',pop(t,.9),-1,70,YE)
def a2(k,t,x,y):
    door(k,x-90,y,t); k.man(x+(230 if not k.v else 250),y+40,k.z*.62,lh=(-62,-300),rh=(-20,-322),mood='worry',look=(-1,-.5),front='both',hair='boy',shirt=TEA,lf=(-34,0),rf=(34,0))
def door(k,x,y,t,sh=1):
    dh=640 if not k.v else 720; dw=dh*.5; k.glow(x,y-dh/2,dh*.9,YE,.4); k.rr(x-dw/2-22,y-dh-22,dw+44,dh+22,14,'#3A2A1E'); k.grad(x-dw/2,y-dh,dw,dh,'#FFF1B0','#FFC933'); k.poly([(x-dw/2,y),(x+dw/2,y),(x+dw*1.2,y+170),(x-dw*.8,y+170)],'#FFD75A',.33)
    if sh:
        k.lay(x,y,dh/640*(.72+.28*ez(t,0,2.6)),math.sin(t*2.6)*.018)
        for sx in(-1,1): k.line([(sx*34,-250),(sx*46,-20)],'#241832',62)
        k.rr(-104,-470,208,260,60,'#241832'); k.line([(-90,-420),(-128,-250)],'#241832',52); k.line([(90,-420),(128,-250)],'#241832',52); k.circ(0,-530,68,'#241832'); k.end()
def a3(k,t,x,y):
    bil(k,x,y,mood='happy',lh=(-130,-330),rh=(120,-460)); k.glow(x,y-330*k.z,190*k.z,RED,.5+.3*math.sin(t*6)); k.lay(x,y-318*k.z,k.z*.5*(1+.05*math.sin(t*12))); k.circ(0,0,120,'#7A1420'); k.head(0,0,96,'angry',(0,0),'safin'); k.end()
def a4(k,t,x,y):
    bil(k,x,y,mood='tired',look=(0,-.3)); 
    for i,(dx,dy) in enumerate(((-250,-560),(250,-600),(-270,-330),(275,-360))):
        q=pop(t,.2+i*.35); px,py=x+dx*(1 if k.v else 1.05),y+dy*(1.1 if k.v else 1); k.lay(px+math.sin(t*50+i)*4,py,q); k.rr(-42,-70,84,140,18,'#0A1026'); k.rr(-34,-60,68,120,12,['#37D67A',CY,YE,PNK][i]); k.text(0,0,'!',64,WH); k.end()
def a5(k,t,x,y):
    bil(k,x,y,mood='worry',look=(1,0)); 
    for i in range(3): kx=x+(210+i*85+t*18)*(1 if k.v else 1.1); k.man(kx,y-12,k.z*(.62-.08*i),mood='calm',hair=['cap','side','curly'][i],shirt=[GRN,PUR,TEA][i])
def stairs(k,t,happy=0,fr2=0):
    k.neural(t); v,W,H=k.v,k.W,k.H; sw=W/6.2 if not v else W/4.3; shh=H*.078 if not v else H*.05; base=H*.99 if not v else H*.80
    if v: k.grad(0,base,W,H-base,'#101C47','#060C22')
    for i in range(9): x=-sw*.6+i*sw; y=base-(i+1)*shh; k.grad(x,y,sw+2,H-y,'#2C4287','#101C47'); k.rr(x-6,y-6,sw+12,16,8,'#5C7BD6')
    px=-sw*.6+2.62*sw; py=base-3*shh; s=.92 if not v else 1.15; b=abs(math.sin(t*3.6))*9; w=math.sin(t*3.6)*.035
    k.man(px,py-4,s,lh=(-128,-560-b),rh=(150,-590-b),lf=(-60,0),rf=(sw/s*.78,-shh/s),lean=22+w*120,tilt=w*1.2,mood='happy' if happy else 'tired',look=(0,.6),fever=not happy,front='both'); k.sofa(px+20*s,py-(690+b)*s,s*1.02,-.13+w)
    if fr2: k.man(px+sw*2.05,py-2*shh-4,s*.95,hair='cap',shirt=GRN,mood='happy',rh=(120,-470+math.sin(t*6)*12)); return
    tx,ty=(W*.70,H*.38) if not v else (W*.83,H*.40); L=ez(t,.4,1.6); k.glow(tx,ty,300,RED,.5); k.rr(tx-34,ty-190,68,300,34,WH); k.circ(tx,ty+130,62,WH); k.circ(tx,ty+130,44,RED); k.rr(tx-14,ty+110-230*L,28,20+230*L,14,RED)
    for j in range(6): k.line([(tx+14,ty-140+j*36),(tx+28,ty-140+j*36)],'#8A94B8',5)
    g=f'{int(36+3*L+.01)}°'; k.text(tx+(210 if not v else -10),ty+(-20 if not v else 255),g,150 if not v else 110,YE,stroke=10)
def ph1(k,t):
    k.neural(t); a,b=(k.W*.33,k.W*.68) if not k.v else (k.W*.5,None)
    if not k.v: k.phone(a,k.H*.44,1.0,'Friend',[('Brother, are you free today?',0,pop(t,1.9)),('Of course. What time?',1,pop(t,7.6))],buzz=t if t<.8 else 0,typing=t); bil(k,b,mood='tired' if t<6.6 else 'happy',fever=1,rh=(40,-330),lh=(-60,-300),front='both',look=(-1,.3)); X,Y=b+230,k.F-560
    else: k.phone(a-190,k.H*.35,.86,'Friend',[('Brother, are you free today?',0,pop(t,1.9)),('Of course. What time?',1,pop(t,7.6))],buzz=t if t<.8 else 0,typing=t); bil(k,k.W*.80,s=1.05,mood='tired' if t<6.6 else 'happy',fever=1,rh=(40,-330),lh=(-60,-300),front='both',look=(-1,.3)); X,Y=k.W*.8,k.F-740
    if 3.7<t<6.9: k.pill(X,Y,'BODY: NO',44,pop(t,3.7)); k.pill(X,Y+100,'HEAD: NO',44,pop(t,5.3))
def inside(k,t):
    k.neural(t,g='#A82742'); x=k.X(0) if k.v else k.W*.36; bil(k,x,mood='happy',lh=(-120,-440+math.sin(t*5)*8),rh=(120,-440)); k.bub(x+(260 if not k.v else 220),k.F-(700 if not k.v else 860)*1.0,'Yes, sure!',pop(t,.5),-1,60,YE); q=1+.12*math.sin(t*10); k.glow(x,k.F-330*k.z,170*k.z,RED,.7); k.pill(x,k.F-330*k.z,'NO!',62*k.z,q*pop(t,2.0))
    if not k.v: k.big(k.W*.74,k.H*.52,'This video is about YOU',92,pop(t,3.8),('you',),mw=700)
def five(k,t):
    k.neural(t); n=5
    for i in range(n):
        q=pop(t,.1+i*.16); on=(i==2 and 1.5<t<4.0) or (i==4 and t>=4.0); 
        if not k.v: x,y=k.W/2+(i-2)*330,k.H*.44
        else: x,y=k.W/2+((i%2)*2-1)*220 if i<4 else k.W/2,k.H*.22+(i//2)*300
        if on: k.glow(x,y,300,YE,.6)
        k.lay(x,y,q*(1.16 if on else .94)); k.rr(-140,-150,280,300,36,YE if on else '#22387F'); k.rr(-140,-150,280,300,36); k.st(CY,4,.6); k.text(0,-30,str(i+1),130,'#14204A' if on else WH); k.text(0,82,['SIGN','SIGN','HURTS MOST','SIGN','LIFE CHANGER'][i] if on else 'SIGN',30,'#14204A' if on else CY); k.end()
def favour(k,t):
    k.sky('day'); fr(k,k.X(-280),mood='talk' if t<2.6 else 'happy',rh=(120,-420)); bil(k,k.X(280),mood='happy' if t>1.8 else 'calm',lh=(-120,-460) if t>1.8 else None,look=(-1,0)); k.bub(k.X(-190),k.F-(780 if not k.v else 1000),'Can you do me a small favour?',pop(t,.4),-1,48,mw=380); k.bub(k.X(250),k.F-(770 if not k.v else 860),'YES!',pop(t,1.9),1,72,YE)
    if t>3.4: k.pill(k.X(0),k.F-(560 if not k.v else 700),'WHAT IS IT?',42,pop(t,3.6))
def office(k,t):
    k.room('office'); w=ez(t,1.6,2.2); wk=math.sin(t*9)*34*(w<.99); bil(k,k.X(-520+260*w),hair='bald',shirt='#E8ECF4',pants='#2A2F45',mood='talk' if t>4.6 else 'calm',lf=(-44-wk,0),rf=(44+wk,0),rh=(130,-420)); x=k.X(270); k.line([(k.X(-520+260*w),k.F-400*k.z),(k.X(-520+260*w),k.F-310*k.z)],RED,18)
    n=math.sin(t*9)*.10 if t>2.6 else 0; k.man(x,k.F-10,k.z,mood='happy' if t>2.6 else 'calm',look=(-1,0),tilt=n,lh=(-120,-310),rh=(90,-310),front='both'); k.rr(x-230,k.F-300,430,34,10,'#B98555'); k.rr(x-210,k.F-268,26,268,6,'#8A5F3A'); k.rr(x+150,k.F-268,26,268,6,'#8A5F3A'); k.rr(x+20,k.F-420,150,110,10,'#1B2233'); k.rr(x+84,k.F-312,22,14,2,'#1B2233')
    if t>3: k.bub(x-20,k.F-(790 if not k.v else 1000),'Yes, yes, yes...',pop(t,3.1),1,50,YE)
    if t>6.5: k.pill(k.X(-90),k.F-(690 if not k.v else 850),'HE HAS NOT ASKED YET',38,pop(t,6.6))
def brain(k,t,txt='THE PSYCHOLOGY',hl=('psychology',)):
    k.neural(t,g='#1F6E8C'); x,y=k.W/2,k.H*(.36 if not k.v else .33); k.glow(x,y,420,CY,.6); k.lay(x,y,1+.02*math.sin(t*4)); c=k.c; c.new_path(); c.move_to(-120,210); c.curve_to(-110,120,-190,110,-190,20); c.curve_to(-190,-150,-60,-210,30,-200); c.curve_to(170,-190,210,-70,190,20); c.curve_to(190,40,226,80,220,96); c.curve_to(210,110,186,108,186,118); c.curve_to(190,170,160,176,110,170); c.line_to(100,210); c.close_path(); k.f('#17306F'); R=random.Random(2); P=[(R.uniform(-140,140),R.uniform(-150,70)) for _ in range(36)]
    for i,p in enumerate(P):
        for q in P[i+1:]:
            if math.dist(p,q)<105: k.line([p,q],YE if (i+int(t*6))%5==0 else CY,5,.8)
        k.circ(*p,8,YE if (i+int(t*6))%5==0 else WH)
    k.end(); k.big(x,k.H*(.72 if not k.v else .52),txt,84,pop(t,.2),hl)
def alarm(k,t,off=99,q=0,word='YES'):
    k.neural(t,g='#A82742' if t<off else '#1F8C5A'); on=1 if t<off else 0; x=k.X(-230) if not k.v else k.W/2; y=k.H*.42 if not k.v else k.H*.25; k.bell(x,y,1.5 if not k.v else 1.25,t,on); bx=k.X(260) if not k.v else k.W/2; bil(k,bx,s=k.z*(1 if not k.v else .95),mood='worry' if on else 'happy',lh=(-100,-500) if on else None,rh=(100,-500) if on else None,front='both' if on else None)
    if off<90: k.bub(bx+(120 if not k.v else 280),k.F-(760 if not k.v else 700),word,pop(t,off-.5),-1,64,YE,mw=300)
    if q: k.text(bx+(210 if not k.v else 260),k.F-620,'?',190*pop(t,.5)+1,YE,stroke=10)
def regret(k,t):
    k.room('night'); x=k.X(0 if k.v else -200); bil(k,x,mood='sad',lh=(-40,-300),rh=(86,-540),front='both',look=(.4,.4)); k.bub(k.X(180) if not k.v else k.W/2+20,k.F-(760 if not k.v else 1010),'Why did I say that?',pop(t,1.1),-1,66,mw=520)
def swap(a,b,ta,tb):
    def f(k,t):
        k.neural(t); y=k.H*(.34 if not k.v else .27); k.big(k.W/2,y,a,120 if not k.v else 104,pop(t,ta)); w=font('Black',120 if not k.v else 104).getlength(a); g=ez(t,ta+.8,.35)
        if g>0: k.line([(k.W/2-w/2-20,y+4),(k.W/2-w/2-20+(w+40)*g,y+4)],RED,18)
        k.big(k.W/2,k.H*(.60 if not k.v else .43),b,150 if not k.v else 122,pop(t,tb),tuple(b.lower().split()))
    return f
def msg(name,ms,mood='calm',buzz=0,kind=None):
    def f(k,t):
        k.neural(t) if not kind else k.room(kind); M=[(a,m,pop(t,at)) for a,m,at in ms]; px,py,z=(k.W*.34,k.H*.44,1.) if not k.v else (k.W*.36,k.H*.36,.98); k.phone(px,py,z,name,M,buzz=t if t<buzz else 0,typing=t); md=mood(t) if callable(mood) else mood
        bil(k,k.W*(.69 if not k.v else .83),s=k.z*(1 if not k.v else .82),mood=md,rh=(40,-330),lh=(-60,-300),front='both',look=(-1,.3))
    return f
def buytime(k,t):
    k.neural(t); x=k.X(-270) if not k.v else k.W/2; y=k.H*.42 if not k.v else k.H*.272; r=200 if not k.v else 150; k.glow(x,y,r*2,YE,.35); k.circ(x,y,r+16,'#22387F'); k.circ(x,y,r,WH)
    for i in range(12): a=i*math.pi/6; k.line([(x+math.cos(a)*r*.82,y+math.sin(a)*r*.82),(x+math.cos(a)*r*.9,y+math.sin(a)*r*.9)],'#14204A',9)
    k.line([(x,y),(x+math.cos(t*.4-1)*r*.45,y+math.sin(t*.4-1)*r*.45)],'#14204A',16); k.line([(x,y),(x+math.cos(t*2)*r*.7,y+math.sin(t*2)*r*.7)],RED,10); k.circ(x,y,14,'#14204A'); bil(k,k.X(270) if not k.v else k.W/2,mood='calm',rh=(40,-470),front='right',look=(.3,-1),s=k.z*(1 if not k.v else .9)); 
    if not k.v: k.big(k.X(270),k.H*.13,'Hear your own answer',64,pop(t,1.4),('own','answer'))
    else: k.big(k.W/2,k.H*.148,'Hear your own answer',62,pop(t,1.4),('own','answer'))
def boyhall(k,t):
    k.room('night'); door(k,k.X(-200),k.F,max(0,t-2),t>2); k.man(k.X(250),k.F+10,k.z*.66,mood='worry',look=(-1,-.4),rh=(96,-480),lh=(-60,-300),front='right',hair='boy',shirt=TEA,lf=(-34,0),rf=(34,0))
    for i in range(5):
        q=pop(t,.5+i*.5); X=k.X(-20+i*48); Y=k.F+(90 if not k.v else 110)+(i%2)*34-20; 
        if q>.02: k.lay(X,Y,q*.9); k.ell(0,0,26,13,YE,.9); k.ell(-34,0,11,11,YE,.9); k.end()
def dishes(k,t):
    k.room('kitchen'); x=k.X(0); k.man(x,k.F+6,k.z*.72,mood='happy' if t>3.6 else 'calm',hair='boy',shirt=TEA,lh=(-40+math.sin(t*9)*16,-330),rh=(60,-330),front='both',lf=(-34,0),rf=(34,0)); cw=560; y=k.F-190*k.z*.9; k.rr(x-cw/2,y,cw,k.F-y+20,10,'#C9D3E6'); k.rr(x-cw/2-14,y-20,cw+28,30,10,WH)
    for i in range(6): k.circ(x+(i-2.5)*52+math.sin(t*3+i)*8,y-34-(t*40+i*17)%70,12+i%3*4,WH,.55)
    for i in range(4): k.lay(x+cw*.36,y-30-i*16,1); k.ell(0,0,62,13,'#F4F6FF'); k.ell(0,-3,40,7,'#C9D3E6'); k.end()
    k.big(k.W/2,k.H*(.12 if not k.v else .17),'Quiet. Helpful.',76,pop(t,.6),('helpful',))
def joke(k,t):
    k.room('warm'); k.man(k.X(-230),k.F+6,k.z*.66,mood='happy',hair='boy',shirt=TEA,lh=(-110,-430),rh=(110,-430),lf=(-34,0),rf=(34,0),lean=math.sin(t*6)*12)
    for i in range(3): a=t*4+i*2.1; k.circ(k.X(-230)+math.cos(a)*95,k.F-(470 if not k.v else 540)+math.sin(a)*70-60,20,[YE,RED,CY][i])
    m='tired' if t<1.0 else 'happy'; bil(k,k.X(230),hair='bald',shirt='#6B7AA8',pants='#2A2F45',mood=m,look=(-1,.4)); 
    if 1.1<t<3: k.text(k.X(230),k.F-(800 if not k.v else 960),'ha ha!',70*pop(t,1.1),YE,stroke=8)
    if t>3: k.big(k.W/2,k.H*(.12 if not k.v else .17),'The house became calm',66,pop(t,3.0),('calm',))
def rule(k,t):
    k.neural(t); x,y=k.W/2,k.H*(.42 if not k.v else .32); w,h=(1180,430) if not k.v else (900,560); q=pop(t,.2); k.lay(x,y,q,-.015); k.rr(-w/2,-h/2,w,h,26,'#F6E7B8'); k.rr(-w/2+18,-h/2+18,w-36,h-36,18); k.st('#C99A3B',5); k.pill(0,-h/2,"A CHILD'S RULE",44); k.end(); L=k.wrap('"If I am useful, everything will be okay."',76 if not k.v else 74,w-120,'Black')
    if t>2.4:
        for i,l in enumerate(L): k.text(x,y+20+(i-(len(L)-1)/2)*96,l,(76 if not k.v else 74)*min(1,pop(t,2.5+i*.7)),'#3A2A10')
    if not k.v: k.man(k.W*.9,k.F+30,.62,mood='worry',hair='boy',shirt=TEA,look=(-1,-.3))
    else: k.man(k.W*.5,k.F+30,.72,mood='worry',hair='boy',shirt=TEA,look=(0,-1))
def kids(k,t):
    k.sky('dusk'); n=5 if not k.v else 3
    for i in range(n): b=abs(math.sin(t*2+i))*8; k.man(k.W/2+(i-(n-1)/2)*(330 if not k.v else 320),k.F+10-b,k.z*.68,mood=['calm','worry','happy','worry','calm'][i],hair=['boy','zoya','curly','side','cap'][i],shirt=[TEA,PNK,YE,PUR,GRN][i],lh=(-40,-320),rh=(40,-320),front='both',skin=[SK,'#E8B48C','#9A5F3A','#F0C4A0',SK][i])
    k.big(k.W/2,k.H*(.13 if not k.v else .26),'You were not the only one',74,pop(t,1.0),('only','one'))
def fawn(k,t):
    k.neural(t,g='#5B3BB0'); x=k.W*(.68 if not k.v else .5); k.big(x,k.H*(.30 if not k.v else .17),'FAWNING',150 if not k.v else 130,pop(t,1.8),('fawning',)); k.big(x,k.H*(.55 if not k.v else .27),'keeping the peace by pleasing people',64 if not k.v else 56,pop(t,3.6),('pleasing',),mw=k.W*(.48 if not k.v else .84))
    a=k.W*(.18 if not k.v else .30); b=k.W*(.38 if not k.v else .72); fr(k,b,hair='side',shirt=PUR,mood='angry' if t<4.4 else 'calm',look=(-1,0)); bil(k,a,mood='happy',lean=16,rh=(130,-330),look=(1,0)); X=a+130*k.z; Y=k.F-360*k.z; k.rr(X-44,Y-60,88,72,8,RED); k.rr(X-8,Y-60,16,72,1,YE); k.rr(X-44,Y-34,88,14,1,YE)
def grown(k,t):
    k.neural(t); x=k.X(150 if not k.v else 130); g=ez(t,1.9,1.0); k.man(k.X(-230),k.F+6,k.z*.64,mood='worry',hair='boy',shirt=TEA,look=(1,0),rh=(96,-480),front='right',lf=(-34,0),rf=(34,0)); k.line([(k.X(-140),k.F-200),(k.X(-140)+(x-k.X(-140)-90)*g,k.F-260)],YE,10,.9*g); k.man(x,k.F,k.z*(.64+.36*g),mood='worry',look=(-1,0),rh=(96,-480),front='right'); k.pill(k.X(-230),k.F-(560 if not k.v else 640),'AGE 8',44,pop(t,.2),'#22387F',YE); k.pill(x,k.F-(745 if not k.v else 860),'AGE 32',50,pop(t,2.3))
    if t>4.2:
        for i in range(4): q=pop(t,4.3+i*.4); k.lay(k.X(-120+i*70),k.F+70+(i%2)*30,q); k.ell(0,0,26,13,YE); k.ell(-34,0,11,11,YE); k.end()
def ask2(k,t):
    k.neural(t); 
    for i,(tx,at,col,ok) in enumerate((('What happened?',1.4,WH,1),('What did I do?',4.0,YE,0))):
        x,y=(k.X(-300+i*600),k.H*.27) if not k.v else (k.W/2,k.H*(.195+i*.095)); k.bub(x,y,tx,pop(t,at),0,60 if not k.v else 62,col,mw=460 if not k.v else 800)
    bil(k,k.X(0),mood='worry' if t>4 else 'calm',look=(0,-.6)); 
    if t>5.6: k.big(k.W/2,k.H*(.12 if not k.v else .135),'You still carry the rule',62,pop(t,5.8),('rule',)); 
def price(k,t,n='3',txt='has a price'):
    k.neural(t,g='#A82742'); x,y=k.W/2,k.H*(.40 if not k.v else .33); k.lay(x,y-230,1,math.sin(t*2.4)*.12); k.line([(0,-240),(0,0)],WH,7); c=k.c; c.new_path(); c.move_to(0,-20); c.line_to(170,110); c.line_to(170,470); c.line_to(-170,470); c.line_to(-170,110); c.close_path(); k.f(YE); k.circ(0,60,24,DEEP); k.text(0,220,'YES',96,'#14204A'); k.text(0,330,'has a',44,'#14204A','ExtraBold'); k.text(0,400,'PRICE',78,RED); k.end()
    if t>2.2: k.big(k.W/2,k.H*(.80 if not k.v else .555),'Nobody talks about this one',62,pop(t,2.3),('nobody',))
def sit(k,t):
    k.room('night'); st=[(-1,0),(0,1),(1,2)]
    for i in range(4): k.rr(k.X(-420+i*0)-80+i*0,k.F-(i+1)*62,(560-i*110),64*(i+1),6,['#3A4470','#46517F','#525E90','#5E6BA0'][i])
    sx,sy=k.X(-420)-80+430,k.F-62*1; dj=math.sin(t*40)*2; k.man(k.X(-420)+230+dj,k.F-128+190,k.z*.95,sit=80,mood='tired',fever=1,lh=(-60,-190),rh=(70,-190),front='both',lf=(-40,-50),rf=(90,-50)) 
    x=k.X(250); g=ez(t,5.6,.7); dh=600 if not k.v else 700; k.rr(x-170,k.F-dh-16,340,dh+16,10,'#3A2A1E'); k.grad(x-150,k.F-dh,300,dh,'#FFE9A6','#FFC94A'); 
    if g<1: k.man(x,k.F-4,k.z*.82,hair='cap',shirt=GRN,mood='happy',rh=(100,-440+math.sin(t*8)*20)); 
    k.rr(x-150,k.F-dh,300*g+.1,dh,4,'#7A4A2B'); 
    if g>.9: k.circ(x+110,k.F-dh*.48,13,YE)
    if 4.0<t<5.9: k.bub(x-90,k.F-dh-(60 if not k.v else 110),'Thanks, brother!',pop(t,4.0),1,50)
def walk(k,t):
    k.sky('dusk'); w=math.sin(t*8); bil(k,k.X(-250+t*170),mood='happy',fever=1,lf=(-60*w,0-max(0,w)*22),rf=(60*w,-max(0,-w)*22),lh=(-80+30*w,-250),rh=(80+30*w,-250))
def dinner(k,t):
    sh=t>4.1; k.room('home'); zoya(k,k.X(-240),mood='shock' if sh else ('talk' if 2.9<t<4.1 else 'calm'),look=(1,0),lean=-14 if sh else 0,rh=(120,-300)); jx=math.sin(t*45)*4*sh; bil(k,k.X(240)+jx,mood='talkangry' if sh else 'tired',look=(-1,0),lh=(-150,-470) if sh else None); 
    if 2.9<t<4.3: k.bub(k.X(-200),k.F-(770 if not k.v else 960),'Did you eat?',pop(t,3.0),-1,58)
    if sh:
        q=pop(t,4.1); x,y=k.X(170),k.F-(770 if not k.v else 960); k.lay(x,y,q*.84,math.sin(t*30)*.03); P=[(math.cos(i*math.pi/12)*(210 if i%2 else 150)*1.25,math.sin(i*math.pi/12)*(140 if i%2 else 98)) for i in range(24)]; k.poly(P,RED); k.text(0,0,'NOT NOW!',62,WH); k.end()
def think(k,t):
    k.neural(t,g='#A82742'); x=k.X(0 if k.v else -260); bil(k,x,mood='angry',lh=(-70,-290),rh=(70,-290),front='both',look=(.6,-.6)); bx,by=(k.X(220),k.H*.33) if not k.v else (k.W/2,k.H*.23)
    for i,(a,b,r) in enumerate(((.42,.30,18),(.26,.62,28))): k.circ(bx+(x-bx)*a+(0 if not k.v else 160),by+(k.F-620-by)*b+90,r,WH,.95)
    for dx,dy,r in((-170,20,110),(0,-50,140),(170,10,120),(60,60,120),(-70,70,110)): k.circ(bx+dx,by+dy,r,WH)
    k.sofa(bx,by+10,.95 if t>1.6 else .001); 
    if t<1.7: k.lay(bx,by,.7); k.head(0,0,120,'calm',(0,0),'zoya'); k.end(); k.cross(bx,by,110,pop(t,.7),RED,22)
def jar(burst=0):
    def f(k,t):
        k.neural(t,g='#A82742'); x,y=k.W/2,k.F-10; w,h=(420,560) if not k.v else (480,680); sh=math.sin(t*50)*(3+8*burst); x+=sh; n=int(min(16,2+t*(3.2 if not burst else 40))); k.rr(x-w/2,y-h,w,h,60,'#9FDCFF',.16)
        for i in range(n):
            cx,cy=(x+((i%4)-1.5)*w*.215+(i//4%2)*4,y-70-(i//4)*h*.19); p=1
            if burst and t>1.0 and i>7: a=-1.57+(i-11.5)*.23; d=(t-1.0)*820; cx,cy=x+math.cos(a)*d,y-h+math.sin(a)*d; p=1.1
            else: cy=min(cy,cy) 
            k.lay(cx,cy,p*(pop(t,i*.28) if not burst else 1),((i*37)%20-10)/50); k.rr(-46,-34,92,68,20,RED); k.text(0,0,'NO',40,WH); k.end()
        k.rr(x-w/2,y-h,w,h,60); k.st('#CFEFFF',9,.8); k.line([(x-w*.36,y-h*.82),(x-w*.36,y-h*.4)],WH,12,.5); ly=y-h-24-(420*max(0,t-1.0) if burst else abs(math.sin(t*9))*6); k.lay(x,ly,1,.5*max(0,t-1)*burst); k.rr(-w*.42,-22,w*.84,50,16,YE); k.end()
        if burst: k.big(k.W/2 if k.v else k.W*.2,k.H*(.5 if not k.v else .17),'It lands at home',74,pop(t,1.6),('home',),mw=k.W*(.3 if not k.v else .86)); (zoya(k,k.X(440) if not k.v else k.W*.86,mood='shock',look=(-1,0)) if not k.v else None)
        else: k.big(k.W/2 if k.v else k.W*.2,k.H*(.45 if not k.v else .15),'Every "no" you swallow',74,pop(t,.3),('swallow',),mw=k.W*(.3 if not k.v else .86)); (k.big(k.W*.8,k.H*.45,'It waits.',90,pop(t,4.2),('waits',)) if not k.v else None)
    return f
def nicest(k,t):
    k.sky('day'); bil(k,k.X(0),mood='happy',lh=(-120,-460),rh=(120,-460)); 
    for i,x in enumerate((-460,-250,250,460) if not k.v else (-370,370)): b=abs(math.sin(t*5+i))*16; k.man(k.X(x),k.F-b,k.z*.84,hair=['side','curly','zoya','cap'][i],shirt=[PUR,TEA,PNK,GRN][i],mood='happy',lh=(-30,-420),rh=(30,-420),front='both',skin=['#F0C4A0','#9A5F3A','#E8B48C',SK][i],look=(1 if x<0 else -1,0))
    q=pop(t,1.4); x,y=k.W/2,k.F-(748 if not k.v else 900); k.lay(x,y,q*.8,math.sin(t*2)*.05); k.poly([(math.cos(-1.5708+i*math.pi/5)*(110 if i%2==0 else 50),math.sin(-1.5708+i*math.pi/5)*(110 if i%2==0 else 50)) for i in range(10)],YE); k.end(); k.big(x,y-(0 if not k.v else 170)-(0 if k.v else 0),'' if not k.v else 'The nicest person',70,q,('nicest',)) if k.v else None
def split(k,t):
    k.neural(t); v=k.v; 
    for i,(lab,md,col,at) in enumerate((('THE WORLD','happy','#2E7FB8',1.3),('HOME','tired','#4A2C5E',3.2))):
        if not v: x0,y0,w,h=i*k.W/2,0,k.W/2,k.H*.835
        else: x0,y0,w,h=0,k.H*(.115+i*.305),k.W,k.H*.30
        k.c.save(); k.c.rectangle(x0,y0,w,h); k.c.clip(); k.grad(x0,y0,w,h,col,'#101A3C'); s=.92 if not v else .95; cx=x0+w*(.5 if not v else .32); fy=y0+h+(120 if v else 0); k.man(cx,fy,s,mood=md if t>at-.6 else 'calm',lh=(-120,-450) if i==0 else None,rh=(120,-450) if i==0 else None); k.pill(x0+w*(.5 if not v else .72),y0+(150 if not v else h*.36),lab,52,pop(t,.1+i*.3),'#22387F',YE); k.text(x0+w*(.5 if not v else .72),y0+(240 if not v else h*.62),['his smile','what is left'][i],(54 if not v else 50)*min(1.1,pop(t,at))+.1,WH,stroke=7); k.c.restore()
def nightz(k,t):
    k.room('pink'); zoya(k,k.X(-200),mood='talksad' if (4.7<t<9.2) else 'sad',look=(.8,.2),lh=(-30,-300),rh=(40,-300),front='both'); bil(k,k.X(270),mood='sad',look=(-.6,.7)); 
    if t>4.6: k.bub(k.X(-90),k.F-(790 if not k.v else 1000),'You say yes to everyone.' if t<7.1 else 'And I am the one who pays for it.',pop(t,4.7 if t<7.1 else 7.1),-1,54,mw=560)
def twoweeks(k,t):
    k.neural(t); x=k.X(-250) if not k.v else k.W/2; y=k.H*.42 if not k.v else k.H*.245; k.lay(x,y,pop(t,.1)); k.rr(-190,-190,380,390,28,WH); k.rr(-190,-190,380,96,28,RED); k.rr(-190,-130,380,40,1,RED); n=int(min(14,max(0,(t-1.2)*7)))
    for i in range(14): a,b=-150+(i%7)*50,-20+(i//7)*92; k.rr(a-20,b-26,42,62,8,'#E3E8F8'); (k.line([(a-13,b-10),(a+15,b+20)],RED,7),k.line([(a+15,b-10),(a-13,b+20)],RED,7)) if i<n else 0
    k.text(0,-142,'2 WEEKS',46,WH); k.end(); bil(k,k.X(260) if not k.v else k.W/2,s=k.z*(1 if not k.v else .95),mood='sad' if t<1.4 else 'worry')
def car(k,x,y,s,t,mood='sad'):
    c=k.c; k.lay(x,y,s); g2=cairo.LinearGradient(262,0,800,0); g2.add_color_stop_rgba(0,*C('#FFE680',.38)); g2.add_color_stop_rgba(1,*C('#FFE680',0)); c.new_path(); [c.line_to(*p) for p in((262,-106),(800,-230),(800,30),(262,-88))]; c.close_path(); c.set_source(g2); c.fill(); k.ell(0,6,330,20,'#000000',.45); c.new_path(); c.move_to(-190,-150); c.curve_to(-160,-290,-110,-300,0,-300); c.curve_to(110,-300,140,-270,186,-150); c.close_path(); k.f('#27408F'); c.new_path(); c.move_to(-166,-152); c.curve_to(-140,-262,-104,-276,-8,-276); c.line_to(-8,-152); c.close_path(); k.f('#0C1636'); c.new_path(); c.move_to(12,-276); c.curve_to(100,-276,124,-250,160,-152); c.line_to(12,-152); c.close_path(); c.save(); c.clip_preserve(); k.f('#33457F'); k.glow(70,-150,150,CY,.75); k.rr(24,-168,96,70,30,'#F5B81C'); k.head(72,-206+math.sin(t*1.7)*1.5,46,mood,(0,.8)); c.restore(); k.rr(-300,-158,590,118,46,'#3C5FD0'); k.rr(-300,-86,590,46,22,'#27408F'); k.circ(270,-98,20,'#FFF3B8'); k.rr(-300,-118,24,40,8,RED); k.rr(34,-132,34,10,5,'#1A2C63')
    for wx in(-172,176): k.circ(wx,-36,56,'#0A1026'); k.circ(wx,-36,27,'#9FB0E0'); k.circ(wx,-36,10,'#33457F')
    k.end()
def rcar(mode):
    def f(k,t):
        k.sky('night'); v=k.v
        for i in range(6): k.rr(k.W*(i/5)-70,k.F+(k.H-k.F)*.3,140,12,6,'#E8ECF4',.35)
        if mode==0: x=k.W*(-.2+.7*ez(t,.0,2.6)); car(k,x,k.F+30,1.35 if not v else 1.15,t,'shock' if 2.4<t<3.6 else 'sad'); [k.circ(x+300,k.F-190-i*46-(t*40)%46,26+i*9,'#C9D3E6',.35) for i in range(4) if t>2.6]
        elif mode==1:
            car(k,k.W*(.34 if not v else .5),k.F+30,1.3 if not v else 1.1,t); px,py,z=(k.W*.80,k.H*.42,1.) if not v else (k.W*.5,k.H*.31,1.05); k.lay(px,py,z*pop(t,.05)); k.glow(0,0,430,CY,.35); k.rr(-200,-350,400,700,48,'#0A1026'); k.rr(-182,-332,364,664,34,'#F3F6FF'); k.text(0,-280,f'{int(237*ez(t,.8,1.6))} contacts',40,'#14204A','ExtraBold')
            for i,(n,m,a,b) in enumerate((('Friend','"I am a little busy"',3.8,5.5),('Cousin','No answer',7.8,10.0),('Colleague','"Try someone else?"',11.0,14.1))):
                q=pop(t,a); yy=-190+i*158
                if q<.05: continue
                k.lay(0,yy+14,q); k.c.translate(0,-yy-14); k.rr(-162,yy-52,324,132,24,WH); k.rr(-162,yy-52,324,132,24); k.st('#D5DCF2',3); k.circ(-112,yy+12,30,['#3FA877','#4CC3E8','#A78BFA'][i]); k.text(-68,yy-10,n,31,'#14204A','ExtraBold','lm'); k.text(-68,yy+34,m if t>b else 'calling'+'.'*(1+int(t*3)%3),23,'#6A7494','SemiBold','lm')
                if t>b: k.circ(136,yy-34,22,RED); k.line([(128,yy-42),(144,yy-26)],WH,5); k.line([(144,yy-42),(128,yy-26)],WH,5)
                k.end()
            k.end()
        else: z=1+.05*ez(t,0,5); car(k,k.W*(.40 if not v else .42),k.F+150,2.3*z if not v else 1.9*z,t)
        k.rain(t)
    return f
def friends(k,t):
    k.neural(t); 
    for i,x in enumerate((-430,-240,240,430) if not k.v else (-360,360)): k.man(k.X(x),k.F,k.z*.8,hair=['side','cap','curly','bald'][i],shirt=[PUR,GRN,TEA,'#6B7AA8'][i],mood='calm' if t<3 else 'worry',look=(1 if x<0 else -1,0),skin=['#F0C4A0',SK,'#9A5F3A',SK][i])
    m=t>5; x=k.X(0); bil(k,x,mood='tired'); 
    if t>4.9:
        k.lay(x-60*ez(t,7.6,.8)*0,k.F-508*k.z+0,k.z*.86*pop(t,5.0)*1.0,.0); 
        if t<8.0: k.head(0,0,100,'happy',(0,0),'none',skin='#FFE3A0'); k.line([(-98,0),(-120,-14)],WH,6); k.line([(98,0),(120,-14)],WH,6)
        k.end()
    k.big(k.W/2,k.H*(.11 if not k.v else .17),'He never told them' if t>5 else 'Not all bad people',72,pop(t,5.1 if t>5 else 2.9),('never','bad'))
def board(k,t,mode=0):
    k.room('office'); w,h=(900,470) if not k.v else (880,560); x,y=(k.W*.60,k.H*.36) if not k.v else (k.W/2,k.H*.29); k.rr(x-w/2-18,y-h/2-18,w+36,h+36,16,'#8A5F3A'); k.rr(x-w/2,y-h/2,w,h,8,'#1D4A3C')
    if mode==0:
        k.text(x,y-h*.32,'LESSON BY BILAL',44,YE)
        for i in range(12): a=.5+i*.24; (k.text(x+((i%4)-1.5)*w*.23,y-h*.08+(i//4)*96,'yes',(62)*min(1.1,pop(t,a))+.1,WH) if t>a else 0)
        if t>3: k.pill(x,y+h*(.62 if not k.v else .42),'"I need nothing"',46,pop(t,3.0))
    else:
        g=ez(t,.4,1.2); k.text(x,y-h*.2,'yes  yes  yes',74,WH); k.rr(x-w*.42,y-h*.34,w*.84*g+.1,h*.30,6,'#1D4A3C'); k.text(x,y-h*.2,'no, thank you',86*min(1.05,pop(t,1.4))+.1,YE); k.text(x,y+h*.2,'teach again',64*min(1.05,pop(t,1.7))+.1,WH)
    bil(k,k.W*(.19 if not k.v else .5),mood='happy' if mode else 'calm',rh=(150,-480) if not k.v else (110,-600+math.sin(t*4)*20),look=(1,-.4) if not k.v else (0,-1),s=k.z*(1 if not k.v else .70))
def mirror(k,t):
    k.neural(t); good=t>4.3; 
    for i,x in enumerate((-260,260)): k.man(k.X(x),k.F,k.z,hair=['safin','cap'][i],shirt=['#F5B81C',GRN][i],mood=('happy' if good else 'sad') if t>3 or i else 'calm',look=(1-2*i,0),lh=(-120,-330) if i else None,rh=(120,-330) if not i else None)
    k.line([(k.X(-90),k.F-360*k.z),(k.X(90),k.F-360*k.z)],YE,12,ez(t,.8,.6)); k.poly([(k.X(90)+10,k.F-360*k.z-34),(k.X(90)+58,k.F-360*k.z),(k.X(90)+10,k.F-360*k.z+34)],YE,ez(t,1.2,.4)); k.big(k.W/2,k.H*(.12 if not k.v else .19),'What you accept, you teach' if not good else 'That is good news',72,pop(t,.9 if not good else 4.3),('teach','good'))
def rahman(k,t):
    k.sky('night'); g=ez(t,1.0,3.2); x=k.X(520-330*g); w=math.sin(t*7)*(g<.98); y=k.F; car(k,k.X(-300) if not k.v else k.W*.20,k.F+30,1.15 if not k.v else .95,t,'sad' if t<5 else 'shock'); rah(k,x,mood='happy',look=(-1,0),lh=(-120,-330),rh=(70,-470),lf=(-40*w-20,0),rf=(40*w+20,0),front='right')
    ux,uy=x+68*k.z,y-(470)*k.z; k.line([(ux,uy+70),(ux,uy-140*k.z)],'#C9A26B',10); c=k.c; c.new_path(); c.arc(ux-50,uy-135*k.z,185*k.z,3.1416,6.2832); c.close_path(); k.f(RED); [k.circ(ux-50+(i-1.5)*92.5*k.z,uy-135*k.z,46*k.z,'#13204C') for i in range(4)]; k.cup(x-122*k.z,y-350*k.z,1.1*k.z,t); k.rain(t)
def tea(k,t):
    k.room('warm'); T=lambda a,b:a<=t<b; old='talk' if T(2.6,5.9) or T(12.7,14.6) else 'happy' if t>16.2 else 'calm'; me='talk' if T(7.9,12.4) or T(14.7,16.2) else 'calm'
    rah(k,k.X(-250),mood=old,look=(1,0),rh=(90,-330)); bil(k,k.X(250),mood=me,look=(-1,0),lh=(-90,-330)); k.rr(k.X(0)-150,k.F-230,300,26,12,'#B98555'); k.rr(k.X(0)-14,k.F-206,28,206,6,'#8A5F3A'); k.cup(k.X(0)-70,k.F-252,1.2,t); k.cup(k.X(0)+60,k.F-252,1.2,t+1); y=k.F-(775 if not k.v else 1010)
    if T(2.9,6.2): k.bub(k.X(-180),y,'Have I ever said no to you?',pop(t,3.0),-1,52,mw=470)
    if T(7.9,12.6): k.bub(k.X(150),y,'Yes. Last month. The ladder.',pop(t,7.9),1,52,YE,mw=470); 
    if T(9.4,12.6): 
        q=pop(t,9.5); k.lay(k.X(0),k.F-430,q,.12); [k.line([(sx*44,-150),(sx*44,150)],'#F0C27A',15) for sx in(-1,1)]; [k.line([(-44,-120+i*60),(44,-120+i*60)],'#F0C27A',12) for i in range(5)]; k.end()
    if T(12.7,14.8): k.bub(k.X(-160),y,'And did you stop respecting me?',pop(t,12.7),-1,52,mw=470)
    if T(14.8,16.4): k.bub(k.X(170),y,'No. Of course not.',pop(t,14.8),1,54,YE,mw=470)
def wise(k,t):
    k.neural(t,g='#8A5A1F'); x=k.W*(.26 if not k.v else .5); rah(k,x,mood='happy' if t<1.6 else 'talk',rh=(130,-450),look=(.6,0)); k.big(k.W*(.68 if not k.v else .5),k.H*(.42 if not k.v else .20),'"Why are you the only person not allowed to say it?"',82 if not k.v else 70,pop(t,1.7),('only','person','you'),mw=k.W*(.54 if not k.v else .86))
def smallno(k,t):
    k.neural(t); x=k.X(-230); k.glow(x,k.F-60,200,RED,.6); k.pill(x,k.F-60,'no',46,1+.05*math.sin(t*8)); c=k.c; k.lay(k.X(-60) if not k.v else k.W*.40,k.F-(420 if not k.v else 560),1.0); 
    k.text(0,0,'NO',(420 if not k.v else 380),'#3A1030'); k.end(); bil(k,k.X(290),mood='worry',lean=18,look=(-1,.5),lh=(-60,-430),rh=(60,-430),front='both',tilt=math.sin(t*30)*.01)
def survived(k,t):
    k.neural(t,g='#1F8C5A'); x=k.X(0); bil(k,x,mood='calm' if t<2.7 else 'happy',lh=(-86,-240) if t<2.7 else (-130,-520),rh=(86,-240) if t<2.7 else (130,-520))
    for i in range(12):
        a=t-.2-i*.2; 
        if 0<a<1.3: sd=1 if i%2 else -1; d=(520*(1-a/.6) if a<.6 else 330*(a-.6)); px=x+sd*(90+d)*(1.4 if not k.v else 1); py=k.F-(330+(i%4)*85)+(0 if a<.6 else (a-.6)**2*900); k.pill(px,py,'NO',40,1)
    k.big(k.W/2,k.H*(.11 if not k.v else .18),'...and survived',84,pop(t,2.9),('survived',))
def heart(k,t):
    k.neural(t,g='#A82742'); x=k.X(-280) if not k.v else k.W*.28; y=k.H*.42 if not k.v else k.H*.25; b=1+.14*max(0,math.sin(t*13)); k.glow(x,y,320,RED,.6); k.lay(x,y,1.5*b if not k.v else 1.15*b); c=k.c; c.new_path(); c.move_to(0,110); c.curve_to(-190,-20,-120,-150,0,-60); c.curve_to(120,-150,190,-20,0,110); k.f(RED); k.end(); bil(k,k.X(0),mood='worry',lh=(-50,-350),rh=(30,-350),front='both'); (k.bell(k.X(290) if not k.v else k.W*.74,k.H*.42 if not k.v else k.H*.25,1.3 if not k.v else 1.05,t,1) if t>1.9 else None)
def three(k,t):
    k.neural(t); 
    for i,(s,a) in enumerate((('Long story',0.0),('Fake excuse',1.1),('Ten apologies',2.5))):
        x,y=(k.W*.38,k.H*(.24+i*.21)) if not k.v else (k.W/2,k.H*(.165+i*.082)); q=pop(t,a)
        if q<.05: continue
        k.lay(x,y,q*(1 if not k.v else .95)); k.rr(-330,-66,660,132,30,'#22387F'); k.text(-190,0,s,58,WH,an='lm'); k.circ(-255,0,40,RED); k.line([(-271,-16),(-239,16)],WH,10); k.line([(-239,-16),(-271,16)],WH,10); k.end()
    bil(k,k.W*(.78 if not k.v else .5),mood='calm' if t<2 else 'happy',s=k.z*(1 if not k.v else .86))
def hide(k,t):
    k.room('night'); x=k.X(-120); pk=8*math.sin(t*2); k.man(x,k.F-10+pk,k.z,mood='worry',look=(1,.4),lh=(-110,-360),rh=(110,-360),front='both'); k.sofa(x,k.F-150*k.z,1.75*k.z); X=k.X(330); k.rr(X-90,k.F-190,180,22,8,'#B98555'); k.rr(X-8,k.F-170,16,170,4,'#8A5F3A'); k.lay(X,k.F-205,1,math.sin(t*3)*.02); k.rr(-52,-14,104,18,6,'#0A1026'); k.glow(0,-10,90,CY,.6); k.end()
    n=1 if t<4.3 else 2; 
    if t>3.2: k.big(k.W/2,k.H*(.13 if not k.v else .18),['','1 minute...','2 minutes...'][n],86,pop(t,3.2 if n==1 else 4.3),('1','2'))
def relief(k,t):
    k.neural(t,g='#1F8C5A'); R=random.Random(3)
    for i in range(60): k.lay(R.random()*k.W,(R.random()*k.H+t*(120+R.random()*160))%k.H,1,t*3+i); k.rr(-9,-5,18,10,2,[YE,RED,CY,'#37D67A',WH][i%5]); k.end()
    x=k.W*(.27 if not k.v else .5); bil(k,x,mood='happy',lh=(-130,-540+math.sin(t*8)*14),rh=(130,-540-math.sin(t*8)*14)); X=k.W*(.67 if not k.v else .5); k.big(X,k.H*(.26 if not k.v else .15),'32 years of fear',84 if not k.v else 72,pop(t,.9),('fear',)); k.bub(X,k.H*(.55 if not k.v else .245),'Okay, no problem.',pop(t,3.7),-1,72 if not k.v else 64,mw=800)
def leave(k,t):
    k.sky('dusk'); g=ez(t,1.8,3.4); w=math.sin(t*8); fr(k,k.X(60+520*g),mood='angry',hair='curly',shirt=TEA,skin='#9A5F3A',lf=(-50*w,0),rf=(50*w,0),look=(1,0)); bil(k,k.X(-250),mood='calm' if t<4 or t>5.2 else 'sad',look=(1,0)); (k.big(k.W/2,k.H*(.13 if not k.v else .18),'It hurt.' if t<5.2 else 'But he saw it clearly',76,pop(t,4.1 if t<5.2 else 5.2),('hurt','clearly')) if t>4 else 0)
def onlyyes(k,t):
    k.neural(t); k.big(k.W/2,k.H*(.36 if not k.v else .25),'They were only staying for the yes',118 if not k.v else 100,pop(t,1.0),('yes',),mw=k.W*(.75 if not k.v else .86)); g=ez(t,2,2); k.man(k.X(120+300*g),k.F+20,k.z*.6,hair='curly',shirt=TEA,mood='angry',skin='#9A5F3A',look=(1,0)); k.man(k.X(-260),k.F+20,k.z*.6,mood='happy')
def steps(k,t):
    k.neural(t); k.big(k.W/2,k.H*.36,'3 small steps',150 if not k.v else 110,pop(t,.2),('small',)); [k.rr(k.W/2-330+i*230,k.H*.62-i*60,200,60+i*60,12,[CY,'#37D67A',YE][i]) for i in range(3) if t>.6+i*.3]
def step(n,ttl,hl,art):
    def f(k,t): k.neural(t); k.lay(k.W*.13,k.H*.24,pop(t,.05)); k.circ(0,0,92,YE); k.text(0,0,str(n),120,'#14204A'); k.end(); k.big(k.W*.40,k.H*.24,ttl,92,pop(t,.25),hl,mw=k.W*.45); art(k,t)
    return f
def st1(k,t): k.bub(k.W*.36,k.H*.56,'Let me check and tell you later.',pop(t,1.8),1,62,mw=640); bil(k,k.W*.76,mood='talk' if 1.8<t<3.5 else 'happy',lh=(-120,-420))
def st2(k,t): 
    bil(k,k.W*.78,mood='worry' if t<4 else 'calm',look=(-1,0)); g=ez(t,2,2.4)
    for i in range(6): k.rr(k.W*.12,k.H*.42+i*62,(760-i*40)*min(1,g*6-i)*(g*6>i)+.1,34,17,'#8A94B8' if i else YE)
    k.cross(k.W*.33,k.H*.60,150,pop(t,4.6),RED,30)
def st3(k,t):
    for i,(s,a) in enumerate((('a plan',2.4),('a call',3.1),('a second plate',4.0))): q=pop(t,a); k.lay(k.W*.33,k.H*(.44+i*.145),q); k.rr(-330,-58,660,116,28,'#22387F'); k.text(-210,0,s,56,WH,an='lm'); k.end(); k.check(k.W*.33-270,k.H*(.44+i*.145),38,q)
    bil(k,k.W*.78,mood='happy',lh=(-140,-360))
def notcold(k,t):
    k.neural(t,g='#1F6E8C'); c=k.c
    for i,(lab,a,b) in enumerate((('COLD',2.2,3.2),('PUNISH',4.2,4.8))):
        x=k.X(-250+i*500); y=k.H*.42; q=pop(t,a)
        if q<.05: continue
        k.lay(x,y,q*1.5); 
        if i==0: c.new_path(); c.move_to(0,110); c.curve_to(-190,-20,-120,-150,0,-60); c.curve_to(120,-150,190,-20,0,110); k.f('#8FE0FF'); [k.line([(math.cos(j*1.047)*60,math.sin(j*1.047)*60),(-math.cos(j*1.047)*60,-math.sin(j*1.047)*60)],WH,9) for j in range(3)]
        else: k.head(0,0,96,'angry',(0,0),'safin')
        k.end(); k.text(x,y+240,lab,70,WH,stroke=8); k.cross(x,y,150,pop(t,b),RED,30)
def helpb(k,t):
    k.sky('dusk'); bil(k,k.X(-190),mood='happy',rh=(120,-330),look=(1,0)); rah(k,k.X(190),mood='happy',lh=(-120,-330),look=(-1,0)); (k.big(k.W/2,k.H*.14,'A yes has value when you are free to say no',70,pop(t,2.1),('yes','free')) if t>2 else 0)
def homehappy(k,t):
    k.room('warm'); g=ez(t,0,1.4); bil(k,k.X(420-230*g),mood='happy',look=(-1,0),lh=(-130,-420)); zoya(k,k.X(-170),mood='happy',look=(1,0),rh=(130,-420)); [k.lay(k.X(0)+math.sin(t*2+i*2)*70,k.F-520-((t*90+i*90)%330),.32+.1*(i%2)) or (k.c.new_path(),k.c.move_to(0,110),k.c.curve_to(-190,-20,-120,-150,0,-60),k.c.curve_to(120,-150,190,-20,0,110),k.f(RED,.85),k.end()) for i in range(4) if t>1.4]
def viewer(k,t): k.neural(t); bil(k,k.W*.27,s=1.3,y=k.F+120,mood='talk',rh=(150,-440)); k.big(k.W*.67,k.H*.42,'Who can you never say no to?',104,pop(t,1.1),('no','never'),mw=k.W*.52)
def comments(k,t):
    k.neural(t); H=['cap','zoya','curly','side','old','bald','boy','zoya']; k.big(k.W/2,k.H*.13,'Write "me too"',96,pop(t,1.4),('me','too'))
    for i in range(8):
        q=pop(t,1.8+i*.45); x=k.W*(.29 if i%2==0 else .71); y=k.H*(.29+(i//2)*.145)
        if q<.05: continue
        k.lay(x,y,q); k.rr(-330,-62,660,124,34,WH); k.lay(-265,8,.42); k.head(0,0,100,'happy',(0,0),H[i],skin=[SK,'#E8B48C','#9A5F3A','#F0C4A0'][i%4]); k.end(); k.text(-190,0,'me too',56,'#14204A',an='lm'); k.lay(262,0,.24); k.c.new_path(); k.c.move_to(0,110); k.c.curve_to(-190,-20,-120,-150,0,-60); k.c.curve_to(120,-150,190,-20,0,110); k.f(RED); k.end(); k.end()
SC={1:[(0,lambda k,t:stairs(k,t)),(2,ph1),(8,inside),(9,five)],
2:[(0,title(1,'You answer before you think',('before',),a1)),(2,favour),(4,office),(7,brain),(8,lambda k,t:alarm(k,t,5.2)),(12,regret),(13,swap('KINDNESS','RELIEF',.1,1.8)),(15,msg('Friend',[('Can you help me tomorrow?',0,.2),('Let me check, and I will tell you tonight.',1,1.7)],lambda t:'worry' if t<1.7 else 'happy')),(17,buytime),(19,lambda k,t:alarm(k,t,99,1))],
3:[(0,title(2,"You feel responsible for everybody's mood",("everybody's",'mood'),a2)),(2,boyhall),(4,dishes),(6,joke),(9,rule),(11,kids),(12,fawn),(15,grown),(18,ask2),(21,price)],
4:[(0,title(3,'Kind outside, angry inside',('angry','inside'),a3)),(2,sit),(4,walk),(5,dinner),(8,think),(10,jar(0)),(13,jar(1)),(14,nicest),(15,split),(18,nightz),(22,twoweeks)],
5:[(0,title(4,'Everybody calls you. Nobody asks how you are.',('nobody','asks'),a4)),(3,rcar(0)),(5,rcar(1)),(13,rcar(2)),(15,swap('LOVED HIM','AVAILABLE',.1,1.6)),(17,friends),(21,board),(22,mirror),(25,lambda k,t:board(k,t,1)),(26,rahman)],
6:[(0,title(5,'You believe that "no" makes people leave',('no','leave'),a5)),(2,tea),(12,wise),(14,smallno),(15,survived)],
7:[(0,msg('Friend (sofa)',[('Brother, are you free tomorrow?',0,4.4)],lambda t:'calm' if t<4.4 else 'worry',2.0)),(3,heart),(5,msg('Friend (sofa)',[('Brother, are you free tomorrow?',0,-1),("I can't tomorrow. I hope it goes well.",1,2.6)],'worry')),(8,three),(11,hide),(14,msg('Friend (sofa)',[("I can't tomorrow. I hope it goes well.",1,-1),('Okay, no problem.',0,1.3)],lambda t:'worry' if t<1.3 else 'happy',.5)),(16,relief),(19,leave),(23,onlyyes)],
8:[(0,steps),(2,step(1,'Buy time',('time',),st1)),(4,step(2,'Keep it short',('short',),st2)),(6,step(3,'Start small',('small',),st3)),(8,lambda k,t:alarm(k,t,2.2,0,'NO')),(10,notcold),(13,helpb),(15,lambda k,t:stairs(k,t,1,1)),(17,homehappy),(19,viewer),(21,comments)]}
