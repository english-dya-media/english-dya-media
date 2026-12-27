#!/usr/bin/env bash
# pushst.sh c3 s12 ... : stories (stories/KEY.mp4 -> story_KEY.mp4) in one commit on geoworks-media (the branch is overwritten), then wait until each URL has the right size
set -euo pipefail
ROOT=/home/claude/english-dya-media; BR=geoworks-media; TMP="$(mktemp -d)/w"; D=/home/claude/v3/stories
git -C "$ROOT" worktree prune; git -C "$ROOT" branch -q -D "$BR" 2>/dev/null || true
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && for n in "$@"; do cp $D/$n.mp4 story_$n.mp4; git add story_$n.mp4; done \
  && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "GeoWorks stories for scheduling: $* (this branch is overwritten each time)" \
  && git -c http.postBuffer=1048576000 push -q -f origin "$BR" ) 2>&1 | grep -v "^remote:\|acknowledgments\|negotiation" || true
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
bad=0; for n in "$@"; do U="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/story_$n.mp4"; S=$(stat -c %s $D/$n.mp4); ok=no
  for i in $(seq 1 14); do if curl -sS -I -L --max-time 30 "$U" | tr -d "\r" | grep -qi "^content-length: $S$"; then ok=yes; break; fi; sleep 5; done; [ $ok = yes ] || { bad=1; echo "$n $ok $S"; }; done; echo "$# files, $([ $bad = 0 ] && echo all online || echo SOME MISSING)"
