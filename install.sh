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

# 仓库元数据不该进配置目录：.git 会带进整份历史，docs 只是发布包证据
if command -v rsync >/dev/null 2>&1; then
    rsync -a \
        --exclude='.git' \
        --exclude='.gitignore' \
        --exclude='.gitattributes' \
        --exclude='docs' \
        "$src"/ "$target"/
else
    (cd "$src" && tar \
        --exclude='./.git' \
        --exclude='./.gitignore' \
        --exclude='./.gitattributes' \
        --exclude='./docs' \
        -cf - .) | (cd "$target" && tar -xf -)
fi

echo "Installed to: $target"
echo "Restart opencode, open a new session, switch to the loader agent, then try: 01: hello"
