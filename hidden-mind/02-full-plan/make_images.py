"""Makes the scene pictures with Cloudflare Workers AI (flux-2-klein-4b).
Usage: python3 make_images.py ACCOUNT_ID
The API token is NOT here: the environment's network secret adds it to each request.
Stops by itself before the free 10,000 neurons a day are used up. Safe to run again: finished pictures are skipped."""
import json,sys,subprocess,base64,os,math
acc=sys.argv[1]; BUDGET=9300
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here); os.makedirs('img',exist_ok=True)
led='img/used.json'; used=json.load(open(led)) if os.path.exists(led) else 0
url=f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-2-klein-4b"
R={'S':'ref_safin.png','K':'ref_kabir.png'}; have={'talk_h','shock_h','repair_h','night_h','dream_h','shock_v'}
sc=json.load(open('scenes.json')); jobs=[(s,'h',1280,720) for s in sc]+[(s,'v',720,1280) for s in sc]
fails=0
for s,o,w,h in jobs:
    n=f"{s['id']}_{o}"; f=f"img/{n}.jpg"
    if n in have or os.path.exists(f): continue
    cost=math.ceil(w/512)*math.ceil(h/512)*26.05+len(s['refs'])*5.37
    if used+cost>BUDGET: print('STOP: free limit is near, used about',round(used)); break
    p=s['prompt']+(" Wide horizontal composition." if o=='h' else " Tall vertical composition, main character centered, head well below the top edge.")
    c=['curl','-sS','-m','120','-X','POST',url,'--form-string','prompt='+p,'--form-string',f'width={w}','--form-string',f'height={h}','--form-string','seed=48']
    for k,r in enumerate(s['refs']): c+=['-F',f'input_image_{k}=@{R[r]}']
    r=subprocess.run(c,capture_output=True,text=True)
    try:
        d=json.loads(r.stdout); open(f,'wb').write(base64.b64decode(d['result']['image'])); used+=cost; json.dump(used,open(led,'w')); fails=0; print('ok',n,round(used),flush=True)
    except Exception:
        fails+=1; print('FAIL',n,(r.stdout or r.stderr)[:300],flush=True)
        if fails>=3: print('STOP: three failures in a row'); break
print('done:',len([x for x in os.listdir('img') if x.endswith('.jpg')]),'pictures')
