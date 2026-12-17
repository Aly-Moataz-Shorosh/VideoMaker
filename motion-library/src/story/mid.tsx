import React from 'react';
import {Bub, C, Col, Spray, ap, back, blinkAt, img, jit, lin, rnd, step12, useT, wave} from './kit';
import {AlyBust, AlyFull} from './people';
import {BC, Big, Ground, Lab, Lock, Person, Sky, Svg, ease, fmt} from './parts';

const gear = (r: number, n = 10) => { let d = ''; for (let i = 0; i < n * 2; i++) { const a = (i / (n * 2)) * Math.PI * 2, a2 = ((i + 1) / (n * 2)) * Math.PI * 2, R = i % 2 ? r : r * 1.22; d += `${i ? 'L' : 'M'}${(Math.cos(a) * R).toFixed(1)} ${(Math.sin(a) * R).toFixed(1)} L${(Math.cos(a2) * R).toFixed(1)} ${(Math.sin(a2) * R).toFixed(1)} `; } return d + 'Z'; };
const Gear: React.FC<{x: number; y: number; r: number; a: number; c?: string; sh?: Col}> = ({x, y, r, a, c = C.amber, sh = 'coral'}) => (
  <g transform={`translate(${x} ${y}) rotate(${a.toFixed(1)})`}><path d={gear(r)} fill={c} /><Spray d={gear(r)} c={sh} x={-r * 1.2} y={0} w={r * 2.4} h={r * 1.2} o={0.7} /><circle r={r * 0.35} fill={C.deep} /></g>);
const heart = (c: string) => <path d="M0 14 C-34 -12 -18 -40 0 -20 C18 -40 34 -12 0 14Z" fill={c} />;

/** 14.95-22.35 : all the chats go into a machine; sums, statistics and analysis come out */
export const MachineScene: React.FC = () => {
  const T = useT(), t = step12(T); const spin = t * 120 * (T > 16.4 ? 1 : 0.3);
  const cards = [{at: 16.72, k: 0}, {at: 17.34, k: 1}, {at: 17.88, k: 2}, {at: 19.36, k: 3}];
  const glass = ease(T, 19.88, 20.6);
  const BODY = 'M250 760 Q250 700 310 700 L770 700 Q830 700 830 760 L830 1220 Q830 1280 770 1280 L310 1280 Q250 1280 250 1220Z';
  return (<Svg>
    <Sky base={C.royal} glow="peach" gy={900} stars={30} t={t} />
    {/* chats pour in */}
    {Array.from({length: 16}, (_, i) => { const p = ((T - 14.9) * 0.9 + i / 16) % 1; if (T - 14.9 < (i / 16) / 0.9 * 0) return null; return <Bub key={i} x={540 + Math.sin(p * 6 + i) * 120 * (1 - p)} y={420 + 300 * p} w={110} h={58} c={BC[i % 6][0]} sh={BC[i % 6][1]} side={i % 2 ? 'l' : 'r'} rot={Math.sin(p * 9 + i) * 25} s={1 - 0.6 * p} lines={1} />; })}
    <path d="M330 560 L750 560 L620 720 L460 720Z" fill={C.cream} /><Spray d="M330 560 L750 560 L620 720 L460 720Z" c="peach" x={330} y={600} w={420} h={120} o={0.8} />
    <path d={BODY} fill={C.violet} /><Spray d={BODY} c="navy" x={250} y={700} w={580} h={580} dir="l" /><Spray d={BODY} c="pink" x={560} y={720} w={300} h={400} kind="rad" o={0.7} />
    <Gear x={380} y={860} r={70} a={spin} /><Gear x={490} y={940} r={46} a={-spin * 1.5} c={C.cream} sh="peach" /><Gear x={700} y={1130} r={58} a={spin * 1.2} c={C.teal} sh="royal" />
    {/* dials */}
    {[0, 1].map((i) => <g key={i} transform={`translate(${640 + i * 120} 850)`}><circle r={46} fill={C.cream} /><path d={`M0 0 L${Math.cos(-2.4 + Math.sin(t * (3 + i)) * 1.4) * 34} ${Math.sin(-2.4 + Math.sin(t * (3 + i)) * 1.4) * 34}`} stroke={C.coral} strokeWidth={7} strokeLinecap="round" /><circle r={7} fill={C.deep} /></g>)}
    <rect x={320} y={1060} width={300} height={140} rx={20} fill={C.deep} />
    {['+', '−', '×', '÷', '%', '='].map((s, i) => <text key={i} x={350 + (i % 3) * 95} y={1118 + Math.floor(i / 3) * 62} fontFamily="Montserrat" fontWeight={900} fontSize={50} fill={T > 16.72 && (Math.floor(t * 6) + i) % 3 === 0 ? C.amber : C.teal} opacity={T > 16.4 ? 1 : 0.35}>{s}</text>)}
    {/* chute + conveyor */}
    <path d="M760 1280 L900 1380 L860 1410 L720 1300Z" fill={C.navy} />
    <rect x={-40} y={1470} width={1160} height={30} rx={15} fill={C.deep} />{Array.from({length: 14}, (_, i) => <circle key={i} cx={((i * 90 - T * 160) % 1260 + 1260) % 1260 - 60} cy={1485} r={9} fill={C.violet} />)}
    {cards.map((c, i) => { if (T < c.at) return null;
      const px = 860 - (860 - (330 + i * 190)) * ease(T, c.at, c.at + 1.1), py = 1360 - 30 * Math.sin(Math.PI * lin(T, c.at, c.at + 0.5));
      return (<g key={i} transform={`translate(${px} ${py}) rotate(${jit(t, i, 2)}) scale(${back(T, c.at, 0.4)})`}>
        <rect x={-95} y={-95} width={190} height={190} rx={24} fill={C.cream} /><Spray d="M-95 -95 L95 -95 L95 95 L-95 95Z" c="peach" x={-95} y={0} w={190} h={95} o={0.7} />
        {c.k === 0 && <text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={84} fill={C.royal}>±×</text>}
        {c.k === 1 && [0, 1, 2, 3].map((j) => { const h = [50, 110, 80, 140][j] * lin(T, c.at + 0.2 + j * 0.08, c.at + 0.6 + j * 0.08); return <rect key={j} x={-70 + j * 38} y={70 - h} width={28} height={h} rx={6} fill={[C.coral, C.royal, C.teal, C.amber][j]} />; })}
        {c.k === 2 && <g><circle r={62} fill={C.royal} /><path d={`M0 0 L0 -62 A62 62 0 0 1 ${Math.sin(2.3) * 62} ${-Math.cos(2.3) * 62}Z`} fill={C.coral} /><path d={`M0 0 L${Math.sin(2.3) * 62} ${-Math.cos(2.3) * 62} A62 62 0 0 1 ${Math.sin(3.9) * 62} ${-Math.cos(3.9) * 62}Z`} fill={C.amber} /></g>}
        {c.k === 3 && <path d="M-70 50 L-30 10 L0 30 L40 -40 L70 -60" stroke={C.coral} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={300} strokeDashoffset={300 * (1 - lin(T, c.at + 0.2, c.at + 0.9))} />}
      </g>); })}
    {/* analysis: a big magnifying glass walks over the results */}
    {glass > 0 && <g transform={`translate(${900 - 560 * ease(T, 20.3, 21.9)} ${1340 - 40 * Math.sin(t * 4)}) scale(${glass}) rotate(-20)`}>
      <circle r={120} fill="rgba(255,240,210,.22)" stroke={C.cream} strokeWidth={22} /><rect x={-18} y={128} width={36} height={170} rx={18} fill={C.amber} /><path d="M-60 -60 Q-20 -90 30 -80" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" opacity={0.8} /></g>}
    <g transform={`translate(130 1470) scale(.8)`}><AlyFull mood={T > 17.3 ? 'smile' : 'talk'} mouth={0.3 + 0.4 * rnd(Math.floor(t * 8))} look={[1, -0.3]} blink={blinkAt(t)} armR={T > 15.8 && T < 17 ? 'M64 -312 L124 -296 L170 -330' : 'M64 -312 L104 -240 L92 -170'} /></g>
  </Svg>);
};

/** 23.7-33.1 : everything ran on his own laptop, under glass. Claude and Codex never get the chats. */
export const LockScene: React.FC = () => {
  const T = useT(), t = step12(T); const dome = ease(T, 24.0, 24.9), lock = back(T, 31.3, 0.5), shut = ap(T, 31.75, 0.2);
  const DOME = 'M150 1330 A390 390 0 0 1 930 1330Z';
  const ai = [{x: 210, y: 620, at: 29.38, src: 'claude.svg', bg: C.cream}, {x: 870, y: 620, at: 30.0, src: 'codex.svg', bg: C.cream}];
  return (<Svg>
    <Sky base={C.royal} glow="violet" gy={1000} stars={36} t={t} />
    {/* desk */}
    <rect x={-60} y={1330} width={1200} height={700} fill={C.navy} /><Spray c="violet" x={-60} y={1320} w={1200} h={200} dir="t" o={0.8} />
    {/* chats fly into the laptop and stay inside */}
    {Array.from({length: 10}, (_, i) => { const p = lin(T, 23.8 + i * 0.16, 24.9 + i * 0.16); if (p <= 0 || p >= 1) return null; const sx = i % 2 ? -80 : 1160, sy = 500 + rnd(i, 1) * 500;
      return <Bub key={i} x={sx + (540 - sx) * p} y={sy + (1110 - sy) * p - 160 * Math.sin(p * 3.14)} w={110} h={58} c={BC[i % 6][0]} sh={BC[i % 6][1]} side={i % 2 ? 'r' : 'l'} s={1 - 0.6 * p} lines={1} />; })}
    {/* laptop */}
    <path d="M300 1330 L780 1330 L820 1356 L260 1356Z" fill={C.cream} /><rect x={330} y={1030} width={420} height={290} rx={18} fill={C.deep} /><rect x={350} y={1050} width={380} height={250} rx={10} fill={C.royal} />
    {Array.from({length: 5}, (_, i) => <rect key={i} x={i % 2 ? 380 : 470} y={1074 + i * 44} width={230 - (i % 3) * 30} height={30} rx={15} fill={i % 2 ? C.sky : C.peach} opacity={0.85} />)}
    {T > 26.0 && <g transform={`translate(540 1175) scale(${back(T, 26.1, 0.4)})`}><circle r={86} fill={C.deep} opacity={0.85} />
      {Array.from({length: 8}, (_, i) => { const a = i * 0.785 + t * 2; return <circle key={i} cx={Math.cos(a) * 52} cy={Math.sin(a) * 52} r={9} fill={i % 2 ? C.teal : C.amber} />; })}
      <text y={14} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={40} fill="#fff">NLP</text></g>}
    {/* glass */}
    {dome > 0 && <g opacity={dome}><path d={DOME} fill="rgba(124,203,255,.16)" /><path d="M150 1330 A390 390 0 0 1 930 1330" fill="none" stroke={C.sky} strokeWidth={10} strokeDasharray={1230} strokeDashoffset={1230 * (1 - dome)} />
      <path d="M260 1120 Q300 1000 400 960" stroke="#fff" strokeWidth={12} strokeLinecap="round" fill="none" opacity={0.6} /></g>}
    {/* Claude and Codex outside; a chat that tries to reach them bounces back */}
    {ai.map((a, i) => { const p = back(T, a.at, 0.45); if (p <= 0) return null; const knock = Math.sin(Math.max(0, T - a.at - 0.4) * 18) * 8 * (1 - lin(T, a.at + 0.4, a.at + 1.4));
      return (<g key={i} transform={`translate(${a.x + knock} ${a.y + Math.sin(t * 2 + i) * 10}) scale(${p})`}><Spray c="peach" x={-180} y={-180} w={360} kind="rad" o={0.6} /><circle r={100} fill={a.bg} /><image href={img(a.src)} x={-64} y={-64} width={128} height={128} /><circle r={100} fill="none" stroke={C.cream} strokeWidth={6} /></g>); })}
    {[0, 1].map((i) => { const a = 29.6 + i * 0.6, p = lin(T, a, a + 0.9); if (p <= 0 || T > 31.6) return null; const tx = i ? 870 : 210, hit = Math.min(p * 1.6, 1), back2 = lin(p, 0.62, 1);
      const x = 540 + (tx - 540) * 0.55 * hit - (tx - 540) * 0.35 * back2, y = 1110 - 260 * hit + 200 * back2;
      return <g key={i}><Bub x={x} y={y} w={130} h={66} c={C.peach} sh="coral" lines={1} side={i ? 'l' : 'r'} />{back2 > 0 && <g transform={`translate(${540 + (tx - 540) * 0.62} ${760}) scale(${back(T, a + 0.55, 0.3)})`}><circle r={40} fill={C.coral} /><path d="M-16 -16 L16 16 M16 -16 L-16 16" stroke="#fff" strokeWidth={10} strokeLinecap="round" /></g>}</g>; })}
    {lock > 0 && <g><Spray c="amber" x={340} y={1100} w={400} kind="rad" o={lock} /><Lock x={540} y={1360} s={0.9 * lock} shut={shut} /></g>}
  </Svg>);
};

/** 33.1-46.55 : 1.1 million messages into a sieve; groups, bots and people under 100 messages fall out; 700 thousand stay, 17 years */
const GRP = <g><circle cx={-16} cy={-6} r={9} fill={C.navy} /><circle cx={16} cy={-6} r={9} fill={C.navy} /><circle cx={0} cy={-10} r={11} fill={C.royal} /><path d="M-30 14 Q-16 -2 -2 14 M2 14 Q16 -2 30 14" fill={C.navy} /><path d="M-14 16 Q0 -4 14 16Z" fill={C.royal} /></g>;
const BOT = <g><rect x={-22} y={-16} width={44} height={34} rx={9} fill={C.navy} /><circle cx={-9} cy={0} r={5} fill={C.teal} /><circle cx={9} cy={0} r={5} fill={C.teal} /><path d="M0 -16 L0 -26" stroke={C.navy} strokeWidth={4} /><circle cy={-28} r={4} fill={C.coral} /></g>;
export const FunnelScene: React.FC = () => {
  const T = useT(), t = step12(T); const shake = T > 42.82 && T < 43.9 ? Math.sin(t * 40) * 12 : 0;
  const n = T < 36 ? 1100000 * ease(T, 34.2, 35.5) : T < 43.9 ? 1100000 : 1100000 - 400000 * ease(T, 43.9, 44.7);
  const bowl = 'M120 820 L960 820 L700 1290 L380 1290Z';
  const kinds = (i: number) => (i % 4 === 0 ? 'grp' : i % 4 === 1 ? 'bot' : i % 5 === 2 ? 'small' : 'keep');
  return (<Svg>
    <Sky base={C.royal} glow="peach" gy={1100} stars={24} t={t} />
    <g transform={`translate(${shake} 0)`}>
      <clipPath id="bowl"><path d={bowl} /></clipPath>
      <path d={bowl} fill="rgba(255,240,210,.2)" />
      <g clipPath="url(#bowl)">{Array.from({length: 54}, (_, i) => { const row = Math.floor(i / 9), k = i % 9, kd = kinds(i), at = 33.7 + row * 0.3 + rnd(i, 3) * 0.25;
        const outA = kd === 'grp' || kd === 'bot' ? 36.3 + (i % 7) * 0.13 : kd === 'small' ? 38.5 + (i % 6) * 0.3 : 99;
        if (T > outA) return null; const p = lin(T, at - 0.4, at); if (p <= 0) return null;
        const y = 1250 - row * 74 - (1 - p * p) * 900, x = 170 + k * 92 + (row % 2) * 40 + jit(t, i, 2);
        return kd === 'small' ? <circle key={i} cx={x} cy={y} r={14} fill={C.pink} opacity={0.8} /> : <g key={i}><Bub x={x} y={y} w={kd === 'keep' ? 100 : 92} h={56} c={kd === 'keep' ? BC[i % 6][0] : C.sky} sh={kd === 'keep' ? BC[i % 6][1] : 'blue'} side={i % 2 ? 'l' : 'r'} lines={kd === 'keep' ? 1 : 0} rot={jit(t, i, 4)} />{kd !== 'keep' && <g transform={`translate(${x} ${y - 2})`}>{kd === 'grp' ? GRP : BOT}</g>}</g>; })}
        {T > 43.9 && <Spray c="amber" x={200} y={850} w={680} h={440} kind="rad" o={ap(T, 43.9, 0.4)} />}</g>
      <path d={bowl} fill="none" stroke={C.cream} strokeWidth={10} />
      {Array.from({length: 9}, (_, i) => <circle key={i} cx={400 + i * 35} cy={1290} r={8} fill={C.deep} />)}
    </g>
    {/* groups + bots jump out to the left */}
    {Array.from({length: 14}, (_, i) => { const a = 36.3 + (i % 7) * 0.13 + (i > 6 ? 0.6 : 0), p = lin(T, a, a + 0.8); if (p <= 0) return null; const x = 300 + (i % 5) * 60 - 260 * p, y = 1000 - 260 * Math.sin(p * 3.14) + 520 * p;
      return <g key={i} transform={`translate(${x} ${Math.min(y, 1800 - (i % 4) * 34)}) rotate(${p * 160 * (i % 2 ? 1 : -1) * (p < 1 ? 1 : 0)})`}><Bub x={0} y={0} w={92} h={56} c={C.sky} sh="blue" side="l" />{i % 2 ? GRP : BOT}</g>; })}
    {/* people under 100 messages drop through the holes */}
    {Array.from({length: 12}, (_, i) => { const a = 38.5 + (i % 6) * 0.3, p = lin(T, a, a + 1.1); if (p <= 0) return null; const far = lin(T, 41.3, 42.7);
      return <circle key={i} cx={420 + (i % 6) * 50 + (rnd(i, 1) - 0.5) * 300 * far + 300 * far} cy={1300 + 420 * Math.min(1, p * 1.3) + (i % 3) * 30} r={14} fill={C.pink} opacity={0.85 * (1 - 0.7 * far)} />; })}
    {T > 36.3 && <g opacity={ap(T, 36.5, 0.3)}><rect x={60} y={1830} width={300} height={22} rx={11} fill={C.deep} /></g>}
    {T > 38.5 && <g opacity={ap(T, 38.6, 0.3) * (1 - 0.5 * lin(T, 41.3, 42.7))}><text x={820} y={1860} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={64} fill={C.pink}>{'< 100'}</text></g>}
    {/* the count */}
    <g opacity={ap(T, 34.1, 0.3)}><Big x={540} y={720} n={(T > 44.6 ? '+' : '') + fmt(n)} s={140} c={T > 43.9 ? C.amber : C.cream} /></g>
    {/* 17 years */}
    {T > 45.2 && <g opacity={ap(T, 45.2, 0.3)}>{Array.from({length: 17}, (_, i) => <rect key={i} x={170 + i * 44} y={1520} width={28} height={70} rx={8} fill={T > 45.4 + i * 0.05 ? C.amber : C.violet} />)}
      <text x={170} y={1640} fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={C.cream}>2010</text><text x={926} y={1640} textAnchor="end" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={C.cream}>2026</text></g>}
  </Svg>);
};
/** correction tag next to the count (he says 1.1 million; the system counted 1.7) */
export const FixTag: React.FC = () => {
  const T = useT(); if (T < 35.5 || T > 41.2) return null; const p = back(T, 35.5, 0.4), q = lin(T, 41.0, 41.2);
  return <div dir="rtl" style={{position: 'absolute', left: 540, top: 762, transform: `translate(-50%,0) rotate(-3deg) scale(${p})`, opacity: 1 - q, background: C.cream, color: C.navy, borderRadius: 14, padding: '6px 26px', fontFamily: 'Cairo', fontWeight: 800, fontSize: 40, boxShadow: '0 10px 24px rgba(5,4,54,.45)'}}>تصحيح: 1.7 مليون</div>;
};

/** 46.55-52.05 : a crowd; half of all the messages went to only 20 of them */
export const TwentyScene: React.FC = () => {
  const T = useT(), t = step12(T); const split = ease(T, 49.3, 50.0), go = ease(T, 50.85, 51.6), lit = ap(T, 50.9, 0.5);
  return (<Svg>
    <Sky base={C.navy} top="navy" glow="violet" gy={900} stars={40} t={t} />
    {/* crowd, far rows small */}
    {Array.from({length: 90}, (_, i) => { const row = Math.floor(i / 18), k = i % 18, s = 0.28 + row * 0.06; return <Person key={i} x={40 + k * 59 + (row % 2) * 28} y={1090 + row * 70} s={s} c="#2A2370" sh="navy" o={0.75 - 0.08 * (4 - row)} />; })}
    {/* the 20 in front */}
    {Array.from({length: 20}, (_, i) => { const row = Math.floor(i / 10), k = i % 10; return <Person key={i} x={110 + k * 96 + row * 46} y={1600 + row * 150} s={0.62} c={lit > 0.5 ? C.violet : '#2A2370'} sh={lit > 0.5 ? 'pink' : 'navy'} lit={lit} />; })}
    {/* all the messages, then half of them goes to the 20 */}
    {Array.from({length: 40}, (_, i) => { const a = i * 2.4 + t * 0.2, r = 0.5 + 0.5 * rnd(i, 3), half = i % 2; const x0 = 540 + Math.cos(a) * 330 * r + (half ? 1 : -1) * 150 * split, y0 = 680 + Math.sin(a) * 190 * r;
      const tx = 110 + (i % 10) * 96 + (Math.floor(i / 20) % 2) * 46, ty = 1360 + (Math.floor(i / 10) % 2) * 150; const g = half ? go : 0;
      return <Bub key={i} x={x0 + (tx - x0) * g} y={y0 + (ty - y0) * g} w={100} h={54} c={half && T > 49.3 ? C.amber : BC[i % 6][0]} sh={half && T > 49.3 ? 'coral' : BC[i % 6][1]} side={i % 2 ? 'l' : 'r'} s={ap(T, 46.6 + (i % 10) * 0.05, 0.4) * (1 - 0.45 * g)} lines={1} />; })}
    {split > 0.5 && <path d={`M540 ${500} L540 ${880}`} stroke={C.cream} strokeWidth={6} strokeDasharray="10 16" opacity={split * (1 - go)} />}
    {T > 50.85 && <g transform={`translate(780 700) scale(${back(T, 50.88, 0.45)})`}><Big x={0} y={60} n="20" s={220} c={C.amber} /></g>}
  </Svg>);
};

/** 54.75-60.78 : the language he types in, from Screenshot_526: English 2010, then Franco, Arabic wins in 2020 */
const LANG: [number, number, number, number][] = [[2010, 100, 0, 0], [2011, 24, 71, 5], [2012, 12, 85, 3], [2013, 12, 86, 2], [2014, 14, 84, 1], [2015, 10, 89, 1], [2016, 3, 93, 3], [2017, 5, 89, 6], [2018, 4, 91, 5], [2019, 4, 70, 26], [2020, 1, 28, 71], [2021, 1, 2, 97], [2022, 2, 1, 96], [2023, 4, 1, 95], [2024, 1, 0, 99], [2025, 1, 0, 99], [2026, 2, 1, 97]];
export const LangScene: React.FC = () => {
  const T = useT(), t = step12(T); const B = 1330, H = 560, X0 = 116, W = 44, GAP = 6;
  const ar = ap(T, 56.6, 0.4), fr = ap(T, 59.9, 0.4) * (1 - 0 * T);
  return (<Svg>
    <Sky base={C.royal} glow="pink" gy={900} stars={20} t={t} />
    <rect x={80} y={B - H - 40} width={920} height={H + 150} rx={30} fill={C.deep} opacity={0.35} />
    {LANG.map(([y, en, fra, ara], i) => { const g = ease(T, 54.8 + i * 0.07, 55.4 + i * 0.07), x = X0 + i * (W + GAP); const tot = en + fra + ara || 1; const h = (v: number) => (v / tot) * H * g;
      const ha = h(ara), hf = h(fra), he = h(en); const dimA = T > 57.6 && i < 10 ? 0.45 : 1, dimF = T > 56.6 && T < 57.6 ? 0.45 : 1;
      return (<g key={y}>
        <rect x={x} y={B - ha} width={W} height={ha} fill={C.amber} opacity={dimA} />
        <rect x={x} y={B - ha - hf} width={W} height={hf} fill={C.coral} opacity={dimF} />
        <rect x={x} y={B - ha - hf - he} width={W} height={he} fill={C.sky} opacity={T > 56.6 && i > 0 ? 0.45 : 1} />
        {i % 4 === 0 && <text x={x + W / 2} y={B + 50} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={C.cream}>{y}</text>}
      </g>); })}
    {/* 2020: Arabic wins */}
    {T > 57.0 && <g opacity={ap(T, 57.0, 0.3)}><path d={`M${X0 + 10 * (W + GAP) + W / 2} ${B - H - 20} L${X0 + 10 * (W + GAP) + W / 2} ${B + 10}`} stroke="#fff" strokeWidth={4} strokeDasharray="8 10" /><text x={X0 + 10 * (W + GAP) + W / 2} y={B - H - 34} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#fff">2020</text></g>}
    {/* what he typed */}
    <g transform={`translate(840 610) scale(${ar})`}><Bub x={0} y={0} w={250} h={110} c={C.amber} sh="coral" side="r" /><text y={18} textAnchor="middle" fontFamily="Cairo" fontWeight={800} fontSize={52} fill={C.navy}>إزيك؟</text></g>
    <g transform={`translate(330 610) scale(${fr})`}><Bub x={0} y={0} w={280} h={110} c={C.coral} sh="violet" side="l" /><text y={16} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={48} fill="#fff">ezayak?</text></g>
    {T > 58.6 && <g transform={`translate(${X0 + W / 2} 700) scale(${back(T, 58.6, 0.4)})`}><Bub x={0} y={0} w={120} h={80} c={C.sky} sh="blue" side="l" /><text y={14} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill={C.navy}>hi</text></g>}
    {/* legend */}
    {[['English', C.sky, 'Montserrat'], ['Franco', C.coral, 'Montserrat'], ['عربي', C.amber, 'Cairo']].map(([l, c, f], i) => <g key={i} transform={`translate(${250 + i * 290} 1480)`}><rect x={-26} y={-26} width={52} height={52} rx={14} fill={c} /><text x={44} y={14} fontFamily={f} fontWeight={800} fontSize={40} fill="#fff">{l}</text></g>)}
  </Svg>);
};

/** 64.95-78.8 : the people who left; one who shared 90+ hours of voice notes with him, more than double the next one */
export const LostScene: React.FC = () => {
  const T = useT(), t = step12(T); const G = 1400;
  const ring = [{x: 150, s: 0.95}, {x: 300, s: 0.75}, {x: 420, s: 0.6}, {x: 660, s: 0.6}, {x: 780, s: 0.75}, {x: 930, s: 0.95}];
  const vx = 860, vIn = ease(T, 67.3, 68.0), vOut = ease(T, 77.4, 78.6), bar1 = ease(T, 70.5, 72.2), bar2 = ease(T, 73.4, 74.4);
  return (<Svg>
    <Sky base={C.violet} glow="peach" gy={1050} stars={30} t={t} />
    <circle cx={540} cy={1020} r={150} fill={C.cream} opacity={0.9} /><Spray c="cream" x={240} y={720} w={600} kind="rad" />
    <Ground y={G} />
    {/* the ones who left */}
    {ring.map((r, i) => { const a = 65.1 + i * 0.28, w = lin(T, a, a + 1.6), dir = r.x < 540 ? -1 : 1; const x = r.x + dir * 700 * w * w;
      return (<g key={i}>{w < 0.15 && <path d={`M540 ${G - 300} Q${(540 + r.x) / 2} ${G - 420} ${r.x} ${G - 200 * r.s - 60}`} stroke={C.cream} strokeWidth={5} strokeDasharray="6 14" fill="none" opacity={1 - w * 6} />}
        <Person x={x} y={G + 10 - (1 - r.s) * 120} s={r.s * 1.05} c="#2A2370" sh="navy" o={1 - lin(w, 0.6, 1)} walk={w > 0 ? T : 0} /></g>); })}
    {/* falling bubbles of the cut threads */}
    {T > 65.1 && T < 67.6 && Array.from({length: 8}, (_, i) => { const p = lin(T, 65.2 + i * 0.18, 66.4 + i * 0.18); return p > 0 && p < 1 ? <circle key={i} cx={320 + i * 70} cy={G - 360 + 380 * p * p} r={10} fill={C.cream} opacity={1 - p} /> : null; })}
    {/* the one with the voice notes */}
    {vIn > 0 && <g opacity={vIn * (1 - vOut)}>
      <Person x={vx + 300 * vOut} y={G + 10} s={1.05} c="#2A2370" sh="teal" walk={vOut > 0 ? T : 0} />
      {Array.from({length: 18}, (_, i) => { const h = 20 + 110 * Math.abs(Math.sin(i * 0.7 + t * 5)) * (1 - vOut) * ap(T, 68.0 + i * 0.03, 0.3); return <rect key={i} x={640 + i * 10} y={G - 360 - h / 2} width={6} height={h} rx={3} fill={C.teal} />; })}
    </g>}
    <g transform={`translate(${540 - 60 * vIn * (1 - vOut)} ${G + 10}) scale(1.1)`}><AlyFull mood={T < 68 || T > 77.4 ? 'sad' : 'calm'} look={[T > 67.3 && T < 77.4 ? 1 : 0, 0.4]} blink={blinkAt(t, 0.3)} /></g>
    {/* hours */}
    {bar1 > 0 && <g opacity={1 - 0.75 * vOut} transform="translate(0 -90)">
      <rect x={140} y={520} width={800 * bar1} height={70} rx={35} fill={C.amber} /><Spray d={`M140 520 L${140 + 800 * bar1} 520 L${140 + 800 * bar1} 590 L140 590Z`} c="coral" x={140} y={550} w={800} h={40} o={0.6} />
      <text x={160 + 800 * bar1 - 40} y={572} textAnchor="end" fontFamily="Montserrat" fontWeight={900} fontSize={50} fill={C.navy}>{`+${Math.round(90 * bar1)}h`}</text>
      {bar2 > 0 && <><rect x={140} y={620} width={360 * bar2} height={56} rx={28} fill={C.sky} opacity={0.8} />
        <text x={520} y={668} fontFamily="Montserrat" fontWeight={900} fontSize={54} fill={C.cream} opacity={ap(T, 74.3, 0.3)}>×2</text></>}
    </g>}
  </Svg>);
};

/** 81.1-85.7 : working late, upset by the results */
export const LateScene: React.FC = () => {
  const T = useT(), t = step12(T); const clock = (T - 81.1) * (T < 83.4 ? 900 : 120);
  return (<Svg>
    <rect width={1080} height={1920} fill={C.deep} /><Spray c="navy" x={-100} y={-100} w={1280} h={1200} kind="rad" />
    {/* window + moon */}
    <rect x={120} y={480} width={330} height={420} rx={14} fill={C.navy} /><circle cx={330} cy={600} r={58} fill={C.cream} /><circle cx={352} cy={588} r={50} fill={C.navy} />
    <path d="M285 480 L285 900 M120 690 L450 690" stroke={C.deep} strokeWidth={14} />
    {/* clock running */}
    <g transform="translate(790 640)"><circle r={130} fill={C.cream} /><Spray d="M-130 0 a130 130 0 1 0 260 0 a130 130 0 1 0 -260 0Z" c="peach" x={-130} y={0} w={260} h={130} o={0.7} />{Array.from({length: 12}, (_, i) => <circle key={i} cx={Math.cos(i * 0.5236) * 104} cy={Math.sin(i * 0.5236) * 104} r={7} fill={C.navy} />)}
      <path d={`M0 0 L${Math.sin((clock / 12) * 0.0174) * 60} ${-Math.cos((clock / 12) * 0.0174) * 60}`} stroke={C.navy} strokeWidth={12} strokeLinecap="round" /><path d={`M0 0 L${Math.sin(clock * 0.0174) * 96} ${-Math.cos(clock * 0.0174) * 96}`} stroke={C.coral} strokeWidth={8} strokeLinecap="round" /></g>
    {/* lamp light */}
    <Spray c="amber" x={180} y={920} w={720} h={720} kind="rad" o={0.75} />
    <g transform="translate(540 1430) scale(1.05)"><AlyBust mood="sad" look={[0, 0.8]} blink={blinkAt(t, 0.6)} /></g>
    <rect x={-40} y={1520} width={1160} height={500} fill={C.navy} />
    <path d="M250 1520 L830 1520 L870 1550 L210 1550Z" fill={C.cream} /><rect x={290} y={1180} width={500} height={340} rx={18} fill={C.deep} /><rect x={310} y={1200} width={460} height={300} rx={10} fill={C.royal} />
    {T < 84.0 && Array.from({length: 6}, (_, i) => { const w = lin(T, 81.3 + i * 0.3 * (1 + i * 0.2), 81.6 + i * 0.3 * (1 + i * 0.2)); return <rect key={i} x={340 + (i % 3) * 30} y={1230 + i * 42} width={(120 + rnd(i, 2) * 220) * w} height={22} rx={11} fill={[C.teal, C.sky, C.amber][i % 3]} />; })}
    {T > 84.0 && <g><path d={`M340 1260 L440 1300 L520 1360 L600 1420 L740 1470`} stroke={C.coral} strokeWidth={12} fill="none" strokeLinecap="round" strokeDasharray={520} strokeDashoffset={520 * (1 - lin(T, 84.1, 84.9))} />
      <path d="M720 1440 L748 1474 L700 1484Z" fill={C.coral} opacity={ap(T, 84.8, 0.2)} /></g>}
  </Svg>);
};

/** 87.15-96.05 : nobody is born with life's experience; learn, look after the people around you, value the gift */
export const GrowScene: React.FC = () => {
  const T = useT(), t = step12(T); const G = 1500;
  const baby = 1 - ap(T, 88.9, 0.5), grow = ap(T, 89.0, 0.7), plant = ease(T, 89.7, 91.0), ring = ap(T, 91.5, 0.6), gift = back(T, 94.0, 0.6);
  const people = [-420, -280, -150, 150, 280, 420];
  return (<Svg>
    <Sky base={C.royal} glow={T > 93.8 ? 'amber' : 'peach'} gy={1000 - 250 * ap(T, 93.8, 1.4)} stars={26} t={t} />
    <circle cx={540} cy={1180 - 320 * ap(T, 93.8, 1.6)} r={150 + 40 * ap(T, 93.8, 1.6)} fill={C.cream} opacity={0.85} />
    <Ground y={G} sh="royal" />
    {/* roots under the ground, like the reference: the lesson grows from below */}
    {plant > 0 && [[-1, 0.9], [1, 1.1], [-0.4, 1.4], [0.5, 1.3]].map(([d, l], i) => <path key={i} d={`M${730} ${G} Q${730 + d * 60} ${G + 100 * l} ${730 + d * 150} ${G + 200 * l}`} stroke={C.cream} strokeWidth={5} fill="none" opacity={0.8} strokeDasharray={400} strokeDashoffset={400 * (1 - plant)} />)}
    {plant > 0 && <g transform={`translate(730 ${G})`}><path d={`M0 0 Q-10 ${-120 * plant} 0 ${-260 * plant}`} stroke={C.teal} strokeWidth={14} fill="none" strokeLinecap="round" />
      {[0, 1, 2].map((i) => { const k = lin(plant, 0.3 + i * 0.2, 0.6 + i * 0.2); return <path key={i} d="M0 0 Q40 -50 90 -20 Q40 10 0 0Z" fill={C.teal} transform={`translate(0 ${-80 - i * 70}) scale(${(i % 2 ? -1 : 1) * k} ${k}) rotate(-20)`} />; })}</g>}
    {/* the people around him */}
    {people.map((dx, i) => <Person key={i} x={540 + dx} y={G + 10} s={0.8 + (Math.abs(dx) < 200 ? 0.1 : 0)} c={ring > 0.5 ? C.violet : '#2A2370'} sh={ring > 0.5 ? 'pink' : 'navy'} lit={ring} o={ring} />)}
    {ring > 0 && T > 93.3 && people.map((dx, i) => { const p = lin(T, 93.34 + i * 0.1, 94.8 + i * 0.1); return p > 0 && p < 1 ? <g key={i} transform={`translate(${540 + dx} ${G - 330 - 150 * p}) scale(${1.1 - 0.3 * p})`} opacity={Math.min(1, (1 - p) * 3)}>{heart(i % 2 ? C.coral : C.pink)}</g> : null; })}
    {/* baby -> him */}
    {baby > 0 && <g transform={`translate(540 ${G}) scale(${baby})`}><path d="M-150 0 Q-160 -120 -120 -130 L120 -130 Q160 -120 150 0Z" fill="#6B3E2E" /><path d="M-170 0 L170 0" stroke="#4A2A1F" strokeWidth={14} strokeLinecap="round" />
      <ellipse cx={-10} cy={-150} rx={110} ry={46} fill={C.cream} /><circle cx={70} cy={-168} r={42} fill={C.skinA} /><path d="M54 -170 q8 6 14 0 M80 -170 q8 6 14 0" stroke={C.deep} strokeWidth={4} fill="none" /></g>}
    {grow > 0 && <g transform={`translate(540 ${G + 10}) scale(${1.1 * grow})`}><AlyFull mood={T > 93.8 ? 'smile' : 'calm'} look={[0, -0.4]} blink={blinkAt(t)} armL={T > 91.4 ? 'M-64 -312 L-140 -300 L-210 -330' : undefined} armR={T > 91.4 && T < 93.8 ? 'M64 -312 L140 -300 L210 -330' : T >= 93.8 ? 'M64 -312 L60 -390 L20 -430' : undefined} /></g>}
    {/* experience bar */}
    {T < 89.6 && <g opacity={ap(T, 87.6, 0.3) * (1 - lin(T, 89.3, 89.6))}><rect x={290} y={760} width={500} height={44} rx={22} fill={C.deep} opacity={0.6} /><rect x={296} y={766} width={Math.max(0, 488 * lin(T, 89.0, 89.6))} height={32} rx={16} fill={C.teal} /><text x={540} y={740} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={40} fill={C.cream}>0%</text></g>}
    {gift > 0 && <g transform={`translate(540 ${G - 800}) scale(${gift})`}><Spray c="amber" x={-260} y={-260} w={520} kind="rad" />
      {Array.from({length: 12}, (_, i) => { const a = i * 0.5236 + t * 0.4; return <path key={i} d={`M${Math.cos(a) * 80} ${Math.sin(a) * 80} L${Math.cos(a) * 150} ${Math.sin(a) * 150}`} stroke={C.cream} strokeWidth={7} strokeLinecap="round" opacity={0.8} />; })}
      <circle r={62} fill={C.cream} /><g transform="scale(1.6) translate(0 4)">{heart(C.coral)}</g></g>}
  </Svg>);
};
