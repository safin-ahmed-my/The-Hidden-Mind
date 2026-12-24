import numpy as np,subprocess,sys
def rd(f,r=24000): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar',str(r),'-'],capture_output=True).stdout,np.int16)/32768.,r
def env(f,w=.1):
    a,r=rd(f); h=int(r*w); return len(a)/r,[20*np.log10(np.sqrt(np.mean(a[i:i+h]**2))+1e-6) for i in range(0,len(a)-h+1,h)]
if __name__=='__main__':
    for f in sys.argv[1:]:
        d,e=env(f); print(f,round(d,2),' '.join(str(int(x)) for x in e))
