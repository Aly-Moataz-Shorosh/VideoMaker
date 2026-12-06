import React from 'react';
import {AR, clamp, EN, K, SF} from './kit';

// Scene toolkit: every explainer is drawn on a 1000 x 720 artboard. Sketch line first, then the colour pops in (Keyframe-sketches
// reference), bold flat shapes on cream paper (Tabbbb / GiriBardo), one idea per insert (coffee explainer).
export type SceneP = {t: number; v: number; d: number; items?: {t: number; text: string}[]};
export type Scene = {name: string; C: React.FC<SceneP>};
export const easeIO = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const pr = (t: number, a: number, d = 0.6) => easeIO(clamp((t - a) / d));
export const pop = (t: number, a: number) => (t < a ? 0 : 1 - Math.exp(-(t - a) * 7) * Math.cos((t - a) * 13));
export const mix = (a: number, b: number, k: number) => a + (b - a) * k;
export const loop = (t: number, per: number) => ((t % per) + per) % per / per;
export const INK = K.ink, PAPER = K.cream;
export const COL = [K.mag, K.gold, K.cyan, K.violet, '#FF7A45', K.green];

export const Stage: React.FC<{children: React.ReactNode}> = ({children}) => (
  <svg width={1000} height={720} viewBox="0 0 1000 720" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>{children}</svg>
);

type SkP = {t: number; a: number; dur?: number; fill?: string; stroke?: string; sw?: number; op?: number} & React.SVGProps<any>;
const skProps = ({t, a, dur = 0.8, fill = 'none', stroke = INK, sw = 5, op = 1}: SkP) => {
  const p = pr(t, a, dur), fp = pr(t, a + dur * 0.65, 0.35);
  return {pathLength: 1, strokeDasharray: '1 1', strokeDashoffset: 1 - p, fill, fillOpacity: fill === 'none' ? 0 : fp * op, stroke, strokeWidth: sw,
    strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const, opacity: p > 0 ? 1 : 0};
};
const strip = (p: any) => { const {t, a, dur, fill, stroke, sw, op, ...rest} = p; return rest; };
export const SkP: React.FC<SkP & {d: string}> = (p) => <path {...strip(p)} {...skProps(p)} />;
export const SkR: React.FC<SkP & {x: number; y: number; width: number; height: number; rx?: number}> = (p) => <rect {...strip(p)} {...skProps(p)} />;
export const SkC: React.FC<SkP & {cx: number; cy: number; r: number}> = (p) => <circle {...strip(p)} {...skProps(p)} />;

// Arabic label (Cairo, RTL) / English label (Montserrat) / big gold Safaa word — pop in at time a
export const Ar: React.FC<{x: number; y: number; s?: number; c?: string; t: number; a: number; w?: number; anchor?: string; children: string}> = ({x, y, s = 34, c = INK, t, a, w = 900, anchor = 'middle', children}) => {
  const q = pop(t, a);
  return <text x={x} y={y} fontFamily={AR} fontWeight={w} fontSize={s} fill={c} textAnchor={anchor as any} direction="rtl"
    transform={`translate(${x} ${y}) scale(${Math.max(0, q)}) translate(${-x} ${-y})`} opacity={q > 0 ? 1 : 0}>{children}</text>;
};
export const En: React.FC<{x: number; y: number; s?: number; c?: string; t: number; a: number; w?: number; anchor?: string; children: string}> = ({x, y, s = 30, c = INK, t, a, w = 800, anchor = 'middle', children}) => {
  const q = pop(t, a);
  return <text x={x} y={y} fontFamily={EN} fontWeight={w} fontSize={s} fill={c} textAnchor={anchor as any}
    transform={`translate(${x} ${y}) scale(${Math.max(0, q)}) translate(${-x} ${-y})`} opacity={q > 0 ? 1 : 0}>{children}</text>;
};
export const Big: React.FC<{x: number; y: number; s?: number; c?: string; t: number; a: number; children: string}> = ({x, y, s = 64, c = K.mag, t, a, children}) => {
  const q = pop(t, a);
  return <text x={x} y={y} fontFamily={SF} fontSize={s} fill={c} textAnchor="middle" direction="rtl" stroke={INK} strokeWidth={2} paintOrder="stroke"
    transform={`translate(${x} ${y}) scale(${Math.max(0, q)}) translate(${-x} ${-y})`} opacity={q > 0 ? 1 : 0}>{children}</text>;
};
// keyframe icon: diamond (linear), hourglass (ease), square (hold)
export const Dia: React.FC<{x: number; y: number; s?: number; kind?: 'lin' | 'ease' | 'hold'; c?: string; on?: number}> = ({x, y, s = 22, kind = 'lin', c = K.gold, on = 1}) => {
  const sc = Math.max(0, on);
  const g = (el: React.ReactNode) => <g transform={`translate(${x} ${y}) scale(${sc})`}>{el}</g>;
  if (kind === 'hold') return g(<rect x={-s} y={-s} width={2 * s} height={2 * s} fill={c} stroke={INK} strokeWidth={3} />);
  if (kind === 'ease') return g(<path d={`M ${-s} ${-s} L ${s} ${-s} L 0 0 L ${s} ${s} L ${-s} ${s} L 0 0 Z`} fill={c} stroke={INK} strokeWidth={3} strokeLinejoin="round" />);
  return g(<rect x={-s * 0.75} y={-s * 0.75} width={s * 1.5} height={s * 1.5} transform="rotate(45)" fill={c} stroke={INK} strokeWidth={3} />);
};
export const Ball: React.FC<{x: number; y: number; r?: number; c?: string; o?: number}> = ({x, y, r = 30, c = K.mag, o = 1}) => (
  <g opacity={o}>
    <ellipse cx={x} cy={y + r * 1.05} rx={r} ry={r * 0.16} fill="#0002" />
    <circle cx={x} cy={y} r={r} fill={c} stroke={INK} strokeWidth={4} />
    <circle cx={x - r * 0.35} cy={y - r * 0.35} r={r * 0.28} fill="#fff" opacity={0.55} />
  </g>
);
export const Arrow: React.FC<{x1: number; y1: number; x2: number; y2: number; t: number; a: number; c?: string; bend?: number}> = ({x1, y1, x2, y2, t, a, c = INK, bend = 0}) => {
  const p = pr(t, a, 0.5);
  const mx = (x1 + x2) / 2 - (y2 - y1) * bend, my = (y1 + y2) / 2 + (x2 - x1) * bend;
  const ang = Math.atan2(y2 - my, x2 - mx);
  const h = 16;
  return (
    <g opacity={p > 0 ? 1 : 0}>
      <path d={`M ${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`} fill="none" stroke={c} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - p} />
      {p > 0.95 ? <path d={`M ${x2 - h * Math.cos(ang - 0.5)} ${y2 - h * Math.sin(ang - 0.5)} L ${x2} ${y2} L ${x2 - h * Math.cos(ang + 0.5)} ${y2 - h * Math.sin(ang + 0.5)}`}
        fill="none" stroke={c} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /> : null}
    </g>
  );
};
// paper card with a shadow (pops in)
export const Card: React.FC<{x: number; y: number; w: number; h: number; t: number; a: number; fill?: string; r?: number; rot?: number; children?: React.ReactNode}> = ({x, y, w, h, t, a, fill = '#fff', r = 18, rot = 0, children}) => {
  const q = pop(t, a);
  return (
    <g transform={`translate(${x + w / 2} ${y + h / 2}) rotate(${rot}) scale(${Math.max(0, q)}) translate(${-w / 2} ${-h / 2})`} opacity={q > 0 ? 1 : 0}>
      <rect x={6} y={10} width={w} height={h} rx={r} fill="#0000001E" />
      <rect x={0} y={0} width={w} height={h} rx={r} fill={fill} stroke={INK} strokeWidth={4} />
      {children}
    </g>
  );
};
export const Check: React.FC<{x: number; y: number; t: number; a: number; ok?: boolean; s?: number}> = ({x, y, t, a, ok = true, s = 30}) => {
  const q = pop(t, a);
  return (
    <g transform={`translate(${x} ${y}) scale(${Math.max(0, q)})`} opacity={q > 0 ? 1 : 0}>
      <circle r={s} fill={ok ? K.green : K.red} stroke={INK} strokeWidth={4} />
      <path d={ok ? `M ${-s * 0.45} 0 L ${-s * 0.1} ${s * 0.35} L ${s * 0.5} ${-s * 0.35}` : `M ${-s * 0.4} ${-s * 0.4} L ${s * 0.4} ${s * 0.4} M ${s * 0.4} ${-s * 0.4} L ${-s * 0.4} ${s * 0.4}`}
        fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" />
    </g>
  );
};
// a mouse cursor (Ae-like arrow)
export const Cursor: React.FC<{x: number; y: number; press?: boolean}> = ({x, y, press = false}) => (
  <g transform={`translate(${x} ${y}) scale(${press ? 0.9 : 1})`}>
    {press ? <circle r={26} fill="none" stroke={K.gold} strokeWidth={5} /> : null}
    <path d="M 0 0 L 0 38 L 10 29 L 17 44 L 24 41 L 17 26 L 30 26 Z" fill="#fff" stroke={INK} strokeWidth={3} strokeLinejoin="round" />
  </g>
);
// a slider (Ae property scrub): label + track + knob
export const Slider: React.FC<{x: number; y: number; w: number; k: number; label?: string; c?: string}> = ({x, y, w, k, label, c = K.mag}) => (
  <g>
    {label ? <text x={x} y={y - 18} fontFamily={EN} fontWeight={800} fontSize={24} fill={INK}>{label}</text> : null}
    <rect x={x} y={y - 6} width={w} height={12} rx={6} fill="#0000001A" stroke={INK} strokeWidth={3} />
    <rect x={x} y={y - 6} width={w * clamp(k)} height={12} rx={6} fill={c} />
    <circle cx={x + w * clamp(k)} cy={y} r={15} fill="#fff" stroke={INK} strokeWidth={4} />
  </g>
);
// a timeline row (layer bar) with optional keyframes
export const LayerBar: React.FC<{x: number; y: number; w: number; h?: number; c: string; name: string; t: number; a: number; keys?: number[]; kind?: 'lin' | 'ease' | 'hold'}> = ({x, y, w, h = 44, c, name, t, a, keys = [], kind = 'lin'}) => {
  const p = pr(t, a, 0.6);
  return (
    <g opacity={p > 0 ? 1 : 0}>
      <rect x={x} y={y} width={w * p} height={h} rx={10} fill={c} stroke={INK} strokeWidth={3} />
      <text x={x + 14} y={y + h * 0.68} fontFamily={EN} fontWeight={800} fontSize={h * 0.48} fill={INK} opacity={p}>{name}</text>
      {keys.map((k, i) => <Dia key={i} x={x + k} y={y + h / 2} s={h * 0.28} kind={kind} on={pop(t, a + 0.4 + i * 0.15)} />)}
    </g>
  );
};
export const between = (t: number, a: number, b: number) => t >= a && t < b;
