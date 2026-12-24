from ext import *
import ext
RUST='#E8743B';TEAL='#22B8A5';ESK='#F4CBAA';RSK='#E6AE86';AUB='#A6452B';AUBD='#7E3220';GRN='#37D67A';PNK='#E86A9A';PUR='#8B6FD6'
_h=K.head
def head2(s,x,y,r,mood='calm',look=(0,0),hair='safin',tilt=0,skin=SK,**k):
    c=s.c
    if hair in('emma','emmak','mom'):
        H={'mom':'#5A3A2A'}.get(hair,AUB); s.lay(x,y,r/100,tilt)
        if hair=='emmak':
            for sx in(-1,1): s.ell(sx*122,34,28,54,H,1,-sx*.35); s.circ(sx*102,-10,13,YE)
        else: c.new_path(); c.move_to(-96,-40); c.curve_to(-140,20,-124,90,-134,136); c.curve_to(-90,164,-50,140,-46,100); c.line_to(46,100); c.curve_to(50,140,90,164,134,136); c.curve_to(124,90,140,20,96,-40); c.close_path(); s.f({'mom':'#432A1E'}.get(hair,AUBD))
        s.end(); _h(s,x,y,r,mood,look,'none',tilt,skin,**k); s.lay(x,y,r/100,tilt)
        c.new_path(); c.move_to(-100,34); c.curve_to(-128,-90,-70,-142,4,-138); c.curve_to(76,-142,128,-90,100,34); c.curve_to(92,-14,84,-40,64,-62); c.curve_to(30,-44,-30,-52,-56,-74); c.curve_to(-84,-44,-92,-14,-100,34); s.f(H); c.new_path(); c.move_to(-40,-116); c.curve_to(-4,-128,36,-124,62,-100); s.st('#D9774F' if hair!='mom' else '#7A5440',7,.8)
        for sx in(-1,1):
            if hair!='emmak': s.circ(sx*92,46,7,CY)
            s.ell(sx*58,38,15,8,'#F0705C',.35)
        s.end(); return
    if hair in('ryan','ryank','dad'):
        _h(s,x,y,r,mood,look,'none',tilt,skin,**k); s.lay(x,y,r/100,tilt); H={'dad':'#8D8794'}.get(hair,'#6B4326')
        c.new_path(); c.move_to(-98,4); c.curve_to(-112,-60,-96,-120,-40,-132); c.curve_to(0,-158,70,-146,96,-90); c.curve_to(106,-50,102,-20,98,6); c.curve_to(88,-20,84,-44,72,-58); c.curve_to(30,-78,-30,-74,-62,-52); c.curve_to(-84,-40,-90,-20,-98,4); s.f(H); c.new_path(); c.move_to(-36,-112); c.curve_to(0,-128,44,-120,68,-96); s.st('#8E5F3A' if hair!='dad' else '#B4AFBC',7,.8)
        if hair=='ryan': c.new_path(); c.move_to(-88,20); c.curve_to(-80,72,-46,109,0,109); c.curve_to(46,109,80,72,88,20); c.curve_to(78,56,50,66,30,98); c.curve_to(10,104,-10,104,-30,98); c.curve_to(-50,66,-78,56,-88,20); s.f(H,.35)
        if hair=='dad': c.new_path(); c.move_to(-36,50); c.curve_to(-20,34,20,34,36,50); c.curve_to(18,54,-18,54,-36,50); s.f(H)
        s.end(); return
    _h(s,x,y,r,mood,look,hair,tilt,skin,**k)
K.head=head2
def Z(k): return .98 if not k.v else 1.12
def BY(k): return k.H*(.165 if not k.v else .262)
def TY(k): return k.H*(.12 if not k.v else .185)
def who(k,x,y=None,s=None,**a): y=y or k.F; s=s or Z(k); k.ell(x,y+2,105*s,13*s,'#000000',.28); k.man(x,y,s,**a)
def em(k,x,y=None,s=None,**a): a.setdefault('shirt',TEAL); who(k,x,y,s,**{**dict(hair='emma',skin=ESK,pants='#39406E'),**a})
def ry(k,x,y=None,s=None,**a): who(k,x,y,s,**{**dict(hair='ryan',skin=RSK,shirt=RUST,pants='#2E3A63'),**a})
def kid(k,x,y=None,s=None,**a): who(k,x,y,s or Z(k)*.64,**{**dict(hair='emmak',skin=ESK,shirt=YE,pants='#C2577F',lf=(-34,0),rf=(34,0)),**a})
def dad(k,x,**a): who(k,x,**{**dict(hair='dad',skin=ESK,shirt='#6E7FB0',pants='#2A2F45'),**a})
def fr(k,x,i,**a): who(k,x,**{**dict(hair=['curly','side','zoya'][i%3],skin=['#8E5A3A','#F0C4A0',SK][i%3],shirt=[PUR,'#5FA8E8',PNK][i%3]),**a})
def T(k,t,txt,at,hl=(),y=None,sz=None): k.big(k.W/2,y or TY(k),txt,sz or (76 if not k.v else 74),pop(t,at),hl)
def hrt(k,x,y,z,col=RED,a=1.):
    if z<=.02: return
    c=k.c; k.lay(x,y,z); c.new_path(); c.move_to(0,110); c.curve_to(-190,-20,-120,-150,0,-60); c.curve_to(120,-150,190,-20,0,110); k.f(col,a); k.ell(-52,-50,20,12,WH,.35*a,-.6); k.end()
def rm(k,kind='night'):
    P=dict(night=('#1C2F56','#101B3A','#2B2440','#17132A'),kitchen=('#22586A','#143443','#5B4638','#33261F'),morning=('#F2B872','#D98A5B','#7A5140','#4A3028'),bed=('#3A3468','#1F1B42','#2C2550','#181433'),past=('#B98A5E','#7E5A40','#5E4130','#38261D'),dinner=('#5A2B3E','#331726','#3E2430','#22131B'),hall=('#28506B','#152C40','#3D3550','#211C32'))[kind]
    def f(q):
        q.grad(0,0,q.W,q.F-40,P[0],P[1]); q.grad(0,q.F-40,q.W,q.H-q.F+40,P[2],P[3]); q.rr(-9,q.F-52,q.W+18,16,2,'#FFFFFF',.13)
        for i in range(-6,7): q.line([(q.W/2+i*150,0),(q.W/2+i*150,q.F-52)],WH,2,.035)
        if kind in('night','bed','hall','dinner'): q.glow(q.X(-20),q.H*.32,q.H*.6,'#FFC777' if kind in('dinner','night') else '#9FB8FF',.2)
        else: q.glow(q.X(200),q.H*.25,q.H*.6,'#FFF0C0',.3)
        if kind in('bed','night','morning','past','kitchen'):
            wx,wy=q.X(0),q.F-(720 if not q.v else 1010); day=kind in('morning','past'); w,h=(300,250); q.rr(wx-w/2-12,wy-12,w+24,h+24,14,WH,.2); q.rr(wx-w/2,wy,w,h,8,'#9ADCF7' if day else '#0C1740'); q.circ(wx+80,wy+70,30,'#FFE27A' if day else '#FFF3C4')
            if not day: [q.circ(wx-110+i*37,wy+40+(i*53)%150,3,WH,.8) for i in range(6)]
            q.rr(wx-4,wy,8,h,1,WH,.4); q.rr(wx-w/2,wy+h/2-4,w,8,1,WH,.4)
            for sx in(-1,1): q.poly([(wx+sx*(w/2+50),wy-26),(wx+sx*(w/2-44),wy-26),(wx+sx*(w/2-16),wy+h+36),(wx+sx*(w/2+50),wy+h+36)],P[1] if day else '#5B4B9A',.85)
        if kind in('kitchen','morning','past'):
            for sd in(-1,1):
                cx=q.X(sd*430) if not q.v else q.W/2+sd*430; q.rr(cx-150,q.F-(760 if not q.v else 1050),300,170,10,'#000000',.18); q.rr(cx-142,q.F-(752 if not q.v else 1042),138,154,8,WH,.12); q.rr(cx+4,q.F-(752 if not q.v else 1042),138,154,8,WH,.12)
    cached(k,('rm',kind),f)
def table(k,x,w=420,y=None,h=230,col='#C98B57'): y=y or k.F; k.rr(x-w/2,y-h,w,26,12,col); k.rr(x-w*.4,y-h+24,22,h-20,5,'#8A5F3A'); k.rr(x+w*.4-22,y-h+24,22,h-20,5,'#8A5F3A')
def counter(k,x,w,h=250): k.rr(x-w/2,k.F-h,w,h+14,10,'#E9EDF7'); k.rr(x-w/2-14,k.F-h-18,w+28,30,10,'#8A5F3A'); [k.rr(x-w/2+14+i*w/2,k.F-h+30,w/2-28,h-60,8,'#CBD4E8') for i in(0,1)]
def dr(k,x,y,dh,op,lit=1,col='#8A4B34'):
    """door hinged left; op 0..1"""
    dw=dh*.5; k.rr(x-dw/2-20,y-dh-20,dw+40,dh+20,12,'#2B1C18')
    if op>.01 and lit: k.glow(x,y-dh/2,dh*.95,YE,.45*op); k.grad(x-dw/2,y-dh,dw,dh,'#FFF1B0','#FFC933'); k.poly([(x-dw/2,y),(x+dw/2,y),(x+dw*.5+dw*.9*op,y+130),(x-dw*.5-dw*.4*op,y+130)],'#FFD75A',.32*op)
    else: k.rr(x-dw/2,y-dh,dw,dh,3,'#0A0F22')
    w=dw*(1-.82*op); k.poly([(x-dw/2,y-dh),(x-dw/2+w,y-dh-dh*.05*op),(x-dw/2+w,y+dh*.05*op),(x-dw/2,y)],col)
    for a,b in((.08,.44),(.54,.92)): k.poly([(x-dw/2+w*.14,y-dh+dh*a),(x-dw/2+w*.86,y-dh+dh*a),(x-dw/2+w*.86,y-dh+dh*b),(x-dw/2+w*.14,y-dh+dh*b)],'#000000',.17)
    k.circ(x-dw/2+w*.9,y-dh*.48,dh*.018+3,YE)
def bed(k,x,y,z,t,hair='emma',mood='sad',skin=ESK,bl=TEAL,face=0,awake=1):
    k.lay(x,y,z); k.rr(-420,-300,36,300,14,'#7A4A2B'); k.rr(384,-190,30,190,12,'#7A4A2B'); k.rr(-400,-110,800,80,20,'#EDEBFA'); k.rr(-400,-52,800,40,10,'#7A4A2B'); k.rr(-384,-176,230,86,38,WH); 
    c=k.c; 
    if face: k.end(); k.lay(x,y,z); k.head(-262,-196,86,'happy' if 0 else 'sad',(0,1),hair,-1.25,skin); k.ell(-206,-150,70,40,WH); 
    else: k.head(-270,-206,86,mood,(.5,-.3) if awake else (0,0),hair,-.22,skin,blink=0 if awake else 1)
    c.new_path(); c.move_to(-190,-60); c.curve_to(-180,-200-4*math.sin(t*2),-60,-210-6*math.sin(t*2),60,-180); c.curve_to(200,-160,330,-170,396,-120); c.line_to(396,-40); c.line_to(-190,-40); c.close_path(); k.f(bl); c.new_path(); c.move_to(-120,-120); c.curve_to(0,-160,180,-120,370,-100); k.st('#000000',5,.13); k.end()
def note(k,x,y,z,items,t,title='Unsent',cnt=None):
    """items (text, q, stampq)"""
    k.glow(x,y,520*z,CY,.3); k.lay(x,y,z); k.rr(-250,-430,500,860,58,'#0A1026'); k.rr(-230,-410,460,820,44,'#FFF7DC'); k.rr(-230,-410,460,104,44,'#F2B52E'); k.rr(-230,-350,460,44,1,'#F2B52E'); k.text(-190,-358,title,42,'#3A2A10',an='lm'); (k.text(150,-358,str(cnt),42,'#3A2A10') if cnt else 0); [k.line([(-200,-262+i*62),(200,-262+i*62)],'#E3D3A0',2) for i in range(10)]; yy=-280
    for tx,q,sq in items:
        L=k.wrap(tx,34,390); h=len(L)*46+(52 if sq is not None else 10)
        if q>.02:
            n=sum(len(a)+1 for a in L)*min(1,q); 
            for i,l in enumerate(L): 
                m=int(max(0,min(len(l),n))); n-=len(l)+1; (k.text(-196,yy+22+i*46,l[:m],34,'#2B2440','ExtraBold','lm') if m>0 else 0)
            if sq and sq>.02: k.pill(-116,yy+len(L)*46+20,'NOT SENT',24,sq)
        yy+=h+22
    k.end()
def suit(k,x,y,z,col='#B5452F'): k.lay(x,y,z); k.rr(-46,-292,92,70,20); k.st('#3A2A1E',16); k.rr(-150,-240,300,230,26,col); k.rr(-150,-240,300,230,26); k.st('#6E2415',7); [k.rr(sx*96-14,-240,28,230,4,'#E9B25A') for sx in(-1,1)]; [k.circ(sx*110,-2,14,'#1B1B26') for sx in(-1,1)]; k.end()
def kite(k,x,y,z,r=0): k.lay(x,y,z,r); k.line([(0,110),(26,170),(-14,220),(22,280)],WH,4,.7); k.poly([(0,-120),(84,-10),(0,120),(-84,-10)],'#3D8BFF'); k.poly([(0,-120),(84,-10),(0,-10)],'#7FB8FF'); k.poly([(0,120),(-84,-10),(0,-10)],'#2463C8'); [k.poly([(b+-16,c-9),(b+16,c+9),(b+16,c-9),(b-16,c+9)],YE) for b,c in((26,170),(-14,220))]; k.end()
def cloud(k,x,y,z,col=WH,a=.95): [k.circ(x+dx*z,y+dy*z,r*z,col,a) for dx,dy,r in((-170,20,110),(0,-50,140),(170,10,120),(60,60,120),(-70,70,110))]
def dots(k,x,y,t,z=1,col='#14204A'): k.rr(x-90*z,y-46*z,180*z,92*z,46*z,WH); [k.circ(x+(i-1)*46*z,y+math.sin(t*6-i)*8*z,13*z,col) for i in(0,1,2)]
def title(n,txt,hl,art):
    G=['','#1F6E8C','#A8612B','#5B3BB0','#1E7A66','#A82742'][n]
    def f(k,t):
        k.neural(t,g=G,seed=n+7)
        if k.v: ax,tx,ty=k.W/2,k.W/2,k.H*.235
        else: ax,tx,ty=k.W*.25,k.W*.70,k.H*.46
        art(k,t,ax); k.pill(tx,ty-(200 if not k.v else 165),f'SILENCE No. {n}',50 if not k.v else 54,pop(t,.05)); k.big(tx,ty+34,'"'+txt+'"',88 if not k.v else 80,pop(t,.9),hl,mw=k.W*(.50 if not k.v else .86))
    return f
def t1(k,t,x): em(k,x,mood='worry',lh=(-70,-330),rh=(70,-330),front='both'); [k.pill(x+math.cos(t*1.5+i*1.26)*230*Z(k),k.F-(470+math.sin(t*1.5+i*1.26)*150)*Z(k),w,30,pop(t,.2+i*.2),'#22387F') for i,w in enumerate(('why?','it hurt','you laughed','stop','again?'))]
def t2(k,t,x): em(k,x+90,mood='sad',look=(-1,.4)); kid(k,x-150,s=Z(k)*.56,mood='sad',look=(1,-.4))
def t3(k,t,x): dr(k,x,k.F,(620 if not k.v else 720),.32+.1*math.sin(t*2)); em(k,x+120,s=Z(k)*.86,mood='worry',look=(-1,0))
def t4(k,t,x): em(k,x,mood='calm',look=(.4,-.6)); [dots(k,x+(-190+i*190)*1.05 if not k.v else x+(-300,300,-290)[i],k.F-((690+(i==1)*50) if not k.v else (560,520,380)[i])*Z(k)-math.sin(t*3+i)*12,t+i,(.62 if not k.v else .8)*pop(t,.2+i*.25)+.001) for i in range(3)]
def t5(k,t,x): em(k,x,mood='sad',lh=(-60,-300),rh=(150,-430),front='right'); hrt(k,x+165*Z(k),k.F-480*Z(k),.5+.05*math.sin(t*8))
# ---- part 1
def p1a(k,t):
    rm(k,'night'); em(k,k.X(-250),mood='sad' if t<2.1 else 'calm',look=(-.8,.3)); ry(k,k.X(250),mood='worry',look=(-1,0)); 
    if t>2.0: k.bub(k.X(-210),BY(k),"I'm fine.",pop(t,2.1),-1,92,YE)
def wallsplit(k,t,day=0):
    k.neural(t); v=k.v; k.grad(0,0,k.W/2,k.F,'#1D5E66','#12303D'); k.grad(k.W/2,0,k.W/2,k.F,'#7A3B2A','#3A1C1C'); k.grad(0,k.F,k.W,k.H-k.F,'#1B1730','#0E0C1E'); k.rr(k.W/2-16,0,32,k.F+10,2,'#E8ECF8')
    em(k,k.X(-280),mood='sad',look=(-.6,.6)); ry(k,k.X(280),mood='worry',look=(-.8,0))
    if day: n=1+int(min(2.9,max(0,(t-.4)/.9))); k.lay(k.W/2,TY(k)+(20 if not v else 60),1); k.rr(-150,-92,300,190,30,WH); k.rr(-150,-92,300,60,30,RED); k.rr(-150,-60,300,30,1,RED); k.text(0,-60,'DAY',40,WH); k.text(0,34,str(n),110*max(.8,min(1.1,pop((t-.4)%.9 if t<3 else 9,0,.3))),'#14204A'); k.end()
def punish(k,t):
    k.neural(t,g='#A8612B'); x=k.X(-240 if not k.v else 0); ry(k,x,mood='worry',look=(.7,-.7),rh=(70,-470),front='right'); bx,by=(k.X(230),k.H*.36) if not k.v else (k.W/2,k.H*.23); [k.circ(x+(bx-x)*a+(120 if k.v else 0),by+(k.F-600*Z(k)-by)*(1-a)+40,r,WH) for a,r in((.3,14),(.5,22))]; cloud(k,bx,by,1.0 if not k.v else .92); [k.text(bx,by-24+i*66,l,56,'#2747A8') for i,l in enumerate(('She is','punishing me'))]
    if t>2.0: k.lay(bx,by,pop(t,2.05),-.16); k.rr(-230,-70,460,140,20,RED); k.text(0,0,'WRONG',112,WH); k.end()
def ptable(k,t):
    rm(k,'kitchen'); x=k.X(-60); table(k,x,560 if not k.v else 500,h=250); g=t>.9; py=k.F-262; (k.glow(x,py-20,430,CY,.65+.1*math.sin(t*6)) if g else 0); k.lay(x,py,1.25,-.05); k.rr(-70,-14,140,18,8,'#0A1026'); (k.poly([(-64,-14),(64,-14),(120,-190),(-120,-190)],CY,.25),k.rr(-60,-16,120,5,2,CY)) if g else 0; k.end(); ry(k,k.X(470-170*ez(t,.8,1.4)) if not k.v else k.X(390-110*ez(t,.8,1.4)),mood='calm' if t<2.6 else 'shock',look=(-1,.7)); 
    if g: k.pill(x,py-250,'1 note open',40,pop(t,1.4),'#22387F')
def fortyone(k,t):
    k.neural(t); R=random.Random(9); n=int(min(41,1+t*26)); W,H=k.W,k.H
    for i in range(n):
        x,y=R.uniform(.06,.94)*W,(R.uniform(.1,.8) if not k.v else R.uniform(.12,.72))*H; w=R.uniform(120,230); k.lay(x,y+math.sin(t*1.5+i)*6,1); k.rr(-w/2,-34,w,68,26,'#F2B52E',.42); k.rr(-w/2+22,-14,w-44,9,4,'#3A2A10',.45); k.rr(-w/2+22,6,(w-44)*.6,9,4,'#3A2A10',.45); k.end()
    k.glow(W/2,H*.4,500,DEEP,.95); k.text(W/2,H*(.36 if not k.v else .36),str(n),340,YE,stroke=16); k.big(W/2,H*(.56 if not k.v else .485),'messages to Ryan',74,pop(t,1.2),('ryan',)); 
    if t>3.2: k.lay(W/2,H*(.70 if not k.v else .56),pop(t,3.25),-.05); k.rr(-270,-62,540,124,20,RED); k.text(0,0,'NONE SENT',86,WH); k.end()
def foryou(k,t):
    k.neural(t,g='#1E7A66'); em(k,k.X(-330) if not k.v else k.X(-240),mood='sad',look=(1,0),lh=(-60,-300),rh=(60,-300),front='both'); ry(k,k.X(330) if not k.v else k.X(240),mood='worry',look=(-1,0),lh=(-150,-330)); k.big(k.W/2,TY(k)+(20 if not k.v else 40),'You go silent? Or you love someone who does?',66 if not k.v else 68,pop(t,.2),('silent','love'),mw=k.W*(.6 if not k.v else .86)); hrt(k,k.X(0),k.F-330*Z(k),.55+.05*math.sin(t*6))
def five(k,t):
    k.neural(t,g='#5B3BB0'); 
    for i in range(5):
        q=pop(t,.5+i*.22); on=(i==3 and 3.6<t<6.2) or (i==4 and t>=6.2); x,y=(k.W/2+(i-2)*335,k.H*.45) if not k.v else ((k.W/2+((i%2)*2-1)*230) if i<4 else k.W/2,k.H*.24+(i//2)*310); 
        if on: k.glow(x,y,330,YE,.6)
        k.lay(x,y,q*(1.15 if on else .95)+.001); b=YE if on else WH; k.rr(-138,-110,276,220,60,b); k.poly([(-60,100),(-90,160),(0,104)],b); k.text(0,-18,str(i+1),130,'#14204A'); k.text(0,66,['silence','silence','silence','surprises you','saved them'][i] if on else 'silence',30,RED if on else '#5B6A9A'); k.end()
# ---- part 2
def dinner(k,t,again=0):
    rm(k,'dinner'); 
    for i in(-1,1) if not k.v else (0,): k.line([(k.X(i*230),0),(k.X(i*230),k.H*.10)],'#C9A26B',5); k.poly([(k.X(i*230)-60,k.H*.14),(k.X(i*230)+60,k.H*.14),(k.X(i*230)+26,k.H*.09),(k.X(i*230)-26,k.H*.09)],YE); k.glow(k.X(i*230),k.H*.16,300,YE,.35)
    L=t>8.0; b=lambda i:abs(math.sin(t*9+i))*12*L; s=Z(k)*.92; md='happy' if L else 'calm'
    if not k.v: P=(-430,-175,175,430)
    else: P=(-400,-150,150,400)
    fr(k,k.X(P[0]),0,y=k.F-10-b(0),s=s,mood=md,look=(1,0)); em(k,k.X(P[1]),y=k.F-10,s=s,mood='talk' if 2<t<4.6 else ('happy' if t<6 or L and int(t*2)%2 else 'worry'),rh=(110,-420) if t<4.6 else None,look=(.6,0)); ry(k,k.X(P[2]),y=k.F-10-b(1),s=s,mood='talk' if 5<t<8 else 'happy',look=(-1,0),lh=(-120,-430)); fr(k,k.X(P[3]),1,y=k.F-10-b(2),s=s,mood=md,look=(-1,0))
    k.rr(-20,k.F-250*s,k.W+40,34,10,'#F3EDE2'); k.grad(0,k.F-218*s,k.W,270*s,'#E2D8C8','#B7A890')
    for i in range(4 if not k.v else 3): x=k.W*(i+.5)/(4 if not k.v else 3); k.ell(x,k.F-240*s,78,15,WH); k.ell(x,k.F-243*s,46,8,'#D8743E')
    if 2.1<t<4.7: k.bub(k.X(P[1]-40),BY(k),'I got the job!',pop(t,2.2),1 if k.v else -1,56)
    if t>5.5: k.bub(k.X(P[2]-(0 if not k.v else 130)),BY(k)-(10 if not k.v else 40),'Careful, she quits everything!',pop(t,5.8),1 if k.v else -1,56,YE,mw=520)
    if L: [k.text(k.X(P[0]+i*(860 if not k.v else 800)),BY(k)+70+math.sin(t*8+i)*10,'HA HA',58,WH,stroke=8) for i in(0,1)] if not k.v else k.text(k.W*.2,k.F-740*s,'HA HA',58,WH,stroke=8)
def fork(k,t):
    if t<1.15: rm(k,'dinner'); em(k,k.X(0),y=k.F+260,s=Z(k)*1.6,mood='happy'); return
    k.neural(t,g='#A82742'); u=t-1.15; x,y=k.W/2,k.H*(.50 if not k.v else .42); z=1.35 if not k.v else 1.45; j=math.sin(t*46)*3*ez(u,1,1.5); g=ez(u,1.2,2.6); k.glow(x,y,520,RED,.35+.3*g); k.lay(x+j,y,z,-.12)
    k.rr(-15,-330,30,560,14,'#C9D3E6'); k.rr(-62,-330,124,34,14,'#C9D3E6'); [k.rr(-62+i*36.5,-440,15,130,7,'#C9D3E6') for i in range(4)]
    f=lambda a,b:'#%02X%02X%02X'%tuple(int((p+(q-p)*g)*255) for p,q in zip(C(a)[:3],C(b)[:3])); s1=f('#F0B48C','#FFF3EA'); k.limb((230,330),(210,190),(110,70),TEAL,120); k.rr(-20,-60,180,200,70,s1)
    for i in range(4): k.rr(-84,-66+i*50,170,44,22,s1); k.rr(-84,-66+i*50,170,44,22); k.st('#D08A62',5,.7)
    k.limb((120,-40),(60,-96),(-30,-84),s1,42); k.end()
    k.big(k.W*(.80 if not k.v else .5),k.H*(.36 if not k.v else .185),'Look at her hand',72,pop(u,.2),('hand',),mw=k.W*(.3 if not k.v else .8))
def carin(k,t):
    k.neural(t,a='#0A1536',g='#1A2A66',seed=4); v=k.v; [k.rr((i*260-t*330)%(k.W+300)-150,k.H*.10+(i%3)*46,130,10,5,YE,.25) for i in range(9)]
    s=Z(k)*1.32; y=k.F+(330 if not v else 300); em(k,k.X(-230),y=y,s=s,mood='sad' if t<2.6 else ('shock' if t<4.0 else 'worry'),look=(-.8,.3)); ry(k,k.X(230),y=y,s=s,mood='talk' if .9<t<2.5 else 'worry',look=(-1,0))
    c=k.c; k.rr(-60,k.F-(130 if not v else 60),k.W+120,k.H,60,'#141B34'); k.rr(-60,k.F-(130 if not v else 60),k.W+120,18,9,'#2C3A66'); c.new_path(); c.arc(k.X(250),k.F+(70 if not v else 160),150,3.3,6.1); k.st('#2C3A66',30); k.line([(-20,k.H*.02),(k.W*.06,k.F-130)],'#141B34',70); k.line([(k.W+20,k.H*.02),(k.W*.94,k.F-130)],'#141B34',70)
    if t<2.7: k.bub(k.X(180),BY(k)-10,"What's wrong?",pop(t,1.3),1,64)
    elif t>2.9: dots(k,k.X(-190),BY(k),t,1.25*pop(t,2.9)+.001)
def body(k,t):
    k.neural(t,g='#A82742' if t>1.9 else '#1F6E8C'); x=k.X(-280) if not k.v else k.W/2; em(k,x,mood='calm' if t<2 else 'shock',lh=(-60,-330),rh=(50,-340),front='both'); r=2.5+4*(t>5); b=1+.16*max(0,math.sin(t*r*2.2)); hx,hy=(k.X(190),k.H*.30) if not k.v else (k.W*.27,k.H*.215)
    if t<1.9: k.big(k.X(230) if not k.v else k.W/2,k.H*(.42 if not k.v else .215),'The psychology',92,pop(t,.1),('psychology',),mw=700); return
    hrt(k,hx,hy,(1.3 if not k.v else 1.0)*b); L=[]
    x0,x1=(k.X(20),k.X(560)) if not k.v else (k.W*.08,k.W*.92); yy=k.H*(.60 if not k.v else .335)
    for i in range(160): u=i/159; ph=(u*4.0*(1+.6*(t>5))+t*1.4)%1; a=(-1.9*math.exp(-((ph-.5)/.03)**2)+.8*math.exp(-((ph-.58)/.03)**2)); L.append((x0+(x1-x0)*u,yy+a*62))
    k.line(L,'#5BF29A' if t<5 else RED,8); tx=k.X(400) if not k.v else k.W*.68; k.pill(tx,hy,'DANGER',62,pop(t,2.6)*(1+.04*math.sin(t*12)))
    if t>7: k.big(k.X(290) if not k.v else k.W/2,k.H*(.77 if not k.v else .152),'Clear thinking: harder',58,pop(t,7),('harder',),mw=800)
def flood(k,t):
    k.neural(t,g='#1F6E8C'); lv=ez(t,.2,2.3); y=k.H*(1.02-(.62 if not k.v else .52)*lv); em(k,k.X(0),y=k.F+20-20*math.sin(t*2)*lv,mood='worry',lh=(-150,-540),rh=(150,-540)); c=k.c
    for j,(col,a) in enumerate((('#2A8FD6',.55),('#1B63B0',.6))):
        c.new_path(); c.move_to(0,k.H); [c.line_to(xx,y+j*34+math.sin(xx*.008+t*3+j*2)*20) for xx in range(0,k.W+40,40)]; c.line_to(k.W,k.H); c.close_path(); k.f(col,a)
    k.text(k.W/2,TY(k)+(20 if not k.v else 60),'FLOODING',(170 if not k.v else 160)*min(1.06,pop(t,1.3))+.1,YE,stroke=14)
def crowd(k,t):
    k.neural(t,g='#A8612B'); x=k.X(330) if not k.v else k.W*.74; dr(k,x,k.F,430,1); jam=t>2.4; R=random.Random(4); cols=[PUR,PNK,RUST,TEAL,YE,'#5FA8E8',GRN]
    for i in range(20):
        row=i%4; tgt=x-120-(i//4)*78-row*18; x0=-140-R.uniform(0,900); g=min(1,max(0,t/2.4-R.uniform(0,.12))); px=x0+(tgt-x0)*g; w=math.sin(t*14+i)*(1-.6*jam); py=k.F+10+row*26-abs(math.sin(t*12+i))*14; k.man(px+(math.sin(t*30+i)*3 if jam else 0),py,.40,hair=['ryan','emma','curly','side','boy','zoya','bald'][i%7],skin=[ESK,RSK,SK,'#8E5A3A'][i%4],shirt=cols[i%7],mood='worry' if jam else 'shock',look=(1,0),lf=(-50*w,0),rf=(50*w,0),lh=(60,-420),rh=(120,-400),lean=20)
    T(k,t,'20 people. 1 small door.' if t<3.7 else 'Nobody gets out',.3 if t<3.7 else 3.75,('small','nobody'))
def jamw(k,t):
    k.neural(t,g='#1F6E8C'); x=k.X(-300) if not k.v else k.W/2; em(k,x,y=k.F+(300 if not k.v else 330),s=Z(k)*1.7,mood='worry',look=(.7,0)); W=('it hurt','why?','you laughed','I trusted you','not again','stop','please')
    X0=k.X(230) if not k.v else k.W/2
    for i,w in enumerate(W if not k.v else W[:6]): 
        q=pop(t,.05+i*.1); yy=(k.H*.17+i*98) if not k.v else k.H*.14+(i//2)*96; xx=X0+math.sin(t*5+i*2)*16+((i%3)-1)*90 if not k.v else k.W*(.29+.42*(i%2) if i<6 else .5); k.pill(xx,yy,w,52 if not k.v else 46,q,[ '#22387F',RED,'#5B3BB0'][i%3])
def shout(k,t):
    rm(k,'hall'); op=1-ez(t,3.6,.45); dx=k.X(-260); dr(k,dx,k.F,640 if not k.v else 740,op*.95); (k.man(dx+20,k.F-4,Z(k)*.86,hair='emma',skin=ESK,shirt=TEAL,mood='worry',look=(1,0)) if op>.5 else 0); sh=math.sin(t*40)*4*(2<t<3.5); ry(k,k.X(250)+sh,mood='talkangry' if 1.9<t<3.6 else 'worry',look=(-1,0),lh=(-150,-420),lean=-14)
    if op<=.5: k.glow(dx,k.F-300,300,RED,.5*max(0,1-(t-3.7)*1.2))
    if 1.9<t<4.0: q=pop(t,1.95); k.lay(k.X(140),BY(k)+(0 if not k.v else 0),q*(.86 if not k.v else .9),math.sin(t*30)*.02); k.poly([(math.cos(i*math.pi/13)*(400 if i%2 else 320),math.sin(i*math.pi/13)*(170 if i%2 else 122)) for i in range(26)],RED); k.big(0,0,'JUST SAY SOMETHING!',62,1,(),mw=470); k.end()
    if t>4.1: T(k,t,'The door closed',4.15,('closed',))
def patience(k,t):
    rm(k,'hall'); op=.12*(t<5)+(.95*ez(t,5.2,1.2) if 5<=t<7.5 else 0)+(.95*(1-ez(t,7.5,.35)) if t>=7.5 else 0); op=min(.95,op); dx=k.X(-190); dr(k,dx,k.F,640 if not k.v else 740,op); 
    (k.man(dx+20,k.F-4,Z(k)*.84,hair='emma',skin=ESK,shirt=TEAL,mood='sad' if t<5.6 else 'calm',look=(1,0)) if op>.45 else 0); push=t>7.4; ry(k,k.X(280)-(60*ez(t,7.4,.3) if push else 0),mood='calm' if not push else 'angry',look=(-1,0),lh=(-150,-400) if push else None,lean=-20 if push else 0)
    if t<3.1: T(k,t,'Not hiding the answer',.3,('hiding',))
    elif t<5: T(k,t,'Not able to reach it yet',3.2,('yet',))
    else: T(k,t,'Time opens it' if t<7.4 else 'Pushing shuts it',5.1 if t<7.4 else 7.4,('time','pushing'))
# ---- part 3
def seven(k,t):
    k.sky('day') if t<1.9 else rm(k,'past')
    if t<1.9: kid(k,k.X(-60),s=Z(k)*.72,mood='happy',rh=(120,-470),lh=(-80,-260)); kite(k,k.X(230)+math.sin(t*2)*20,k.H*(.26 if not k.v else .30),1.0,.3+math.sin(t*2)*.12); k.line([(k.X(-60)+120*Z(k)*.72,k.F-470*Z(k)*.72),(k.X(230),k.H*(.26 if not k.v else .30)+100)],WH,3,.8); k.pill(k.X(-60)-(230 if not k.v else 200),k.F-420,'AGE 7',56,pop(t,.2)); return
    u=t-1.9; kid(k,k.X(-40),s=Z(k)*.78,mood='sad',lh=(-46,-470),rh=(46,-470),front='both') if u>1.6 else kid(k,k.X(-40),s=Z(k)*.78,mood='sad',look=(1,-1)); kite(k,k.X(200+u*110),k.H*(.34 if not k.v else .36)-u*70,max(.05,.8-u*.12),.4+u*.2)
    if u>1.8:
        for i in range(6): a=(t*1.3+i*.17)%1; k.ell(k.X(-40)+(-34 if i%2 else 34)*Z(k),k.F-470*Z(k)*.78+a*210,7,11,'#8FE6FF',1-a)
def father(k,t):
    rm(k,'past'); dad(k,k.X(230),mood='tired' if t<2.7 else ('talk' if t<6.4 else 'tired'),look=(-1,.6),lh=(-150,-330) if t>2.7 else None); kid(k,k.X(-240),mood='sad' if t<4.6 else 'worry',look=(1,-.8)); (k.pill(k.X(230),BY(k)+30,'TIRED, NOT BAD',42,pop(t,1.5),'#22387F') if .9<t<2.7 else 0)
    if 2.8<t<4.7: k.bub(k.X(150),BY(k)-10,'Go to your room.',pop(t,3.1),1,60,mw=520)
    if t>=4.7: k.bub(k.X(110),BY(k)-10,'Come back when you are smiling.',pop(t,4.8),1,60,YE,mw=520)
def pillow(who_='k',lab='So nobody would hear'):
    def f(k,t):
        rm(k,'bed'); z=1.35 if not k.v else 1.18; bed(k,k.W/2,k.F+10,z*(.86 if who_=='k' else 1),t,hair='emmak' if who_=='k' else 'emma',face=1,bl='#F0A6C0' if who_=='k' else TEAL); 
        for i in range(3): k.c.new_path(); k.c.arc(k.W/2-215*z,k.F-190*z,(120+((t*70+i*50)%150))*1.,3.7,5.0); k.st(CY,6,max(0,.5-((t*70+i*50)%150)/320))
        if lab: T(k,t,lab,1.2,('nobody',))
    return f
def mirror(k,t):
    rm(k,'past'); mx=k.X(170); my=k.F-(430 if not k.v else 500); k.ell(mx,my,190,250,'#E9B25A'); k.ell(mx,my,168,228,'#BFE6F5'); g=t>1.4; m='sad' if not g else 'happy'; c=k.c; c.save(); k.lay(mx,my+350,.98); 
    k.man(0,170,1.0,hair='emmak',skin=ESK,shirt=YE,mood=m); k.end(); c.restore()
    k.ell(mx,my,0.1,.1,WH); c.new_path(); c.save(); c.translate(mx,my); c.scale(1,250/190); c.arc(0,0,180,0,7); c.restore(); k.st('#E9B25A',26); kid(k,k.X(-230),mood=m,look=(1,0),rh=(70,-470) if t<1.4 else None,front='right'); 
    if t<1.4: [k.circ(k.X(-230)+(i-2)*36,k.F-(380+((t*180+i*60)%160)),9,'#8FE6FF',.9) for i in range(5)]
    else: T(k,t,'Practise the smile',1.5,('smile',))
def goodgirl(k,t): rm(k,'past'); dad(k,k.X(230),mood='happy' if t>.9 else 'calm',look=(-1,.6),lh=(-140,-300)); kid(k,k.X(-200),mood='happy',look=(1,-.7)); (k.bub(k.X(130),BY(k)-10,"That's my good girl.",pop(t,1.2),1,62,YE,mw=520) if t>1.1 else 0)
def rules2(k,t):
    k.neural(t,g='#A8612B'); kid(k,k.X(0) if not k.v else k.W/2,y=k.F+20,s=Z(k)*(.62 if not k.v else .6),mood='worry' if t<5.2 else 'happy',look=(0,-1) if t<5.2 else (0,0))
    for i,(a,b,at,col) in enumerate((('HURT','go away',2.9,'#22387F'),('SMILING','I am loved',5.3,YE))):
        x,y=(k.X(-370+i*740),k.H*.42) if not k.v else (k.W/2,k.H*(.215+i*.135)); q=pop(t,at); fg=WH if i==0 else '#14204A'
        if q>.02: k.lay(x,y,q,(-.03,.03)[i]); k.rr(-270,-116,540,232,34,col); k.text(0,-48,a,70,YE if i==0 else '#14204A'); k.text(0,46,'= '+b,58,fg); k.end()
    if t<2.9: T(k,t,'What a child hears',.2,('child',),y=k.H*(.2 if not k.v else .25))
def vanish(k,t):
    k.neural(t,g='#1F6E8C'); kid(k,k.W/2,s=Z(k)*.9,mood='sad' if t<3 else 'happy',look=(0,.3)); 
    if t<3: k.bub(k.W/2+(330 if not k.v else 130),BY(k)+(120 if not k.v else 30),'That hurt me.',pop(t,1.4)*(1 if t<2.5 else max(.02,1-(t-2.5)*2)),-1,70); (k.cross(k.W/2+(330 if not k.v else 130),BY(k)+(120 if not k.v else 30),90,pop(t,2.1)*(t<2.6),RED,24))
    else:
        a=.86*ez(t,3.2,2.2); k.c.set_source_surface(ext._bg[('neu','#0F1E4C','#1F6E8C',k.W,k.H)],0,0); k.c.paint_with_alpha(a); T(k,t,'Disappear. Politely.',3.1,('politely',))
def years(k,t):
    k.neural(t,g='#A82742'); g=ez(t,.2,1.8); n=int(26*g); v=k.v; x0,x1=k.X(-330),k.X(330); k.line([(x0,k.F+30),(x0+(x1-x0)*g,k.F+30)],YE,10); kid(k,x0,s=Z(k)*.6,mood='sad',look=(1,0)); 
    if t>1.6: em(k,x1,s=Z(k)*.95*max(.05,min(1,pop(t,1.6))),mood='sad',look=(-1,.4))
    k.big(k.W/2,k.H*(.32 if not v else .215),f'{n} years later',100,1,(str(n),)); (k.bub(k.W/2,k.H*(.55 if not v else .31),'one joke',pop(t,2.4),1,58,RED,WH) if t>2.3 else 0)
def samegirl(k,t):
    rm(k,'bed'); z=1.3 if not k.v else 1.15; g=ez(t,1.1,.7); bed(k,k.W/2,k.F+10,z,t,hair='emma' if t<1.2 else 'emmak',face=1,bl=TEAL if t<1.2 else '#F0A6C0'); (k.glow(k.W/2-250*z,k.F-200*z,340,YE,.5*(1-abs(1-2*g))) if 0<g<1 else 0); T(k,t,'A different house' if t<1.2 else 'The same little girl',.05 if t<1.2 else 1.25,('different','same'))
def ask(k,t):
    k.neural(t,g='#1E7A66'); em(k,k.X(0) if not k.v else k.W/2,mood='worry' if t<3.6 else 'calm',look=(0,-.7),s=Z(k)*.94); 
    A=(('What is wrong with me?',2.0,WH),('Where did I learn to hide my pain?',4.2,YE))
    for i,(tx,at,col) in enumerate(A): 
        x,y=(k.X(-390+i*780),k.H*.36) if not k.v else (k.W/2,k.H*(.165+i*.105)); k.bub(x,y,tx,pop(t,at),0,58 if not k.v else 54,col,mw=430 if not k.v else 860); (k.cross(x,y,84,pop(t,3.3),RED,22) if i==0 else 0)
def hugkid(k,t): rm(k,'morning'); em(k,k.X(90),mood='happy' if t>1.6 else 'calm',look=(-.8,.7),lh=(-150,-300),lean=-10); kid(k,k.X(-130),mood='happy' if t>1.9 else 'sad',look=(1,-.8)); hrt(k,k.X(-10),k.H*(.17 if not k.v else .30),.7*pop(t,1.6)); (T(k,t,'You only have to see it',1.8,('see',),y=k.H*.2) if k.v else 0)
# ---- part 4
def coffee(k,t):
    rm(k,'morning'); em(k,k.X(-270),mood='calm',look=(1,0) if t>2.4 else (.2,1),rh=(120,-300)); counter(k,k.X(-150) if not k.v else k.X(-130),420 if not k.v else 380,220); k.cup(k.X(-110),k.F-262,1.3,t); g=ez(t,.6,1.5); ry(k,k.X(600-310*g),mood='talk' if 3<t<6.2 else 'calm',look=(-1,0),lf=(-44-30*math.sin(t*9)*(g<.98),0),rf=(44+30*math.sin(t*9)*(g<.98),0))
    if 3.1<t<4.8: k.bub(k.X(170),BY(k)-6,'Are you still upset?',pop(t,3.3),1,60,mw=560)
    if t>=4.8: k.bub(k.X(170),BY(k)-6,'It was only a joke.',pop(t,4.85),1,60,YE,mw=560)
def twosec(k,t):
    k.neural(t,g='#C2572B'); x=k.X(-150) if not k.v else k.W/2; y=k.H*(.50 if not k.v else .43); r=(250 if not k.v else 270); md='sad' if t<2.1 else 'calm'; k.glow(x,y,r*2,YE,.35*(t<2.2)); k.head(x,y,r,md,(.8,0) if t<2.1 else (-.7,.5),'emma',0,ESK)
    if t<2.2: cx,cy=(k.X(390),k.H*.46) if not k.v else (k.W/2,k.H*.19); k.circ(cx,cy,130,'#22387F'); k.c.new_path(); k.c.arc(cx,cy,130,-1.57,-1.57+6.28*min(1,t/2)); k.st(YE,18); k.text(cx,cy,f'{min(2,1+int(t))}',150,WH)
    elif t>2.8: k.bub(k.X(330) if not k.v else k.W/2+60,k.H*(.30 if not k.v else .2),"No. I'm fine.",pop(t,2.9),-1,80,YE,mw=640)
def slam(k,t):
    k.neural(t,g='#5B3BB0'); op=.95 if t<3.9 else .95*(1-ez(t,4.6,.25)); dx=k.W/2 if not k.v else k.W/2; dh=660 if not k.v else 780; j=math.sin(t*60)*8*(4.6<t<5.0); dr(k,dx+j,k.F,dh,op); (k.man(dx+18,k.F-4,Z(k)*.86,hair='emma',skin=ESK,shirt=TEAL,mood='worry' if t<3.6 else 'sad',rh=(90,-420),look=(0,0)) if op>.5 else 0)
    if t<3.2: T(k,t,'Did you see it?' if t<1 else 'Open for 2 seconds',.05 if t<1 else 1.05,('see','2'))
    elif t>3.4: k.lay(k.W/2+(1-ez(t,3.4,1.2))*k.W*.7,k.H*(.44 if not k.v else .43),1,-.05); k.rr(-300,-70,600,140,24,RED); k.text(0,0,'only a joke',88,WH); k.end()
def signals(k,t):
    k.neural(t,g='#1E7A66'); (T(k,t,'Not silence. Small signals.' if not k.v else 'Small signals first',3.0,('small','signals'),y=k.H*(.13 if not k.v else .165)) if t>2.9 else T(k,t,'It starts before the silence',.4,('before',),y=k.H*(.4 if not k.v else .3)))
    for i,(s,at) in enumerate((('shorter answer',4.9),('long look',6.1),('cup, too hard',7.3))):
        x,y=(k.W/2+(i-1)*540,k.H*.50) if not k.v else (k.W/2,k.H*(.285+i*.155)); q=pop(t,at)
        if q<.03: continue
        k.lay(x,y,q); w,h=(480,440) if not k.v else (880,270); k.rr(-w/2,-h/2,w,h,36,'#22387F'); k.rr(-w/2,-h/2,w,h,36); k.st(CY,4,.6); k.text(0 if not k.v else 130,(h/2-58) if not k.v else 0,s,46 if not k.v else 54,WH); k.c.translate(0 if not k.v else -300,-44 if not k.v else 0)
        if i==0: k.rr(-88,-56,176,96,30,WH); k.poly([(-40,30),(-64,82),(4,36)],WH); k.text(0,-8,'ok.',58,'#14204A')
        elif i==1: k.head(0,0,92,'sad',(1,0),'emma',0,ESK)
        else: j=abs(math.sin(max(0,t-at)*7))*math.exp(-(t-at)*2)*60; k.rr(-120,44,240,18,6,'#C98B57'); k.cup(0,14-j,1.9,t); [k.line([(sx*70,34),(sx*108,6)],YE,8) for sx in(-1,1)] if j<14 else 0
        k.end()
def fragile(k,t):
    k.neural(t,g='#A82742'); em(k,k.X(-280) if not k.v else k.X(-250),mood='worry',look=(1,.2),lh=(40,-330),rh=(140,-350),front='both'); x=k.X(0)+(0 if not k.v else 10); hrt(k,x,k.F-(410)*Z(k)+math.sin(t*3)*8,.62,PNK); k.line([(x-6,k.F-440*Z(k)),(x+14,k.F-410*Z(k)),(x-8,k.F-385*Z(k)),(x+8,k.F-360*Z(k))],WH,6,.9); ry(k,k.X(290) if not k.v else k.X(260),mood='calm' if t<5.4 else 'happy',look=(-1,.2),lh=(-120,-330)); 
    if t<2.8: T(k,t,'One question',.3,('question',))
    else: T(k,t,'Will you hold it?' if t<5.2 else 'Or laugh at it?',4.0 if 0 else (2.9 if t<5.2 else 5.2),('hold','laugh'))
def rulebook(k,t):
    k.neural(t,g='#A8612B'); x,y=(k.X(190),k.H*.53) if not k.v else (k.W/2,k.H*.42); w,h=(760,520) if not k.v else (840,620); (k.bub(k.X(-330) if not k.v else k.W/2-60,k.H*(.165 if not k.v else .185),'You are too sensitive.',pop(t,1.5),-1,56 if not k.v else 58,mw=760)); em(k,k.X(-420) if not k.v else -900,mood='sad',look=(1,.4)) if not k.v else 0
    k.lay(x,y,1,.02); k.rr(-w/2-16,-h/2-10,w+32,h+30,22,'#7A3B2A'); k.rr(-w/2,-h/2,w,h,14,'#FFF7DC'); [k.line([(-w/2+40,-h/2+130+i*78),(w/2-40,-h/2+130+i*78)],'#E3D3A0',3) for i in range(6)]; k.text(0,-h/2+64,'MY RULES',50,'#A8612B'); 
    L=['Do not cry at dinner','Say "I am fine"']; [k.text(-w/2+50,-h/2+176+i*78,'x  '+l,40,'#6B5A3A','ExtraBold','lm') for i,l in enumerate(L)]; s='Do not bring this here.'; n=int(max(0,(t-3.8)*17)); (k.text(-w/2+50,-h/2+176+2*78+20,s[:n],50 if not k.v else 56,RED,an='lm') if n else 0); k.end()
def grows(k,t):
    k.neural(t,g='#5B3BB0'); by=k.H*(.74 if not k.v else .66); T(k,t,'Why the silence grows',.2,('grows',)); 
    for i,(lab,h,at,col) in enumerate((('1 hour',60,2.1,CY),('3 days',430 if not k.v else 620,4.2,RED))): x=k.X(-230+i*460); g=ez(t,at,1.1); k.rr(x-120,by-h*g-4,240,h*g+4,min(20,h*g/2+2),col); (k.text(x,by-h*g-60,lab,72,WH,stroke=8) if t>at else 0); k.text(x,by+42,['first time','a year later'][i],42,CY,'ExtraBold')
    k.line([(k.X(-420),by),(k.X(420),by)],WH,6,.6)
def trust(k,t):
    k.neural(t,g='#1E7A66'); T(k,t,'Not bigger pain. Smaller trust.',.2 if t<1.6 else 0,('smaller','trust') if t>1.6 else ()); y=k.H*(.50 if not k.v else .42); g=ez(t,1.8,1.4); 
    for i,(lab,col,z) in enumerate((('PAIN',RED,1.15),('TRUST',GRN,1.35-.95*g))): x=k.X(-250+i*500); hrt(k,x,y,z*1.35,col); k.text(x,y+(270),lab,64,WH,stroke=8)
def sentence(k,t):
    k.neural(t,g='#1F6E8C'); (ry(k,k.X(-400) if not k.v else k.W/2,mood='talk' if t>3.2 else 'calm',look=(1,0),rh=(120,-330)) if not k.v else ry(k,k.W/2,y=k.F+10,s=.86,mood='talk' if t>3.2 else 'calm')); 
    if t<3.2: k.big(k.X(180) if not k.v else k.W/2,k.H*(.42 if not k.v else .26),'Learn one sentence',100,pop(t,1.6),('one',),mw=800)
    for i,(s,at,c) in enumerate((('I can see that something hurt you.',3.3,WH),('I will not argue.',5.2,WH),('I want to understand.',6.5,YE))): k.bub(k.X(200) if not k.v else k.W/2,k.H*((.25+i*.215) if not k.v else (.165+i*.082)),s,pop(t,at),-1 if not k.v and i==0 else 0,60 if not k.v else 52,c,mw=860)
def wait(k,t):
    rm(k,'hall'); dr(k,k.X(-270),k.F,640 if not k.v else 740,.10+.06*math.sin(t)); ry(k,k.X(200),y=k.F+10,mood='calm',look=(-1,0),lh=(-50,-300),rh=(50,-300),front='both'); cx,cy=(k.X(470),k.H*.28) if not k.v else (k.W*.76,k.H*.25); k.circ(cx,cy,104,'#22387F'); k.circ(cx,cy,90,WH); k.line([(cx,cy),(cx+math.cos(t*2)*62,cy+math.sin(t*2)*62)],RED,8); k.line([(cx,cy),(cx+20,cy-44)],'#14204A',11); 
    if t<1.3: T(k,t,'Say it softly',.1,('softly',))
    if t>3.2: k.text(k.W/2 if not k.v else k.W*.36,k.H*(.40 if not k.v else .24),'WAIT.',(230 if not k.v else 170)*min(1.05,pop(t,3.4))+.1,YE,stroke=16)
# ---- part 5
def house(k,t):
    k.sky('night'); [k.circ(k.W*((i*.137)%1),k.H*(.05+(i*.071)%.3),3,WH,.5+.4*math.sin(t*2+i)) for i in range(26)]; x,y=k.W/2,k.F+20; z=1.15 if not k.v else 1.3; k.lay(x,y,z); k.rr(-300,-330,600,330,8,'#C9785A'); k.poly([(-350,-320),(0,-540),(350,-320)],'#5B2B2B'); k.rr(150,-500,60,120,4,'#5B2B2B'); k.rr(-50,-190,100,190,8,'#3A2A1E'); 
    for sx,m in((-1,'emma'),(1,'ryan')): k.rr(sx*185-75,-270,150,130,8,'#FFDf8A'); k.head(sx*185,-196,44,'sad' if m=='emma' else 'worry',(-sx,0),m,0,ESK if m=='emma' else RSK); k.rr(sx*185-3,-270,6,40,1,'#8A5F3A')
    k.end(); 
    if t>2.3: T(k,t,'3 days. No words.',2.5,('no',))
def storm(k,t):
    k.neural(t,g='#A82742'); x,y=k.W/2,k.H*(.52 if not k.v else .43); W=('you laughed','and another thing','why did I smile?','I should have said','he does not care','listen to me','it was my night','not again'); k.head(x,y,190,'calm',(0,0),'emma',0,ESK)
    for i,w in enumerate(W): a=t*.9+i*.785; k.pill(x+math.cos(a)*(600 if not k.v else 330),y+math.sin(a)*(300 if not k.v else 440),w,40,pop(t,.1+i*.12),['#22387F',RED,'#5B3BB0','#1E7A66'][i%4])
def shower(k,t):
    k.neural(t,g='#1F6E8C'); [k.line([(0,i*110),(k.W,i*110)],WH,2,.08) for i in range(20)]; [k.line([(i*110,0),(i*110,k.H)],WH,2,.08) for i in range(20)]; x=k.X(-90); em(k,x,mood='talkangry',rh=(140,-440+math.sin(t*9)*20),shirt=ESK); hx=x+20; hy=k.F-(760 if not k.v else 860); k.line([(hx-220,k.F),(hx-220,hy-20),(hx,hy-20)],'#C9D3E6',18); k.rr(hx-70,hy-20,140,34,14,'#C9D3E6'); R=random.Random(1); [k.line([(hx+R.uniform(-90,90),hy+20+(t*900+i*47)%(k.F-hy)),(hx+R.uniform(-90,90)*0+R.uniform(-90,90),hy+58+(t*900+i*47)%(k.F-hy))],'#9FDCFF',4,.55) for i in range(0)]
    for i in range(40): xx=hx+((i*37)%180)-90; yy=hy+20+(t*900+i*97)%(k.F-hy-60); k.line([(xx,yy),(xx,yy+44)],'#9FDCFF',4,.6)
    k.rr(x-230,k.F-330*Z(k),460,340*Z(k),12,'#F5F0FF'); [k.rr(x-230+i*66,k.F-330*Z(k),30,340*Z(k),6,PNK,.55) for i in range(7)]; k.bub(x+(370 if not k.v else 200),BY(k)+(60 if not k.v else -40),'And ANOTHER thing...',pop(t,.7),-1,58,mw=380)
def bus(k,t):
    k.sky('dusk'); z=1.45 if not k.v else 1.0; x=k.W/2+math.sin(t*9)*2; y=k.F+40; k.lay(x,y,z); k.rr(-520,-400,1040,330,46,YE); k.rr(-520,-150,1040,24,2,'#C28A12'); [k.rr(-480+i*200,-360,170,150,16,'#123050') for i in range(5)]; 
    for i in(0,1,3): k.head(-395+i*200,-262,46,'calm',(0,0),['curly','bald','side'][i%3],0,[SK,'#8E5A3A','#F0C4A0'][i%3])
    k.head(5,-268,58,'happy' if t>1.1 else 'talkangry',(0,-.4),'emma',0,ESK); [ (k.circ(sx*330,-60,66,'#15131F'),k.circ(sx*330,-60,30,'#8A94B8')) for sx in(-1,1)]; k.end(); (k.pill(k.W/2,y-520*z if not k.v else k.H*.30,'I WIN!',74,pop(t,1.1),GRN,'#0B2A18')); [k.rr(k.W-((t*900+i*330)%(k.W+300)),k.F+90,150,10,5,WH,.4) for i in range(6)]
def two(k,t):
    rm(k,'bed'); z=1.3 if not k.v else 1.12; ha=2.6<t; bed(k,k.W/2,k.F+10,z,t,mood='happy' if 1.0<t<2.5 else ('sad' if not ha else 'shock')); cx,cy=(k.X(440),k.H*.20) if not k.v else (k.W*.76,k.H*.21); k.rr(cx-150,cy-66,300,132,26,'#0A1026'); k.text(cx,cy,'2:00',96,CY if int(t*2)%2 else '#8FF0FF'); hrt(k,k.X(-330) if not k.v else k.W*.27,k.H*(.27 if not k.v else .36)-20*math.sin(t*2),.8*pop(t,1.1)*(t<2.6)+.001)
    if ha:
        for i in range(5): x,y=(k.X(-380+i*150),k.H*(.33-.09*(i%2))) if not k.v else (k.W*(.16+.17*i),k.H*(.30+.05*(i%2))); k.text(x,y,'HA',(74+math.sin(t*12+i)*10)*pop(t,2.7+i*.13)+.1,RED,stroke=9)
    if t>4.6: k.pill(k.W/2,k.H*(.10 if not k.v else .145),'START AGAIN',52,pop(t,4.7),YE,'#14204A')
def writes(k,t):
    k.neural(t,g='#A8612B'); px,py,z=(k.X(-200),k.H*.47,1.06) if not k.v else (k.W*.40,k.H*.395,1.18); tq=lambda a,d:max(0,min(1,(t-a)/d)); note(k,px,py,z,[('You made me small in front of people I wanted to impress.',tq(2.7,2.6),pop(t,6.0) if t>6 else 0),('I waited for you to come and find me.',tq(6.9,1.7),pop(t,9.2) if t>9.2 else 0),('I do not want to win. I only want you to ask one more time.',tq(10.2,3.4),pop(t,14.3) if t>14.3 else 0)],t); em(k,k.X(260) if not k.v else k.W*.86,s=Z(k)*(1 if not k.v else .74),mood='sad',look=(-1,.4),lh=(-60,-300),rh=(40,-330),front='both')
def count41(k,t): k.neural(t,g='#A82742'); k.text(k.W/2,k.H*.40,'41',(420 if not k.v else 460)*min(1.05,pop(t,.05))+.1,YE,stroke=18); k.big(k.W/2,k.H*(.68 if not k.v else .58),'all to him. none sent.',76,pop(t,.7),('none',))
def dashman(k,x,y,s,t):
    k.lay(x,y,s); c=k.c
    for i in range(34):
        a=i/34*6.283
        if i%2: c.new_path(); c.arc(0,-508,92,a,a+.18); k.st(WH,8,.75)
    for P in([(-80,-370),(-62,-200),(-56,-10)],[(80,-370),(62,-200),(56,-10)],[(-80,-370),(-30,-408)],[(80,-370),(30,-408)],[(0,-200),(0,-10)]):
        for (a,b),(d,e) in zip(P,P[1:]): n=max(1,int(math.dist((a,b),(d,e))//34)); [k.line([(a+(d-a)*i/n,b+(e-b)*i/n),(a+(d-a)*(i+.5)/n,b+(e-b)*(i+.5)/n)],WH,8,.75) for i in range(n)]
    k.end()
def imagined(k,t):
    k.neural(t,g='#5B3BB0'); a=t<8.0; em(k,k.X(-250),mood='talk' if t<8 else 'angry' if t<9.2 else 'calm',look=(1,0),rh=(130,-420+math.sin(t*7)*20)); s=Z(k)
    if t<9.1: dashman(k,k.X(250),k.F,s,t)
    else: ry(k,k.X(250),mood='worry',look=(-.4,-.6),rh=(76,-540),front='right'); k.text(k.X(250)+190*s,k.F-600*s,'?',190*min(1,pop(t,9.2))+.1,YE,stroke=12)
    if t<1.3: T(k,t,'The danger',.1,('danger',))
    elif t<6.3: T(k,t,'He was never there',4.0,('never',)) if t>4 else k.bub(k.X(-150),BY(k),'I told you a hundred times!',pop(t,1.5),-1,54,mw=560)
    elif t<9.1: k.bub(k.X(-110),BY(k),'He knows exactly what he did.',pop(t,6.9),-1,56,YE,mw=560)
    else: T(k,t,'He does not know',9.2,('not',))
def illusion(k,t): k.neural(t,g='#1F6E8C'); (k.big(k.W/2,k.H*(.40 if not k.v else .38),'The Illusion of Transparency',130 if not k.v else 118,pop(t,1.9),('illusion','transparency'),mw=k.W*.8) if t>1.8 else k.big(k.W/2,k.H*(.40 if not k.v else .38),'Psychologists have a name for this',84,pop(t,.1),('name',),mw=k.W*.7)); [k.c.new_path() or k.c.arc(k.W/2,k.H*.40,300+i*70+math.sin(t*2+i)*16,0,7) or k.st(CY,4,.25-.05*i) for i in range(4)]
def faces(k,t):
    k.neural(t,g='#A82742'); 
    for i,(lab,m,at) in enumerate((('WHAT SHE FEELS','sad',.1),('WHAT HE SEES','calm',2.9))):
        x,y=(k.X(-300+i*600),k.H*.49) if not k.v else (k.W/2,k.H*(.275+i*.265)); q=pop(t,at); r=170 if not k.v else 145
        if q<.03: continue
        k.lay(x,y,q); k.rr(-300,-290 if not k.v else -230,600,(560 if not k.v else 450),40,'#22387F' if i==0 else '#1E5A52'); k.head(0,26,r,m,(0,0),'emma',0,ESK); 
        if i==0: [k.ell(sx*62,60+((t*90+j*60)%130),9,14,'#8FE6FF',.95) for sx in(-1,1) for j in(0,1)]
        k.pill(0,-250 if not k.v else -205,lab,44,1,RED if i==0 else GRN,WH if i==0 else '#0B2A18'); (k.bub(190,-120,'fine',pop(t,3.3),-1,40) if i else 0); k.end()
def wall2(k,t):
    v=k.v; k.neural(t)
    if not v: k.grad(0,0,k.W/2,k.H,'#1D4A5E','#0F2230'); k.grad(k.W/2,0,k.W/2,k.H,'#5E3330','#241418'); k.rr(k.W/2-14,0,28,k.H,2,'#E8ECF8'); B=((k.W*.25,k.F),(k.W*.75,k.F)); z=.98
    else: k.grad(0,0,k.W,k.H*.42,'#1D4A5E','#0F2230'); k.grad(0,k.H*.42,k.W,k.H*.58,'#5E3330','#241418'); k.rr(0,k.H*.42-12,k.W,24,2,'#E8ECF8'); B=((k.W/2,k.H*.41),(k.W/2,k.H*.735)); z=1.1
    bed(k,*B[0],z,t,mood='sad'); bed(k,*B[1],z,t+1,hair='ryan',mood='worry',skin=RSK,bl=RUST)
    if t>3.2: x,y=(B[1][0]+90,k.H*.30) if not v else (k.W*.66,k.H*.545); cloud(k,x,y,.78*pop(t,3.3)); suit(k,x,y+118,.62*pop(t,3.6)+.001); [k.circ(B[1][0]-150*z+i*46,B[1][1]-(310+i*24)*z,10+i*5,WH,.95) for i in(0,1)]
# ---- part 6
def reads(k,t):
    rm(k,'kitchen'); x=k.X(0); down=ez(t,5.0,.5); 
    if t<5.2: k.neural(t,g='#A8612B'); px,py,z=(k.X(-230),k.H*.47,1.06) if not k.v else (k.W*.40,k.H*.395,1.15); n=lambda a:max(0,min(1,(t-a)/.9)); note(k,px,py,z,[('You made me small.',n(1.2),None),('I waited for you.',n(2.7),None),('Ask one more time.',n(3.6),None),('. . . . . . . . .',n(4.4),None)],t,cnt=41); ry(k,k.X(250) if not k.v else k.W*.85,s=Z(k)*(1 if not k.v else .76),mood='worry' if t<3 else 'sad',look=(-1,.3),lh=(-90,-330)); return
    ry(k,k.X(220),mood='sad',look=(-1,.6),lh=(-120,-300)); table(k,k.X(-60),480,h=250); k.lay(k.X(-60),k.F-262,1.3); k.rr(-70,-14,140,18,8,'#0A1026'); k.end(); T(k,t,'Not his to read',5.6,('not',))
def sitp(k,x,h,flip=1,s=None,**a): s=s or Z(k); D=dict(hair='emma',skin=ESK,shirt=TEAL,pants='#39406E') if h=='e' else dict(hair='ryan',skin=RSK,shirt=RUST,pants='#2E3A63'); k.ell(x+30*flip,k.F+34,170*s,16*s,'#000000',.3); a.setdefault('lh',(-60,-90)); a.setdefault('rh',(70,-90)); k.man(x,k.F+30,s,sit=165,lf=(80*flip,0),rf=(150*flip,0),front='both',**{**D,**a})
def floor(k,t):
    rm(k,'kitchen'); counter(k,k.X(330) if not k.v else k.X(300),420,300); sitp(k,k.X(180),'r',-1,mood='sad',look=(-.6,.8) if t<4 else (-1,-.6)); g=ez(t,2.0,1.3); w=math.sin(t*9)*34*(g<.98); 
    if t>1.9: em(k,k.X(-640+330*g) if not k.v else k.X(-560+290*g),mood='shock' if t>3.4 else 'calm',look=(1,.6),lf=(-44-w,0),rf=(44+w,0)); 
    k.lay(k.X(20),k.F+34,1.1); k.glow(0,-10,150,CY,.6); k.rr(-60,-10,120,15,6,'#0A1026'); k.rr(-52,-12,104,5,2,CY); k.end()
def nine(k,t): rm(k,'kitchen'); counter(k,k.X(330) if not k.v else k.X(300),420,300); sitp(k,k.X(190),'r',-1,mood='talksad',look=(-1,-.2)); sitp(k,k.X(-210),'e',1,mood='worry',look=(1,0)); (T(k,t,'9 years. Never told her.',1.6,('never',)))
def momgone(k,t):
    rm(k,'past'); gone=t>3.2; k.man(k.X(-270),k.F+6,Z(k)*.66,hair='ryank',skin=RSK,shirt=GRN,mood='worry' if not gone else 'shock',look=(1,-.2),lf=(-34,0),rf=(34,0)); k.pill(k.X(-270),k.F-(530 if not k.v else 600),'AGE 10',44,pop(t,.2))
    if not gone: who(k,k.X(130),hair='mom',skin=RSK,shirt='#8F6FB8',pants='#4A3A5E',mood='sad',look=(1,.4)); suit(k,k.X(360) if not k.v else k.X(390),k.F,.8); n=int(min(7,1+t*2.2)); k.pill(k.X(130),BY(k)+20,f'DAY {n}: silent',50,1,'#22387F')
    else: dr(k,k.X(150),k.F,620 if not k.v else 720,.95); u=t-3.2; k.ell(k.X(380),k.F+2,110,12,'#000000',.35); T(k,t,'The suitcase was gone',3.9,('gone',))
def hears(k,t):
    k.neural(t,g='#A82742'); s=Z(k); em(k,k.X(-290) if not k.v else k.X(-270),mood='sad',look=(.8,.4)); ry(k,k.X(290) if not k.v else k.X(270),mood='worry' if t<3.4 else 'shock',look=(-1,0),lh=(-80,-500),front='both'); 
    if t<3.4: k.bub(k.X(-190) if not k.v else k.X(-120),BY(k),"I'm hurt",pop(t,2.0),-1,64,mw=400); [k.c.new_path() or k.c.arc(k.X(-150),k.F-420*s,70+((t*160+i*90)%270),-.5,.5) or k.st(CY,7,max(0,.7-((t*160+i*90)%270)/400)) for i in range(3)]
    else: k.glow(k.W/2,k.F-300*s,360,RED,.6); suit(k,k.W/2,k.F-90*s,1.15*pop(t,3.5)); T(k,t,'I hear a suitcase',3.6,('suitcase',))
def stillE(k,t): k.neural(t,g='#1F6E8C'); z=1+.10*ez(t,0,1.6); em(k,k.W/2,y=k.F+300*z,s=Z(k)*1.65*z,mood='shock' if t<.7 else 'sad',look=(0,0)); [k.ell(k.W/2+sx*56*z,k.F-(490 if not k.v else 610)*z+((t*120)%110),8,13,'#8FE6FF',.9) for sx in(-1,1)] if t>.6 else 0
def peace(k,t):
    v=k.v; k.neural(t); A=((('#1D5E66','#10303A'),'SHE THOUGHT','"I keep the peace"'),(('#7A3B2A','#331A1A'),'HE HEARD','"The door..."'))
    for i,((c1,c2),a,b) in enumerate(A):
        x0,y0,w,h=(i*k.W/2,0,k.W/2,k.H) if not v else (0,k.H*(.115+i*.305),k.W,k.H*.30); k.c.save(); k.c.rectangle(x0,y0,w,h); k.c.clip(); k.grad(x0,y0,w,h,c1,c2); cx=x0+w*(.5 if not v else .28); fy=(k.F+40) if not v else y0+h+190; f=em if i==0 else ry; f(k,cx,y=fy,s=.9 if not v else .98,mood='calm' if i==0 else 'worry',look=(0,0) if i==0 else (1,0),lh=(-60,-330) if i==0 else None,rh=(60,-330) if i==0 else (96,-520),front='both' if i==0 else 'right'); tx=x0+w*(.5 if not v else .68); q=pop(t,.2 if i==0 else 3.2); k.pill(tx,y0+(150 if not v else h*.32),a,46,q,'#22387F' if i==0 else RED,YE if i==0 else WH); k.big(tx,y0+(245 if not v else h*.60),b,52,q,(),mw=w*(.9 if not v else .56)); k.c.restore()
def afraid(k,t):
    k.neural(t,g='#5B3BB0'); em(k,k.X(-290) if not k.v else k.X(-250),mood='worry',lh=(-20,-420),rh=(20,-420),front='both',look=(1,0)); ry(k,k.X(290) if not k.v else k.X(250),mood='talkangry' if 2.8<t<4.3 else 'worry',look=(-1,0),lh=(-140,-430)); k.pill(k.X(-290) if not k.v else k.X(-250),BY(k),'SILENT',54,pop(t,.3),'#22387F'); k.pill(k.X(290) if not k.v else k.X(250),BY(k),'LOUD',54,pop(t,3.0)); 
    if t>1.4: k.big(k.W/2,k.H*(.52 if not k.v else .335),'AFRAID',88 if not k.v else 84,pop(t,1.6)*(1+.05*(4.3<t)*math.sin(t*8)),('afraid',)); k.line([(k.X(-200),BY(k)+50),(k.W/2-120,k.H*(.52 if not k.v else .335)-50)],YE,8,ez(t,1.8,.5)); k.line([(k.X(200),BY(k)+50),(k.W/2+120,k.H*(.52 if not k.v else .335)-50)],YE,8,ez(t,4.3,.5))
def same(k,t): k.neural(t,g='#A82742'); em(k,k.X(-240),mood='sad',look=(.6,0),rh=(110,-330)); ry(k,k.X(240),mood='sad',look=(-.6,0),lh=(-110,-330)); q=pop(t,2.3); y=BY(k)-(10 if not k.v else 40); (k.lay(k.W/2,y,q),k.rr(-470,-84,940,168,50,YE),k.poly([(-260,76),(-300,140),(-200,80)],YE),k.poly([(260,76),(300,140),(200,80)],YE),k.text(0,0,'Do not leave me alone with this.',52,'#14204A'),k.end()) if q>.02 else 0
def askagain(k,t):
    rm(k,'kitchen'); sitp(k,k.X(230),'r',-1,mood='talk' if 2.1<t<6.6 else 'calm',look=(-1,0),lh=(-120,-150)); sitp(k,k.X(-230),'e',1,mood='sad',look=(.8,.4)); 
    if 1.9<t<3.6: k.bub(k.X(170),BY(k)+(60 if not k.v else 120),"What's wrong?",pop(t,2.1),1,58); k.cross(k.X(170),BY(k)+(60 if not k.v else 120),90,pop(t,2.7),RED,22)
    elif t>4.0: k.bub(k.X(120),BY(k)+(60 if not k.v else 110),'What did it feel like, when I said that?',pop(t,4.4),1,56,YE,mw=640)
    else: T(k,t,'One more time',.4,('more',))
def answers(k,t): rm(k,'kitchen'); sitp(k,k.X(230),'r',-1,mood='sad',look=(-1,0)); sitp(k,k.X(-230),'e',1,mood='talksad' if t>2.4 else 'sad',look=(1,0),rh=(140,-150)); (k.bub(k.X(-90),BY(k)+(60 if not k.v else 110),'It felt like you were on THEIR side.',pop(t,2.6),-1,58,mw=620) if t>2.4 else T(k,t,'After 3 days',.3,('3',)))
# ---- part 7
def fridge(k,x,y,z,qs,mag=1): k.lay(x,y,z); k.rr(-230,-900,460,900,36,'#DDE6F5'); k.rr(-230,-620,460,10,2,'#9FB0D0'); k.rr(170,-820,20,150,8,'#9FB0D0'); k.rr(170,-560,20,220,8,'#9FB0D0'); k.rr(-190,-560,320,400,8,'#FFF7DC'); k.circ(-30,-556,16,RED); k.text(-30,-506,'OUR RULES',38,RED); [ (k.text(-166,-430+i*88,f'{i+1}.',42,'#14204A',an='lm'),k.text(-118,-430+i*88,s,36,'#14204A','ExtraBold','lm')) for i,(s,q) in enumerate(qs) if q>.3]; k.end()
def frscene(k,t): rm(k,'kitchen'); fridge(k,k.X(0),k.F+16,.86 if not k.v else 1.0,[('name it',pop(t,2.4)),('end it',pop(t,3.0)),('stay near',pop(t,3.6))]); em(k,k.X(-380) if not k.v else k.X(-390),s=Z(k)*(1 if not k.v else .8),mood='sad' if t<2.2 else 'calm',look=(1,0),rh=(130,-430) if t>2 else None); ry(k,k.X(380) if not k.v else k.X(390),s=Z(k)*(1 if not k.v else .8),mood='calm',look=(-1,0))
def rl(n,ttl,hl,art):
    def f(k,t): k.neural(t,g=['','#1F6E8C','#5B3BB0','#1E7A66'][n]); y=k.H*(.135 if not k.v else .185); k.lay(k.W*(.5 if k.v else .5),y,1); k.end(); art(k,t); w=font('Black',72 if not k.v else 60).getlength(ttl); k.lay(k.W/2-w/2-70,y,pop(t,.05)+.001); k.circ(0,0,58,YE); k.text(0,0,str(n),76,'#14204A'); k.end(); k.big(k.W/2+30,y,ttl,72 if not k.v else 60,pop(t,1.0),hl,mw=k.W)
    return f
def r1(k,t):
    em(k,k.X(-330) if not k.v else k.W/2,mood='calm' if t<5 else 'talksad',look=(.5,0)); W=("I'm",'hurt.','I','need','time.'); A=(6.6,7.0,8.1,8.3,8.6)
    for i,(w,a) in enumerate(zip(W,A)): x,y=(k.W*(.42,.53,.65,.75,.87)[i],k.H*.46) if not k.v else (k.W/2+(i-2)*196,k.H*.285); k.bub(x,y,w,pop(t,a),0,48,YE if t>10.6 else WH,mw=400); (k.text(x,y+96,str(i+1),50,CY,stroke=6) if t>10.4+i*.12 else 0)
def r2(k,t):
    if t<6.0:
        em(k,k.X(-330) if not k.v else k.W/2,mood='calm' if t<2.8 else 'talk',look=(.5,0)); k.bub(k.X(180) if not k.v else k.W/2,k.H*(.36 if not k.v else .262),'I will talk after dinner.',pop(t,2.9),-1 if not k.v else 0,60,mw=760); k.bub(k.X(180) if not k.v else k.W/2,k.H*(.62 if not k.v else .325),'Tomorrow morning.',pop(t,4.6),0,60,YE,mw=760); return
    if t<11.2: cx,cy,r=k.W/2,k.H*(.50 if not k.v else .42),(230 if not k.v else 290); u=t-6; g=min(1,u/4.4); k.glow(cx,cy,r*2,CY,.4); k.circ(cx,cy,r,'#22387F'); k.c.new_path(); k.c.arc(cx,cy,r,-1.57,-1.57+6.283*g+.01); k.st(YE,26); k.text(cx,cy-20,str(int(20*g)),200,WH); k.text(cx,cy+100,'minutes',54,CY); return
    dr(k,k.W/2,k.F,560 if not k.v else 700,.9*(1-ez(t,12.4,1.4))); ry(k,k.X(330),s=Z(k)*.86,mood='sad',look=(-1,0)); (k.pill(k.W/2,k.H*(.40 if not k.v else .42),'GOODBYE?',74,pop(t,13.0)) if t>12.9 else 0)
def r3(k,t):
    dx=k.X(-290); dr(k,dx,k.F,600 if not k.v else 740,.08); g=ez(t,5.7,1.2); back=ez(t,9.3,1.6); w=math.sin(t*9)*32*((3.9<t<6.6) or t>9.3); x=k.X(260-250*g+430*back); hold=t<7.0
    ry(k,x,mood='talk' if 7.6<t<9 else 'happy' if t>3.7 else 'calm',look=(-1,.3) if t<9.3 else (1,0),lh=(-110,-330) if hold else None,rh=(110,-330) if t>3.8 else None,lf=(-44-w,0),rf=(44+w,0)); 
    if t>3.8: k.cup(x+116*Z(k),k.F-350*Z(k),1.3,t); (k.cup(x-116*Z(k),k.F-350*Z(k),1.3,t+1) if hold else k.cup(dx+(190 if not k.v else 210),k.F-10,1.5,t+1))
    if 7.5<t<9.4: k.bub(x+(120 if not k.v else 120),k.H*(.27 if not k.v else .28),'I am here.',pop(t,7.6),-1,66,YE)
def forty(k,t):
    k.neural(t,g='#1E7A66'); by=k.H*(.74 if not k.v else .66); T(k,t,'The first try',.2,('first',)); H=430 if not k.v else 620
    for i,(lab,h,at,col) in enumerate((('3 days',H,.8,RED),('40 min',46,3.4,GRN))): x=k.X(-230+i*460); g=ez(t,at,1.0); k.rr(x-120,by-h*g-4,240,h*g+4,min(20,h*g/2+2),col); (k.text(x,by-h*g-60,lab,76,WH if i==0 else YE,stroke=8) if t>at else 0); k.text(x,by+42,['before','now'][i],44,CY,'ExtraBold')
    k.line([(k.X(-420),by),(k.X(420),by)],WH,6,.6)
def knock(k,t):
    rm(k,'hall'); dx=k.X(-230); dr(k,dx,k.F,640 if not k.v else 740,0); n=t>3.6; j=math.sin(t*16)*22*n; ry(k,k.X(130),mood='worry',look=(-1,0),lh=(-150-abs(j),-430)); 
    if n: [k.pill(dx+(-60+i*70),k.H*(.36+.11*i if not k.v else .38+.07*i),'KNOCK',50,pop(t,3.7+i*.45),YE,'#14204A') for i in range(3)]
    T(k,t,'Not perfect' if t<3.6 else 'Too many knocks',.2 if t<3.6 else 3.6,('not','many'))
def wayback(k,t):
    k.sky('dusk'); c=k.c; hx,hy=k.W/2,k.H*(.40 if not k.v else .40); k.glow(hx,hy,360,YE,.6); k.lay(hx,hy+30,.55); k.rr(-150,-170,300,170,6,'#C9785A'); k.poly([(-190,-160),(0,-300),(190,-160)],'#5B2B2B'); k.rr(-34,-110,68,110,6,YE); k.rr(70,-130,52,52,4,YE); k.rr(-122,-130,52,52,4,YE); k.end(); c.new_path(); c.move_to(k.W/2-20,hy+30); c.curve_to(k.W/2+160,hy+140,k.W/2-260,k.F-60,k.W/2-280,k.H); c.line_to(k.W/2+280,k.H); c.curve_to(k.W/2+200,k.F-80,k.W/2+260,hy+150,k.W/2+20,hy+30); c.close_path(); k.f('#F2D28A',.9); g=ez(t,3.4,3.0); d=240-150*g; w=math.sin(t*6)*24*(g<.98)*(t>3.4); s=Z(k)*(.86 if not k.v else .84); em(k,k.W/2-d,y=k.F+70,s=s,mood='sad' if t<3.4 else 'happy',look=(1,0),rh=(110,-300) if g>.8 else None,lf=(-44-w,0),rf=(44+w,0)); ry(k,k.W/2+d,y=k.F+70,s=s,mood='sad' if t<3.4 else 'happy',look=(-1,0),lh=(-110,-300) if g>.8 else None,lf=(-44+w,0),rf=(44-w,0)); 
    T(k,t,'So they tried again' if t<1.2 else ('Trust is not "never hurt"' if t<4.6 else 'It is knowing the way back'),.05 if t<1.2 else (1.3 if t<4.6 else 4.7),('again','trust','way','back')); (hrt(k,k.W/2,k.F-330*s,.35*pop(t,6.0)) if t>6 else 0)
# ---- part 8 (16:9 only)
def careful(k,t): k.neural(t,g='#A8612B'); k.lay(k.W/2,k.H*.42,pop(t,.05)*(1+.03*math.sin(t*8))); k.poly([(0,-250),(280,210),(-280,210)],YE); k.poly([(0,-196),(232,184),(-232,184)],'#14204A'); k.text(0,54,'!',260,YE); k.end(); (k.big(k.W/2,k.H*.74,'Not every silence is pain',84,pop(t,1.6),('not','pain')) if t>1.5 else 0)
def control(k,t):
    k.neural(t,a='#2A0F1C',g='#A82742'); who(k,k.X(330),mood='calm',hair='side',skin='#F0C4A0',shirt='#3A3F55',pants='#1E2233',look=(1,0),lh=(-50,-300),rh=(50,-300),front='both'); who(k,k.X(-260),s=Z(k)*(1-.22*ez(t,3,3)),mood='sad' if t>2.5 else 'worry',hair='boy',skin='#8E5A3A',shirt=GRN,look=(1,-.3),rh=(130,-430)); 
    if t<2.6: T(k,t,'Silence as control',.4,('control',))
    else: k.bub(k.X(-150),BY(k),"I'm sorry... for what?",pop(t,4.7)*(t<8.3),-1,58,mw=700); (k.pill(k.X(330),BY(k)+20,'DAY 4',50,pop(t,3),'#22387F'))
    if t>7.2: k.big(k.W/2-60,BY(k),'PUNISHMENT',110,pop(t,8.4),('punishment',))
def compare(k,t):
    k.neural(t); 
    for i,(a,b,h,s,at,c) in enumerate((('HURT','to protect',0,TEAL,.1,'#1E5A52'),('CONTROL','to make you beg',1,'#3A3F55',2.9,'#6B1E30'))):
        x=k.X(-310+i*620); q=pop(t,at); 
        if q<.03: continue
        k.lay(x,k.H*.44,q); k.rr(-370,-340,740,690,44,c); k.head(0,-30,122,'sad' if i==0 else 'angry',(0,.4) if i==0 else (0,0),'emma' if i==0 else 'side',0,ESK if i==0 else '#F0C4A0'); k.text(0,-272,a,76,YE); k.text(0,220,'goes quiet',46,WH,'ExtraBold'); k.text(0,286,b,58,WH); k.end()
def nobeg(k,t): k.neural(t,g='#1E7A66'); who(k,k.X(-330),mood='calm',hair='boy',skin='#8E5A3A',shirt=GRN,look=(1,0),lh=(-96,-230),rh=(96,-230)); k.big(k.X(200),k.H*.42,'Do not beg',150,pop(t,1.4),('not',),mw=1000)
def kindly(k,t): rm(k,'hall'); em(k,k.X(-260),mood='sad' if t<3.4 else 'calm',look=(.8,0)); k.big(k.X(220),k.H*.40,'Your silence is not a crime' if t>3.3 else 'If you are the silent one...',88,pop(t,3.4 if t>3.3 else .3),('not','silent'),mw=820)
def unsent(k,t): k.neural(t,g='#A8612B'); note(k,k.X(-280),k.H*.47,1.06,[('It hurt me.',1,1.),('I miss you.',1,1.),('Please ask me.',1,1.)],t,cnt=41); k.big(k.X(260),k.H*.42,'Nobody can answer a message you never sent',84,pop(t,.4),('never','sent'),mw=860)
def sendone(k,t):
    k.neural(t,g='#1E7A66'); em(k,k.X(-420),mood='worry' if t<2.6 else 'happy',look=(1,0),rh=(120,-420)); ry(k,k.X(420),mood='calm' if t<3.2 else 'happy',look=(-1,0)); R=random.Random(3)
    for i in range(41): a=i%9; k.rr(k.W/2-330+a*74,k.H*.60-(i//9)*58,62,42,14,'#F2B52E',.9 if t<1.6 else max(.12,.9-(t-1.6)))
    g=ez(t,2.6,.9); (k.lay(k.X(-240+480*g),k.H*.27-90*math.sin(g*3.14),1.0),k.rr(-120,-58,240,116,34,YE),k.text(0,0,'Send 1',56,'#14204A'),k.end()) if t>2.4 else 0
def lastline(k,t): rm(k,'morning'); note(k,k.X(-260),k.H*.47,1.06,[('You made me small.',1,1.),('I waited for you.',1,1.),('I told him. He listened.',max(0,min(1,(t-4.0)/2.6)),None)],t,title='Notes'); em(k,k.X(200),s=Z(k)*.95,mood='calm' if t<4 else 'happy',look=(-1,.2),lh=(-120,-330)); (ry(k,k.X(440),s=Z(k)*.95,mood='happy',look=(-1,0)) if t>5.6 else 0); (k.check(k.X(-90),k.H*.72,52,pop(t,6.6)))
def question(k,t):
    k.neural(t,g='#5B3BB0'); T(k,t,'When you are hurt...',1.0,('hurt',)); 
    for i,(s,at,c) in enumerate((('TALK',2.3,TEAL),('SILENT',3.3,'#22387F'))): x=k.X(-300+i*600); q=pop(t,at); (k.lay(x,k.H*.50,q),k.rr(-250,-220,500,440,50,c),k.head(0,-66,98,'talk' if i==0 else 'calm',(0,0) if i==0 else (0,.8),'ryan' if i==0 else 'emma',0,RSK if i==0 else ESK),k.text(0,160,s,80,YE),k.end()) if q>.03 else 0
def comments(k,t):
    k.neural(t); k.big(k.W/2,k.H*.13,'Write one word',90,pop(t,.2),('one','word')); H=['curly','zoya','ryan','emma','old','side','boy','mom']
    for i in range(8):
        q=pop(t,.8+i*.3); x=k.W*(.29 if i%2==0 else .71); y=k.H*(.29+(i//2)*.145)
        if q>.05: k.lay(x,y,q); k.rr(-330,-62,660,124,34,WH); k.lay(-265,8,.42); k.head(0,0,100,'happy',(0,0),H[i],0,['#8E5A3A',SK,RSK,ESK][i%4]); k.end(); k.text(-190,0,['silent','talk','silent','silent','talk','silent','talk','silent'][i],56,'#14204A',an='lm'); hrt(k,262,0,.24); k.end()
def share(k,t):
    k.sky('night'); [k.circ(k.W*((i*.137)%1),k.H*(.05+(i*.071)%.3),3,WH,.5+.4*math.sin(t*2+i)) for i in range(26)]; em(k,k.X(-360),mood='sad' if t<4.4 else 'happy',look=(1,0),rh=(130,-430)); ry(k,k.X(360),mood='worry' if t<4.4 else 'happy',look=(-1,0),lh=(-130,-430)); g=ez(t,2.6,1.6); (k.lay(k.X(-200+400*g),k.H*.34-60*math.sin(g*3.14),1),k.rr(-110,-72,220,144,26,RED),k.poly([(-26,-38),(-26,38),(42,0)],WH),k.end()) if t>2.4 else 0
    if t>4.3: k.big(k.W/2,k.H*.15,'The message they could not send',74,pop(t,4.5),('message',))
SC={1:[(0,p1a),(2,lambda k,t:wallsplit(k,t,1)),(3,punish),(5,ptable),(7,fortyone),(10,foryou),(11,five)],
2:[(0,title(1,'I am too full to talk',('full',),t1)),(2,dinner),(6,fork),(9,carin),(12,body),(16,flood),(17,crowd),(19,jamw),(20,shout),(21,patience)],
3:[(0,title(2,'I learned this when I was small',('small',),t2)),(2,seven),(4,father),(8,pillow('k')),(10,mirror),(11,goodgirl),(12,rules2),(15,vanish),(17,years),(18,pillow('e',None)),(19,samegirl),(21,ask),(23,hugkid)],
4:[(0,title(3,'I am checking if it is safe',('safe',),t3)),(2,coffee),(5,twosec),(8,slam),(11,signals),(16,fragile),(18,rulebook),(20,grows),(23,trust),(25,sentence),(29,wait)],
5:[(0,title(4,'I am still talking to you. Only in my head.',('still','head'),t4)),(3,house),(5,storm),(6,shower),(7,bus),(8,two),(10,writes),(19,count41),(20,imagined),(24,illusion),(26,faces),(28,wall2)],
6:[(0,title(5,'Please, come and find me',('find',),t5)),(2,reads),(4,floor),(8,nine),(9,momgone),(11,hears),(13,stillE),(14,peace),(16,afraid),(18,same),(20,askagain),(23,answers)],
7:[(0,frscene),(2,rl(1,'Silence needs a name',('name',),r1)),(8,rl(2,'Silence needs an end',('end',),r2)),(14,rl(3,'Stay near',('near',),r3)),(20,forty),(22,knock),(24,wayback)],
8:[(0,careful),(2,control),(6,compare),(8,nobeg),(9,kindly),(11,unsent),(12,sendone),(14,lastline),(18,question),(20,comments),(23,share)]}
