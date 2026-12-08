import React from 'react';
import {ap, vis, lerp, bits, T, Led, Wire, Flow, Battery, Resistor, Switch, Gate, gateFn, BitRow, bitW, Chip, Box, Arrow, Bit, Tag, INK, DIM, CARD, LINE, RED, ON, W} from './kit';

// Scenes intro .. L14. Every scene draws inside the 1680 x 600 stage. t = seconds since the scene started,
// L / E = line starts / ends (scene time), wt(line, word) = time that word is said (scene time).
export type SP = {t: number; L: number[]; E: number[]; d: number; wt: (i: number, w: string) => number; sim: any; col: string; talk: number};

const cyc = (t: number, a: number, per: number, n: number) => (t < a ? 0 : Math.floor((t - a) / per) % n);
const IN4 = [[0, 0], [0, 1], [1, 0], [1, 1]];

export const Transistor: React.FC<{x: number; y: number; on: number; s?: number}> = ({x, y, on, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {on > 0.02 ? <circle r={92} fill={ON} opacity={0.18 * on} /> : null}
    <circle r={70} fill={CARD} stroke={INK} strokeWidth={4} />
    <line x1={-25} y1={-40} x2={-25} y2={40} stroke={INK} strokeWidth={8} />
    <line x1={-70} y1={0} x2={-25} y2={0} stroke={INK} strokeWidth={5} />
    <line x1={-25} y1={-16} x2={30} y2={-58} stroke={INK} strokeWidth={5} />
    <line x1={-25} y1={16} x2={30} y2={58} stroke={INK} strokeWidth={5} />
    <path d="M30,58 L8,52 L20,38 Z" fill={INK} />
  </g>
);

// ---------------- INTRO ----------------
export const Intro: React.FC<SP> = ({t, L, talk}) => {
  const seven = ap(t, L[1] + 0.3, 1.6);
  const worlds = ap(t, L[3] - 0.1);
  return (
    <g>
      <Bit x={360} y={330} s={2.7} t={t} talk={talk} mood={t > L[1] && t < L[2] ? 'think' : 'happy'} />
      <g opacity={vis(t, 0.2, L[1] + 0.2)}>
        <T x={1080} y={250} s={84} w={900}>COMPUTER</T>
        <T x={1080} y={350} s={84} w={900} c={RED}>FROM SCRATCH</T>
      </g>
      <g opacity={vis(t, L[1], L[2] + 0.3)}>
        <Box x={820} y={70} w={520} h={460} r={14} fill="#fffdf7" c={LINE} />
        {Array.from({length: 9}, (_, i) => <line key={i} x1={840} x2={1320} y1={130 + i * 46} y2={130 + i * 46} stroke="#dfe8f5" strokeWidth={2} />)}
        <path d="M960,170 L1190,165 Q1120,280 1060,460" fill="none" stroke="#2b4fa8" strokeWidth={22} strokeLinecap="round" strokeLinejoin="round"
          strokeDasharray={800} strokeDashoffset={800 * (1 - seven)} />
        <path d="M1010,320 L1150,316" fill="none" stroke="#2b4fa8" strokeWidth={18} strokeLinecap="round" strokeDasharray={160} strokeDashoffset={160 * (1 - ap(t, L[1] + 1.7, 0.4))} />
        <T x={1430} y={300} s={90} w={900} c={RED} o={ap(t, L[1] + 2.0)}>?</T>
      </g>
      <g opacity={vis(t, L[2], L[3] + 0.2)}>
        {Array.from({length: 6}, (_, i) => {
          const k = ap(t, L[2] + 0.3 + i * 0.35, 0.5);
          const y = 500 - i * 74;
          return <g key={i} opacity={k} transform={`translate(0 ${(1 - k) * -60})`}>
            <rect x={940} y={y} width={300} height={62} rx={10} fill="#1d2430" />
            <T x={1090} y={y + 32} s={22} c="#fff" w={700}>{['electricity', 'gates', 'adding', 'the machine', 'programs', 'a brain'][i]}</T>
          </g>;
        })}
        <T x={1400} y={290} s={26} c={DIM} o={ap(t, L[2] + 1.5)} a="start">one black box</T>
        <T x={1400} y={326} s={26} c={DIM} o={ap(t, L[2] + 1.5)} a="start">at a time</T>
      </g>
      <g opacity={worlds}>
        {Object.entries(W).map(([k, [name, emo, col, bg]], i) => {
          const x = 760 + (i % 3) * 310, y = 140 + Math.floor(i / 3) * 190, kk = ap(t, L[3] + i * 0.28, 0.4);
          return <g key={k} opacity={kk} transform={`translate(${x} ${y + (1 - kk) * 30})`}>
            <rect x={0} y={0} width={290} height={160} rx={18} fill={bg} stroke={col} strokeWidth={4} />
            <text x={145} y={58} fontSize={52} textAnchor="middle" dominantBaseline="middle">{emo}</text>
            <T x={145} y={122} s={24} w={800} c={INK}>{name}</T>
          </g>;
        })}
        <Tag x={1225} y={545} text="6 WORLDS · 30 LEVELS" s={28} o={ap(t, L[3] + 1.8)} />
      </g>
    </g>
  );
};

// ---------------- L0 electricity ----------------
export const L0: React.FC<SP> = ({t, L}) => {
  const fl = ap(t, L[1] + 0.2, 0.8);
  const loop: [number, number][] = [[300, 230], [300, 110], [1050, 110], [1050, 470], [300, 470], [300, 370]];
  const mm = ap(t, L[3]);
  const val = (5 * ap(t, L[3] + 0.5, 1.2)).toFixed(2);
  return (
    <g>
      <Wire d="M300,230 L300,110 L1050,110 L1050,470 L300,470 L300,370" on={fl} />
      <Flow pts={loop} t={t} on={fl} n={22} />
      <Battery x={300} y={300} />
      <Led x={680} y={86} on={fl} />
      <g opacity={ap(t, L[2] + 0.2)}><Tag x={300} y={560} text="PUSH = VOLTAGE (V)" bg={ON} c={INK} s={24} /></g>
      <g opacity={ap(t, L[2] + 1.6)}><Tag x={800} y={560} text="FLOW = CURRENT (A)" bg="#2D7FF9" s={24} /></g>
      <g opacity={mm} transform={`translate(${(1 - mm) * 60} 0)`}>
        <Wire d="M1050,200 C1180,200 1200,250 1310,250" c="#c0392b" w={5} />
        <Wire d="M1050,420 C1180,420 1200,380 1310,380" c={INK} w={5} />
        <rect x={1300} y={110} width={260} height={400} rx={26} fill="#F5C400" stroke={INK} strokeWidth={4} />
        <rect x={1330} y={140} width={200} height={100} rx={10} fill="#cfe3c8" stroke={INK} strokeWidth={3} />
        <T x={1430} y={192} s={48} w={800} mono>{val}</T>
        <T x={1430} y={270} s={24} w={800}>V</T>
        <circle cx={1430} cy={390} r={62} fill="#2b2f3a" stroke={INK} strokeWidth={3} />
        <line x1={1430} y1={390} x2={1430 + 40 * Math.cos(-2.2 + ap(t, L[3] + 0.3) * 1.6)} y2={390 + 40 * Math.sin(-2.2 + ap(t, L[3] + 0.3) * 1.6)} stroke="#fff" strokeWidth={8} strokeLinecap="round" />
        <T x={1430} y={480} s={20} c={INK}>MULTIMETER</T>
      </g>
    </g>
  );
};

// ---------------- L1 circuit ----------------
export const L1: React.FC<SP> = ({t, L}) => {
  const open = ap(t, L[3] + 0.5, 0.3);
  const fl = ap(t, L[1] + 0.3, 0.6) * (1 - open);
  const loop: [number, number][] = [[250, 230], [250, 110], [1150, 110], [1150, 470], [250, 470], [250, 370]];
  return (
    <g>
      <Wire d="M250,230 L250,110 L1150,110 L1150,470 L760,470 M640,470 L250,470 L250,370" on={fl} />
      <Flow pts={loop} t={t} on={fl} n={22} speed={120} />
      <Battery x={250} y={300} />
      <Led x={600} y={86} on={fl} />
      <T x={600} y={30} s={24} c={DIM} o={ap(t, L[1])}>LED</T>
      <rect x={1110} y={230} width={80} height={140} fill="#FFF8EC" />
      <Resistor x={1150} y={300} vertical hi={vis(t, L[2], L[3] + 0.2)} />
      <T x={1280} y={300} s={24} c={DIM} a="start" o={ap(t, L[1])}>RESISTOR</T>
      <rect x={640} y={450} width={120} height={40} fill="#FFF8EC" />
      <Switch x={700} y={470} closed={1 - open} />
      <g opacity={vis(t, L[2] + 0.4, L[3] + 0.2)}><Tag x={1420} y={400} text="LESS CURRENT = SAFE LED" bg="#14A660" s={22} /></g>
      <g opacity={ap(t, L[3] + 0.7)}><Tag x={700} y={560} text="OPEN LOOP = NO FLOW" bg={RED} s={24} /></g>
    </g>
  );
};

// ---------------- L2 switches & gates ----------------
const Truth: React.FC<{x: number; y: number; rows: number[][]; cur: number; head: string[]; o?: number}> = ({x, y, rows, cur, head, o = 1}) => (
  <g opacity={o}>
    {head.map((h, j) => <T key={j} x={x + j * 70} y={y} s={22} c={DIM} w={800}>{h}</T>)}
    {rows.map((r, i) => (
      <g key={i}>
        {i === cur ? <rect x={x - 35} y={y + 22 + i * 38} width={head.length * 70} height={34} rx={8} fill={ON} opacity={0.45} /> : null}
        {r.map((v, j) => <T key={j} x={x + j * 70} y={y + 40 + i * 38} s={24} w={j === r.length - 1 ? 900 : 700} c={j === r.length - 1 && v ? RED : INK}>{v}</T>)}
      </g>
    ))}
  </g>
);

export const L2: React.FC<SP> = ({t, L}) => {
  const pan = (i: number) => ap(t, L[i + 1] - 0.1);
  const gates = ap(t, L[4]);
  const P = [0, 570, 1140];
  const iA = cyc(t, L[1] + 0.6, 0.9, 4), iO = cyc(t, L[2] + 0.6, 0.9, 4), iN = cyc(t, L[3] + 0.6, 1.1, 2);
  const [a1, b1] = IN4[iA], [a2, b2] = IN4[iO];
  const andOn = t > L[1] + 0.6 ? a1 & b1 : 0, orOn = t > L[2] + 0.6 ? a2 | b2 : 0, notOn = t > L[3] + 0.6 ? 1 - iN : 1;
  return (
    <g>
      {/* AND: two switches in a line */}
      <g opacity={pan(0) * 0.85 + 0.15} transform={`translate(${P[0]} 0)`}>
        <Tag x={130} y={30} text="AND" bg="#F5A300" s={28} />
        <g opacity={gates} transform="translate(300 30) scale(0.5)"><Gate type="AND" x={0} y={0} /></g>
        <T x={30} y={110} s={26} w={900}>+</T><T x={30} y={330} s={30} w={900}>−</T>
        <Wire d="M50,110 L110,110 M190,110 L270,110 M350,110 L460,110 L460,180 M460,260 L460,330 L50,330" on={andOn} />
        <Switch x={150} y={110} closed={t > L[1] + 0.6 ? a1 : 1} label="A" />
        <Switch x={310} y={110} closed={t > L[1] + 0.6 ? b1 : 1} label="B" />
        <Led x={460} y={215} on={andOn} />
        <Truth x={120} y={395} head={['A', 'B', 'LED']} rows={IN4.map(([a, b]) => [a, b, a & b])} cur={t > L[1] + 0.6 ? iA : -1} />
      </g>
      {/* OR: side by side */}
      <g opacity={pan(1) * 0.85 + 0.15} transform={`translate(${P[1]} 0)`}>
        <Tag x={130} y={30} text="OR" bg="#F5A300" s={28} />
        <g opacity={gates} transform="translate(300 30) scale(0.5)"><Gate type="OR" x={0} y={0} /></g>
        <T x={30} y={110} s={26} w={900}>+</T><T x={30} y={330} s={30} w={900}>−</T>
        <Wire d="M50,110 L120,110 L120,95 L190,95 M120,110 L120,180 L190,180 M270,95 L360,95 L360,180 M270,180 L360,180 M360,140 L460,140 L460,180 M460,260 L460,330 L50,330" on={orOn} />
        <Switch x={230} y={95} closed={t > L[2] + 0.6 ? a2 : 0} label="" />
        <Switch x={230} y={180} closed={t > L[2] + 0.6 ? b2 : 0} label="" />
        <T x={232} y={60} s={22} c={DIM}>A</T><T x={232} y={225} s={22} c={DIM}>B</T>
        <Led x={460} y={215} on={orOn} />
        <Truth x={120} y={395} head={['A', 'B', 'LED']} rows={IN4.map(([a, b]) => [a, b, a | b])} cur={t > L[2] + 0.6 ? iO : -1} />
      </g>
      {/* NOT: a button that steals the current */}
      <g opacity={pan(2) * 0.85 + 0.15} transform={`translate(${P[2]} 0)`}>
        <Tag x={130} y={30} text="NOT" bg="#F5A300" s={28} />
        <g opacity={gates} transform="translate(300 30) scale(0.5)"><Gate type="NOT" x={0} y={0} /></g>
        <T x={30} y={110} s={26} w={900}>+</T><T x={30} y={330} s={30} w={900}>−</T>
        <Wire d="M50,110 L120,110 M200,110 L460,110 L460,180 M460,260 L460,330 L50,330 M300,110 L300,180 M300,260 L300,330" on={notOn} />
        <Resistor x={160} y={110} />
        <Switch x={300} y={220} closed={t > L[3] + 0.6 ? iN : 0} vertical />
        <T x={250} y={220} s={22} c={DIM} a="end">A</T>
        <Led x={460} y={215} on={notOn} />
        <Truth x={150} y={395} head={['A', 'LED']} rows={[[0, 1], [1, 0]]} cur={t > L[3] + 0.6 ? iN : -1} />
      </g>
    </g>
  );
};

// ---------------- L3 relay ----------------
export const L3: React.FC<SP> = ({t, L}) => {
  const st = L[1] + 0.8;
  const ph = t < st ? -1 : (t - st) % 2.4;
  const on = ph >= 0 && ph < 1.2 ? 1 : 0;
  const pull = on ? ap(ph, 0, 0.12) : 1 - ap(ph, 1.2, 0.12);
  return (
    <g>
      <T x={400} y={30} s={24} c={DIM} w={800}>CIRCUIT 1: YOU PRESS</T>
      <T x={1150} y={30} s={24} c={DIM} w={800}>CIRCUIT 2: THE RELAY PRESSES</T>
      {/* circuit 1 */}
      <Wire d="M140,110 L200,110 M280,110 L560,110 L560,190 M560,410 L560,490 L140,490 L140,110" on={on} />
      <Switch x={240} y={110} closed={on} label="BUTTON" />
      <rect x={510} y={190} width={100} height={220} rx={16} fill="#c9853d" stroke={INK} strokeWidth={4} />
      {Array.from({length: 8}, (_, i) => <path key={i} d={`M505,${205 + i * 25} Q560,${195 + i * 25} 615,${205 + i * 25}`} stroke="#8a4f12" strokeWidth={5} fill="none" />)}
      <T x={560} y={445} s={22} c={DIM}>COIL</T>
      {on ? [0, 1, 2].map((i) => <ellipse key={i} cx={560} cy={300} rx={90 + i * 40} ry={140 + i * 30} fill="none" stroke="#2D7FF9" strokeWidth={3} opacity={0.5 - i * 0.13} strokeDasharray="10 10" />) : null}
      {/* armature + circuit 2 */}
      <line x1={700} y1={300} x2={700 + 160 * Math.cos((-30 + 30 * pull) * Math.PI / 180)} y2={300 + 160 * Math.sin((-30 + 30 * pull) * Math.PI / 180)} stroke={INK} strokeWidth={10} strokeLinecap="round" />
      <circle cx={700} cy={300} r={12} fill={INK} />
      <circle cx={860} cy={300} r={10} fill={INK} />
      <Wire d="M860,300 L1000,300 L1000,110 L1500,110 L1500,190 M1500,270 L1500,490 L700,490 L700,312" on={pull} />
      <Led x={1500} y={225} on={pull} r={30} />
      {on && ph < 0.3 ? <T x={800} y={210} s={44} w={900} c={RED}>CLICK!</T> : null}
      <g opacity={ap(t, L[2] + 1.2)}>
        <Tag x={500} y={565} text="SLOW" bg={RED} s={26} />
        <Tag x={840} y={565} text="NOISY" bg={RED} s={26} />
        <Tag x={1180} y={565} text="IT MOVES" bg={RED} s={26} />
      </g>
    </g>
  );
};

// ---------------- L4 diode ----------------
const Diode: React.FC<{x: number; y: number; flip?: boolean; s?: number}> = ({x, y, flip, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${(flip ? -1 : 1) * s} ${s})`}>
    <path d="M-40,-40 L30,0 L-40,40 Z" fill={CARD} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <line x1={34} y1={-42} x2={34} y2={42} stroke={INK} strokeWidth={8} />
  </g>
);
export const L4: React.FC<SP> = ({t, L}) => {
  const lat = ap(t, L[1] + 0.5, 0.8);
  const dio = vis(t, L[2], L[3] + 0.3), leds = ap(t, L[3] + 0.2);
  return (
    <g>
      <g opacity={vis(t, 0, L[2] + 0.2)}>
        <path d="M80,480 Q260,250 440,480 Z" fill="#E9C98E" stroke="#b78f4a" strokeWidth={4} />
        {Array.from({length: 40}, (_, i) => <circle key={i} cx={130 + ((i * 53) % 260)} cy={470 - ((i * 37) % 160) * (0.5 + 0.5 * Math.sin(i))} r={3} fill="#b78f4a" />)}
        <T x={260} y={530} s={26} c={DIM}>SAND</T>
        <Arrow x1={480} y1={380} x2={640} y2={380} k={lat} />
        <g opacity={lat}>
          {Array.from({length: 20}, (_, i) => {
            const x = 740 + (i % 5) * 120, y = 170 + Math.floor(i / 5) * 105;
            return <g key={i}>
              {i % 5 < 4 ? <line x1={x} y1={y} x2={x + 120} y2={y} stroke={DIM} strokeWidth={4} /> : null}
              {i < 15 ? <line x1={x} y1={y} x2={x} y2={y + 105} stroke={DIM} strokeWidth={4} /> : null}
              <circle cx={x} cy={y} r={32} fill={i === 7 || i === 13 ? '#F26B1D' : '#9aa6b8'} stroke={INK} strokeWidth={3} />
              <T x={x} y={y + 1} s={20} c="#fff" w={800}>{i === 7 || i === 13 ? 'P' : 'Si'}</T>
            </g>;
          })}
          <Tag x={980} y={560} text="SILICON = SEMICONDUCTOR" bg="#F26B1D" s={24} />
        </g>
      </g>
      <g opacity={dio}>
        <T x={420} y={90} s={30} w={900} c="#14A660">ONE WAY: FLOWS ✓</T>
        <Wire d="M150,170 L1500,170" />
        <Flow pts={[[150, 170], [1500, 170]]} t={t} on={1} n={14} speed={160} />
        <Diode x={820} y={170} s={1.3} />
        <T x={420} y={340} s={30} w={900} c={RED}>OTHER WAY: BLOCKED ✗</T>
        <Wire d="M150,420 L1500,420" />
        <Flow pts={[[150, 420], [760, 420]]} t={t} on={1} n={7} speed={0} />
        <Diode x={820} y={420} flip s={1.3} />
        <T x={1150} y={420} s={60} w={900} c={RED}>✗</T>
      </g>
      <g opacity={leds}>
        <T x={560} y={90} s={30} w={900}>AN LED IS A DIODE</T>
        <Led x={560} y={290} on={1} r={46} />
        <T x={560} y={430} s={28} c="#14A660" w={900}>this way: light</T>
        <g transform="translate(1120 300) rotate(180)"><Led x={0} y={0} on={0} r={46} /></g>
        <T x={1120} y={430} s={28} c={RED} w={900}>turned around: dark</T>
      </g>
    </g>
  );
};

// ---------------- L5 transistor ----------------
export const L5: React.FC<SP> = ({t, L}) => {
  const st = L[1] + 0.5;
  const base = t < st ? 0 : ((t - st) % 2.2) < 1.4 ? 1 : 0;
  const k = ap(t, L[2]) ;
  const inv = t < L[2] + 0.8 ? 0 : Math.floor((t - L[2] - 0.8) / 1.3) % 2;
  return (
    <g>
      <g opacity={1 - 0.65 * k}>
        <Wire d="M120,300 L430,300" on={base} c="#2D7FF9" w={4} />
        <Flow pts={[[120, 300], [430, 300]]} t={t} on={base} n={5} r={5} speed={90} />
        <Wire d="M560,20 L560,60 M560,140 L560,242 M560,358 L560,560" on={base} w={7} />
        <Flow pts={[[560, 20], [560, 560]]} t={t} on={base} n={16} r={9} speed={220} c={ON} />
        <Led x={560} y={100} on={base} r={28} />
        <Transistor x={500} y={300} on={base} />
        <T x={180} y={262} s={22} c="#2D7FF9" w={800}>tiny current</T>
        <T x={160} y={340} s={22} c={DIM}>BASE</T>
        <T x={700} y={420} s={24} c={INK} w={800} a="start">BIG current</T>
        <T x={700} y={460} s={20} c={DIM} a="start">no moving parts</T>
      </g>
      <g opacity={k} transform={`translate(${(1 - k) * 80} 0)`}>
        <Box x={880} y={0} w={790} h={600} fill="#fffaf2" c={LINE} />
        <T x={1275} y={40} s={26} w={900}>A NOT GATE</T>
        <T x={1180} y={90} s={22} c={DIM}>+5V</T>
        <Wire d="M1180,110 L1180,150 M1180,230 L1180,300 L1180,315 M1180,430 L1180,560" />
        <Resistor x={1180} y={190} vertical />
        <Wire d="M1180,280 L1440,280" on={1 - inv} />
        <Led x={1440} y={260} on={1 - inv} r={28} />
        <T x={1500} y={330} s={22} c={DIM} a="start">OUT</T>
        <Transistor x={1120} y={372} on={inv} s={0.8} />
        <Wire d="M960,372 L1064,372" on={inv} c="#2D7FF9" />
        <T x={960} y={330} s={22} c={DIM}>IN = {inv}</T>
        <T x={1180} y={585} s={20} c={DIM}>GROUND</T>
        <g transform="translate(1440 430)">
          <T x={0} y={0} s={20} c={DIM} w={800}>IN → OUT</T>
          <T x={0} y={40} s={26} w={800} o={inv === 0 ? 1 : 0.35}>0 → 1</T>
          <T x={0} y={80} s={26} w={800} o={inv === 1 ? 1 : 0.35}>1 → 0</T>
        </g>
      </g>
    </g>
  );
};

// ---------------- L6 gate family ----------------
export const L6: React.FC<SP> = ({t, L, wt}) => {
  const i4 = Math.floor(t / 1.0) % 4;
  const [a, b] = IN4[i4];
  const cards: [string, number, number, number][] = [
    ['NAND', 20, 0, wt(1, 'nand')], ['NOR', 435, 0, wt(1, 'nor')], ['AND', 850, 0, wt(2, 'and')], ['OR', 1265, 0, wt(2, 'or')],
    ['NOT', 227, 310, wt(2, 'not')], ['XOR', 642, 310, wt(2, 'xor')], ['XNOR', 1057, 310, wt(2, 'xnor')]];
  return (
    <g>
      {cards.map(([g, x, y, at]) => {
        const k = ap(t, at - 0.1, 0.4);
        const one = g === 'NOT';
        const out = gateFn[g](a, b);
        const first = (g === 'NAND' || g === 'NOR');
        return (
          <g key={g} opacity={k} transform={`translate(${x} ${y + (1 - k) * 30})`}>
            <rect x={0} y={0} width={395} height={285} rx={20} fill={first && t < L[2] ? '#FFE6D6' : CARD} stroke={first ? '#F26B1D' : LINE} strokeWidth={first ? 5 : 3} />
            <Tag x={197} y={36} text={g} bg="#F26B1D" s={26} />
            <Wire d={one ? 'M40,150 L140,150' : 'M40,120 L150,120 M40,180 L150,180'} on={0} w={4} />
            <circle cx={40} cy={one ? 150 : 120} r={16} fill={a ? RED : '#EEE7DA'} stroke={INK} strokeWidth={3} />
            <T x={40} y={one ? 151 : 121} s={18} w={900} c={a ? '#fff' : DIM}>{a}</T>
            {!one ? <><circle cx={40} cy={180} r={16} fill={b ? RED : '#EEE7DA'} stroke={INK} strokeWidth={3} /><T x={40} y={181} s={18} w={900} c={b ? '#fff' : DIM}>{b}</T></> : null}
            <Gate type={g} x={200} y={150} s={1.1} />
            <Wire d="M265,150 L310,150" on={out} w={4} />
            <Led x={335} y={150} on={out} r={20} />
            {first ? <T x={197} y={250} s={19} c="#F26B1D" w={800} o={1 - ap(t, L[3], 0.4) * 0.6}>first, from transistors</T> : null}
          </g>
        );
      })}
    </g>
  );
};

// ---------------- L7 binary ----------------
export const L7: React.FC<SP> = ({t, L}) => {
  const PV = [128, 64, 32, 16, 8, 4, 2, 1];
  let v = Math.min(15, Math.floor(t * 4));
  let hi = -1;
  if (t >= L[1]) { const k = Math.min(4, Math.floor((t - L[1] - 0.6) / 0.75)); hi = 7 - Math.max(0, k); v = 1 << Math.max(0, k); }
  if (t >= L[2] + 0.2) { v = 42; hi = -1; }
  const x0 = (1680 - bitW(8, 90, 40)) / 2;
  return (
    <g>
      <BitRow x={x0} y={250} v={bits(v)} size={90} gap={40} labels={PV.map(String)} c="#F26B1D" />
      {hi >= 0 ? <rect x={x0 + hi * 130 - 12} y={180} width={114} height={210} rx={18} fill="none" stroke={ON} strokeWidth={6} /> : null}
      {t < L[2] + 0.2 && hi >= 0 ? <T x={840} y={480} s={34} c={DIM} w={800}>each place = double the one before it</T> : null}
      {t < L[1] ? <T x={840} y={480} s={44} w={900}>{v}</T> : null}
      <g opacity={ap(t, L[2] + 0.3)}>
        <T x={840} y={470} s={52} w={900}>32 + 8 + 2 = <tspan fill="#F26B1D">42</tspan></T>
        <T x={840} y={545} s={30} c={DIM} w={800} mono>0010 1010</T>
      </g>
    </g>
  );
};

// ---------------- L8 chips ----------------
export const L8: React.FC<SP> = ({t, L}) => {
  const sh = ap(t, L[0] + 2.2, 1.2);
  const xr = ap(t, L[1] + 1.0);
  return (
    <g>
      <g opacity={1 - sh} transform={`translate(${lerp(0, 600, sh)} ${lerp(0, 0, sh)}) scale(${lerp(1, 0.3, sh)})`}>
        <Transistor x={250} y={200} on={0} s={0.7} /><Transistor x={250} y={400} on={0} s={0.7} />
        <Resistor x={420} y={120} /><Resistor x={420} y={480} />
        <T x={300} y={560} s={26} c={DIM}>the gate we built</T>
      </g>
      <Arrow x1={520} y1={300} x2={680} y2={300} k={ap(t, L[0] + 1.6)} />
      <g opacity={ap(t, L[0] + 2.6)}>
        <Chip x={1080} y={300} w={720} label={xr > 0.5 ? '' : '74LS08'} pins={7} c="#22252c" />
        <g opacity={xr}>
          <rect x={720} y={250} width={720} height={100} rx={8} fill="#2f3440" />
          {[0, 1, 2, 3].map((i) => <g key={i} transform={`translate(${810 + i * 180} 300) scale(0.5)`}><Gate type="AND" x={0} y={0} fill="#ffe08a" /></g>)}
          <T x={1080} y={420} s={26} w={800}>74LS08 = 4 AND gates inside</T>
          <T x={1080} y={180} s={22} c={DIM}>pin 14 = +5V · pin 7 = ground</T>
        </g>
        <g opacity={ap(t, L[1] + 2.8)}><Tag x={1080} y={520} text="SAME TRUTH TABLE ✓" bg="#14A660" s={26} /></g>
      </g>
    </g>
  );
};

// ---------------- L9 adder ----------------
export const L9: React.FC<SP> = ({t, L}) => {
  const i4 = cyc(t, L[1] + 0.3, 1.0, 4);
  const [a, b] = IN4[i4];
  const k2 = ap(t, L[2]);
  const A = bits(3, 4), B = bits(5, 4);
  // column addition right -> left
  const sum: number[] = [0, 0, 0, 0]; const car: number[] = [0, 0, 0, 0, 0];
  for (let i = 3; i >= 0; i--) { const s = A[i] + B[i] + car[i + 1]; sum[i] = s % 2; car[i] = s >> 1; }
  const step = Math.floor((t - L[2] - 0.6) / 0.55);
  return (
    <g>
      <g opacity={1 - 0.75 * k2}>
        <circle cx={80} cy={170} r={22} fill={a ? RED : '#EEE7DA'} stroke={INK} strokeWidth={3} /><T x={80} y={171} s={20} w={900} c={a ? '#fff' : DIM}>{a}</T>
        <circle cx={80} cy={400} r={22} fill={b ? RED : '#EEE7DA'} stroke={INK} strokeWidth={3} /><T x={80} y={401} s={20} w={900} c={b ? '#fff' : DIM}>{b}</T>
        <T x={40} y={170} s={24} c={DIM} a="end">A</T><T x={40} y={400} s={24} c={DIM} a="end">B</T>
        <Wire d="M102,170 L250,170 L250,140 L330,140 M250,170 L250,350 L330,350" w={4} on={a} />
        <Wire d="M102,400 L210,400 L210,200 L330,200 M210,400 L330,410" w={4} on={b} />
        <Gate type="XOR" x={390} y={170} s={1.2} /><Gate type="AND" x={390} y={380} s={1.2} />
        <Wire d="M450,170 L560,170" w={4} on={a ^ b} /><Wire d="M450,380 L560,380" w={4} on={a & b} />
        <Led x={590} y={160} on={a ^ b} r={22} /><Led x={590} y={370} on={a & b} r={22} c="#14A660" />
        <T x={660} y={170} s={26} w={900} a="start">SUM</T><T x={660} y={380} s={26} w={900} a="start" c="#14A660">CARRY</T>
      </g>
      <g opacity={k2}>
        <Box x={880} y={40} w={720} h={520} fill="#fbfff9" c="#14A660" />
        {[0, 1, 2, 3].map((i) => {
          const x = 1120 + i * 100, shown = step >= 3 - i;
          return <g key={i}>
            <T x={x} y={110} s={30} c="#14A660" w={900} o={shown && car[i + 1] && i < 3 ? 1 : 0}>{i < 3 ? car[i + 1] : ''}</T>
            <T x={x} y={190} s={64} w={900} mono>{A[i]}</T>
            <T x={x} y={280} s={64} w={900} mono>{B[i]}</T>
            <T x={x} y={400} s={64} w={900} mono c={RED} o={shown ? 1 : 0}>{sum[i]}</T>
          </g>;
        })}
        {step >= 0 && step < 4 ? <rect x={1120 + (3 - step) * 100 - 40} y={150} width={80} height={290} rx={12} fill="none" stroke={ON} strokeWidth={5} /> : null}
        <T x={1010} y={280} s={64} w={900}>+</T>
        <line x1={990} y1={335} x2={1470} y2={335} stroke={INK} strokeWidth={6} />
        <T x={960} y={190} s={30} c={DIM} a="start">3</T><T x={960} y={240} s={30} c={DIM} a="start"> </T>
        <T x={1540} y={190} s={30} c={DIM}>= 3</T><T x={1540} y={280} s={30} c={DIM}>= 5</T>
        <T x={1540} y={400} s={34} c={RED} w={900} o={step >= 4 ? 1 : 0}>= 8</T>
        <T x={1240} y={510} s={26} c={DIM} o={step >= 4 ? 1 : 0}>3 + 5 = 8 ✓</T>
      </g>
    </g>
  );
};

// ---------------- L10 subtract ----------------
export const L10: React.FC<SP> = ({t, L}) => {
  const rows: [string, number[], number, string, string?][] = [
    ['7', bits(7, 4), L[0] + 0.6, ''], ['3', bits(3, 4), L[0] + 1.2, ''],
    ['flip 3', bits(12, 4), L[1] + 0.8, '#8B5CF6'], ['+ 1', bits(13, 4), L[1] + 2.4, '#8B5CF6', '= −3'],
  ];
  const res = [1, 0, 1, 0, 0];
  const k = ap(t, L[2] + 1.2), drop = ap(t, L[2] + 3.4);
  return (
    <g>
      {rows.map(([lab, v, at, c, note], i) => (
        <g key={i} opacity={ap(t, at)}>
          <T x={330} y={70 + i * 95} s={34} w={900} a="end" c={c || INK}>{lab}</T>
          <BitRow x={380} y={70 + i * 95} v={v} size={62} gap={16} c={c || RED} />
          {note ? <T x={740} y={70 + i * 95} s={34} w={900} a="start" c={c}>{note}</T> : null}
        </g>
      ))}
      <g opacity={k}>
        <Box x={880} y={30} w={760} h={540} fill="#fbfff9" c="#14A660" />
        <T x={1260} y={90} s={30} w={900}>7 + (−3)</T>
        <BitRow x={1150} y={180} v={bits(7, 4)} size={62} gap={16} />
        <T x={1080} y={270} s={44} w={900}>+</T>
        <BitRow x={1150} y={270} v={bits(13, 4)} size={62} gap={16} c="#8B5CF6" />
        <line x1={990} y1={325} x2={1480} y2={325} stroke={INK} strokeWidth={5} />
        <BitRow x={1072} y={390} v={res} size={62} gap={16} c="#14A660" o={ap(t, L[2] + 2.2)} />
        <g opacity={drop}>
          <line x1={1060} y1={355} x2={1145} y2={425} stroke={RED} strokeWidth={8} /><line x1={1145} y1={355} x2={1060} y2={425} stroke={RED} strokeWidth={8} />
          <T x={1103} y={470} s={22} c={RED} w={800}>drop it</T>
          <T x={1310} y={510} s={44} w={900} c="#14A660">0100 = 4 ✓</T>
        </g>
      </g>
    </g>
  );
};

// ---------------- L11 memory (SR latch) ----------------
export const L11: React.FC<SP> = ({t, L}) => {
  const sOn = t > L[1] + 1.0 && t < L[1] + 2.4 ? 1 : 0;
  const rOn = t > L[2] + 2.9 && t < L[2] + 3.9 ? 1 : 0;
  let q = 0;
  if (t > L[1] + 1.0) q = 1;
  if (t > L[2] + 2.9) q = 0;
  const nq = 1 - q;
  return (
    <g>
      <T x={200} y={70} s={26} w={900}>SET</T><T x={200} y={530} s={26} w={900}>RESET</T>
      <g transform="translate(200 150)"><rect x={-50} y={-30} width={100} height={60} rx={14} fill={sOn ? '#14A660' : '#ddd'} stroke={INK} strokeWidth={4} transform={`translate(0 ${sOn * 6})`} /></g>
      <g transform="translate(200 450)"><rect x={-50} y={-30} width={100} height={60} rx={14} fill={rOn ? RED : '#ddd'} stroke={INK} strokeWidth={4} transform={`translate(0 ${rOn * 6})`} /></g>
      <Wire d="M250,150 L600,150" on={sOn} />
      <Wire d="M250,450 L600,450" on={rOn} />
      <Gate type="NOR" x={680} y={180} s={1.3} /><Gate type="NOR" x={680} y={420} s={1.3} />
      {/* cross feedback */}
      <Wire d="M752,180 L900,180 L900,260 L560,340 L560,390 L612,390" on={q} c="#14A660" />
      <Wire d="M752,420 L860,420 L860,330 L540,260 L540,210 L612,210" on={nq} c="#8B5CF6" />
      <Wire d="M900,180 L1180,180" on={q} />
      <Led x={1220} y={160} on={q} r={40} c="#14A660" />
      <T x={1300} y={170} s={32} w={900} a="start">Q = {q}</T>
      <g opacity={vis(t, L[2] + 0.6, L[2] + 2.9)}><Tag x={1260} y={330} text="LET GO… STILL ON = MEMORY" bg="#14A660" s={26} /></g>
      <g opacity={ap(t, L[2] + 3.0)}><Tag x={1260} y={330} text="RESET = FORGET" bg={RED} s={26} /></g>
      <T x={680} y={560} s={22} c={DIM}>each output feeds the other gate</T>
    </g>
  );
};

// ---------------- L12 clock ----------------
export const clockPhase = (t: number, slowAt: number) => (t < slowAt ? 1.4 * t : 1.4 * slowAt + 0.55 * (t - slowAt));
export const L12: React.FC<SP> = ({t, L}) => {
  const sig = (tt: number) => ((clockPhase(Math.max(0, tt), L[2]) % 1) < 0.5 ? 1 : 0);
  const on = sig(t);
  const N = 240, X0 = 620, X1 = 1600, Y0 = 380, Y1 = 220, span = 6;
  let d = '';
  for (let i = 0; i <= N; i++) {
    const tt = t - span + (span * i) / N;
    const y = tt < 0 ? Y0 : sig(tt) ? Y1 : Y0;
    const x = X0 + ((X1 - X0) * i) / N;
    d += (i ? 'L' : 'M') + x.toFixed(1) + ',' + y + ' ';
  }
  return (
    <g>
      <Chip x={300} y={330} w={240} label="555" pins={4} />
      <Wire d="M300,260 L300,190" on={on} />
      <Led x={300} y={150} on={on} r={36} />
      <Box x={600} y={160} w={1020} h={280} fill="#fbfff9" c={LINE} />
      <path d={d} fill="none" stroke="#14A660" strokeWidth={6} strokeLinejoin="round" />
      <T x={1610} y={480} s={22} c={DIM} a="end">time →</T>
      <T x={300} y={470} s={28} w={900} c={on ? RED : DIM}>{on ? 'TICK' : ''}</T>
      <g opacity={ap(t, L[1] + 2.4)}><Tag x={1110} y={545} text="EVERY PART MOVES ON A TICK" bg="#14A660" s={24} /></g>
      <g opacity={ap(t, L[2] + 0.3)}><Tag x={1110} y={90} text="SLOWED DOWN: WATCH EVERY STEP" bg={INK} s={24} /></g>
    </g>
  );
};

// ---------------- L13 registers & bus ----------------
export const L13: React.FC<SP> = ({t, L}) => {
  const go = t - (L[2] + 0.8);
  const k = Math.max(0, Math.min(1, go / 1.6));
  const loaded = go > 1.7;
  const v = bits(28);
  const bx = (i: number) => 90 + i * 0;
  void bx;
  return (
    <g>
      <Box x={120} y={40} w={520} h={170} fill={CARD} c="#14A660" sw={5} />
      <T x={380} y={75} s={26} w={900}>REGISTER A</T>
      <BitRow x={380 - bitW(8, 42, 14) / 2} y={150} v={v} size={42} gap={14} c="#14A660" />
      <Box x={1040} y={40} w={520} h={170} fill={CARD} c="#14A660" sw={5} />
      <T x={1300} y={75} s={26} w={900}>REGISTER B</T>
      <BitRow x={1300 - bitW(8, 42, 14) / 2} y={150} v={loaded ? v : [0, 0, 0, 0, 0, 0, 0, 0]} size={42} gap={14} c="#14A660" />
      {/* bus */}
      {Array.from({length: 8}, (_, i) => <line key={i} x1={60} x2={1620} y1={380 + i * 14} y2={380 + i * 14} stroke={k > 0 && k < 1 ? '#c9f0d8' : '#d6dbe4'} strokeWidth={6} />)}
      <T x={840} y={520} s={28} w={900} c={DIM}>THE BUS (8 wires)</T>
      <Wire d="M380,210 L380,375" on={go > 0 && go < 1.7 ? 1 : 0} w={8} />
      <Wire d="M1300,210 L1300,375" on={go > 1.4 && go < 2.4 ? 1 : 0} w={8} />
      {go > 0 && go < 1.7 ? v.map((b, i) => <circle key={i} cx={lerp(380, 1300, k)} cy={380 + i * 14} r={7} fill={b ? RED : '#bbb'} />) : null}
      <Box x={620} y={250} w={440} h={90} fill="#f4f6fa" c={LINE} o={ap(t, L[2])}>
        <T x={840} y={295} s={22} c={DIM}>ALU · OUTPUT: listening</T>
      </Box>
      <g opacity={vis(t, L[2] + 0.6, L[2] + 6)}><Tag x={380} y={310} text="TALKS" bg={RED} s={24} /></g>
      <g opacity={ap(t, L[2] + 2.2)}><Tag x={1300} y={310} text="LISTENS" bg="#14A660" s={24} /></g>
      <g opacity={vis(t, L[1] + 0.2, L[2])}><Tag x={840} y={570} text="ONE NUMBER PER REGISTER · ONE SHARED ROAD" bg={INK} s={22} /></g>
    </g>
  );
};

// ---------------- L14 ALU + the Adding Machine ----------------
export const L14: React.FC<SP> = ({t, L, wt}) => {
  const su = t > wt(1, 'minus') - 0.4 && t < L[2] ? 1 : 0;
  const A = 28, B = 14, R = su ? A - B : A + B;
  const machine = ap(t, L[3] - 0.1);
  const big = vis(t, wt(2, 'carry') - 0.2, L[3] + 0.1);
  return (
    <g>
      <g opacity={1 - machine}>
        <T x={140} y={70} s={28} w={900} a="end">A</T><BitRow x={170} y={70} v={bits(A)} size={44} gap={10} c="#14A660" /><T x={660} y={72} s={28} c={DIM} a="start">= {A}</T>
        <T x={140} y={160} s={28} w={900} a="end">B</T><BitRow x={170} y={160} v={bits(B)} size={44} gap={10} c="#14A660" /><T x={660} y={162} s={28} c={DIM} a="start">= {B}</T>
        <path d="M170,230 L650,230 L560,360 L260,360 Z" fill="#DDF5E8" stroke="#14A660" strokeWidth={5} />
        <T x={410} y={292} s={44} w={900} c="#14A660">ALU</T>
        <BitRow x={170} y={440} v={bits(R)} size={44} gap={10} c={RED} />
        <T x={660} y={442} s={36} w={900} a="start" c={RED}>= {R}</T>
        <T x={410} y={530} s={30} w={900}>{su ? 'A − B' : 'A + B'}</T>
        <g transform="translate(860 290)">
          <T x={0} y={-80} s={22} c={DIM} w={800}>SU switch</T>
          <rect x={-40} y={-50} width={80} height={110} rx={40} fill={su ? '#8B5CF6' : '#ddd'} stroke={INK} strokeWidth={4} />
          <circle cx={0} cy={su ? -20 : 30} r={28} fill="#fff" stroke={INK} strokeWidth={4} />
          <T x={0} y={95} s={24} w={900}>{su ? 'ON: minus' : 'OFF: plus'}</T>
        </g>
        <g opacity={big} transform="translate(1100 0)">
          <Box x={0} y={60} w={540} h={440} fill="#fffaf2" c={LINE} />
          <T x={270} y={110} s={26} w={900}>too big for 8 bits?</T>
          <T x={270} y={170} s={34} w={900}>200 + 100 = 300</T>
          <T x={270} y={230} s={24} c={DIM}>8 bits hold 0 … 255</T>
          <Led x={270} y={330} on={1} r={44} c={ON} />
          <T x={270} y={440} s={28} w={900}>CARRY LIGHT ON</T>
        </g>
      </g>
      <g opacity={machine}>
        <T x={840} y={34} s={34} w={900}>THE ADDING MACHINE · built by hand</T>
        {[['CLOCK', '555 ×3'], ['SWITCHES', 'number + you'], ['REGISTER A', '74LS173 ×2'], ['ALU + CARRY', '74LS283 ×2'], ['REGISTER B', '74LS173 ×2'], ['OUTPUT', '74LS273 + 8 LEDs']].map(([n, c], i) => {
          const k = ap(t, L[3] + 0.3 + i * 0.4, 0.4);
          const x = 140 + (i % 3) * 480, y = 90 + Math.floor(i / 3) * 250;
          return <g key={n} opacity={k} transform={`translate(${x} ${y + (1 - k) * 25})`}>
            <rect x={0} y={0} width={440} height={220} rx={16} fill="#f6f2ea" stroke="#c9bfa9" strokeWidth={3} />
            {Array.from({length: 10}, (_, j) => <line key={j} x1={20 + j * 42} x2={20 + j * 42} y1={20} y2={200} stroke="#e0d8c8" strokeWidth={2} />)}
            <rect x={130} y={70} width={180} height={60} rx={6} fill="#22252c" />
            <T x={220} y={101} s={18} c="#e8ebf2" w={800}>{c}</T>
            <T x={220} y={175} s={26} w={900}>{n}</T>
          </g>;
        })}
      </g>
    </g>
  );
};
