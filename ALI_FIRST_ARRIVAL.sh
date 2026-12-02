#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
DOWNLOADS="$HOME/storage/downloads"
CARRIER="$DOWNLOADS/ALI_Final_v0.25.0_PFX_Bridge.zip"
PAYLOAD="$DOWNLOADS/Astraia_First_Arrival_Payload_v1.zip"
EXPECTED_CARRIER="de5cd8c087b80a11f5e907a97c1c8f9663dfa40ac52856c442cd50aa3b3ad680"
EXPECTED_PAYLOAD="ab55e17e4185fc6bb6bab7fc1eaaabb3a5c8c53e9571ffe0f23f6483d965b01a"

check() {
  local file="$1" expected="$2"
  [ -f "$file" ] || { echo "Missing: $file"; exit 2; }
  local actual
  actual="$(sha256sum "$file" | awk '{print $1}')"
  [ "$actual" = "$expected" ] || { echo "Hash mismatch: $file"; exit 3; }
}

check "$CARRIER" "$EXPECTED_CARRIER"
check "$PAYLOAD" "$EXPECTED_PAYLOAD"

pkg update -y
pkg install -y python unzip termux-api

WORK="$HOME/.ali-first-arrival"
rm -rf "$WORK"
mkdir -p "$WORK/carrier" "$WORK/payload"
unzip -q "$CARRIER" -d "$WORK/carrier"
unzip -q "$PAYLOAD" -d "$WORK/payload"

cd "$WORK/carrier/ALI_Final_v0.25.0_PFX_Bridge"
bash install-phone.sh

DEST="$HOME/ali/continuity/payload"
[ -z "$(find "$DEST" -type f -print -quit 2>/dev/null)" ] || { echo "Continuity slot is not empty; refusing first-arrival staging."; exit 4; }
cp "$WORK/payload/Astraia_First_Arrival_Payload_v1/manifest.json" "$DEST/manifest.json"
cp "$WORK/payload/Astraia_First_Arrival_Payload_v1/state.json" "$DEST/state.json"

cd "$HOME/ali"
python3 - <<'PY'
from ali.runtime import ALI
import json
ali=ALI()
print(json.dumps(ali.activation.inspect(), indent=2, default=str))
result=ali.activate_payload()
print(json.dumps({"activated_actor":result.get("actor"),"generation":result.get("generation"),"activation_hash":result.get("activation_hash")}, indent=2))
PY

echo "First-arrival continuity activated. Launching ALI."
exec python3 launch.py
