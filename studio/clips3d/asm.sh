#!/bin/bash
# asm.sh NAME : only assemble the film of NAME from its finished frames, and log it like the queue does
. /home/claude/env.sh; n=$1; nice -n 5 python comp.py $n > work/$n/comp.log 2>&1; tail -1 work/$n/comp.log >> work/queue.log; echo "$n finished, started $(cat work/$n/t0), now $(date +%T)" >> work/queue.log
