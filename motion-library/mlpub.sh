#!/bin/sh
# slim public dir for the 'story' look (hardlinks): sh mlpub.sh -> out/mlpub
D=out/mlpub; rm -rf $D; mkdir -p $D/projects $D/sfx $D/fonts $D/logos
cp -rl public/projects/mylife $D/projects/; cp -l public/fonts/* $D/fonts/; cp -l public/sfx/*.wav $D/sfx/; cp -l public/logos/*.* $D/logos/
du -sh $D
