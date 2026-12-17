#!/usr/bin/env bash
# Put a finished video on its own throw-away branch so Metricool can fetch it; prints the public URL.
# Metricool copies the file to its own storage when the post is scheduled, so the branch can be deleted afterwards.
# usage: bash lib/publish.sh <video.mp4> <NN>
set -euo pipefail
VIDEO="$(realpath "$1")"; NN="$2"; ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; BR="geoworks-media-$NN"; TMP="$(mktemp -d)/w"
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && cp "$VIDEO" "short$NN.mp4" && git add "short$NN.mp4" \
  && git -c user.name="${GIT_AUTHOR_NAME:-Claude}" -c user.email="${GIT_AUTHOR_EMAIL:-noreply@anthropic.com}" commit -q -m "GeoWorks Short $NN: rendered video for scheduling" \
  && git push -q -f origin "$BR" )
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
URL="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/short$NN.mp4"
for i in 1 2 3 4 5 6; do
  if curl -sS -I -L --max-time 30 "$URL" | grep -qE "^HTTP/[0-9.]+ 200"; then echo "$URL"; exit 0; fi; sleep 5
done
echo "pushed, but $URL does not answer 200 yet" >&2; exit 1
