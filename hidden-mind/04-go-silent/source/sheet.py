import sys,json
from scenes import *
TL=json.load(open('tl.json')); W,H=(1920,1080) if sys.argv[1]=='h' else (1080,1920); T=[]
for n in map(int,sys.argv[2]):
    X=TL[n-1]; st=[X['sent'][i]['s'] for i,_ in SC[n]]+[X['d']]
    for j,(i,f) in enumerate(SC[n]):
        d=st[j+1]-st[j]
        for u in ((.88,) if len(sys.argv)<4 else (.45,.95)):
            k=S(W,H); k.t=d*u; f(k,d*u); k.tag(); k.sf.flush(); a_=np.frombuffer(k.sf.get_data(),np.uint8).reshape(H,k.sf.get_stride()//4,4)[:,:W,[2,1,0]]; im=Image.fromarray(a_.copy()).resize((480,270) if W>H else (216,384)); ImageDraw.Draw(im).text((6,im.height-22),f'{n}.{i}',font=font('Black',18),fill=(255,255,0)); T.append(im)
c=4 if W>H else 9; w,h=T[0].size; o=Image.new('RGB',(c*w,((len(T)-1)//c+1)*h)); [o.paste(x,((i%c)*w,(i//c)*h)) for i,x in enumerate(T)]; o.save(sys.argv[1]+sys.argv[2]+'.jpg',quality=88)
