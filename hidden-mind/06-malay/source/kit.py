import cairoffi_shim as cairo
import math,random,numpy as np
from PIL import Image,ImageDraw,ImageFont
def C(h,a=1.): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
NAVY,DEEP,MID,CY,YE,WH,RED,SK,SKD,HAIR='#0B1638','#060C22','#1A2C63','#3CD2F0','#FFD60A','#FFFFFF','#E5343D','#D9935F','#C27C4A','#15131F'
class K:
    def __init__(s,W,H):
        s.W,s.H=W,H; s.sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); s.c=cairo.Context(s.sf); s.c.set_line_cap(cairo.LINE_CAP_ROUND); s.c.set_line_join(cairo.LINE_JOIN_ROUND)
    def f(s,col,a=1.): s.c.set_source_rgba(*C(col,a)); s.c.fill()
    def st(s,col,w,a=1.): s.c.set_source_rgba(*C(col,a)); s.c.set_line_width(w); s.c.stroke()
    def circ(s,x,y,r,col,a=1.): s.c.new_path(); s.c.arc(x,y,r,0,7); s.f(col,a)
    def ell(s,x,y,rx,ry,col,a=1.,rot=0): 
        c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); s.f(col,a)
    def rr(s,x,y,w,h,r,col=None,a=1.):
        c=s.c; c.new_path(); c.arc(x+w-r,y+r,r,-1.5708,0); c.arc(x+w-r,y+h-r,r,0,1.5708); c.arc(x+r,y+h-r,r,1.5708,3.1416); c.arc(x+r,y+r,r,3.1416,4.7124); c.close_path()
        if col: s.f(col,a)
    def poly(s,P,col,a=1.):
        s.c.new_path(); [s.c.line_to(*p) for p in P]; s.c.close_path(); s.f(col,a)
    def line(s,P,col,w,a=1.): s.c.new_path(); [s.c.line_to(*p) for p in P]; s.st(col,w,a)
    def glow(s,x,y,r,col,a):
        g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*C(col,a)); g.add_color_stop_rgba(.5,*C(col,a*.3)); g.add_color_stop_rgba(1,*C(col,0)); s.c.set_source(g); s.c.rectangle(x-r,y-r,2*r,2*r); s.c.fill()
    def grad(s,x,y,w,h,a,b):
        g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,*C(a)); g.add_color_stop_rgba(1,*C(b)); s.c.set_source(g); s.c.rectangle(x,y,w,h); s.c.fill()
    def text(s,x,y,t,sz,col,w='Black',an='mm',stroke=0,sc='#060C22'):
        f=ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',int(sz)); b=f.getbbox(t,stroke_width=stroke); p=12+stroke; tw,th=int(f.getlength(t))+2*p,int(sz*1.5)+2*p
        im=Image.new('RGBA',(tw,th),(0,0,0,0)); ImageDraw.Draw(im).text((p,th//2),t,font=f,fill=tuple(int(v*255) for v in C(col)),anchor='lm',stroke_width=stroke,stroke_fill=tuple(int(v*255) for v in C(sc)))
        a=np.array(im).astype(np.uint16); a[...,:3]=a[...,:3]*a[...,3:]//255; a=a[...,[2,1,0,3]].astype(np.uint8).copy()
        q=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,tw,th,tw*4); s.c.set_source_surface(q,x-(tw/2 if an=='mm' else p),y-th/2); s.c.paint(); return tw-2*p
    def bg(s,t=0,seed=3):
        W,H=s.W,s.H; s.grad(0,0,W,H,'#0F1E4C',DEEP); s.glow(W*.5,H*.42,max(W,H)*.6,'#2747A8',.55)
        R=random.Random(seed); P=[(R.random()*W+14*math.sin(t*.4+i),R.random()*H+14*math.cos(t*.33+i*2)) for i in range(int(W*H/38000))]
        for i,p in enumerate(P):
            for q in P[i+1:]:
                d=math.dist(p,q)
                if d<215: s.line([p,q],CY,1.6,.17*(1-d/215))
        for i,p in enumerate(P): s.circ(*p,2.6+1.6*(i%3==0),CY,.42)
    def limb(s,a,m,b,col,w):
        c=s.c; c.new_path(); c.move_to(*a); k=(2*m[0]-(a[0]+b[0])/2,2*m[1]-(a[1]+b[1])/2); c.curve_to(a[0]+(k[0]-a[0])*2/3,a[1]+(k[1]-a[1])*2/3,b[0]+(k[0]-b[0])*2/3,b[1]+(k[1]-b[1])*2/3,*b); s.st(col,w)
    def head(s,x,y,r,mood='calm',look=(0,0),hair='safin',tilt=0,skin=SK,blink=0,fever=0):
        c=s.c; c.save(); c.translate(x,y); c.rotate(tilt); c.scale(r/100,r/100)
        s.ell(-92,12,20,26,skin); s.ell(92,12,20,26,skin); s.ell(-92,14,9,14,SKD,.7); s.ell(92,14,9,14,SKD,.7)
        c.new_path(); c.move_to(-90,-30); c.curve_to(-90,-120,90,-120,90,-30); c.curve_to(94,60,52,108,0,108); c.curve_to(-52,108,-94,60,-90,-30); s.f(skin)
        if hair in('safin','boy'):
          if hair=='safin':
            c.new_path(); c.move_to(-86,20); c.curve_to(-80,70,-46,109,0,109); c.curve_to(46,109,80,70,86,20); c.curve_to(76,46,50,52,34,50); c.curve_to(16,42,-16,42,-34,50); c.curve_to(-50,52,-76,46,-86,20); s.f(HAIR,.23)
          if 1:
            c.new_path(); c.move_to(-98,2); c.curve_to(-112,-80,-70,-138,6,-134); c.curve_to(82,-136,114,-76,97,2); c.curve_to(90,-26,84,-42,70,-54); c.curve_to(30,-44,-20,-50,-44,-78); c.curve_to(-60,-50,-84,-36,-98,2); s.f(HAIR)
            c.new_path(); c.move_to(-20,-118); c.curve_to(20,-128,60,-112,74,-84); s.st('#3A3550',7,.8)
        elif hair=='zoya':
            c.new_path(); c.move_to(-96,30); c.curve_to(-120,-90,-60,-136,0,-134); c.curve_to(60,-136,120,-90,96,30); c.curve_to(92,-20,70,-60,0,-84); c.curve_to(-70,-60,-92,-20,-96,30); s.f(HAIR)
        elif hair=='old':
            for sx in(-1,1): s.ell(sx*90,-24,26,46,'#E8ECF4')
            c.new_path(); c.move_to(-84,22); c.curve_to(-90,140,90,140,84,22); c.curve_to(60,52,34,40,0,40); c.curve_to(-34,40,-60,52,-84,22); s.f('#E8ECF4')
        lx,ly=look[0]*9,look[1]*8
        for sx in(-1,1):
            if blink or mood=='happy' : c.new_path(); c.arc(sx*36,8,17,3.5,5.93); s.st('#201A2B',8)
            else:
                s.ell(sx*36,2,21,25,WH); s.circ(sx*36+lx,4+ly,11.5,'#201A2B'); s.circ(sx*36+lx+4,ly-1,3.8,WH)
                if mood in('tired','sad'):
                    c.new_path(); c.arc(sx*36,-2,24,3.14,6.283); c.close_path(); s.f(skin); s.line([(sx*36-20,-1),(sx*36+20,-1)],SKD,5)
        B={'calm':(0,0),'happy':(-4,-4),'tired':(-13,2),'sad':(-15,0),'worry':(-15,-9),'angry':(14,5),'shock':(-6,-15)}[mood]
        for sx in(-1,1): s.line([(sx*17,-36+B[0]*.9+B[1]),(sx*56,-38-B[0]*.55+B[1])],'#201A2B' if hair!='old' else '#C9CFDC',9)
        c.new_path(); c.move_to(-3,18); c.curve_to(10,30,10,36,-3,36); s.st(SKD,6)
        if mood=='happy': c.new_path(); c.arc(0,58,28,.15,2.99); c.close_path(); s.f('#7A1F2B'); s.rr(-20,61,40,8,4,WH)
        elif mood in('sad','tired','worry'): c.new_path(); c.arc(0,86,22,3.75,5.67); s.st('#5B2430',7)
        elif mood=='angry': s.rr(-24,60,48,17,7,WH); s.line([(-24,68),(24,68)],'#5B2430',3); s.rr(-24,60,48,17,7); s.st('#5B2430',5)
        elif mood=='shock': s.ell(0,72,15,20,'#5B2430')
        else: c.new_path(); c.arc(0,52,24,.5,2.64); s.st('#5B2430',7)
        if fever:
            for sx in(-1,1): s.ell(sx*60,34,20,13,'#F0503C',.5)
            for a,b in((-70,-46),(66,-62)): c.new_path(); c.move_to(a,b-16); c.curve_to(a+13,b+2,a+9,b+14,a,b+14); c.curve_to(a-9,b+14,a-13,b+2,a,b-16); s.f('#8FE6FF')
        c.restore()
    def man(s,x,y,k,lh=None,rh=None,lf=(-44,0),rf=(44,0),lean=0,mood='calm',shirt='#F5B81C',pants='#33457F',hair='safin',look=(0,0),tilt=0,fever=0,front=None,skin=SK,sit=0,**kw):
        """feet at (x,y); units: total height about 560"""
        c=s.c; c.save(); c.translate(x,y); c.scale(k,k)
        hip=(0,-215+sit); sh=(lean,-392+sit); 
        for f,sx in((lf,-1),(rf,1)):
            a=(hip[0]+sx*26,hip[1]); m=((a[0]+f[0])/2+sx*8+ (18 if sit else 0),(a[1]+f[1])/2-(40 if sit else 6)); s.limb(a,m,(f[0],f[1]-18),pants,46)
            s.ell(f[0]+12,f[1]-9,34,14,'#F2F4FA')
        lh=lh or (-92+lean*.4,-236+sit); rh=rh or (92+lean*.4,-236+sit)
        def arm(h,sx):
            a=(sh[0]+sx*62,sh[1]+26); d=max(1,math.dist(a,h)); bend=max(0,(178**2-d*d))**.5*.42; nx,ny=(h[1]-a[1])/d,-(h[0]-a[0])/d; q=sx if nx*sx>0 else -sx; m=((a[0]+h[0])/2+nx*bend*q,(a[1]+h[1])/2+abs(ny)*bend*.7)
            t=.72; s.limb(a,m,h,kw.get('fore',skin),30 if 'fore' not in kw else 36); mm=((a[0]+m[0])/2,(a[1]+m[1])/2); s.limb(a,((a[0]*.45+m[0]*.55)+.0,(a[1]*.45+m[1]*.55)),(m[0]*.8+h[0]*.2,m[1]*.8+h[1]*.2),kw.get('sleeve',shirt),44); s.circ(h[0],h[1],22,skin)
        if front!='both': arm(lh,-1); 
        if front not in('both','right'): arm(rh,1)
        c.new_path(); c.move_to(hip[0]-58,hip[1]+16); c.curve_to(hip[0]-62,hip[1]-60,sh[0]-92,sh[1]+70,sh[0]-80,sh[1]+22); c.curve_to(sh[0]-66,sh[1]-10,sh[0]-30,sh[1]-14,sh[0],sh[1]-14); c.curve_to(sh[0]+30,sh[1]-14,sh[0]+66,sh[1]-10,sh[0]+80,sh[1]+22); c.curve_to(sh[0]+92,sh[1]+70,hip[0]+62,hip[1]-60,hip[0]+58,hip[1]+16); c.close_path(); s.f(shirt)
        0 if kw.get('plain') else s.line([(sh[0]+2,sh[1]+20),(hip[0]+1,hip[1]+8)],'#000000',4,.16)
        for i in range(0 if kw.get('plain') else 3): s.circ(sh[0]+(hip[0]-sh[0])*(i+1)/4+2,sh[1]+30+i*48,4.5,WH,.8)
        s.rr(sh[0]-19,sh[1]-46,38,48,14,SKD if skin==SK else skin); s.poly([(sh[0]-36,sh[1]-16),(sh[0],sh[1]+22),(sh[0]-6,sh[1]-18)],WH,.55); s.poly([(sh[0]+36,sh[1]-16),(sh[0],sh[1]+22),(sh[0]+6,sh[1]-18)],WH,.55)
        s.head(sh[0]+tilt*40,sh[1]-116,86,mood,look,hair,tilt,skin,fever=fever)
        if front=='both': arm(lh,-1)
        if front in('both','right'): arm(rh,1)
        c.restore()
    def tag(s):
        v=s.H>s.W; x,y,z=(44,150,32) if v else (44,40,26); w=z*9.6+66; s.rr(x,y,w,58,29,'#08122F',.85); s.c.new_path(); s.rr(x,y,w,58,29); s.st(CY,2.5,.7); s.circ(x+28,y+29,7,CY); s.text(x+48,y+29,'THE HIDDEN MIND',z,WH,an='lm')
    def cap(s,ws,hi,y=None):
        z=54 if s.W>s.H else 62; y=y or (s.H*.905 if s.W>s.H else s.H*.72); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',z); sp=f.getlength(' '); L=[f.getlength(w) for w in ws]; T=sum(L)+sp*(len(ws)-1); s.rr(s.W/2-T/2-36,y-z*.85,T+72,z*1.7,26,'#0C1836',.55); s.rr(s.W/2-T/2-36,y-z*.85,T+72,z*1.7,26); s.st('#96E1FF',2,.4); x=s.W/2-T/2
        for i,w in enumerate(ws): s.text(x,y,w,z,YE if i==hi else WH,'ExtraBold','lm',3); x+=L[i]+sp
    def save(s,p):
        s.sf.flush(); a=np.frombuffer(s.sf.get_data(),np.uint8).reshape(s.H,s.sf.get_stride()//4,4)[:,:s.W,[2,1,0]]; Image.fromarray(a.copy()).save(p,quality=93)

def ez(t,a,d=.5):
    u=max(0,min(1,(t-a)/d)); return 1-(1-u)**3
def pop(t,a,d=.45):
    u=max(0,min(1,(t-a)/d)); return 0 if u<=0 else 1+2.2*(u-1)**3+1.2*(u-1)**2
