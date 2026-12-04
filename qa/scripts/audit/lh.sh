#!/bin/bash
# lh.sh <name> <url> : mobile + desktop lighthouse (perf, a11y, best practices, seo)
export CHROME_PATH=/opt/pw-browsers/chromium
for ff in mobile desktop; do
  extra=""; [ $ff = desktop ] && extra="--preset=desktop"
  npx lighthouse "$2" $extra --quiet --chrome-flags="--headless=new --no-sandbox" --only-categories=performance,accessibility,best-practices,seo --output=json --output=html --output-path=./lh-$1-$ff >/dev/null 2>&1
done
