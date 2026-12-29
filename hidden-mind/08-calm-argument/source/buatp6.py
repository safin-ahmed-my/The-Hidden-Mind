import sys; sys.path.insert(0,'/home/claude/work/neo')
from p6kit import *
from scripts_p6 import P
CL=dict(p6c1=[('a',i) for i in range(5)]+[('b',0)]+[('f',i) for i in (1,2,3,4,5,7,8,9,10,11)],p6c2=[('c',i) for i in range(2,11)]+[('h',i) for i in range(3,8)],p6c3=[('d',9)]+[('e',i) for i in range(11)],p6c4=[('d',i) for i in range(1,10)],p6c5=[('g',i) for i in range(8)])
if __name__=='__main__':
    refs=[(c,j) for c,p in zip('abcdefgh',P) for j in range(len(p))]
    R=garis(refs,'p6long',gap=.46,brk=1.7)
    for r in R: print(r['p'],r['j'],r['t0'],round(r['e']-r['t0'],1),end=' | ')
    for n,r in CL.items(): garis(r,n,gap=.40)
