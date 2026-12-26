#!/bin/bash
# fin.sh NAME : wait (at most ~8 min) for the clip, then check it; prints READY when the contact sheet /tmp/sheet_NAME.jpg can be viewed
. /home/claude/env.sh; n=$1
./waitfor.sh $n ${2:-7}; grep -q "^$n finished" work/queue.log || exit 0
python check.py $n 2>&1 | grep -v "^sandbox"; python hear.py $n 2>&1 | grep -v "^sandbox"; cp /tmp/sheet.jpg /tmp/sheet_$n.jpg; echo "READY $n -> /home/claude/v3/out/$(grep -h "^FILE = " clips/$n.py | cut -d"'" -f2).mp4"
