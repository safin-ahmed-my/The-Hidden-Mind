import json,subprocess
d=json.load(open('tl.json'));TL=d['TL'];TOT=d['TOT']
open('c.txt','w').write('\n'.join(f"file '{k}.mp4'" for k,_,_ in TL))
src={'in':('in.wav',.35),'out':('out.wav',.2),'baba':('../v/baba/v.wav',0),'kichuna':('../v/kichuna/v.wav',0),'bhir':('../v/bhir/v.wav',0),'cha':('cha.wav',0)}
inp=[];fl=[];n=1
for k,b,_ in TL:
    if k in src: f,o=src[k];inp+=['-i',f];fl.append(f'[{n}:a]aformat=sample_rates=48000:channel_layouts=mono,volume=2.5dB,adelay={int((round(b*30)/30+o)*1000)}[a{n}]');n+=1
inp+=['-stream_loop','-1','-i','../work/piano.mp3']
fl.append(''.join(f'[a{i}]' for i in range(1,n))+f'amix=inputs={n-1}:normalize=0:duration=longest,apad,aformat=channel_layouts=stereo[v]')
fl.append(f'[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-4dB,afade=t=in:d=1.5,afade=t=out:st={TOT-3}:d=3[m];[v][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89:level=0[o]')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','c.txt']+inp+['-filter_complex',';'.join(fl),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(TOT),'-map_metadata','-1','-bsf:v','filter_units=remove_types=6','-fflags','+bitexact','-flags:a','+bitexact','-metadata','title=যে কথা কেউ বলে না | ৪টা ছোট গল্প','-metadata','artist=মনের গোপন কথা','-metadata','copyright=© 2027 মনের গোপন কথা','-movflags','+faststart','/home/claude/char-golpo-16x9.mp4'],check=True)
for k,b,_ in TL: print(k,'%d:%02d'%divmod(int(b),60))
