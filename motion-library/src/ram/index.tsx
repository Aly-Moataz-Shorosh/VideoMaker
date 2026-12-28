import React from 'react';
import {registerRoot, Composition} from 'remotion';
import {OnSide} from './side';
import {Vox} from './Vox';
import {Abstract} from './Abstract';
import {Fix} from './Room';
import {Stones, Twenty, Hundred, AddSub} from './Shelf';
import {Sum, Table, TableAgain} from './Slate';
import {Egypt, Bases, Hasa, Abacus, Gap, Promise1} from './Wall';
import {Terms, Sure, Wheel1, Prog, Complex, Cubes, Apart} from './Think';
import {Span, Cubit, France, Platinum, Weights, Treaty, Milli, Slide} from './Units';
import {Khedive} from './Khedive';
import {Calcs, LoomEg, LoomJq, Chahine, RealCounter, Machines} from './Films';
import {Tree, Job, Domino, Tally, TensNote, Grandpa, Sevens, Say1, Say2, Double, Dates, Deal, JacqWho, Babbage, Fix2, Climb, Missing, Years, Verse, Census, Candle, Shrink} from './Story';
import {Gear3, Two, Three, Stencil, Rods, RealRule} from './Three';
import {Weave} from './Weave';
import {Ten, AnyThing, Zero, Ada, JobName} from './Extra';
import {Earth, Mars, Parts, Reader, Shepherd} from './Big';
import {Ask, Sep} from './Full';
import {Intro, JifTry, ShanTry} from './Intro';
import {Outro} from './Outro';
import {Card, CARDS} from './Cards';
import {ThumbA, ThumbB} from './Thumb';
// Ramadan 2027 «كومبيوتر من الصفر», episode 1 style tests (2026-12-27). 30 fps, 1920x1080, small public dir: public_ram.
const L: [string, React.FC, number][] = [['r-vox', Vox, 300], ['r-abstract', Abstract, 270], ['r-fix', Fix, 204], ['r-stones', Stones, 702], ['r-khedive', Khedive, 327], ['m10', Twenty, 708], ['m11', Hundred, 720], ['i-add', AddSub, 630], ['m13', Sum, 528], ['m41', Table, 408], ['m41b', TableAgain, 312], ['m08', Egypt, 552], ['i-bases', Bases, 990], ['i-hasa', Hasa, 942], ['m14', Abacus, 618], ['m17', Gap, 198], ['m03', Terms, 738], ['m12', Sure, 402], ['m18', Wheel1, 498], ['m42', Prog, 300], ['m57', Complex, 552], ['m69', Cubes, 498], ['m70', Apart, 462], ['i-span', Span, 510], ['m20', Cubit, 522], ['m21', France, 510], ['m22', Platinum, 948], ['m24', Weights, 284], ['m26', Treaty, 330], ['i-milli', Milli, 276], ['m28', Slide, 558], ['m19', Promise1, 360], ['r-gear', Gear3, 270], ['r-ask', Ask, 270],
  ['m39', Calcs, 909], ['m47', LoomEg, 450], ['m55', LoomJq, 180], ['m65', Chahine, 114], ['i-real', RealCounter, 480], ['m61', Machines, 810],
  ['m29', Tree, 402], ['m30', Job, 1140], ['i-error', Domino, 312], ['m31', Tally, 312], ['m33', TensNote, 252], ['m40', Grandpa, 264], ['m43', Sevens, 780], ['m44', Say1, 414], ['m56', Say2, 138], ['i-double', Double, 702], ['i-dates', Dates, 780], ['i-deal', Deal, 858], ['m50', JacqWho, 270], ['m58', Babbage, 678], ['fix2', Fix2, 210], ['m66', Climb, 360], ['m68', Missing, 618], ['m71', Years, 588], ['i-verse', Verse, 219], ['m73', Census, 612], ['m75', Candle, 378], ['m76', Shrink, 294],
  ['m35', Two, 1002], ['m36', Three, 600], ['m46', Stencil, 1560], ['m51', Rods, 2016], ['i-rule', RealRule, 162], ['i-ten', Ten, 558], ['i-any', AnyThing, 372], ['i-zero', Zero, 432], ['m62', Ada, 249], ['i-name', JobName, 267], ['m48', Weave, 798],
  ['i-earth', Earth, 552], ['m27', Mars, 522], ['m67', Parts, 183], ['m01', Reader, 612], ['m02', Shepherd, 930],
  ...[2, 3, 4, 5, 6, 7, 8].map((n) => [`sep${n}`, () => <Sep n={n} />, 90] as [string, React.FC, number]), ['try-shan', ShanTry, 90], ['try-jif', JifTry, 329], ['r-intro', Intro, 2415], ['r-outro', Outro, 1272]];
// which side: measured by montage/side.py (free space, his hand, his eyes) and then chosen here
const RIGHT = new Set(['m41b', 'i-zero', 'i-rule', 'm12', 'm13', 'm14', 'm17', 'm21', 'm22', 'm26', 'i-milli', 'm28', 'i-error', 'm43', 'm50', 'm58', 'fix2', 'm65', 'm66', 'm70', 'm71', 'm73', 'm75', 'm42', 'm24', 'i-double']), ROOM = new Set(['m03', 'm12', 'm18', 'm42', 'm57', 'm69', 'm70']);
const wrap: Record<string, React.FC> = Object.fromEntries(L.map(([id, C]) => [id, () => <OnSide s={RIGHT.has(id) ? 'r' : 'l'} room={ROOM.has(id)}><C /></OnSide>]));
registerRoot(() => <>{L.map(([id, , n]) => <Composition key={id} id={id} component={wrap[id]} durationInFrames={n} fps={30} width={1920} height={1080} />)}
  {CARDS.map((_, i) => <Composition key={i} id={`r-card${i + 1}`} component={Card} defaultProps={{i}} durationInFrames={1} fps={30} width={1920} height={1080} />)}
  <Composition id="thumb-a" component={ThumbA} durationInFrames={1} fps={30} width={1920} height={1080} /><Composition id="thumb-b" component={ThumbB} durationInFrames={1} fps={30} width={1920} height={1080} /></>);
