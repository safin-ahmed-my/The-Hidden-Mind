from panjangx import *
import traceback,sys
v=sys.argv[1]; D=Tl(v); out=[]
sel=sys.argv[2] if len(sys.argv)>2 else 'abcdefgh'
for L in D.L:
    if L.p not in sel: continue
    n=L.e-L.t0; T=[L.t0+n*.45,L.e-.1] if n>2.6 else [L.e-.1]; out+=T
bad=[]; ok=[]
g=GL(); k=S(W,H); k.D=2
for t in out:
    try: k.c.save(); bingkai(k,g,t,int(t*30),D); k.c.restore(); assert k.c.status()==0; ok.append(t)
    except Exception as e: L=D.at(t); bad.append((L.id,repr(e)[:160])); g=GL(); k=S(W,H); k.D=2
for b in dict.fromkeys(bad): print(b)
helaian(v,ok,f'lh_{v}_{sel}.jpg',cols=6,sz=(480,270) if LB else (270,480))
