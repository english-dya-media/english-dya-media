#!/bin/bash
# queue3.sh START : draw the clips of work/queue3.txt from line START on, one after the other; film and checks run beside the drawing of the next one
cd /home/claude/v3; . /home/claude/env.sh; i=${1:-1}
after() { n=$1; nice -n 5 python comp.py $n > work/$n/comp.log 2>&1; { tail -1 work/$n/comp.log; nice -n 5 python check.py $n 2>&1 | grep -v "^sandbox"; cp /tmp/sheet.jpg /tmp/sheet_$n.jpg; nice -n 5 python hear.py $n 2>&1 | grep -v "^sandbox"; } > work/$n/check.log 2>&1; echo "$n finished, started $(cat work/$n/t0), now $(date +%T)" >> work/queue3.log; [ -n "$KEEP" ] || rm -rf work/$n/fr work/$n/lock work/$n/pv; }
while true; do
  n=$(sed -n "${i}p" work/queue3.txt); [ "$n" = END ] && break
  if [ -z "$n" ]; then sleep 4; continue; fi
  NOCOMP=1 ./go.sh $n >> work/queue3.log 2>&1
  while [ "$(pgrep -fc 'python comp.py c')" -gt 0 ]; do sleep 2; done
  after $n &
  i=$((i + 1))
done
wait; echo "queue3 done" >> work/queue3.log
