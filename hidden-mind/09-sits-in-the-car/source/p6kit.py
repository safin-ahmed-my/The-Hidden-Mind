# video-06 kit: daylight picture-book look, dark ink on cream paper with watercolour washes; 16:9 (LEBAR=1) and 9:16
import os,sys,json,re,subprocess,scipy.io.wavfile as wf
from hari6 import *
import hari6 as h6
LN='#22304A'; SK='#F0BB92'; PA='#FFF8EA'; RED='#E4452F'; BLU='#2F7FD6'; GRN='#2F9E63'
def pen(k,p,u=1,w=7,col=LN,**z): h6.pen(k,p,u,w=w,col=col,**z)
def ring_(k,x,y,rx,ry=None,u=1,**z): ry=ry or rx; pen(k,[(x+rx*math.cos(i*.3927-1.5),y+ry*math.sin(i*.3927-1.5)) for i in range(17)],u,**z)
sys.path.insert(0,'../my'); sys.path.insert(0,'../r')
LB=bool(os.environ.get('LEBAR')); SRA=24000
CO='#FF7A6B'; TE='#3FC1B0'; LA='#B79CFF'; GY='#9AA7BC'
FILL={'saf':'#23958B','bil':'#E8743B','zoy':'#C9436B','kid':'#C9436B','mom':'#7C62B8','fr':'#5E86B8','bro':'#C79A3A','doc':'#FFFFFF','dad':'#8C6B4E','fr2':'#4E9A62'}
WASH=['#F0A24A','#5B9BD8','#E9855A','#8E7BD6','#4FB08A','#E7A33C','#4FA8C9','#F2B84B']
OZ=[1.]; INK=[LN]; BGC=[PA]
# ---------- people ----------
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(8,min(math.hypot(dx,dy),(l1+l2)*.995)); q=math.atan2(dy,dx); c=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); an=q+bend*math.acos(c); return (a[0]+l1*math.cos(an),a[1]+l1*math.sin(an)),(a[0]+d*math.cos(q),a[1]+d*math.sin(q))
def org(k,x,y,s,kd,la=(-50,120),ra=(50,120),pose='st',face=1,mood=0,look=0,a=1,cast=0,ph=0.,lean=0,tilt=0,hb=(1,-1),slip=0,w=7):
    """person; feet/ground at (x,y). hands are given from the shoulders. pose st, sit (floor), ch (chair), walk"""
    s*=OZ[0]
    if a<=0 or s<=0: return
    k.lay(x,y,s); kw=dict(w=w,a=a); kid=kd=='kid'; leg,tor,hr=(118,104,56) if kid else (196,150,54); f=FILL[kd]
    if pose=='sit': hy=-34
    elif pose=='ch': hy=-122
    else: hy=-leg
    sh=hy-tor; hd=sh-(74 if kid else 80); lx=lean
    skirt=kd in('zoy','mom','kid','fr2')
    feet=((-24,0),(24,0)) if pose=='st' else ((face*150,0),(face*196,0)) if pose=='sit' else ((face*84-14,0),(face*84+22,0)) if pose=='ch' else ((44*math.sin(ph),-18*max(0,math.cos(ph))),(-44*math.sin(ph),-18*max(0,-math.cos(ph))))
    # hair behind
    if kd in('zoy','fr2'): pen(k,[(lx-20,hd-58),(lx-62,hd-30),(lx-70,hd+34),(lx-60,hd+92),(lx-26,hd+104),(lx+26,hd+104),(lx+60,hd+92),(lx+70,hd+34),(lx+62,hd-30),(lx+20,hd-58),(lx-20,hd-58)],1,s=400,fill='#3A2430' if kd=='zoy' else '#5A3A22',**kw)
    if kid: [pen(k,[(sg*44,hd-18),(sg*88,hd-36),(sg*104,hd+8),(sg*90,hd+50),(sg*62,hd+20),(sg*44,hd-18)],1,s=402+sg,fill='#1C1420',**kw) for sg in (-1,1)]
    for i,(sg,ft) in enumerate(zip((-1,1),feet)):
        hx=sg*16; l=(leg*.5+4) if pose in('st','walk') else 112 if pose=='sit' else 104
        kn,ft2=ik((hx,hy),ft,l,l,(-face if pose!='sit' else -face)); pen(k,[(hx,hy),kn,ft2],1,s=405+i,sm=0,j=1.2,w=w+(5 if not skirt else 0),col=mix(f,LN,.55) if not skirt else LN,a=a); 
        if slip and i==0: k.ell(ft2[0]+face*14,ft2[1]-2,34,12,GO,a)
        else: pen(k,[ft2,(ft2[0]+face*26,ft2[1]+1)],1,s=408+i,**kw)
    if skirt:
        hw=(62 if pose!='sit' else 70); B=hy+(56 if kid else 74) if pose in('st','walk') else hy+30
        pen(k,[(lx-28,sh),(-40,(sh+hy)/2+8),(-hw,B),(hw,B),(40,(sh+hy)/2+8),(lx+28,sh),(lx-28,sh)],1,s=410,sm=0,fill=f,**kw)
        if kd=='mom': pen(k,[(-hw+8,B-22),(hw-8,B-22)],1,s=411,w=4,a=a*.6)
    else: pen(k,[(lx-34,sh),(-34,hy+14),(34,hy+14),(lx+34,sh),(lx-34,sh)],1,s=410,sm=0,fill=f,**kw)
    if kd=='doc': pen(k,[(lx,sh+6),(0,hy+10)],1,s=412,col='#8A97AE',w=4,a=a)
    # arms
    L1=70 if kid else 84; ac=[la,ra]
    for i,(sg,h_) in enumerate(zip((-1,1),ac)):
        S0=(lx+sg*28,sh+10); hb_=hb[i]
        if cast and i==1:
            el=(S0[0]+14,S0[1]+84); hn=(S0[0]-54,S0[1]+66); pen(k,[(lx-20,sh-2),hn],1,s=420,w=5,col='#CFE3FF',a=a); pen(k,[(lx+24,sh-2),el],1,s=421,w=5,col='#CFE3FF',a=a); k.line([S0,el],LN,w,a); k.line([el,hn],'#CFE3FF',30,a); k.line([el,hn],LN,22,a); [k.line([(el[0]+(hn[0]-el[0])*q,el[1]+(hn[1]-el[1])*q-11),(el[0]+(hn[0]-el[0])*q,el[1]+(hn[1]-el[1])*q+11)],'#9DB4D0',3,a) for q in (.25,.5,.75)]; continue
        e,hn=ik(S0,(S0[0]+h_[0],S0[1]+h_[1]),L1,L1,hb_*1.); pen(k,[S0,e,hn],1,s=422+i,sm=0,j=1.2,**kw); (k.circ(hn[0],hn[1],14,LN,a),k.circ(hn[0],hn[1],9,SK,a))
    # head
    k.c.save(); k.c.translate(lx,hd+hr); k.c.rotate(tilt); k.c.translate(0,-hr); H=0
    k.circ(0,0,hr,SK,a); ring_(k,0,0,hr,s=430,**kw)
    if kd in('zoy','fr2','kid'): pen(k,[(-hr+2,-14),(-26,-30),(4,-hr+4),(30,-28),(hr-2,-14)],1,s=431,**kw); (k.circ(-hr,14,6,GO,a),k.circ(hr,14,6,GO,a)) if kd=='zoy' else 0
    elif kd=='mom': pen(k,[(0,-hr-18),(-56,-40),(-68,16),(-56,66),(-78,112),(0,124),(78,112),(56,66),(68,16),(56,-40),(0,-hr-18)],1,s=432,fill=mix(f,'#000000',.25),**kw); ring_(k,0,6,46,50,s=433,**kw); k.ell(0,6,44,48,SK,a)
    elif kd in('saf','fr','bro','dad','doc','bil'): c={'bil':'#3B2A22','fr':'#5A4030','bro':'#2A2A33','doc':'#5A4030'}.get(kd,'#2B2430') if kd!='dad' else '#C9CED8'; pen(k,[(-hr+1,-8),(-hr-2,-36),(-30,-66),(10,-70),(46,-50),(hr,-10),(30,-30),(0,-26),(-30,-32),(-hr+1,-8)],1,s=434,fill=c,**kw)
    if kd=='dad': pen(k,[(-34,30),(-20,62),(0,70),(20,62),(34,30)],1,s=435,fill='#C9CED8',**kw)
    if kd=='bil': pen(k,[(-46,14),(-40,42),(-20,60),(0,64),(20,60),(40,42),(46,14),(30,24),(14,18),(0,16),(-14,18),(-30,24),(-46,14)],1,s=438,fill='#3B2A22',w=5,a=a)
    if kd=='saf': pen(k,[(-30,34),(-16,50),(0,53),(16,50),(30,34)],1,s=435,w=5,a=a)
    o=face*10+look; bl=(h6.TT[0]+x*.01)%3.3<.13
    for sg in (-1,1):
        if mood==2 or bl: pen(k,[(o+sg*18-8,6),(o+sg*18,12 if mood!=2 else -2),(o+sg*18+8,6)],1,s=436,w=5,j=.4,a=a)
        elif mood==3: k.circ(o+sg*18,5,7,LN,a); k.line([(o+sg*32,-22),(o+sg*6,-6)],LN,7,a)
        elif mood==-3: pen(k,[(o+sg*18-8,4),(o+sg*18,11),(o+sg*18+8,4)],1,s=436,w=5,j=.4,a=a)
        else: k.circ(o+sg*18,5,6,LN,a)
        if mood==-2: k.line([(o+sg*28,-14),(o+sg*8,-6)],LN,5,a)
        if mood in(-1,-3): k.line([(o+sg*28,-10),(o+sg*10,-17)],LN,4,a*.9)
    c_={0:0,1:8,2:13,-1:-8,-2:-9,-3:-8,3:0}[mood]; (k.ell(o,34,15,13+5*abs(math.sin(h6.TT[0]*13)),'#7A1F1F',a),k.c.new_path(),k.c.arc(o,34,15,0,7),k.st(LN,4,a)) if mood==3 else pen(k,[(o-13,28),(o,28+c_),(o+13,28)],1,s=437,w=5,j=.4,a=a)
    if mood==-3: [k.circ(o+sg*20,18+((h6.TT[0]*34+sg*17)%34),4.5,'#9FD0FF',a*(1-((h6.TT[0]*34+sg*17)%34)/34)) for sg in (-1,1)]
    k.c.restore(); k.end()
# ---------- things ----------
def lantai(k,y=1200,a=.9): pen(k,[(-1300+i*260,y+4*math.sin(i*2.1)) for i in range(15)],1,w=6,a=a,s=50)
def tingkap(k,x,y,z=1.,moon=1,u=1):
    k.lay(x,y,z); pen(k,[(-110,-130),(110,-130),(110,130),(-110,130),(-110,-130)],u,s=440,sm=0,fill='#0C1530'); pen(k,[(0,-130),(0,130)],u,w=5,s=441); pen(k,[(-110,0),(110,0)],u,w=5,s=442)
    if moon: k.circ(52,-62,30,'#FFF1C4'); k.circ(64,-70,27,'#0C1530'); [k.circ(px,py,3,LN,.6+.4*math.sin(h6.TT[0]*2+px)) for px,py in ((-70,-90),(-34,-40),(-80,60),(30,50),(74,92))]
    k.end()
def dapur(k,u=1,night=1):
    lantai(k); tingkap(k,250,620,1.05,night,u); pen(k,[(620,1200),(620,960),(1120,960),(1120,1200)],u,s=445,sm=0,a=.55); pen(k,[(600,960),(1140,960)],u,s=446,a=.7); pen(k,[(790,960),(790,1200)],u,s=447,w=4,a=.45); pen(k,[(960,960),(960,1200)],u,s=448,w=4,a=.45); [k.circ(px,1070,6,LN,.5) for px in (765,935,1095)]
    pen(k,[(860,950),(850,890),(930,890),(920,950)],u,s=449,w=5,a=.6); pen(k,[(930,905),(960,915),(925,935)],u,s=450,w=5,a=.6)
def telefon(k,x,y,z,on=1,rot=0,fn=None):
    if z<=0: return
    k.lay(x,y,z,rot); shade_=0; k.rr(-150,-270,300,540,44,'#10131C'); k.rr(-150,-270,300,540,44); k.st(LN,7); k.rr(-130,-244,260,488,28,'#F3F6FC' if on else '#0B0E16'); k.rr(-34,-258,68,8,4,LN,.5); (fn(k) if fn and on else 0); k.end()
def kbub(k,x,y,t_,s,sz=54,tail=-1,col='#FFFFFF',fg=None,mw=430,rot=0):
    """spoken bubble, filled"""
    if s<=0: return
    L=k.wrap(t_,sz,mw,'D7'); w=max(tw_(l,'D7',sz) for l in L)+76; h=len(L)*sz*1.2+48; k.lay(x,y,s,rot); fg=fg or (LN if col in('#FFFFFF','#E3E8F0',GO) else '#FFFFFF'); Q=[(tail*w*.10-26,h/2-4),(tail*w*.36,h/2+52),(tail*w*.10+26,h/2-4)]; k.rr(-w/2,-h/2,w,h,min(38,h/2)); k.st(LN,14); k.line(Q,LN,14); k.poly(Q,col); k.rr(-w/2,-h/2,w,h,min(38,h/2),col); [txt(k,0,(i-(len(L)-1)/2)*sz*1.2,l,sz,fg,'D7') for i,l in enumerate(L)]; k.end()
def pintu(k,x,y,z,op=0.,light=GO,u=1,g=None):
    """door, op 0 closed .. 1 open, warm light behind"""
    k.lay(x,y,z); 
    if op>0: k.rr(-130,-470,260,470,6,mix('#1A1406',light,.55+.4*op)); 
    if g is not None and op>0: NY.append((x,y-230*z,(300+200*op)*z,light,.55*op))
    ww=260*(1-op*.86); pen(k,[(-130,-470),(-130+ww,-470+ (30*op)),(-130+ww,-(-0)+(-30*op)*-1),(-130,0),(-130,-470)],u,s=455,sm=0,fill='#B77B50'); (k.circ(-130+ww-30,-230,10,GO) if op<.7 else 0); (pen(k,[(-96,-420),(-164+ww,-420),(-164+ww,-270),(-96,-270),(-96,-420)],u,s=456,sm=0,w=4,a=.5),pen(k,[(-96,-200),(-164+ww,-200),(-164+ww,-50),(-96,-50),(-96,-200)],u,s=457,sm=0,w=4,a=.5)) if op<.3 else 0
    pen(k,[(-146,0),(-146,-486),(146,-486),(146,0)],u,s=458,sm=0,w=9); k.end()
def kotakb(k,x,y,z,rot=0,lab=''): k.lay(x,y,z,rot); pen(k,[(-90,0),(-90,-120),(90,-120),(90,0),(-90,0)],1,s=460,sm=0,fill='#7A5230'); pen(k,[(-90,-120),(-70,-146),(110,-146),(90,-120)],1,s=461,sm=0,w=5); k.rr(-16,-120,32,44,3,'#E6C58F',.9); (txt(k,0,-38,lab,34,LN,'D7') if lab else 0); k.end()
def jamd(k,x,y,r,hh,mm,s=1.,col=LN):
    if s<=0: return
    k.lay(x,y,s); k.circ(0,0,r,'#FFFFFF'); ring_(k,0,0,r,s=465,w=8,col=col); [k.line([(r*.80*math.cos(i*.5236),r*.80*math.sin(i*.5236)),(r*.90*math.cos(i*.5236),r*.90*math.sin(i*.5236))],col,5,.8) for i in range(12)]; a=-1.571+6.283*mm/60; b=-1.571+6.283*((hh%12)+mm/60)/12; k.line([(0,0),(r*.46*math.cos(b),r*.46*math.sin(b))],col,11); k.line([(0,0),(r*.70*math.cos(a),r*.70*math.sin(a))],RED,7); k.circ(0,0,9,RED); k.end()
def buku(k,x,y,z,op=0.,rot=0,fn=None,s=1.):
    """notebook; closed cover or an open page with fn drawn on it (page box -330..330, -230..230)"""
    if s<=0: return
    k.lay(x,y,z*s,rot)
    if op<.5: k.rr(-150,-200,300,400,18,'#7A2F2A'); k.rr(-150,-200,300,400,18); k.st(LN,7); k.rr(-150,-200,44,400,14,'#5A1F1C'); k.rr(-60,-110,160,84,10,'#F2E6C8'); txt(k,20,-66,'61' if 0 else 'NOTES',34,'#5A1F1C','D8'); [k.circ(-128,-160+i*64,7,'#F2E6C8') for i in range(6)]
    else: k.rr(-352,-246,704,500,18,'#5A1F1C'); k.rr(-336,-236,672,472,10,'#F7EED8'); k.rr(-3,-236,6,472,2,'#CDBE9A'); [k.line([(-306,-150+i*62),(-30,-150+i*62)],'#D9CBA8',3) or k.line([(30,-150+i*62),(306,-150+i*62)],'#D9CBA8',3) for i in range(6)]; (fn(k) if fn else 0)
    k.end()
def bayi(k,x,y,z): k.lay(x,y,z); pen(k,[(-70,0),(-40,-46),(30,-50),(78,-14),(60,30),(-30,38),(-70,0)],1,s=470,fill='#C9B6F2',w=6); k.circ(52,-22,28,INK[0]); ring_(k,52,-22,28,s=471,w=6); pen(k,[(42,-20),(48,-16),(54,-20)],1,s=472,w=4,j=.3); pen(k,[(62,-20),(67,-16),(72,-20)],1,s=473,w=4,j=.3); k.end()
def cawan(k,x,y,z,steam=1): k.lay(x,y,z); pen(k,[(-40,-50),(-32,20),(32,20),(40,-50),(-40,-50)],1,s=475,sm=0,fill='#7A5230',w=6); pen(k,[(40,-36),(66,-26),(34,2)],1,s=476,w=6); [pen(k,[(q,-64),(q+8*math.sin(h6.TT[0]*3+q),-88),(q,-112)],1,s=477,w=4,a=.6) for q in (-14,14)] if steam else 0; k.end()
def hatid(k,x,y,z,u=1,col='#FF6B7E',fill='#C2364A',a=1): 
    if z<=0: return
    k.lay(x,y,z); P=[(p[0],p[1]) for p in crv(h6.heart(1))]+[(p[0],p[1]) for p in crv(h6.heart(-1))][::-1]; (k.poly(P,fill,a) if fill and u>=1 else 0); [pen(k,h6.heart(sg),u,w=min(12,6/max(z,.3)),s=480+sg,col=col,a=a) for sg in (-1,1)]; k.end()
def panah(k,a,b,u=1,col=GO,w=8,bend=0,al=1.):
    if u<=0: return
    m=((a[0]+b[0])/2,(a[1]+b[1])/2+bend); q=crv([a,m,b]); n=max(2,int(len(q)*u)); q=q[:n]; k.line(q,col,w,al); x,y=q[-1]; an=math.atan2(q[-1][1]-q[-2][1],q[-1][0]-q[-2][0]) if n>1 else 0; [k.line([(x,y),(x-26*math.cos(an+d),y-26*math.sin(an+d))],col,w,al) for d in (-.5,.5)]
def silangb(k,x,y,z,u,col='#FF5A5A',w=16): pen(k,[(x-z,y-z),(x+z,y+z)],cl(u*2),w=w,col=col,s=485); pen(k,[(x+z,y-z),(x-z,y+z)],cl(u*2-1),w=w,col=col,s=486)
def duitk(k,x,y,z,rot=0): k.lay(x,y,z,rot); k.rr(-70,-38,140,76,10,'#2E9E63'); k.rr(-70,-38,140,76,10); k.st(LN,5); k.circ(0,0,20,LN,.35); txt(k,0,2,'$',36,LN,'D9'); k.end()
def turus(k,x,y,n,z=1.,col=GO,a=1):
    """tally marks, groups of five"""
    for i in range(int(n)):
        g_,r=divmod(i,5); gx=x+g_*118*z
        if r<4: pen(k,[(gx+r*22*z,y-40*z),(gx+r*22*z+3,y+40*z)],1,w=7*z,col=col,s=490+i,a=a)
        else: pen(k,[(gx-14*z,y+26*z),(gx+80*z,y-26*z)],1,w=7*z,col=col,s=490+i,a=a)
NY=[]
def basuh(k,x,y,r,col,a=.5,sd=1):
    """watercolour wash: soft irregular layers with a slightly darker rim, always the same shape for one seed"""
    if a<=.01 or r<=1: return
    R=random.Random(int(sd))
    for q in range(4):
        n=13; f=1-.13*q; P=[(x+r*f*(1+.16*(R.random()-.5))*math.cos(i*6.283/n),y+r*f*.86*(1+.16*(R.random()-.5))*math.sin(i*6.283/n)) for i in range(n)]; P=crv(P+P[:2],7); k.poly(P,col,a*.16); (k.line(P,col,5,a*.16) if q==0 else 0)
def nyala(k,g,x,y,r,col=GO,a=.5): NY.append((x,y,r,col,max(0,a)))
# ---------- timeline ----------
def garis(refs,name,lead=.12,gap=.34,brk=None,vo=None,PP=None,pre='p6',ex=None):
    """refs = list of (part letter, line). builds the voice track and returns lines with word times"""
    import tl
    if PP is None: from scripts_p6 import P as PP
    ex=ex or {('f',9):.9,('f',8):.5,('a',4):.5,('c',5):.5}
    out=[np.zeros(int(lead*SRA))]; t=lead; R=[]
    for i,(p,j) in enumerate(refs):
        if brk and i and j==0: out.append(np.zeros(int(brk*SRA))); t+=brk
        a,_=tl.trim(tl.rd(f'{pre}{p}_{j}')); tx=PP['abcdefgh'.index(p)][j]; w,s,miss,r=tl.align(a,tx); R.append(dict(p=p,j=j,t0=round(t-.06,3),e=round(t+len(a)/SRA,3),W=[(x,round(b+t,3),round(c+t,3)) for x,b,c in w],miss=miss,r=r,tx=tx)); gp=gap+ex.get((p,j),0); out+=[a,np.zeros(int(gp*SRA))]; t+=len(a)/SRA+gp
    A=np.concatenate(out); wf.write(f'../my/V_{name}.wav',SRA,(np.clip(A,-1,1)*32767).astype(np.int16)); json.dump(R,open(f'../my/tl_{name}.json','w')); print(name,round(len(A)/SRA,1),'s',[ (r['p'],r['j'],r['miss']) for r in R if r['miss']],'rate',min(r['r'][0] for r in R).__round__(),max(r['r'][1] for r in R).__round__()); return R
MAP={}; EN={}
class Ln:
    def __init__(s,d): s.__dict__.update(d); s.id=(d['p'],d['j'])
    def w(s,x,n=0):
        if MAP:
            m=MAP.get(s.id,{}); E=[re.sub(r"[^\w']",'',w).lower() for w in EN[s.id].split()]
            if x in m: v=m[x]; x,n=(v,n) if isinstance(v,str) else v
            else:
                I=[i for i,w in enumerate(E) if w.startswith(x)]; assert I,(s.id,x); return s.W[min(len(s.W)-1,int((I[min(n,len(I)-1)]+.5)/len(E)*len(s.W)))][1]
        L=[b for w,b,c in s.W if re.sub(r"[^\w']",'',w).lower().startswith(x)]; assert L,(s.id,x); return L[min(n,len(L)-1)]
class Tl:
    def __init__(s,name,tail=3.0,cover=1):
        s.v=name; s.L=[Ln(d) for d in json.load(open(f'../my/tl_{name}.json'))]; s.end=s.L[-1].e+.45; s.tot=s.end+tail; s.G=[]; M,N=(6,34) if LB else (4,19)
        for l in s.L:
            g=[]
            for w in l.W:
                g.append(w); n=sum(len(z[0])+1 for z in g)
                if len(g)>=M or n>=N or w[0][-1] in '.?!' or (w[0][-1]==',' and len(g)>=3): s.G.append(g); g=[]
            if g: s.G.append(g)
        for i in range(len(s.G)-1,0,-1):
            if len(s.G[i])==1 and s.G[i-1][-1][0][-1] not in '.?!,' and sum(len(z[0]) for z in s.G[i-1])+len(s.G[i][0][0])<N+6: s.G[i-1]+=s.G.pop(i)
        s.T=[l.t0 for l in s.L]
    def at(s,t): return s.L[max(0,bisect.bisect_right(s.T,t)-1)]
    def cap(s,t):
        i=bisect.bisect_right([g[0][1]-.05 for g in s.G],t)-1
        if i<0: return None,0
        g=s.G[i]; u=min(g[-1][2]+.5,s.G[i+1][0][1]-.04 if i+1<len(s.G) else s.end)
        return (g,u) if t<u else (None,0)
import bisect,math
