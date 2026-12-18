import React from 'react';
import {AbsoluteFill} from 'remotion';
import {Bub, C, Grain, Spray, rnd} from './kit';
import {PdfIcon, Sky, Svg, Tile} from './parts';
import {AlyFull} from './people';

/** reel cover (Aly 2026-12-18: all drawn like the motion + icons, no real face). v = 'a' | 'b' = the first two titles */
const BC = [[C.sky, 'blue'], [C.cream, 'peach'], [C.blue, 'navy'], [C.peach, 'coral'], [C.pink, 'violet'], [C.teal, 'royal']] as const;
const HILL = 1400;
const PILE = Array.from({length: 84}, (_, i) => {
  const row = Math.floor(i / 8), k = i % 8, half = 640 - row * 46;
  return {x: 540 + ((k + 0.5) / 8 - 0.5) * 2 * half + (row % 2 ? 40 : -20), y: 1960 - row * 56 - 40 * Math.cos(((k + 0.5) / 8 - 0.5) * 3), w: 150 + rnd(i, 1) * 110, h: 74 + rnd(i, 2) * 26, c: i % 6, r: (rnd(i, 3) - 0.5) * 24, side: (i % 2 ? 'l' : 'r') as 'l' | 'r'};
}).filter((b) => b.y > HILL - 10);
const TXT: Record<string, [string, string]> = {a: ['جمعت كل رسايلي من 2010 لـ 2026', 'مليون و700 ألف رسالة'], b: ['مليون و700 ألف رسالة في 17 سنة', 'مين أكتر حد\nكلّمته في حياتي؟']};
const gold: React.CSSProperties = {fontFamily: 'ArefRuqaa', fontWeight: 700, color: C.amber, textShadow: '0 0 26px rgba(255,178,62,.75), 0 0 70px rgba(255,140,40,.5), 0 6px 12px rgba(0,0,0,.45)', whiteSpace: 'pre-line', lineHeight: 1.12};

export const Thumb: React.FC<{v: string}> = ({v}) => {
  const [w, g] = TXT[v] ?? TXT.a, two = g.includes('\n');
  return (
    <AbsoluteFill style={{background: C.navy}}>
      <Svg>
        <Sky base={C.royal} glow="peach" gy={1250} stars={70} t={0.4} />
        <Spray c="cream" x={140} y={820} w={800} kind="rad" o={0.75} />
        {/* the story PDF glowing above him */}
        <g transform={`translate(540 ${two ? 700 : 655})`}><circle r={150} fill={C.amber} opacity={0.22} /><Spray c="amber" x={-190} y={-190} w={380} kind="rad" /></g>
        <PdfIcon x={540} y={two ? 700 : 655} s={0.72} r={-6} />
        {/* the apps all the chats came from */}
        <Tile x={190} y={1010} s={0.82} r={-9} src="whatsapp.svg" /><Tile x={890} y={975} s={0.82} r={8} src="messenger.svg" />
        <Tile x={150} y={1265} s={0.74} r={6} src="instagram.svg" /><Tile x={935} y={1235} s={0.74} r={-7} src="twitter.svg" />
        {/* small bubbles flying up from the hill to the pdf */}
        {[[330, 1170, 0], [755, 1150, 1], [270, 860, 2], [815, 840, 3], [350, 1300, 4], [735, 1290, 5]].map(([x, y, c], i) => <Bub key={i} x={x} y={y} w={96} h={58} c={BC[c][0]} sh={BC[c][1]} side={i % 2 ? 'r' : 'l'} rot={(rnd(i, 9) - 0.5) * 30} />)}
        {PILE.map((b, i) => <Bub key={i} x={b.x} y={b.y} w={b.w} h={b.h} c={BC[b.c][0]} sh={BC[b.c][1]} side={b.side} rot={b.r} lines={i % 3 ? 2 : 1} />)}
        <g transform={`translate(540 ${HILL}) scale(1.22)`}>
          <AlyFull mood="laugh" look={[0, -0.6]} armL="M-64 -312 L-124 -384 L-150 -470" armR="M64 -312 L124 -384 L150 -470" />
        </g>
      </Svg>
      <div dir="rtl" style={{position: 'absolute', left: 60, width: 960, top: 190, textAlign: 'center'}}>
        <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 58, color: '#fff', textShadow: '0 4px 14px rgba(0,0,0,.45)', whiteSpace: 'nowrap'}}>{w}</div>
        <div style={{...gold, fontSize: two ? 112 : 128, marginTop: 8}}>{g}</div>
      </div>
      <Grain />
    </AbsoluteFill>);
};

/** YouTube 16:9 version of cover a (Aly 2026-12-18): him on the hill LEFT, text RIGHT */
const HX = 520, HT = 850;
const PILE_W = Array.from({length: 96}, (_, i) => {
  const row = Math.floor(i / 8), k = i % 8, half = 560 - row * 44;
  return {x: HX + ((k + 0.5) / 8 - 0.5) * 2 * half + (row % 2 ? 34 : -18), y: 1120 - row * 52 - 36 * Math.cos(((k + 0.5) / 8 - 0.5) * 3), w: 140 + rnd(i, 1) * 100, h: 70 + rnd(i, 2) * 24, c: i % 6, r: (rnd(i, 3) - 0.5) * 24, side: (i % 2 ? 'l' : 'r') as 'l' | 'r'};
}).filter((b) => b.y > HT - 10);
export const ThumbWide: React.FC = () => (
  <AbsoluteFill style={{background: C.navy}}>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{position: 'absolute', inset: 0}}>
      <rect width={1920} height={1080} fill={C.royal} />
      <Spray c="navy" x={-100} y={-120} w={2120} h={760} dir="t" /><Spray c="peach" x={-460} y={160} w={1960} h={1300} kind="rad" o={0.95} />
      <Spray c="violet" x={1100} y={-200} w={1100} kind="rad" o={0.5} />
      {Array.from({length: 90}, (_, i) => <circle key={i} cx={rnd(i, 7) * 1920} cy={rnd(i, 8) * 700} r={1.6 + rnd(i, 9) * 3.2} fill={C.cream} opacity={0.3 + 0.6 * rnd(i, 5)} />)}
      <Spray c="cream" x={HX - 380} y={330} w={760} kind="rad" o={0.7} />
      <g transform={`translate(${HX} 205)`}><circle r={120} fill={C.amber} opacity={0.22} /><Spray c="amber" x={-160} y={-160} w={320} kind="rad" /></g>
      <PdfIcon x={HX} y={205} s={0.6} r={-6} />
      <Tile x={HX - 330} y={430} s={0.72} r={-9} src="whatsapp.svg" /><Tile x={HX + 330} y={405} s={0.72} r={8} src="messenger.svg" />
      <Tile x={HX - 370} y={650} s={0.64} r={6} src="instagram.svg" /><Tile x={HX + 375} y={630} s={0.64} r={-7} src="twitter.svg" />
      {[[HX - 205, 690, 0], [HX + 200, 675, 1], [HX - 250, 300, 2], [HX + 250, 290, 3], [HX - 175, 790, 4], [HX + 180, 780, 5]].map(([x, y, c], i) => <Bub key={i} x={x} y={y} w={84} h={50} c={BC[c][0]} sh={BC[c][1]} side={i % 2 ? 'r' : 'l'} rot={(rnd(i, 9) - 0.5) * 30} />)}
      {PILE_W.map((b, i) => <Bub key={i} x={b.x} y={b.y} w={b.w} h={b.h} c={BC[b.c][0]} sh={BC[b.c][1]} side={b.side} rot={b.r} lines={i % 3 ? 2 : 1} />)}
      <g transform={`translate(${HX} ${HT}) scale(1.0)`}>
        <AlyFull mood="laugh" look={[0, -0.6]} armL="M-64 -312 L-124 -384 L-150 -470" armR="M64 -312 L124 -384 L150 -470" />
      </g>
    </svg>
    <div dir="rtl" style={{position: 'absolute', left: 1000, width: 860, top: 540, transform: 'translateY(-50%)', textAlign: 'center'}}>
      <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 60, color: '#fff', textShadow: '0 4px 14px rgba(0,0,0,.45)', whiteSpace: 'nowrap'}}>جمعت كل رسايلي من 2010 لـ 2026</div>
      <div style={{...gold, fontSize: 168, marginTop: 10, whiteSpace: 'pre'}}>{'مليون و700\nألف رسالة'}</div>
    </div>
    <Grain />
  </AbsoluteFill>);
