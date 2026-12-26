import subprocess
from lebar import O
Q=O+['akhir']; open('lv.txt','w').write(''.join(f"file 'L_{v}.mp4'\n" for v in Q))
c=['ffmpeg','-v','error','-y','-f','concat','-i','lv.txt']; f=''
for i,v in enumerate(Q): c+=['-i',f'L_{v}.wav']; d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',f'L_{v}.mp4'])); f+=f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d}[a{i}];'
subprocess.check_call(c+['-filter_complex',f+''.join(f'[a{i}]' for i in range(len(Q)))+f'concat=n={len(Q)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]','-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-flags:a','+bitexact','-b:a','192k','-movflags','+faststart','joined-10-kisah.mp4'])
