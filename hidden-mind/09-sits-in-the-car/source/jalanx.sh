#!/bin/bash
# PJ=p6m|p7|p7m jalanx.sh : renders long video in 4 parts and the 5 clips, joins, finalizes
cd /home/claude/work/neo; export PJ
LEBAR=1 python3 -c "
from panjangx import *
D=Tl('${PJ}long'); suara(D); open('n_$PJ.txt','w').write(str(int(D.tot*30)))"
N=$(cat n_$PJ.txt); M=$((N/4/60*60))
L(){ LEBAR=1 python3 -c "from panjangx import *; bagi('${PJ}long',$1,$2,'LX_${PJ}_$3.mp4')" && echo "part $3 $(date +%T)"; }
C(){ python3 -c "
from panjangx import *
D=Tl('$PJ$1'); suara(D); bagi('$PJ$1',0,int(D.tot*30),'CX_$PJ$1.mp4')" && echo "$1 $(date +%T)"; }
(L 0 $M 0; C c1) & (L $M $((2*M)) 1; C c2) & (L $((2*M)) $((3*M)) 2; C c3) & (L $((3*M)) $N 3; C c4; C c5) & wait
printf "file 'LX_${PJ}_%s.mp4'\n" 0 1 2 3 > lx_$PJ.txt
ffmpeg -v error -y -f concat -safe 0 -i lx_$PJ.txt -i A_${PJ}long.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v ${BR:-1400k} -maxrate 3500k -bufsize 7000k -g 60 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest OUT_${PJ}long.mp4
for c in c1 c2 c3 c4 c5; do ffmpeg -v error -y -i CX_$PJ$c.mp4 -i A_$PJ$c.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest OUT_$PJ$c.mp4; done
ls -la OUT_$PJ*.mp4; echo ALL $(date +%T)
