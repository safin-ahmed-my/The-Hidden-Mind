# timelines: PJ=p6m|p7|p7m python3 garisx.py [long|clips]
import os,sys; sys.path.insert(0,'/home/claude/work/neo')
from p6kit import *
PJ=os.environ['PJ']; import importlib
P=importlib.import_module({'p6m':'scripts_m6','p7':'scripts_p7','p7m':'scripts_m7','p8m':'scripts_m8'}[PJ]).P; pre={'p6m':'m6','p7':'p7','p7m':'m7','p8m':'m8'}[PJ]
from buatp6 import CL as C6
c=lambda s:[(x[0],int(x[1:])) for x in s.split()]
C7=dict(c1=c('a0 a1 a2 a3 c1 c2 c5 c6 c10'),c2=c('a4 c7 c8 c9 c10 c11 g1 g2 g3 g4 g5 g6 g8'),c3=c('d1 d2 d3 d4 d5 d6 d7 d8'),c4=c('e1 e2 e3 e4 e5 e6 e7'),c5=c('f1 f2 f3 f4 f5 f6'))
CL={PJ+k[2:]:v for k,v in C6.items()} if PJ=='p6m' else {PJ+k:v for k,v in C7.items()}
if PJ=='p8m': CL={f'p8mc{i+1}':[(c_,j) for j in range(7)] for i,c_ in enumerate('abcd')}
EX={'p6m':{('f',9):.9,('f',8):.5,('a',4):.5,('c',5):.5},'p7':{('c',10):1.1,('g',3):.7,('g',6):.7,('a',5):.4,('c',6):.3},'p7m':{('c',10):1.1,('g',3):.7,('g',6):.7,('a',5):.4,('c',6):.3},'p8m':{('a',4):.25,('a',5):.8,('b',3):.2,('b',5):.3,('d',4):.5}}[PJ]
if __name__=='__main__':
    refs=[(q,j) for q,p in zip('abcdefgh',P) for j in range(len(p))]; g=.46 if PJ!='p7' else .50
    if PJ!='p8m': garis(refs,PJ+'long',gap=g,brk=1.7,PP=P,pre=pre,ex=EX)
    for n,r in CL.items(): garis(r,n,gap=.40 if PJ!='p8m' else .24,PP=P,pre=pre,ex=EX)
