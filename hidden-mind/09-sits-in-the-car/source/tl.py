# joins the voice clips of one video, trims noisy tails, finds sentence and word times
import sys,json,re,numpy as np,subprocess,scipy.io.wavfile as wf
sys.path.insert(0,'../r')
from scripts_my import S as SM
T1={'my01':[('m1a',"Duit dalam bank hilang sekelip mata. Apa yang perlu anda buat dulu? Ramai orang panik, lalu telefon kawan. Itu silap besar. Telefon sembilan, sembilan, tujuh. Ini talian Pusat Respons Scam Kebangsaan. Ia buka dua puluh empat jam, setiap hari."),('m1b',"Kemudian, cari kill switch dalam aplikasi bank anda. Ia boleh bekukan akses akaun serta-merta. Lagi cepat anda bertindak, lagi besar peluang duit itu disekat. Simpan nombor ini sekarang. Dan hantar video ini kepada mak dan ayah anda.")]}
for v,l in SM.items(): T1[v]=[(f'{v}_{i}',t) for i,t in enumerate(l)]
T1['my02'][2:3]=[('my02_2x',"Tapi bila suami diam, isteri fikir, dia dah tak sayang aku. Suami pula fikir, aku gagal."),('my02_2y',"Dua-dua terluka, padahal tak ada siapa yang salah.")]
T1['my03'][1:2]=[('my03_1x',"Hari-hari, dia yang peluk dulu. Dia yang cakap sayang dulu."),('my03_1y',"Lama-lama, dia tertanya. Kalau aku berhenti, ada sesiapa perasan tak?")]
T1['my03'][4:5]=[('my03_3x',"Mungkin isteri ada sebab. Mungkin dia malu, penat, atau tak pernah tahu. Jadi jangan teka."),('my03_3y',"Cakap baik-baik. Yang penting, dua-dua selesa.")]
T1['my04'][4]=('my04_4x',"Tempat mana awak nak pergi dulu? Tulis satu, dua, atau tiga, di ruangan komen.")
SR=24000
from scripts_b import S as SB
from scripts_c import S as SCC
from scripts_d import S as SDD
from scripts_e import S as SEE
from scripts_f import S as SFF
from scripts_g import S as SGG
from scripts_h import S as SHH
from scripts_i import S as SII
from scripts_j import S as SJJ
SB={**SJJ,**SII,**SHH,**SGG,**SB,**SCC,**SDD,**SEE,**SFF}
for v,l in SB.items(): T1[v]=[(f'{v}_{i}',t) for i,t in enumerate(l)]
from scripts_en import S as SEN
for v,(x,l) in SEN.items(): T1[v]=[(f"{v}_{i}",t) for i,t in enumerate(l)]
for i in (0,2,4): T1['my06'][i]=(f'my06_{i}x',T1['my06'][i][1])
from scripts_p5 import S as SP5
for v,(x,l) in SP5.items(): T1[v]=[(f'{v}_{i}',t) for i,t in enumerate(l)]
T1['wA_in']=[('wA_in','Tujuh perkara tentang hidup di Malaysia, yang ramai orang tak sedar. Jom, kita mula.')]; T1['wA_out']=[('wA_out','Yang mana paling kena dengan awak? Tulis nombornya di ruangan komen. Dan jangan lupa langgan.')]
CUTS={'m7a_2': 5.3, 'm7b_4': 3.0, 'm7c_6': 6.78, 'm7d_5': 6.52, 'm7d_7': 9.04, 'm7e_0': 3.8, 'm7g_9': 4.15, 'm7e_2': 6.22, 'm7f_5': 5.24, 'm6h_8': 5.62, 'm6h_6': 5.8, 'm6a_0': 4.05, 'm6a_3': 6.64, 'm6c_1': 5.28, 'm6c_2': 5.58, 'm6c_5': 4.3, 'm6c_6': 3.0, 'm6e_5': 3.68, 'm6e_7': 3.98, 'm6e_8': 4.78, 'm6e_9': 3.46, 'm6f_0': 4.76, 'm6f_6': 4.08, 'm6h_2': 3.8, 'm6h_4': 5.62,'my42_4':7.02,'my43_3':4.62,'my43_4':3.22,'my36_3':6.9,'my35_3':5.2,'my33_5':5.15,'my30_3':5.25,'my27_5':4.85,'my25_4':2.75,'my16_1':5.3,'my16_2':7.5,'my10_2':7.45,'my02_2y':3.28,'my03_1x':3.82,'my04_4x':5.0}
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'../r/{f}.wav','-af','highpass=f=70','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.int16)[:int(CUTS.get(f,99)*SR)]/32768.
def trim(a,th=-33):
    h=240; e=np.array([np.sqrt((a[j:j+h]**2).mean()) for j in range(0,len(a)-h,h)]); e=np.convolve(e,np.ones(5)/5,'same'); pk=np.percentile(e,95); on=np.where(e>pk*10**((th+16)/20))[0]
    # keep only runs of voice of at least 60 ms at the end
    j=len(on)-1
    while j>6 and on[j]-on[j-5]>7: j-=1
    s=max(0,on[0]*h-int(.04*SR)); n=min(len(a),on[j]*h+int(.13*SR)); b=a[s:n].copy(); f=int(.08*SR); b[-f:]*=np.linspace(1,0,f); return b/ (pk*7.5+1e-9),(len(a)-n)/SR
def align(a,s):
    D=len(a)/SR; h=int(SR*.01); e=np.array([np.sqrt((a[j:j+h]**2).mean()) for j in range(0,len(a)-h,h)]); q=e<.012*1.0; P=[];j=0
    while j<len(q):
        if q[j]:
            k=j
            while k<len(q) and q[k]: k+=1
            if k-j>=9: P.append((j*.01,k*.01))
            j=k
        else: j+=1
    st=0; en=D-.05; P=[p for p in P if p[0]>st+.05 and p[1]<en-.05]
    C=[c for c in re.split(r'(?<=[.?!,])\s+',s)]; w=[len(re.sub(r'\W','',c))+1.5 for c in C]; n=len(C)-1; speech=(en-st)-sum(b-a_ for a_,b in P); rate=speech/sum(w); m=len(P); X=np.concatenate([[0],np.cumsum(w)]); pl=np.concatenate([[0],np.cumsum([b-a_ for a_,b in P])]); full=[c[-1] in '.?!' for c in C]; best={(0,0):(0,None)}
    def seg(x0,y0,x1,y1,t1):
        t0=st if y0==0 else P[y0-1][1]; inner=pl[y1-1 if y1 else m]-pl[y0]; d=max(.05,t1-t0-inner); ex=(X[x1]-X[x0])*rate; r=abs(np.log(d/ex))*(1.0+min(1.5,ex*.6)); miss=sum(.9 if full[z] else .12 for z in range(x0,x1-1)); sk=sum(.05+1.6*(P[z][1]-P[z][0]) for z in range(y0,(y1-1 if y1 else m))); return r+miss+sk
    for x in range(1,n+1):
        for y in range(1,m+1):
            L=P[y-1][1]-P[y-1][0]; opt=[(v_[0]+seg(x0,y0,x,y,P[y-1][0]),(x0,y0)) for (x0,y0),v_ in best.items() if x0<x and y0<y and x-x0<=5 and y-y0<=6]
            if opt: c,p=min(opt); best[x,y]=(c+(max(0,.28-L)*2 if full[x-1] else max(0,L-.5)*.6),p)
    c,p=min((v_[0]+seg(x0,y0,n+1,None,en),(x0,y0)) for (x0,y0),v_ in best.items()); M={}
    while p!=(0,0): M[p[0]-1]=P[p[1]-1]; p=best[p][1]
    T=[];cur=st;k=0
    while k<len(C):
        g=[k]
        while g[-1] not in M and g[-1]<len(C)-1: g.append(g[-1]+1)
        end=M[g[-1]][0] if g[-1] in M else en; W=sum(w[z] for z in g); u=cur
        for z in g: d=(end-cur)*w[z]/W; T.append((u,u+d)); u+=d
        cur=M[g[-1]][1] if g[-1] in M else en; k=g[-1]+1
    words=[];sent=[];b=[]
    for c,(x0,x1) in zip(C,T):
        ws=c.split(); L=[len(z)+1 for z in ws]; u=x0
        for z,l in zip(ws,L): d=(x1-x0)*l/sum(L); words.append([z,u,u+d]); b.append(words[-1]); u+=d
        if c[-1] in '.?!': sent.append([b[0][1],b[-1][2],' '.join(z[0] for z in b)]); b=[]
    r=[len(re.sub(r'\W','',C[z]))/(T[z][1]-T[z][0]) for z in range(len(C))]; return words,sent,[C[z] for z in range(n) if z not in M and full[z]],(min(r),max(r))
def build(v,gap=.30):
    out=[];W=[];Z=[];t=0
    for f,tx in T1[v]:
        a,cut=trim(rd(f)); w,s,miss,r=align(a,tx); print(f'{f}: {len(a)/SR:.2f}s cut {cut:.2f} sent {len(s)} missing {miss} rate {r[0]:.0f}-{r[1]:.0f}')
        W+=[dict(w=x,s=round(p+t,3),e=round(q+t,3)) for x,p,q in w]; Z+=[dict(s=round(p+t,3),e=round(q+t,3),t=x) for p,q,x in s]; out+=[a,np.zeros(int(gap*SR))]; t+=len(a)/SR+gap
    i=0
    while i+3<len(W):
        if [w['w'].strip(',.') for w in W[i:i+4]]==['P','I','D','M']: W[i:i+4]=[dict(w='PIDM'+W[i+3]['w'][1:],s=W[i]['s'],e=W[i+3]['e'])]
        i+=1
    A=np.concatenate(out[:-1]); wf.write(f'V_{v}.wav',SR,(np.clip(A,-1,1)*32767).astype(np.int16)); json.dump(dict(d=len(A)/SR,words=W,sent=Z),open(f'tl_{v}.json','w')); print(v,round(len(A)/SR,1),'s',len(Z),'sentences')
if __name__=='__main__': [build(v) for v in sys.argv[1:]]
