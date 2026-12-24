from base import *
import base
_h2=K.head
HC={'maya':('#3B2230','#26141F','#7A4A66'),'sana':('#1E1622','#120C16','#5A4668'),'lena':('#E3B25C','#B98435','#F8DDA0'),'nina':('#2A1B1B','#1A1010','#6B4646'),'sara':('#7A3E22','#552813','#B8693E')}
def lash(s,sx):
    for a,b in((25,-15),(30,-6)): s.line([(sx*(36+a*.72),2+b*.9),(sx*(36+a*1.12),2+b*1.7)],'#201A2B',5)
def head3(s,x,y,r,mood='calm',look=(0,0),hair='safin',tilt=0,skin=SK,**k):
    c=s.c
    if hair in HC:
        A,B,G=HC[hair]; s.lay(x,y,r/100,tilt); c.new_path(); c.move_to(-94,-50); c.curve_to(-150,10,-116,70,-146,150); c.curve_to(-150,196,-96,204,-60,170); c.line_to(60,170); c.curve_to(96,204,150,196,146,150); c.curve_to(116,70,150,10,94,-50); c.close_path(); s.f(B)
        for sx in(-1,1): c.new_path(); c.move_to(sx*112,20); c.curve_to(sx*98,70,sx*128,110,sx*116,168); s.st(G,5,.45)
        s.end(); K_old(s,x,y,r,mood,look,'none',tilt,skin,**k); s.lay(x,y,r/100,tilt)
        c.new_path(); c.move_to(-101,40); c.curve_to(-132,-96,-66,-146,8,-140); c.curve_to(84,-144,132,-92,101,40); c.curve_to(94,-4,84,-34,58,-70); c.curve_to(10,-44,-50,-40,-78,-24); c.curve_to(-92,-4,-96,16,-101,40); s.f(A); c.new_path(); c.move_to(-52,-104); c.curve_to(-14,-126,36,-124,70,-92); s.st(G,9,.75)
        bl=k.get('blink') or mood=='happy' or (int(getattr(s,'t',0)*30+x)%113<4)
        for sx in(-1,1):
            s.ell(sx*60,38,17,9,'#F2607A',.38); s.circ(sx*95,52,8,YE); s.circ(sx*95,68,5,YE)
            if not bl: lash(s,sx)
        if not mood.startswith('talk') and mood in('calm','sad','worry','tired'): c.new_path(); (c.arc(0,52,24,.5,2.64) if mood=='calm' else c.arc(0,86,22,3.75,5.67)); s.st('#D8385A',9)
        s.end(); return
    if hair in('granny','grandpa'):
        if hair=='granny': s.lay(x,y,r/100,tilt); s.circ(0,-138,40,'#D6DAE6'); s.end()
        K_old(s,x,y,r,mood,look,'none',tilt,skin,**k); s.lay(x,y,r/100,tilt)
        if hair=='granny':
            c.new_path(); c.move_to(-100,20); c.curve_to(-120,-100,-60,-134,0,-132); c.curve_to(60,-134,120,-100,100,20); c.curve_to(90,-40,50,-70,0,-72); c.curve_to(-50,-70,-90,-40,-100,20); s.f('#E4E8F2')
        else:
            for sx in(-1,1): s.ell(sx*92,-14,20,40,'#D6DAE6')
            c.new_path(); c.move_to(-46,48); c.curve_to(-24,30,24,30,46,48); c.curve_to(24,60,-24,60,-46,48); s.f('#E4E8F2')
        for sx in(-1,1): c.new_path(); c.arc(sx*37,4,30,0,7); s.st('#6B5140',5)
        s.line([(-7,2),(7,2)],'#6B5140',5); s.end(); return
    _h2(s,x,y,r,mood,look,hair,tilt,skin,**k)
import ext as _e
K_old=lambda s,x,y,r,m,l,h,t,sk,**k:_e.head(s,x,y,r,m,l,h,t,sk,**k)
K.head=head3
FEM='#F6CFB0'
CH=dict(daniel=dict(hair='side',skin='#F0C4A0',shirt='#3F7FBF',pants='#2A2F45'),dadd=dict(hair='grandpa',skin='#F0C4A0',shirt='#7A6A9A',pants='#3A3550'),hamza=dict(hair='safin',skin=SK,shirt='#2F9E8B',pants='#27304F'),sana=dict(hair='sana',skin='#EDBE98',shirt='#E0457B',pants='#5A2347'),maya=dict(hair='maya',skin='#E8B48C',shirt='#8B6FD6',pants='#2F2A55'),bro=dict(hair='curly',skin='#C98A5E',shirt='#F2A33A',pants='#2E3A63'),oldm=dict(hair='grandpa',skin='#D9A47C',shirt='#8C6A4A',pants='#4B4A5E'),helper=dict(hair='boy',skin='#E0A878',shirt='#4CC3E8',pants='#33457F'),tariq=dict(hair='boy',skin=SK,shirt='#37B27A',pants='#33457F',lf=(-34,0),rf=(34,0)),bully=dict(hair='side',skin='#F0C4A0',shirt='#D8434B',pants='#2A2F45',lf=(-34,0),rf=(34,0)),lena=dict(hair='lena',skin=FEM,shirt='#2FA8C9',pants='#34406E'),hus=dict(hair='ryan',skin='#E6AE86',shirt='#8A9A4B',pants='#2E3A4A'),sam=dict(hair='curly',skin='#8E5A3A',shirt='#F4F6FC',pants='#27304F'),granny=dict(hair='granny',skin='#EBC2A0',shirt='#B06A9A',pants='#5A4A6A'),boss=dict(hair='side',skin='#F0C4A0',shirt='#2C3A66',pants='#1E2540'),bilal=dict(hair='safin',skin=SK,shirt='#F5B81C',pants='#33457F'),sis=dict(hair='sana',skin='#EDBE98',shirt='#37B27A',pants='#2F5A4A'),omar=dict(hair='curly',skin='#B97A4E',shirt='#E8743B',pants='#2A2F45'),nina=dict(hair='nina',skin='#F4CBAA',shirt='#E86A9A',pants='#4A2F55'),neigh=dict(hair='bald',skin='#D9A47C',shirt='#5F7FB8',pants='#2A2F45'),yusuf=dict(hair='safin',skin='#C98A5E',shirt='#3D8BFF',pants='#27304F'),broom=dict(hair='cap',skin='#E0A878',shirt='#6E7F5A',pants='#3B3A4A'),sara=dict(hair='sara',skin=FEM,shirt='#F2B52E',pants='#3E4A7A'),joker=dict(hair='side',skin='#E6AE86',shirt='#B8433F',pants='#27304F'),loud=dict(hair='ryan',skin='#F0C4A0',shirt='#E5343D',pants='#1E2540'),calm=dict(hair='safin',skin='#B97A4E',shirt='#2F9E8B',pants='#27304F'),guide=dict(hair='safin',skin=SK,shirt='#F5B81C',pants='#33457F'))
BGS=dict(night='night',kitchen='kitchen',bed='bed',hall='hall',morning='morning',past='past',dinner='dinner')
def bgd(k,b,t):
    if b in BGS: rm(k,b)
    elif b in('day','dusk','nightsky'): k.sky('night' if b=='nightsky' else b)
    else: k.neural(t,g=b,seed=len(b)+int(b[1:3],16)%17)
def c_(k,n,x,**a): s=a.pop('s',1.); y=a.pop('y',k.F); who(k,k.X(x),y,Z(k)*s,**{**CH[n],**a})
AR=dict(up=dict(lh=(-130,-520),rh=(130,-520)),fold=dict(lh=(-60,-300),rh=(60,-300),front='both'),point=dict(rh=(150,-420)),pointl=dict(lh=(-150,-420)),face=dict(lh=(-50,-470),rh=(50,-470),front='both'),chin=dict(rh=(70,-470),front='right'),give=dict(rh=(130,-330)),givel=dict(lh=(-130,-330)),wave=dict(rh=(120,-500)),wavel=dict(lh=(-120,-500)),none={})
def sc(bg,ppl,bubs=(),ttl=None,extra=None,post=None):
    """ppl: (name,x,mood or [(from,mood)..],arm,look,extras) ; bubs: (x,text,at,till,color,tail)"""
    def f(k,t):
        bgd(k,bg,t)
        if extra: extra(k,t)
        for p in ppl:
            n,x,m,ar,lk=p[:5]; ex=p[5] if len(p)>5 else {}
            if not isinstance(m,str): m=[b for a,b in m if t>=a][-1]
            vis=ex.get('at',0); 
            if t<vis: continue
            e={a:b for a,b in ex.items() if a!='at'}; dx=0
            if 'frm' in e: fr_,du=e.pop('frm'); g=ez(t,vis,du); dx=(fr_-x)*(1-g); w=math.sin(t*9)*32*(g<.98); e.setdefault('lf',(-44-w,0)); e.setdefault('rf',(44+w,0))
            if 'to' in e: to_,at_,du=e.pop('to'); g=ez(t,at_,du); dx=(to_-x)*g; w=math.sin(t*9)*32*(0<g<.98); e.setdefault('lf',(-44-w,0)); e.setdefault('rf',(44+w,0))
            if e.pop('shake',0): dx+=math.sin(t*42)*4
            if e.pop('bob',0): e['y']=e.get('y',k.F)-abs(math.sin(t*8+x))*14
            c_(k,n,x+dx,mood=m,look=lk,**{**AR[ar],**e})
        for b in bubs:
            x,tx,at,till=b[:4]; col=b[4] if len(b)>4 else WH; tail=b[5] if len(b)>5 else(-1 if x<0 else 1); 
            if at-.05<t<till: k.bub(k.X(x),BY(k)-(10 if len(tx)<26 else 34),tx,pop(t,at),tail,60 if len(tx)<30 else 52,col,'#14204A' if col!=RED else WH,mw=560 if len(tx)<40 else 640)
        for y in ([ttl] if ttl and not isinstance(ttl,list) else ttl or []):
            tx,at,hl=y[:3]; till=y[3] if len(y)>3 else 99
            if at-.05<t<till: k.big(k.W/2,TY(k),tx,82 if len(tx)<24 else 70,pop(t,at),hl)
        if post: post(k,t)
    return f
def cards(bg,items,ttl=None,ok=None,y0=.27,extra=None):
    def f(k,t):
        bgd(k,bg,t)
        if extra: extra(k,t)
        if ttl: k.big(k.W/2,TY(k),ttl[0],76,pop(t,ttl[1]),ttl[2])
        for i,(tx,at) in enumerate(items):
            q=pop(t,at); y=k.H*(y0+i*.115)
            if q<.03: continue
            k.lay(k.W/2,y,q); k.rr(-410,-86,820,172,36,'#22387F'); k.rr(-410,-86,820,172,36); k.st(CY,4,.6); k.text(-250,0,tx,60 if len(tx)<20 else 48,WH,an='lm')
            if ok is None: k.circ(-326,0,48,YE); k.text(-326,0,str(i+1),58,'#14204A')
            elif ok[i]: k.check(-326,0,46)
            else: k.circ(-326,0,46,RED); k.cross(-326,0,18,1,WH,11)
            k.end()
    return f
def word(bg,txt,hl=(),sz=130,at=.1,extra=None,y=.36):
    def f(k,t):
        bgd(k,bg,t)
        if extra: extra(k,t)
        k.big(k.W/2,k.H*y,txt,sz,pop(t,at),hl)
    return f
def strike(bg,a,b,ta,tb):
    def f(k,t):
        bgd(k,bg,t); k.big(k.W/2,k.H*.29,a,120,pop(t,ta)); w=font('Black',120).getlength(a); g=ez(t,ta+.6,.35)
        if g>0: k.line([(k.W/2-w/2-20,k.H*.29),(k.W/2-w/2-20+(w+40)*g,k.H*.29)],RED,20)
        k.big(k.W/2,k.H*.43,b,140,pop(t,tb),tuple(b.lower().split()))
    return f
def clockf(k,x,y,r,t,sp=1.5): k.glow(x,y,r*2,YE,.3); k.circ(x,y,r+14,'#22387F'); k.circ(x,y,r,WH); [k.line([(x+math.cos(i*.5236)*r*.82,y+math.sin(i*.5236)*r*.82),(x+math.cos(i*.5236)*r*.92,y+math.sin(i*.5236)*r*.92)],'#14204A',8) for i in range(12)]; k.line([(x,y),(x+math.cos(t*sp/12-1)*r*.5,y+math.sin(t*sp/12-1)*r*.5)],'#14204A',14); k.line([(x,y),(x+math.cos(t*sp)*r*.75,y+math.sin(t*sp)*r*.75)],RED,9); k.circ(x,y,12,'#14204A')
def three(bg,ppl,n=3,gap=.55,at=.15):
    b=sc(bg,ppl)
    def f(k,t):
        b(k,t); i=int((t-at)/gap)
        if t>at and i<n: k.circ(k.W/2,k.H*.235,130,'#22387F'); k.c.new_path(); k.c.arc(k.W/2,k.H*.235,130,-1.57,-1.57+6.28*((t-at)/gap-i)+.01); k.st(YE,18); k.text(k.W/2,k.H*.235,str(i+1),150,WH)
        elif i>=n: k.text(k.W/2,k.H*.235,'...',220,YE,stroke=10)
    return f
def ph(bg,name,ms,ppl=(),x=-150,buzz=0,z=.98):
    b=sc(bg,ppl)
    def f(k,t): b(k,t); k.phone(k.X(x),k.H*.375,z,name,[(a,m,pop(t,at)) for a,m,at in ms],buzz=t if t<buzz else 0,typing=t)
    return f
# props (positions given in X units)
def tbl(k,x=0,w=560,h=250): table(k,k.X(x),w,h=h)
def plate(k,x,y,food=1): k.ell(x,y,78,17,WH); k.ell(x,y-3,50,10,'#E3E8F4'); (k.ell(x,y-9,40,13,'#D8743E'),k.circ(x-10,y-16,8,'#37B27A')) if food else 0
def chair(k,x,y,s=1.2,col='#A9683C',g=0): (k.glow(x,y-160*s,300*s,YE,.45*g) if g else 0); k.lay(x,y,s); k.rr(-80,-330,22,330,8,col); k.rr(58,-330,22,330,8,col); [k.rr(-70,-310+i*52,140,24,8,col) for i in range(3)]; k.rr(-94,-150,188,30,10,'#8A5230'); k.rr(-90,-122,18,122,6,'#8A5230'); k.rr(72,-122,18,122,6,'#8A5230'); k.end()
def umb(k,x,y,s,col=RED): k.lay(x,y,s); k.line([(0,0),(0,190)],'#C9A26B',10); k.c.new_path(); k.c.arc(0,0,185,3.1416,6.2832); k.c.close_path(); k.f(col); [k.circ(-138+i*92,0,46,'#13204C') for i in range(4)]; k.end()
def lampp(k,x,on=1): (k.glow(x+70,k.F-760,520,YE,.55*on),k.poly([(x+30,k.F-750),(x+130,k.F-750),(x+330,k.F+40),(x-170,k.F+40)],YE,.13)) if on else 0; k.rr(x-9,k.F-800,18,800,6,'#2A3350'); k.rr(x-9,k.F-806,110,16,6,'#2A3350'); k.rr(x+40,k.F-796,80,34,12,YE if on else '#4A5474')
def glass(k,x,y,s,lv=.7,t=0): k.lay(x,y,s); k.poly([(-88,-330*lv+6*math.sin(t*3)),(88,-330*lv-6*math.sin(t*3)),(74,0),(-74,0)],'#5CC8F5',.85); k.poly([(-100,-370),(100,-370),(78,8),(-78,8)],WH,.16); k.line([(-100,-370),(-78,8),(78,8),(100,-370)],WH,9,.85); k.line([(-66,-300),(-56,-90)],WH,9,.5); k.end()
def wallet(k,x,y,s,op=0): k.lay(x,y,s); [k.rr(-104+i*14,-96-i*12-20*op,190,90,8,['#5BAE6A','#4C9A5B','#6FC07E'][i]) for i in range(3)]; k.rr(-130,-70,260,150,20,'#7A4A2B'); k.rr(-130,-70,260,150,20); k.st('#5A3420',6); k.rr(80,-20,60,44,12,'#5A3420'); k.circ(104,2,9,YE); k.end()
def photo(k,x,y,s,h1='grandpa',h2=None,t=0): k.lay(x,y,s,-.05+math.sin(t)*.01); k.rr(-170,-200,340,400,10,WH); k.rr(-148,-178,296,300,6,'#C9A877'); k.head(0 if not h2 else -62,-20,86 if not h2 else 62,'happy',(0,0),h1,0,'#E6B48C'); (k.head(66,-14,60,'happy',(0,0),h2,0,'#F0C4A0') if h2 else 0); k.end()
def ring(k,x,y,s): k.lay(x,y,s); k.c.new_path(); k.c.arc(0,0,64,0,7); k.st(YE,20); k.poly([(-34,-84),(0,-54),(34,-84),(18,-108),(-18,-108)],'#9FE8FF'); k.end()
def gift(k,x,y,s): k.lay(x,y,s); k.rr(-110,-150,220,160,12,'#E0457B'); k.rr(-124,-186,248,50,10,'#F2608F'); k.rr(-18,-186,36,196,2,YE); k.ell(-40,-206,44,22,YE,1,.4); k.ell(40,-206,44,22,YE,1,-.4); k.end()
def broomp(k,x,y,s,r=0): k.lay(x,y,s,r); k.rr(-8,-420,16,330,6,'#C9985B'); k.poly([(-34,-96),(34,-96),(66,10),(-66,10)],'#E5B84B'); k.rr(-38,-110,76,22,6,RED); [k.line([(i*22,-80),(i*34,6)],'#B98A2A',4) for i in(-1,0,1)]; k.end()
def bucket(k,x,y,s,tip=0): (k.ell(x+150*s,y+6,250*s,34*s,'#5CC8F5',.8) if tip else 0); k.lay(x,y,s,1.3 if tip else 0); k.poly([(-80,-150),(80,-150),(60,0),(-60,0)],'#8FA3C9'); k.ell(0,-150,80,18,'#5CC8F5'); k.c.new_path(); k.c.arc(0,-150,84,3.3,6.1); k.st('#5A6A8E',8); k.end()
def storef(k,x,y,s,name,col,open_=1,burn=0,t=0):
    k.lay(x,y,s); k.rr(-340,-560,680,560,8,'#3A3F55' if burn else '#E9D9BE'); k.rr(-360,-600,720,70,10,'#22222C' if burn else col); k.text(0,-566,name,52,'#6A6A78' if burn else WH)
    if not burn: [k.poly([(-340+i*85,-530),(-340+(i+1)*85,-530),(-346+(i+1)*86.5,-460),(-346+i*86.5,-460)],WH if i%2 else col) for i in range(8)]
    k.rr(-300,-420,330,260,8,'#14141C' if burn else('#FFE9A6' if open_ else '#3A4A70')); k.rr(80,-420,210,420,8,'#14141C' if burn else '#8A5230'); (k.circ(262,-200,11,YE) if not burn else 0)
    if not burn: [k.rr(-270+i*78,-240-(i%2)*30,50,76+(i%2)*30,8,[RED,CY,'#37B27A',YE][i]) for i in range(4)]
    k.end()
    if burn==1:
        for i in range(9): fx=x+(-300+i*75)*s; fh=(220+70*math.sin(t*9+i*1.7))*s; fy=y-(120+(i%3)*150)*s; [k.poly([(fx-62*q*s,fy),(fx-30*q*s,fy-fh*.55*q),(fx+6*s*math.sin(t*12+i),fy-fh*q),(fx+34*q*s,fy-fh*.5*q),(fx+62*q*s,fy)],c) for q,c in((1,'#F0502E'),(.66,'#F9A12B'),(.35,'#FFE27A'))]
        k.glow(x,y-300*s,700*s,'#F0702E',.45)
def smoke(k,x,y,t): [k.circ(x+math.sin(t+i*1.3)*40+i*14,y-(t*60+i*70)%420,40+i*8,'#8A90A8',.16) for i in range(6)]
def bldg(k,t,lit=(),r=(4,3),who_=None):
    k.sky('night'); [k.circ(k.W*((i*.137)%1),k.H*(.04+(i*.071)%.12),3,WH,.6) for i in range(20)]; k.rr(90,k.H*.17,900,k.F-k.H*.17,14,'#2A3358')
    for a in range(4):
        for b in range(3):
            x,y=150+b*280,k.H*.20+a*232; on=(a,b) in lit; (k.glow(x+110,y+90,230,YE,.5) if on else 0); k.rr(x-8,y-8,226,196,10,'#1C2444'); k.rr(x,y,210,180,6,'#FFDF8A' if on else '#141B36')
            if who_ and (a,b) in who_: n,m,ar=who_[a,b]; k.c.save(); k.c.rectangle(x,y,210,180); k.c.clip(); k.man(x+105,y+345,.62,mood=m,**{**CH[n],**AR[ar]}); k.c.restore()
            k.rr(x+102,y,6,40,1,'#1C2444')
def stairsv(k,t): k.neural(t,g='#3A6EA8'); [k.grad(0,k.F-i*92,k.W,92,'#5E77B8','#41558F') or k.rr(0,k.F-i*92,k.W,12,2,'#8FA6E0') for i in range(0,1)]; [ (k.grad(250+i*170,k.F-(i+1)*70,k.W,(i+1)*70+4,'#4E66A6','#33457F'),k.rr(244+i*170,k.F-(i+1)*70-6,k.W,14,6,'#8FA6E0')) for i in range(5)]
def beam(bg,l,r,tilt,cl='#E5343D',cr='#37D67A'):
    def f(k,t):
        bgd(k,bg,t); g=ez(t,.3,1.0)*tilt; cx,cy=k.W/2,k.H*.36; k.rr(cx-14,cy,28,k.F-cy,6,'#C9D3E6'); k.rr(cx-150,k.F-20,300,30,10,'#C9D3E6'); a=(cx-330*math.cos(g),cy-330*math.sin(g)); b=(cx+330*math.cos(g),cy+330*math.sin(g)); k.line([a,b],'#C9D3E6',18); k.circ(cx,cy,26,YE)
        for (x,y),tx,c in((a,l,cl),(b,r,cr)): k.line([(x,y),(x-90,y+170)],WH,4,.6); k.line([(x,y),(x+90,y+170)],WH,4,.6); k.ell(x,y+174,130,22,'#8FA3C9'); k.pill(x,y+128,tx,44,1,c)
    return f
def spk(k,t,x,y,q=1,tx='NO!',s=.8): k.lay(k.X(x),y,q*s,math.sin(t*30)*.02); k.poly([(math.cos(i*math.pi/12)*(300 if i%2 else 226),math.sin(i*math.pi/12)*(180 if i%2 else 130)) for i in range(24)],RED); k.text(0,0,tx,74,WH); k.end()
