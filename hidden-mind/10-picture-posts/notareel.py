# notebook page -> 12 s reel, the lines are written one after another. notareel(n,out,title,lang,tj,B,nt,seed,ss)
import re,subprocess,os,numpy as np,cv2,math
from PIL import Image
src=open('buat.py').read()
def page(on,out,tj,B,nt,seed):
    s=src.replace(',96; al=',',400; al=')
    assert s!=src
    s=re.sub(r'^(.*?)\bH *= *1800',r'\1H=2560',s,count=1,flags=re.M) if 'H=1800' in s.replace(' ','') else s
    s=s.replace('kaki(im); im.convert','kaki(im,2090); im.convert')
    if not on:
        s=s.replace('hl+(150,)','hl+(0,)').replace('d.text((168,y+4),t,','0 and d.text((168,y+4),t,').replace('fill=(206,58,48,255)','fill=(206,58,48,0)')
    g={'__name__':'x'}; exec(s,g); g['H']=2560; g['W']=1440
    g['nota'](out,tj,B,nt,seed)
def reel(n,out,title,lang,tj,B,nt,seed,ss,T=12.0):
    page(1,'_f.png',tj,B,nt,seed); page(0,'_e.png',tj,B,nt,seed)
    sz=(1188,2112)   # 1.1x for zoom
    f=cv2.resize(cv2.imread('_f.png'),sz,interpolation=cv2.INTER_AREA).astype(np.float32); e=cv2.resize(cv2.imread('_e.png'),sz,interpolation=cv2.INTER_AREA).astype(np.float32)
    d=np.abs(f-e).max(2); k=1188/1440
    Y,X=np.mgrid[0:sz[1],0:sz[0]].astype(np.float32); t=math.tan(math.radians(1.6)); Yp=Y+(X-sz[0]/2)*(-t)   # undo the page tilt
    prof=(d>40)
    rows=np.zeros(sz[1]+80); idx=(Yp[prof]+40).astype(int).clip(0,len(rows)-1); np.add.at(rows,idx,1)
    nb=sum(1 for b in B if b[0])+1
    y0=(400+ (30 if 1 else 0))*k
    on=rows>0; seg=[];s=None
    lines=[]; 
    # fixed rows from the page layout: first text row and 88 px step
    first=np.argmax(on)-40
    step=88*k; r=(Yp-(first-10))/step
    order=[i for i,b in enumerate(B) if b[0]]
    tim={}; cur=.9
    for j,i in enumerate(order):
        L=max(.55,len(B[i][0].strip())*.034); tim[i]=(cur,L); cur+=L+(.42 if i+1 in order else .75)
    note=(cur,.5); print(n,'written by',round(cur+.5,1),'first',first)
    D=np.full(sz[::-1],1e9,np.float32)
    ri=np.floor(r).astype(int); xs=(X-130*k)/(1150*k)
    for i,(a,L) in tim.items(): m=ri==i; frac=len(B[i][0])/32; D[m]=(a+L*(xs/frac).clip(0,1))[m]
    m=ri>=len(B); D[m]=note[0]+note[1]*((X-760*k)/(500*k)).clip(0,1)[m]; D[ri<0]=0
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-ss',str(ss),'-t',str(T),'-i','/home/claude/safin-ahmed-my/safin-videos/music/shafin_sad_piano.mp3','-filter_complex',f'[1:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.4,afade=t=out:st={T-1}:d=1[a]','-map','0:v','-map','[a]','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-t',str(T),'_raw.mp4'],stdin=subprocess.PIPE)
    for q in range(int(T*30)):
        tt=q/30; a=((tt-D)/.10).clip(0,1)[...,None]; im=e+(f-e)*a
        z=1.1*(0.91+.05*tt/T)*1.0/1.1*1.0; z=.91+.045*tt/T; w=1080/ (z/0.91)
        h=w*16/9; x0=(sz[0]-w)/2; yy=(sz[1]-h)*.45
        M=np.array([[1080/w,0,-x0*1080/w],[0,1080/w,-yy*1080/w]],np.float32)
        p.stdin.write(cv2.warpAffine(im.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC).tobytes())
    p.stdin.close(); assert p.wait()==0
    subprocess.run(['bash','/home/claude/work/neo/finalize.sh',os.path.abspath('_raw.mp4'),os.path.abspath(out),title,lang],check=True,stdout=subprocess.DEVNULL); print(out,os.path.getsize(out)//1024,'KB')
