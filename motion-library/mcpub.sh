#!/bin/sh
# slim public dir for the motion-course shorts (style 32): hardlinks only (public/ is 3 GB; Remotion copies public into TEMP on every bundle)
# usage (from motion-library): sh mcpub.sh <id> [<id> ...]  -> out/mcpub
D=out/mcpub; rm -rf $D; mkdir -p $D/projects/mcshorts $D/sfx $D/bg $D/fonts
for f in public/fonts/*; do ln "$f" $D/fonts/ 2>/dev/null || cp "$f" $D/fonts/; done
for f in public/bg/grain_*.png; do ln "$f" $D/bg/; done
for s in whoosh_1 whoosh_2 swoop_down pop_2 magic ding; do ln public/sfx/$s.wav $D/sfx/; done
for x in handles thumbs; do mkdir -p $D/projects/mcshorts/$x; for f in public/projects/mcshorts/$x/*; do ln "$f" $D/projects/mcshorts/$x/; done; done
for id in "$@"; do mkdir -p $D/projects/mcshorts/$id; for f in public/projects/mcshorts/$id/*; do ln "$f" $D/projects/mcshorts/$id/; done; done
du -sh $D
