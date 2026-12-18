import React from 'react';
import {Img} from 'remotion';
import {Bub, C, Col, Spray, ap, back, img, jit, lin, rnd, useT} from './kit';

export const Svg: React.FC<{children: React.ReactNode}> = ({children}) => <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>{children}</svg>;
export const BC: [string, Col][] = [[C.sky, 'blue'], [C.cream, 'peach'], [C.blue, 'navy'], [C.peach, 'coral'], [C.pink, 'violet'], [C.royal, 'navy']];
export const fmt = (n: number) => Math.round(n).toLocaleString('en-US');
export const ease = (T: number, a: number, b: number) => { const p = lin(T, a, b); return p * p * (3 - 2 * p); };

/** night / dusk background: base colour, dark top, warm glow */
export const Sky: React.FC<{base?: string; top?: Col; glow?: Col; gy?: number; stars?: number; t?: number}> = ({base = C.royal, top = 'navy', glow = 'peach', gy = 700, stars = 0, t = 0}) => (<>
  <rect x={-200} y={-200} width={1480} height={2320} fill={base} />
  <Spray c={top} x={-100} y={-120} w={1280} h={1000} dir="t" /><Spray c={glow} x={-260} y={gy - 700} w={1600} h={1400} kind="rad" o={0.95} />
  {Array.from({length: stars}, (_, i) => <circle key={i} cx={rnd(i, 7) * 1080} cy={rnd(i, 8) * 760} r={1.6 + rnd(i, 9) * 3.2} fill={C.cream} opacity={0.3 + 0.6 * rnd(i + Math.floor(t * 6), 5)} />)}
</>);
export const Ground: React.FC<{y: number; c?: string; sh?: Col}> = ({y, c = C.navy, sh = 'violet'}) => (<><rect x={-100} y={y} width={1280} height={1920 - y + 100} fill={c} /><Spray c={sh} x={-100} y={y - 10} w={1280} h={220} dir="t" o={0.8} /></>);

/** anonymous person: soft silhouette, no face (nobody from the system is shown) */
export const Person: React.FC<{x: number; y: number; s?: number; c?: string; sh?: Col; o?: number; lit?: number; walk?: number}> = ({x, y, s = 1, c = C.violet, sh = 'navy', o = 1, lit = 0, walk = 0}) => {
  const lg = Math.sin(walk * 9) * 14 * (walk ? 1 : 0);
  const body = `M-46 -10 L-40 -150 Q-38 -190 0 -192 Q38 -190 40 -150 L46 -10Z`;
  return (<g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s})`} opacity={o}>
    {lit > 0 && <g opacity={lit}><Spray c="amber" x={-170} y={-330} w={340} kind="rad" /></g>}
    <path d={`M-18 -12 L${-22 + lg} 0 M18 -12 L${22 - lg} 0`} stroke={c} strokeWidth={20} strokeLinecap="round" />
    <path d={body} fill={c} /><Spray d={body} c={sh} x={-46} y={-150} w={92} h={150} o={0.8} />
    <circle cy={-236} r={40} fill={c} /><Spray d="M-40 -236 a40 40 0 1 0 80 0 a40 40 0 1 0 -80 0Z" c={sh} x={-40} y={-250} w={80} h={56} o={0.6} />
  </g>);
};

/** big number in Montserrat */
export const Big: React.FC<{x: number; y: number; n: string; s?: number; c?: string; a?: 'middle' | 'start' | 'end'; o?: number}> = ({x, y, n, s = 190, c = C.cream, a = 'middle', o = 1}) =>
  <text x={x} y={y} textAnchor={a} fontFamily="Montserrat" fontWeight={900} fontSize={s} fill={c} opacity={o} style={{letterSpacing: -3}}>{n}</text>;
/** short Arabic label inside svg (Cairo) */
export const Lab: React.FC<{x: number; y: number; t: string; s?: number; c?: string; o?: number; w?: number}> = ({x, y, t, s = 40, c = '#fff', o = 1, w = 800}) =>
  <text x={x} y={y} textAnchor="middle" direction="rtl" fontFamily="Cairo" fontWeight={800} fontSize={s} fill={c} opacity={o} style={{unicodeBidi: 'isolate'}} textLength={undefined} width={w}>{t}</text>;

/** app tile with a logo */
export const Tile: React.FC<{x: number; y: number; s?: number; src: string; bg?: string; r?: number}> = ({x, y, s = 1, src, bg = C.cream, r = 0}) => (
  <g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s.toFixed(3)}) rotate(${r.toFixed(1)})`}>
    <rect x={-80} y={-80} width={160} height={160} rx={44} fill={bg} /><Spray d="M-80 -20 L80 -20 L80 36 Q80 80 36 80 L-36 80 Q-80 80 -80 36Z" c="peach" x={-80} y={-20} w={160} h={100} o={0.55} />
    <image href={img(src)} x={-52} y={-52} width={104} height={104} /></g>);

/** phone frame, screen 0..w x 0..h in its own coords; children drawn inside the screen */
export const Phone: React.FC<{x: number; y: number; s?: number; r?: number; w?: number; h?: number; bg?: string; children?: React.ReactNode; id: string}> = ({x, y, s = 1, r = 0, w = 460, h = 900, bg = C.cream, children, id}) => (
  <g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r.toFixed(1)}) scale(${s.toFixed(3)}) translate(${-w / 2} ${-h / 2})`}>
    <rect x={-26} y={-26} width={w + 52} height={h + 52} rx={70} fill={C.deep} /><Spray d={`M-26 ${h * 0.4} L${w + 26} ${h * 0.4} L${w + 26} ${h + 26} L-26 ${h + 26}Z`} c="violet" x={-26} y={h * 0.4} w={w + 52} h={h * 0.6 + 26} o={0.5} />
    <clipPath id={id}><rect width={w} height={h} rx={48} /></clipPath>
    <g clipPath={`url(#${id})`}><rect width={w} height={h} fill={bg} />{children}</g>
    <rect x={w / 2 - 60} y={14} width={120} height={30} rx={15} fill={C.deep} />
  </g>);

/** pdf file icon (no content of the real cover) */
export const PdfIcon: React.FC<{x: number; y: number; s?: number; r?: number}> = ({x, y, s = 1, r = 0}) => (
  <g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${r.toFixed(1)}) scale(${s.toFixed(3)})`}>
    <path d="M-80 -110 L40 -110 L80 -70 L80 110 L-80 110Z" fill={C.cream} /><path d="M40 -110 L40 -70 L80 -70Z" fill={C.peach} />
    <Spray d="M-80 -110 L40 -110 L80 -70 L80 110 L-80 110Z" c="peach" x={-80} y={0} w={160} h={110} o={0.7} />
    <path d="M-56 40 Q-20 0 0 30 Q20 0 56 40" fill="none" stroke={C.royal} strokeWidth={7} />
    <rect x={-70} y={62} width={140} height={34} rx={8} fill={C.coral} /><text y={89} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={28} fill="#fff">PDF</text></g>);

/** a lock */
export const Lock: React.FC<{x: number; y: number; s?: number; shut?: number; c?: string}> = ({x, y, s = 1, shut = 1, c = C.amber}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d={`M-50 ${-20 - (1 - shut) * 40} L-50 ${-70 - (1 - shut) * 40} Q-50 ${-130 - (1 - shut) * 40} 0 ${-130 - (1 - shut) * 40} Q50 ${-130 - (1 - shut) * 40} 50 ${-70 - (1 - shut) * 40} L50 -20`} fill="none" stroke={C.cream} strokeWidth={22} />
    <rect x={-90} y={-30} width={180} height={150} rx={30} fill={c} /><Spray d="M-90 -30 L90 -30 L90 120 L-90 120Z" c="coral" x={-90} y={20} w={180} h={100} o={0.7} />
    <circle cy={30} r={18} fill={C.deep} /><rect x={-7} y={36} width={14} height={40} rx={6} fill={C.deep} /></g>);

/** the real page of the PDF. While T < big.until it is shown big (crop of its text) at big.x/y, then it flies to the corner. */
export const RealPage: React.FC<{n: number; at: number; out: number; big?: {until: number; w: number; x: number; y: number; crop?: [number, number]}}> = ({n, at, out, big}) => {
  const T = useT(); if (T < at || T >= out) return null;
  const p = ap(T, at, 0.45), q = lin(T, out - 0.2, out);
  const src = img(`pdf/p${String(n).padStart(2, '0')}.jpg`);
  const corner = (o = 1) => (<div style={{position: 'absolute', right: 56, top: 196, width: 214, opacity: o, transform: `translate(${(1 - p) * 340 + q * 340}px, 0) rotate(${3 + (1 - p) * 14}deg)`}}>
    <div style={{background: '#fff', padding: 8, borderRadius: 12, boxShadow: '0 18px 44px rgba(5,4,54,.55)'}}><Img src={src} style={{width: 198, display: 'block', borderRadius: 6}} /></div>
    <div dir="rtl" style={{marginTop: 10, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 800, fontSize: 27, color: '#fff', textShadow: '0 2px 10px rgba(5,4,54,.9)'}}>الصفحة الحقيقية</div></div>);
  if (!big || T >= big.until + 0.45) return corner();
  const k = ap(T, big.until, 0.45); // 0 = big, 1 = gone to the corner
  const [c0, c1] = big.crop ?? [0, 1]; const ratio = 1300 / 732, h = big.w * ratio * (c1 - c0);
  const enter = back(T, at, 0.5);
  return (<>{k > 0.6 && corner(lin(k, 0.6, 1))}
    <div style={{position: 'absolute', left: big.x, top: big.y, width: big.w, transform: `translate(-50%, 0) translate(${k * 330}px, ${-k * 200}px) scale(${(0.6 + 0.4 * enter) * (1 - 0.6 * k)}) rotate(${(1 - enter) * -8 + k * 6}deg)`, opacity: 1 - lin(k, 0.6, 1)}}>
      <div style={{background: '#fff', padding: 12, borderRadius: 18, boxShadow: '0 30px 70px rgba(5,4,54,.6)'}}>
        <div style={{width: big.w - 24, height: h - 24 * (c1 - c0), overflow: 'hidden', borderRadius: 10}}><Img src={src} style={{width: big.w - 24, display: 'block', transform: `translateY(${-(big.w - 24) * ratio * c0}px)`}} /></div></div>
      <div dir="rtl" style={{marginTop: 12, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 800, fontSize: 36, color: '#fff', textShadow: '0 2px 12px rgba(5,4,54,.9)'}}>الصفحة الحقيقية</div>
    </div></>);
};

/** side paper note (his own words written, not said): small, taped, at one side of the frame */
export const Note: React.FC<{at: number; out: number; a: string; b?: string; y?: number; r?: number; side?: 'l' | 'r'; small?: boolean; w?: number}> = ({at, out, a, b, y = 130, r = -2, side = 'r', w = 430}) => {
  const T = useT(); if (T < at || T >= out) return null;
  const p = back(T, at, 0.5), q = lin(T, out - 0.25, out), dx = side === 'r' ? 1 : -1;
  return (<div dir="rtl" style={{position: 'absolute', [side === 'r' ? 'right' : 'left']: 44, top: y, width: w, transform: `translate(${dx * ((1 - p) * 120 + q * 80)}px, 0) rotate(${r + (1 - p) * 5 * dx}deg)`, opacity: Math.min(1, p * 2) * (1 - q)}}>
    <div style={{position: 'absolute', left: '50%', top: -16, width: 120, height: 32, marginLeft: -60, background: 'rgba(255,240,210,.75)', transform: 'rotate(3deg)', boxShadow: '0 2px 6px rgba(0,0,0,.15)'}} />
    <div style={{background: C.cream, borderRadius: 8, padding: '18px 24px 20px', boxShadow: '0 16px 36px rgba(5,4,54,.5)', textAlign: 'center', backgroundImage: 'repeating-linear-gradient(180deg, transparent 0 44px, rgba(27,54,196,.12) 44px 46px)'}}>
      <div style={{fontFamily: 'Cairo', fontWeight: 800, fontSize: w < 400 ? 28 : 31, lineHeight: 1.4, color: C.navy}}>{a}</div>
      {b && <div style={{fontFamily: 'Cairo', fontWeight: 600, fontSize: w < 400 ? 24 : 27, lineHeight: 1.45, color: C.royal, marginTop: 6, whiteSpace: 'pre-line'}}>{b}</div>}
    </div></div>);
};

/** speech bubble cloud used by many scenes */
export const Cloud: React.FC<{n: number; cx: number; cy: number; rx: number; ry: number; t: number; at: number; s?: number; keep?: (x: number, y: number) => boolean}> = ({n, cx, cy, rx, ry, t, at, s = 1, keep}) => {
  const T = useT();
  return (<>{Array.from({length: n}, (_, i) => { const a = i * 2.4 + t * 0.25, r = 0.55 + 0.45 * rnd(i, 3), x = cx + Math.cos(a) * rx * r, y = cy + Math.sin(a) * ry * r; if (keep && !keep(x, y)) return null;
    return <Bub key={i} x={x + jit(t, i, 2)} y={y} w={(110 + rnd(i, 1) * 70) * s} h={(56 + rnd(i, 2) * 20) * s} c={BC[i % 6][0]} sh={BC[i % 6][1]} side={i % 2 ? 'l' : 'r'} rot={Math.sin(a) * 14} s={ap(T, at + (i % 20) * 0.03, 0.35)} lines={1 + (i % 2)} />; })}</>);
};

/** a picture card (polaroid) that pops in big and leaves */
export const PicCard: React.FC<{src: string; at: number; out: number; x: number; y: number; w: number; r?: number; label?: string; ltr?: boolean}> = ({src, at, out, x, y, w, r = -3, label, ltr}) => {
  const T = useT(); if (T < at || T >= out) return null;
  const p = back(T, at, 0.5), q = lin(T, out - 0.25, out);
  return (<div style={{position: 'absolute', left: x, top: y, width: w, transform: `translate(-50%,-50%) translateY(${q * -80}px) rotate(${r + (1 - p) * -10}deg) scale(${0.5 + 0.5 * p})`, opacity: Math.min(1, p * 2) * (1 - q)}}>
    <div style={{background: '#fff', padding: 12, borderRadius: 16, boxShadow: '0 28px 64px rgba(5,4,54,.55)'}}><Img src={img(src)} style={{width: w - 24, display: 'block', borderRadius: 8}} /></div>
    {label && <div dir={ltr ? 'ltr' : 'rtl'} style={{marginTop: 12, textAlign: 'center', fontFamily: ltr ? 'Montserrat' : 'Cairo', fontWeight: 800, fontSize: 36, color: '#fff', textShadow: '0 2px 12px rgba(5,4,54,.9)'}}>{label}</div>}
  </div>);
};
