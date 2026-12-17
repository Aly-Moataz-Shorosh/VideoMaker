#!/bin/sh
# bundle of the 'story' look only -> out/mlbundle (public = hardlinked slim dir)
rm -rf out/mlbundle out/tmp; mkdir -p out/tmp; export TEMP="$(cygpath -w "$PWD/out/tmp")" TMP="$(cygpath -w "$PWD/out/tmp")"
npx remotion bundle src/story/index.tsx --out-dir out/mlbundle --public-dir=out/mlpub --log=error; ls out/mlbundle/index.html
