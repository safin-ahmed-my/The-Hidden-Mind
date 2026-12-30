# find clips whose end is only a rising hum after the last word; prints CUTS entries. ekor.py scripts_m6
import sys,os,json,importlib; sys.path.insert(0,'/home/claude/work/my'); S=importlib.import_module(sys.argv[1]).S; os.chdir('/home/claude/work/my')
import tl,numpy as np
C={}; W=[]
for v,(x,l) in S.items():
    for i,t in enumerate(l):
        f=f'{v}_{i}'
        if not os.path.exists(f'../r/{f}.wav'): W.append(f+' missing'); continue
        a=tl.rd(f); h=480; e=np.array([20*np.log10(np.sqrt((a[j:j+h]**2).mean())+1e-6) for j in range(0,len(a)-h,h)]); q=np.convolve(e,np.ones(3)/3,'same')<-43
        # last quiet run of 0.2 s or more
        runs=[];j=0
        while j<len(q):
            if q[j]:
                k=j
                while k<len(q) and q[k]: k+=1
                if k-j>=10: runs.append((j,k))
                j=k
            else: j+=1
        if not runs or runs[-1][1]>=len(q)-2: 
            if e[-5:].max()>-30: W.append(f'{f} loud end {[int(z) for z in e[-12:]]}')
            continue
        j,k=runs[-1]; tail=e[k:]; steps=np.abs(np.diff(np.convolve(e,np.ones(4)/4,'valid')[max(0,k-4):])); smooth=np.percentile(np.abs(np.diff(tail)),75) if len(tail)>3 else 99
        dips=(tail<-42).sum(); 
        if smooth<4.2 and len(tail)>6: C[f]=round(j*.02+.12,2)
        elif e[-4:].max()>-27: W.append(f'{f} ends loud, tail {len(tail)*.02:.2f}s smooth {smooth:.1f}')
print(json.dumps(C)); print('\n'.join(W))
