import sys; sys.path.insert(0,'/home/claude/work/neo')
from p5kit import *
from scripts_p5 import P
if 1:
    refs=[(c,j) for c,p in zip('abcdefgh',P) for j in range(len(p))]
    R=garis(refs,'p5long',gap=.42,brk=1.7)
    for r in R: print(r['p'],r['j'],r['t0'],round(r['e']-r['t0'],1),end=' | ')
CL=dict(p5c1=[('a',i) for i in range(5)]+[('b',i) for i in (0,1,5,6,7,8)],p5c2=[('c',i) for i in range(1,10)],p5c3=[('e',i) for i in range(9)],p5c4=[('f',i) for i in (1,2,3,4,5,6,7,8,9,10,11)],p5c5=[('h',i) for i in range(9)])
for n,r in CL.items(): garis(r,n,gap=.38)
