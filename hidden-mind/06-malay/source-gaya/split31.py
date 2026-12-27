import sys,numpy as np,scipy.io.wavfile as wf,re
sys.path.insert(0,'../r'); import tl
from f0 import f0
L=dict(A=["Kenapa orang yang baik, selalu diuji dulu?","Sebelum Tuhan beri kamu sesuatu yang besar, Dia ajar kamu berdiri, walaupun tak ada apa-apa."],
B=["Kadang-kadang, rasa selesa itu hilang.","Rancangan yang kamu sayang pun, tak jadi.","Bukan sebab Tuhan marah.","Dia sedang melatih kamu."],
C=["Beban yang berat hari ini, buat bahu kamu kuat untuk esok.","Hari yang teruk.","Kawan yang pergi.","Hati yang pecah."],
D=["Semua itu, membentuk kamu sedikit demi sedikit.","Jadi, jangan berhenti.","Kamu bukan sedang jatuh.","Kamu sedang dibina."])
n=0; O=[]
for x,l in L.items():
    a,_=tl.trim(tl.rd(f'K_{x}')); e=np.array([np.sqrt((a[i:i+240]**2).mean()) for i in range(0,len(a)-240,240)]); w,s,m,r=tl.align(a,' '.join(l)); print(x,round(len(a)/24000,2),[(round(p,2),round(q,2)) for p,q,_ in s],m)
    cuts=[0]
    for (p,q,_),(p2,_,_) in zip(s,s[1:]):
        c=(q+p2)/2; lo,hi=int((c-.18)*100),int((c+.18)*100); j=lo+int(np.argmin(np.convolve(e,np.ones(5)/5,'same')[lo:hi])); cuts.append(j*240)
    cuts.append(len(a))
    for t,(i,j) in zip(l,zip(cuts,cuts[1:])):
        b=a[i:j].copy(); f=360; b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); wf.write(f'../r/my31_{n}.wav',24000,(np.clip(b*.8,-1,1)*32767).astype(np.int16)); print('  ',n,round(len(b)/24000,2),t); O.append(t); n+=1
open('../r/scripts_g.py','w').write('S='+repr({'my31':O})+'\n')
