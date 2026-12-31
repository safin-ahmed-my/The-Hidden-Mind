import json,subprocess,re,sys
d=sys.argv[1]; L=json.load(open(f'{d}/lines.json'))
run=lambda c:subprocess.run(c,shell=True,capture_output=True,text=True)
run(f'ffmpeg -v error -y -i {d}/raw.wav -af "highpass=60,loudnorm=I=-16:TP=-2" -ar 44100 {d}/v.wav')
D0=float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {d}/v.wav').stdout)
o=run(f'ffmpeg -hide_banner -i {d}/v.wav -af silencedetect=noise=-34dB:d=0.07 -f null -').stderr
S=[(float(a)-float(b),float(a)) for a,b in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',o)]
ST=S[0][1] if S and S[0][0]<.05 else 0; END=S[-1][0] if S and S[-1][1]>D0-.1 else D0
S=[s for s in S if s[0]>ST+.2 and s[1]<END-.1]
w=lambda x:len(re.sub(r'[\s",।?্ািীুূেৈোৌ]','',x))+3
n=len(L);W=[w(x) for _,x in L];k=(END-ST-sum(b-a for a,b in S if b-a>.3))/sum(W)
strong=lambda i:L[i][1].rstrip('"')[-1] in '।?'
C=[(ST,ST)]+S+[(END,END)];INF=1e9;m=len(C);D=[[INF]*m for _ in range(n+1)];B=[[0]*m for _ in range(n+1)];D[0][0]=0
for i in range(1,n+1):
  for j in range(1,m):
    for q in range(max(0,j-9),j):
      if D[i-1][q]>=INF: continue
      x=C[j][0]-C[q][1]
      if x<=.2: continue
      inner=sum(max(0,(b-a)-.3) for a,b in C[q+1:j]);g=C[j][1]-C[j][0]
      para=i<n and L[i][0]!=L[i-1][0]
      c=((x-inner-k*W[i-1])/(k*W[i-1])**.5)**2*1.5+inner*3+(max(0,(.6 if para else .4)-g)*(5 if strong(i-1) else 1.5) if j<m-1 else 0)+D[i-1][q]
      if c<D[i][j]: D[i][j]=c;B[i][j]=q
j=m-1;out=[]
for i in range(n,0,-1): q=B[i][j];out.append(dict(s=L[i-1][0],t=L[i-1][1],a=round(C[q][1],2),b=round(C[j][0],2)));j=q
out.reverse();print(d,'cost %.2f'%D[n][m-1],'k %.3f'%k,'pauses',len(S))
for l,x in zip(out,W): print(l['a'],l['b'],round((l['b']-l['a'])/x,3),l['t'])
json.dump(dict(lines=out,dur=round(END+3.6,2)),open(f'{d}/timing.json','w'),ensure_ascii=False)
