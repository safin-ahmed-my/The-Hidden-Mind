# picture posts for The Hidden Mind: own keyhole character + handwritten line, 1440x1800 (4:5)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2,random,math
W,H=1440,1800; F=lambda n,s:ImageFont.truetype(f'f/{n}.ttf',s)
CR=(255,246,224); GO=(255,205,92)
def kaki(im,y=H-74,col=CR):
    d=ImageDraw.Draw(im,'RGBA'); f=F('Mali-Medium',38); t='The Hidden Mind'; w=d.textlength(t,font=f); x=(W-w)/2+20
    d.text((x,y),t,font=f,fill=col+(225,),anchor='lm'); kx=x-34; d.ellipse((kx-10,y-17,kx+10,y+3),fill=GO+(255,)); d.polygon([(kx-4,y-2),(kx+4,y-2),(kx+7,y+17),(kx-7,y+17)],fill=GO+(255,))
def dasar(n,cx=.5,cy=.5):
    a=Image.open(f'b{n}.webp').convert('RGB'); w,h=a.size; hh=int(w*H/W); t=int((h-hh)*cy); return a.crop((0,t,w,t+hh)).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
def gambar(n,out,L,x,y,sz,dark=(),al='mm',fix=None):
    """L = lines; a line starting with * is in the accent colour"""
    im=dasar(n); im=fix(im) if fix else im; a=np.asarray(im).astype(np.float32); Y,X=np.mgrid[0:H,0:W]
    for (dx,dy,rx,ry,k) in dark: m=np.exp(-(((X-dx)/rx)**2+((Y-dy)/ry)**2)**1.4); a*=(1-k*m)[...,None]
    im=Image.fromarray(a.clip(0,255).astype(np.uint8)); f=F('Mali-SemiBold',sz); sh=Image.new('RGBA',(W,H)); s=ImageDraw.Draw(sh); lay=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(lay); lh=sz*1.36
    for i,l in enumerate(L):
        c=GO if l.startswith('*') else CR; l=l.lstrip('*'); yy=y+i*lh; assert d.textbbox((x,yy),l,font=f,anchor=al)[2]<W-50 and d.textbbox((x,yy),l,font=f,anchor=al)[0]>50,(out,l,d.textbbox((x,yy),l,font=f,anchor=al)); s.text((x+3,yy+5),l,font=f,fill=(0,0,0,190),anchor=al); d.text((x,yy),l,font=f,fill=c+(255,),anchor=al)
    im=im.convert('RGBA'); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(lay); kaki(im); im.convert('RGB').save(out,quality=94,subsampling=0); print(out)
def telinga(im):
    """remove the small bump on the head (bed picture)"""
    a=np.asarray(im)[...,::-1].copy(); m=np.zeros(a.shape[:2],np.uint8); cv2.circle(m,(690,868),66,255,-1); hm=np.zeros_like(m); cv2.ellipse(hm,(499,996),(217,229),0,0,360,255,-1); m[hm>0]=0; hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); hood=cv2.dilate(((hs[...,0]<32)&(hs[...,1]>90)&(hs[...,2]>45)).astype(np.uint8),np.ones((7,7))); m[(hood>0)|(np.mgrid[0:H,0:W][0]>912)]=0
    bg=np.array(a[830:850,775:800].reshape(-1,3).mean(0)); f=cv2.GaussianBlur(m,(0,0),2.5)[...,None]/255.; f=np.where(hm[...,None]>0,0,f)
    return Image.fromarray((a*(1-f)+bg*f).astype(np.uint8)[...,::-1])
# ---- notebook pages
def nota(out,tj,B,nt,seed=1,meja=((58,40,30),(96,66,46))):
    """tj title lines, B = [(text, highlight colour or None)], nt = small pen note"""
    R=np.random.RandomState(seed); S=2; w,h=1120*S//2*1,1480*S//2*1; w,h=1160,1520
    base=np.zeros((H,W,3),np.float32); yy,xx=np.mgrid[0:H,0:W]; g=(np.sin(yy/23+np.sin(xx/260)*2.2+R.rand()*6)*.5+.5)*.35+(cv2.GaussianBlur(R.randn(H,W).astype(np.float32),(0,0),sigmaX=60,sigmaY=1.4)*9+.5).clip(0,1)*.65
    for c in range(3): base[...,c]=meja[0][c]+(meja[1][c]-meja[0][c])*g
    for px in range(0,H,360): base[max(0,px-3):px+3]*=.55
    im=Image.fromarray(base.clip(0,255).astype(np.uint8)).convert('RGBA')
    p=Image.new('RGBA',(w,h),(250,244,230,255)); n=cv2.GaussianBlur(R.randn(h,w).astype(np.float32),(0,0),1.2)*5+cv2.GaussianBlur(R.randn(h//8,w//8).astype(np.float32),(0,0),5).repeat(8,0).repeat(8,1)[:h,:w]*22; a=np.asarray(p).astype(np.float32).copy(); a[:n.shape[0],:n.shape[1],:3]+=n[...,None]; sp=np.linspace(0,1,w); a[...,:3]*=(1-.34*np.exp(-sp/.045))[None,:,None]; p=Image.fromarray(a.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(p,'RGBA')
    for y in range(250,h-40,88): d.line((70,y+22,w-50,y+22),fill=(120,150,190,70),width=2)
    d.line((132,40,132,h-30),fill=(214,96,90,110),width=3); f=F('Mali-SemiBold',74); fb=F('Kalam-Regular',70); INK=(34,44,84)
    y=118
    for l in tj: d.text((166,y),l,font=f,fill=(24,26,38),anchor='lm'); assert d.textlength(l,font=f)<w-200,l; y+=94
    y=max(y+20,250+88*2-16) if len(tj)<3 else y+20; y=250+88*math.ceil((y-250)/88)+2
    for t,hl in B:
        if t:
            tw=d.textlength(t,font=fb); assert tw<w-178,(t,tw)
            if hl: q=[(160+i*(tw+22)/12,y-36+R.uniform(-4,4)) for i in range(13)]+[(160+i*(tw+22)/12,y+33+R.uniform(-4,4)) for i in range(12,-1,-1)]; h_=Image.new('RGBA',p.size); ImageDraw.Draw(h_).polygon(q,fill=hl+(150,)); p.alpha_composite(h_.filter(ImageFilter.GaussianBlur(1.2))); d=ImageDraw.Draw(p,'RGBA')
            d.text((168,y+4),t,font=fb,fill=INK,anchor='lm')
        y+=88
    if nt:
        y+=30; P=[(w-430+i*7,y+10+90*math.sin(i*.09)-i*3.4) for i in range(26)]; o=Image.new('RGBA',(700,160)); od=ImageDraw.Draw(o); od.text((6,60),nt,font=F('Kalam-Bold',64),fill=(206,58,48,255),anchor='lm'); wt=od.textlength(nt,font=F('Kalam-Bold',64)); od.line([(8+i*wt/20,108+4*math.sin(i*1.1)) for i in range(21)],fill=(206,58,48,255),width=5,joint='curve'); o=o.rotate(5,expand=1,resample=Image.BICUBIC); p.alpha_composite(o,(int(w-wt-120),int(min(y-20,h-230))))
    sd=Image.new('RGBA',(W,H)); q=p.rotate(-1.6,expand=1,resample=Image.BICUBIC); ox,oy=(W-q.width)//2,96; al=q.split()[3]; k=Image.new('RGBA',q.size,(0,0,0,170)); k.putalpha(al.point(lambda v:int(v*.66))); 
    for dx,dy,b in ((26,34,26),(8,10,6)): z=Image.new('RGBA',(W,H)); z.paste(k,(ox+dx,oy+dy)); im.alpha_composite(z.filter(ImageFilter.GaussianBlur(b)))
    for i in (2,1): e=Image.new('RGBA',q.size,(226,218,200,255)); e.putalpha(al); im.alpha_composite(e,(ox+i*5,oy+i*5))
    im.alpha_composite(q,(ox,oy)); b=np.asarray(im.convert('RGB')).astype(np.float32); v=1.06-.42*(((xx-W*.36)/W)**2+((yy-H*.30)/H)**2)/.62; b*=v.clip(.45,1.1)[...,None]; b*=np.array([1.03,1.0,.93])
    # leaf shadow for a window-light feeling
    im=Image.fromarray(b.clip(0,255).astype(np.uint8)).convert('RGBA'); kaki(im); im.convert('RGB').save(out,quality=94,subsampling=0); print(out)
if __name__=='__main__':
    gambar(1,'g01_ms.jpg',['Semua orang tanya,','"Dah makan?"','Tak ada yang tanya,','*makan dengan siapa.'],955,250,72)
    gambar(2,'g02_en.jpg',['I say "I\'m fine"','so often,','my mouth does it','*without me.'],1010,255,74,dark=[(960,330,620,420,.72),(300,100,700,240,.45)])
    gambar(3,'g03_ms.jpg',['Taip panjang-panjang.','Baca semula. Padam.','*Hantar "okay".'],W/2+60,300,82,fix=telinga)
    gambar(4,'g04_en.jpg',["I don't need advice.",'Just sit here with me','*until the machine stops.'],930,260,70,dark=[(960,300,520,330,.35)])
    gambar(5,'g05_ms.jpg',['Mak tak cakap','dia rindu.','Dia cuma tanya,','*"Bila nak balik?"'],985,290,76,dark=[(985,430,520,420,.42)])
    gambar(6,'g06_en.jpg',['The quiet ones','saw it too.','They just',"*didn't say anything."],985,270,74,dark=[(985,420,500,360,.35)])
    gambar(7,'g07_ms.jpg',['Yang paling kuat','dalam rumah pun','nak juga ditanya,','*"Awak dah rehat?"'],880,215,74)
    Y=(255,232,92); P=(255,178,196); G=(178,236,150)
    nota('g08_en.jpg',['Things that sound','like "I love you"'],[('"Text me when you get home."',None),('"I saved you the last piece."',Y),('"Take my jacket, I\'m not cold."',None),('"I was going that way anyway."',None),('"Did you eat?"',Y),('',None),('He was cold.',None),('He was not going that way.',P)],'send it to them',3)
    nota('g09_ms.jpg',['Ayah tak pernah cakap','"Ayah sayang kamu."'],[('Dia cakap:',None),('"Tayar kereta dah tengok?"',None),('"Duit cukup lagi tak?"',Y),('"Dah sampai, beritahu."',None),('"Jangan balik lewat sangat."',None),('',None),('Rupa-rupanya itulah ayatnya.',G),('Kita saja lambat faham.',None)],'telefon ayah',5)
    nota('g10_en.jpg',['I read my old notebook','last night.'],[('Half of the things',None),('I was so afraid of',None),('never happened.',Y),('',None),('The other half did happen.',None),('And I am still here,',None),('making tea.',P)],'keep this page',8)
