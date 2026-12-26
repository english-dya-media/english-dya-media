#!/bin/bash
# nxt.sh NN : wait (9.5 min at most) until clip NN is finished, then summary + sheet (/tmp/rev.jpg) + cover side by side in /tmp/two.jpg
cd /home/claude/v3; ./w.sh $1 > /tmp/w_$1.txt 2>&1; if grep -q "not yet" /tmp/w_$1.txt; then echo "not yet $(date +%T) | $(tail -n 1 work/queue3.log)"; exit 0; fi
grep -v "^free\|^(\|finished" /tmp/w_$1.txt | cut -c1-900; python3 cover.py $1; python3 - $1 <<'P'
import cv2, sys, numpy as np
a = cv2.imread('/tmp/rev.jpg'); c = cv2.imread(f'covers/{sys.argv[1]}.jpg'); c = cv2.resize(c, (int(c.shape[1] * a.shape[0] / c.shape[0]), a.shape[0]), interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/two.jpg', np.hstack([a, c]), [1, 92]); print('READY', a.shape)
P
