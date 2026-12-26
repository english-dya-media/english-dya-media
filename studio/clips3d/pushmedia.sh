#!/usr/bin/env bash
# pushmedia.sh NN NN ... : put these finished clips on the geoworks-media branch in one commit (the branch is overwritten), wait until each URL answers with the right size
set -euo pipefail
ROOT=/home/claude/english-dya-media; BR=geoworks-media; TMP="$(mktemp -d)/w"
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && for n in "$@"; do cp /home/claude/v3/out/${n}_*.mp4 short3d$n.mp4; git add short3d$n.mp4; done \
  && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "GeoWorks 3D cut-away lessons $1 to ${!#}: rendered videos for scheduling (this branch is overwritten each time)" \
  && git -c http.postBuffer=524288000 push -q -f origin "$BR" ) 2>&1 | grep -v "^remote:" || true
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
for n in "$@"; do
  U="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/short3d$n.mp4"; S=$(stat -c %s /home/claude/v3/out/${n}_*.mp4); ok=no
  for i in $(seq 1 12); do if curl -sS -I -L --max-time 30 "$U" | tr -d "\r" | grep -qi "^content-length: $S$"; then ok=yes; break; fi; sleep 5; done
  echo "$n $ok $S $U"
done
