# build the timeline of one video, then transcribe every clip and show loudness envelopes
import sys,json,os; sys.path.insert(0,'../r'); import tl,numpy as np
from asr import asr
for v in sys.argv[1:]:
    tl.build(v); 
    if os.path.exists(f'{v}.palsu'): os.remove(f'{v}.palsu')
    for f,x in tl.T1[v]:
        a=tl.rd(f); h=2400; e=[np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a),h)]; m=max(e); print(f,round(len(a)/24000,2),''.join('#' if q>.3*m else '+' if q>.06*m else '-' if q>.02*m else '.' for q in e))
