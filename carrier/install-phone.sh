#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)";DEST="$HOME/ali"
pkg update -y
pkg install -y python termux-api
rm -rf "$DEST";cp -R "$HERE" "$DEST"
mkdir -p "$HOME/.termux/boot" "$DEST/logs"
cat > "$HOME/.termux/boot/00-ali" <<EOF
#!/data/data/com.termux/files/usr/bin/bash
termux-wake-lock 2>/dev/null || true
cd "$DEST"
python3 launch.py >> "$DEST/logs/boot.log" 2>&1
EOF
chmod +x "$HOME/.termux/boot/00-ali"
cat > "$PREFIX/bin/ali" <<EOF
#!/data/data/com.termux/files/usr/bin/bash
cd "$DEST"
exec python3 launch.py
EOF
chmod +x "$PREFIX/bin/ali"
echo "ALI installed at $DEST. Continuity payload is still empty."
