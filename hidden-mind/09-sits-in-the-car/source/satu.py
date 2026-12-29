# single frames: PJ=.. [LEBAR=1] python3 satu.py video out.jpg cols "p,j,frac p,j,frac ..."
from panjangx import *
v,o,c=sys.argv[1:4]; D=Tl(v); T=[]
for x in sys.argv[4].split():
    p,j,f=x.split(','); L=[l for l in D.L if l.id==(p,int(j))][0]; T.append(L.t0+(L.e-L.t0)*float(f))
helaian(v,T,o,cols=int(c),sz=(860,484) if LB else (360,640))
