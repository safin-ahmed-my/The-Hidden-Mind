import math,random,os
from playwright.sync_api import sync_playwright as P
G='#f6b93b'
def head(x,y,s=1,rot=0,look=(0,0),lid=.45,mouth='flat',tear=False,phone=False):
    lx,ly=look
    def eye(ex,sg): return f'''<g transform="translate({ex} -8)"><clipPath id="e{ex}{x}"><ellipse rx="33" ry="36"/></clipPath><ellipse rx="33" ry="36" fill="#fffaf0"/><g clip-path="url(#e{ex}{x})"><circle cx="{lx*13}" cy="{8+ly*12}" r="17" fill="#26121c"/><circle cx="{lx*13+6}" cy="{1+ly*12}" r="5" fill="#fff"/><path d="M-50-60h100v{60-36+72*lid}q-50 {10} -100 0z" fill="#e39a26"/></g><ellipse rx="33" ry="36" fill="none" stroke="#3a1522" stroke-width="6"/><path d="M-30 {-50 if sg>0 else -68}q30 {-16 if sg>0 else -2} 60 {-18 if sg>0 else 18}" stroke="#3a1522" stroke-width="10" fill="none" stroke-linecap="round"/></g>'''
    m={'flat':'M-20 62q20-6 42 0','sad':'M-22 72q22-24 46 0','smile':'M-24 58q24 26 50 0'}[mouth]
    t='<path d="M-62 40q-16 26 0 34 16-8 0-34z" fill="#a9ddff"/>' if tear else ''
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0-96C-34-186-196-182-190-30-186 74-84 130 0 178 84 130 186 74 190-30 196-182 34-186 0-96Z" fill="url(#hg)" stroke="#3a1522" stroke-width="9" stroke-linejoin="round"/><path d="M-150-50q0-66 58-74" stroke="#fff3cf" stroke-width="15" fill="none" stroke-linecap="round" opacity=".8"/><path d="M150 20q-30 70-120 118" stroke="#b86a14" stroke-width="22" fill="none" stroke-linecap="round" opacity=".28"/>{eye(-56,1)}{eye(56,-1)}<path d="{m}" stroke="#3a1522" stroke-width="8" fill="none" stroke-linecap="round"/>{t}</g>'''
K='stroke="#1d0a14" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
def limb(d,c,w): return f'<path d="{d}" fill="none" stroke="#1d0a14" stroke-width="{w+16}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def key(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})" fill="{G}"><circle r="13" cy="-8"/><path d="M-7 0h14l8 30h-30z"/></g>'
def shoe(x,y,f=1): return f'<g transform="translate({x} {y}) scale({f} 1)"><path d="M-34-40h50q10 26 62 34 26 6 24 34h-136z" fill="#f3ead9" {K}/><path d="M-34 16h136v16h-136z" fill="#c9485f" {K}/></g>'
def sit(x,y,s=1,phone=False,h={}):
    hood='#8c2447'
    r=f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="60" cy="392" rx="330" ry="30" fill="#000" opacity=".4"/>'
    r+=f'<path d="M-130 80q-70 150-50 300h230q50-150 10-300z" fill="{hood}" {K}/>'
    r+=limb('M20 340L150 150 205 360','#2d3560',74)
    r+=limb('M-60 350L70 170 100 365','#39447a',78)
    r+=shoe(75,368)+shoe(190,364)
    if phone: r+=limb('M-110 150Q-90 290 40 230',hood,62)+f'<circle cx="60" cy="222" r="36" fill="{G}" {K}/><circle cx="75" cy="170" r="190" fill="url(#ph)"/><rect x="40" y="112" width="74" height="126" rx="12" fill="#11131c" transform="rotate(10 75 170)" {K}/>'
    else: r+=limb('M-110 150Q-80 280 80 215L150 200',hood,62)+f'<circle cx="172" cy="196" r="36" fill="{G}" {K}/>'
    r+=f'<path d="M-140 96q90 66 190 0l-14-44h-160z" fill="#a62e57" {K}/>'+key(-62,190)
    return r+head(-40,-90,.98,**h)+'</g>'
def stand(x,y,s=1,extra='',arm='',h={}):
    hood='#8c2447'
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="612" rx="210" ry="26" fill="#000" opacity=".4"/>'+limb('M-48 380V575','#39447a',76)+limb('M52 380V575','#2d3560',76)+shoe(-58,580)+shoe(46,580)+f'<path d="M-120 90q-34 170-14 330h268q20-160-14-330z" fill="{hood}" {K}/><path d="M-66 280h132l20 80h-172z" fill="#7a1d3c" {K}/>'+key(0,190)+extra+arm+f'<path d="M-104 100q104 70 208 0l-16-46h-176z" fill="#a62e57" {K}/>'+head(0,-86,1,**h)+'</g>'
def text(lines,y,x=540,size=92,anchor='middle'):
    o=''
    for i,(t,c) in enumerate(lines): o+=f'<text x="{x}" y="{y+i*size*1.32}" text-anchor="{anchor}" font-family="A" font-size="{size}" fill="{c}" style="paint-order:stroke" stroke="#0008" stroke-width="8">{t.replace("।","<tspan dx=%s>।</tspan>"%chr(39)+"")if 0 else t.replace("।",D)}</text>'
    return o
D='<tspan dx="-20">।</tspan>'
W,Y='#fff4df','#ffc94d'
def base(bg,body,txt,seed=1):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">{''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in bg)}</linearGradient><linearGradient id="hg" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#ffd978"/><stop offset=".55" stop-color="{G}"/><stop offset="1" stop-color="#dd8a22"/></linearGradient><radialGradient id="ph"><stop offset="0" stop-color="#a8dcff" stop-opacity=".6"/><stop offset="1" stop-color="#a8dcff" stop-opacity="0"/></radialGradient><radialGradient id="lamp"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".75"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient><radialGradient id="v" r=".8"><stop offset=".5" stop-opacity="0"/><stop offset="1" stop-opacity=".6"/></radialGradient><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .5 0"/></filter></defs><rect width="1080" height="1350" fill="url(#bg)"/>{body}<rect width="1080" height="1350" fill="url(#v)"/><rect width="1080" height="1350" filter="url(#n)" opacity=".07"/>{txt}<text x="540" y="1300" text-anchor="middle" font-family="B" font-size="38" fill="#ffe2a3" opacity=".95">মনের গোপন কথা</text><path d="M440 1316h200" stroke="{G}" stroke-width="3"/></svg>'''
R=random.Random(4)
stars=''.join(f'<circle cx="{R.random()*1080:.0f}" cy="{R.random()*700:.0f}" r="{1+R.random()*2.6:.1f}" fill="#fff" opacity="{.3+R.random()*.6:.2f}"/>' for _ in range(90))
rain=''.join(f'<path d="M{a:.0f} {b:.0f}l-14 60" stroke="#b8d6ff" stroke-width="3" opacity=".35"/>' for a,b in [(R.random()*1140,R.random()*1300) for _ in range(120)])
def city(y,c,l=True):
    o='';x=-10
    while x<1090:
        w=R.randint(70,150);h=R.randint(90,320);o+=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h+400}" fill="{c}"/>'
        if l:
            for i in range(x+14,x+w-20,28):
                for j in range(y-h+20,y-10,40):
                    if R.random()<.3:o+=f'<rect x="{i}" y="{j}" width="12" height="18" fill="#ffcf7a" opacity=".75"/>'
        x+=w+4
    return o
S={}

def mir(cx,g): return f'<g transform="translate({2*cx} 0) scale(-1 1)">{g}</g>'
def recol(g): return g.replace('#8c2447','#1f7a72').replace('#a62e57','#2fa094').replace('#7a1d3c','#175e58')
floor=lambda c:f'<rect y="1130" width="1080" height="220" fill="{c}"/><path d="M0 1130h1080" stroke="#0b0620" stroke-width="8"/>'
cal=f'<g transform="translate(790 640) rotate(4)"><rect x="-130" y="-120" width="260" height="290" rx="14" fill="#fff4df" {K}/><path d="M-130-40v-66q0-14 14-14h232q14 0 14 14v66z" fill="#c9485f" {K}/><circle cx="-60" cy="-120" r="11" fill="#1d0a14"/><circle cx="60" cy="-120" r="11" fill="#1d0a14"/><text y="-60" text-anchor="middle" font-family="B" font-size="46" fill="#fff4df">জানুয়ারি</text><text y="120" text-anchor="middle" font-family="B" font-size="170" fill="#3a1522">১</text></g>'
S['1-bari-fera']=base([(0,'#10183f'),(1,'#4a2c66')],stars+cal+floor('#241539')+sit(330,850,.95,h=dict(look=(.9,-.3),lid=.38,mouth='sad',rot=4))+'<g transform="translate(860 1010)"><path d="M-46-110v-70h92v70" fill="none" stroke="#1d0a14" stroke-width="16"/><rect x="-100" y="-110" width="200" height="230" rx="22" fill="#2f8f83" '+K+'/><path d="M-100-40h200M-100 60h200" stroke="#1d0a14" stroke-width="7"/></g>',text([('নতুন বছর এসে গেছে।',W),('বাড়ি ফেরার দিনটা আসেনি।',Y)],180,size=88))
note='<g transform="translate(168 215) rotate(-14)"><rect x="-10" y="-52" width="150" height="74" rx="6" fill="#7fb58a" '+K+'/><circle cx="65" cy="-15" r="20" fill="#cfe8cf" stroke="#1d0a14" stroke-width="5"/></g>'
S['2-baba']=base([(0,'#2b1a20'),(1,'#7a4a30')],'<circle cx="760" cy="640" r="420" fill="url(#lamp)" opacity=".8"/><rect x="640" y="470" width="330" height="300" rx="10" fill="#ffd98f" stroke="#1d0a14" stroke-width="14"/><path d="M805 470v300M640 620h330" stroke="#1d0a14" stroke-width="10"/>'+floor('#3a2018')+recol(stand(430,660,.88,arm=note+limb('M100 150Q150 240 176 214','#8c2447',60)+f'<circle cx="180" cy="212" r="34" fill="{G}" {K}/>'+limb('M-104 150Q-160 260-130 340','#8c2447',60)+f'<circle cx="-128" cy="352" r="34" fill="{G}" {K}/><path d="M-90 400l44 6-6 46-42-6z" fill="#c79a5a" {K}/>',h=dict(look=(.8,.3),lid=.35,mouth='smile')))+'<g transform="translate(430 584) scale(.88)"><path d="M0 40q-22-16-52 8-12 10-26 4 8 26 36 22 26-4 42-18 16 14 42 18 28 4 36-22-14 6-26-4-30-24-52-8z" fill="#4a3540"/></g>',text([('বাবা বলে, "টাকা লাগবে?"',W),('নিজের লাগবে, সেটা বলে না।',Y)],180,size=86))
steam=''.join(f'<path d="M{x} 905q-24-34 0-66t0-66" stroke="#fff" stroke-width="9" fill="none" opacity=".35" stroke-linecap="round"/>' for x in (490,540,590))
S['3-bhat']=base([(0,'#17263a'),(1,'#3f5360')],'<circle cx="540" cy="520" r="430" fill="url(#lamp)" opacity=".7"/>'+stand(540,700,.86,h=dict(look=(0,.95),lid=.45,mouth='sad',tear=True))+f'<rect x="60" y="1010" width="960" height="360" fill="#5a3426" {K}/><rect x="30" y="980" width="1020" height="52" rx="12" fill="#7a4a34" {K}/><circle cx="330" cy="960" r="34" fill="{G}" {K}/><circle cx="750" cy="960" r="34" fill="{G}" {K}/>'+f'<path d="M430 938q10-74 110-78 100 4 110 78z" fill="#fffaf0" {K}/><path d="M390 936h300q-10 48-80 50h-140q-70-2-80-50z" fill="#c9d6dc" {K}/><path d="M840 880h72l-10 100h-52z" fill="#a9ddff" opacity=".85" {K}/>'+steam,text([('প্রবাসে পেট ভরে খাই।',W),('মায়ের হাতেরটা পাই না।',Y)],170,size=94))
S['4-dui-phone']=base([(0,'#2a1438'),(1,'#54254a')],'<rect x="390" y="500" width="300" height="230" rx="10" fill="#1a2350" stroke="#1d0a14" stroke-width="14"/><circle cx="600" cy="585" r="36" fill="#fff0c4"/><path d="M540 500v230" stroke="#1d0a14" stroke-width="10"/>'+floor('#2a1230')+mir(300,sit(280,900,.74,phone=True,h=dict(look=(.8,.9),lid=.42,mouth='flat')))+recol(sit(790,900,.74,phone=True,h=dict(look=(.8,.9),lid=.42,mouth='sad'))),text([('একই ঘর, দুইটা ফোন।',W),('মাঝখানে হাজার মাইল।',Y)],180,size=96))
S['5-shokto']=base([(0,'#0f2a33'),(1,'#234a50')],'<rect x="640" y="400" width="330" height="700" rx="160" fill="#8fc0c4" opacity=".25" stroke="#1d0a14" stroke-width="16"/>'+floor('#12303a')+'<clipPath id="mr"><rect x="650" y="410" width="310" height="680" rx="150"/></clipPath><g clip-path="url(#mr)" opacity=".75">'+stand(805,740,.62,h=dict(look=(-.4,.7),lid=.5,mouth='sad',tear=True))+'</g>'+stand(330,680,.86,h=dict(look=(.7,-.1),lid=.2,mouth='smile'),arm=limb('M104 150Q170 250 128 330','#8c2447',60)+limb('M-104 150Q-160 260-130 340','#8c2447',60)+f'<circle cx="126" cy="344" r="34" fill="{G}" {K}/><circle cx="-128" cy="352" r="34" fill="{G}" {K}/>'),text([('সবাই জানে, আমি শক্ত।',W),('আয়নাটা অন্য কথা জানে।',Y)],170,size=92))
S['6-ghum']=base([(0,'#070b24'),(1,'#1f2350')],stars+'<circle cx="850" cy="520" r="78" fill="#fff0c4"/><circle cx="818" cy="500" r="70" fill="#0d1230"/>'+f'<rect x="60" y="700" width="60" height="520" rx="20" fill="#5a3426" {K}/><rect x="960" y="880" width="60" height="340" rx="20" fill="#5a3426" {K}/><rect x="110" y="1010" width="860" height="150" rx="20" fill="#6d7bb8" {K}/><rect x="130" y="890" width="270" height="140" rx="60" fill="#fff4df" {K}/>'+head(330,860,.92,rot=-12,look=(.5,-.8),lid=.15,mouth='flat')+f'<path d="M400 1010q30-110 170-100 180-30 390 60v110q0 20-20 20h-540z" fill="#c9485f" {K}/><path d="M470 1100q10-90 60-150M700 1100q0-90 40-160" stroke="#8c2447" stroke-width="10" fill="none"/>',text([('রাতে ঘুম আসে না।',W),('পুরোনো কথাগুলো আসে।',Y)],180,size=98))

crowd=''.join(f'<g opacity="{o}">'+recol(head(x,y,sc,look=(-.9,0),lid=.5,mouth='flat')).replace('url(#hg)','#6d7390').replace('#e39a26','#565b75').replace('#b86a14','#3a3f57').replace('#fff3cf','#9aa0bd')+'</g>' for x,y,sc,o in [(150,700,.62,.7),(400,690,.62,.7),(655,700,.62,.7),(910,690,.62,.7),(60,880,.8,1),(330,890,.8,1),(800,890,.8,1),(1040,880,.8,1)])
S['7-bhir']=base([(0,'#1a1a2e'),(1,'#4a3550')],crowd+'<circle cx="565" cy="840" r="330" fill="url(#lamp)" opacity=".7"/>'+stand(565,865,.95,h=dict(look=(.5,-.5),lid=.1,mouth='flat',rot=5))+f'<text x="760" y="740" font-family="A" font-size="190" fill="{G}" stroke="#1d0a14" stroke-width="14" style="paint-order:stroke">?</text>',text([('ভিড়ে মিশে গেলে মানুষ',W),('নিজের প্রশ্নটা ভুলে যায়।',Y)],180,size=92))
pawn=lambda x,y,s,c:f'<g transform="translate({x} {y}) scale({s})" fill="{c}" {K}><path d="M-50-40q-10-110-22-150h144q-12 40-22 150z"/><path d="M-90 0q0-44 40-44h100q40 0 40 44z"/><circle cy="-226" r="62"/></g>'
king=f'<g transform="translate(800 1120) scale(1.15)" fill="#f3ead9" {K}><path d="M-96-470l48 60 48-90 48 90 48-60-40 190h-112z"/><circle cy="-506" r="16"/><circle cx="-98" cy="-478" r="13"/><circle cx="98" cy="-478" r="13"/><path d="M-56-280h112l26 230h-164z"/><path d="M-110 0q0-54 50-54h120q50 0 50 54z"/></g>'
S['8-chaal']=base([(0,'#10261f'),(1,'#2c4a34')],'<circle cx="800" cy="760" r="430" fill="url(#lamp)" opacity=".6"/>'+floor('#13251c')+''.join(f'<path d="M{x} 1130h120l{(x-480)*.25:.0f} 220h-{140}z" fill="#f3ead9" opacity=".13"/>' for x in range(0,1080,240))+king+pawn(1000,1200,.62,'#c9485f')+sit(330,850,.95,h=dict(look=(.9,.1),lid=.3,mouth='smile',rot=3)),text([('সব পরিকল্পনা বলে দিও না।',W),('কিছু কথা কাজই বলুক।',Y)],180,size=90))
css='<meta charset="utf-8"><style>@font-face{font-family:A;src:url(atma/package/600SemiBold/Atma_600SemiBold.ttf)}@font-face{font-family:B;src:url(../work/bd/package/700Bold/BalooDa2_700Bold.ttf)}body{margin:0}svg{display:block}</style>'
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('t.html','w').write(css+v);g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
        print(k,[round(x) for x in g.evaluate("[...document.querySelectorAll('text')].map(t=>t.getBBox().width)")]);g.screenshot(path='2027-01-01/'+k+'.jpg',type='jpeg',quality=93)
    b.close()
