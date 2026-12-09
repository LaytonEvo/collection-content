#!/usr/bin/env bash
# Downloads the two brand fonts next to the build so renders do not depend on the network.
set -euo pipefail
dir="${1:?usage: fetch-fonts.sh <fonts-dir>}"; mkdir -p "$dir"; cd "$dir"
curl -s -m 30 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36" \
  "https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Schibsted+Grotesk:wght@400..900&display=swap" -o g.css
i=0; cp g.css local.css
for u in $(grep -o 'https://[^)]*' g.css | sort -u); do i=$((i+1)); f="f$i.${u##*.}"; curl -s -m 40 "$u" -o "$f"; sed -i "s|$u|$f|g" local.css; done
