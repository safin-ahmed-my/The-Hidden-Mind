#!/bin/bash
cd /home/claude/work/neo
LEBAR=1 python3 -c "
from panjang6 import *
D=Tl('p6long'); suara(D); open('n6.txt','w').write(str(int(D.tot*30)))"
N=$(cat n6.txt); M=$((N/4/60*60))
L(){ LEBAR=1 python3 -c "from panjang6 import *; bagi('p6long',$1,$2,'L6_$3.mp4')" && echo "part $3 $(date +%T)"; }
C(){ python3 -c "
from panjang6 import *
D=Tl('$1'); suara(D); bagi('$1',0,int(D.tot*30),'C6_$1.mp4')" && echo "$1 $(date +%T)"; }
(L 0 $M 0; L $((2*M)) $((3*M)) 2; C p6c1; C p6c3; C p6c5) & (L $M $((2*M)) 1; L $((3*M)) $N 3; C p6c2; C p6c4) & wait; echo ALL
