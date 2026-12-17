#!/usr/bin/env bash
# Put a finished video where Metricool can fetch it; prints the public URL.
# One fixed branch (geoworks-media) is overwritten every time, so nothing piles up: branches cannot be deleted
# from this environment, and Metricool copies the file to its own storage as soon as the post is scheduled.
# usage: bash lib/publish.sh <video.mp4> <NN>
set -euo pipefail
VIDEO="$(realpath "$1")"; NN="$2"; ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; BR="geoworks-media"; TMP="$(mktemp -d)/w"
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && cp "$VIDEO" "short$NN.mp4" && git add "short$NN.mp4" \
  && git -c user.name="${GIT_AUTHOR_NAME:-Claude}" -c user.email="${GIT_AUTHOR_EMAIL:-noreply@anthropic.com}" commit -q -m "GeoWorks Short $NN: rendered video for scheduling (this branch is overwritten each time)" \
  && git push -q -f origin "$BR" )
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
URL="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/short$NN.mp4"
SIZE="$(stat -c %s "$VIDEO")"
for i in 1 2 3 4 5 6 7 8; do   # the raw host can lag a few seconds behind a push
  if curl -sS -I -L --max-time 30 "$URL" | tr -d "\r" | grep -qi "^content-length: $SIZE$"; then echo "$URL"; exit 0; fi; sleep 6
done
echo "pushed, but $URL does not answer 200 yet" >&2; exit 1
