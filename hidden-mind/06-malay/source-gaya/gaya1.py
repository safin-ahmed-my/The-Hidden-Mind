# style 1: neon search light on black; style 2: 3D money cards in green
from neo import *
# ===== 1 NEON =====
CY1,PU='#4FD8FF','#B45CFF'
def n_bg(k,g,t,col='#5B22F0',core='#CDB6FF',amp=1.,y=0):
    def f(q): q.rr(0,0,W,H,1,'#07070D'); [q.circ(x*60+30,y_*60+30,1.8,WH,.075) for x in range(18) for y_ in range(32)]
    cached(k,('neon',),f); p=(.86+.14*math.sin(t*1.5))*amp
    g.glow(W/2,H+170+y,1080,col,min(1,.95*p)); g.glow(W/2,H+150+y,620,core,min(1,.75*p))
    for i in range(16):
        a=(i*.618)%1; yy=(H-((t*(38+i*5)+i*211)%(H+80))); g.circ(a*W+26*math.sin(t*.7+i),yy,7,core,.35*(.5+.5*math.sin(t*2+i*1.7)))
def n_bal(k,g,t,u,v0=5240,at=.55,d=1.25,label='Baki akaun',lost=(1900,1700,1640)):
    """a balance that drains to zero"""
    q=cl((u-at)/d); val=v0*(1-q**.8) if q<1 else 0; red=io(u,at,.5); sh=math.sin(u*60)*9*(1-cl((u-at-d)/.35)) if u>at+d else 0; s=.86+.14*spr(u,0,.5); x,y,w,h=90,560,900,420
    k.lay(W/2+sh,y+h/2,s); g.lay(W/2+sh,y+h/2,s); k.c.translate(-W/2,-y-h/2); g.c.translate(-W/2,-y-h/2)
    c1,c2=mix(CY1,'#FF3355',red),mix(PU,'#FF7A3C',red); glass(k,x,y,w,h,54,'#0D0D17',.94); comet(k,g,x,y,w,h,54,u,(c1,c2),.34); emit(k,g)
    txt(k,x+64,y+88,label,50,'#A9AEC4','D5','lm'); icon(k,'silang' if q>=1 else 'betul',x+w-92,y+88,62,'#FF3355' if red>.5 else CY1,11)
    s_=f'RM {val:,.2f}'; txt(k,W/2,y+238,s_,138 if len(s_)<11 else 126,WH,'D7',c2=mix('#BFEFFF','#FF5570',red)); k.end(); g.end()
    for i,n in enumerate(lost):
        z=u-at-.05-i*.36
        if 0<z<.95: v=e3(z,0,.95); txt(k,W/2+(i-1)*250,y+h+90+v*230,f'− RM {n:,}',60,'#FF5570','D7',a=min(1,z*8)*(1-v**2.2),lv=int(3*max(0,v-.6)/.4))
def n_search(k,g,t,u,q,click=1.25,y=760,z0=1.75,type_=1.0,res=0):
    """search bar with running light, typed question, mouse click"""
    n=int(len(q)*cl(u/type_)); s=1+(z0-1)*(1-io(u,.15,type_)); x,w,h=70,940,168; foc=(1-io(u,.15,type_)); k.lay(W/2+foc*300,y+h/2,s); g.lay(W/2+foc*300,y+h/2,s); k.c.translate(-W/2,-y-h/2); g.c.translate(-W/2,-y-h/2); pr=1-.03*math.exp(-((u-click)/.07)**2)
    glass(k,x,y,w,h,56,'#0B0B14',.95); comet(k,g,x,y,w,h,56,u*1.1,(CY1,PU),.42); emit(k,g); txt(k,x+58,y+h/2,q[:n],58,WH,'D6','lm'); cx=x+58+tw_(q[:n],'D6',58)
    if u%.8<.5 or n<len(q): k.rr(cx+8,y+48,6,72,3,CY1)
    bx=x+w-96; on=cl((u-click)/.15); k.rr(bx-52*pr,y+h/2-52*pr,104*pr,104*pr,34,mix('#1C1C2B',PU,on)); icon(k,'cari',bx,y+h/2,72*pr,WH,10); k.end(); g.end()
    m=e3(u,click-.75,.65)
    if u>click-.75: curs(k,1080-(1080-bx-6)*m,y+h/2+16+(1-m)*430,1.5); ripple(k,bx,y+h/2,u-click,CY1,150)
def n_rows(k,g,u,rows,y=720,at=0,bad=9e9,gap=.28):
    """results that drop in; after `bad` they turn red and shake"""
    r=io(u,bad,.25); sh=math.sin(u*70)*14*max(0,1-(u-bad)/.4) if u>bad else 0
    for i,(ic,t1,t2) in enumerate(rows):
        s=spr(u,at+i*gap,.5); v=cl((u-at-i*gap)/.2)
        if v<=0: continue
        yy=y+i*196-60*(1-s); x=90+sh; c=mix('#8C90A8','#FF3355',r if i<9 else 0); glass(k,x,yy,900,168,46,mix('#10101B','#2A0A16',r),.93*v,.16+.5*r,mix(WH,'#FF3355',r)); g.rr(x+20,yy+150,860,10,5,mix(PU,'#FF3355',r),.55*v)
    emit(k,g)
    for i,(ic,t1,t2) in enumerate(rows):
        s=spr(u,at+i*gap,.5); v=cl((u-at-i*gap)/.2)
        if v<=0: continue
        yy=y+i*196-60*(1-s); x=90+sh; k.rr(x+34,yy+32,104,104,30,mix('#1E1E30','#FF3355',r),v); icon(k,'silang' if r>.5 else ic,x+86,yy+84,70,WH,10); ktx(k,x+172,yy+(64 if t2 else 84),t1,56,u-at-i*gap,WH,'D6','lm'); txt(k,x+172,yy+122,t2,38,'#9BA0B8','D5','lm',v) if t2 else 0
def n_num(k,g,u,D,y=760,sz=430,sub='',subat=1.6):
    """very large digits, each lands when it is said; D = [(char, time)]"""
    n=len(D); L=[tw_(c,'D8',sz) for c,_ in D]; T=sum(L)+30*(n-1); x=W/2-T/2; last=max(a for _,a in D)
    for i,(c,a) in enumerate(D):
        z=u-a
        if z>0: g.glow(x+L[i]/2,y,420,PU if i%2 else CY1,.75*math.exp(-z*2.2)+.22)
        x+=L[i]+30
    for j in range(3):
        z=(u-last-.2-j*.42)
        if z>0: v=(z%1.5)/1.5; q=rrpts(W/2-T/2-60-v*170,y-250-v*170,T+120+v*340,500+v*340,150+v*120,120); g.line([tuple(p) for p in q],CY1,22,.5*(1-v)); k.line([tuple(p) for p in q],CY1,3.5,.55*(1-v))
    emit(k,g); x=W/2-T/2
    for i,(c,a) in enumerate(D):
        z=u-a
        if z>0: s=1+.9*(1-e5(z,0,.35)); k.lay(x+L[i]/2,y,s); txt(k,0,0,c,sz,WH,'D8',a=cl(z/.12),lv=int(round(3*(1-cl(z/.22)))),c2='#9D7BFF'); k.end()
        x+=L[i]+30
    if sub and u>subat:
        z=u-subat; ww=(tw_(sub,'D6',50)+110)*(.3+.7*e5(z,0,.5)); k.rr(W/2-ww/2,y+330,ww,104,52,'#0D0D17',.95); comet(k,g,W/2-ww/2,y+330,ww,104,52,u,(CY1,PU),.4); emit(k,g,grain=0); ktx(k,W/2,y+382,sub,50,z-.1,WH,'D6',stag=.012)
# ===== 2 KAD 3D =====
LI,LD='#9CF25A','#1E4A17'
def c_bg(k,g,t,pos=0.,col='#7BE03C'):
    cached(k,('kad',),lambda q:q.grad(0,0,W,H,'#0E150F','#070B08')); a=.8+.2*math.sin(t*1.2); g.glow(W*(.5+.32*math.sin(t*.35+pos)),H*1.02,900,col,.62*a); g.glow(W*(.5-.4*math.cos(t*.27)),-60,620,'#2F7A22',.42)
    for i in range(5): y=H*.985-i*i*17-i*20; g.line([(0,y),(W,y)],col,3,.10)
def c_num(k,g,u,v,y=700,sz=300,pre='RM',red=0,sub=None,z0=1):
    s=f'{v:,.0f}'; Lw=tw_(s,'D7',sz); sz=sz*min(1,930/Lw); a=mix(LI,'#FF5A4A',red); b=mix('#173A12','#4A0F0C',red); g.glow(W/2,y,560,mix('#7BE03C','#FF3B2F',red),.30); emit(k,g); k.lay(W/2,y,z0); txt(k,0,0,s,sz,mix('#D8FFB8','#FFC4BC',red),'D7',c2=mix('#4FA52B','#B8261C',red)); k.end(); txt(k,W/2,y-sz*.66,pre,74,mix('#CFE9C2','#FFC4BC',red),'D6')
    if sub: txt(k,W/2,y+sz*.68,sub,54,'#A9C2A0','D5')
def c_row(ic,t1,t2,btn='',on=0.,ph=0.,red=0.,w=960,h=196):
    """one list row as a panel: black to green moving light, icon, amount button"""
    ph=round(ph*12)/12; on=round(on,1)
    def f(q):
        A,B=mix('#8FE653','#FF6A52',red),mix('#2C5E1D','#6A1B12',red); q.c.save(); q.rr(6,6,w-12,h-12,48); q.c.clip(); q.rr(0,0,w,h,1,'#0B110B'); lg=cairo.LinearGradient(w*.28,0,w,0); lg.add_color_stop_rgba(0,*C(B,0)); lg.add_color_stop_rgba(.55,*C(B,.9)); lg.add_color_stop_rgba(1,*C(A,.85)); q.c.set_source(lg); q.c.rectangle(0,0,w,h); q.c.fill()
        for i in range(3): q.glow(w*(.42+.2*i)+60*math.sin(ph+i*2),h*(.5+.4*math.cos(ph*1.3+i)),190,A if i%2 else '#0B110B',.75)
        q.c.restore(); q.rr(6,6,w-12,h-12,48); q.st(A,3.2,.75); q.rr(36,40,116,116,34,'#0B110B',.65); icon(q,ic,94,98,80,A,9); txt(q,182,78 if t2 else 98,t1,58,WH,'D6','lm'); txt(q,182,138,t2,38,'#C9DCC2','D5','lm') if t2 else 0
        if btn:
            bw=tw_(btn,'D6',42)+(110 if on>.5 else 64); q.rr(w-40-bw,52,bw,92,46,mix('#13260F',A,on*.55),.92); q.rr(w-40-bw,52,bw,92,46); q.st(A,3,.9); txt(q,w-40-bw+32,98,btn,42,WH,'D6','lm')
            if on>.5: q.circ(w-40-42,98,24,A); icon(q,'betul',w-82,98,38,'#0B110B',14)
    return pcache(('row',ic,t1,t2,btn,on,ph,round(red,1),w,h),w,h,f)
def c_bars(k,g,t,u,V,L,y=1130,red=9):
    """day columns in space"""
    n=len(V)
    def f(q):
        q.rr(4,4,892,592,56,'#0C130C',.94); q.rr(4,4,892,592,56); q.st(LI,3,.35)
        for i in range(4): q.line([(60,110+i*110),(840,110+i*110)],WH,2,.07)
        for i,v in enumerate(V):
            h=max(14,v*400*spr(u,.1+i*.2,.5)); x=96+i*(720/n)+ (720/n-120)/2; c=mix(LI,'#FF5A4A',1 if i>=red else 0); q.grad(x,500-h,120,h,c,mix(c,'#0B110B',.72)); q.rr(x,500-h,120,10,5,WH,.6); txt(q,x+60,548,L[i],42,'#C9DCC2','D6')
    warp(k,pnl(900,600,f),W/2,y,1.04,-.32,.30-.42*io(u,0,3),.02)
def c_beam(k,g,u,x0,y0,x1,y1,d=.6,col=LI):
    if 0<u<d+.5: v=e3(u,0,d); a=1-cl((u-d)/.5); P=[(x0+(x1-x0)*max(0,v-.35),y0+(y1-y0)*max(0,v-.35)),(x0+(x1-x0)*v,y0+(y1-y0)*v)]; g.line(P,col,34,.9*a); k.line(P,'#EFFFE2',6,a)
