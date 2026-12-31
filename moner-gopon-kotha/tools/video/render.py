import json,sys,subprocess,os
from playwright.sync_api import sync_playwright as P
d=sys.argv[1];T=json.load(open(f'{d}/timing.json'));N=int(T['dur']*30);H=open('../work/page.html').read().replace('anim.js','lib.js')
open(f'{d}.html','w').write(H.replace('</script>',f'</script><script src="{d}/v.js"></script>'))
def run(fr,sink):
    with P() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file://{os.getcwd()}/{d}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.evaluate('T=>{L=T.lines;DUR=T.dur}',T)
        for n in fr: g.evaluate('n=>{document.getElementById("s").innerHTML=frame(n)}',n);sink(n,g.screenshot(type='jpeg',quality=92))
        b.close()
if sys.argv[2]=='still':
    from PIL import Image;import io;I=[]
    ts=[float(x) for x in sys.argv[3:]] or [0]+[round((l['a']+l['b'])/2+.25,2) for l in T['lines']]+[T['dur']-1]
    run([int(x*30) for x in ts],lambda n,b:I.append(Image.open(io.BytesIO(b)).resize((270,480))))
    c=9;s=Image.new('RGB',(c*270,-(-len(I)//c)*480));[s.paste(x,(i%c*270,i//c*480)) for i,x in enumerate(I)];s.save(f'{d}/sheet.jpg',quality=85)
else:
    k,m=int(sys.argv[3]),int(sys.argv[4]);a,b=N*k//m,N*(k+1)//m
    ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {d}/p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
    run(range(a,b),lambda n,x:ff.stdin.write(x));ff.stdin.close()
    if ff.wait()==0: os.rename(f'{d}/p{k}.tmp.mp4',f'{d}/p{k}.mp4')
