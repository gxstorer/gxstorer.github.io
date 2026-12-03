#!/bin/zsh
# Re-render the book cover images from value-of-your-life.html (macOS, needs Google Chrome
# and an internet connection for the fonts). Run from anywhere:  zsh _design/covers/render.sh
set -e
here=${0:A:h}
out=$here/../../writing/value-of-your-life
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
profile=$(mktemp -d)
tmp=$(mktemp -d)

shoot() { # $1 = layout hash, $2 = width, $3 = height, $4 = output png
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --no-first-run \
    --user-data-dir="$profile" --virtual-time-budget=8000 \
    --window-size=$2,$3 --screenshot="$4" "file://$here/value-of-your-life.html$1" >/dev/null 2>&1
}

shoot "#portrait" 1200 1800 "$tmp/cover.png"
shoot "#banner"   1600 900  "$tmp/banner.png"
sips -s format jpeg -s formatOptions 86 "$tmp/cover.png"  --out "$out/cover.jpg"        >/dev/null
sips -s format jpeg -s formatOptions 86 "$tmp/banner.png" --out "$out/cover-banner.jpg" >/dev/null
rm -rf "$profile" "$tmp"
echo "Wrote $out/cover.jpg and $out/cover-banner.jpg"
