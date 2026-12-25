# style 5: clean white, springy letters and soft 3D objects; style 6: dotted light spheres that move with the voice
from neo import *
import scipy.io.wavfile as wf
# ===== 5 PUTIH =====
IK='#14161F'
def w_bg(k,t,c='#FF7A3C',c0=None,u=9,cx=.5,cy=.40):
    c=mix(c0 or c,c,io(u,0,.4)); k.rr(0,0,W,H,1,'#FBFBFD'); g=cairo.RadialGradient(W*cx,H*cy,0,W*cx,H*cy,900); [g.add_color_stop_rgba(p,*C(c,a)) for p,a in((0,.34),(.45,.13),(1,0))]; k.c.set_source(g); k.c.rectangle(0,0,W,H); k.c.fill()
    for i in range(7): k.circ(120+i*150+20*math.sin(t+i),1770-((i*277+t*30)%1500),4+i%3*3,c,.30)
def w_words(k,t,g,y,sz,col=IK,acc='#FF4B1F',until=None,mw=960,w='D8'):
    kcap(k,t,g,y,sz,col,acc,w,mw,until,None,1.12,1)
def soft(k,x,y,w,h,r,a,b,s=34,sa=.20,dy=30,rim=1):
    """soft raised box: shadow, vertical shade, light upper edge"""
    shade(k,x,y,w,h,r,s,sa,dy,'#2A2440'); k.c.save(); k.rr(x,y,w,h,r); k.c.clip(); k.grad(x,y,w,h,a,b); k.c.restore()
    if rim: k.rr(x+3,y+3,w-6,h-6,r-3); lg=cairo.LinearGradient(0,y,0,y+h); lg.add_color_stop_rgba(0,1,1,1,.95); lg.add_color_stop_rgba(.35,1,1,1,.1); lg.add_color_stop_rgba(1,0,0,0,.06); k.c.set_source(lg); k.c.set_line_width(6); k.c.stroke()
def w_btn(k,x,y,t_,u,sz=84,a='#FFFFFF',b='#E9ECF5',fg=IK,press=9e9,wd=None,dep=20):
    """fat button that can be pushed"""
    s=spr(u,0,.55)
    if s<=0: return
    w=wd or tw_(t_,'D7',sz)+130; h=sz*1.95; d=dep*(1-math.exp(-((u-press)/.09)**2)); k.lay(x,y,s); shade(k,-w/2,-h/2,w,h,h/2,36,.24,34,'#2A2440'); k.rr(-w/2,-h/2+dep,w,h,h/2,mix(b,'#6A7090',.35)); k.c.translate(0,dep-d); soft(k,-w/2,-h/2,w,h,h/2,a,b,sa=0); txt(k,0,0,t_,sz,fg,'D7'); k.end()
def bagp(k,x,y,z,c='#FF5A4A',rot=0,n=0):
    """plastic shopping bag, see-through"""
    k.lay(x,y,z,rot); c2=k.c
    for sx in(-1,1): c2.new_path(); c2.move_to(sx*62,-70); c2.curve_to(sx*66,-150,sx*22,-150,sx*20,-72); k.st(c,15,.85)
    c2.new_path(); c2.move_to(-92,-76); c2.line_to(92,-76); c2.curve_to(112,0,110,70,94,112); c2.curve_to(40,124,-40,124,-94,112); c2.curve_to(-110,70,-112,0,-92,-76); c2.close_path(); k.f(c,.80)
    c2.new_path(); c2.move_to(-70,-60); c2.curve_to(-86,0,-84,60,-70,96); k.st(WH,9,.55); c2.new_path(); c2.move_to(30,-40); c2.curve_to(48,10,20,50,44,100); k.st(WH,5,.30)
    for i in range(n): a=i*2.1; k.poly([(math.cos(a)*42-34,math.sin(a)*30+20),(math.cos(a)*42+30,math.sin(a)*30+4),(math.cos(a)*42+36,math.sin(a)*30+56),(math.cos(a)*42-26,math.sin(a)*30+66)],('#FFD23F','#39B8F0','#55D187')[i%3],.75)
    k.end()
def w_cab(k,x,y,u,op=.5,dur=.7):
    """kitchen cabinet that opens and lets the bags out"""
    s=spr(u,0,.6); k.lay(x,y,s); soft(k,-330,-270,660,540,44,'#FFE7C9','#F4C590'); k.rr(-290,-232,580,464,24,'#7A4A2A'); k.grad(-280,-222,560,444,'#4A2A17','#8A5A35'); o=spr(u,op,dur)
    if u>op:
        k.c.save(); k.rr(-280,-222,560,444,20); k.c.clip(); [bagp(k,-190+(i%4)*128,150-(i//4)*140+6*math.sin(u*6+i),.95,('#FF5A4A','#39B8F0','#FFB52E','#55D187','#B47CFF')[i%5],.25*math.sin(i*2.3)) for i in range(11)]; k.c.restore()
    for sx in(-1,1):
        wd=290*abs(math.cos(min(1.12,o*1.9 if o>0 else 0))) if o>0 else 290; x0=-290 if sx<0 else 290-wd; k.rr(x0,-232,wd,464,18,'#FFD9A8'); k.rr(x0+22*wd/290,-206,wd-44*wd/290,412,14); k.st('#E2A768',7); k.circ(x0+(wd-34*wd/290 if sx<0 else 34*wd/290),0,15,'#B9763B')
    k.end()
    if u>op:
        for i in range(9):
            z=u-op-.08-i*.07
            if 0<z<1.7: an=-2.75+i*.31; v=880+120*(i%3); bagp(k,x+math.cos(an)*v*z*.8,y+math.sin(an)*v*z+1150*z*z,.8+.25*(i%2),('#FF5A4A','#39B8F0','#FFB52E','#55D187','#B47CFF')[i%5],z*(3 if i%2 else -3))
def w_tub(k,x,y,u,op=9e9,rot=0,z=1.):
    """ice cream tub; the lid jumps off and shows dried fish"""
    s=spr(u,0,.6)*z; k.lay(x,y+60,s,rot); shade(k,-250,120,500,60,30,44,.30,40,'#2A2440'); o=spr(u,op,.6); v=max(0,u-op); c=k.c
    if u>op:
        k.ell(0,-150,262,64,'#D5C7F5'); k.ell(0,-146,238,52,'#6B4FB8')
        for i in range(5): k.lay(-150+i*76,-168-150*o*(1+.18*math.sin(i*2.4))*(.55 if i in(0,4) else .8)+8*math.sin(u*5+i),1.25,-1.45+.24*(i-2)+.06*math.sin(u*4+i)); k.ell(0,0,104,30,'#C98F4E'); k.poly([(-88,0),(-140,-34),(-128,0),(-140,34)],'#B07638'); k.line([(-60,-10),(66,-10)],'#F0C98A',5,.7); [k.line([(-50+j*26,-18),(-42+j*26,16)],'#9A632B',4,.6) for j in range(5)]; k.circ(76,-6,7,WH); k.circ(77,-6,4,IK); k.end()
    c.new_path(); c.move_to(-262,-150); c.curve_to(-262,-66,262,-66,262,-150); c.line_to(216,150); c.curve_to(200,186,-200,186,-216,150); c.close_path(); lg=cairo.LinearGradient(-260,0,260,0); [lg.add_color_stop_rgba(p,*C(q)) for p,q in((0,'#B79AF0'),(.25,'#E6DAFF'),(.7,'#C7AEF6'),(1,'#9A78E0'))]; c.set_source(lg); c.fill()
    k.c.save(); c.new_path(); c.move_to(-240,-50); c.curve_to(-240,20,240,20,240,-50); c.line_to(224,86); c.curve_to(224,132,-224,132,-224,86); c.close_path(); k.f(WH); k.c.restore(); txt(k,0,58,'AISKRIM',88,'#7A4FD6','D9')
    for i,q in enumerate(('#FF8FB1','#FFF0C9','#A5672F')): k.circ(-60+i*60,-28,25,q)
    if u<op: k.ell(0,-150,276,70,'#8D67DE'); k.ell(0,-166,276,70,'#B795F5'); k.ell(0,-170,236,52,'#C9AEFA'); k.end()
    else: k.end(); k.lay(x+420*v,y-90-900*v+1250*v*v,z,v*4.4); k.ell(0,0,276,96 ,'#8D67DE'); k.ell(0,-12,276,92,'#B795F5'); k.ell(0,-14,232,72,'#C9AEFA'); k.end()
def w_scale(k,x,y,u,tip=.5):
    """fear of loss: a small thing outweighs a big one"""
    s=spr(u,0,.55); r=.20*spr(u,tip,.9); k.lay(x,y,s); shade(k,-150,250,300,30,15,30,.25,20,'#2A2440'); k.rr(-18,-190,36,450,18,'#C9CEDD'); k.rr(-140,236,280,40,20,'#AEB5CB'); k.c.save(); k.c.translate(0,-180); k.c.rotate(-r); k.rr(-330,-15,660,30,15,'#DDE1EC'); k.c.restore(); k.circ(0,-180,34,'#FF4B1F')
    for sx,l,c in((-1,'RUGI','#FF4B1F'),(1,'UNTUNG','#2BB673')):
        px,py=sx*320*math.cos(r),-180+sx*-320*math.sin(r)*1; k.line([(px,py),(px-80,py+150)],'#AEB5CB',5); k.line([(px,py),(px+80,py+150)],'#AEB5CB',5); k.ell(px,py+152,122,26,'#C9CEDD'); q=1.0+(.18*r/.2 if sx<0 else 0); w=214*q; soft(k,px-w/2,py+152-104*q,w,104*q,34,mix(c,WH,.22),c,sa=.12); txt(k,px,py+152-52*q,l,48*q,WH,'D9')
    k.end()
# ===== 6 GELOMBANG =====
EVD='../my/'
def env(v):  # loudness of the voice, 30 values a second
    sr,a=wf.read(f'{EVD}V_{v}.wav'); a=a.astype(np.float32)/32768; h=sr//30; e=np.array([np.sqrt((a[i*h:(i+1)*h]**2).mean()) for i in range(len(a)//h)]); e=np.clip(e/np.percentile(e,95),0,1.2); o=np.zeros_like(e); x=0
    for i,q in enumerate(e): x=max(q,x*.80) if q<x else x+(q-x)*.65; o[i]=x
    return o
_i=np.arange(900)+.5; _ph=np.arccos(1-2*_i/900); _th=np.pi*(1+5**.5)*_i; PT=np.stack([np.cos(_th)*np.sin(_ph),np.cos(_ph),np.sin(_th)*np.sin(_ph)],1)
def o_bg(k,g,t,c1='#2E6BFF',c2='#FF3D7F',a=1.):
    k.rr(0,0,W,H,1,'#05060C'); g.glow(-60,H*.42,780,c1,.55*a); g.glow(W+60,H*.42,780,c2,.55*a); g.glow(W/2,H+260,760,mix(c1,c2,.5),.40*a)
    for i in range(22): q=(i*.618)%1; g.circ(q*W+18*math.sin(t*.5+i),(i*173+t*12*(1+i%3))%H,5,WH,.35*(.5+.5*math.sin(t*1.7+i*2)))
def orb(k,g,x,y,R,t,amp,c1,c2,calm=1.,a=1.,n=900,glow=.5):
    """dotted ball; amp makes it wave, calm 0 = restless"""
    if a<=.02 or R<8: return
    P=PT; ry=t*.7; w=.04+amp*.075+(1-calm)*.055; rr_=1+w*np.sin(P[:,1]*4.2+t*3.1)*np.cos(P[:,0]*3.3-t*2.3)+w*.7*np.sin(P[:,2]*6.1+t*(2.2+(1-calm)*7)); X=(P[:,0]*math.cos(ry)+P[:,2]*math.sin(ry))*rr_; Z=(-P[:,0]*math.sin(ry)+P[:,2]*math.cos(ry))*rr_; Y=P[:,1]*rr_; tl=.42; Y,Z=Y*math.cos(tl)-Z*math.sin(tl),Y*math.sin(tl)+Z*math.cos(tl); s=1/(1+Z*.28); X=x+X*R*s; YY=y+Y*R*s
    g.glow(x,y,R*1.9,mix(c1,c2,.5),glow*a*(.55+.6*amp)); hh=((Y+1)/2).clip(0,1); fr=((1-Z)/2).clip(0,1); c=k.c; gc=g.c; A,B=np.array(C(c1)[:3]),np.array(C(c2)[:3]); q=R/300*(.9+.5*amp)
    for i in np.argsort(-Z):
        f=fr[i]; u=hh[i]; cc=A+(B-A)*u; al=a*(.12+.88*f**1.6); r=(1.6+5.2*f*f)*q; c.new_path(); c.arc(X[i],YY[i],r,0,6.2832); c.set_source_rgba(cc[0]+(1-cc[0])*f*.35,cc[1]+(1-cc[1])*f*.35,cc[2]+(1-cc[2])*f*.35,al); c.fill()
        if f>.62 and i%3==0: gc.new_path(); gc.arc(X[i],YY[i],r*2.4,0,6.2832); gc.set_source_rgba(*cc,al*.55); gc.fill()
def wave(k,g,y,t,E,f,c1,c2,h=170,n=31,a=1.,w=900):
    """bars that follow the loudness of the voice, newest in the middle"""
    for i in range(n):
        d=abs(i-(n-1)/2); j=int(f-d*1.35); e=E[j] if 0<=j<len(E) else 0; q=max(.07,e*(1-(d/(n/2+1))**2)*(.75+.25*math.sin(i*2.1+t*7))); x=W/2-w/2+i*w/(n-1); c=mix(c1,c2,i/(n-1)); al=a*(1-.75*(d/(n/2))**2); L=[(x,y-h*q),(x,y+h*q)]; g.line(L,c,26,.55*al); k.line(L,mix(c,WH,.25),12,al)
