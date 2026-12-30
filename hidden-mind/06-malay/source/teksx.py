# texts per project and the Malay text layer
import os,sys
sys.path.insert(0,'../r'); import re
PJ=os.environ['PJ']; MS=PJ.endswith('m'); VN=PJ[:2]
import p6kit as K6, p6sc as S6, panjangx as PX, importlib
SM=S6 if VN=='p6' else importlib.import_module(VN+'sc')
NT_={('b',3)} if VN=='p6' else SM.NT; CNT_=set() if VN=='p6' else SM.CNT
CB={'long':'a','c1':'a','c2':'c','c3':'e','c4':'d','c5':'g'} if VN=='p6' else {'long':'a','c1':'a','c2':'c','c3':'d','c4':'e','c5':'f'}
if VN=='p8': CB={'c1':'a','c2':'a','c3':'d','c4':'a'}
LT_={('p6',1):{'b':('BAHAGIAN 1','Bulatan merah'),'c':('BAHAGIAN 2','Tiga saat'),'d':('BAHAGIAN 3','Psikologinya'),'e':('BAHAGIAN 4','Lima tabiat'),'f':('BAHAGIAN 5','Enam perkataan'),'g':('BAHAGIAN 6','Cara belajar'),'h':('PENUTUP','Syiling itu')},
('p7',0):{'b':('PART 1','The curtain'),'c':('PART 2','The mirror'),'d':('PART 3','The psychology'),'e':('PART 4','The line'),'f':('PART 5','Four small things'),'g':('THE END','The last paper')},
('p7',1):{'b':('BAHAGIAN 1','Di sebalik langsir'),'c':('BAHAGIAN 2','Cermin kereta'),'d':('BAHAGIAN 3','Psikologinya'),'e':('BAHAGIAN 4','Garisannya'),'f':('BAHAGIAN 5','Empat benda kecil'),'g':('PENUTUP','Kertas terakhir')}}.get((VN,int(MS)),{})
CV={'p6mlong':['DIA TAK PERNAH','JERIT BALIK.','APA DALAM','TANGAN DIA?'],'p6mc1':['DIA SEBUT','6 PERKATAAN.','SATU RUMAH','SENYAP'],'p6mc2':['3 SAAT','JADI','4 TAHUN'],'p6mc3':['5 TABIAT','ORANG TENANG'],'p6mc4':['MUKA BEKU','BUKAN TENANG'],'p6mc5':['SEBELUM AWAK','JERIT BALIK:','3 LANGKAH'],
'p7long':['HE IS HOME.','WHY IS HE STILL','IN THE CAR?'],'p7c1':['HE IS HOME.','WHY IS HE STILL','IN THE CAR?'],'p7c2':['SHE FOUND','212 PAPERS'],'p7c3':['WHY HE GOES','QUIET'],'p7c4':['3 SIGNS THE QUIET','IS NOW A WALL'],'p7c5':['HE IS QUIET?','DO THIS'],
'p7mlong':['DAH SAMPAI RUMAH.','KENAPA MASIH','DALAM KERETA?'],'p7mc1':['DAH SAMPAI RUMAH.','KENAPA MASIH','DALAM KERETA?'],'p7mc2':['DIA JUMPA','212 KERTAS'],'p7mc3':['KENAPA SUAMI','JADI SENYAP'],'p7mc4':['3 TANDA SENYAP','DAH JADI TEMBOK'],'p7mc5':['DIA SENYAP?','BUAT INI']}
EQ={'p6mlong':['SIAPA AWAK','NAK TELEFON?'],'p6mc1':['AWAK NAK','CAKAP APA?'],'p6mc2':['SIAPA AWAK','RINDU?'],'p6mc3':['TABIAT MANA','PALING SUSAH?'],'p6mc4':['MELETUP ATAU','TELAN?'],'p6mc5':['APA LAMPU','AMARAN AWAK?'],
'p7long':['WHAT IS ON','YOUR PAPER?'],'p7c1':['WHAT WOULD','YOU WRITE?'],'p7c2':['WHAT DID YOU','NEVER SAY?'],'p7c3':['WHERE IS YOUR','QUIET PLACE?'],'p7c4':['WHICH SIGN','DO YOU SEE?'],'p7c5':['TALK, OR','QUIET?'],
'p7mlong':['APA DI ATAS','KERTAS AWAK?'],'p7mc1':['AWAK NAK','TULIS APA?'],'p7mc2':['APA AWAK TAK','PERNAH CAKAP?'],'p7mc3':['DI MANA TEMPAT','SENYAP AWAK?'],'p7mc4':['TANDA MANA','AWAK NAMPAK?'],'p7mc5':['NAK CAKAP,','ATAU SENYAP?']}
TR={'EVERYBODY':'SEMUA ORANG','IS WAITING':'MENUNGGU','6 BREATHS':'6 NAFAS','6 WORDS':'6 PERKATAAN','IT COST HIM':'HARGANYA','4 YEARS':'4 TAHUN','THE BROTHER':'ABANGNYA','"NOTHING':'"TAK ADA','TOUCHES HIM"':'PERASAAN"','So calm!':'Tenangnya!','He feels nothing.':'Dia tak rasa apa-apa.','He insulted you!':'Dia hina awak!',"Don't you feel anything?":'Awak tak rasa apa-apa ke?','A DEEP':'BULATAN','RED CIRCLE':'MERAH','HE WAS HOLDING':'DIA GENGGAM','A COIN':'SYILING','THEY FEEL':'MEREKA RASA','EVERYTHING':'SEMUANYA',
'THE':'DULU DIA','OPPOSITE':'TERBALIK','9 YEARS':'9 TAHUN','AGO':'LALU','SOMETHING':'BENDA','VERY SMALL':'KECIL SAJA','You ALWAYS do this!':'Kau SELALU macam ini!','And you NEVER listen!':'Kau TAK PERNAH dengar!','ALWAYS':'SELALU','NEVER':'TAK PERNAH','I wish you were not my brother.':'Aku harap kau bukan abang aku.','3 SECONDS':'3 SAAT','3 sec':'3 saat','"I OWE YOU':'"AKU TAK','NOTHING"':'HUTANG"','4 YEARS OF':'4 TAHUN','SILENCE':'SENYAP','YEAR':'TAHUN','4 years':'4 tahun','HE KEPT':'DIA SIMPAN','THE COIN':'SYILING ITU',
'PSYCHOLOGY':'PSIKOLOGI','ONLY WORDS':'CUMA KATA-KATA','YOU!':'KAU!','WRONG!':'SALAH!','ALWAYS!':'SELALU!','THERE IS':'HARIMAU','NO TIGER':'TAK ADA','FLOODING':'BANJIR EMOSI','ABOVE 100':'LEBIH 100','YOU STOP HEARING':'TAK DENGAR LAGI','EXPLODE':'MELETUP','OR SWALLOW':'ATAU TELAN','LOOKS CALM.':'NAMPAK TENANG.','IS NOT CALM.':'BUKAN TENANG.','THEIR PARTNER':'ORANG DI DEPAN','FELT IT TOO':'PUN RASA','A FROZEN FACE':'MUKA BEKU','IS NOT PEACE':'BUKAN DAMAI','A SMALL SPACE':'RUANG KECIL','FEELING':'RASA','ANSWER':'JAWAPAN',
'5 HABITS':'5 TABIAT','1  NOTICE':'1  PERASAN','THE BODY':'BADAN DULU','A WARNING':'LAMPU','LIGHT':'AMARAN','2  SKIP THE':'2  JANGAN JAWAB','FIRST SENTENCE':'AYAT PERTAMA','YOU ALWAYS...':'KAU SELALU...','WAIT FOR':'TUNGGU','THE SECOND':'YANG KEDUA','1st':'No. 1','2nd':'No. 2','"You never care!"':'"Awak tak peduli!"','"I needed you."':'"Saya perlukan awak."','3  HEAR THE PAIN':'3  DENGAR SAKIT','UNDER THE WORDS':'DI BAWAHNYA','ANGER':'MARAH','PAIN':'SAKIT','You are always late!':'Awak selalu lambat!','I was alone. I was worried.':'Saya seorang diri. Saya risau.','4  VOICE':'4  SUARA','GOES DOWN':'TURUN','NO MORE':'BERHENTI','WOOD':'BAWA KAYU','5  LET GO OF':'5  LEPASKAN','THE LAST WORD':'KATA TERAKHIR','LAST':'KATA','WORD':'AKHIR','WIN?':'MENANG?','KEEP?':'SIMPAN?',
'You all forgot me!':'Semua lupakan aku!','NOBODY':'TAK ADA','KNEW THIS':'YANG TAHU','11 CALLS':'11 PANGGILAN','IN ONE NIGHT':'SATU MALAM','no answer':'tak jawab','HE COULD WIN':'BOLEH MENANG','IN 10 SECONDS':'10 SAAT SAJA','HE WOULD':'BILAL','HAVE LOST':'AKAN KALAH','NOBODY!':'SEMUA!','NEVER!':'LUPA!','WHY?!':'KENAPA?!','I was not there when he needed me.':'Aku tak ada masa ayah perlukan aku.','I cannot forgive myself.':'Aku tak boleh maafkan diri sendiri.','You are right.':'Abang betul.','You are right':'Abang ada hak','to be hurt.':'untuk marah.',
'3 STEPS':'3 LANGKAH','1  FIND YOUR':'1  CARI LAMPU','WARNING LIGHT':'AMARAN AWAK','hot face':'muka panas','tight hands':'tangan ketat','fast words':'cakap laju','2  BUY TIME':'2  BELI MASA','I want to answer you well.':'Saya nak jawab dengan baik.','Give me 20 minutes.':'Beri saya 20 minit.','20 MINUTES':'20 MINIT','LIKE A DIFFERENT':'MACAM ORANG','PERSON':'LAIN','SAY WHEN YOU':'BERITAHU BILA','WILL COME BACK':'AWAK BALIK','Back at 8:30.':'Balik pukul 8:30.','3  NAME':'3  BERI NAMA','THE FEELING':'PERASAAN ITU','angry':'marah','hurt':'terluka','scared to lose you':'takut kehilangan awak','THE ALARM':'PENGGERA','GETS QUIETER':'JADI PERLAHAN','I am hurt.':'Saya terluka.','CALM IS NOT':'TENANG BUKAN','ACCEPTING ALL':'TERIMA SEMUA','STOP':'STOP','LEAVE, AND':'PERGI, DAN','ASK FOR HELP':'MINTA TOLONG','A WEAPON':'SENJATA','I am so calm. YOU are crazy.':'Saya tenang. AWAK yang gila.','THEY COME BACK':'MEREKA BALIK','AND SAY SORRY':'MINTA MAAF','I am sorry. That was not fair.':'Saya minta maaf. Tadi tak adil.',
'What was in your pocket?':'Apa dalam poket kau?','You kept this?':'Kau simpan ini?','MY MOST':'SYILING PALING','EXPENSIVE COIN':'MAHAL','Keep it.':'Simpanlah.','You will need it, the next time I shout.':'Kau perlukannya, bila aku menjerit lagi.','THEY':'MEREKA','LAUGHED':'KETAWA','WAIT':'TUNGGU','Comments':'Komen'}
TR7={'HE IS HOME.':'DAH SAMPAI.','WHY NOT COME IN?':'KENAPA TAK MASUK?','SMALL PAPERS':'KERTAS KECIL','9 YEARS':'9 TAHUN','MARRIED':'BERKAHWIN','MILK':'SUSU','ALONE,':'SEORANG DIRI,','IN THE DARK':'DALAM GELAP','Do you love that car more than me?':'Awak lebih sayang kereta itu daripada saya?','Talking to someone?':'Telefon siapa?','Hiding something?':'Sembunyikan sesuatu?','Tired of me?':'Bosan dengan saya?','THE MIND WRITES':'FIKIRAN TULIS','THE WORST STORY':'CERITA TERBURUK','NOT ON':'BUKAN','THE PHONE':'TELEFON','PRACTISING':'BERLATIH','A SMILE':'SENYUM','What do you do here, every night?':'Apa awak buat di sini setiap malam?','ONE WORRY':'SATU RISAU','STAYS HERE':'TINGGAL DI SINI',
'The boss':'Bos marah','shouted at me':'saya depan','in front of':'semua orang.','everyone.':'','I could not buy':'Saya tak mampu beli','the shoes she liked.':'kasut yang dia suka.','I said they':'Saya kata kasut itu','were ugly.':'tak cantik.','My back hurts.':'Belakang saya sakit.','I told them':'Saya beritahu mereka,','I am fine.':'Saya okey.','Zoya asked if':'Zoya tanya,','I am okay.':'saya okey ke.','I said yes.':'Saya kata ya.','I lied.':'Saya tipu.',
'THE MIND':'FIKIRAN','TAKES LONGER':'LEBIH LAMBAT','YOU NEED':'KITA PERLU','A DOOR':'PINTU','"ROLE':'"PERALIHAN','TRANSITION"':'PERANAN"','3 DAYS':'3 HARI','MORE QUIET.':'LEBIH SENYAP.','LESS ANGER.':'KURANG MARAH.','NOT A WALL.':'BUKAN TEMBOK.','A FILTER.':'PENAPIS.','9 MINUTES':'9 MINIT','FASTER':'LEBIH AWAL','PAPER HOLDS':'KERTAS PEGANG','THE WORRY':'RISAU ITU','BUT THERE':'TAPI ADA','IS A LINE':'GARISANNYA','9 YEARS OF':'9 TAHUN','"I AM FINE"':'"SAYA OKEY"','What did I do wrong?':'Apa salah saya?','3 SIGNS':'3 TANDA','THE MINUTES':'MINIT MAKIN','KEEP GROWING':'PANJANG','"I AM FINE!"':'"SAYA OKEY!"','TOO FAST':'TERLALU CEPAT','How are...':'Awak ok...','I am fine!':'Saya okey!','THEY SEE IT.':'MEREKA NAMPAK.','NOBODY EXPLAINS.':'TAK ADA PENJELASAN.','PLEASE TALK':'BERCAKAP','TO SOMEONE':'DENGAN SESEORANG',
'4 SMALL':'4 BENDA','THINGS':'KECIL','1  NAME':'1  BERI NAMA','YOUR QUIET':'PADA SENYAP','I need 10 minutes.':'Saya perlukan 10 minit.','Then I am yours.':'Lepas itu saya milik awak.','2  LEAVE ONE':'2  TINGGALKAN','THING IN THE CAR':'DALAM KERETA','3  BRING ONE':'3  SATU AYAT','TRUE SENTENCE':'YANG JUJUR','Today was hard.':'Hari ini susah.','KNOCK WITH':'KETUK DENGAN','A CUP OF TEA':'SECAWAN TEH','What is wrong with you?':'Awak ini kenapa?','Do you want to talk, or quiet?':'Nak bercakap, atau nak senyap?','4  20 MINUTES':'4  20 MINIT','TOGETHER':'BERSAMA','I hide in':'Saya sembunyi','the kitchen.':'di dapur.','I also say':'Saya pun kata,','that I am fine.':'saya okey.','Can I':'Boleh saya','come too?':'ikut sekali?','NOW THERE':'SEKARANG','ARE 3':'BERTIGA','WHAT DID YOU':'APA AWAK TAK','NEVER SAY?':'PERNAH CAKAP?','THE':'INI','PSYCHOLOGY':'PSIKOLOGI','10 min':'10 minit'}
CV.update(p8mc1=['TELEFON DALAM','PETI AIS?!'],p8mc2=['3 ORANG.','4 PINGGAN.'],p8mc3=['SUARA ANAK AWAK.','TAPI PALSU!'],p8mc4=['RESIT RM3','DALAM KOTAK EMAS?'])
EQ.update(p8mc1=['BERANI BUAT','MALAM INI?'],p8mc2=['MAK AWAK','TUNGGU SIAPA?'],p8mc3=['HANTAR PADA','MAK & AYAH'],p8mc4=['APA YANG AWAK','MASIH SIMPAN?'])
def _fix():
    if not MS or VN=='p8': return
    D=dict(TR) if VN=='p6' else {**TR,**TR7}
    for i in (5,10,15,20,40,60): D[f'{i} min']=f'{i} minit'
    PX.PH_EN=dict(SM.PH); SM.PH.update({i:([D[x] if x in D else x for x in P_],hi,at) for i,(P_,hi,at) in SM.PH.items() if P_})
    if VN=='p6': SM.PH['d',0]=(['INI','PSIKOLOGI'],(1,),'psychology')
    if VN=='p7': SM.PH['a',4]=(['212 KEPING','KERTAS KECIL'],(1,),'two')
    t0,w0,b0=K6.txt,K6.tw_,K6.kbub; done=set(v for v in D.values())
    def txt(k,x,y,t,sz,*a,**z):
        if t in D and D[t]!=t and t not in done:
            n=D[t]; f=a[1] if len(a)>1 else z.get('w','D6'); q=w0(n,f,100)/max(1,w0(t,f,100)); sz=sz*min(1,(0.98 if t=="come too?" else 1.12 if t not in ('I lied.','Can I') else 1.5)/q) if q>0 else sz; t=n
        return t0(k,x,y,t,sz,*a,**z) if t else None
    def kbub(k,x,y,t_,s_,sz=54,*a,**z):
        n=D.get(t_,t_)
        if len(n)>22: sz*=.86; z['mw']=z.get('mw',430)*1.10
        return b0(k,x,y,n,s_,sz,*a,**z)
    import p5kit
    for m in {S6,SM}: m.txt=txt; m.kbub=kbub
    if VN=='p6' and not K6.LB:
        f9=SM.SC['f',9]
        def kecil(k,g,t,u,L): k.c.save(); k.c.translate(540,800); k.c.scale(.68,.68); k.c.translate(-540,-800); f9(k,g,t,u,L); k.c.restore()
        SM.SC['f',9]=kecil
    SM.TRK=lambda l:D.get(l,l)
def missing():
    """on-screen English strings that have no translation"""
    D={**TR,**TR7}; src=open(SM.__file__).read(); return sorted({x for x in re.findall(r"'([^'\n]{2,60})'",src) if re.search(r'[A-Za-z]{2}',x) and not x.startswith('#') and x not in D})
if MS and VN!='p8':
    _q=importlib.import_module({'p6m':'scripts_m6','p7m':'scripts_m7'}[PJ]).Q; _e=importlib.import_module({'p6m':'scripts_p6','p7m':'scripts_p7'}[PJ]).P
    for c,p,e in zip('abcdefgh',_q,_e):
        for j,((t,m),en) in enumerate(zip(p,e)): K6.MAP[c,j]=m; K6.EN[c,j]=en
