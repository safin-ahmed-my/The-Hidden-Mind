# checks: black, silence, loudness, duration
for f in "$@"; do echo "== $f $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $f)"; ffmpeg -hide_banner -i $f -vf blackdetect=d=0.4:pix_th=0.08 -af silencedetect=n=-45dB:d=1.2,ebur128 -f null - 2>&1 | grep -E "black_start|silence_duration|^ +I: +-" | tail -6; done
