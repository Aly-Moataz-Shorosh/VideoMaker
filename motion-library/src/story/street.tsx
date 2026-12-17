import React from 'react';
import {C, Col, Spray, blinkAt, jit, lin, rnd, step12, useT} from './kit';
import {AlyFull} from './people';
import {Person, ease} from './parts';

// song 2.35-7.0 : one old Cairo street, the camera walks along it with the song:
// «كل حاجة بتعملوها» = football with a friend, «كل حد بتشوفوه» = a neighbour says hello, «كل كلمة بتقولوها» = him with his grandmother at her door.
const G = 1520;
const HOUSES = Array.from({length: 12}, (_, i) => {
  const w = 300 + rnd(i, 1) * 120, h = 520 + rnd(i, 2) * 330; return {w, h, c: ['#5B4BB8', C.violet, '#47398F', '#8A5AA8'][i % 4], sh: (['navy', 'royal', 'navy', 'violet'] as Col[])[i % 4], k: i};
});
let acc = -420; const HX = HOUSES.map((h) => { const x = acc; acc += h.w + 6; return x; });

const House: React.FC<{x: number; w: number; h: number; c: string; sh: Col; k: number}> = ({x, w, h, c, sh, k}) => {
  const top = G - h, d = `M${x} ${G} L${x} ${top} L${x + w} ${top} L${x + w} ${G}Z`;
  const rows = Math.floor((h - 260) / 190);
  return (<g>
    <path d={d} fill={c} /><Spray d={d} c={sh} x={x} y={top} w={w} h={h} o={0.85} /><Spray d={d} c="peach" x={x + w * 0.55} y={top} w={w * 0.5} h={h} dir="r" o={0.55} />
    <rect x={x - 8} y={top - 22} width={w + 16} height={26} fill={C.deep} opacity={0.7} />
    {Array.from({length: rows}, (_, r) => [0, 1].map((j) => { const wx = x + w * (j ? 0.62 : 0.14), wy = top + 70 + r * 190, ww = w * 0.24, wh = 130; const lit = rnd(k * 7 + r * 2 + j, 3) > 0.45;
      return (<g key={r + '-' + j}>
        <path d={`M${wx} ${wy + wh} L${wx} ${wy + 30} Q${wx + ww / 2} ${wy - 10} ${wx + ww} ${wy + 30} L${wx + ww} ${wy + wh}Z`} fill={lit ? C.amber : C.deep} opacity={lit ? 0.9 : 0.75} />
        {/* mashrabiya */}
        {Array.from({length: 5}, (_, q) => <path key={q} d={`M${wx + (ww * (q + 0.5)) / 5} ${wy + 18} L${wx + (ww * (q + 0.5)) / 5} ${wy + wh}`} stroke={C.deep} strokeWidth={4} opacity={0.65} />)}
        {Array.from({length: 4}, (_, q) => <path key={'h' + q} d={`M${wx} ${wy + 40 + q * 25} L${wx + ww} ${wy + 40 + q * 25}`} stroke={C.deep} strokeWidth={4} opacity={0.65} />)}
        <rect x={wx - 10} y={wy + wh} width={ww + 20} height={12} fill={C.deep} opacity={0.6} /></g>); }))}
    <path d={`M${x + w * 0.38} ${G} L${x + w * 0.38} ${G - 150} Q${x + w * 0.5} ${G - 210} ${x + w * 0.62} ${G - 150} L${x + w * 0.62} ${G}Z`} fill={C.deep} opacity={0.85} />
  </g>);
};

const Grandma: React.FC<{x: number; t: number; smile: number}> = ({x, t, smile}) => {
  const bl = blinkAt(t, 0.7), nod = Math.sin(t * 2.4) * 2; // a slow old nod
  return (<g transform={`translate(${x} ${G})`}>
    {/* chair */}
    <path d="M-80 0 L-70 -160 M80 0 L70 -160 M-90 -160 L90 -160 M-74 -160 L-82 -380" stroke="#6B3E2E" strokeWidth={16} strokeLinecap="round" />
    {/* cane */}
    <path d="M150 0 L118 -250 Q112 -290 84 -284" stroke="#8A5A3A" strokeWidth={12} strokeLinecap="round" fill="none" />
    {/* black galabeya, hunched: the back rounds forward */}
    <path d="M-74 -170 C-104 -260 -96 -330 -40 -360 C0 -372 50 -350 70 -300 C84 -260 80 -210 74 -170 L118 -160 L124 -10 L70 -10 L64 -116 L-62 -140Z" fill="#1E1B3A" /><Spray d="M-74 -170 C-104 -260 -96 -330 -40 -360 C0 -372 50 -350 70 -300 C84 -260 80 -210 74 -170 L118 -160 L124 -10 L70 -10 L64 -116 L-62 -140Z" c="violet" x={-100} y={-370} w={230} h={370} dir="l" o={0.7} />
    <path d="M66 -14 L136 -14 L136 4 L62 4Z" fill={C.deep} />
    {/* thin old hands on the cane, prayer beads */}
    <path d="M30 -250 Q80 -262 110 -252" stroke="#1E1B3A" strokeWidth={26} strokeLinecap="round" fill="none" />
    <ellipse cx={116} cy={-252} rx={16} ry={13} fill="#D9A98C" /><path d="M106 -258 L126 -256 M106 -250 L124 -248" stroke="#A9725C" strokeWidth={2} />
    {Array.from({length: 9}, (_, i) => <circle key={i} cx={112 + Math.sin(i * 0.7) * 10} cy={-236 + i * 9} r={4.5} fill={C.amber} />)}
    <g transform={`translate(14 ${-6 + nod}) rotate(${8 + nod})`}>
      {/* black tarha with a thin cream edge, grey hair under it */}
      <path d="M-70 -322 C-84 -430 -44 -476 2 -478 C48 -476 84 -430 70 -322 C44 -292 -44 -292 -70 -322Z" fill="#14122E" />
      <path d="M-56 -350 C-60 -430 -30 -456 2 -458 C34 -456 62 -430 58 -350" fill="none" stroke={C.cream} strokeWidth={6} opacity={0.8} />
      <path d="M-46 -428 Q-20 -452 2 -446 Q24 -452 50 -428 L48 -414 Q2 -432 -44 -414Z" fill="#CFCBD6" /><path d="M-38 -424 Q-10 -440 8 -432 M14 -436 Q34 -436 44 -422" stroke="#9C98A8" strokeWidth={3} fill="none" />
      {/* face: paler, longer, sunken cheeks */}
      <path d="M-40 -414 C-44 -370 -30 -350 2 -346 C34 -350 46 -370 42 -414 C40 -430 -38 -430 -40 -414Z" fill="#D9A98C" />
      <Spray d="M-40 -414 C-44 -370 -30 -350 2 -346 C34 -350 46 -370 42 -414 C40 -430 -38 -430 -40 -414Z" c="coral" x={-44} y={-420} w={88} h={74} o={0.55} />
      {/* wrinkles: forehead, crow's feet, cheeks, chin */}
      <path d="M-24 -418 Q2 -424 28 -418 M-18 -411 Q2 -415 22 -411" stroke="#A9725C" strokeWidth={2.5} fill="none" strokeLinecap="round" />
      <path d="M-34 -396 l-7 -4 M-34 -391 l-8 0 M36 -396 l7 -4 M36 -391 l8 0" stroke="#A9725C" strokeWidth={2.5} strokeLinecap="round" />
      <path d="M-22 -382 Q-28 -368 -20 -358 M26 -382 Q32 -368 24 -358 M-8 -352 Q2 -348 12 -352" stroke="#A9725C" strokeWidth={3} fill="none" strokeLinecap="round" />
      {/* round glasses */}
      <circle cx={-15} cy={-397} r={13} fill="rgba(255,240,210,.18)" stroke="#5A4A3A" strokeWidth={3.5} /><circle cx={19} cy={-397} r={13} fill="rgba(255,240,210,.18)" stroke="#5A4A3A" strokeWidth={3.5} /><path d="M-2 -398 L6 -398" stroke="#5A4A3A" strokeWidth={3} />
      <path d={`M-21 -397 q6 ${bl ? 0 : -4} 12 0 M13 -397 q6 ${bl ? 0 : -4} 12 0`} stroke={C.deep} strokeWidth={3.5} fill="none" strokeLinecap="round" />
      <path d="M2 -392 Q6 -380 0 -376" stroke="#A9725C" strokeWidth={3} fill="none" strokeLinecap="round" />
      {/* toothless smile, thin lips */}
      <path d={`M-10 -366 Q2 ${-361 + 5 * smile} 14 -366`} stroke="#8A3E36" strokeWidth={4} fill="none" strokeLinecap="round" />
    </g>
  </g>);
};

export const Street: React.FC = () => {
  const T = useT(), t = step12(T);
  const cam = 1100 * ease(T, 3.4, 3.95) + 1100 * ease(T, 4.7, 5.2) + 60 * lin(T, 5.2, 7);
  const L1 = 360, L2 = 1540, L3 = 2660; // where he stands in each memory
  // football: ping-pong between him and the friend
  const u = ((T - 2.35) / 0.62) % 2, side = u < 1 ? u : 2 - u, bx = L1 + 60 + 300 * side, by = G - 34 - 190 * Math.sin(Math.PI * (u % 1));
  const kickA = T < 3.6 && (u % 2) < 0.12, kickB = T < 3.6 && Math.abs((u % 2) - 1) < 0.12;
  const shake = T > 4.05 && T < 4.75, wave = T > 3.62 && T < 4.05, hug = T > 5.05;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
      <rect width={1080} height={1920} fill={C.violet} /><Spray c="navy" x={-100} y={-120} w={1280} h={1050} dir="t" /><Spray c="peach" x={-200} y={300} w={1480} h={1100} kind="rad" />
      <circle cx={700} cy={700} r={170} fill={C.cream} /><Spray c="cream" x={330} y={330} w={740} kind="rad" o={0.9} />
      {Array.from({length: 26}, (_, i) => <circle key={i} cx={rnd(i, 1) * 1080} cy={rnd(i, 2) * 520} r={1.5 + rnd(i, 3) * 3} fill={C.cream} opacity={0.25 + 0.6 * rnd(i + Math.floor(t * 5), 4)} />)}
      {/* far: domes and a minaret, slow */}
      <g transform={`translate(${-cam * 0.35} 0)`}>
        {[200, 900, 1500].map((x, i) => <g key={i}><path d={`M${x - 150} 1060 Q${x} ${880 - i * 30} ${x + 150} 1060Z`} fill={C.navy} opacity={0.55} /><rect x={x + 230} y={700 + i * 40} width={34} height={380} fill={C.navy} opacity={0.55} /><path d={`M${x + 222} ${700 + i * 40} L${x + 247} ${640 + i * 40} L${x + 272} ${700 + i * 40}Z`} fill={C.navy} opacity={0.55} /></g>)}
      </g>
      <g transform={`translate(${-cam} 0)`}>
        {HOUSES.map((h, i) => <House key={i} x={HX[i]} {...h} />)}
        {/* string of lanterns and little flags across the street */}
        {[0, 1, 2, 3].map((k) => { const x0 = -200 + k * 1000, x1 = x0 + 980, y0 = 860 + (k % 2) * 40; const d = `M${x0} ${y0} Q${(x0 + x1) / 2} ${y0 + 120} ${x1} ${y0}`;
          return (<g key={k}><path d={d} stroke={C.deep} strokeWidth={4} fill="none" />
            {Array.from({length: 14}, (_, j) => { const p = (j + 0.5) / 14, x = x0 + (x1 - x0) * p, y = y0 + 240 * p * (1 - p) * 1, sw = jit(t, j + k * 20, 4);
              return j % 4 === 1 ? <g key={j} transform={`translate(${x} ${y}) rotate(${sw})`}><path d="M0 0 L0 18" stroke={C.deep} strokeWidth={3} /><path d="M-18 18 L18 18 L12 70 L-12 70Z" fill={C.amber} /><Spray c="cream" x={-60} y={-16} w={120} kind="rad" o={0.8} /></g>
                : <path key={j} d={`M${x - 20} ${y} L${x + 20} ${y} L${x} ${y + 44}Z`} fill={[C.coral, C.teal, C.cream, C.pink][j % 4]} transform={`rotate(${sw} ${x} ${y})`} />; })}</g>); })}
        {/* ground */}
        <rect x={-600} y={G} width={4200} height={500} fill={C.navy} /><Spray c="violet" x={-600} y={G - 10} w={4200} h={180} dir="t" o={0.8} />
        {Array.from({length: 40}, (_, i) => <rect key={i} x={-400 + i * 95 + (i % 2) * 30} y={G + 40 + (i % 3) * 60} width={70} height={14} rx={7} fill={C.violet} opacity={0.5} />)}
        {/* grandmother's door, warm light */}
        <path d={`M${L3 + 120} ${G} L${L3 + 120} ${G - 330} Q${L3 + 230} ${G - 430} ${L3 + 340} ${G - 330} L${L3 + 340} ${G}Z`} fill={C.amber} /><Spray c="cream" x={L3 - 60} y={G - 560} w={600} kind="rad" />
        {/* 1: football */}
        <ellipse cx={bx} cy={G + 4} rx={26 - 10 * Math.sin(Math.PI * (u % 1))} ry={6} fill={C.deep} opacity={0.6} />
        <g transform={`translate(${L1} ${G}) scale(1.05)`}><AlyFull mood={T < 3.6 ? 'laugh' : 'smile'} look={[1, 0]} blink={blinkAt(t)} armL={kickA ? 'M-64 -312 L-120 -360 L-150 -420' : 'M-64 -312 L-104 -240 L-92 -170'} armR={kickA ? 'M64 -312 L120 -360 L150 -420' : 'M64 -312 L104 -240 L92 -170'} /></g>
        <Person x={L1 + 470} y={G} s={1.12} c="#2A2370" sh="violet" walk={kickB ? 0.1 : 0} />
        {T < 3.7 && <g transform={`translate(${bx} ${by}) rotate(${T * 400})`}><circle r={32} fill={C.cream} /><path d="M0 -14 L13 -4 L8 12 L-8 12 L-13 -4Z" fill={C.deep} /><path d="M0 -14 L0 -32 M13 -4 L30 -10 M8 12 L18 26 M-8 12 L-18 26 M-13 -4 L-30 -10" stroke={C.deep} strokeWidth={4} /></g>}
        {/* 2: a neighbour says hello, they shake hands */}
        <g transform={`translate(${L2} ${G}) scale(1.05)`}><AlyFull mood="smile" look={[1, 0]} blink={blinkAt(t, 0.5)} armR={shake ? `M64 -312 L130 ${-262 + Math.sin(t * 14) * 8} L190 ${-276 + Math.sin(t * 14) * 10}` : wave ? 'M64 -312 L118 -380 L136 -450' : 'M64 -312 L104 -240 L92 -170'} /></g>
        <Person x={L2 + 330} y={G} s={1.12} c="#2A2370" sh="violet" />
        <path d={shake ? `M${L2 + 290} ${G - 200} L${L2 + 248} ${G - 236} L${L2 + 206} ${G - 290 + Math.sin(t * 14) * 10}` : wave ? `M${L2 + 370} ${G - 200} L${L2 + 420} ${G - 270} L${L2 + 412 + Math.sin(t * 16) * 18} ${G - 350}` : `M${L2 + 290} ${G - 196} L${L2 + 280} ${G - 120} L${L2 + 288} ${G - 60}`} stroke="#2A2370" strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" fill="none" />
        {/* 3: his grandmother at her door */}
        <Grandma x={L3 + 330} t={t} smile={lin(T, 5.0, 5.4)} />
        <g transform={`translate(${L3 + 120} ${G}) rotate(${hug ? 9 : 0}) scale(1.05)`}><AlyFull mood="smile" look={[1, 0.4]} blink={T > 5.4 && T < 6.2} armR={hug ? 'M64 -312 L150 -310 L236 -286' : 'M64 -312 L104 -240 L92 -170'} /></g>
        {T > 5.27 && [0, 1, 2].map((i) => { const p = lin(T, 5.27 + i * 0.25, 6.6 + i * 0.25); return p > 0 && p < 1 ? <path key={i} d="M0 14 C-34 -12 -18 -40 0 -20 C18 -40 34 -12 0 14Z" transform={`translate(${L3 + 300 + (i - 1) * 70} ${G - 560 - 260 * p}) scale(${1.2 - 0.3 * p})`} fill={i === 1 ? C.cream : C.coral} opacity={Math.min(1, (1 - p) * 3)} /> : null; })}
      </g>
      <Spray c="navy" x={-200} y={1600} w={1480} h={420} o={0.8} />
    </svg>);
};
