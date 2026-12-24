import json,re,numpy as np,scipy.io.wavfile as wf
from scripts20 import S
# sentence ends are matched to real pauses by dynamic programming, words are spread by letters between them
out=[]
for i,(v,t,s) in enumerate(S,1):
    sr,a=wf.read(f'v{i}.wav'); a=a.astype(float); a=a if a.ndim==1 else a.mean(1); a/=abs(a).max(); D=len(a)/sr; h=int(sr*.01); e=np.array([np.sqrt((a[j:j+h]**2).mean()) for j in range(0,len(a)-h,h)]); q=e<.012
    P=[];j=0
    while j<len(q):
        if q[j]:
            k=j
            while k<len(q) and q[k]: k+=1
            if k-j>=9: P.append((j*.01,k*.01))
            j=k
        else: j+=1
    st=P[0][1] if P and P[0][0]<.05 else 0; en=P[-1][0] if P and P[-1][1]>D-.06 else D; P=[p for p in P if p[0]>st+.05 and p[1]<en-.05]
    C=[c for c in re.split(r'(?<=[.?!,])\s+',s)]; w=[len(re.sub(r'\W','',c))+ (1.5) for c in C]; n=len(C)-1; speech=(en-st)-sum(b-a_ for a_,b in P); 
    rate=speech/sum(w); m=len(P); X=np.concatenate([[0],np.cumsum(w)]); pl=np.concatenate([[0],np.cumsum([b-a_ for a_,b in P])]); full=[c[-1] in '.?!' for c in C]; best={(0,0):(0,None)}
    def seg(x0,y0,x1,y1,t1):
        t0=st if y0==0 else P[y0-1][1]; inner=pl[y1-1 if y1 else m]-pl[y0]; d=max(.05,t1-t0-inner); ex=(X[x1]-X[x0])*rate
        r=abs(np.log(d/ex))*(1.0+min(1.5,ex*.6)); miss=sum(.9 if full[z] else .12 for z in range(x0,x1-1)); sk=sum(.05+1.6*(P[z][1]-P[z][0]) for z in range(y0,(y1-1 if y1 else m))); return r+miss+sk
    for x in range(1,n+1):
        for y in range(1,m+1):
            L=P[y-1][1]-P[y-1][0]; opt=[(v_[0]+seg(x0,y0,x,y,P[y-1][0]),(x0,y0)) for (x0,y0),v_ in best.items() if x0<x and y0<y and x-x0<=5 and y-y0<=6]
            if opt: c,p=min(opt); best[x,y]=(c+(max(0,.28-L)*2 if full[x-1] else max(0,L-.5)*.6),p)
    c,p=min((v_[0]+seg(x0,y0,n+1,None,en),(x0,y0)) for (x0,y0),v_ in best.items()); M={}
    while p!=(0,0): M[p[0]-1]=P[p[1]-1]; p=best[p][1]
    # clause times
    T=[]; cur=st; k=0
    while k<len(C):
        g=[k]
        while g[-1] not in M and g[-1]<len(C)-1: g.append(g[-1]+1)
        end=M[g[-1]][0] if g[-1] in M else en; W=sum(w[z] for z in g); u=cur
        for z in g: d=(end-cur)*w[z]/W; T.append((u,u+d)); u+=d
        cur=M[g[-1]][1] if g[-1] in M else en; k=g[-1]+1
    words=[];sent=[];b=[]
    for c,(x0,x1) in zip(C,T):
        ws=c.split(); L=[len(z)+1 for z in ws]; u=x0
        for z,l in zip(ws,L): d=(x1-x0)*l/sum(L); words.append(dict(w=z,s=round(u,3),e=round(u+d,3))); b.append(words[-1]); u+=d
        if c[-1] in '.?!': sent.append(dict(s=b[0]['s'],e=b[-1]['e'],t=' '.join(z['w'] for z in b))); b=[]
    miss=[C[z] for z in range(n) if z not in M and C[z][-1] in '.?!']; rates=[len(re.sub(r'\W','',C[z]))/(T[z][1]-T[z][0]) for z in range(len(C))]
    out.append(dict(n=i,d=D,words=words,sent=sent)); print(i,v,round(D,1),'sent',len(sent),'missing',miss,'rate %.0f-%.0f'%(min(rates),max(rates)))
json.dump(out,open('tl.json','w'))
for x in out: print('==',x['n'],[(j,round(z['s'],1),z['t'][:26]) for j,z in enumerate(x['sent'])])
