import React from 'react';
import {interpolate} from 'remotion';
import {AR, EN, ease} from '../film/kit';

// «Computer From Scratch» explainer kit (Ramadan 2027 series, 2026-12-08). Colours = the build catalog's world colours.
export const W: Record<string, [string, string, string, string]> = {
  A: ['Lightning Land', '⚡', '#F5A300', '#FFF4D6'], B: ['Sand Kingdom', '🏜️', '#F26B1D', '#FFE6D6'], C: ['Number Mountain', '⛰️', '#14A660', '#DDF5E8'],
  D: ['The Machine', '⚙️', '#2D7FF9', '#DCEAFF'], E: ['Tower of Words', '🗼', '#8B5CF6', '#ECE4FF'], F: ['The Mind Lab', '🧠', '#E8366F', '#FFE0EA'],
};
export const WORLD_OF = (lvl: number) => (lvl <= 3 ? 'A' : lvl <= 8 ? 'B' : lvl <= 14 ? 'C' : lvl <= 20 ? 'D' : lvl <= 23 ? 'E' : 'F');
export const INK = '#1d2430', DIM = '#7d8799', PAPER = '#FFF8EC', CARD = '#FFFFFF', LINE = '#E7DFD0', RED = '#FF5A5F', ON = '#FFB800', CU = '#C46A2E';
export {AR, EN, ease};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const ap = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], {...cl, easing: ease});
export const vis = (t: number, a: number, b: number, d = 0.4) => Math.min(ap(t, a, d), 1 - ap(t, b - d, d));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
export const bits = (n: number, w = 8) => n.toString(2).padStart(w, '0').split('').map(Number);
export const enTxt = (size: number, color = INK, weight = 700): React.CSSProperties => ({fontFamily: EN, fontSize: size, color, fontWeight: weight});

// ---------- SVG atoms (stage = 1680 x 600 viewBox) ----------
export const T: React.FC<{x: number; y: number; s?: number; c?: string; w?: number; a?: 'start' | 'middle' | 'end'; o?: number; children: React.ReactNode; mono?: boolean}> =
  ({x, y, s = 26, c = INK, w = 700, a = 'middle', o = 1, children, mono}) => (
    <text x={x} y={y} fontFamily={mono ? 'Consolas, monospace' : EN} fontSize={s} fill={c} fontWeight={w} textAnchor={a} opacity={o} dominantBaseline="middle">{children}</text>
  );

export const Led: React.FC<{x: number; y: number; on: number; c?: string; r?: number; dead?: boolean}> = ({x, y, on, c = RED, r = 22, dead}) => (
  <g transform={`translate(${x} ${y})`}>
    {on > 0.02 ? <circle r={r * 2.4} fill={c} opacity={0.22 * on} /> : null}
    <path d={`M${-r},${r * 0.9} L${-r},${-r * 0.2} A${r},${r} 0 0 1 ${r},${-r * 0.2} L${r},${r * 0.9} Z`} fill={on > 0.5 ? c : dead ? '#8a8f99' : '#f3c6c7'} stroke={INK} strokeWidth={3} />
    <rect x={-r * 1.2} y={r * 0.9} width={r * 2.4} height={r * 0.35} rx={3} fill="#d9d9d9" stroke={INK} strokeWidth={2.5} />
  </g>
);

export const Wire: React.FC<{d: string; on?: number; c?: string; w?: number; dash?: boolean}> = ({d, on = 0, c = INK, w = 5, dash}) => (
  <g>
    <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={dash ? '10 10' : undefined} />
    {on > 0.02 ? <path d={d} fill="none" stroke={ON} strokeWidth={w + 6} strokeLinecap="round" strokeLinejoin="round" opacity={0.35 * on} /> : null}
  </g>
);

// charges flowing along a polyline (points), speed px/s, visible when on
export const Flow: React.FC<{pts: [number, number][]; t: number; on: number; n?: number; speed?: number; c?: string; r?: number}> = ({pts, t, on, n = 18, speed = 140, c = '#2D7FF9', r = 7}) => {
  if (on <= 0.02) return null;
  const seg = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
  const L = seg.reduce((a, b) => a + b, 0);
  const at = (d: number): [number, number] => {
    d = ((d % L) + L) % L;
    for (let i = 0; i < seg.length; i++) {
      if (d <= seg[i]) { const k = d / seg[i]; return [lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k)]; }
      d -= seg[i];
    }
    return pts[pts.length - 1];
  };
  return <g opacity={on}>{Array.from({length: n}, (_, i) => { const [x, y] = at(i * L / n + t * speed); return <circle key={i} cx={x} cy={y} r={r} fill={c} />; })}</g>;
};

export const Battery: React.FC<{x: number; y: number; v?: string}> = ({x, y, v = '5V'}) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={-34} y={-70} width={68} height={140} rx={10} fill="#2b2f3a" stroke={INK} strokeWidth={3} />
    <rect x={-34} y={-70} width={68} height={46} rx={10} fill={ON} stroke={INK} strokeWidth={3} />
    <rect x={-12} y={-84} width={24} height={14} rx={3} fill="#bbb" stroke={INK} strokeWidth={2.5} />
    <T x={0} y={-46} s={26} w={800}>+</T><T x={0} y={45} s={30} c="#fff" w={800}>−</T>
    <T x={0} y={8} s={20} c="#fff" w={800}>{v}</T>
  </g>
);

export const Resistor: React.FC<{x: number; y: number; vertical?: boolean; hi?: number}> = ({x, y, vertical, hi = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${vertical ? 90 : 0})`}>
    {hi > 0.02 ? <rect x={-56} y={-30} width={112} height={60} rx={30} fill={ON} opacity={0.3 * hi} /> : null}
    <rect x={-40} y={-16} width={80} height={32} rx={14} fill="#e8cf9a" stroke="#8a6d3b" strokeWidth={3} />
    <rect x={-22} y={-16} width={7} height={32} fill="#a33" /><rect x={-6} y={-16} width={7} height={32} fill="#333" /><rect x={10} y={-16} width={7} height={32} fill="#c90" />
  </g>
);

// a knife switch: closed 1 = lever flat
export const Switch: React.FC<{x: number; y: number; closed: number; vertical?: boolean; label?: string}> = ({x, y, closed, vertical, label}) => {
  const ang = -38 * (1 - closed);
  return (
    <g transform={`translate(${x} ${y}) rotate(${vertical ? 90 : 0})`}>
      <circle cx={-40} cy={0} r={8} fill={INK} /><circle cx={40} cy={0} r={8} fill={INK} />
      <line x1={-40} y1={0} x2={-40 + 82 * Math.cos(ang * Math.PI / 180)} y2={82 * Math.sin(ang * Math.PI / 180)} stroke={closed > 0.5 ? '#14A660' : INK} strokeWidth={7} strokeLinecap="round" />
      {label ? <T x={0} y={vertical ? -40 : 44} s={24} c={DIM}>{label}</T> : null}
    </g>
  );
};

// standard gate symbols, box ~ 120 x 90 centred on (x,y); inputs at x-60, output at x+60(+bubble)
export const Gate: React.FC<{type: string; x: number; y: number; s?: number; c?: string; fill?: string}> = ({type, x, y, s = 1, c = INK, fill = CARD}) => {
  const base = type.replace(/^N(?=AND|OR)/, '').replace('XNOR', 'XOR');
  const bub = type === 'NOT' || type === 'NAND' || type === 'NOR' || type === 'XNOR';
  let body = '';
  if (base === 'AND') body = 'M-50,-40 L0,-40 A40,40 0 0 1 0,40 L-50,40 Z';
  else if (base === 'OR' || base === 'XOR') body = 'M-50,-40 Q-5,-40 40,0 Q-5,40 -50,40 Q-30,0 -50,-40 Z';
  else body = 'M-40,-38 L30,0 L-40,38 Z';
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d={body} fill={fill} stroke={c} strokeWidth={4} strokeLinejoin="round" />
      {base === 'XOR' ? <path d="M-62,-40 Q-42,0 -62,40" fill="none" stroke={c} strokeWidth={4} /> : null}
      {bub ? <circle cx={base === 'AND' ? 48 : base === 'NOT' ? 38 : 48} cy={0} r={8} fill={fill} stroke={c} strokeWidth={4} /> : null}
    </g>
  );
};
export const gateFn: Record<string, (a: number, b: number) => number> = {
  AND: (a, b) => a & b, OR: (a, b) => a | b, NOT: (a) => 1 - a, NAND: (a, b) => 1 - (a & b), NOR: (a, b) => 1 - (a | b), XOR: (a, b) => a ^ b, XNOR: (a, b) => 1 - (a ^ b),
};

// a row of bit lamps; labels under (place values) optional
export const BitRow: React.FC<{x: number; y: number; v: number[]; size?: number; gap?: number; c?: string; labels?: string[]; o?: number}> = ({x, y, v, size = 46, gap = 12, c = RED, labels, o = 1}) => (
  <g opacity={o}>
    {v.map((b, i) => {
      const cx = x + i * (size + gap) + size / 2;
      return (
        <g key={i}>
          {b ? <circle cx={cx} cy={y} r={size * 0.85} fill={c} opacity={0.18} /> : null}
          <circle cx={cx} cy={y} r={size / 2} fill={b ? c : '#EEE7DA'} stroke={INK} strokeWidth={3} />
          <T x={cx} y={y + 1} s={size * 0.45} c={b ? '#fff' : DIM} w={800}>{b}</T>
          {labels ? <T x={cx} y={y + size * 0.95} s={size * 0.36} c={DIM} w={700}>{labels[i]}</T> : null}
        </g>
      );
    })}
  </g>
);
export const bitW = (n: number, size = 46, gap = 12) => n * size + (n - 1) * gap;

export const Chip: React.FC<{x: number; y: number; w?: number; label: string; pins?: number; c?: string}> = ({x, y, w = 260, label, pins = 7, c = '#22252c'}) => {
  const h = 100;
  return (
    <g transform={`translate(${x} ${y})`}>
      {Array.from({length: pins}, (_, i) => {
        const px = -w / 2 + 22 + i * ((w - 44) / (pins - 1));
        return <g key={i}><rect x={px - 6} y={-h / 2 - 18} width={12} height={20} fill="#c7c9cf" stroke={INK} strokeWidth={1.5} /><rect x={px - 6} y={h / 2 - 2} width={12} height={20} fill="#c7c9cf" stroke={INK} strokeWidth={1.5} /></g>;
      })}
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={8} fill={c} stroke={INK} strokeWidth={3} />
      <circle cx={-w / 2} cy={0} r={12} fill="#3a3e48" />
      <T x={0} y={2} s={26} c="#e8ebf2" w={800}>{label}</T>
    </g>
  );
};

export const Box: React.FC<{x: number; y: number; w: number; h: number; c?: string; fill?: string; r?: number; o?: number; sw?: number; children?: React.ReactNode}> =
  ({x, y, w, h, c = INK, fill = CARD, r = 18, o = 1, sw = 3, children}) => (
    <g opacity={o}><rect x={x} y={y} width={w} height={h} rx={r} fill={fill} stroke={c} strokeWidth={sw} />{children}</g>
  );

export const Arrow: React.FC<{x1: number; y1: number; x2: number; y2: number; c?: string; w?: number; k?: number}> = ({x1, y1, x2, y2, c = INK, w = 5, k = 1}) => {
  const xe = lerp(x1, x2, k), ye = lerp(y1, y2, k);
  const a = Math.atan2(y2 - y1, x2 - x1);
  if (k <= 0.01) return null;
  return (
    <g>
      <line x1={x1} y1={y1} x2={xe} y2={ye} stroke={c} strokeWidth={w} strokeLinecap="round" />
      <path d={`M${xe},${ye} L${xe - 18 * Math.cos(a - 0.45)},${ye - 18 * Math.sin(a - 0.45)} L${xe - 18 * Math.cos(a + 0.45)},${ye - 18 * Math.sin(a + 0.45)} Z`} fill={c} />
    </g>
  );
};

// Bit, the mascot (the catalog's LED with a face), centred at (x,y), height ~ 120*s
export const Bit: React.FC<{x: number; y: number; s?: number; t: number; mood?: 'happy' | 'wow' | 'think'; talk?: number}> = ({x, y, s = 1, t, mood = 'happy', talk = 0}) => {
  const bob = Math.sin(t * 2.2) * 5;
  const blink = (t % 3.3) > 3.18 ? 0.15 : 1;
  const mo = 2 + talk * 7;
  return (
    <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
      <ellipse cx={0} cy={66} rx={34} ry={6} fill="rgba(0,0,0,0.12)" />
      <g transform="translate(-40 -50)">
        <circle cx={40} cy={34} r={46} fill={RED} opacity={0.16 + 0.06 * Math.sin(t * 5)} />
        <path d="M20,52 L20,30 A20,20 0 0 1 60,30 L60,52 Z" fill={RED} stroke={INK} strokeWidth={2.5} />
        <ellipse cx={32} cy={24} rx={5} ry={8} fill="#fff" opacity={0.55} />
        <rect x={14} y={52} width={52} height={8} rx={3} fill="#d9d9d9" stroke={INK} strokeWidth={2.5} />
        <line x1={30} y1={60} x2={30} y2={76} stroke={INK} strokeWidth={3} /><line x1={50} y1={60} x2={50} y2={80} stroke={INK} strokeWidth={3} />
        <ellipse cx={33} cy={36} rx={3.2} ry={3.2 * blink} fill={INK} /><ellipse cx={47} cy={36} rx={3.2} ry={3.2 * blink} fill={INK} />
        {mood === 'wow' ? <ellipse cx={40} cy={46} rx={3.5} ry={2 + mo * 0.4} fill={INK} />
          : mood === 'think' ? <line x1={35} y1={46} x2={45} y2={45} stroke={INK} strokeWidth={2.5} />
            : <path d={`M33,44 Q40,${48 + mo * 0.5} 47,44`} fill="none" stroke={INK} strokeWidth={2.5} strokeLinecap="round" />}
        <g stroke={ON} strokeWidth={3} strokeLinecap="round" opacity={0.6 + 0.4 * Math.sin(t * 7)}>
          <line x1={8} y1={18} x2={2} y2={12} /><line x1={72} y1={18} x2={78} y2={12} /><line x1={40} y1={4} x2={40} y2={-3} />
        </g>
      </g>
    </g>
  );
};

// label pill drawn in SVG (English only)
export const Tag: React.FC<{x: number; y: number; text: string; c?: string; bg?: string; s?: number; o?: number}> = ({x, y, text, c = '#fff', bg = INK, s = 24, o = 1}) => {
  const w = text.length * s * 0.74 + s * 1.6;
  return (
    <g opacity={o} transform={`translate(${x} ${y})`}>
      <rect x={-w / 2} y={-s * 0.95} width={w} height={s * 1.9} rx={s * 0.95} fill={bg} />
      <T x={0} y={1} s={s} c={c} w={800}>{text}</T>
    </g>
  );
};
