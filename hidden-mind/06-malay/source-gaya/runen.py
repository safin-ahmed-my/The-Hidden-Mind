import json,os,time
from say import cu; from scripts_en import S
H='https://jacob235-kokoro-tts-duet.hf.space'
for v,(x,l) in S.items():
    for i,t in enumerate(l):
        o=f'{v}_{i}.wav'
        if os.path.exists(o): continue
        d=json.dumps({"data":[t,{'M':'am_michael','F':'am_fenrir'}[x],.95,False]}); ev=json.loads(cu('-X','POST',H+'/gradio_api/call/generate_first','-H','Content-Type: application/json','-d',d,t=60))['event_id']; r=cu('-N',H+'/gradio_api/call/generate_first/'+ev,t=300)
        if 'event: complete' not in r: print('FAIL',o,r[-300:],flush=True); continue
        u=json.loads(r.split('event: complete')[1].split('data:',1)[1].strip().split('\n')[0])[0]['url']; cu('-o',o,u,t=60); print(time.strftime('%H:%M:%S'),o,os.path.getsize(o),flush=True)
