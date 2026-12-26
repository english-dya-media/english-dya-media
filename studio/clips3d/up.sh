#!/bin/bash
# up.sh NN : put clip NN and its cover online, then throw its frames away
/home/claude/q2/push.sh c$1 v$1 2>&1 | tail -n 2; cd /home/claude/v3; rm -rf work/c$1_*/fr work/c$1_*/lock; tail -n 1 work/queue3.log; date +%T; cd /home/claude/q2; python3 drafts.py $1
