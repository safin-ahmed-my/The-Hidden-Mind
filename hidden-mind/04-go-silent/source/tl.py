import json,subprocess,re
S=[]
for n in range(1,9):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'a{n}.mp3']))
    a=json.load(open(f'a{n}.json')); W=[];cur='';tag=False
    for c,s,e in zip(a['characters']+[' '],a['character_start_times_seconds']+[0],a['character_end_times_seconds']+[0]):
        if c=='[': tag=True
        if tag:
            if c==']': tag=False
            continue
        if c.isspace():
            if cur: W.append(dict(w=cur,s=round(st,3),e=round(en,3)))
            cur=''
        else:
            if not cur: st=s
            cur+=c; en=e
    sent=[];b=[]
    for w in W:
        b.append(w)
        if re.search(r'[.?!]"?$',w['w']): sent.append(dict(s=b[0]['s'],e=b[-1]['e'],t=' '.join(x['w'] for x in b))); b=[]
    S.append(dict(n=n,d=d,words=W,sent=sent))
json.dump(S,open('tl.json','w'))
print(sum(x['d'] for x in S))
for x in S:
    print('==',x['n'],round(x['d'],1))
    for i,q in enumerate(x['sent']): print(i,round(q['s'],1),round(q['e'],1),q['t'][:64])
