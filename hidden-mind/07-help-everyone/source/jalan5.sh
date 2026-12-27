#!/bin/bash
cd /home/claude/work/neo
LEBAR=1 python3 -c "
from panjang5 import *
D=Tl('p5long'); suara(D); open('n5.txt','w').write(str(int(D.tot*30)))"
N=$(cat n5.txt); M=$((N/4/60*60))
L(){ LEBAR=1 python3 -c "from panjang5 import *; bagi('p5long',$1,$2,'L5_$3.mp4')" && echo "part $3 $(date +%T)"; }
C(){ python3 -c "
from panjang5 import *
D=Tl('$1'); suara(D); bagi('$1',0,int(D.tot*30),'C5_$1.mp4')" && echo "$1 $(date +%T)"; }
(L 0 $M 0; L $((2*M)) $((3*M)) 2; C p5c1; C p5c3; C p5c5) & (L $M $((2*M)) 1; L $((3*M)) $N 3; C p5c2; C p5c4) & wait; echo ALL
