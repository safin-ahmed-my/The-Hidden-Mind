import json,sys,time,subprocess,os
H='https://eaysu-chatterbox-multi-cpu.hf.space'
R='https://chiacy-malaysian-tts-1-7b.hf.space/--replicas/cgcj5/gradio_api/file=/tmp/gradio/233ad84a7f258112a5695e880559088de8106fa30455e3e773aa71198e045c38/audio.wav'
def cu(*a,t=900): return subprocess.run(['curl','-sS','-m',str(t),*a],capture_output=True,text=True).stdout
def say(text,out,seed=7,ex=0.5,cfg=0.5,temp=0.7):
    if os.path.exists(out): return
    d=json.dumps({"data":[text,"ms",{"path":R,"url":R,"meta":{"_type":"gradio.FileData"}},ex,temp,seed,cfg]})
    ev=json.loads(cu('-X','POST',H+'/gradio_api/call/generate_tts_audio','-H','Content-Type: application/json','-d',d,t=60))['event_id']
    r=cu('-N',H+'/gradio_api/call/generate_tts_audio/'+ev)
    if 'event: complete' not in r: print('FAIL',out,r[-300:],flush=True); return
    u=json.loads(r.split('event: complete')[1].split('data:',1)[1].strip().split('\n')[0])[0]['url']
    cu('-o',out,u,t=60); print(time.strftime('%H:%M:%S'),out,flush=True)
if __name__=='__main__':
    from scripts_my import S
    for vid in sys.argv[1:]:
        for i,t in enumerate(S[vid]): say(t,f'{vid}_{i}.wav')
