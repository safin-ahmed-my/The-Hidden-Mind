# preview with guessed timings before the voices exist
import sys,json,re,numpy as np,scipy.io.wavfile as wf; sys.path.insert(0,'../r')
from scripts_i import S; import hari,gaya3; hari.VD='../palsu/'; gaya3.EVD='../palsu/'
for v in sys.argv[2:]:
    t=0;W=[];Z=[]
    for l in S[v]:
        for z in re.split(r'(?<=[.?!])\s+',l):
            a=t
            for w in z.split(): d=.16+.055*len(w); W.append(dict(w=w,s=round(t,3),e=round(t+d,3))); t+=d+(.18 if w[-1]==',' else 0)
            Z.append(dict(s=round(a,3),e=round(t,3),t=z)); t+=.28
        t+=.2
    json.dump(dict(words=W,sent=Z,d=t),open(f'../palsu/tl_{v}.json','w')); x=np.random.default_rng(1).standard_normal(int(t*24000))*2500*(1+np.sin(np.arange(int(t*24000))/2600)); wf.write(f'../palsu/V_{v}.wav',24000,x.astype(np.int16))
from hari8 import *; import hari
for v in sys.argv[2:]: hari.sheet(v,VID,int(sys.argv[1]),f'pr_{v}.jpg')
