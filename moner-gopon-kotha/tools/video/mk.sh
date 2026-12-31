#!/bin/bash
# mk.sh <folder>: render + mix
cd /home/claude/v; d=$1; python3 render.py $d part 0 2 & python3 render.py $d part 1 2; wait
D=$(python3 -c "import json;print(json.load(open('$d/timing.json'))['dur'])"); printf "file 'p0.mp4'\nfile 'p1.mp4'\n" > $d/c.txt
ffmpeg -v error -y -f concat -safe 0 -i $d/c.txt -i $d/v.wav -stream_loop -1 -i ../work/piano.mp3 -filter_complex "[1:a]volume=2.5dB,apad[v];[2:a]volume=-3dB,afade=t=in:d=1.2,afade=t=out:st=$(python3 -c "print($D-2.5)"):d=2.5[m];[v][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -t $D -movflags +faststart $d/out.mp4
