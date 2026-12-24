import sys,json
from stories import *
TL=json.load(open('tl.json')); T=[]
for n in map(int,sys.argv[2:]):
    X=TL[n-1]; st=[X['sent'][i]['s'] for i,_ in SCN[n]]+[X['d']]
    for j,(i,f) in enumerate(SCN[n]):
        d=st[j+1]-st[j]; k=S(1080,1920); k.t=d*.9
        try: f(k,d*.9)
        except Exception as e: print(n,i,repr(e))
        k.tag(); k.sf.flush(); a=np.frombuffer(k.sf.get_data(),np.uint8).reshape(1920,k.sf.get_stride()//4,4)[:,:1080,[2,1,0]]; im=Image.fromarray(a.copy()).resize((216,384)); ImageDraw.Draw(im).text((6,360),f'{n}.{i}',font=font('Black',18),fill=(255,255,0)); T.append(im)
c=11; o=Image.new('RGB',(c*216,((len(T)-1)//c+1)*384)); [o.paste(x,((i%c)*216,(i//c)*384)) for i,x in enumerate(T)]; o.save(sys.argv[1]+'.jpg',quality=86)
