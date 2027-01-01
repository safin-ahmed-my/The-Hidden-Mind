import json,sys,subprocess,os
from playwright.sync_api import sync_playwright as P
run=lambda c:subprocess.run(c,shell=True,capture_output=True,text=True).stdout.strip()
dur=lambda f:float(run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}'))
ST=[('baba','v/baba'),('kichuna','v/kichuna'),('bhir','v/bhir'),('cha','cha')]
CD=2.3;TL=[];t=0;T={}
TL.append(('in',0,dur('in.wav')+1.0));t=TL[-1][2]
for i,(k,p) in enumerate(ST):
    T[k]=json.load(open(p+'/timing.json'));T[k]['dur']=round(T[k]['lines'][-1]['b']+1.0,2)
    TL.append((f'c{i+1}',t,CD));t+=CD;TL.append((k,t,T[k]['dur']));t+=T[k]['dur']
TL.append(('out',t,dur('out.wav')+2.2));TOT=t+TL[-1][2]
FS=json.load(open('bd/../w_font.json')) if 0 else '<style>'+open('v/../v/baba.html').read().split('<style>')[1].split('</style>')[0]+'</style>'
def page(k):
    lib='../work/anim.js' if k=='cha' else '../v/lib.js'
    h=f'<meta charset="utf-8">{FS}<i class="p" style="font-family:B">ক</i><i class="p" style="font-family:H">ক</i><i class="p" style="font-family:HB">ক</i><svg id="s" width="1920" height="1080" viewBox="0 0 1920 1080"></svg><script src="{lib}"></script>'
    if k in('baba','kichuna','bhir'): h+=f'<script src="../v/{k}/v.js"></script>'
    open(f'{k}.html','w').write(h+'<script src="wide.js"></script>')
def call(k,base):
    if k in('in','out'): return f'n=>listw(n,{base},{[x for x in TL if x[0]==k][0][2]},{int(k=="out")})'
    if k[0]=='c' and k[1:].isdigit(): return f'n=>cardw(n,{k[1:]},{base},{CD})'
    i=[x[0] for x in ST].index(k)+1
    return f'n=>framew(n,{i},{"S" if k=="cha" else "V"},{TOT},{base})'
def shots(k,base,fr,sink):
    page(k)
    with P() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']);g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',k,e));g.goto(f'file://{os.getcwd()}/{k}.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
        if k in T: g.evaluate('T=>{L=T.lines;DUR=T.dur}',T[k])
        g.evaluate('()=>{window.F='+call(k,base)+'}')
        for n in fr: g.evaluate('n=>{document.getElementById("s").innerHTML=F(n)}',n);sink(g.screenshot(type='jpeg',quality=92))
        b.close()
if sys.argv[1]=='still':
    from PIL import Image;import io;I=[]
    for k,b,d in TL:
        ts=[d*.6] if k not in T else [l['a']+(l['b']-l['a'])*.6 for l in T[k]['lines'][::4]]
        shots(k,b,[int(x*30) for x in ts],lambda x:I.append(Image.open(io.BytesIO(x)).resize((480,270))))
    c=5;s=Image.new('RGB',(c*480,-(-len(I)//c)*270));[s.paste(x,(i%c*480,i//c*270)) for i,x in enumerate(I)];s.save('sheet.jpg',quality=85);print(TOT,TL)
elif sys.argv[1]=='r':
    for k in sys.argv[2:]:
        _,b,d=[x for x in TL if x[0]==k][0];n0=round(b*30);n1=round((b+d)*30)
        ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        shots(k,b,range(n1-n0),lambda x:ff.stdin.write(x));ff.stdin.close();assert ff.wait()==0;os.rename(f'{k}.tmp.mp4',f'{k}.mp4');print(k,n1-n0,flush=True)
else: json.dump(dict(TL=TL,TOT=TOT),open('tl.json','w'));print(TOT)
