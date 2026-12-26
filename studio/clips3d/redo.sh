#!/bin/bash
# redo.sh CLIP CHUNK... : draw only these 48-frame pieces again, then assemble
. /home/claude/env.sh; n=$1; shift; for c in "$@"; do rm -rf work/$n/lock/$(printf %03d $c); done
for k in 1 2; do SIDE=3d python render.py $n > work/$n/r_$k.log 2>&1 & done; wait
python comp.py $n > work/$n/comp.log 2>&1; tail -1 work/$n/comp.log; echo "$n redone $(date +%T)"
