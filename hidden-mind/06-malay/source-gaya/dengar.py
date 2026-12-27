# transcribe a clip behind a clearly understood Malay clip, so the recogniser stays in Malay
import sys,json,subprocess; from asr import asr
P='my32_3.wav'
for f in sys.argv[1:]:
    subprocess.run(['ffmpeg','-v','error','-y','-t','5.6','-i',P,'-i',f,'-filter_complex','[0]aresample=24000,aformat=channel_layouts=mono[a];[1]aresample=24000,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1','dj.wav'],check=True)
    try: print(f,json.loads(asr('dj.wav'))[0][60:],flush=True)
    except Exception as e: print(f,'?',e)
