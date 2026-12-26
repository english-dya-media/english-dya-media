#!/bin/bash
# queue4.sh START : like queue3.sh, but the frames stay (work/NAME/fr) until out/NN is approved: then `rm -rf work/NAME/fr work/NAME/lock`.
# Redo single pieces: rm -rf work/NAME/lock/K for the pieces, touch work/NAME/keep, add NAME to work/queue3.txt again.
cd /home/claude/v3; . /home/claude/env.sh; i=${1:-1}
while pgrep -f "render.py c" > /dev/null; do sleep 2; done
after() { n=$1; nice -n 5 python comp.py $n > work/$n/comp.log 2>&1; { tail -1 work/$n/comp.log; nice -n 5 python check.py $n 2>&1 | grep -v "^sandbox"; cp /tmp/sheet.jpg /tmp/sheet_$n.jpg; nice -n 5 python hear.py $n 2>&1 | grep -v "^sandbox"; } > work/$n/check.log 2>&1; echo "$n finished, started $(cat work/$n/t0), now $(date +%T)" >> work/queue3.log; rm -rf work/$n/pv; }
while true; do
  n=$(sed -n "${i}p" work/queue3.txt); [ "$n" = END ] && break
  if [ -z "$n" ]; then sleep 4; continue; fi
  NOCOMP=1 ./go.sh $n >> work/queue3.log 2>&1
  while [ "$(pgrep -fc 'python comp.py c')" -gt 0 ]; do sleep 2; done
  after $n &
  i=$((i + 1))
done
wait; echo "queue4 done" >> work/queue3.log
