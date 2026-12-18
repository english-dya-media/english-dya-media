#!/usr/bin/env bash
# Put a finished video or figure where Metricool can fetch it; prints the public URL.
# One fixed branch per kind is overwritten every time (geoworks-media for videos, geoworks-figures for figures), so
# nothing piles up: branches cannot be deleted from this environment, and Metricool copies the file to its own
# storage as soon as the post is scheduled.
# usage: bash lib/publish.sh <video.mp4 | figure.png> <NN>
set -euo pipefail
FILE="$(realpath "$1")"; NN="$2"; ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"; TMP="$(mktemp -d)/w"
case "$FILE" in
  *.mp4) BR="geoworks-media"; NAME="short$NN.mp4"; WHAT="Short $NN: rendered video" ;;
  *.png) BR="geoworks-figures"; NAME="figure$NN.png"; WHAT="figure $NN: rendered image" ;;
  *) echo "publish.sh takes an .mp4 or a .png" >&2; exit 2 ;;
esac
git -C "$ROOT" worktree add -q --detach "$TMP" HEAD
( cd "$TMP" && git checkout -q --orphan "$BR" && git rm -rfq . && cp "$FILE" "$NAME" && git add "$NAME" \
  && git -c user.name="${GIT_AUTHOR_NAME:-Claude}" -c user.email="${GIT_AUTHOR_EMAIL:-noreply@anthropic.com}" commit -q -m "GeoWorks $WHAT for scheduling (this branch is overwritten each time)" \
  && git push -q -f origin "$BR" )
git -C "$ROOT" worktree remove --force "$TMP"; git -C "$ROOT" branch -q -D "$BR"
URL="https://raw.githubusercontent.com/english-dya-media/english-dya-media/$BR/$NAME"
SIZE="$(stat -c %s "$FILE")"
for i in 1 2 3 4 5 6 7 8; do   # the raw host can lag a few seconds behind a push
  if curl -sS -I -L --max-time 30 "$URL" | tr -d "\r" | grep -qi "^content-length: $SIZE$"; then echo "$URL"; exit 0; fi; sleep 6
done
echo "pushed, but $URL does not answer 200 yet" >&2; exit 1
