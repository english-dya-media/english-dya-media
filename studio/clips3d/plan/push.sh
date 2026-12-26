#!/usr/bin/env bash
# push.sh s104 s114 c52 v52 ... : Shorts (sNN -> shortNN.mp4), 3D clips (cNN -> short3dNN.mp4) and their covers (vNN -> cover3dNN.jpg) in one commit on geoworks-media (the branch is overwritten), then wait until each URL has the right size
set -euo pipefail
ROOT=/home/claude/english-dya-media; BR=geoworks-media; TMP="$(mktemp -d)/w"
src() { if [ "${1:0:1}" = v ]; then ls /home/claude/v3/covers/${1:1}.jpg; elif [ "${1:0:1}" = s ]; then ls $ROOT/studio/episodes/${1:1}_*/build/final.mp4; else ls /home/claude/v3/out/${1:1}_*.mp4; fi; }
dst() { if [ "${1:0:1}" = v ]; then echo cover3d${1:1}.jpg; elif [ "${1:0:1}" = s ]; then echo short${1:1}.mp4; else echo short3d${1:1}.mp4; fi; }
git -C "$ROOT" worktree prune; git -C "$ROOT" branch -q -D "$BR" 2>/dev/null || true
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && for n in "$@"; do cp "$(src $n)" $(dst $n); git add $(dst $n); done \
  && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "GeoWorks videos for scheduling: $* (this branch is overwritten each time)" \
  && git -c http.postBuffer=1048576000 push -q -f origin "$BR" ) 2>&1 | grep -v "^remote:" || true
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
for n in "$@"; do U="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/$(dst $n)"; S=$(stat -c %s "$(src $n)"); ok=no
  for i in $(seq 1 14); do if curl -sS -I -L --max-time 30 "$U" | tr -d "\r" | grep -qi "^content-length: $S$"; then ok=yes; break; fi; sleep 5; done; echo "$n $ok $S"; done
