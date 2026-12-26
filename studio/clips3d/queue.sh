#!/bin/bash
# queue.sh : render the clips listed in work/queue.txt one after the other (a line END stops it)
cd /home/claude/v3; i=1
while true; do
  while pgrep -f "go.sh|redo.sh" > /dev/null; do sleep 3; done
  n=$(sed -n "${i}p" work/queue.txt); [ "$n" = END ] && break
  if [ -z "$n" ]; then sleep 5; continue; fi
  ./go.sh $n >> work/queue.log 2>&1; i=$((i + 1))
done
echo "queue done"; cat work/queue.log
