# own painted landscapes (numpy), cached as .npy; k_land() pans over them
from neo import *
def fbm(w,h,sx,sy,seed,oc=5,pers=.5):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1.;T=0
    for i in range(oc):
        n=r.random((max(2,int(h/sy*2**i))+3,max(2,int(w/sx*2**i))+3)).astype(np.float32); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); T+=a; a*=pers
    return o/T
def rgb(h): return np.array(C(h)[:3],np.float32)
def vg(w,h,st):
    y=np.linspace(0,1,h); return np.stack([np.interp(y,[s[0] for s in st],[C(s[1])[i] for s in st]) for i in range(3)],-1).astype(np.float32)[:,None].repeat(w,1)
def over(im,col,m): m=m[...,None]; return im*(1-m)+col*m
def ridge(w,base,amp,seed,rough=.5,sc=500):
    n=fbm(w,8,sc,8,seed,6,rough)[4]; return base-amp*(n-n.mean())*2
WW,HH=1500,2100
def kundasang():
    w,h=WW,HH; Y,X=np.mgrid[0:h,0:w].astype(np.float32); im=vg(w,h,[(0,'#2F7FD6'),(.25,'#7EC0F2'),(.42,'#FFE9C0'),(1,'#FFE9C0')]); c=fbm(w,h,520,230,3,6,.55); m=np.clip((c-.52)*5,0,1)*np.clip(1-(Y/h-.33)*7,0,1); sh=np.clip((fbm(w,h,300,140,9,5)-.35)*2,0,1); im=over(im,(rgb('#C9DCF0')*(1-sh[...,None])+rgb('#FFFFFF')*sh[...,None]),m*.92)
    sx,sy=1130,560; d=np.hypot(X-sx,Y-sy); im+=np.exp(-(d/260)**1.2)[...,None]*rgb('#FFD890')*.75
    # the jagged granite massif
    r=np.random.default_rng(12); px=[0,120,240,330,400,440,480,520,560,610,650,700,740,800,850,900,960,1040,1150,1290,1500]; py=[930,880,800,690,600,560,590,520,560,490,530,470,520,500,560,545,620,700,790,860,930]; top=np.interp(np.arange(w),px,py)+ (fbm(w,8,70,8,4,4,.6)[4]-.5)*60; mt=np.clip((Y-top[None])/2,0,1); lit=fbm(w,h,90,260,8,6,.62); gx=np.clip((lit-np.roll(lit,9,1))*7+.5,0,1); rock=rgb('#4C5F86')*(1-gx[...,None])+rgb('#B9B7C8')*gx[...,None]; f=np.clip((Y-top[None]-60)/330,0,1)[...,None]; rock=rock*(1-f)+rgb('#5E8F95')*f; im=over(im,rock,mt); 
    ms=np.clip(1-np.abs(Y-930)/170,0,1)*np.clip((fbm(w,h,600,120,21,5)-.30)*2.4,0,1); im=over(im,rgb('#FFF6E2'),ms*.85)
    def hill(base,amp,seed,c1,c2,str_,sc,im,wav=0):
        tp=ridge(w,base,amp,seed,.35,sc); m=np.clip((Y-tp[None])/2,0,1); dep=np.clip((Y-tp[None])/420,0,1); g=fbm(w,h,26,9,seed+50,4,.7); big=fbm(w,h,420,210,seed+80,3); l=np.clip(.55+(big-.5)*2.2+(g-.5)*str_-dep*.25,0,1)
        if wav: l=np.clip(l+.13*np.sin((Y-tp[None])/ (13+dep*22)+big*9)*(1-dep*.3),0,1)
        col=rgb(c1)*(1-l[...,None])+rgb(c2)*l[...,None]; rim=np.exp(-np.clip(Y-tp[None],0,999)/14)[...,None]*.35; col=col+rim*rgb('#FFF3B0'); return over(im,col,m),tp
    im,_=hill(1010,150,31,'#2F7F63','#A7D98B',.5,620,im); im,_=hill(1130,170,33,'#2C7A3E','#A6DB55',.7,760,im,1)
    # tree line
    tr=ridge(w,1290,120,37,.6,90); n=fbm(w,h,34,34,39,4,.7); m=np.clip((Y-tr[None]-(n-.5)*70)/3,0,1)*np.clip((1370-Y)/20,0,1); im=over(im,rgb('#1D5A33')*(.7+.7*n[...,None]),m)
    im,t3=hill(1330,130,35,'#2E8B2F','#C4EE5B',.9,900,im,1); im,_=hill(1640,120,41,'#1F6A22','#93D13F',1.5,1000,im)
    k=S(w,h); k.F=h
    for x,z in((250,.8),(470,.62),(660,.9),(900,.55),(1130,.75),(1290,.6)):  # cows on the third hill
        y=t3[x]+100+z*60; k.lay(x,y,z*.95); k.ell(0,34,62,9,'#0C3A14',.45); [k.rr(a,0,9,32,3,'#2A211E') for a in(-34,-22,20,33)]; k.rr(-46,-34,92,46,20,'#F8F4EC'); k.ell(-14,-18,18,13,'#2A211E',1,.3); k.ell(24,-8,15,12,'#2A211E',1,-.3); k.rr(38,-50,30,28,11,'#2A211E'); k.rr(52,-38,20,15,7,'#F3B9A8'); k.end()
    a=arr(k).astype(np.float32)/255; im=im*(1-a[...,3:])+a[...,[2,1,0]]; bl=cv2.GaussianBlur(im,(0,0),7); f=np.clip((Y-1660)/260,0,1)[...,None]; im=im*(1-f)+bl*f; return im
def skymirror():
    w,h=WW,HH; hz=1040; Y,X=np.mgrid[0:h,0:w].astype(np.float32); up=vg(w,hz,[(0,'#2A3E97'),(.35,'#7E63C6'),(.62,'#F08FA6'),(.85,'#FFC07A'),(1,'#FFEBB4')]); y,x=Y[:hz],X[:hz]; c=fbm(w,hz,620,120,5,6,.58); m=np.clip((c-.50)*5,0,1)*np.clip(y/hz*2.2,0,1); lit=np.clip(y/hz,0,1)[...,None]; up=over(up,rgb('#8C78C4')*(1-lit)+rgb('#FFD9B8')*lit,m*.85); c2=fbm(w,hz,300,60,17,5,.55); up=over(up,rgb('#FF9E8C'),np.clip((c2-.6)*6,0,1)*.6); d=np.hypot((x-820),(y-930)); up+=np.exp(-(d/190)**1.25)[...,None]*rgb('#FFE2A0')*.55; up=over(np.clip(up,0,1),np.array([1.,1.,.97],np.float32),np.clip((66-d)/3,0,1))
    dn=up[::-1].copy(); dn=np.concatenate([dn,np.repeat(dn[-1:],max(0,h-2*hz)+20,0)])[:h-hz]; yy=np.arange(h-hz,dtype=np.float32)[:,None].repeat(w,1); rip=fbm(w,h-hz,300,22,27,4,.6)-.5; mp=(np.tile(np.arange(w,dtype=np.float32),(h-hz,1))+rip*yy*.035).astype(np.float32); dn=cv2.remap(dn,mp,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); dn=dn*np.linspace(.93,.70,h-hz)[:,None,None].astype(np.float32); im=np.concatenate([up,dn]); ln=np.exp(-np.abs(Y-hz)/3)[...,None]; im=im*(1-.5*ln)+rgb('#5B4A7C')*.5*ln
    # far shore and four friends with their reflection
    k=S(w,h); k.F=h; IN='#2B2147'
    sx_=np.arange(w); sh_=hz-13-9*np.sin(sx_/55.)-6*np.cos(sx_/24.); im=over(im,rgb('#5B4A7C'),.75*((Y>sh_[None])&(Y<=hz)).astype(np.float32)); im=over(im,rgb('#5B4A7C'),.4*((Y<2*hz-sh_[None])&(Y>hz)).astype(np.float32))
    def org(x,s,ar,hj=0):
        k.lay(x,hz+118,s); k.line([(-13,0),(-10,-86)],IN,17); k.line([(13,0),(10,-86)],IN,17); k.rr(-24,-172,48,96,18,IN)
        if hj: k.poly([(-24,-90),(24,-90),(36,-22),(-36,-22)],IN)
        k.circ(0,-198,23,IN); k.line([(-19,-158),(-19+ar[0][0],-158+ar[0][1])],IN,14); k.line([(19,-158),(19+ar[1][0],-158+ar[1][1])],IN,14); k.end()
    P=[(560,1.,((-50,-56),(46,-60)),0),(700,.95,((-44,-62),(38,40)),1),(930,1.03,((-46,38),(50,-66)),0),(1075,.9,((-40,-66),(46,-52)),1)]; [org(*p) for p in P]
    a=arr(k).astype(np.float32)/255; r=np.zeros_like(a); b=hz+118; n=min(b,h-b); r[b:b+n]=a[b-n:b][::-1]; r=cv2.remap(r,(X+(fbm(w,h,260,20,77,4)-.5)*26).astype(np.float32),Y,cv2.INTER_LINEAR); im=im*(1-r[...,3:]*.62)+r[...,[2,1,0]]*.62; im=im*(1-a[...,3:])+a[...,[2,1,0]]; return im
_ld={}
def land(n):
    if n not in _ld:
        p=f'land_{n}.npy'
        if not os.path.exists(p): np.save(p,(np.clip(dict(kundasang=kundasang,skymirror=skymirror)[n](),0,1)[...,::-1]*255).astype(np.uint8))
        a=np.load(p); a4=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]); s=cv2.resize(a4,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(s,(0,0),9); b=cv2.add(cv2.convertScaleAbs(b,alpha=.90),np.full_like(b,16)); b[...,3]=255; _ld[n]=(a4,b)
    return _ld[n]
import os
def cam(z,cx,cy,Z=1): s=z; return np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]])
def k_land(k,n,z=1.,cx=750,cy=1050,mb=0,soft=0):
    k.gl=0; a,b=land(n); F=arr(k); M=cam(z,cx,cy); cv2.warpAffine(a,M,(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); 
    if mb: F[:]=cv2.blur(F,(int(mb),1))
    M2=np.float32([[z,0,M[0,2]/4],[0,z,M[1,2]/4]]); q=cv2.warpAffine(b,M2,(W//4,H//4),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if soft>0: f=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR); F[:]=cv2.addWeighted(F,1-soft,f,soft,0)
    dirty(k); k.fr=surf(np.ascontiguousarray(q))
def kaca(k,x,y,w,h,r,a=1.,tint=WH,ta=.13,dark=0):
    """frosted glass: the blurred view behind, bright edge, soft shadow"""
    if w<8 or h<8: return
    dark=max(dark,getattr(k,'gl',0)); shade(k,x,y,w,h,r,36,.30*a,30); c=k.c; c.save(); k.rr(x,y,w,h,r); c.clip(); c.save(); c.translate(-8,-8); c.scale(4.06,4.06); c.set_source_surface(k.fr,0,0); c.paint_with_alpha(a); c.restore()
    if dark: k.rr(x,y,w,h,r,'#0A1420',dark*a)
    k.rr(x,y,w,h,r,tint,ta*a); lg=cairo.LinearGradient(x,y,x+w*.6,y+h); lg.add_color_stop_rgba(0,1,1,1,.30*a); lg.add_color_stop_rgba(.4,1,1,1,.03*a); lg.add_color_stop_rgba(1,1,1,1,.12*a); c.set_source(lg); c.rectangle(x,y,w,h); c.fill(); c.restore()
    k.rr(x+2,y+2,w-4,h-4,r-2); lg=cairo.LinearGradient(x,y,x+w,y+h); [lg.add_color_stop_rgba(p,1,1,1,v*a) for p,v in((0,.95),(.35,.25),(.7,.18),(1,.8))]; c.set_source(lg); c.set_line_width(3.5); c.stroke()
if __name__=='__main__':
    import sys
    for n in ('kundasang','skymirror'):
        if os.path.exists(f'land_{n}.npy') and n in sys.argv: os.remove(f'land_{n}.npy')
        land(n)
    o=np.concatenate([cv2.resize(land(n)[0][...,:3],(750,1050),interpolation=cv2.INTER_AREA) for n in('kundasang','skymirror')],1); cv2.imwrite('land.jpg',o)
