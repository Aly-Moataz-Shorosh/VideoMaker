import React from 'react';
import {registerRoot, Composition} from 'remotion';
import {Vox} from './Vox';
import {Abstract} from './Abstract';
import {Fix, Stones} from './Room';
import {Khedive} from './Khedive';
import {Gear, Ask, Sep} from './Full';
import {Intro} from './Intro';
import {Outro} from './Outro';
import {Card, CARDS} from './Cards';
// Ramadan 2027 «كومبيوتر من الصفر», episode 1 style tests (2026-12-27). 30 fps, 1920x1080, small public dir: public_ram.
const L: [string, React.FC, number][] = [['r-vox', Vox, 300], ['r-abstract', Abstract, 270], ['r-fix', Fix, 204], ['r-stones', Stones, 702], ['r-khedive', Khedive, 327], ['r-gear', Gear, 222], ['r-ask', Ask, 250],
  ['r-sep', Sep, 90], ['r-intro', Intro, 306], ['r-outro', Outro, 288]];
registerRoot(() => <>{L.map(([id, C, n]) => <Composition key={id} id={id} component={C} durationInFrames={n} fps={30} width={1920} height={1080} />)}
  {CARDS.map((_, i) => <Composition key={i} id={`r-card${i + 1}`} component={Card} defaultProps={{i}} durationInFrames={1} fps={30} width={1920} height={1080} />)}</>);
