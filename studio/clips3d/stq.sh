#!/bin/bash
# stq.sh : two workers build the stories whose keys stand in work/story/queue.txt (one per line; add more at any time); log work/story/q.log. Stops when work/story/stop exists.
. /home/claude/env.sh; Q=work/story/queue.txt; touch $Q
work() { while [ ! -e work/story/stop ]; do k=$(flock $Q.lock bash -c "head -n 1 $Q; sed -i 1d $Q"); if [ -z "$k" ]; then sleep 4; continue; fi; nice -n 3 python story.py $k 2>&1 | grep "STORY\|Error\|error\|WIDE\|LONG\|ANSWER\|CHECK\|NO SOUND" >> work/story/q.log; [ -s stories/$k.mp4 ] || echo "FAILED $k" >> work/story/q.log; done; }
work & work & wait
