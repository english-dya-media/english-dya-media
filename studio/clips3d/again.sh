#!/bin/bash
# again.sh NAME : assemble clip NAME once more from its finished frames, right after the clip that is being drawn now
cd /home/claude/v3; touch work/$1/keep; cur=$(ps aux | grep "render.py c1" | grep -v grep | head -n 1 | sed 's/.*render.py //'); l=$(grep -n "^$cur$" work/queue3.txt | tail -n 1 | cut -d: -f1); [ -n "$l" ] && sed -i "${l}a $1" work/queue3.txt; echo "after $cur"; sed -n "$((l)),$((l+2))p" work/queue3.txt
