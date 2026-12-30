#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Install the Ubuntu 26.04 Ptyxis-matching Herdr themes.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: ./install.sh [--no-apply]

Copies the Herdr themes into the standard themes directory and selects them
for light and dark appearance in settings.json. If Herdr is running, also
applies both appearances through `herdr-app do app.theme`.

Options:
  --no-apply   Do not change the running Herdr window.
  -h, --help   Show this help.
EOF
}

apply=1
case "${1:-}" in
  "") ;;
  --no-apply) apply=0 ;;
  -h|--help) usage; exit 0 ;;
  *) echo "error: unknown option: $1" >&2; usage >&2; exit 2 ;;
esac
if [ "$#" -gt 1 ]; then
  echo "error: too many arguments" >&2
  usage >&2
  exit 2
fi

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
app_home="${HERDR_APP_HOME:-$HOME/.config/herdr-app}"
themes_dir="$app_home/themes"
settings="$app_home/settings.json"

mkdir -p "$themes_dir"
install -m 0644 "$here/themes/ubuntu-26.04-dark.json" "$themes_dir/ubuntu-26.04-dark.json"
install -m 0644 "$here/themes/ubuntu-26.04-light.json" "$themes_dir/ubuntu-26.04-light.json"

python3 - "$settings" <<'PY'
import json
import os
import sys
import tempfile
from pathlib import Path

path = Path(sys.argv[1])
data = {}
if path.exists():
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"error: {path} is not valid JSON: {exc}")
    if not isinstance(data, dict):
        raise SystemExit(f"error: {path} must contain a JSON object")

data["theme"] = {
    "light": "ubuntu-26.04-light",
    "dark": "ubuntu-26.04-dark",
}

path.parent.mkdir(parents=True, exist_ok=True)
mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
fd, tmp_name = tempfile.mkstemp(prefix=".settings.", suffix=".tmp", dir=path.parent)
try:
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp_name, mode)
    os.replace(tmp_name, path)
finally:
    try:
        os.unlink(tmp_name)
    except FileNotFoundError:
        pass
PY

echo "Installed Ubuntu 26.04 themes into $themes_dir"
echo "Set theme.light and theme.dark in $settings"

if [ "$apply" -eq 1 ]; then
  if command -v herdr-app >/dev/null 2>&1 && herdr-app status >/dev/null 2>&1; then
    if herdr-app do app.theme --name ubuntu-26.04-dark >/dev/null 2>&1 \
      && herdr-app do app.theme --name ubuntu-26.04-light >/dev/null 2>&1; then
      echo "Applied both appearances to the running Herdr window."
    else
      echo "warning: could not apply themes through herdr-app; choose them in Herdr Settings > Theme." >&2
    fi
  else
    echo "Herdr is not running; the themes will be used on next start."
    echo "If an existing layout uses a theme-picker override, choose the Ubuntu themes in Settings."
  fi
fi
