# English versions (26 Dec): new styles, longer stories. Texts of shared drawings are swapped by TR.
import hari,hari3,hari2,gaya2,re
from hari3 import *
TR={'sedang menaip':'typing a message','ROTI':'BREAD','BISKUT':'COOKIE','SABUN':'SOAP','LANGGAN / IKUT':'FOLLOW','TERIMA KASIH':'THANK YOU','Kisah baru setiap hari':'A new story every day'}
_t,_k=txt,ktx
def txt(k,x,y,t,*a,**b): return _t(k,x,y,TR.get(t,t),*a,**b)
def ktx(k,x,y,t,*a,**b): return _k(k,x,y,TR.get(t,t),*a,**b)
for m in(hari,hari3,hari2,gaya2): m.txt,m.ktx=txt,ktx
def X_(D,w,n=0): L=[a['s'] for a in D.W if re.sub(r'\W','',a['w'])==w]; assert L,(D.v,w); return L[min(n,len(L)-1)]
def stamp(k,x,y,t_,u,sz=110,col='#FF2B4A',rot=-.08,fg=WH):
    z=spr(u,0,.42)
    if z>0: w=tw_(t_,'D9',sz)+90; h=sz*1.5; k.lay(x,y,z,rot); shade(k,-w/2,-h/2,w,h,h*.28,30,.35); k.rr(-w/2,-h/2,w,h,h*.28,col); txt(k,0,sz*.03,t_,sz,fg,'D9'); k.end()
def ring(k,x,y,r,p,col,w=22): k.c.new_path(); k.c.arc(x,y,r,0,7); k.st(WH,w*.7,.14); k.c.new_path(); k.c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*max(.001,p)); k.st(col,w)
def card(k,y,u,ic,t1,t2,col,h=204,x=80,w=920,sz=60):
    s=spr(u,0,.5); v=cl(u/.2)
    if s>0: k.lay(W/2,y+h/2,.8+.2*s); k.c.translate(-W/2,-y-h/2); shade(k,x,y,w,h,52,30,.35*v); k.rr(x,y,w,h,52,mix('#141A33',col,.16),.96*v); k.rr(x,y,w,h,52); k.st(col,4,.8*v); k.rr(x+38,y+h/2-60,120,120,36,col,v); icon(k,ic,x+98,y+h/2,82,WH if col!='#FFD60A' else '#0B0B14',11); txt(k,x+196,y+h/2-(28 if t2 else 0),t1,sz,WH,'D7','lm',v); txt(k,x+196,y+h/2+42,t2,42,'#AEB6D4','D5','lm',v) if t2 else 0; k.end()
def panah(k,x0,y0,x1,y1,u,col,w=18):
    v=e3(u,0,.5)
    if v>0: x,y=x0+(x1-x0)*v,y0+(y1-y0)*v; k.line([(x0,y0),(x,y)],col,w); a=math.atan2(y1-y0,x1-x0); k.lay(x,y,1,a); k.poly([(34,0),(-20,-34),(-20,34)],col); k.end()
# ---------- chat: the wrong transfer ----------
def en21(k,g,t,D):
    P=[0,X_(D,'Two'),X_(D,'You',1),D.w('Here'),X_(D,'But'),X_(D,'So'),D.w('scammer')-.15]; b=max(i for i,x in enumerate(P) if t>=x-.05 or i==0); u=t-P[b]+.05; bad=(io(t,D.w('Stop'),.2)*(1-io(t,P[3]-.1,.3)) if b<4 else 0)+(io(t,P[4],.4)*(1-io(t,P[5]-.1,.4)) if b>=4 else 0); h_bg(k,g,t,.9*min(1,bad)); emit(k,g)
    if b==0:
        x=D.w('landed')-.2; s=spr(t,.02,.55); v=500*io(t,x-.4,.6); k.lay(W/2,700,s); shade(k,-440,-210,880,420,64,40,.4); k.rr(-440,-210,880,420,64,'#1B2240'); k.rr(-440,-210,880,420,64); k.st('#2ED573',4,.7); k.circ(-340,-110,56,'#2ED573'); icon(k,'betul',-340,-110,76,'#0B0B14',13); txt(k,-262,-134,'Your bank',54,WH,'D7','lm'); txt(k,-262,-80,'just now',38,'#AEB6D4','D5','lm'); txt(k,0,72,f'+ ${v:,.2f}',140,'#9CFFC0','D9'); k.end(); q=D.w('ask')-.4; pilo(k,W/2,1030,'From: someone you do not know',spr(t,q,.45),'#FF7FA2',1,50) if t>q else 0
    elif b==1:
        w_=D.w('writes'); a=D.w('Sorry'); c=D.w('Please'); h_head(k,t,'zul','Unknown number','online',u,typing=w_-.1<t<a or a+1.2<t<c,mood='calm'); h_msg(k,g,0,520,'zul','Sorry, I sent it by mistake',t-a+.1,-1,82,.5,'sad',mw=640,fc=(1,0)); h_msg(k,g,0,880,'zul','Please send it back',t-c+.1,-1,82,.4,'sad',mw=640,fc=(1,0)); h_dots(k,t,540,t-w_+.1,-1,'zul','calm') if w_-.1<t<a-.1 else 0
    elif b==2:
        x=D.w('button')-.2; st_=D.w('Stop'); m=e3(t,D.w('finger')-.1,1.2); pr=0
        k.lay(W/2,720,spr(u,0,.5)); shade(k,-420,-200,840,400,64,40,.4); k.rr(-420,-200,840,400,64,'#1B2240'); txt(k,0,-104,'Send to: Unknown',52,'#AEB6D4','D6'); k.rr(-350,-10,700,150,75,mix('#22B8A6','#5A5F78',io(t,st_,.15))); txt(k,0,66,'Send $500',82,WH,'D8'); k.end()
        if t<st_+.1: curs(k,W/2+90+(1-m)*420,800+(1-m)*520,2.0,col=WH)
        if t>st_-.05: q=t-st_+.05; g.glow(W/2,740,600,'#FF2B4A',.7*math.exp(-q*2)+.2); emit(k,g,grain=0); z=spr(q,0,.4); k.lay(W/2,740,z*(1+.02*math.sin(t*20))); P8=[(330*math.cos(math.pi/8+i*math.pi/4),330*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]; k.poly(P8,WH); k.poly([(a*.93,b_*.93) for a,b_ in P8],'#FF2B4A'); txt(k,0,8,'STOP',210,WH,'D9'); k.end()
    elif b==3:
        s1=D.w('first'); s2=D.w('stolen')-.1; ow=D.w('owner')-.2; tk_=D.w('take')-.1
        for y,at,tl,sb,col in((470,P[3],'Stolen account','the money starts here','#FF3355'),(1010,s1-.1,'Your account','+ $500 arrives','#2ED573')):
            z=spr(t,at,.5)
            if z>0: k.lay(W/2,y,z); k.rr(-400,-110,800,220,56,'#1B2240'); k.rr(-400,-110,800,220,56); k.st(col,5); lab=tl if y>600 or t>s2 else 'Someone'; txt(k,0,-28,lab,78,WH if y>600 or t<s2 else '#FF8FA6','D8'); txt(k,0,48,('- $500 taken back' if t>tk_+.3 else sb) if y>600 else (sb if t>s2 else 'sends you money'),46,'#FF8FA6' if y>600 and t>tk_+.3 else '#AEB6D4','D5'); k.end()
        if t<tk_: panah(k,W/2-60,605,W/2-60,845,t-s1-.1,'#2ED573')
        else: panah(k,W/2-60,880,W/2-60,630,t-tk_,'#FF3355')
        if t>ow: pilo(k,W/2+190,740,'reported!' if t<tk_ else 'bank takes it',spr(t,ow,.4),'#FFD60A',1,50)
    elif b==4:
        x=D.w('gone')-.15; f=io(t,x,.5); k.lay(W/2,650-260*f,spr(u,0,.5)*(1-.6*f),-.3*f); k.rr(-400,-190,800,380,60,'#1B2240',1-f*.9); k.rr(-400,-190,800,380,60); k.st('#FF7FA2',5,1-f); txt(k,0,-84,'From YOUR pocket',60,'#FFC2D4','D7',a=1-f); txt(k,0,60,'$500',200,WH,'D9',a=1-f); k.end(); headl(k,['YOUR MONEY','IS GONE'],760,'chat',190,(1,),t-x) if t>x else 0
    elif b==5:
        headl(k,['DO THIS'],370,'chat',140,(0,),u); card(k,500,t-D.w('spend')+.3,'silang','Do not spend it','it is not yours','#FF3355'); card(k,740,t-D.w('return')+.3,'silang','Do not return it','not by yourself','#FF3355'); card(k,980,t-D.w('Call')+.1,'tel','Call your bank','let them fix it','#2ED573')
    else:
        g1=D.w('greed')-.3; k1=D.w('kindness')-.3; hu=D.w('hurry')-.3
        if t<k1: txt(k,W/2,720,'GREED',230,'#8A92B4','D9',a=cl(u/.2)); (k.line([(200,720),(200+680*e3(t,g1+.25,.35),720)],'#FF3355',24) if t>g1+.25 else 0)
        elif t<hu: z=spr(t,k1,.5); k.lay(W/2,650,z*(1+.05*math.sin(t*7))); g.glow(W/2,650,380,'#FF5C8A',.6); icon(k,'hati',0,0,430,'#FF5C8A'); k.end(); headl(k,['YOUR KINDNESS'],1010,'chat',120,(0,),t-k1)
        else: v=(t-hu); k.lay(W/2,690,spr(v,0,.45)); k.circ(0,0,250,'#1B2240'); ring(k,0,0,250,1-cl(v/1.6),'#FF3355',26); k.line([(0,0),(170*math.sin(v*7),-170*math.cos(v*7))],WH,16); k.circ(0,0,20,WH); k.end(); headl(k,['"HURRY!"'],1080,'chat',150,(0,),v)
def cve21(k,g): h_bg(k,g,1,.5); emit(k,g); headl(k,['$500 LANDED?','DO NOT SEND','IT BACK!'],520,'chat',176,(2,)); h_msg(k,g,0,860,'zul','Sorry, I sent it by mistake',9,-1,92,0,'sad',mw=700,fc=(1,0)); stamp(k,700,1290,'SCAM',9,190)
# ---------- card: only eggs ----------
def en22(k,g,t,D):
    P=[0,D.w('saw')-.2,D.w('counter')-.35,D.w('home')-.3,D.w('built')-.7,D.w('write')-.3]; b=max(i for i,x in enumerate(P) if t>=x or i==0); u=t-P[b]; red=(io(t,D.w('Where')-.2,.4)*(1-io(t,P[4],.4))) if b>=3 else 0; c_bg(k,g,t,col=mix('#7BE03C','#E0402F',red)); emit(k,g)
    if b==0:
        x=D.w('Only')-.1; y=D.w('Ten')-.1; telur(k,W/2,745+12*math.sin(t*2.5),2.3*spr(t,.12,.6),.07*math.sin(t*2)); headl(k,['ONLY EGGS'],1110,'kad',150,(0,),t-x) if t>x else headl(k,['SHOPPING LIST:'],400,'kad',110,(),t); pilo(k,W/2,1270,'"10 minutes!"',spr(t,y,.45),LI,1,64) if t>y else 0
    elif b==1:
        R=[('kotak','Bread','I saw it','$9',D.w('bread')-.2,9),('kotak','Cookies','I saw them','$13',D.w('cookies')-.2,13),('kotak','Soap x 2','I did not need it','$32',D.w('two',1)-.2,32)]; tot=sum(r[5]*io(t,r[4]+.3,.4) for r in R); txt(k,W/2,400,f'${tot:,.0f}',230,'#D8FFB8','D8',c2='#4FA52B')
        for i,(ic,n,sb,p,a_,v_) in enumerate(R):
            s=spr(t,a_-.05,.6)
            if s>0: c_beam(k,g,t-a_-.1,-40,650+i*220,W+40,640+i*220,.5); warp(k,c_row(ic,n,sb,p,1 if t>a_+.5 else 0,t*1.5,red=.0 if i<2 else 1.),W/2+(1-s)*700,640+i*222,.99,-.26,.13-.03*i,-.03,a=cl((t-a_+.05)/.12),mb=-60*(1-cl((t-a_)/.25)))
        emit(k,g,grain=0); z=D.w('sign')-.2; q=D.w('two',1)-.1
        if t>z: stamp(k,W/2 if t<q else 870,980 if t<q else 318,'BUY 2, SAVE!' if t<q else 'SAVE!',t-z,118 if t<q else 64,'#FF2B4A',-.07)
    elif b==2:
        x=D.w('seventy')-.1; c_num(k,g,u,78*io(t,x-.3,.9),600,400,pre='$',sub='at the counter',z0=1+.03*math.sin(t*2)); y=D.w('proud')-.2; z=D.w('saved')-.3
        if t>y: s=spr(t,y,.5); face(k,'zul',W/2,1045,122,'happy',t-y,'#9FD8E8'); (pilo(k,W/2,1250,'"I saved so much!"',spr(t,z,.45),LI,1,66) if t>z else 0)
    elif b==3:
        x=D.w('Where')-.15; bagp(k,W/2,650,2.5*spr(u,0,.5),'#39B8F0',.03*math.sin(t*2),7) if t<x else 0
        if t<x: face(k,'hana',W/2,1080,150,'calm' if t<D.w('smiled') else 'happy',u-.2,'#FFC2D4',(0,-1))
        else:
            q=t-x; headl(k,['WHERE ARE','THE EGGS?'],520,'kad',190,(1,),q); warp(k,c_row('silang','Eggs','the only thing I needed','0',0,t*1.5,red=1.),W/2,860,1.0,-.24,.12*math.sin(t),-.02,a=cl(q/.2)); face(k,'zul',W/2,1140,140,'sad',q-.4,'#9FD8E8',(0,1))
    elif b==4:
        x=D.w('forget')-.2; f=io(t,x,.7); telur(k,W/2,760,1.9*(1-.55*f),0,1); k.rr(0,0,W,H,1,'#070B08',.55*f)
        for i in range(9): a=t*.9+i*.698; rr=300+26*math.sin(t*1.3+i); z=(.55+.45*f)*spr(u,.05*i,.5); (roti,biskut,sabun)[i%3](k,W/2+rr*math.cos(a),760+rr*.95*math.sin(a),.72*z,.2*math.sin(t*2+i))
        headl(k,['YOU FORGET','WHY YOU CAME'],1245,'kad',110,(1,),t-x) if t>x else headl(k,['SHOPS ARE BUILT'],400,'kad',120,(0,),u)
    else:
        n=X_(D,'If'); q=D.w('shop',2)-.2; k.lay(W/2,720,spr(u,0,.5),-.03); soft(k,-330,-280,660,560,34,'#FFF8D8','#FFEBA0'); [k.circ(-250+i*100,-280,16,'#C9CEDD') for i in range(6)]; txt(k,0,-180,'MY LIST',84,IK,'D9')
        if t<n-.05: a=cl((t-D.w('list')+.1)/.15); k.rr(-240,-60,92,92,22); k.st('#2BB673',9,a); icon(k,'betul',-194,-14,86*spr(t,D.w('leave')-.1,.4)+.01,'#2BB673',16); txt(k,-110,-14,'EGGS',130,IK,'D9','lm',a)
        else: txt(k,0,-14,'(empty)',84,'#A9A27A','D6',a=1-io(t,q,.2)); [txt(k,0,-60+i*84,w_,72,'#E8361A','D9',a=cl((t-q-i*.16)/.12)) for i,w_ in enumerate(('BREAD','COOKIES','SOAP x 2','???'))] if t>q else 0
        k.end(); headl(k,['NO LIST?'],1160,'kad',140,(0,),t-n) if n-.05<t<q else (headl(k,['THE SHOP','WRITES IT'],1190,'kad',130,(1,),t-q) if t>q else 0)
def cve22(k,g): c_bg(k,g,1,col='#E0402F'); emit(k,g); headl(k,['WENT FOR EGGS.','SPENT $78.','NO EGGS.'],520,'kad',170,(1,)); telur(k,W/2,1080,2.3,.1); icon(k,'silang',W/2,1080,560,'#FF2B4A',10); warp(k,c_row('kotak','Soap x 2','I did not need it','$32',0,2,red=1.),W/2,1430,1.02,-.24,.12,-.04)
# ---------- white: "anything" ----------
def en23(k,g,t,D):
    P=[0,D.w('Fried')-.1,X_(D,'So')-.05,X_(D,'He')-.05,D.w('Since')-.05,X_(D,'By')-.05,X_(D,'So',1)-.05,D.w('Sometimes')-.05]; b=max(i for i,x in enumerate(P) if t>=x or i==0); u=t-P[b]; C_=['#39B8F0','#FFB52E','#FF7FA2','#B47CFF','#FF7A3C','#8C93B0','#2BB673','#FF5C8A']; w_bg(k,t,C_[b],C_[max(0,b-1)],u)
    if b==0:
        a=D.w('what')-.05; s_=D.w('Sana'); y=D.w('anything')-.1; face(k,'aiman',290,980,180,tk(D,t) if t<s_ else 'happy',t+.2,'#9FD8E8',(1,0)); face(k,'hana',790,980,180,'talk' if t>y and D.amp(t)>.3 else 'calm',t,'#FFC2D4',(-1,0)); wbub(k,420,500,'What do you want to eat?',t-a,92,mw=600); wbub(k,740,760,'Anything',t-y,104,'#FF7FA2','#D8437A',1)
    elif b==1:
        A=[('FRIED CHICKEN',D.w('Fried'),X_(D,'No')),('PIZZA',D.w('Pizza'),X_(D,'No',1)),('NOODLES',D.w('Noodles'),X_(D,'We'))]
        for i,(n,a,x) in enumerate(A):
            s=spr(t,a-.1,.5); y=520+i*250; c1=('#FFB03A','#FF7A4A','#39B8F0')[i]; off=io(t,x,.2)
            if s>0: k.lay(W/2,y,s); soft(k,-420,-100,840,200,60,mix(c1,'#D5D9E6',off),mix(mix(c1,'#7A2A10',.25),'#B4BACD',off)); icon(k,'mangkuk',-320,0,130,WH,10); txt(k,36,4,n,74,WH,'D9'); k.end()
            if t>x-.05: (k.lay(930,y-40,spr(t,x-.05,.4),.12),k.circ(0,0,84,'#FF2B4A'),icon(k,'silang',0,0,150,WH,13),k.end()) if i<2 else stamp(k,W/2,y+8,'YESTERDAY!',t-x-.3,92)
    elif b==2:
        y=D.w('Anything',1)-.1 if D.w('Anything')<P[2] else D.w('Anything')-.1; face(k,'aiman',W/2,560,180,'tired',u,'#9FD8E8',(0,1)); wbub(k,W/2,860,'So, what do you want?',u-.1,84,'#9FB0C9','#7486A6') if t<y else 0
        if t>y: s=spr(t,y,.4)*(1+.03*math.sin(t*12)); k.lay(W/2,1000,s,.02*math.sin(t*9)); soft(k,-450,-150,900,300,90,'#FF7FA2','#D8437A'); txt(k,0,6,'ANYTHING',140,WH,'D9'); k.end()
    elif b==3:
        x=D.w('not')-.15; face(k,'hana',W/2,720,220,'calm',u,'#FFC2D4'); z=spr(t,D.w('difficult')-.2,.45); (k.lay(W/2,1110,z),soft(k,-340,-90,680,180,60,'#FFFFFF','#F1F3FA'),txt(k,0,4,'DIFFICULT',112,IK if t<x else '#A9B0C6','D9'),k.end()) if z>0 else 0
        if t>x: k.line([(230,1110),(230+620*e3(t,x,.3),1110)],'#FF2B4A',26)
    elif b==4:
        x=D.w('hundred')-.9; n=100*io(t,x,1.5); txt(k,W/2,540,f'{n:.0f}',360,IK,'D9'); txt(k,W/2,760,'small decisions',76,'#FF4B1F','D8',a=cl((t-x-.4)/.3))
        for i,(tx,w_) in enumerate((('What will the children wear?','What'),('Which bill comes first?','Which'),('What do I tell my boss?','boss'))):
            a=D.w(w_)-(.6 if w_=='boss' else .1); s=spr(t,a,.45)
            if s>0: k.lay(W/2+(-40,40,-20)[i],920+i*138,s,(-.02,.02,-.01)[i]); w=tw_(tx,'D7',56)+90; soft(k,-w/2,-56,w,112,56,'#FFFFFF','#F1F3FA'); txt(k,0,2,tx,56,IK,'D7'); k.end()
    elif b==5:
        x=D.w('empty')-.7; lv=1-.96*io(t,x-.4,1.0); face(k,'hana',W/2,680,230,'tired',u,'#FFC2D4',(0,1)); k.lay(W/2,1080,spr(u,.1,.5)); soft(k,-260,-80,520,160,44,'#FFFFFF','#E9ECF5'); k.rr(268,-30,24,60,10,'#C9CEDD'); k.rr(-240,-60,480*lv,120,30,mix('#FF2B4A','#2BB673',lv)); k.end(); txt(k,W/2,1230,'0%' if lv<.1 else f'{lv*100:.0f}%',84,'#FF2B4A' if lv<.4 else '#2BB673','D9')
    elif b==6:
        s1=D.w('Soup')-.1; r=D.w('rice')-.1; l=D.w('laughed')-.2; y=D.w('soup',1)-.1
        if t<s1: face(k,'aiman',W/2,700,210,'happy',u,'#9FD8E8'); stamp(k,W/2,1060,'NEW QUESTION',t-D.w('changed')+.1,92,'#2BB673',-.03)
        else: headl(k,['JUST 2 CHOICES'],420,'putih',110,(0,),t-s1); w_btn(k,W/2,680,'SOUP',t-s1,130,'#FFB03A' ,'#FF7A3C',WH,y,760); w_btn(k,W/2,980,'RICE',t-r,130,'#FFFFFF','#E9ECF5',IK,9e9,760); (ripple(k,W/2,680,t-y,'#FFFFFF',420),face(k,'hana',W/2,1220,120,'happy',t-l,'#FFC2D4')) if t>l else 0
    else:
        x=D.w('one',2) if len([1 for z in D.W if z['w'].lower().startswith('one')])>2 else D.w('less')-.35
        if t<x: k.lay(W/2,820,spr(u,0,.5)*(1-.25*io(t,D.w('not',1)-.1,.4))); soft(k,-230,-150,460,380,40,'#FF7FA2','#D8437A'); k.rr(-260,-210,520,110,30,'#FF9EC0'); k.rr(-40,-210,80,440,8,'#FFD60A'); [k.ell(s*80,-262,88,48,'#FFD60A') for s in(-1,1)]; k.end(); txt(k,W/2,1170,'not a big gift',72,'#6A7090','D7',a=cl((t-D.w('big')+.2)/.2))
        else: q=t-x; k.lay(W/2,600,spr(q,0,.5)*(1+.05*math.sin(t*7))); icon(k,'hati',0,0,420,'#FF3B5C'); k.end(); headl(k,['ONE LESS','DECISION'],1030,'putih',180,(1,),q)
def cve23(k,g): w_bg(k,1,'#FF7FA2'); headl(k,['WHY SHE SAYS','"ANYTHING"'],490,'putih',180,(1,)); face(k,'aiman',290,1330,190,'tired',9,'#9FD8E8',(1,0)); face(k,'hana',790,1330,190,'calm',9,'#FFC2D4',(-1,0)); wbub(k,W/2,940,'What do you want to eat?',9,100,mw=700)
# ---------- neon: five dollars a day ----------
def en24(k,g,t,D):
    P=[0,X_(D,'But')-.05,X_(D,'And')-.05,X_(D,'I')-.05,X_(D,'The')-.05,X_(D,'So')-.05,X_(D,'If',1)-.05,D.w('Small')-.05]; b=max(i for i,x in enumerate(P) if t>=x or i==0); u=t-P[b]; red=io(t,P[2],.5)*(1-io(t,P[3],.4))+io(t,P[4],.4)*(1-io(t,P[5],.4)); n_bg(k,g,t,mix('#5B22F0','#D0143C',red*.8),mix('#CDB6FF','#FFB0A0',red))
    if b==0: n_num(k,g,t,[('$',.05),('5',.22)],740,430,'a day',D.w('day')-.2); x=D.w('nothing')-.2; pilo(k,W/2,1290,'"it is nothing"',spr(t,x,.45),PU,1,58) if t>x else 0
    elif b==1:
        emit(k,g); headl(k,['$5 A DAY ='],390,'neon',130,(0,),u)
        for i,(p,v,at) in enumerate((('a week',35,D.w('thirty')-.15),('a month',150,D.w('hundred')-.3))):
            s=spr(t,at,.5); y=520+i*380
            if s>0: k.lay(W/2,y+160,s); g.lay(W/2,y+160,s); k.c.translate(-W/2,-y-160); g.c.translate(-W/2,-y-160); glass(k,90,y,900,320,56,'#0D0D17',.95,.3,CY1); comet(k,g,90,y,900,320,56,t-at,(CY1,PU),.36); emit(k,g,grain=0); txt(k,160,y+164,f'${v*io(t,at+.05,.6):,.0f}',190,WH,'D9','lm',c2='#9D7BFF'); txt(k,920,y+176,p,66,'#C9CFEA','D6','rm'); k.end(); g.end()
    elif b==2:
        x=D.w('one',1)-.1; v=150+1675*io(t,x,2.0); random.seed(5)
        for i in range(26): xx=random.random()*W; sp=300+random.random()*420; yy=(i*173+u*sp)%1500; g.circ(xx,yy,16,'#FFD60A',.35); k.circ(xx,yy,15,'#FFD60A',.55); k.circ(xx,yy,9,'#B98A00',.5)
        emit(k,g,grain=0); g.glow(W/2,720,520,'#FF3355',.5); emit(k,g,grain=0); txt(k,W/2,440,'IN ONE YEAR',84,'#FFC2CC','D8'); txt(k,W/2,740,f'${v:,.0f}',255,WH,'D9',c2='#FF5570',lv=0)
    elif b==3:
        emit(k,g); x=D.w('keep')-.2; s=spr(u,0,.55); k.lay(W/2,740,s); g.glow(W/2,740,420,CY1,.55); k.circ(0,0,250,'#0D0D17'); k.c.new_path(); k.c.arc(0,0,250,0,7); k.st(CY1,8,.8); icon(k,'kopi',0,10,330,WH,7); k.end(); emit(k,g,grain=0)
        if t<x: txt(k,W/2,1110,'Coffee is fine',92,WH,'D8',a=cl((u-.4)/.3))
        else: stamp(k,W/2,1130,'KEEP IT',t-x,130,'#2ED573',-.05,'#06210F')
    elif b==4:
        emit(k,g); x=D.w('remember')-.2; headl(k,['WHERE DID IT GO?'],380,'neon',104,(),u)
        for i,(n,v) in enumerate((('Snack','$3.00'),('Drink','$5.00'),('Delivery fee','$4.00'),('Some app','$5.00'))):
            s=spr(u,.05+i*.18,.5); y=490+i*198; f=io(t,x+i*.2,.5)
            if s>0: glass(k,110,y-30*(1-s),860,168,46,'#11111C',.95*(1-.6*f),.2); k.rr(144,y+32-30*(1-s),104,104,30,mix('#FF3355','#33364A',f)); txt(k,196,y+86,'?' if f>.5 else '$',70,WH,'D9'); txt(k,290,y+84,n if f<.5 else '. . .',62,WH,'D7','lm',1-.5*f,lv=int(3*(1-abs(1-2*f)))); txt(k,930,y+84,v,62,'#FF8FA6','D7','rm',1-.3*f)
    elif b==5:
        emit(k,g); w_=D.w('wait')-.2
        if t<D.w('Before')-.05: headl(k,['TRY 7 DAYS'],540,'neon',160,(0,),u); [ (k.lay(150+i*130,860,spr(u,.2+i*.1,.4)),k.circ(0,0,54,PU if i%2 else '#4FD8FF'),txt(k,0,2,str(i+1),60,'#0B0B14','D9'),k.end()) for i in range(7) if u>.2+i*.1]
        else: p=io(t,w_,max(.6,P[6]-w_-.05)); r=int(600*(1-p)); s=spr(t,D.w('Before')-.05,.5); k.lay(W/2,760,s); g.glow(W/2,760,420,PU,.5); emit(k,g,grain=0); k.circ(0,0,320,'#0D0D17'); ring(k,0,0,320,1-p,CY1,26); txt(k,0,-14,f'{r//60:02d}:{r%60:02d}',200,WH,'D8'); txt(k,0,136,'just wait',58,'#A9AEC4','D6'); k.end(); headl(k,['10 MINUTES'],1220,'neon',120,(0,),t-w_) if t>w_ else 0
    elif b==6:
        emit(k,g); f=D.w('forgot')-.4; card(k,480,u,'hati','Still want it?','buy it, and enjoy it','#2ED573',300,sz=80); card(k,860,t-f,'silang','Forgot about it?','you never wanted it','#FF3355',300,sz=80) if t>f else 0
    else:
        x=D.w('goes')-.25; q=math.sin(t*1.3); g.glow(W/2+300*q,720,360,'#FFF0B0',.55); emit(k,g); 
        for i in range(7): a=i*.9; px,py=W/2+330*math.cos(a*1.7+1),720+330*math.sin(a*1.3); d=math.hypot(px-(W/2+300*q),py-720); al=.12+.88*cl(1-d/330); k.circ(px,py,46,'#FFD60A',al); txt(k,px,py+2,'$',56,'#5A4300','D9',a=al)
        headl(k,['IT GOES WHERE','YOU DO NOT','LOOK'],760,'neon',150,(2,),t-x) if t>x else 0
def cve24(k,g): n_bg(k,g,1,'#D0143C','#FFB0A0'); emit(k,g); headl(k,['$5 A DAY','= $1,825','A YEAR?!'],600,'neon',210,(1,)); g.glow(W/2,1240,360,CY1,.6); emit(k,g,grain=0); k.circ(W/2,1240,210,'#0D0D17'); k.c.new_path(); k.c.arc(W/2,1240,210,0,7); k.st(CY1,8); icon(k,'kopi',W/2,1250,280,WH,7)
# ---------- light spheres: curiosity ----------
def en25(k,g,t,D):
    ov=D.w('over')-.2; th=D.w('Then')-.1; so=X_(D,'So')-.05; sc=D.w('School')-.05; rd=D.w('Read')-.05; it=X_(D,'It')-.05; la=X_(D,'The',3)-.05 if len([1 for z in D.W if z['w']=='The'])>3 else D.w('asking')-1; a=D.amp(t)
    dim=io(t,ov,.8)*(1-io(t,so,.8)); al=io(t,th+.4,.5)*(1-io(t,so,.5)); st_=D.w('stop')-.2; ds=io(t,st_,.9)*(1-io(t,D.w('growing')+.1,.5)) if t>la else 0; dim=max(dim,ds); c1,c2=mix(mix('#4FD8FF','#5A6078',dim),'#2E6BFF',al),mix(mix('#FFD9A0','#8C93B0',dim),'#FF4F6A',al); o_bg(k,g,t,mix('#1F6BE0','#20253A',dim*.8),mix('#E07A2A','#2A2F45' if al<.3 else '#C0245E',max(dim*.8,al)),.55+.35*a)
    x,y=W/2,720; R=290*(1-.45*dim)*(1+.12*io(t,so,.6)*(1-io(t,sc,.4))); jit=6*al*math.sin(t*37)
    if sc<=t<rd:
        cu=D.w('Curiosity')-.15; v=io(t,cu,.7); orb(k,g,x-250+0*v,y,120,t*.2,.05,'#6A7090','#C9CFEA',1,1-.45*v,500,.2); orb(k,g,x+(250-120*v if v>0 else 250),y,(120+230*v),t+5,.12+.5*a,'#4FD8FF','#FFD9A0',1,v,900,.7) if v>0 else 0; emit(k,g); txt(k,x-250-60*v,y+210,'a certificate',52,'#C9CFEA','D6',a=1-.4*v); txt(k,x-250-60*v,y-190,'SCHOOL',60,WH,'D8',a=1-.4*v); (txt(k,x+130,y-430,'CURIOSITY',72,'#FFD9A0','D9',a=v),headl(k,['A LIFE'],1200,'orb',150,(0,),t-D.w('life')+.2) if t>D.w('life')-.2 else 0) if v>0 else 0; return
    if rd<=t<it:
        q=D.w('in',0); yr=[z['s'] for z in D.W if z['w']=='in' and z['s']>rd]; q=(yr[0] if yr else rd+1.5)-.1; v=10 if t<q else 10+3640*io(t,q+.2,2.0); orb(k,g,x,y,300+70*io(t,q,2.2),t,.12+.4*a,'#4FD8FF','#FFD9A0',1,.38,900,.55); emit(k,g); txt(k,x,y-10,f'{v:,.0f}',270 if v<1000 else 230,WH,'D9'); txt(k,x,y+150,'pages a day' if t<q else 'pages a year',64,'#FFE9C8','D7'); return
    orb(k,g,x+jit,y,R,t,(.10+.5*a)*(1-.7*dim)+.25*al,c1,c2,1-.8*al,1-.45*dim,900,.65*(1-.6*dim)); 
    if th<t<so:  # drops of water
        for i in range(14): p=((t-th)*1.1+i*.0714)%1; xx=x+(i*97%300-150)*1.6; yy=300+p*p*900; g.circ(xx,yy,18,'#4FA8FF',.5*al); k.ell(xx,yy,9,16+10*p,'#8FD0FF',.8*al)
    emit(k,g)
    if t<ov: headl(k,['SCHOOL IS DONE'],1150,'orb',120,(),t-D.w('finished')+.1) if D.w('finished')-.1<t<D.w('threw')-.1 else 0; pilo(k,x,1150,'"No more books!"',spr(t,D.w('threw')-.1,.45),'#4FD8FF',1,62) if t>D.w('threw')-.1 else 0
    elif t<th: headl(k,['LEARNING: OVER?'],1130,'orb',110,(),t-ov)
    elif t<so:
        p=D.w('pipe')-.2; pl=D.w('plumber')-.2; wa=D.w('water')-.2
        if t<pl: headl(k,['A PIPE BROKE'],1150,'orb',130,(0,),t-p) if t>p else 0
        elif t<wa: headl(k,['PLUMBER:','IN 3 DAYS'],1150,'orb',130,(1,),t-pl)
        else: headl(k,['WATER DOES','NOT WAIT'],1150,'orb',130,(1,),t-wa)
    elif t<sc:
        f=D.w('Five')-.1; vv=D.w('valve')-.4; n=D.w('question')-.5; qk=len('how to stop a leak'); m=int(qk*cl((t-so)/.8)); s=spr(t,so,.5); k.lay(x,390,s); k.rr(-420,-64,840,128,64,'#10121E',.92); k.rr(-420,-64,840,128,64); k.st('#4FD8FF',4,.9); txt(k,-360,2,'how to stop a leak'[:m],62,WH,'D6','lm'); icon(k,'cari',360,0,70,WH,10); k.end()
        pilo(k,x,y,'5 minutes',spr(t,f,.45),'#4FD8FF',1,110) if f<t<vv else 0; (icon(k,'betul',x,y,300*spr(t,vv,.45)+.01,WH,13),pilo(k,x,1130,'valve closed',spr(t,vv+.1,.45),'#2ED573',1,62)) if vv<t<n else 0; pilo(k,x,1130,'"How much for a new seal?"',spr(t,n,.45),'#FFD9A0',1,58) if t>n else 0; txt(k,x,1250,'the right question',56,'#FFD9A0','D7',a=cl((t-n-.3)/.3)) if t>n else 0
    elif t<la: [pilo(k,x+(-210,210)[i],y+(-60,90)[i],n_,spr(t,D.w(w_)-.15,.45),('#4FD8FF','#FFD9A0')[i],1,130) for i,(n_,w_) in enumerate((('18','eighteen'),('60','sixty')))]; txt(k,x,1150,'it does not matter',66,'#C9CFEA','D6',a=cl((t-it-.2)/.3))
    else: gr=D.w('growing')-.2; headl(k,['STOP ASKING'],1150,'orb',130,(),t-st_) if st_<t<gr-.4 else (headl(k,['KEEP ASKING'],1150,'orb',140,(0,),t-gr) if t>gr else 0)
def cve25(k,g): o_bg(k,g,1,'#1F6BE0','#E07A2A'); orb(k,g,W/2,1180,350,1,.35,'#4FD8FF','#FFD9A0',1,1,900,.8); emit(k,g); headl(k,['SCHOOL ENDS.','LEARNING','DOES NOT.'],560,'orb',190,(2,))
V4=dict(
 en21=dict(st='chat',cv=cve21,fn=en21,q=['WOULD YOU HAVE','SENT IT BACK?'],sfx=lambda D:[(.05,'pop'),(D.w('landed')-.2,'ding'),(D.w('ask')-.4,'pop',.8),(X_(D,'Two'),'whoosh'),(D.w('Sorry')-.1,'pop'),(D.w('Please')-.1,'pop',.9),(D.w('finger'),'swell',1.6,180),(D.w('Stop'),'imp',.8),(D.w('Stop')+.02,'err'),(D.w('Here'),'whoosh'),(D.w('stolen')-.1,'err'),(D.w('owner')-.2,'pop'),(D.w('take')-.1,'whoosh'),(X_(D,'But'),'whoosh'),(D.w('gone')-.15,'imp',.7),(D.w('spend')-.3,'pop',.8),(D.w('return')-.3,'pop',.8),(D.w('Call')-.1,'ding'),(D.w('greed')-.05,'whoosh'),(D.w('kindness')-.3,'shim'),(D.w('hurry')-.3,'imp',.5)]+[(D.w('hurry')-.2+i*.18,'tick',1) for i in range(7)]),
 en22=dict(st='kad',cv=cve22,fn=en22,q=['WHAT DO YOU','ALWAYS FORGET?'],sfx=lambda D:[(D.w('eggs')-.7,'pop',.8),(D.w('Only')-.1,'pop'),(D.w('Ten')-.1,'drop')]+[(D.w(x,n)-.2,'whoosh',.35) for x,n in(('bread',0),('cookies',0),('two',1))]+[(D.w(x,n)+.2,'ding',p) for x,n,p in(('bread',0,1),('cookies',0,1.06),('two',1,1.12))]+[(D.w('sign')-.2,'imp',.5),(D.w('counter')-.3,'whoosh')]+tyv(D,D.w('seventy')-.4,.9,18)+[(D.w('seventy')+.5,'imp',.6),(D.w('saved')-.3,'ding'),(D.w('home')-.3,'whoosh'),(D.w('Where')-.15,'imp',.6),(D.w('Where')-.1,'err'),(D.w('built')-.7,'whoosh'),(D.w('forget')-.2,'swell',1.4,98),(D.w('write')-.3,'pop'),(D.w('leave')-.1,'ding'),(X_(D,'If'),'err'),(D.w('shop',2)-.2,'imp',.5)]),
 en23=dict(st='putih',cv=cve23,fn=en23,q=['DOES THIS HAPPEN','AT YOUR HOME?'],sfx=lambda D:[(D.w('what'),'pop'),(D.w('anything')-.1,'pop',.8)]+[(D.w(x)-.1,'pop',p) for x,p in(('Fried',1),('Pizza',1.06),('Noodles',1.12))]+[(X_(D,'No'),'err'),(X_(D,'No',1),'err'),(X_(D,'We')+.3,'imp',.5),(X_(D,'So'),'whoosh'),(X_(D,'He'),'whoosh'),(D.w('not')-.15,'ding')]+tyv(D,D.w('hundred')-.9,1.5,26)+[(D.w('What',0),'pop',.8),(D.w('Which'),'pop',.9),(D.w('boss')-.6,'pop'),(X_(D,'By'),'swell',2.,82),(X_(D,'So',1),'whoosh'),(D.w('changed'),'ding'),(D.w('Soup')-.1,'pop'),(D.w('rice')-.1,'pop',1.1),(D.w('soup',1)-.1,'click'),(D.w('soup',1)-.05,'ding'),(D.w('Sometimes'),'shim',.8),(D.w('less')-.35,'shim')]),
 en24=dict(st='neon',cv=cve24,fn=en24,q=['WHAT IS YOUR','$5 HABIT?'],sfx=lambda D:[(.05,'imp',.5),(.22,'imp',.6),(D.w('day')-.2,'pop'),(D.w('nothing')-.2,'drop'),(D.w('thirty')-.15,'ding'),(D.w('hundred')-.3,'ding',1.1),(X_(D,'And'),'whoosh')]+tyv(D,D.w('one',1)-.1,2.,34)+[(D.w('one',1)+1.9,'imp',.7),(X_(D,'I'),'whoosh'),(D.w('keep')-.2,'ding'),(X_(D,'The'),'whoosh')]+[(D.w('remember')-.2+i*.2,'drop',.9-.08*i) for i in range(4)]+[(X_(D,'So'),'whoosh')]+tyv(D,D.w('wait')-.1,1.6,10)+[(X_(D,'If',1),'ding'),(D.w('forgot')-.4,'err'),(D.w('Small'),'swell',2.4,98),(D.w('goes')-.25,'imp',.6)]),
 en25=dict(st='orb',cv=cve25,fn=en25,q=['WHAT DID YOU','LEARN TODAY?'],mu='shafin_sad_piano',sfx=lambda D:[(.1,'swell',1.8,131),(D.w('threw')-.1,'pop',.8),(D.w('over')-.2,'swell',1.6,73),(D.w('pipe')-.2,'imp',.7),(D.w('plumber')-.2,'pop',.7),(D.w('water')-.2,'whoosh')]+tyv(D,X_(D,'So'),.8,16)+[(D.w('Five')-.1,'pop'),(D.w('valve')-.4,'ding'),(D.w('question')-.5,'shim',.8),(D.w('School'),'whoosh'),(D.w('Curiosity')-.15,'shim'),(D.w('Read'),'pop'),(D.w('eighteen')-.15,'drop'),(D.w('sixty')-.15,'drop',1.1),(D.w('asking')-.4,'swell',1.6,73),(D.w('growing')-.2,'shim',1.1)]),
)
VID={**VID,**V4}
if __name__=='__main__':
    m=sys.argv[1]
    for v in sys.argv[2:]: (sheet if m=='sh' else render)(v,VID)
