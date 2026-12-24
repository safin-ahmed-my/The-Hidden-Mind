import sys,json
from render import *
T=[]
for v in sys.argv[2:]:
    try: B=[a[0] for a in plan(v)[0]]+[plan(v)[2]]
    except Exception: B=[i*2.2 for i in range(len(SC[v])+1)]
    k=S(W,H); k.D=2; cover(k,v); L=[(k,'cover')]
    for j,(i,f) in enumerate(SC[v]):
        d=B[j+1]-B[j]; k=S(W,H); k.t=d*.88; k.D=d
        try: f(k,d*.88)
        except Exception as e: print(v,i,repr(e))
        end_strip(k); tagm(k); L.append((k,f'{v}.{i}'))
    k=S(W,H); k.t=2; k.D=2; endc(k,2.,v); L.append((k,'end'))
    for k,n in L: k.sf.flush(); a=np.frombuffer(k.sf.get_data(),np.uint8).reshape(H,-1,4)[:,:W,[2,1,0]]; im=Image.fromarray(a.copy()).resize((270,480),Image.LANCZOS); ImageDraw.Draw(im).text((6,452),n,font=ext.font('Arch',20),fill=(255,255,0)); T.append(im)
c=8; o=Image.new('RGB',(c*270,((len(T)-1)//c+1)*480)); [o.paste(x,((i%c)*270,(i//c)*480)) for i,x in enumerate(T)]; o.save(sys.argv[1],quality=86)
