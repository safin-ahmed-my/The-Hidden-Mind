from panjangx import *
I=[]
for v in sys.argv[2:]:
    g=GL(); k=S(W,H); k.D=2
    for i in range(2): random.seed(1); k.c.save(); kulit(k,g,v); tagl(k); k.c.restore()
    im=Image.fromarray(arr(k)[...,[2,1,0]].copy()); I.append(im); im.save(f'cv_{v}{"_L" if LB else ""}.jpg',quality=93)
w=860 if LB else 400; h=int(w*H/W); o=Image.new('RGB',(w*len(I),h)); [o.paste(x.resize((w,h),Image.LANCZOS),(w*i,0)) for i,x in enumerate(I)]; o.save(sys.argv[1],quality=86)
