#!/bin/bash
# recomp.sh CLIP : put the film together again from its finished frames (after a change of overlay, text or sound), then check it
cd /home/claude/v3; . /home/claude/env.sh; n=$1; nice -n 5 python comp.py $n > work/$n/comp.log 2>&1; { tail -1 work/$n/comp.log; nice -n 5 python check.py $n 2>&1 | grep -v "^sandbox"; cp /tmp/sheet.jpg /tmp/sheet_$n.jpg; nice -n 5 python hear.py $n 2>&1 | grep -v "^sandbox"; } > work/$n/check.log 2>&1; echo "$n put together again, now $(date +%T)" >> work/queue3.log
