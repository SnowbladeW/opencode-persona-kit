#!/usr/bin/env bash
set -euo pipefail

src="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
target="${HOME}/.config/opencode"

if [ -e "$target" ]; then
    bak="${target}.bak-$(date +%Y%m%d-%H%M%S)"
    cp -a "$target" "$bak"
    echo "Backed up existing config to: $bak"
fi

mkdir -p "$target"
cp -a "$src"/. "$target"/

echo "Installed to: $target"
echo "Restart opencode, open a new session, switch to the loader agent, then try: 01: hello"
