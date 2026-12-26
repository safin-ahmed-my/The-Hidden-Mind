import sys
from hari4 import *
v=sys.argv[1]; D=Vd(v); g=GL(); k=S(W,H); k.D=2; I=[]; N=24
for i in range(N):
    t=.3+(D.end-.5)*i/(N-1); random.seed(1); k.c.save(); frame(k,g,t,int(t*30)+2,D,VID); k.c.restore(); assert k.c.status()==0; I.append(Image.fromarray(arr(k)[...,[2,1,0]].copy()).resize((200,356),Image.LANCZOS))
o=Image.new('RGB',(204*12,360*2)); [o.paste(x,(204*(j%12),360*(j//12))) for j,x in enumerate(I)]; o.save(f'l_{v}.jpg',quality=88)
