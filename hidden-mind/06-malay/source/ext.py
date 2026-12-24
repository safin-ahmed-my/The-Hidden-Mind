from kit import *
import kit
_f={}
G_='/usr/share/fonts/truetype/google-fonts/ofl/'
FN=dict(Anton=G_+'anton/Anton-Regular.ttf',Arch=G_+'archivoblack/ArchivoBlack-Regular.ttf')
def font(w,sz):
    key=(w,int(sz)); 
    if key not in _f: _f[key]=ImageFont.truetype(FN.get(w,f'/usr/share/fonts/opentype/inter/Inter-{w}.otf'),max(1,int(sz)))
    return _f[key]
_tc={}
def text(s,x,y,t,sz,col,w='Black',an='mm',stroke=0,sc='#060C22'):
    if sz<4: return 0
    # quantise animated sizes so cached pictures can be reused
    key=(t,int(sz),col,w,stroke,sc)
    if key not in _tc:
        if len(_tc)>900: _tc.clear()
        f=font(w,sz); p=12+stroke; tw,th=int(f.getlength(t))+2*p,int(sz*1.5)+2*p
        im=Image.new('RGBA',(tw,th),(0,0,0,0)); rg=lambda c:tuple(int(v*255) for v in C(c)); ImageDraw.Draw(im).text((p,th//2),t,font=f,fill=rg(col),anchor='lm',stroke_width=stroke,stroke_fill=rg(sc))
        a=np.array(im).astype(np.uint16); a[...,:3]=a[...,:3]*a[...,3:]//255; a=a[...,[2,1,0,3]].astype(np.uint8).copy()
        _tc[key]=(cairo.ImageSurface.create_for_data(a,0,tw,th,tw*4),tw,th,p)
    q,tw,th,p=_tc[key]; s.c.set_source_surface(q,x-(tw/2 if an=='mm' else p),y-th/2); s.c.paint(); return tw-2*p
K.text=text
_bg={}
def cached(s,key,fn):
    key=key+(s.W,s.H)
    if key not in _bg: q=S(s.W,s.H); fn(q); _bg[key]=q.sf
    s.c.set_source_surface(_bg[key],0,0); s.c.paint()
_oh=K.head
class S(K):
    def __init__(s,W,H):
        K.__init__(s,W,H); s.v=H>W; s.F=H*.835 if not s.v else H*.715; s.z=1.12 if not s.v else 1.22; s.cx=W/2; s.ty=H*.17 if not s.v else H*.175; s.cy=H*.45 if not s.v else H*.40; s.u=1.5 if not s.v else 1.
    def X(s,a): return s.W/2+a*s.u
    def lay(s,x,y,q=1,rot=0): s.c.save(); s.c.translate(x,y); s.c.rotate(rot); q=max(q,.001); s.c.scale(q,q)
    def end(s): s.c.restore()
    def wrap(s,t,sz,mw,w='ExtraBold'):
        f=font(w,sz); L=[''];
        for a in t.split():
            n=(L[-1]+' '+a).strip()
            if f.getlength(n)>mw and L[-1]: L.append(a)
            else: L[-1]=n
        return L
    def big(s,x,y,t,sz,q=1,hl=(),mw=None,col=WH):
        if q<=.02: return
        mw=mw or (s.W*.86); L=s.wrap(t,sz,mw,'Black'); s.lay(x,y,q); f=font('Black',sz)
        for i,l in enumerate(L):
            w=f.getlength(l); xx=-w/2; yy=(i-(len(L)-1)/2)*sz*1.16
            for a in l.split(): s.text(xx,yy,a,sz,YE if a.strip('.,?!":').lower() in [h.strip('.,?!":') for h in hl] else col,an='lm',stroke=9); xx+=f.getlength(a+' ')
        s.end()
    def bub(s,x,y,t,q=1,tail=-1,sz=46,bg=WH,fg='#14204A',mw=460):
        if q<=.02: return
        L=s.wrap(t,sz,mw); f=font('ExtraBold',sz); w=max(f.getlength(l) for l in L)+70; h=len(L)*sz*1.25+46
        s.lay(x+tail*w*.3,y+h/2+40,q); s.c.translate(-tail*w*.3,-h/2-40); s.rr(-w/2,-h/2,w,h,34,bg)
        if tail: s.poly([(tail*w*.18,h/2-6),(tail*w*.38,h/2+46),(tail*w*.36,h/2-6)],bg)
        for i,l in enumerate(L): s.text(0,(i-(len(L)-1)/2)*sz*1.25,l,sz,fg,'ExtraBold')
        s.end()
    def pill(s,x,y,t,sz,q=1,bg=RED,fg=WH):
        if q<=.02: return
        w=font('Black',sz).getlength(t)+sz*1.1; s.lay(x,y,q); s.rr(-w/2,-sz*.8,w,sz*1.6,sz*.32,bg); s.text(0,0,t,sz,fg); s.end()
    def cross(s,x,y,r,q=1,col=RED,w=16):
        if q>.02: s.lay(x,y,q); s.line([(-r,-r),(r,r)],col,w); s.line([(r,-r),(-r,r)],col,w); s.end()
    def check(s,x,y,r,q=1,col='#37D67A'):
        if q>.02: s.lay(x,y,q); s.circ(0,0,r,col); s.line([(-r*.45,0),(-r*.1,r*.36),(r*.5,-r*.35)],WH,r*.22); s.end()
    def neural(s,t=0,a='#0F1E4C',g='#2747A8',seed=3):
        def f(q): q.grad(0,0,q.W,q.H,a,DEEP); q.glow(q.W*.5,q.H*.42,max(q.W,q.H)*.6,g,.55)
        cached(s,('neu',a,g),f); W,H=s.W,s.H; R=random.Random(seed); P=[(R.random()*W+14*math.sin(t*.6+i),R.random()*H+14*math.cos(t*.5+i*2)) for i in range(46)]
        for i,p in enumerate(P):
            for q in P[i+1:]:
                d=math.dist(p,q)
                if d<230: s.line([p,q],CY,1.6,.17*(1-d/230))
            s.circ(*p,2.6+1.6*(i%3==0),CY,.42)
    def room(s,kind='home'):
        P=dict(home=('#4A2C5E','#2C1A40','#7A4A2E','#5A3420'),office=('#1F5A70','#123646','#28465A','#182E3E'),night=('#1B2450','#0D1330','#2A2347','#171430'),kitchen=('#2E6A5E','#1A4038','#6B4A34','#4A3222'),warm=('#8A4B34','#4F2A24','#6A3C26','#452618'),pink=('#6A3560','#3A1C3C','#4E2A48','#301830'))[kind]
        def f(q):
            q.grad(0,0,q.W,q.F-36,P[0],P[1]); q.grad(0,q.F-36,q.W,q.H-q.F+36,P[2],P[3]); q.rr(-9,q.F-48,q.W+18,16,2,'#FFFFFF',.14); q.glow(q.X(-120),q.H*.3,q.H*.55,'#FFC777' if kind in('home','warm','kitchen') else '#9FD8FF',.16)
            if kind=='office':
                for i in(-1,1): 
                    wx,wy=q.X(i*330),q.F-690; q.rr(wx-150,wy,300,280,12,'#8FE0FF',.30); q.rr(wx-4,wy,8,280,1,WH,.35); q.rr(wx-150,wy+136,300,8,1,WH,.35)
            else:
                wx,wy=q.X(300),q.F-(700 if not q.v else 860); q.rr(wx-122,wy-12,244,304,14,'#FFFFFF',.18); q.rr(wx-110,wy,220,280,8,'#101A40' if kind in('night','home','pink') else '#8FD4F5'); q.circ(wx+45,wy+70,26,'#FFF3C4' if kind in('night','home','pink') else '#FFE27A'); q.rr(wx-3,wy,6,280,1,WH,.4); q.rr(wx-110,wy+137,220,6,1,WH,.4)
                px,py=q.X(-330),q.F-(640 if not q.v else 800); q.rr(px-80,py,160,120,8,'#FFFFFF',.2); q.rr(px-68,py+12,136,96,4,CY,.35); q.poly([(px-60,py+104),(px-15,py+45),(px+12,py+78),(px+34,py+55),(px+62,py+104)],WH,.35)
        cached(s,('room',kind),f)
    def sky(s,kind='day'):
        A=dict(day=('#4FB4E8','#BFE8F7','#4A5B7E'),dusk=('#4A2F7A','#F08A5D','#352A52'),night=('#0A1536','#142250','#18254F'))[kind]
        def f(q):
            q.grad(0,0,q.W,q.F,A[0],A[1]); R=random.Random(4); 
            for i in range(14): bw=q.W/9.5; bh=R.uniform(.2,.5)*q.F; q.rr(i*bw*.75-30,q.F-bh,bw*.7,bh+20,6,'#0F1D4A' if kind!='day' else '#7FA9CF',.55 if kind!='night' else 1)
            q.grad(0,q.F-20,q.W,q.H-q.F+20,A[2],'#0E1738')
        cached(s,('sky',kind),f)
    def rain(s,t,n=150):
        R=random.Random(5); W,H=s.W,s.H
        for i in range(n):
            a,b,l=R.random()*W*1.1,R.random()*H,R.uniform(24,60); b=(b+t*(900+l*12))%(H+80)-40; s.line([(a-b*.12,b),(a-b*.12-l*.28,b+l)],'#9FDCFF',2.6,.3)
    def sofa(k,x,y,s,rot=0,col=('#D8434B','#F05D5E','#B92F3A','#A32632')):
        k.lay(x,y,s,rot)
        for lx in(-150,150): k.rr(lx-9,58,18,30,6,'#7A4A2B')
        k.rr(-190,-90,380,120,34,col[0]); k.rr(-172,-14,172,64,20,col[1]); k.rr(2,-14,172,64,20,col[1]); k.rr(-214,-40,56,108,26,col[2]); k.rr(158,-40,56,108,26,col[2]); k.rr(-196,44,392,24,10,col[3]); k.end()
    def phone(s,x,y,z,title,ms,buzz=0,typing=0):
        """ms: list of (text, mine, q)"""
        s.glow(x,y,520*z,CY,.35); s.lay(x+math.sin(buzz*70)*7*(buzz>0),y,z,math.sin(buzz*60)*.02*(buzz>0)); s.rr(-240,-430,480,860,58,'#0A1026'); s.rr(-220,-410,440,820,44,'#EEF2FF'); s.rr(-220,-410,440,100,44,'#22387F'); s.rr(-220,-360,440,50,1,'#22387F'); s.circ(-160,-360,27,'#7ED6A5'); s.text(-118,-360,title,34,WH,'ExtraBold','lm'); yy=-270
        for t,mine,q in ms:
            L=s.wrap(t,35,310); h=len(L)*44+36; w=max(font('ExtraBold',35).getlength(l) for l in L)+50; x0=195-w if mine else -195
            if q>.02:
                s.lay(x0+(w if mine else 0),yy+h,q); s.c.translate(-(x0+(w if mine else 0)),-yy-h); s.rr(x0,yy,w,h,26,YE if mine else WH)
                for i,l in enumerate(L): s.text(x0+25,yy+18+22+i*44,l,35,'#14204A','ExtraBold','lm')
                s.end()
            yy+=h+26
        s.rr(-195,330,390,56,28,WH); s.text(-170,358,'|' if int(typing*3)%2 else 'Message',28,'#8A94B8','SemiBold','lm'); s.end()
    def bell(s,x,y,z,t,on=1):
        r=math.sin(t*38)*.22*on; s.glow(x,y,330*z,RED if on>.3 else '#37D67A',.55); s.lay(x,y,z,r); c=s.c; c.new_path(); c.move_to(-120,80); c.curve_to(-90,40,-92,-10,-86,-50); c.curve_to(-78,-140,78,-140,86,-50); c.curve_to(92,-10,90,40,120,80); c.close_path(); s.f(RED if on>.3 else '#37D67A'); s.rr(-134,72,268,30,15,'#A81E28' if on>.3 else '#249955'); s.circ(0,118,26,YE); s.circ(0,-124,20,YE); s.ell(-44,-40,14,44,WH,.35,.2); s.end()
        if on>.3:
            for j in(1,2,3):
                for sd in(-1,1): s.c.new_path(); s.c.arc(x,y,(150+j*44+(t*60)%44)*z,(-.5 if sd>0 else 2.64),(.5 if sd>0 else 3.64)); s.st(RED,9*z,max(0,.8-j*.2))
    def cup(s,x,y,z=1,t=0):
        s.rr(x-26*z,y-24*z,52*z,46*z,10*z,WH); s.c.new_path(); s.c.arc(x+30*z,y-3*z,13*z,-1.5,1.6); s.st(WH,7*z)
        for i in(-1,1): s.line([(x+i*9*z+math.sin(t*3+j)*5*z,y-32*z-j*11*z) for j in range(4)],WH,4*z,.5)
    def cap2(s,ws,hi):
        z=52 if not s.v else 62; y=s.H*.915 if not s.v else s.H*.79; f=font('ExtraBold',z); sp=f.getlength(' '); L=[f.getlength(w) for w in ws]; mw=s.W*.84; R=[[]];cw=0
        for i,l in enumerate(L):
            if R[-1] and cw+l>mw: R.append([]);cw=0
            R[-1].append(i);cw+=l+sp
        W=max(sum(L[i] for i in r)+sp*(len(r)-1) for r in R)+72; h=len(R)*z*1.3+30; s.rr(s.W/2-W/2,y-h/2,W,h,26,'#0C1836',.62); s.rr(s.W/2-W/2,y-h/2,W,h,26); s.st('#96E1FF',2,.4)
        for j,r in enumerate(R):
            x=s.W/2-(sum(L[i] for i in r)+sp*(len(r)-1))/2; yy=y+(j-(len(R)-1)/2)*z*1.3
            for i in r: s.text(x,yy,ws[i],z,YE if i==hi else WH,'ExtraBold','lm',3); x+=L[i]+sp
def head(s,x,y,r,mood='calm',look=(0,0),hair='safin',tilt=0,skin=SK,blink=0,fever=0,**k):
    c=s.c; t=getattr(s,'t',0); blink=blink or (int(t*30+x)%113<4)
    if hair=='zoya':
        s.lay(x,y,r/100,tilt)
        for sx in(-1,1): c.new_path(); c.move_to(sx*70,-60); c.curve_to(sx*128,-40,sx*122,90,sx*118,188); c.curve_to(sx*100,204,sx*74,200,sx*62,186); c.curve_to(sx*82,120,sx*78,40,sx*70,-60); c.close_path(); s.f('#2A1626')
        s.end()
    m='calm' if mood=='talk' else 'sad' if mood=='talksad' else 'angry' if mood=='talkangry' else mood
    base={'old':'old','zoya':'zoya','boy':'boy','safin':'safin'}.get(hair,'none'); _oh(s,x,y,r,m,look,base,tilt,skin,blink,fever); s.lay(x,y,r/100,tilt)
    if hair=='zoya': s.circ(-92,44,7,YE); s.circ(92,44,7,YE)
    if hair=='cap': c.new_path(); c.move_to(-96,-28); c.curve_to(-96,-140,96,-140,96,-28); c.close_path(); s.f('#2F9E6B'); s.rr(-20,-44,140,24,12,'#23784F')
    if hair=='curly':
        for i in range(9): a=3.3+i*.35; s.circ(math.cos(a)*84,-22+math.sin(a)*84,34,'#4A2A1A')
        s.ell(0,-88,70,34,'#4A2A1A')
    if hair=='side': c.new_path(); c.move_to(-98,0); c.curve_to(-108,-126,50,-150,98,-60); c.curve_to(104,-40,100,-20,96,4); c.curve_to(84,-40,40,-60,-30,-62); c.curve_to(-70,-56,-90,-36,-98,0); s.f('#6B4326')
    if hair=='bald':
        for sx in(-1,1): s.ell(sx*92,-18,16,34,'#3B3B4A')
        s.rr(-34,40,68,16,8,'#3B3B4A')
    if hair=='old':
        for sx in(-1,1): c.new_path(); c.arc(sx*38,4,32,0,7); s.st('#4B3A2A',6)
        s.line([(-7,2),(7,2)],'#4B3A2A',6)
    if mood.startswith('talk'): o=abs(math.sin(t*11))*.7+.3; s.ell(0,70,30,24,skin); s.ell(0,70,21,17*o,'#5B2430')
    s.end()
K.head=head
