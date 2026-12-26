#!/bin/bash
# go.sh CLIP : draw the film with two workers, then assemble it (a file named keep = go on from the finished pieces)
. /home/claude/env.sh; n=$1; mkdir -p work/$n
if [ -f work/$n/keep ]; then rm work/$n/keep; for d in work/$n/lock/*; do [ -f $d/done ] || rm -rf $d; done; else rm -rf work/$n/fr work/$n/lock; date +%T > work/$n/t0; fi
for k in 0 1; do (sleep $((k * 2)); ME=$k SIDE=3d python render.py $n > work/$n/r_$k.log 2>&1) & done; wait
python - $n <<'P'
import sys, os; os.environ['SIDE'] = '2d'; from base import *
n = sys.argv[1]; m, tl = load(n); miss = [f for f in range(tl.NF) if not os.path.exists(f'work/{n}/fr/{f:05d}a.png')]; print('frames', tl.NF, 'missing', len(miss), miss[:5])
P
[ -n "$NOCOMP" ] || (nice -n 5 python comp.py $n > work/$n/comp.log 2>&1; tail -1 work/$n/comp.log; echo "$n finished, started $(cat work/$n/t0), now $(date +%T)") &
