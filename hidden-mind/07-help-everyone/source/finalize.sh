#!/bin/bash
# usage: finalize.sh in.mp4 out.mp4 "title" [msa|eng]   last step for every finished The Hidden Mind video (stream copy, picture and sound unchanged)
T="${3:-The Hidden Mind}"; L="${4:-msa}"; Y=$(TZ=Asia/Kuala_Lumpur date +%Y)
if [ "$L" = eng ]; then G="Original story and animation by The Hidden Mind."; else G="Cerita dan animasi asli oleh The Hidden Mind."; fi
ffmpeg -v error -y -i "$1" -map 0 -c copy -map_metadata -1 -map_chapters -1 -bsf:v filter_units=remove_types=6 -fflags +bitexact -flags:v +bitexact -flags:a +bitexact \
 -metadata title="$T" -metadata artist="The Hidden Mind" -metadata album_artist="The Hidden Mind" -metadata author="The Hidden Mind" \
 -metadata copyright="© $Y The Hidden Mind. All rights reserved." -metadata description="$G" -metadata date="$(TZ=Asia/Kuala_Lumpur date +%Y-%m-%d)" \
 -metadata genre="Education" -metadata:s:v handler_name="Video" -metadata:s:a handler_name="Audio" -metadata:s:v language=$L -metadata:s:a language=$L -movflags +faststart "$2"
