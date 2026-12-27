# style 3: chat story; style 4: glass over nature
from neo import *
from alam import k_land,kaca,land
# ===== 3 CHAT =====
CA,CB=('#22B8A6','#0E7F8C'),('#FF7FA2','#D8437A')
def h_bg(k,g,t,mood=0.,col=None):
    A,B=mix('#141A33','#2A0F1E',mood),mix('#0A0D1C','#12060D',mood); k.grad(0,0,W,H,A,B); c1,c2=mix('#2C6BFF','#FF2F55',mood),mix('#FF5C8A','#FF7A3C',mood); g.glow(90+60*math.sin(t*.5),420,640,c1,.42); g.glow(W-70+50*math.cos(t*.4),1180,700,c2,.38)
    for i in range(12): a=(i*.377)%1; y=(H+80-((t*(26+i*4)+i*173)%(H+160))); g.circ(a*W+30*math.sin(t*.6+i*2),y,16+i%4*9,c1 if i%2 else c2,.30)
def h_head(k,t,n,name,st,u=9,typing=0,mood='calm'):
    s=e5(u,0,.6); y=334-140*(1-s); k.rr(70,y-86,940,172,60,'#1B2240',.96*s); k.rr(70,y-86,940,172,60); k.st(WH,2.4,.16*s); ava(k,n,166,y,58,mood,WH,CB[1] if n in('hana','mak','sofea') else CA[1],a=s); k.circ(208,y+42,14,'#0F1430',s); k.circ(208,y+42,10,'#4BE07A',s); txt(k,254,y-24,name,54,WH,'D7','lm',s)
    if typing: txt(k,254,y+34,'sedang menaip',36,'#8FE8B0','D5','lm',s); [k.circ(254+tw_('sedang menaip','D5',36)+18+i*18,y+38-6*max(0,math.sin(t*9-i*.9)),5,'#8FE8B0',s) for i in range(3)]
    else: txt(k,254,y+34,st,36,'#AEB6D4','D5','lm',s)
def h_msg(k,g,x,y,n,t_,u,side,sz=66,type_=0,mood='calm',mw=600,tick=0,sh=0,cols=None,rx=0,big=1.,fc=(0,0)):
    """one chat bubble with a face; side -1 left, 1 right; returns its height"""
    ls=k.wrap(t_,sz,mw,'D6'); w=max(tw_(l,'D6',sz) for l in ls)+92; h=len(ls)*sz*1.24+64; s=spr(u,0,.55)
    if s<=0: return h
    A,B=cols or (CB if side<0 else CA); ax=x+ (88 if side<0 else W-88-2*0) if 0 else (118 if side<0 else W-118); bx=(206 if side<0 else W-206-w)+sh; dn=len(t_) if not type_ else int(len(t_)*cl((u-.12)/type_))
    k.lay(bx+(0 if side<0 else w),y+h,s*big); ox,oy=(0 if side<0 else -w),-h; shade(k,ox,oy,w,h,48,30,.35*cl(u/.2)); k.c.save(); k.rr(ox,oy,w,h,48); k.c.clip(); k.grad(ox,oy,w,h,A,B); k.rr(ox,oy,w,h*.42,48,WH,.10); k.c.restore()
    p=ox+(0 if side<0 else w); d=-1 if side<0 else 1; k.poly([(p-d*52,oy+h-4),(p+d*20,oy+h+16),(p-d*4,oy+h-52)],B); c=0
    for i,l in enumerate(ls):
        m=l[:max(0,dn-c)]; c+=len(l)+1; txt(k,ox+46,oy+32+sz*.62+i*sz*1.24,m,sz,WH,'D6','lm') if m else 0
    k.end()
    if tick: txt(k,bx+w-10,y+h+40,'Dibaca' if tick>1 else 'Dihantar',32,'#AEB6D4','D5','rm',cl((u-.35)/.2))
    ava(k,n,ax,y+h-60,74*spr(u,-.05,.5),mood,WH,B,fc); return h
def h_dots(k,t,y,u,side=-1,n='hana',mood='sad'):
    s=spr(u,0,.45)
    if s<=0: return
    A,B=CB if side<0 else CA; x=206 if side<0 else W-206-210; k.lay(x+(0 if side<0 else 210),y+124,s); ox=0 if side<0 else -210; k.rr(ox,-124,210,124,52,A); k.poly([(ox+44,-4),(ox-20,16),(ox+4,-52)] if side<0 else [(ox+166,-4),(ox+230,16),(ox+206,-52)],A); [k.circ(ox+55+i*50,-62-14*max(0,math.sin(t*8-i*.95)),15,WH) for i in range(3)]; k.end(); ava(k,n,118 if side<0 else W-118,y+64,74*s,mood,WH,B)
def h_flip(k,g,u,front,back,y=800,at=0,col=('#FF5470','#8A1F5C'),w=920,h=420,sz=84):
    """a bubble turns over in space and shows what it really means"""
    v=io(u,at,.62); an=math.pi*v; f=v<.5; tx=front if f else back; key=('flip',tx,f,sz,w,h)
    def fn(q):
        A,B=CB if f else col; q.c.save(); q.rr(3,3,w-6,h-6,64); q.c.clip(); q.grad(0,0,w,h,A,B); q.rr(0,0,w,h*.4,60,WH,.09); q.c.restore(); q.rr(4,4,w-8,h-8,62); q.st(WH,4,.55 if not f else .2); z=sz if not f else sz+14; ls=q.wrap(tx,z,w-120,'D7'); [txt(q,w/2,h/2+(i-(len(ls)-1)/2)*z*1.2,l,z,WH,'D7') for i,l in enumerate(ls)]
    s=.6+.4*spr(u,-.45,.6); g.glow(W/2,y,700,col[0] if not f else CB[0],.50*(v if not f else .5)); emit(k,g); warp(k,pcache(key,w,h,fn),W/2,y+10*math.sin(u*1.6),s*(1+.10*math.sin(math.pi*v)),.10*math.sin(u*1.1),(an if f else an-math.pi)+.10*math.sin(u*.9),.015*math.sin(u))
# ===== 4 KACA =====
def l_pin(k,x,y,w,name,sub,u,at=0,chips=(),W_=900,sz=96):
    """glass name card for a place"""
    s=spr(u,at,.65)
    if s<=0: return
    h=300; ww=W_*(.25+.75*e5(u,at,.6)); a=cl((u-at)/.18); k.lay(W/2,y+h/2,.9+.1*s); k.c.translate(-W/2,-y-h/2); kaca(k,W/2-ww/2,y,ww,h,70,a,dark=.16); x0=W/2-ww/2
    if u>at+.12: k.circ(x0+112,y+150,66*spr(u,at+.14,.5),WH,.95); icon(k,'pin',x0+112,y+152,92*spr(u,at+.2,.5),'#0E7F5A',11); ktx(k,x0+212,y+112,name,sz,u-at-.2,WH,'D7','lm',stag=.024); ktx(k,x0+214,y+206,sub,54,u-at-.42,'#EAF6FF','D5','lm',stag=.016)
    k.end()
    for i,(tx,ta) in enumerate(chips):
        q=spr(u,ta,.55)
        if q>0: cw=tw_(tx,'D6',50)+150; cx=W/2-450 if i%2==0 else W/2+450-cw; cy=y+h+34+i*140; k.lay(cx+cw/2,cy+56,q); k.c.translate(-cx-cw/2,-cy-56); kaca(k,cx,cy,cw,112,56,min(1,q),dark=.14); k.circ(cx+58,cy+56,30,WH,.95); icon(k,'betul',cx+58,cy+56,44,'#0E7F5A',14); txt(k,cx+106,cy+56,tx,50,WH,'D6','lm'); k.end()
def l_ask(k,u,q,y=700,at=.1,type_=.75,bad=None,btn='Teka'):
    """glass question box with typed text; `bad` = second at which the answer is marked wrong"""
    s=spr(u,at-.1,.6); h=360; x,w=80,920; sh=math.sin(u*68)*16*max(0,1-(u-bad)/.38) if bad and u>bad else 0; r=io(u,bad,.15) if bad else 0; k.lay(W/2+sh,y+h/2,.8+.2*s); k.c.translate(-W/2,-y-h/2); kaca(k,x,y,w,h,64,cl(u/.2),mix(WH,'#FF2B4A',r),.13+.42*r,dark=.14*(1-r)); n=int(len(q)*cl((u-at)/type_)); txt(k,x+64,y+118,q[:n],82,WH,'D7','lm'); 
    if u%.7<.45 or n<len(q): k.rr(x+72+tw_(q[:n],'D7',82),y+72,7,92,3,WH)
    bx,by=x+w-250,y+h-134; k.rr(bx,by,200,92,46,mix('#FF5A2C','#FFFFFF',r)); txt(k,bx+100,by+46,'Salah' if r>.5 else btn,48,WH if r<.5 else '#E3183C','D7'); k.end()
    if bad and u>bad-.62: m=e3(u,bad-.62,.55); curs(k,bx+130+(1-m)*260,by+66+(1-m)*420,1.45,col=WH); ripple(k,bx+100,by+46,u-bad,WH,170)
    if bad and u>bad: z=spr(u,bad,.5); k.lay(W/2,y-190,z,-.06); k.circ(0,0,120,'#FF2B4A'); icon(k,'silang',0,0,190,WH,13); k.end()
def l_cap(k,t,g,y=1450,until=None,acc='#FFE14A',sz=88):
    kcap(k,t,g,y,sz,WH,acc,'D8',until=until,shade='#04140C')
