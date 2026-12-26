#!/bin/bash
# waitfor.sh NAME [minutes] : sleep until the film of clip NAME is finished (line in work/queue.log), at most N minutes
n=$1; m=${2:-9}; e=$((SECONDS + m * 60 + 30))
while [ $SECONDS -lt $e ]; do grep -q "^$n finished" /home/claude/v3/work/queue.log && { grep "^$n finished" /home/claude/v3/work/queue.log; exit 0; }; sleep 8; done
pgrep -f queue2.sh > /dev/null || echo "QUEUE NOT RUNNING"; pgrep -af "render.py|comp.py" | cut -c1-80; c=$(pgrep -af "render.py c" | head -1 | awk '{print $NF}'); echo "$c frames $(ls /home/claude/v3/work/$c/fr 2>/dev/null | grep -c png)"; date +%T
