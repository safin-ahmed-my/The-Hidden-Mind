#!/bin/bash
# small.sh <folder>: two-pass copy that fits the laptop upload limit (<3.7 MB)
cd /home/claude/v; d=$1; T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/out.mp4); B=$(python3 -c "print(int(3.56e6*8/$T-100000))")
ffmpeg -v error -y -i $d/out.mp4 -c:v libx264 -preset slow -tune animation -b:v $B -pass 1 -passlogfile $d/pl -pix_fmt yuv420p -an -f null - && ffmpeg -v error -y -i $d/out.mp4 -c:v libx264 -preset slow -tune animation -b:v $B -pass 2 -passlogfile $d/pl -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart $d/t.mp4 && mv $d/t.mp4 $d/s.mp4; ls -la $d/s.mp4
