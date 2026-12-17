#!/bin/sh
# still of the 'story' look: sh still.sh <comp> <out.png> <frame> [props.json] [scale]
W="$(cygpath -w "$PWD/out/tmp")"; mkdir -p out/tmp; rm -f "$2"
for k in 1 2 3 4; do TEMP="$W" TMP="$W" npx remotion still ${BUNDLE:-src/story/index.tsx} $1 "$2" --frame=$3 ${4:+--props="$4"} --scale=${5:-1} --public-dir=out/mlpub --log=error --timeout=120000 2>&1 | tail -6; [ -f "$2" ] && break; done; rm -rf out/tmp/*
