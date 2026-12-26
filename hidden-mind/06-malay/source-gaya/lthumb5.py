from lebar5 import *
g=GL(); k=S(W,H); k.D=2; K=S(WW,HH); K.D=2; k.t=1.; k.g_=g
k.c.save(); (h_bg(k,g,1.,.12) if EN else n_bg(k,g,1,'#5B22F0','#CDB6FF')); emit(k,g); k.c.restore(); k.sf.flush(); K.sf.flush(); arr(K)[:]=comp(arr(k),.75); K.c.save()
def pic(v,x,y,w,rot,src=(150,1500),fr=0):
    a=subprocess.run(['ffmpeg','-v','error','-ss',str(fr),'-i',f'OUT_{v}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True).stdout; a=np.frombuffer(a,np.uint8).reshape(H,W,4)[src[0]:src[1]].copy(); h=int(w*a.shape[0]/W); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).copy()
    st_=surf(a); K.lay(x,y,1,rot); K.rr(-w/2+2,-h/2+6,w+24,h+24,40,'#000000',.4); K.rr(-w/2-9,-h/2-9,w+18,h+18,38,WH); K.c.save(); K.rr(-w/2,-h/2,w,h,30); K.c.clip(); K.c.set_source_surface(st_,-w/2,-h/2); K.c.paint(); K.c.restore(); K.end()
if EN: pic('en23',1160,610,390,-.07); pic('en24',1730,610,390,.07); pic('en21',1445,540,470,0); L=['5 SMALL','STORIES','THAT FEEL']; B='TOO REAL'
else: pic('my23',1160,610,390,-.07); pic('my24',1730,610,390,.07); pic('my21',1445,540,470,0); L=['5 KISAH','YANG RAMAI','PERNAH']; B='KENA!'
for i,l in enumerate(L): txt(K,64,258+i*165,l,132,'#000000','D9','lm',a=.5,lv=3); txt(K,64,250+i*165,l,132,WH,'D9','lm')
z=min(190,190*800/tw_(B,'D9',190)); ww=tw_(B,'D9',z); y=250+3*165+18; K.rr(48,y-z*.47,ww+48,z,32,'#FFD60A'); txt(K,72,y+z*.04,B,z,'#0B0B14','D9','lm')
K.c.restore(); K.sf.flush(); Image.fromarray(arr(K)[...,[2,1,0]].copy()).resize((1280,720),Image.LANCZOS).save(f'joined-5-{LG}.jpg',quality=90)
