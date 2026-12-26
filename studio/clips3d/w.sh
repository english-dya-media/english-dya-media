#!/bin/bash
# w.sh NN [MM ...] : wait (up to 9.5 minutes) until these clips are finished, then print what rev.py says and make /tmp/rev.jpg
cd /home/claude/v3; for i in $(seq 1 63); do ok=1; for n in "$@"; do grep -q "^c${n}_[a-z0-9_]* finished" work/queue3.log || ok=0; done; [ $ok = 1 ] && break; sleep 9; done
date +%T; tail -n 1 work/queue3.log; df -h / | awk 'NR==2{print "free", $4}'; [ $ok = 1 ] && python3 rev.py "$@" 2>/dev/null | cut -c1-600 || echo "not yet"
