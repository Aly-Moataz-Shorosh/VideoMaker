import React from 'react';
import {AbsoluteFill, Composition, continueRender, delayRender, registerRoot, staticFile} from 'remotion';
import {Main, TOTAL} from './Main';
import {C, Grain, Spray} from './kit';
import {AlyBust, AlyFull, YoussefBust, YoussefFull} from './people';
import {Thumb, ThumbWide} from './thumb';

if (typeof document !== 'undefined') for (const [n, f, w] of [['Cairo', 'Cairo.ttf', '200 1000'], ['Montserrat', 'Montserrat.ttf', '100 900'], ['ArefRuqaa', 'ArefRuqaa.ttf', '400 700']]) {
  const h = delayRender('font ' + n); new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load().then((x) => { (document.fonts as unknown as {add: (f: FontFace) => void}).add(x); continueRender(h); }); }
// svg <image> is not awaited by Remotion: load every texture / logo once, keep it in memory, only then draw
if (typeof document !== 'undefined') {
  const cols = ['navy', 'royal', 'blue', 'sky', 'cream', 'peach', 'pink', 'coral', 'violet', 'teal', 'amber'], list: string[] = [];
  for (const k of ['lin', 'rad']) for (const c of cols) for (const z of [256, 512, 1024]) list.push(`tex/${k}_${c}_${z}.png`);
  list.push('tex/paper.png', ...[0, 1, 2, 3].map((i) => `tex/grain${i}.png`), 'whatsapp.svg', 'messenger.svg', 'facebook.svg', 'instagram.svg', 'twitter.svg', 'claude.svg', 'codex.svg', 'chrome.svg', 'rm_globe.png', 'rm_shot.jpg', 'tiktok.svg', 'youtube-icon.svg', 'pdf/p05.jpg');
  const h = delayRender('textures', {timeoutInMilliseconds: 120000}); const keep: HTMLImageElement[] = ((window as unknown as {__tex: HTMLImageElement[]}).__tex = []);
  Promise.all(list.map((n) => { const i = new Image(); i.src = staticFile('projects/mylife/' + n); keep.push(i); return i.decode().catch(() => console.log('missing', n)); })).then(() => continueRender(h));
}
const Cast: React.FC = () => (
  <AbsoluteFill style={{background: C.navy}}>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width={1080} height={960} fill={C.royal} /><Spray c="peach" x={-200} y={-300} w={1480} kind="rad" o={0.95} /><Spray c="navy" x={0} y={420} w={1080} h={540} />
      <g transform="translate(285 440) scale(1.12)"><AlyBust mood="smile" look={[0.4, 0]} tilt={-2} /></g>
      <g transform="translate(800 380) scale(1.12)"><YoussefBust mood="smile" look={[-0.4, 0]} tilt={2} /></g>
      <rect y={960} width={1080} height={960} fill={C.sky} /><Spray c="pink" x={0} y={960} w={1080} h={960} /><rect y={1800} width={1080} height={120} fill={C.royal} />
      <g transform="translate(330 1810) scale(1.35)"><AlyFull mood="talk" /></g><g transform="translate(720 1810) scale(1.35)"><YoussefFull mood="laugh" /></g>
    </svg>
    <Grain />
  </AbsoluteFill>);
export const Root: React.FC = () => (<>
  <Composition id="cast" component={Cast} width={1080} height={1920} fps={30} durationInFrames={30} />
  <Composition id="mylife-thumb" component={Thumb} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={{v: 'a'}} />
  <Composition id="mylife-thumb-w" component={ThumbWide} width={1920} height={1080} fps={30} durationInFrames={1} />
  <Composition id="mylife" component={Main} width={1080} height={1920} fps={30} durationInFrames={TOTAL} />
</>);
registerRoot(Root);
