from lebar import *
# thumbnail: own chat bubble + phone in the neon look
g=GL(); k=S(W,H); k.D=2; K=S(WW,HH); K.D=2; k.t=1.; k.g_=g
D=Vd('my18'); k.c.save(); h_bg(k,g,1.,.12); emit(k,g); k.c.restore(); 
k.sf.flush(); K.sf.flush(); arr(K)[:]=comp(arr(k),.75); K.c.save()
def pic(v,x,y,w,rot,src=(0,150,1080,1500),fr=0):
    a=subprocess.run(['ffmpeg','-v','error','-ss',str(fr),'-i',f'OUT_{v}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','bgra','-'],capture_output=True).stdout; a=np.frombuffer(a,np.uint8).reshape(H,W,4)[src[1]:src[3]].copy(); h=int(w*a.shape[0]/W); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).copy()
    st_=surf(a); K.lay(x,y,1,rot); K.rr(-w/2-12+14,-h/2-12+18,w+24,h+24,40,'#000000',.4); K.rr(-w/2-9,-h/2-9,w+18,h+18,38,WH); K.c.save(); K.rr(-w/2,-h/2,w,h,30); K.c.clip(); K.c.set_source_surface(st_,-w/2,-h/2); K.c.paint(); K.c.restore(); K.end()
pic('my15',1150,610,400,-.07); pic('my19',1730,610,380,.07); pic('my18',1440,540,470,0)
for i,(l,c) in enumerate((('10 KISAH',WH),('MALAYSIA',WH),('BUAT ANDA',WH))): txt(K,64,250+i*165+8,l,140,'#000000','D9','lm',a=.5,lv=3); txt(K,64,250+i*165,l,140,c,'D9','lm')
ww=tw_('SENTAP!','D9',190); K.rr(48,250+3*165+18-88,ww+48,190,32,'#FFD60A'); txt(K,72,250+3*165+18+8,'SENTAP!',190,'#0B0B14','D9','lm')
K.c.restore(); K.sf.flush(); Image.fromarray(arr(K)[...,[2,1,0]].copy()).resize((1280,720),Image.LANCZOS).save('joined-10-kisah.jpg',quality=90)
