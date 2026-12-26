#!/bin/bash
# newsound.sh CLIP... : mix the sound again and put it under the finished picture (picture stays bit for bit), then check
cd /home/claude/v3; . /home/claude/env.sh
for n in "$@"; do
  python mixer.py $n 2>&1 | tail -n 2; f=out/$(sed -n "s/^FILE = '\([^']*\)'.*/\1/p" clips/$n.py).mp4; ffmpeg -y -loglevel error -i $f -i work/$n/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest out/tmp_$n.mp4 && mv out/tmp_$n.mp4 $f
  ffmpeg -hide_banner -i $f -af ebur128=framelog=quiet -f null - 2>&1 | grep -A1 "Integrated" | tail -n 1; ffmpeg -y -v error -i $f -ac 1 -ar 16000 /tmp/a16_$n.wav; python hear.py $n 2>&1 | tail -n 1; ffprobe -v error -show_entries stream=codec_name,duration,nb_frames -of csv=p=0 $f
done
