import React from 'react';
import {OffthreadVideo, Sequence} from 'remotion';
import {Bub, C, Col, Spray, ap, back, blinkAt, img, jit, lin, rnd, step12, useT, wave} from './kit';
import {AlyBust, AlyFull} from './people';

const Svg: React.FC<{children: React.ReactNode}> = ({children}) => <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>{children}</svg>;
const BC: [string, Col][] = [[C.sky, 'blue'], [C.cream, 'peach'], [C.blue, 'navy'], [C.peach, 'coral'], [C.pink, 'violet'], [C.royal, 'navy']];

/** 1.40-5.55 : every chat of 17 years falls from the sky and becomes the hill he stands on */
const N = 92;
const PILE = Array.from({length: N}, (_, i) => {
  const row = Math.floor(i / 8), k = i % 8, w = 150 + rnd(i, 1) * 110, half = 640 - row * 38;
  return {x: 540 + ((k + 0.5) / 8 - 0.5) * 2 * half + (row % 2 ? 40 : -20), y: 1930 - row * 54 - 46 * Math.cos(((k + 0.5) / 8 - 0.5) * 3), w, h: 74 + rnd(i, 2) * 26, c: i % 6, r: (rnd(i, 3) - 0.5) * 22, side: (i % 2 ? 'l' : 'r') as 'l' | 'r', at: 1.1 + 3.4 * ((54 * row - 194) / 400) + rnd(i, 4) * 0.3};
});
export const PileScene: React.FC = () => {
  const T = useT(), t = step12(T), g = lin(T, 1.2, 4.6), top = 1690 - 400 * g, z = 1.35 - 0.35 * lin(T, 1.3, 5.4);
  const year = Math.min(2026, 2010 + Math.floor(lin(T, 1.75, 4.75) * 16.99));
  return (
    <Svg>
      <g transform={`translate(540 ${1200 + 40 * (z - 1)}) scale(${z}) translate(-540 -1200)`}>
        <rect x={-300} y={-300} width={1680} height={2600} fill={C.royal} />
        <Spray c="navy" x={-300} y={-300} w={1680} h={1300} dir="t" /><Spray c="peach" x={-340} y={560} w={1760} h={1760} kind="rad" /><Spray c="cream" x={120} y={640} w={840} kind="rad" o={0.9} />
        {Array.from({length: 46}, (_, i) => <circle key={i} cx={rnd(i, 7) * 1500 - 210} cy={rnd(i, 8) * 900 - 260} r={1.6 + rnd(i, 9) * 3.4} fill={C.cream} opacity={0.35 + 0.6 * rnd(i + Math.floor(t * 6), 5)} />)}
        {/* the year, as a sun disc behind him */}
        <g transform={`translate(540 ${(1200 + (664 - 1200 - 40 * (z - 1)) / z).toFixed(1)}) scale(${(0.9 / z).toFixed(4)}) translate(-540 -676)`}><circle cx={540} cy={676} r={196} fill={C.peach} /><Spray c="cream" x={340} y={476} w={400} kind="rad" /><Spray d="M344 676 a196 196 0 1 0 392 0 a196 196 0 1 0 -392 0Z" c="coral" x={340} y={660} w={400} h={220} o={0.8} />
        <text x={540} y={680} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={128} fill={C.navy}>{year}</text></g>
        {PILE.map((b, i) => { const p = lin(T, b.at - 0.5, b.at); if (p <= 0) return null; const land = back(T, b.at - 0.02, 0.22); const y = b.y - (1 - p * p) * 1700, dx = b.x - 540, hi = 1 - lin(y, 880, 1180), sg = dx < 0 ? -1 : 1, x = 540 + dx + sg * Math.max(0, 470 - Math.abs(dx)) * hi;
          return <Bub key={i} x={x + jit(t, i, 1.2)} y={y} w={b.w} h={b.h} c={BC[b.c][0]} sh={BC[b.c][1]} side={b.side} rot={b.r + (1 - p) * 60 * (rnd(i, 6) - 0.5)} s={p < 1 ? 1 : 0.94 + 0.06 * land} lines={i % 3 ? 2 : 1} />; })}
        <g transform={`translate(540 ${top - 8 * Math.abs(Math.sin(t * 5))}) scale(1.16)`}>
          <AlyFull mood={T > 3.4 ? 'smile' : 'calm'} blink={blinkAt(t, 1)} look={[0, T < 3 ? -1 : 0]} armL={`M-64 -312 L-118 ${-262 + jit(t, 3, 6)} L${-150 + jit(t, 4, 6)} -330`} armR={`M64 -312 L118 ${-262 + jit(t, 5, 6)} L${150 + jit(t, 6, 6)} -330`} />
        </g>
        {/* a few bubbles close to the lens, out of focus */}
        {[0, 1, 2].map((i) => { const p = (lin(T, 1.4 + i * 1.2, 3 + i * 1.2)); return p > 0 && p < 1 ? <g key={i} style={{filter: 'blur(9px)'}}><Bub x={[40, 1060, 120][i]} y={-260 + p * 2500} w={420} h={190} c={[C.navy, C.royal, C.navy][i]} sh="navy" rot={-20 + p * 50} /></g> : null; })}
      </g>
    </Svg>);
};

/** 5.5-9.7 : sent and received planes, the four apps as lanterns, everything pours into one jar */
const APPS: {n: string; f: string; at: number; x: number; y: number; w: number}[] = [{n: 'whatsapp', f: 'whatsapp.svg', at: 7.54, x: 900, y: 652, w: 104}, {n: 'facebook', f: 'facebook.svg', at: 7.98, x: 660, y: 574, w: 104}, {n: 'instagram', f: 'instagram.svg', at: 8.54, x: 420, y: 574, w: 104}, {n: 'twitter', f: 'twitter.svg', at: 9.1, x: 180, y: 652, w: 104}];
const JAR = 'M350 1120 L730 1120 L730 1150 C780 1180 790 1220 790 1270 L790 1650 Q790 1700 740 1700 L340 1700 Q290 1700 290 1650 L290 1270 C290 1220 300 1180 350 1150Z';
const plane = (c: string, d: string) => <g><path d="M-70 -10 L80 -46 L-8 34Z" fill={c} /><path d="M80 -46 L-8 34 L-18 62 L-28 14Z" fill={d} /><path d="M80 -46 L-28 14 L-70 -10Z" fill={c} /></g>;
export const JarScene: React.FC = () => {
  const T = useT(), t = step12(T), fill = lin(T, 6.2, 9.6);
  const lvl = 1660 - 440 * fill;
  return (
    <Svg>
      <rect width={1080} height={1920} fill={C.sky} /><Spray c="royal" x={-100} y={-100} w={1280} h={900} dir="t" o={0.95} /><Spray c="pink" x={-100} y={700} w={1280} h={1300} /><Spray c="cream" x={140} y={860} w={800} kind="rad" o={0.9} />
      {[0, 1, 2].map((i) => <g key={i} transform={`translate(${((i * 470 + T * 34) % 1500) - 240} ${[820, 1010, 900][i]}) scale(${[1.1, 0.8, 0.9][i]})`} opacity={0.85}><path d="M-150 40 Q-160 -20 -90 -20 Q-70 -80 0 -60 Q60 -100 90 -30 Q160 -30 150 40Z" fill={C.cream} /><Spray d="M-150 40 Q-160 -20 -90 -20 Q-70 -80 0 -60 Q60 -100 90 -30 Q160 -30 150 40Z" c="peach" x={-160} y={-40} w={320} h={84} /></g>)}
      <path d={wave(1690, 14, 210, 0.6)} fill={C.royal} /><Spray d={wave(1690, 14, 210, 0.6)} c="navy" x={-60} y={1660} w={1200} h={300} />
      {/* one wire + lanterns */}
      <path d="M-40 560 Q80 520 180 518 Q300 450 420 440 L660 440 Q780 450 900 518 Q1000 520 1120 560" stroke={C.navy} strokeWidth={7} fill="none" />
      {APPS.map((a, i) => { const on = ap(T, a.at, 0.3), b = back(T, a.at - 0.02, 0.4), sw = Math.sin(t * 2.2 + i) * 3;
        return (<g key={a.n} transform={`rotate(${sw} ${a.x} ${a.y - 130})`}>
          <path d={`M${a.x} ${a.y - 134} L${a.x} ${a.y - 86}`} stroke={C.navy} strokeWidth={7} />
          <g opacity={on}><Spray c="cream" x={a.x - 230} y={a.y - 230} w={460} kind="rad" /></g>
          <g transform={`translate(${a.x} ${a.y}) scale(${0.9 + 0.14 * b * (1 - 0.3 * lin(T, a.at + 0.4, a.at + 0.8))})`}>
            <rect x={-88} y={-88} width={176} height={176} rx={48} fill={on > 0.02 ? C.cream : C.royal} /><Spray d="M-88 -40 L88 -40 L88 40 Q88 88 40 88 L-40 88 Q-88 88 -88 40Z" c={on > 0.02 ? 'peach' : 'navy'} x={-88} y={-40} w={176} h={128} o={0.7} />
            <image href={img(a.f)} x={-a.w / 2} y={-a.w / 2} width={a.w} height={a.w} opacity={0.12 + 0.88 * on} />
          </g>
          {/* messages pour from the lit lantern into the jar */}
          {on > 0 && Array.from({length: 9}, (_, k) => { const p = ((T - a.at) * 1.5 + k / 9) % 1; if (T - a.at < (1 - k / 9) / 1.5 && k > 0 && p < 0.0001) return null; const q = p * p;
            const x = a.x + (540 - a.x) * p + Math.sin(p * 7 + k) * 18, y = a.y + 110 + (1120 - a.y) * q; if ((T - a.at) * 1.5 < p) return null;
            return <Bub key={k} x={x} y={y} w={74} h={44} c={BC[(k + i) % 5][0]} sh={BC[(k + i) % 5][1]} side={k % 2 ? 'l' : 'r'} rot={Math.sin(p * 9 + k) * 30} s={0.7 + 0.3 * p} />; })}
        </g>); })}
      {/* sent / received */}
      {Array.from({length: 7}, (_, i) => { const p = lin(T, 5.55 + i * 0.16, 6.75 + i * 0.16); if (p <= 0 || p >= 1) return null; const out = i % 2 === 0;
        const x = out ? 300 - 420 * p + i * 10 : 1180 - 900 * p, y = out ? 1240 - 620 * p - 90 * Math.sin(p * 3) : 520 + 640 * p + i * 14 - 80 * Math.sin(p * 3);
        return <g key={i} transform={`translate(${x} ${y}) rotate(${out ? 30 + p * 14 : -24 + p * 14}) scale(${out ? -1.05 : -1.05} 1.05)`}>{plane(out ? C.peach : C.cream, out ? C.coral : C.peach)}</g>; })}
      {/* jar */}
      <path d={JAR} fill="rgba(255,240,210,.28)" /><clipPath id="jar"><path d={JAR} /></clipPath>
      <g clipPath="url(#jar)">
        {Array.from({length: 60}, (_, i) => { const row = Math.floor(i / 5), y = 1672 - row * 42; if (y < lvl) return null; const p = back(T, 6.2 + (row / 12) * 3.4, 0.3);
          return <Bub key={i} x={330 + (i % 5) * 105 + (row % 2 ? 26 : -10)} y={y - (1 - p) * 60} w={118} h={62} c={BC[(i * 5 + row) % 6][0]} sh={BC[(i * 5 + row) % 6][1]} side={i % 2 ? 'l' : 'r'} rot={(rnd(i, 2) - 0.5) * 26} lines={1} />; })}
        <Spray c="cream" x={260} y={1140} w={120} h={560} dir="l" o={0.7} />
      </g>
      <path d={JAR} fill="none" stroke={C.cream} strokeWidth={9} /><rect x={330} y={1086} width={420} height={42} rx={18} fill={C.navy} />
      <path d="M334 1300 L334 1580" stroke="#fff" strokeWidth={12} strokeLinecap="round" opacity={0.75} />
      <g transform={`translate(165 1700) scale(1.12)`}><AlyFull mood={T > 8 ? 'smile' : 'talk'} mouth={0.4} blink={blinkAt(t)} look={[1, -0.6]} armR={`M64 -312 L112 ${-300 + jit(t, 2, 5)} L${140} -350`} /></g>
    </Svg>);
};

/** 11.9-15 : the real clip of his two screens (blurred text) + the three who talk, each on his name */
export const BtsScene: React.FC<{from: number}> = ({from}) => {
  const T = useT(), t = step12(T);
  const who = [{x: 860, at: 12.36, l: 'Aly'}, {x: 540, at: 12.62, l: 'Claude'}, {x: 220, at: 13.3, l: 'Codex'}];
  return (<>
    <Sequence from={from}><OffthreadVideo src={img('bts2.mp4')} muted style={{width: 1080, height: 1920}} /></Sequence>
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(5,4,54,.62) 0%, rgba(5,4,54,.08) 30%, rgba(5,4,54,.05) 50%, rgba(5,4,54,.86) 74%)'}} />
    <Svg>
      {[0, 1].map((i) => { const a = who[i], b = who[i + 1], p = ap(T, b.at + 0.1, 0.4); return <path key={i} d={`M${a.x - 112} 1330 Q${(a.x + b.x) / 2} ${1270 + jit(t, i, 4)} ${a.x - 112 + (b.x + 112 - a.x + 112) * p} 1330`} stroke={C.cream} strokeWidth={6} strokeDasharray="4 18" strokeLinecap="round" fill="none" />; })}
      {who.map((w, i) => { const p = back(T, w.at, 0.4); if (p <= 0) return null; const talk = T > 14 && Math.floor((T - 14) * 4) % 3 === i;
        return (<g key={i} transform={`translate(${w.x} ${1330 - (talk ? 10 : 0)}) scale(${p})`}>
          <Spray c={(['sky', 'peach', 'violet'] as Col[])[i]} x={-210} y={-210} w={420} kind="rad" o={0.75} />
          <circle r={112} fill={i === 0 ? C.royal : C.cream} /><Spray d="M-112 0 a112 112 0 1 0 224 0 a112 112 0 1 0 -224 0Z" c={i === 0 ? 'peach' : 'peach'} x={-112} y={-30} w={224} h={142} o={i === 0 ? 0.9 : 0.6} />
          {i === 0 ? <g><clipPath id="me"><circle r={112} /></clipPath><g clipPath="url(#me)"><g transform="translate(0 6) scale(.62)"><AlyBust mood="talk" mouth={talk ? 0.8 : 0.15} look={[-1, 0]} blink={blinkAt(t)} /></g></g></g>
            : <image href={img(i === 1 ? 'claude.svg' : 'codex.svg')} x={-62} y={-62} width={124} height={124} transform={`rotate(${i === 1 ? t * 30 : 0})`} />}
          <circle r={112} fill="none" stroke={C.cream} strokeWidth={6} />
          <text y={168} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill="#fff">{w.l}</text>
        </g>); })}
      {T > 13.95 && Array.from({length: 5}, (_, i) => { const p = ((T - 13.95) * 1.1 + i * 0.2) % 1, dir = i % 2; const x = dir ? 740 - p * 400 : 340 + p * 400; return <Bub key={i} x={x} y={1180 - Math.sin(p * 3.14) * 70 - (i % 3) * 16} w={110} h={62} c={BC[i][0]} sh={BC[i][1]} side={dir ? 'r' : 'l'} lines={1} s={Math.sin(p * 3.14)} />; })}
    </Svg></>);
};
