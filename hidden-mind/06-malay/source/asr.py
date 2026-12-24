import sys,json,re
from say import cu
A='https://microsoft-vibevoice-asr-bitnet-demo.hf.space'
def asr(f,hw=""):
    p=json.loads(cu('-F',f'files=@{f}',A+'/gradio_api/upload',t=60))[0]
    d=json.dumps({"data":[{"path":p,"meta":{"_type":"gradio.FileData"}},hw,8,True,0.7,0.9]})
    ev=json.loads(cu('-X','POST',A+'/gradio_api/call/transcribe','-H','Content-Type: application/json','-d',d,t=60))
    r=cu('-N',A+'/gradio_api/call/transcribe/'+ev['event_id'],t=280); L=[l[5:] for l in r.split('\n') if l.startswith('data:')]; return L[-1] if 'complete' in r else 'ERR '+r[-300:]
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,asr(f),flush=True)
