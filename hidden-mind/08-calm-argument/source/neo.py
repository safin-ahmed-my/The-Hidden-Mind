# light-and-motion kit: glow layer, letter-by-letter type, 3D panels, comet borders, cursors
from pop import *
import ext,cairoffi_shim as cs
_md=cs.F('surface_mark_dirty',None,cs.P)
W,H=(1920,1080) if __import__('os').environ.get('LEBAR') else (1080,1920)
I_='/usr/share/fonts/opentype/inter/InterDisplay-'
ext.FN.update(D5=I_+'Medium.otf',D6=I_+'SemiBold.otf',D7=I_+'Bold.otf',D8=I_+'ExtraBold.otf',D9=I_+'Black.otf')
font=ext.font
cl=lambda x,a=0.,b=1.: a if x<a else b if x>b else x
def e3(t,a=0,d=.5): return 1-(1-cl((t-a)/d))**3
def e5(t,a=0,d=.5): return 1-(1-cl((t-a)/d))**5
def io(t,a=0,d=.5): u=cl((t-a)/d); return u*u*(3-2*u)
def spr(t,a=0,d=.55,b=.75):
    u=t-a
    return 0. if u<=0 else 1. if u>d*2.6 else 1-math.exp(-6.2*u/d)*math.cos(8.5*u/d*b)
def mix(a,b,u): A,B=C(a),C(b); return '#%02x%02x%02x'%tuple(int(round((A[i]+(B[i]-A[i])*cl(u))*255)) for i in range(3))
def arr(k): k.sf.flush(); return np.frombuffer(k.sf.get_data(),np.uint8).reshape(k.sf.h,k.sf.get_stride()//4,4)
def dirty(k): _md(k.sf.p)
class GL(S):
    """quarter-size light layer; draw in full-size coordinates"""
    def __init__(s): S.__init__(s,W//4,H//4); s.W,s.H=W,H; s.c.scale(.25,.25); s.used=0
    def clear(s): arr(s)[:]=0; dirty(s)
_R=np.random.default_rng(5); _n=_R.normal(0,1.5,(H+97,W+131)).astype(np.float32); NOISE=np.dstack([_n,_n,_n,np.zeros_like(_n)])
def emit(k,g,near=1.,wide=.9,s1=4,s2=20,grain=1):
    a=arr(g).astype(np.float32); a[...,3]=0
    b=cv2.GaussianBlur(a,(0,0),s1)*near; m=cv2.resize(a,(W//16,H//16),interpolation=cv2.INTER_AREA); b+=cv2.resize(cv2.GaussianBlur(m,(0,0),s2/4),(W//4,H//4),interpolation=cv2.INTER_CUBIC)*wide
    f=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)
    if grain: i,j=random.randrange(97),random.randrange(131); cv2.add(f,NOISE[i:i+H,j:j+W],dst=f)
    F=arr(k); cv2.add(F,f,dst=F,dtype=cv2.CV_8U); dirty(k); g.clear()
# ---------- sprites ----------
_sp={}
def _pm(im): a=np.array(im).astype(np.uint16); a[...,:3]=a[...,:3]*a[...,3:]//255; return a[...,[2,1,0,3]].astype(np.uint8).copy()
def spt(t,w,sz,col,lv=0,c2=None):
    """picture of a text; lv = blur step 0..4; c2 = second colour of a top-to-bottom gradient"""
    sz=max(4,int(sz)); key=(t,w,sz,col,lv,c2)
    if key not in _sp:
        if len(_sp)>2600: _sp.clear()
        f=font(w,sz); p=int(14+sz*.42*(lv/4)*1.6); tw,th=int(f.getlength(t))+2*p+2,int(sz*1.5)+2*p; im=Image.new('L',(tw,th),0); ImageDraw.Draw(im).text((p,th//2),t,font=f,fill=255,anchor='lm'); m=np.array(im)
        if lv: m=cv2.GaussianBlur(m,(0,0),sz*.028*lv*lv**.5)
        A=np.array(C(col)[:3])[None]; u=np.linspace(-.28,1.28,th).clip(0,1)[:,None]; B=np.array(C(c2 or col)[:3])[None]; g=(A+(B-A)*u)[:,None,::-1]; o=np.empty((th,tw,4),np.uint8); o[...,:3]=(g*m[...,None]); o[...,3]=m; _sp[key]=(surf(o),tw,th,p,o)
    return _sp[key]
def put(k,q,x,y,a=1.):
    k.c.set_source_surface(q,x,y); k.c.paint() if a>=.995 else k.c.paint_with_alpha(max(0,a))
def txt(k,x,y,t,sz,col=WH,w='D6',an='mm',a=1.,lv=0,c2=None):
    q,tw,th,p,_=spt(t,w,sz,col,lv,c2); put(k,q,x-(tw/2 if an=='mm' else tw-p if an=='rm' else p),y-th/2,a); return tw-2*p
def tw_(t,w,sz): return font(w,int(sz)).getlength(t)
def ktx(k,x,y,t,sz,u,col=WH,w='D6',an='mm',stag=.020,dur=.36,dy=.55,a=1.,c2=None,rot=0,sprg=0):
    """letters rise in one after another out of a blur; u = seconds since the word starts"""
    if u<=0: return
    L=tw_(t,w,sz); x0=x-(L/2 if an=='mm' else L if an=='rm' else 0)
    if u>dur+stag*len(t)+(.5 if sprg else 0): txt(k,x0,y,t,sz,col,w,'lm',a,0,c2); return
    for i,ch in enumerate(t):
        if ch==' ': continue
        v=cl((u-i*stag)/dur)
        if v<=0: continue
        xx=x0+tw_(t[:i+1],w,sz)-tw_(ch,w,sz); s=spr(u-i*stag,0,dur*1.5) if sprg else 1-(1-v)**3; lv=int(round(3*(1-v)**1.4))
        if rot or sprg: k.c.save(); k.c.translate(xx+tw_(ch,w,sz)/2,y+dy*sz*(1-s)); k.c.rotate(rot*(1-s)); txt(k,0,0,ch,sz,col,w,'mm',a*min(1,v*2.2),lv,c2); k.c.restore()
        else: txt(k,xx,y+dy*sz*(1-s),ch,sz,col,w,'lm',a*min(1,v*1.8),lv,c2)
def wraps(ws,w,sz,mw):
    sp=tw_(' ',w,sz)*1.05; R=[[]];cw=0; L=[tw_(x,w,sz) for x in ws]
    for i,l in enumerate(L):
        if R[-1] and cw+l>mw: R.append([]);cw=0
        R[-1].append(i);cw+=l+sp
    return R,L,sp
def kcap(k,t,g,y,sz,col=WH,acc='#4FD8FF',w='D7',mw=930,until=None,shade=None,lh=1.22,sprg=0,done=None,fit=1):
    """one spoken phrase, each word enters when it is said, the word being said is coloured"""
    ws=[x[0] for x in g]; R,L,sp=wraps(ws,w,sz,mw)
    while fit and max(L)>mw: sz*=.94; R,L,sp=wraps(ws,w,sz,mw)
    out=cl((t-until+.10)/.10) if until else 0; hi=max([j for j,z in enumerate(g) if z[1]<=t+.03] or [-1])
    for j,r in enumerate(R):
        x=W/2-(sum(L[i] for i in r)+sp*(len(r)-1))/2; yy=y+(j-(len(R)-1)/2)*sz*lh-out*26
        for i in r:
            u=t-g[i][1]+.05; c=acc if i==hi else (done or col)
            if shade and u>0: txt(k,x,yy+4,ws[i],sz,shade,w,'lm',.75*(1-out)*cl(u/.25),2)
            ktx(k,x,yy,ws[i],sz,u,c,w,'lm',a=1-out,sprg=sprg); x+=L[i]+sp
def dcap(k,t,s,y,sz,col=WH,dim='#5C6478',w='D6',mw=880,x=None,a=1.,lh=1.32,acc=None):
    """whole sentence shown dim, words light up as they are said"""
    ws=[z['w'] for z in s]; R,L,sp=wraps(ws,w,sz,mw); X=x if x is not None else None
    for j,r in enumerate(R):
        xx=X if X is not None else W/2-(sum(L[i] for i in r)+sp*(len(r)-1))/2; yy=y+(j-(len(R)-1)/2)*sz*lh
        for i in r:
            v=cl((t-s[i]['s']+.04)/.16); on=s[i]['s']-.04<=t<s[i]['e']+.05
            txt(k,xx,yy,ws[i],sz,dim,w,'lm',a*(1-v)); txt(k,xx,yy,ws[i],sz,acc if acc and on else col,w,'lm',a*v) if v>0 else 0; xx+=L[i]+sp
# ---------- 3D panels ----------
def pnl(w,h,fn): q=S(w,h); q.F=h; fn(q); return q
_pc={}
def pcache(key,w,h,fn):
    if key not in _pc:
        if len(_pc)>60: _pc.clear()
        _pc[key]=pnl(w,h,fn)
    return _pc[key]
def warp(k,q,cx,cy,z=1.,rx=0.,ry=0.,rz=0.,f=1700,a=1.,mb=0):
    """draw a flat panel turned in space, centre at cx,cy"""
    if z<.02 or a<=.01: return None
    w,h=q.sf.w,q.sf.h; P=[]
    for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
        x,y=x*z,y*z; x,y=x*math.cos(rz)-y*math.sin(rz),x*math.sin(rz)+y*math.cos(rz); Z=0; y,Z=y*math.cos(rx),y*math.sin(rx); x,Z=x*math.cos(ry)+Z*math.sin(ry),-x*math.sin(ry)+Z*math.cos(ry); s=f/(f+Z); P.append((cx+x*s,cy+y*s))
    x0,y0=max(0,int(min(p[0] for p in P))-4),max(0,int(min(p[1] for p in P))-4); x1,y1=min(W,int(max(p[0] for p in P))+5),min(H,int(max(p[1] for p in P))+5)
    if x1-x0<3 or y1-y0<3: return P
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32([(p[0]-x0,p[1]-y0) for p in P])); o=cv2.warpPerspective(arr(q),M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    if mb>=3: o=cv2.blur(o,(1,int(mb))) if mb>0 else o
    if mb<=-3: o=cv2.blur(o,(int(-mb),1))
    o=np.ascontiguousarray(o); put(k,surf(o),x0,y0,a); return P
# ---------- light ----------
_rp={}
def rrpts(x,y,w,h,r,n=240):
    key=(int(x),int(y),int(w),int(h),int(r),n)
    if key not in _rp:
        if len(_rp)>400: _rp.clear()
        S_=[]; 
        for cx,cy,a in((x+w-r,y+r,-1.5708),(x+w-r,y+h-r,0),(x+r,y+h-r,1.5708),(x+r,y+r,3.1416)): S_+=[(cx+r*math.cos(a+i*.0982),cy+r*math.sin(a+i*.0982)) for i in range(17)]
        S_.append(S_[0]); P=np.array(S_); d=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); u=np.linspace(0,d[-1],n+1); _rp[key]=np.stack([np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])],1)
    return _rp[key]
def comet(k,g,x,y,w,h,r,t,cols=('#4FD8FF','#B45CFF'),sp=.30,ln=.30,a=1.,wd=5):
    P=rrpts(x,y,w,h,r); n=len(P)-1; m=int(n*ln); st=6
    for i,c in enumerate(cols):
        hd=((t*sp+i/len(cols))%1)*n
        for j in range(0,m,st):
            q=[P[int(hd-j-z)%n] for z in(0,st//2,st)]; al=(1-j/m)**1.3*a; g.line(q,c,30,al*.95); k.line(q,mix(c,WH,.55*(1-j/m)),wd,al)
def glass(k,x,y,w,h,r,fill='#10101B',fa=.92,edge=.14,ec=WH): k.rr(x,y,w,h,r,fill,fa); k.rr(x,y,w,h,r); k.st(ec,2.2,edge)
def curs(k,x,y,z=1.,a=1.,hand=0,col='#0B0B12'):
    k.c.save(); k.c.translate(x,y); k.c.scale(z,z); P=[(0,0),(0,74),(19,57),(33,88),(49,81),(35,51),(60,49)]; k.poly([(p[0]+4,p[1]+8) for p in P],'#000000',.35*a); k.c.new_path(); [k.c.line_to(*p) for p in P]; k.c.close_path(); k.st('#0B0B12' if col!='#0B0B12' else WH,11,a); k.poly(P,col,a); k.c.restore()
def ripple(k,x,y,u,col=WH,r=120):
    if 0<u<.55: v=u/.55; k.c.new_path(); k.c.arc(x,y,20+r*(1-(1-v)**2),0,7); k.st(col,9*(1-v)+1,(1-v)*.9)
def shade(k,x,y,w,h,r,s=30,a=.22,dy=26,col='#000000'):
    """soft shadow below a rounded box"""
    key=('sh',int(w),int(h),int(r),s,col)
    if key not in _sp:
        q=S(int(w/4)+int(s*1.6)+4,int(h/4)+int(s*1.6)+4); q.c.scale(.25,.25); q.rr(s*3.2,s*3.2,w,h,r,col); b=cv2.GaussianBlur(arr(q),(0,0),s/4); B=cv2.resize(b,None,fx=4,fy=4,interpolation=cv2.INTER_LINEAR); _sp[key]=(surf(B),B)
    put(k,_sp[key][0],x-s*3.2,y-s*3.2+dy,a)
def ava(k,n,x,y,r,mood='calm',ring=WH,bgc='#2A3358',look=(0,0),a=1.,ra=1.,tilt=0):
    k.c.save(); k.circ(x,y,r+r*.075,ring,ra); k.c.new_path(); k.c.arc(x,y,r,0,7); k.c.clip(); k.grad(x-r,y-r,2*r,2*r,mix(bgc,WH,.28),bgc); d=CH[n]; k.ell(x,y+r*1.12,r*.92,r*.56,d['shirt']); k.head(x,y+r*.06,r*.56,mood,look,d['hair'],tilt,d.get('skin',SK)); k.c.restore()
def tagn(k,fg=WH,bgc='#0B0B14',dot='#FFD60A',a=.72): w=tw_('THE HIDDEN MIND','D7',33)+84; k.rr(40,146,w,62,31,bgc,a); k.rr(40,146,w,62,31); k.st(fg,2,.18); k.circ(74,177,9,dot); txt(k,96,177,'THE HIDDEN MIND',33,fg,'D7','lm')
def icon(k,n,x,y,z,col=WH,w=None):
    """simple own line icons on a 100 unit box"""
    k.c.save(); k.c.translate(x,y); k.c.scale(z/100,z/100); w=w or 9; L=lambda P: k.line(P,col,w)
    if n=='cari': k.c.new_path(); k.c.arc(-8,-8,28,0,7); k.st(col,w); L([(13,13),(36,36)])
    elif n=='silang': L([(-26,-26),(26,26)]); L([(26,-26),(-26,26)])
    elif n=='betul': L([(-30,2),(-8,24),(32,-22)])
    elif n=='tel': k.c.new_path(); k.c.move_to(-34,-26); k.c.curve_to(-34,14,-6,40,30,36); k.st(col,w*2.2); L([(-34,-26),(-20,-14)]); L([(30,36),(18,20)])
    elif n=='kopi': k.c.new_path(); k.c.move_to(-30,-14); k.c.line_to(-22,36); k.c.line_to(14,36); k.c.line_to(22,-14); k.c.close_path(); k.st(col,w); k.c.new_path(); k.c.arc(24,8,13,-1.4,1.7); k.st(col,w); L([(-14,-40),(-10,-28)]); L([(6,-40),(10,-28)])
    elif n=='kotak': k.rr(-32,-22,64,58,6); k.st(col,w); L([(-32,-4),(32,-4)]); L([(0,-22),(0,-4)]); L([(-18,-40),(0,-22),(18,-40)])
    elif n=='mangkuk': k.c.new_path(); k.c.arc(0,-4,36,0,3.1416); k.c.close_path(); k.st(col,w); L([(-14,-18),(-10,-40)]); L([(8,-18),(12,-40)]); L([(-16,38),(16,38)])
    elif n=='pin': k.c.new_path(); k.c.move_to(0,42); k.c.curve_to(-46,-6,-30,-42,0,-42); k.c.curve_to(30,-42,46,-6,0,42); k.st(col,w); k.circ(0,-12,10,col)
    elif n=='hati': k.c.new_path(); k.c.move_to(0,34); k.c.curve_to(-60,-8,-34,-50,0,-20); k.c.curve_to(34,-50,60,-8,0,34); k.f(col)
    elif n=='tong': k.rr(-24,-18,48,56,6); k.st(col,w); L([(-34,-18),(34,-18)]); L([(-12,-32),(12,-32)]); L([(-8,-2),(-8,22)]); L([(8,-2),(8,22)])
    elif n=='hantar': k.poly([(-34,-30),(38,0),(-34,30),(-20,0)],col)
    k.c.restore()
