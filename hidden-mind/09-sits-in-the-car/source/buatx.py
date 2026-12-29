import sys,re; sys.path.insert(0,'/home/claude/work/neo')
s=open('panjang6.py').read()
head='''import os,sys,re,importlib
PJ=os.environ['PJ']; MS=PJ.endswith('m'); VN=PJ[:2]   # PJ = p6m | p7 | p7m
import p6kit, p6sc
p6sc=p6sc if VN=='p6' else importlib.import_module('p7sc')
from p6kit import *
'''+('from p6sc import *\nif VN=="p7": from p7sc import *\n')
s=s.replace('import p6sc\nfrom p6sc import *\n',head,1).replace('from p6sc import SFX\n','SFX=p6sc.SFX\n')
s=s.replace("LT={'b':","LT6={'b':",1)
s=s.replace("'abcdefgh'.index(p); h6.FL","'abcdefgh'.index(p); h6.FL")
# names
s=s.replace("{'p6long':'a','p6c1':'a','p6c2':'c','p6c3':'e','p6c4':'d','p6c5':'g'}[v]","CB[v[-4:] if v.endswith('long') else v[-2:]]")
s=s.replace("KU[v](k,g)","p6sc.KU[VN+v[len(PJ):]](k,g)").replace("v=='p6long'","v.endswith('long')").replace("D.v=='p6long'","D.v.endswith('long')")
s=s.replace("ph=PH.get(L.id)","ph=p6sc.PH.get(L.id)").replace("ph=PH.get(l.id)","ph=p6sc.PH.get(l.id)").replace("SC[L.id]","p6sc.SC[L.id]").replace("OZS.get","p6sc.OZS.get")
# night scenes: white headline and captions
s=s.replace("else: txt(k,0,0,l,sz,LN,'D9')\n        k.end()","else: txt(k,0,0,l,sz,'#FFFFFF' if L.id in NT_ else LN,'D9')\n        k.end()")
s=s.replace("L.id==('b',3)","L.id in NT_")
s=s.replace("f=1-cl(u/.16); (k.c.rectangle(0,0,W,H),k.f(PA,f*.9))","f=1-cl(u/.16); (k.c.rectangle(0,0,W,H),k.f('#33437C' if L.id in NT_ else PA,f*.9))")
s=s.replace("txt(k,x,y,l,sz,LN if not h_ else '#FFFFFF','D9')","txt(k,x,y,l,sz,LN if not h_ and VN+v[len(PJ):] not in CNT_ else '#FFFFFF','D9')")
s=s.replace("a,b=LT[nx.p]","a,b=LT_[nx.p]").replace("'A new story every week'","'Cerita baharu setiap minggu' if MS else 'A new story every week'")
s=re.sub(r"CV=dict\(.*?\)\n","",s,1); s=re.sub(r"EQ=dict\(.*?\)\n","",s,1)
s=s.replace("KT=[None]","from teksx import *\nKT=[None]",1)
open('panjangx.py','w').write(s)
