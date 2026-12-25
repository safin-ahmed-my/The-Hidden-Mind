from st import *
import cv2,ext
G='#FFD60A'; INK='#1B1030'; CREAM='#FFF1D6'
PAL=dict(merah=('#FF6B4A','#C81D4E'),teal=('#19C3B2','#05668D'),ungu=('#9D4EDD','#3C1A78'),hijau=('#5BD16A','#0B7A55'),biru=('#3FB8F0','#1B4FA8'),oren=('#FFB52E','#F0592B'),malam=('#33307A','#120F38'),pink=('#FF8FAB','#C9416F'))
_i=S.__init__
def _in(s,W,H): _i(s,W,H); s.F=1440
S.__init__=_in
# ---------- faces: tudung, songkok ----------
TD={'td_pink':('#F7A6BE','#DB7C9B'),'td_mint':('#9FE0CF','#66B8A4'),'td_krim':('#F6E2BE','#D9BC8A'),'td_ungu':('#B79AF0','#8C6BD0'),'td_biru':('#8FC3F5','#5F96D0')}
_h3=K.head
def head4(s,x,y,r,mood='calm',look=(0,0),hair='safin',tilt=0,skin=SK,**k):
    c=s.c
    if hair in TD:
        A,B=TD[hair]; s.lay(x,y,r/100,tilt); s.ell(0,6,124,140,B); c.new_path(); c.move_to(-108,40); c.curve_to(-150,120,-150,190,-120,236); c.curve_to(-60,276,60,276,120,236); c.curve_to(150,190,150,120,108,40); c.close_path(); s.f(B); s.end()
        K_old(s,x,y,r,mood,look,'none',tilt,skin,**k); s.lay(x,y,r/100,tilt)
        bl=k.get('blink') or mood=='happy' or (int(getattr(s,'t',0)*30+x)%113<4)
        for sx in(-1,1):
            s.ell(sx*56,40,17,9,'#F2607A',.42)
            if not bl: lash(s,sx)
        if not mood.startswith('talk') and mood in('calm','sad','worry','tired'): c.new_path(); (c.arc(0,52,24,.5,2.64) if mood=='calm' else c.arc(0,86,22,3.75,5.67)); s.st('#D8385A',9)
        # cloth with a face opening (inner path runs the other way)
        c.new_path(); c.move_to(0,-138); c.curve_to(92,-138,130,-64,122,20); c.curve_to(118,90,138,140,132,208); c.curve_to(84,262,-84,262,-132,208); c.curve_to(-138,140,-118,90,-122,20); c.curve_to(-130,-64,-92,-138,0,-138); c.close_path()
        c.move_to(0,-74); c.curve_to(-62,-74,-80,-30,-78,18); c.curve_to(-74,74,-40,110,0,110); c.curve_to(40,110,74,74,78,18); c.curve_to(80,-30,62,-74,0,-74); c.close_path(); s.f(A)
        c.new_path(); c.move_to(-96,-40); c.curve_to(-70,-104,40,-120,84,-66); s.st(WH,7,.35)
        for a,b in((-60,150),(10,170),(70,140)): c.new_path(); c.move_to(a*.55,b-30); c.curve_to(a*.8,b,a,b+20,a*1.15,b+62); s.st(B,7,.8)
        s.circ(34,132,11,G); s.circ(34,132,5,WH); s.end(); return
    if hair=='songkok':
        K_old(s,x,y,r,mood,look,'bald' if k.get('old') else 'none',tilt,skin,**{a:b for a,b in k.items() if a!='old'}); s.lay(x,y,r/100,tilt)
        for sx in(-1,1): s.ell(sx*90,-20,14,34,'#8E8E9C')
        c.new_path(); c.move_to(-96,-34); c.curve_to(-60,-58,60,-58,96,-34); c.line_to(84,-138); c.curve_to(50,-156,-50,-156,-84,-138); c.close_path(); s.f('#191624'); c.new_path(); c.move_to(-92,-50); c.curve_to(-58,-72,58,-72,92,-50); s.st('#4A4460',6)
        c.new_path(); c.move_to(-46,50); c.curve_to(-24,34,24,34,46,50); s.st('#8E8E9C',11); s.end(); return
    _h3(s,x,y,r,mood,look,hair,tilt,skin,**k)
K.head=head4
CH.update(aiman=dict(hair='side',skin='#D9A074',shirt='#1D7F8C',pants='#26304F',plain=1),hana=dict(hair='td_pink',skin='#F2C9A2',shirt='#B5305F',pants='#B5305F',fore='#B5305F',sleeve='#B5305F',plain=1,dress='#F7A6BE'),mak=dict(hair='td_krim',skin='#E3B48A',shirt='#6A4BB0',pants='#6A4BB0',fore='#6A4BB0',sleeve='#6A4BB0',plain=1,dress='#F6E2BE'),ayah=dict(hair='songkok',skin='#CF9468',shirt='#2F8F5B',pants='#2F8F5B',plain=1),zul=dict(hair='curly',skin='#C98A5E',shirt='#F28C28',pants='#2E3A63',plain=1),sofea=dict(hair='td_mint',skin='#F2C9A2',shirt='#2B6CB0',pants='#2B6CB0',fore='#2B6CB0',sleeve='#2B6CB0',plain=1,dress='#9FE0CF'),doktor=dict(hair='side',skin='#E0A878',shirt='#F4F7FC',pants='#2E3A63',fore='#F4F7FC'))
def body(k,n,x,y=None,s=1.5,**a):
    d={**CH[n],**a}; y=y or k.F; dr_=d.pop('dress',None)
    if dr_:
        k.lay(x,y,s); c=k.c; c.new_path(); c.move_to(-60,-250); c.curve_to(-78,-160,-92,-70,-96,-22); c.line_to(96,-22); c.curve_to(92,-70,78,-160,60,-250); c.close_path(); k.f(d['shirt']); k.end(); d.setdefault('lf',(-40,0)); d.setdefault('rf',(40,0))
    k.man(x,y,s,**d)
    if dr_:
        k.lay(x,y,s); k.poly([(-94,-52),(94,-52),(96,-24),(-96,-24)],dr_,.95); [k.poly([(-80+i*32,-52+14),(-80+i*32+10,-38-10),(-80+i*32+20,-38),(-80+i*32+10,-28)],G) for i in range(6)]
        for i,(a_,b_) in enumerate(((-44,-120),(8,-96),(48,-134),(-14,-162))): flower(k,a_,b_,13,dr_,.75)
        k.end()
def flower(k,x,y,r,col,a=1.,rot=0,mid=None):
    for i in range(5): t=rot+i*1.2566; k.ell(x+math.cos(t)*r*.72,y+math.sin(t)*r*.72,r*.62,r*.40,col,a,t)
    k.circ(x,y,r*.32,mid or G,a)
# ---------- sticker look ----------
def surf(a): return cairo.ImageSurface.create_for_data(a,0,a.shape[1],a.shape[0],a.shape[1]*4)
_K={}
def stk(k,fn,q=1,px=None,py=None,rot=0,out=7,sh=1):
    if q<=.02: return
    t=S(k.W,k.H); t.t=k.t; fn(t); t.sf.flush(); a=np.frombuffer(t.sf.get_data(),np.uint8).reshape(k.H,-1,4)[...,3]; al=cv2.resize(a,(k.W//2,k.H//2),interpolation=cv2.INTER_AREA)
    if out not in _K: _K[out]=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*out+1,2*out+1))
    m=cv2.resize(cv2.GaussianBlur(cv2.dilate(al,_K[out]),(3,3),0),(k.W,k.H),interpolation=cv2.INTER_LINEAR); w=cv2.merge([m,m,m,m]); z=np.zeros_like(m); b=cv2.merge([z,z,z,cv2.convertScaleAbs(m,alpha=.30)]); px=k.W/2 if px is None else px; py=k.F if py is None else py
    k.lay(px,py,q,rot); 
    if sh: k.c.set_source_surface(surf(b),-px+12,-py+16); k.c.paint()
    k.c.set_source_surface(surf(w),-px,-py); k.c.paint(); k.c.set_source_surface(t.sf,-px,-py); k.c.paint(); k.end()
def boing(t,a=0,d=.5):
    u=t-a
    if u<=0: return 0
    if u>d*2.2: return 1
    return 1-math.exp(-7*u/d)*math.cos(11*u/d)
# ---------- backgrounds ----------
def songket(q,y,h,c1,c2):
    q.rr(0,y,q.W,h,1,c1); q.rr(0,y+5,q.W,5,1,c2); q.rr(0,y+h-10,q.W,5,1,c2); n=15; w=q.W/n
    for i in range(n): x=(i+.5)*w; m=y+h/2; r=h*.27; q.poly([(x-w*.42,m),(x,m-r),(x+w*.42,m),(x,m+r)],c2); q.poly([(x-w*.2,m),(x,m-r*.5),(x+w*.2,m),(x,m+r*.5)],c1)
def bg(k,t,p='merah',floor=1):
    A,B=PAL[p]
    def f(q):
        q.grad(0,0,q.W,q.H,A,B)
        for j in range(26):
            for i in range(20):
                r=13*(1-j/26); x=i*58+(j%2)*29; q.circ(x,q.H-j*44-150,r,WH,.10) if r>1 else 0
    cached(k,('pop',p),f); cx,cy=k.W/2,k.H*.42
    for i in range(10): a=i*.6283+t*.10; k.poly([(cx,cy),(cx+1700*math.cos(a),cy+1700*math.sin(a)),(cx+1700*math.cos(a+.3),cy+1700*math.sin(a+.3))],WH,.10)
    for i,(x,y,r) in enumerate(((90,430,70),(1000,560,88),(60,1090,60),(1010,1200,66))): flower(k,x,y+math.sin(t*1.3+i)*16,r,WH,.16,t*.35*(1 if i%2 else -1),WH)
    if floor: k.poly([(0,k.F-10),(k.W*.3,k.F-34),(k.W*.7,k.F-4),(k.W,k.F-28),(k.W,k.H),(0,k.H)],INK,.28); k.poly([(0,k.F+20),(k.W*.35,k.F),(k.W*.75,k.F+26),(k.W,k.F+4),(k.W,k.H),(0,k.H)],INK,.42)
def rmh(k,t,kind='ruang'):
    C1=dict(ruang=('#F3A65A','#E07A3F','#7A3E2B'),bilik=('#5B4AA8','#3A2C7C','#241A52'),dapur=('#58BFA6','#2F8F86','#6B4230'),klinik=('#A8E0F0','#6FC0DC','#3F7FA0'))[kind]
    def f(q):
        q.grad(0,0,q.W,q.H,C1[0],C1[1])
        for j in range(9):
            for i in range(6): flower(q,i*200+(j%2)*100+30,j*150+120,34,WH,.10,0,WH)
        q.rr(0,q.F-30,q.W,q.H,1,C1[2]); q.rr(0,q.F-44,q.W,18,2,WH,.35); [q.rr(0,q.F+30+i*84,q.W,5,1,'#000000',.16) for i in range(7)]
        x,y=770,470
        if kind!='klinik':
            q.rr(x-150,y-190,300,380,16,WH); q.grad(x-132,y-172,264,344,'#1B2A6B' if kind=='bilik' else '#8FD8F7','#3B4FA0' if kind=='bilik' else '#D8F3FB'); q.circ(x+60,y-90,34,'#FFF3C4' if kind=='bilik' else '#FFD84D')
            q.line([(x-60,y+170),(x-46,y+40),(x-54,y-20)],'#5A3A2A',14); [q.limb((x-54,y-20),(x-54+math.cos(a)*50,y-50+math.sin(a)*20),(x-54+math.cos(a)*92,y-20+math.sin(a)*46),'#1F8A5B',16) for a in(-2.9,-2.2,-1.2,-.4,.3,3.0)]
            q.rr(x-5,y-172,10,344,1,WH); q.rr(x-132,y-4,264,10,1,WH)
        else: q.rr(x-150,y-150,300,230,16,WH); q.rr(x-22,y-110,44,150,8,RED); q.rr(x-75,y-57,150,44,8,RED)
        q.rr(150,330,190,230,10,'#7A3E2B'); q.rr(166,346,158,198,4,CREAM); flower(q,245,445,54,'#D8434B')
    cached(k,('rmh',kind),f)
# ---------- type ----------
def strip(k,x,y,t,sz=112,q=1,bgc=INK,fg=WH,rot=-.03,an=0):
    if q<=.02: return
    w=ext.font('Anton',sz).getlength(t)+sz*.55; h=sz*1.28; k.lay(x,y,q,rot); k.poly([(-w/2+10,-h/2+14),(w/2+20,-h/2+8),(w/2+2,h/2+16),(-w/2-6,h/2+12)],'#000000',.28); k.poly([(-w/2,-h/2),(w/2+10,-h/2-6),(w/2-8,h/2+2),(-w/2-14,h/2-2)],bgc); k.text(0,sz*.015,t,sz,fg,'Anton'); k.end()
def ttl(k,t,lines,at=.1,y=300,sz=112,gap=.18):
    """lines: (text, bg, fg)"""
    for i,l in enumerate(lines): tx,b,f=l if len(l)==3 else (*l,INK if l[1] in(G,WH,CREAM) else WH); z=sz; W=ext.font('Anton',z).getlength(tx)+z*.55; z=z if W<k.W*.92 else z*k.W*.92/W; strip(k,k.W/2+(-14 if i%2 else 14),y+i*sz*1.36,tx,z,boing(t,at+i*gap),b,f,-.035 if i%2==0 else .02)
def capn(k,ws,hi):
    z=60; y=k.H*.795; f=ext.font('Arch',z); sp=20; L=[f.getlength(w) for w in ws]; mw=k.W*.84; R=[[]];cw=0
    for i,l in enumerate(L):
        if R[-1] and cw+l>mw: R.append([]);cw=0
        R[-1].append(i);cw+=l+sp
    W=max(sum(L[i] for i in r)+sp*(len(r)-1) for r in R)+70; h=len(R)*z*1.42+30; k.rr(k.W/2-W/2,y-h/2,W,h,30,INK,.70); k.rr(k.W/2-W/2,y-h/2,W,h,30); k.st(WH,3,.35)
    for j,r in enumerate(R):
        x=k.W/2-(sum(L[i] for i in r)+sp*(len(r)-1))/2; yy=y+(j-(len(R)-1)/2)*z*1.42
        for i in r:
            if i==hi: k.rr(x-11,yy-z*.66,L[i]+22,z*1.32,16,G)
            k.text(x,yy,ws[i],z,INK if i==hi else WH,'Arch','lm'); x+=L[i]+sp
def bubl(k,x,y,t,q=1,tail=-1,sz=54,bgc=WH,mw=560):
    if q<=.02: return
    L=k.wrap(t,sz,mw,'Arch'); f=ext.font('Arch',sz); w=max(f.getlength(l) for l in L)+76; h=len(L)*sz*1.28+50; k.lay(x+tail*w*.28,y+h/2+44,q); k.c.translate(-tail*w*.28,-h/2-44); k.rr(-w/2+10,-h/2+14,w,h,40,'#000000',.25); k.rr(-w/2-7,-h/2-7,w+14,h+14,46,INK); k.poly([(tail*w*.12,h/2-2),(tail*w*.36,h/2+66),(tail*w*.36,h/2-2)],INK); k.rr(-w/2,-h/2,w,h,40,bgc); k.poly([(tail*w*.16,h/2-10),(tail*w*.34,h/2+44),(tail*w*.335,h/2-10)],bgc)
    for i,l in enumerate(L): k.text(0,(i-(len(L)-1)/2)*sz*1.28,l,sz,INK if bgc!=RED else WH,'Arch')
    k.end()
def heart(k,x,y,z,col='#FF3B5C'): stk(k,lambda s:hrt(s,x,y,z,col),1,x,y,out=6) if z>.05 else 0
def tagm(k): k.rr(40,146,446,62,14,INK); k.circ(72,177,10,G); k.text(94,178,'THE HIDDEN MIND',34,WH,'Arch','lm')
def wipe(k,u):
    """u from -1 to 1 around a cut: diagonal paper bars cross the picture"""
    for i,(c,o) in enumerate(((G,0),('#FF3B5C',.34),(INK,.68))):
        x=(u*1.55+o*.55-.18)*k.W*1.5; a=k.W*.5-x*-1; w=k.W*.95; cx=x+k.W*.5; k.poly([(cx-w/2+260,-20),(cx+w/2+260,-20),(cx+w/2-260,k.H+20),(cx-w/2-260,k.H+20)],c)
