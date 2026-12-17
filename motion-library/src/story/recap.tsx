import React from 'react';
import {Bub, C, Spray, ap, back, blinkAt, jit, lin, rnd, step12, useT} from './kit';
import {AlyBust} from './people';
import {PaperBoat} from './song';
import {Lock, PdfIcon, Sky, Svg, ease} from './parts';

const Card: React.FC<{k: number; s?: number}> = ({k, s = 1}) => (<g transform={`scale(${s})`}>
  <rect x={-70} y={-60} width={140} height={120} rx={20} fill={C.cream} /><Spray d="M-70 -60 L70 -60 L70 60 L-70 60Z" c="peach" x={-70} y={0} w={140} h={60} o={0.6} />
  {k === 0 && [0, 1, 2].map((j) => <rect key={j} x={-44 + j * 32} y={36 - [40, 70, 54][j]} width={22} height={[40, 70, 54][j]} rx={5} fill={[C.coral, C.royal, C.teal][j]} />)}
  {k === 1 && <g><circle r={38} fill={C.royal} /><path d="M0 0 L0 -38 A38 38 0 0 1 36 12Z" fill={C.amber} /></g>}
  {k === 2 && <path d="M-46 30 L-16 0 L10 16 L46 -30" stroke={C.coral} strokeWidth={9} fill="none" strokeLinecap="round" />}
  {k === 3 && <text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={80} fill={C.coral}>!</text>}
</g>);

/** 101.2-106.3 : statistics about himself that surprised him, locked in a box: too private */
export const SecretScene: React.FC = () => {
  const T = useT(), t = step12(T); const into = ease(T, 103.6, 104.2), lid = ap(T, 104.15, 0.25), lk = back(T, 104.86, 0.45);
  return (<Svg>
    <Sky base={C.royal} glow="violet" gy={800} stars={34} t={t} />
    <g transform="translate(540 1110) scale(1.15)"><AlyBust mood={T > 102.4 && T < 103.6 ? 'talk' : T > 104.8 ? 'calm' : 'smile'} mouth={0.9} look={[Math.sin(t * 2) * 0.8, -0.6]} blink={blinkAt(t, 0.2)} /></g>
    {Array.from({length: 8}, (_, i) => { const a = i * 0.785 + t * 0.9, p = back(T, 101.3 + i * 0.12, 0.4); const x0 = 540 + Math.cos(a) * 360, y0 = 820 + Math.sin(a) * 200; const x = x0 + (540 - x0) * into, y = y0 + (1540 - y0) * into;
      return p > 0 && lid < 1 ? <g key={i} transform={`translate(${x} ${y}) rotate(${jit(t, i, 6)}) scale(${p * (1 - 0.7 * into)})`}><Card k={i % 4} /></g> : null; })}
    {T > 102.44 && T < 103.6 && <g transform={`translate(780 640) scale(${back(T, 102.44, 0.3)}) rotate(10)`}><text textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={170} fill={C.amber}>!</text></g>}
    {/* the box */}
    <g opacity={ap(T, 103.4, 0.3)}>
      <path d="M330 1540 L750 1540 L750 1800 L330 1800Z" fill="#6B3E2E" /><Spray d="M330 1540 L750 1540 L750 1800 L330 1800Z" c="navy" x={330} y={1540} w={420} h={260} dir="l" o={0.8} />
      <g transform={`rotate(${-70 * (1 - lid)} 330 1540)`}><path d="M310 1500 L770 1500 L770 1550 L310 1550Z" fill="#8A5240" /></g>
      {lk > 0 && <Lock x={540} y={1690} s={0.7 * lk} shut={ap(T, 105.2, 0.2)} />}
    </g>
  </Svg>);
};

/** 109.1-117.4 : like YouTube Recap or Facebook Memories, he made «حكايتنا»: automatic, no tokens */
export const RecapScene: React.FC = () => {
  const T = useT(), t = step12(T); const yt = back(T, 110.1, 0.45), fb = back(T, 112.12, 0.45), merge = ease(T, 113.0, 113.6), book = back(T, 113.3, 0.5), auto = ap(T, 114.3, 0.4);
  const pos = (x: number, y: number) => [x + (540 - x) * merge, y + (1080 - y) * merge];
  const [yx, yy] = pos(290, 760), [fx, fy] = pos(790, 760);
  return (<Svg>
    <Sky base={C.royal} glow="peach" gy={1100} stars={24} t={t} />
    {merge < 1 && yt > 0 && <g transform={`translate(${yx} ${yy}) scale(${yt * (1 - 0.8 * merge)}) rotate(-5)`}><rect x={-180} y={-200} width={360} height={400} rx={40} fill="#FF3B3B" /><Spray d="M-180 -200 L180 -200 L180 200 L-180 200Z" c="coral" x={-180} y={0} w={360} h={200} o={0.7} />
      <rect x={-90} y={-150} width={180} height={124} rx={34} fill="#fff" /><path d="M-24 -116 L34 -88 L-24 -60Z" fill="#FF3B3B" />
      {[0, 1, 2, 3].map((j) => <rect key={j} x={-110 + j * 60} y={150 - (40 + 60 * Math.abs(Math.sin(t * 3 + j)))} width={40} height={40 + 60 * Math.abs(Math.sin(t * 3 + j))} rx={10} fill="#fff" opacity={0.8} />)}
      <text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={64} fill="#fff">Recap</text></g>}
    {merge < 1 && fb > 0 && <g transform={`translate(${fx} ${fy}) scale(${fb * (1 - 0.8 * merge)}) rotate(5)`}><rect x={-180} y={-200} width={360} height={400} rx={40} fill="#1877F2" /><Spray d="M-180 -200 L180 -200 L180 200 L-180 200Z" c="navy" x={-180} y={0} w={360} h={200} o={0.6} />
      {[2, 1, 0].map((j) => <g key={j} transform={`translate(${(j - 1) * 30} ${-60 - j * 12}) rotate(${(j - 1) * 9})`}><rect x={-90} y={-70} width={180} height={140} rx={10} fill="#fff" /><rect x={-76} y={-56} width={152} height={92} fill={[C.sky, C.peach, C.pink][j]} /><circle cx={-30} cy={-20} r={16} fill={C.cream} /></g>)}
      <text y={140} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={52} fill="#fff">Memories</text></g>}
    {book > 0 && <g transform={`translate(540 1080) scale(${book})`}>
      <Spray c="cream" x={-380} y={-380} w={760} kind="rad" o={0.8} />
      {/* gears around: automatic */}
      {auto > 0 && [[-300, -200, 1], [300, -160, -1], [-280, 230, -1], [290, 250, 1]].map(([x, y, d], i) => <g key={i} transform={`translate(${x} ${y}) rotate(${t * 90 * d}) scale(${auto})`}><circle r={52} fill="none" stroke={C.amber} strokeWidth={22} strokeDasharray="18 14" /><circle r={18} fill={C.amber} /></g>)}
      <rect x={-230} y={-300} width={460} height={600} rx={22} fill={C.navy} /><rect x={-214} y={-290} width={430} height={580} rx={16} fill={C.peach} /><Spray d="M-214 -290 L216 -290 L216 290 L-214 290Z" c="royal" x={-214} y={-290} w={430} h={300} dir="t" o={0.7} />
      <circle cx={0} cy={-60} r={110} fill={C.cream} /><PaperBoat x={-70} y={80} s={0.55} /><PaperBoat x={80} y={80} s={0.55} d={C.sky} />
      <rect x={-214} y={130} width={430} height={160} fill={C.royal} /><text y={240} textAnchor="middle" fontFamily="Cairo" fontWeight={900} fontSize={84} fill="#fff">حكايتنا</text>
    </g>}
    {/* tokens: not needed */}
    {T > 116.1 && <g>{Array.from({length: 7}, (_, i) => { const p = lin(T, 116.1 + i * 0.07, 117.0 + i * 0.07); return <g key={i} transform={`translate(${200 + i * 110} ${380 + 1000 * p * p}) rotate(${p * 300})`} opacity={1 - p}><circle r={40} fill={C.amber} /><text y={16} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={44} fill={C.coral}>T</text></g>; })}
      <g transform={`translate(540 560) scale(${back(T, 116.48, 0.4)})`}><circle r={110} fill={C.amber} /><text y={34} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={110} fill={C.coral}>T</text><circle r={140} fill="none" stroke={C.coral} strokeWidth={24} /><path d="M-100 100 L100 -100" stroke={C.coral} strokeWidth={24} strokeLinecap="round" /></g></g>}
  </Svg>);
};

/** 117.4-125.65 : a ready script: type a name, it gathers a PDF of their story */
export const ScriptScene: React.FC = () => {
  const T = useT(), t = step12(T); const win = back(T, 117.45, 0.5), typed = lin(T, 119.6, 120.4), run = T > 120.5, out = ease(T, 121.3, 122.0), open = ease(T, 122.7, 123.6);
  const ph = 'اسم الشخص'; const shown = ph.slice(0, Math.ceil(ph.length * typed));
  return (<Svg>
    <Sky base={C.royal} glow="pink" gy={900} stars={20} t={t} />
    <g transform={`translate(540 760) scale(${win * (1 - 0.25 * open)})`}>
      <rect x={-400} y={-300} width={800} height={600} rx={30} fill={C.deep} /><rect x={-400} y={-300} width={800} height={70} rx={30} fill={C.navy} />
      {[0, 1, 2].map((i) => <circle key={i} cx={-350 + i * 40} cy={-265} r={12} fill={[C.coral, C.amber, C.teal][i]} />)}
      <text x={0} y={-252} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={C.cream}>story.py</text>
      {Array.from({length: 4}, (_, i) => <rect key={i} x={-340 + (i % 2) * 40} y={-190 + i * 50} width={(260 + rnd(i, 3) * 300) * lin(T, 117.6 + i * 0.15, 118.2 + i * 0.15)} height={24} rx={12} fill={[C.teal, C.sky, C.amber, C.pink][i]} opacity={0.85} />)}
      {/* name field */}
      <rect x={-320} y={30} width={640} height={110} rx={24} fill={C.cream} opacity={ap(T, 119.4, 0.3)} />
      <text x={290} y={104} textAnchor="start" direction="rtl" fontFamily="Cairo" fontWeight={800} fontSize={54} fill={C.navy} opacity={ap(T, 119.4, 0.3)}>{shown}</text>
      {/* run button */}
      <g transform={`translate(0 220) scale(${run && T < 120.7 ? 0.9 : 1})`} opacity={ap(T, 119.6, 0.3)}><rect x={-120} y={-44} width={240} height={88} rx={44} fill={run ? C.teal : C.royal} /><path d="M-20 -22 L26 0 L-20 22Z" fill="#fff" /></g>
      {run && T < 121.5 && <g transform={`translate(260 220) rotate(${t * 200})`}><circle r={30} fill="none" stroke={C.amber} strokeWidth={10} strokeDasharray="30 20" /></g>}
    </g>
    {/* the PDF comes out and opens: everything about the two of them */}
    {out > 0 && <g transform={`translate(${540} ${1080 + 380 * out}) scale(${(0.6 + 0.6 * out) * (1 - 0.3 * open)})`}><PdfIcon x={0} y={0} s={1.4} r={jit(t, 1, 2)} /></g>}
    {open > 0 && [0, 1, 2, 3, 4].map((i) => { const a = -50 + i * 25; const p = lin(open, i * 0.12, 0.5 + i * 0.12);
      return <g key={i} transform={`translate(540 1560) rotate(${a * p}) translate(0 -330)`} opacity={p}><rect x={-110} y={-150} width={220} height={300} rx={16} fill={C.cream} /><Spray d="M-110 -150 L110 -150 L110 150 L-110 150Z" c="peach" x={-110} y={0} w={220} h={150} o={0.6} />
        {i === 0 && <Bub x={0} y={-20} w={130} h={70} c={C.sky} sh="blue" lines={1} />}{i === 1 && [0, 1, 2].map((j) => <rect key={j} x={-60 + j * 44} y={60 - [50, 100, 70][j]} width={30} height={[50, 100, 70][j]} rx={6} fill={[C.coral, C.royal, C.teal][j]} />)}
        {i === 2 && <g><circle r={60} fill={C.royal} /><path d="M0 0 L0 -44 M0 0 L30 16" stroke="#fff" strokeWidth={8} strokeLinecap="round" /></g>}{i === 3 && <PaperBoat x={0} y={20} s={0.55} />}
        {i === 4 && <path d="M0 24 C-50 -14 -26 -56 0 -28 C26 -56 50 -14 0 24Z" fill={C.coral} transform="scale(1.4)" />}</g>; })}
  </Svg>);
};
