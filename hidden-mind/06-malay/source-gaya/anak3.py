import subprocess,json,sys
from f0 import f0,cen; from asr import asr
def kid(i,o,form=1.18,tar=305,slow=.88):
    M=f0(i)[1]; p=tar/M/form
    subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-af',f'aresample=24000,rubberband=pitch={p:.4f}:formant=preserved:pitchq=quality:tempo={slow},asetrate={int(24000*form)},aresample=24000,rubberband=tempo={1/form:.4f}:transients=smooth','-ac','1',o],check=True)
if __name__=='__main__':
    for x in 'ABCD': print(x,f0(f'ida_{x}.wav'),json.loads(asr(f'ida_{x}.wav')),flush=True)
    for n,fo,ta in (('m',1.12,285),('n',1.18,305),('o',1.25,325)):
        for x in 'AB': o=f'kd_{x}{n}.wav'; kid(f'ida_{x}.wav',o,fo,ta); print(o,f0(o),cen(o),json.loads(asr(o)),flush=True)
