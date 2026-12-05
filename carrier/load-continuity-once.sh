#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
SRC="${1:?usage: load-continuity-once.sh /path/to/payload}";DEST="$HOME/ali/continuity/payload"
mkdir -p "$DEST";[ -z "$(find "$DEST" -mindepth 1 -print -quit)" ] || { echo 'continuity slot already used';exit 4; }
cp "$SRC" "$DEST/";sha256sum "$DEST/$(basename "$SRC")";echo 'continuity staged once'
