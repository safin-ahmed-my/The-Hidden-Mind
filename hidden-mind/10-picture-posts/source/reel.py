# picture -> 9 s reel: full-screen picture, slow zoom, the lines come one after another, soft piano. reel(n,out,title,lang,lines,x,y,size,dark)
import buat; from buat import *; import subprocess,os
buat.W,buat.H=1080,1920; W,H=1080,1920
MUS='/home/claude/safin-ahmed-my/safin-videos/music/shafin_sad_piano.mp3'
def reel(n,out,title,lang,L,x,y,sz,dark=(),ss=6,T=9.0):
    im=Image.open(f'b{n}.webp').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2)); a=np.asarray(im).astype(np.float32); Y,X=np.mgrid[0:H,0:W]
    for (dx,dy,rx,ry,k) in dark: a*=(1-k*np.exp(-(((X-dx)/rx)**2+((Y-dy)/ry)**2)**1.4))[...,None]
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save('_bg.png'); f=F('Mali-SemiBold',sz); lh=sz*1.38; inp=[]; flt=[]; last='bg'
    for i,l in enumerate(L):
        c=GO if l.startswith('*') else CR; l=l.lstrip('*'); yy=y+i*lh; lay=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(lay); bb=d.textbbox((x,yy),l,font=f,anchor='mm'); assert bb[0]>45 and bb[2]<W-45,(l,bb)
        d.text((x+3,yy+5),l,font=f,fill=(0,0,0,210),anchor='mm'); lay=lay.filter(ImageFilter.GaussianBlur(8)); ImageDraw.Draw(lay).text((x,yy),l,font=f,fill=c+(255,),anchor='mm')
        if i==0: kaki(lay,1590)
        lay.save(f'_l{i}.png'); inp+=['-loop','1','-framerate','30','-t',str(T),'-i',f'_l{i}.png']; st=0 if i==0 else .5+i*(3.9/(len(L)-1)); fd='' if i==0 else f',fade=t=in:st={st:.2f}:d=0.5:alpha=1'
        flt+=[f'[{i+1}:v]format=rgba{fd}[t{i}]',f'[{last}][t{i}]overlay=0:0[o{i}]']; last=f'o{i}'
    m=len(L)+1; fc=f"[0:v]scale=2160:3840,zoompan=z='1+0.00032*on':x='iw/2-(iw/zoom/2)':y='ih*0.62-(ih/zoom*0.62)':d=1:s={W}x{H}:fps=30[bg];"+';'.join(flt)+f";[{last}]format=yuv420p[v];[{m}:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.4,afade=t=out:st={T-1}:d=1[a]"
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','30','-t',str(T),'-i','_bg.png']+inp+['-ss',str(ss),'-t',str(T),'-i',MUS,'-filter_complex',fc,'-map','[v]','-map','[a]','-r','30','-c:v','libx264','-crf','17','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000','-t',str(T),'_raw.mp4'],check=True,stderr=subprocess.DEVNULL)
    subprocess.run(['bash','/home/claude/work/neo/finalize.sh',os.path.abspath('_raw.mp4'),os.path.abspath(out),title,lang],check=True,stdout=subprocess.DEVNULL); print(out,os.path.getsize(out)//1024,'KB')
