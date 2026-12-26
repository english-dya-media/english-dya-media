#!/bin/bash
# peek.sh FILM FRAME... : consecutive frames side by side
f=$1; shift; i=0; for k in "$@"; do ffmpeg -y -v error -ss $(python3 -c "print(max(0,$k/30+.005))") -i $f -frames:v 1 -vf scale=300:-1 /tmp/pk_$i.png; i=$((i+1)); done
python3 -c "
import cv2, numpy as np
cv2.imwrite('/tmp/j.jpg', np.hstack([cv2.imread(f'/tmp/pk_{k}.png')[:430] for k in range($i)]), [1,88])"
