#!/bin/bash
# queue2.sh START : render the clips of work/queue.txt from line START on; the assembly of a film runs beside the rendering of the next one
cd /home/claude/v3; i=${1:-1}
while true; do
  while pgrep -f "python render.py c" > /dev/null || [ "$(pgrep -fc 'python comp.py c')" -gt 1 ]; do sleep 3; done
  n=$(sed -n "${i}p" work/queue.txt); [ "$n" = END ] && break
  if [ -z "$n" ]; then sleep 5; continue; fi
  ./go.sh $n >> work/queue.log 2>&1; i=$((i + 1))
done
echo "queue done"
