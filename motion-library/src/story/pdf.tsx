import React from 'react';
import {Bub, C, Spray, ap, back, blinkAt, jit, lin, rnd, step12, useT, wave} from './kit';
import {AlyBust, YoussefBust, YoussefHead} from './people';
import {PaperBoat} from './song';
import {BC, Big, PdfIcon, Person, Sky, Svg, Tile, ease, fmt} from './parts';

// Youssef's PDF, page by page (pages 4-13). The real page sits top-right; drawings live under y 650, words top-left.

/** p4 145.85-152.4 : where they talked: 60 / 37 / 3 */
export const WhereScene: React.FC = () => {
  const T = useT(), t = step12(T);
  const cols = [{x: 290, n: 18, at: 147.0, d: 1.3, pct: 60, src: 'whatsapp.svg'}, {x: 590, n: 11, at: 148.7, d: 1.1, pct: 37, src: 'messenger.svg'}, {x: 870, n: 1, at: 150.3, d: 0.4, pct: 3, src: 'instagram.svg'}];
  return (<Svg>
    <Sky base={C.royal} glow="peach" gy={1300} stars={26} t={t} />
    <rect x={-20} y={1640} width={1120} height={400} fill={C.navy} /><Spray c="violet" x={-20} y={1630} w={1120} h={160} dir="t" o={0.8} />
    {cols.map((c, ci) => { const top = 1620 - c.n * 46; const g = ap(T, c.at - 0.3, 0.4);
      return (<g key={ci}>
        {Array.from({length: c.n}, (_, i) => { const p = lin(T, c.at + (i / c.n) * c.d - 0.25, c.at + (i / c.n) * c.d); if (p <= 0) return null; return <Bub key={i} x={c.x + (i % 2 ? 10 : -10) + jit(t, i + ci * 30, 1.5)} y={1600 - i * 46 - (1 - p * p) * 500} w={150} h={52} c={BC[(i + ci) % 6][0]} sh={BC[(i + ci) % 6][1]} side={i % 2 ? 'l' : 'r'} rot={(rnd(i, ci) - 0.5) * 8} lines={1} />; })}
        {g > 0 && <Tile x={c.x} y={top - 120} s={0.75 * back(T, c.at - 0.3, 0.4)} src={c.src} />}
        {g > 0 && <Big x={c.x} y={top - 220} n={`${Math.round(c.pct * ap(T, c.at, c.d))}%`} s={92} c={ci === 0 ? C.amber : C.cream} o={g} />}
      </g>); })}
  </Svg>);
};

/** p5 152.44-156.3 : the timeline over the years: a sea whose waves are their monthly messages; peak June 2016 */
const TR = [0.01, 0.01, 0, 0.02, 0.05, 0.11, 0.47, 0.16, 0.1, 0.11, 0.08, 0.29, 0.31, 0.07, 0.57, 0.56, 1, 0.71, 0.34, 0.24, 0.16, 0.22, 0.05, 0.09, 0.21, 0.13, 0.73, 0.27, 0.02, 0.03, 0.04, 0.09, 0.04, 0.12, 0.1, 0.02, 0.11, 0.06, 0.01, 0.11, 0.03, 0.34, 0.06, 0.07, 0.08, 0.05, 0.02, 0.01, 0.01, 0.02, 0.03, 0.01, 0, 0.02, 0, 0.03, 0.08, 0.2, 0.27, 0.1, 0.13, 0.5, 0.73, 0.67, 0.37, 0.49, 1, 0.35];
const X0 = 70, X1 = 1010, BASE = 1560, AMP = 640, yr = (y: number) => X0 + ((y - 2012.9) / 13.1) * (X1 - X0);
const ptX = (i: number) => X0 + (i / (TR.length - 1)) * (X1 - X0), ptY = (i: number) => BASE - TR[i] * AMP;
export const TimelineScene: React.FC = () => {
  const T = useT(), t = step12(T); const g = ease(T, 152.6, 153.6), ride = ease(T, 153.4, 156.1);
  let d = `M${X0} ${BASE}`; TR.forEach((v, i) => { d += ` L${ptX(i).toFixed(1)} ${(BASE - v * AMP * g + Math.sin(t * 3 + i) * 3).toFixed(1)}`; }); d += ` L${X1} ${BASE} L${X1} 1920 L${X0} 1920Z`;
  const fi = ride * (TR.length - 1), i0 = Math.floor(fi), f = fi - i0, i1 = Math.min(TR.length - 1, i0 + 1); const bx = ptX(i0) + (ptX(i1) - ptX(i0)) * f, by = (ptY(i0) + (ptY(i1) - ptY(i0)) * f) * g + BASE * (1 - g);
  const peak = 16;
  return (<Svg>
    <Sky base={C.royal} glow="sky" gy={900} stars={30} t={t} />
    <rect x={X0} y={BASE} width={X1 - X0} height={400} fill={C.navy} />
    <path d={d} fill={C.blue} /><Spray d={d} c="navy" x={X0} y={BASE - AMP} w={X1 - X0} h={AMP + 400} /><Spray d={d} c="cream" x={X0} y={BASE - AMP - 100} w={X1 - X0} h={300} dir="t" o={0.6} />
    {[2013, 2016, 2019, 2022, 2025].map((y) => <text key={y} x={yr(y)} y={BASE + 70} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={C.cream}>{y}</text>)}
    {T > 154.3 && <g opacity={ap(T, 154.3, 0.3)}><path d={`M${ptX(peak)} ${ptY(peak) - 20} L${ptX(peak)} ${ptY(peak) - 170}`} stroke={C.cream} strokeWidth={6} /><path d={`M${ptX(peak)} ${ptY(peak) - 170} L${ptX(peak) + 90} ${ptY(peak) - 145} L${ptX(peak)} ${ptY(peak) - 120}Z`} fill={C.coral} />
      <text x={ptX(peak) + 100} y={ptY(peak) - 130} fontFamily="Montserrat" fontWeight={900} fontSize={64} fill={C.amber}>733</text></g>}
    <PaperBoat x={bx} y={by - 30} s={0.62} rot={Math.atan2(ptY(i1) - ptY(i0), ptX(i1) - ptX(i0)) * 57.3 * 0.6 + Math.sin(t * 3) * 3} d={C.peach} e={C.coral} />
  </Svg>);
};

/** p6 156.32-158.46 : who talked more */
export const WhoScene: React.FC = () => {
  const T = useT(), t = step12(T); const g = ease(T, 156.9, 158.0); const H = 520;
  const ha = (6104 / 7772) * H * g, hy = H * g;
  return (<Svg>
    <Sky base={C.navy} glow="violet" gy={900} stars={40} t={t} />
    <g transform="translate(310 950) scale(.62)"><AlyBust mood="smile" look={[0.6, 0]} blink={blinkAt(t)} /></g>
    <g transform="translate(770 900) scale(.62)"><YoussefBust mood={T > 157.7 ? 'laugh' : 'talk'} mouth={0.3 + 0.5 * rnd(Math.floor(t * 9))} look={[-0.6, 0]} blink={blinkAt(t, 1.2)} /></g>
    <rect x={-20} y={1330} width={1120} height={700} fill={C.deep} opacity={0.4} />
    <rect x={230} y={1820 - ha} width={160} height={ha} rx={20} fill={C.amber} /><rect x={690} y={1820 - hy} width={160} height={hy} rx={20} fill={C.coral} />
    <Big x={310} y={1800 - ha} n={fmt(6104 * g)} s={70} /><Big x={770} y={1800 - hy} n={fmt(7772 * g)} s={70} />
    {T > 157.9 && <g transform={`translate(770 ${1720 - hy - 60}) scale(${back(T, 157.9, 0.4)})`}><path d="M-60 20 L-70 -40 L-30 -10 L0 -60 L30 -10 L70 -40 L60 20Z" fill={C.amber} /></g>}
  </Svg>);
};

/** p7 158.46-160.96 : their hours: most at 8 pm */
export const HoursScene: React.FC = () => {
  const T = useT(), t = step12(T); const g = ease(T, 158.6, 159.4), hand = ease(T, 159.5, 160.3);
  const act = (h: number) => 0.2 + 0.8 * Math.exp(-((((h - 20 + 36) % 24) - 12) ** 2) / 10) + 0.15 * Math.exp(-((h - 13) ** 2) / 8);
  const ang = (h: number) => (h / 24) * Math.PI * 2 - Math.PI / 2;
  return (<Svg>
    <Sky base={C.navy} glow="royal" gy={1100} stars={50} t={t} />
    <g transform="translate(540 1180)">
      <circle r={230} fill={C.deep} /><Spray d="M-230 0 a230 230 0 1 0 460 0 a230 230 0 1 0 -460 0Z" c="royal" x={-230} y={-230} w={460} kind="rad" />
      {Array.from({length: 24}, (_, h) => { const a = ang(h), L = 60 + 190 * act(h) * g; return <path key={h} d={`M${Math.cos(a) * 250} ${Math.sin(a) * 250} L${Math.cos(a) * (250 + L)} ${Math.sin(a) * (250 + L)}`} stroke={h === 20 ? C.amber : h >= 0 && h < 6 ? C.violet : h < 18 ? C.peach : C.coral} strokeWidth={26} strokeLinecap="round" />; })}
      {[[0, '12'], [6, '6'], [12, '12'], [18, '6']].map(([h, l]) => <text key={String(h)} x={Math.cos(ang(Number(h))) * 175} y={Math.sin(ang(Number(h))) * 175 + 14} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={40} fill={C.cream}>{l}</text>)}
      <circle cy={-70} r={46} fill={C.cream} opacity={0.9} /><circle cx={16} cy={-80} r={40} fill={C.deep} />
      <circle cy={70} r={40} fill={C.amber} />
      <path d={`M0 0 L${Math.cos(ang(20 * hand)) * 150} ${Math.sin(ang(20 * hand)) * 150}`} stroke={C.cream} strokeWidth={14} strokeLinecap="round" /><circle r={16} fill={C.cream} />
    </g>
    {T > 160.2 && <g opacity={ap(T, 160.2, 0.3)}><path d={`M178 690 L${540 + Math.cos(ang(20)) * 512} ${1180 + Math.sin(ang(20)) * 512}`} stroke={C.amber} strokeWidth={5} strokeDasharray="4 12" strokeLinecap="round" /><circle cx={540 + Math.cos(ang(20)) * 512} cy={1180 + Math.sin(ang(20)) * 512} r={9} fill={C.amber} /></g>}
    {T > 160.2 && <g transform={`translate(215 610) scale(${back(T, 160.2, 0.4)})`}><Big x={0} y={30} n="8 PM" s={88} c={C.amber} /></g>}
  </Svg>);
};

/** p8 160.96-163.6 : what they talked about */
const TOP: [string, number, string][] = [['البرمجة', 178, C.teal], ['الشغل', 103, C.amber], ['الفيديو والتصميم', 100, C.coral], ['الدراسة', 77, C.sky], ['أفلام وأغاني وألعاب', 51, C.pink], ['الدين', 43, C.violet]];
const Icon: React.FC<{k: number}> = ({k}) => (<g>
  {k === 0 && <text y={18} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={46} fill={C.navy}>{'</>'}</text>}
  {k === 1 && <g><rect x={-34} y={-18} width={68} height={46} rx={8} fill={C.navy} /><path d="M-14 -18 L-14 -30 L14 -30 L14 -18" stroke={C.navy} strokeWidth={7} fill="none" /></g>}
  {k === 2 && <g><rect x={-36} y={-22} width={52} height={44} rx={8} fill={C.navy} /><path d="M18 -12 L38 -24 L38 24 L18 12Z" fill={C.navy} /></g>}
  {k === 3 && <g><path d="M-36 -24 L0 -14 L36 -24 L36 26 L0 34 L-36 26Z" fill={C.navy} /><path d="M0 -14 L0 34" stroke={C.cream} strokeWidth={4} /></g>}
  {k === 4 && <g><rect x={-40} y={-20} width={80} height={44} rx={22} fill={C.navy} /><path d="M-22 2 L-6 2 M-14 -6 L-14 10" stroke={C.cream} strokeWidth={6} /><circle cx={18} cy={-2} r={5} fill={C.cream} /><circle cx={26} cy={8} r={5} fill={C.cream} /></g>}
  {k === 5 && <g><circle r={30} fill={C.navy} /><circle cx={12} cy={-6} r={26} fill={C.cream} /><path d="M24 -26 L28 -16 L38 -16 L30 -10 L33 0 L24 -6 L15 0 L18 -10 L10 -16 L20 -16Z" fill={C.navy} transform="translate(8 6) scale(.5)" /></g>}
</g>);
export const TopicsScene: React.FC = () => {
  const T = useT(), t = step12(T);
  return (<Svg>
    <Sky base={C.royal} glow="violet" gy={1100} stars={30} t={t} />
    {TOP.map(([l, n, c], i) => { const y = 720 + i * 175, g = ease(T, 161.1 + i * 0.16, 161.9 + i * 0.16), w = (n / 178) * 560 * g;
      return (<g key={i} opacity={ap(T, 161.0 + i * 0.16, 0.3)}>
        <circle cx={940} cy={y} r={58} fill={c} /><g transform={`translate(940 ${y}) scale(1.1)`}><Icon k={i} /></g>
        <rect x={850 - w} y={y - 6} width={w} height={44} rx={22} fill={c} />
        <text x={850} y={y - 22} textAnchor="start" direction="rtl" fontFamily="Cairo" fontWeight={800} fontSize={40} fill="#fff">{l}</text>
        <text x={830 - w} y={y + 32} textAnchor="end" fontFamily="Montserrat" fontWeight={900} fontSize={44} fill={C.cream}>{Math.round(n * g)}</text>
      </g>); })}
  </Svg>);
};

/** p9 163.62-168.34 : the words they say most; «joe» */
const WORDS: [string, number, number, number][] = [['anta', 303, 300, 820], ['joe', 290, 760, 900], ['haga', 141, 330, 1160], ['3awz', 91, 740, 1220], ['hga', 67, 520, 1430]];
export const WordsScene: React.FC = () => {
  const T = useT(), t = step12(T); const jo = ease(T, 167.95, 168.3);
  return (<Svg>
    <Sky base={C.violet} glow="peach" gy={1200} stars={24} t={t} />
    {WORDS.map(([w, n, x, y], i) => { const p = back(T, 163.9 + i * 0.25, 0.45); if (p <= 0) return null; const big = i === 1 ? jo : 0; const s = (0.7 + (n / 303) * 0.6) * p * (1 + 0.6 * big);
      const xx = x + (540 - x) * big, yy = y + (980 - y) * big + Math.sin(t * 2 + i) * 10;
      return (<g key={w} transform={`translate(${xx} ${yy}) scale(${s}) rotate(${jit(t, i, 2) + (i % 2 ? 4 : -4) * (1 - big)})`} opacity={T > 167.95 && i !== 1 ? 0.35 : 1}>
        <Bub x={0} y={0} w={300} h={140} c={i === 1 ? C.amber : BC[i % 6][0]} sh={i === 1 ? 'coral' : BC[i % 6][1]} side={i % 2 ? 'l' : 'r'} />
        <text y={20} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={68} fill={C.navy}>{w}</text>
        <text y={110} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={36} fill="#fff">{n}×</text></g>); })}
    {jo > 0 && <g transform={`translate(540 ${1920 - 400 * jo}) scale(.7)`}><YoussefBust mood="laugh" tilt={Math.sin(t * 10) * 5} /></g>}
  </Svg>);
};

/** p10 168.34-181.45 : his rank among 467; always in the top 20; social media only, not the people outside it */
const DOTS = Array.from({length: 467}, (_, i) => ({gx: 150 + (i % 26) * 30.5, gy: 760 + Math.floor(i / 26) * 34, r: rnd(i, 1), a: rnd(i, 2)}));
export const RankScene: React.FC = () => {
  const T = useT(), t = step12(T); const lift = ease(T, 169.3, 170.0), stairs = ease(T, 172.3, 173.0), phone = ease(T, 177.1, 177.9), out = ap(T, 179.7, 0.5);
  const me = 8; const ranks = [12, 16, 5, 9, 6]; const ri = Math.min(4, Math.floor(Math.max(0, T - 172.9) / 0.84)), rank = ranks[ri];
  const by = ['بعدد الرسايل', 'بالكلام المكتوب بس', 'بمدة الفويسات', 'بالكلام كله، كتابة وصوت', 'بعدد الأيام اللي اتكلمناها'][ri];
  const PX = 540, PY = 1140, PW = 480, PH = 760;
  return (<Svg>
    <Sky base={C.navy} glow="royal" gy={1100} stars={30} t={t} />
    {/* the phone: social media */}
    {phone > 0 && <g opacity={phone}><rect x={PX - PW / 2 - 24} y={PY - PH / 2 - 24} width={PW + 48} height={PH + 48} rx={60} fill="none" stroke={C.cream} strokeWidth={14} /><rect x={PX - 50} y={PY - PH / 2 - 6} width={100} height={20} rx={10} fill={C.cream} /></g>}
    {/* people outside social media */}
    {out > 0 && [[110, 820], [130, 1360], [960, 900], [950, 1460], [120, 1820], [980, 1800]].map(([x, y], i) => <g key={i} opacity={out * 0.9}><Person x={x} y={y} s={0.55} c="#3B3488" sh="navy" /><text x={x} y={y - 190} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={60} fill={C.cream}>?</text></g>)}
    {DOTS.map((d, i) => { if (i === me) return null; const p = ap(T, 168.5 + d.a * 0.6, 0.4); const px = PX - PW / 2 + 30 + (i % 20) * 21.5, py = PY - PH / 2 + 40 + Math.floor(i / 20) * 29;
      const x = d.gx + (px - d.gx) * phone, y = d.gy + (py - d.gy) * phone; return <circle key={i} cx={x} cy={y} r={9 * p} fill={d.r > 0.5 ? C.sky : C.violet} opacity={(0.4 + 0.5 * d.r) * (1 - 0.6 * stairs * (1 - phone))} />; })}
    {/* top-20 stairs */}
    {stairs > 0 && phone < 1 && <g opacity={stairs * (1 - phone)}>{Array.from({length: 20}, (_, k) => { const x = 140 + k * 41, h = 40 + (19 - k) * 26; return <g key={k}><rect x={x} y={1700 - h} width={38} height={h} rx={6} fill={k + 1 === rank ? C.amber : C.royal} /><text x={x + 19} y={1740} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={20} fill={C.cream}>{k + 1}</text></g>; })}
      <text x={140} y={960} fontFamily="Montserrat" fontWeight={900} fontSize={76} fill={C.cream}>TOP 20</text></g>}
    {/* Youssef's dot */}
    {(() => { const d = DOTS[me]; const sx = 140 + (rank - 1) * 41 + 19, sy = 1700 - (40 + (20 - rank) * 26) - 70; const px = PX, py = PY - 60;
      const bx = d.gx + (540 - d.gx) * lift, by = d.gy + (680 - d.gy) * lift; const x = stairs > 0 ? bx + (sx - bx) * stairs : bx, y = stairs > 0 ? by + (sy - by) * stairs : by; const X = x + (px - x) * phone, Y = y + (py - y) * phone;
      return <g transform={`translate(${X} ${Y - Math.abs(Math.sin(t * 6)) * 10 * stairs * (1 - phone)}) scale(${0.3 + 0.5 * lift})`}><Spray c="amber" x={-200} y={-200} w={400} kind="rad" /><circle r={124} fill={C.peach} /><clipPath id="yd"><circle r={124} /></clipPath><g clipPath="url(#yd)"><g transform="translate(0 26) scale(.6)"><YoussefHead mood="smile" blink={blinkAt(t, 1)} /></g></g><circle r={124} fill="none" stroke={C.amber} strokeWidth={10} /></g>; })()}
    {T > 169.7 && stairs < 1 && <g opacity={ap(T, 169.7, 0.3) * (1 - stairs)}><Big x={540} y={540 + 0} n="467" s={130} c={C.cream} /></g>}
    {stairs > 0 && phone < 1 && <g opacity={1 - phone}><Big x={940} y={960} n={`#${rank}`} s={110} c={C.amber} />
      {T > 172.9 && <g key={ri} transform={`translate(1030 1040) scale(${back(T, 172.9 + ri * 0.84, 0.35)})`}><text x={0} y={0} textAnchor="start" direction="rtl" fontFamily="Cairo" fontWeight={800} fontSize={40} fill={C.cream}>{by}</text></g>}</g>}
  </Svg>);
};

/** p11 181.48-194.9 : the months he was number 1; 2016 = thanaweya amma, both science-math */
const STAR: Record<number, number[]> = {2016: [1, 2, 3, 4, 5, 6, 7], 2021: [8], 2025: [9], 2026: [1, 2, 3, 10, 12]};
export const MonthsScene: React.FC = () => {
  const T = useT(), t = step12(T); const grid = ap(T, 184.3, 0.5), study = ease(T, 187.9, 188.5) * (1 - ease(T, 190.9, 191.3)), drop = 120 * (1 - ease(T, 187.9, 188.6)) + 420 * ease(T, 190.6, 191.3);
  const GX = 250, GY = 700, S = 50;
  const starAt = (y: number, m: number) => (y === 2016 ? 186.9 + m * 0.08 : 191.9 + (y - 2021) * 0.25 + m * 0.05);
  const n = Object.entries(STAR).reduce((a, [y, ms]) => a + ms.filter((m) => T > starAt(Number(y), m)).length, 0);
  return (<Svg>
    <Sky base={C.navy} glow="teal" gy={1300} stars={36} t={t} />
    <g opacity={grid}>
      {Array.from({length: 15}, (_, r) => { const y = 2012 + r; return (<g key={y}>
        <text x={GX - 20} y={GY + r * S + 34} textAnchor="end" fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={y === 2016 && T > 186.9 ? C.amber : C.cream}>{y}</text>
        {Array.from({length: 12}, (_, m) => { const on = STAR[y]?.includes(m + 1) && T > starAt(y, m + 1); const b = on ? back(T, starAt(y, m + 1), 0.4) : 0;
          return <g key={m}><rect x={GX + m * S} y={GY + r * S} width={S - 6} height={S - 6} rx={8} fill={on ? C.amber : C.royal} opacity={on ? 1 : 0.55} />
            {on && <path d="M0 -14 L4 -4 L15 -4 L6 3 L9 14 L0 7 L-9 14 L-6 3 L-15 -4 L-4 -4Z" transform={`translate(${GX + m * S + 22} ${GY + r * S + 22}) scale(${1.2 * b})`} fill={C.navy} />}</g>; })}
      </g>); })}
      {n > 0 && <g opacity={ap(T, 186.9, 0.3)}><Big x={540} y={640} n={String(n)} s={110} c={C.amber} /></g>}
    </g>
    {/* 2016: both of them studying science-math */}
    {study > 0 && <g opacity={study}>
      <g transform={`translate(0 ${drop})`}>
      <rect x={0} y={1460} width={1080} height={460} fill={C.deep} opacity={0.75} />
      <g transform="translate(330 1580) scale(.5)"><AlyBust mood="calm" look={[0.4, 0.9]} blink={blinkAt(t)} /></g><g transform="translate(760 1560) scale(.5)"><YoussefBust mood="talk" mouth={0.5} look={[-0.4, 0.9]} blink={blinkAt(t, 1)} /></g>
      <rect x={140} y={1775} width={800} height={30} rx={10} fill="#6B3E2E" />
      {['π', '∫', 'x²', '√', 'Σ', 'sin'].map((s, i) => { const p = ((T - 188) * 0.6 + i / 6) % 1; return <text key={i} x={[100, 200, 520, 880, 975, 545][i] + Math.sin(p * 6 + i) * 14} y={1640 - 230 * p} fontFamily="Montserrat" fontWeight={900} fontSize={54} fill={[C.amber, C.teal, C.cream, C.pink][i % 4]} opacity={Math.min(1, (1 - p) * 3)}>{s}</text>; })}
      </g>
    </g>}
  </Svg>);
};

/** p12 196.64-206.1 : a complex calculation, then their ranking year by year: number 1 in 2016 and this year */
const RK: [number, number | null][] = [[2014, 3], [2015, 4], [2016, 1], [2017, 10], [2018, 8], [2019, 24], [2020, 37], [2021, 25], [2022, null], [2023, null], [2024, 36], [2025, 6], [2026, 1]];
export const ClosestScene: React.FC = () => {
  const T = useT(), t = step12(T); const calc = 1 - ease(T, 198.9, 199.5), draw = ease(T, 199.4, 204.6);
  const px = (y: number) => 120 + ((y - 2014) / 12) * 840, py = (r: number) => 720 + ((r - 1) / 36) * 820;
  const pts = RK.filter(([, r]) => r !== null).map(([y, r]) => [px(y), py(r as number)]);
  let len = 0; const seg = pts.slice(1).map((p, i) => { const l = Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]); len += l; return l; }); void seg;
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
  return (<Svg>
    <Sky base={C.royal} glow="peach" gy={1300} stars={26} t={t} />
    {calc > 0 && <g opacity={calc} transform="translate(540 1150)">{['Σ', '×', '÷', '√', '%', '+', '='].map((s, i) => { const a = i * 0.9 + t * 1.2; return <text key={i} x={Math.cos(a) * 260} y={Math.sin(a) * 260 + 30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={110} fill={[C.amber, C.cream, C.teal, C.pink][i % 4]}>{s}</text>; })}
      <circle r={120} fill="none" stroke={C.cream} strokeWidth={22} strokeDasharray="24 18" transform={`rotate(${t * 80})`} /></g>}
    {draw > 0 && <g>
      {[1, 10, 20, 30].map((r) => <g key={r}><path d={`M100 ${py(r)} L980 ${py(r)}`} stroke={C.cream} strokeWidth={2} opacity={0.2} /><text x={84} y={py(r) + 12} textAnchor="end" fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={C.cream}>{r}</text></g>)}
      {[2014, 2016, 2018, 2020, 2022, 2024, 2026].map((y) => <text key={y} x={px(y)} y={1620} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={C.cream}>{y}</text>)}
      <path d={d} stroke={C.amber} strokeWidth={12} fill="none" strokeLinejoin="round" strokeLinecap="round" strokeDasharray={`${len} ${len}`} strokeDashoffset={len * (1 - draw)} />
      {pts.map((p, i) => { const k = ap(T, 199.4 + (i / pts.length) * 5.0, 0.3); return <g key={i} transform={`translate(${p[0]} ${p[1]}) scale(${k})`}><circle r={20} fill={C.amber} /><circle r={10} fill={C.navy} /></g>; })}
      {[[2016, 204.86], [2026, 205.16]].map(([y, a]) => T > a ? <g key={y} transform={`translate(${px(y)} ${py(1) - 70}) scale(${back(T, a, 0.45)})`}><circle r={52} fill={C.amber} /><text y={22} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={62} fill={C.navy}>1</text><path d="M-40 -46 L-48 -86 L-20 -66 L0 -100 L20 -66 L48 -86 L40 -46Z" fill={C.amber} /></g> : null)}
    </g>}
  </Svg>);
};

/** p13 206.16-217.82 : the last message, a few days ago; after the day the script ran nothing is recorded; it re-runs any time */
export const LastScene: React.FC = () => {
  const T = useT(), t = step12(T); const W = 1330; const msg = back(T, 207.7, 0.5), rec = ap(T, 210.3, 0.3), stop = T > 213.4, ghost = ap(T, 213.6, 0.4), today = back(T, 215.4, 0.45), dyn = ap(T, 216.7, 0.3);
  return (<Svg>
    <rect width={1080} height={1920} fill={C.coral} /><Spray c="violet" x={-100} y={-100} w={1280} h={1100} dir="t" /><Spray c="amber" x={-100} y={700} w={1280} h={900} kind="rad" />
    <circle cx={540} cy={1160} r={170} fill={C.cream} />
    <path d="M-60 1300 L200 1150 L420 1300Z M600 1300 L840 1130 L1140 1300Z" fill={C.violet} />
    <path d={wave(W, 8, 80, t * 2)} fill={C.royal} /><Spray d={wave(W, 8, 80, t * 2)} c="navy" x={-60} y={W} w={1200} h={600} />
    {Array.from({length: 8}, (_, i) => <rect key={i} x={540 - (60 + i * 20) / 2 + jit(t, i, 10)} y={W + 30 + i * 30} width={60 + i * 20} height={6} rx={3} fill={C.cream} opacity={0.6} />)}
    <PaperBoat x={430} y={W - 20 + Math.sin(t * 2) * 5} s={0.9} rot={3} /><PaperBoat x={650} y={W - 24 + Math.cos(t * 2) * 5} s={0.9} rot={-3} d={C.sky} />
    {msg > 0 && <g transform={`translate(650 ${1040}) scale(${msg})`}><Bub x={0} y={0} w={260} h={130} c="#fff" sh="peach" side="r" /><text y={26} textAnchor="middle" fontSize={70}>😂🤍</text></g>}
    {/* recording: from the day the script ran */}
    {rec > 0 && <g transform="translate(100 700)" opacity={rec}><rect x={0} y={-50} width={250} height={100} rx={50} fill={C.deep} opacity={0.8} />
      {stop ? <rect x={34} y={-20} width={40} height={40} rx={6} fill={C.cream} /> : <circle cx={54} cy={0} r={22} fill="#FF3B3B" opacity={Math.floor(T * 2) % 2 ? 1 : 0.4} />}
      <text x={100} y={18} fontFamily="Montserrat" fontWeight={900} fontSize={48} fill={C.cream}>{stop ? 'STOP' : 'REC'}</text></g>}
    {/* after that day: bubbles pass, dotted, not saved */}
    {ghost > 0 && T < 215.6 && Array.from({length: 4}, (_, i) => { const p = ((T - 213.6) * 0.5 + i / 4) % 1; return <g key={i} opacity={ghost * Math.min(1, (1 - p) * 3) * (1 - lin(T, 215.2, 215.6))}><g transform={`translate(${440 + i * 150} ${900 - 280 * p})`}><rect x={-80} y={-36} width={160} height={72} rx={30} fill="none" stroke={C.cream} strokeWidth={5} strokeDasharray="12 10" /></g></g>; })}
    {today > 0 && <g transform={`translate(540 760) scale(${today})`}><rect x={-190} y={-60} width={380} height={120} rx={50} fill="none" stroke="#fff" strokeWidth={7} strokeDasharray="16 12" /><text y={20} textAnchor="middle" fontFamily="Cairo" fontWeight={900} fontSize={60} fill="#fff">النهارده</text>
      <g transform="translate(200 -60)"><circle r={36} fill={C.coral} /><path d="M-14 -14 L14 14 M14 -14 L-14 14" stroke="#fff" strokeWidth={9} strokeLinecap="round" /></g></g>}
    {dyn > 0 && <g transform={`translate(880 900) scale(${dyn}) rotate(${t * 180})`}><path d="M-50 0 A50 50 0 1 1 0 50" fill="none" stroke={C.teal} strokeWidth={16} strokeLinecap="round" /><path d="M-16 42 L4 54 L-10 70Z" fill={C.teal} transform="rotate(-20)" /></g>}
    {dyn > 0 && <PdfIcon x={880} y={900} s={0.35 * dyn} />}
  </Svg>);
};
