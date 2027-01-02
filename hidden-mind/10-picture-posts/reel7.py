from reel import *
sk=[(540,400,820,520,.55)]
A=[(31,700,330,70,(),20,'Pinggan Tetap Dua',['Nasi dah sejuk.','Dia belum balik.','*Pinggan tetap dua.'],'Two Plates',['The rice is cold.',"She isn't home yet.",'*Still two plates.']),
(32,540,300,80,(),6,'Payung Kedua',['Saya masih bawa','payung kedua.','*Manalah tahu.'],'The Second Umbrella',['I still carry','a second umbrella.','*Just in case.']),
(33,690,285,66,(),34,'Motor Ayah',['Motor ayah dah','lama tak hidup.','*Saya jaga lagi.'],"Dad's Scooter",["Dad's scooter","doesn't run.",'*I still clean it.']),
(34,540,330,63,(),20,'Selimut Yang Sama',['Dua-dua betul.','Dua-dua tak tidur.','*Lepas tu dia kongsi selimut.'],'We Were Both Right',['We were both right.','So nobody slept.','*Then she shared the blanket.']),
(35,540,300,76,sk,6,'Mak Lambai',['Mak lambai','sampai bas','*dah tak nampak.'],'She Kept Waving',['Mom kept waving','until the bus','*was gone.'])]
for n,x,y,s,dk,ss,tm,lm,te,le in A:
    reel(n,f'r{n}_ms.mp4',tm,'msa',lm,x,y,s,dark=dk,ss=ss); reel(n,f'r{n}_en.mp4',te,'eng',le,x,y,s,dark=dk,ss=ss)
# five in one, with one piece of music
for lg,ti,o in (('ms','5 Cara Orang Sayang Tanpa Cakap','r36_ms.mp4'),('en','5 Ways People Love Without Saying It','r36_en.mp4')):
    od=[34,31,33,32,35]; open('_c.txt','w').write(''.join(f"file 'r{n}_{lg}.mp4'\n" for n in od)); T=45
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','_c.txt','-ss','4','-t',str(T),'-i',MUS,'-filter_complex',f'[1:a]loudnorm=I=-16:TP=-1.5,afade=t=in:d=0.5,afade=t=out:st={T-2}:d=2[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(T),'_raw.mp4'],check=True)
    subprocess.run(['bash','/home/claude/work/neo/finalize.sh',os.path.abspath('_raw.mp4'),os.path.abspath(o),ti,'msa' if lg=='ms' else 'eng'],check=True,stdout=subprocess.DEVNULL); print(o,os.path.getsize(o)//1024)
