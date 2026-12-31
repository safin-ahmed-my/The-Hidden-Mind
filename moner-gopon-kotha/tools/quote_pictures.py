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
S['1-message']=base([(0,'#0f1536'),(1,'#2a2250')],f'''<rect x="620" y="560" width="330" height="400" rx="12" fill="#1d2a5e" stroke="#0b0f28" stroke-width="16"/><circle cx="840" cy="680" r="48" fill="#fff0c4"/><path d="M785 560v400M620 760h330" stroke="#0b0f28" stroke-width="12"/><rect y="1130" width="1080" height="220" fill="#1a1436"/><path d="M0 1130h1080" stroke="#0b0f28" stroke-width="8"/><rect x="60" y="820" width="70" height="330" fill="#47305e" stroke="#0b0f28" stroke-width="8"/>'''+sit(400,840,.95,phone=True,h=dict(look=(.8,.9),lid=.4,mouth='sad',rot=5)),text([('মেসেজটা লিখেছিলাম।',W),('তারপর মুছে দিয়েছি।',Y)],200,size=98))
S['2-kichu-na']=base([(0,'#2a1030'),(1,'#5a2340')],f'''<rect x="560" y="430" width="370" height="720" rx="8" fill="#ffcf7a" opacity=".9"/><circle cx="745" cy="800" r="520" fill="url(#lamp)"/><path d="M930 430l110 -50v830l-110-60z" fill="#7a3d2a" stroke="#1d0a14" stroke-width="9"/><circle cx="955" cy="800" r="12" fill="{G}"/><rect y="1150" width="1080" height="200" fill="#33142a"/><path d="M560 1150h370l120 200H440z" fill="#ffcf7a" opacity=".25"/>'''+sit(330,850,.95,h=dict(look=(-.8,.5),lid=.5,mouth='flat',rot=-4)),text([('আমি বললাম, "কিছু না।"',W),('তুমি বিশ্বাসও করে ফেললে।',Y)],180,size=88))
umb=f'<path d="M150 250V-330" stroke="#1d0a14" stroke-width="20"/><path d="M150 250V-330" stroke="#d9c7a8" stroke-width="8"/><path d="M-250-260q30-230 400-250 370 20 400 250-50-46-100 0-50-46-100 0-50-46-100 0-50-46-100 0-50-46-100 0-50-46-100 0-50-46-100 0-50-46-100 0z" fill="#c9485f" {K}/><path d="M150-510q-150 90-100 250M150-510q150 90 100 250" stroke="#1d0a14" stroke-width="6" fill="none"/>'
S['3-khoj']=base([(0,'#142338'),(1,'#34506a')],city(860,'#0f1b2c')+f'<rect y="1120" width="1080" height="230" fill="#1b2c40"/><ellipse cx="540" cy="1215" rx="420" ry="40" fill="#5f86a8" opacity=".3"/>'+rain+stand(500,700,.8,arm=umb+limb('M100 150Q190 250 150 180','#8c2447',60)+f'<circle cx="150" cy="172" r="36" fill="{G}" {K}/>'+limb('M-104 150Q-160 260-130 340','#8c2447',60)+f'<circle cx="-128" cy="352" r="34" fill="{G}" {K}/>',h=dict(look=(.6,.4),lid=.4,mouth='flat')),text([('যে সবার খোঁজ রাখে,',W),('তার খোঁজ কে রাখে?',Y)],130,size=96))
S['4-maa']=base([(0,'#1b2150'),(.6,'#7a3f6a'),(1,'#e08a5a')],city(1000,'#1a1638')+f'<g transform="translate(790 420) rotate(-14) scale(1.1)" fill="#f3ead9" opacity=".9"><path d="M-120 0q120-26 230-10 20 8 0 20-110 16-230-10zM-20-6l-50-70h26l80 68zM0 8l-40 60h24l70-62zM-112-4l-30-40h20l36 38z"/></g><rect y="1130" width="1080" height="220" fill="#2a1a3a"/>'+stand(420,680,.86,extra=f'<g transform="translate(270 470)"><path d="M-40-160v-110h80v110" fill="none" stroke="#1d0a14" stroke-width="16"/><rect x="-90" y="-160" width="180" height="280" rx="22" fill="#2f8f83" {K}/><path d="M-90-80h180M-90 40h180" stroke="#1d0a14" stroke-width="7"/><circle cx="-56" cy="130" r="16" fill="#1d0a14"/><circle cx="56" cy="130" r="16" fill="#1d0a14"/></g>',arm=limb('M104 150Q200 220 262 214','#8c2447',60)+f'<circle cx="266" cy="214" r="34" fill="{G}" {K}/>'+limb('M-104 160Q-250 180-186 10','#8c2447',60),h=dict(look=(-.5,-.2),lid=.35,mouth='sad',tear=True))+f'<g transform="translate(254 640)"><circle r="33" fill="{G}" {K}/><rect x="-6" y="-66" width="34" height="112" rx="9" fill="#11131c" {K}/></g>',text([('মা বলে, "ভালো আছি।"',W),('গলাটা বলে, "কবে আসবি?"',Y)],160,size=88))
S['5-rag']=base([(0,'#3b1226'),(1,'#1a0a18')],f'<rect y="1130" width="1080" height="220" fill="#240d1c"/><path d="M640 470h330v1000H640z" fill="#000" opacity="0"/><path d="M300 330l-170 820h700z" fill="url(#lamp)" opacity=".5"/><path d="M300 0v300" stroke="#0d0509" stroke-width="8"/><path d="M210 390q10-90 90-90t90 90z" fill="#c9485f" {K}/><g opacity=".55" transform="translate(800 830) scale(1.5)"><path d="M0-96C-34-186-196-182-190-30-186 74-84 130 0 178 84 130 186 74 190-30 196-182 34-186 0-96Z" fill="#0a0307"/><path d="M-6-90L30-30-20 20 24 80 0 170" stroke="#6b1c39" stroke-width="12" fill="none"/></g>'+sit(340,850,.95,h=dict(look=(.2,.7),lid=.42,mouth='sad',tear=True)),text([('আমার রাগটা দেখলে,',W),('কষ্টটা দেখলে না।',Y)],510,x=720,size=74))
fw=lambda x,y,c,r:''.join(f'<path d="M{x+math.cos(a)*r*.35:.0f} {y+math.sin(a)*r*.35:.0f}L{x+math.cos(a)*r:.0f} {y+math.sin(a)*r:.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/><circle cx="{x+math.cos(a)*r*1.12:.0f}" cy="{y+math.sin(a)*r*1.12:.0f}" r="5" fill="{c}"/>' for a in [i*math.pi/8 for i in range(16)])
S['6-notun-bochor']=base([(0,'#0c1033'),(1,'#3a2360')],stars+fw(860,560,'#ffc94d',120)+fw(660,690,'#ff7d9a',80)+fw(945,770,'#8fe0d0',70)+city(1060,'#15102e')+f'<rect y="1130" width="1080" height="220" fill="#2b1a3c"/><path d="M0 1130h1080" stroke="#0b0620" stroke-width="10"/>'+sit(360,850,.95,h=dict(look=(.9,-.7),lid=.12,mouth='smile',rot=6)),text([('এই বছর অনেক কিছু হারিয়েছি।',W),('তবু নিজেকে হারাইনি।',Y)],180,size=84))
css='<meta charset="utf-8"><style>@font-face{font-family:A;src:url(atma/package/600SemiBold/Atma_600SemiBold.ttf)}@font-face{font-family:B;src:url(../work/bd/package/700Bold/BalooDa2_700Bold.ttf)}body{margin:0}svg{display:block}</style>'
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('t.html','w').write(css+v);g.goto('file://'+os.getcwd()+'/t.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
        print(k,[round(x) for x in g.evaluate("[...document.querySelectorAll('text')].map(t=>t.getBBox().width)")]);g.screenshot(path=k+'.jpg',type='jpeg',quality=93)
    b.close()
