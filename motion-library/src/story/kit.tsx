import React from 'react';
import {staticFile, useCurrentFrame, useVideoConfig, Easing, interpolate} from 'remotion';

// 'story' look (2026-12-17, style ref: Benoit Drigny / Brume): flat shapes, stippled spray shading, back light,
// midnight blue + peach + cream, drawings move on twos (12 fps) while the camera footage stays 30 fps.
export const C = {deep: '#050436', navy: '#0B0A52', royal: '#1B36C4', blue: '#2F6BE8', sky: '#7CCBFF', cream: '#FFF0D2', peach: '#FF9C8A', pink: '#F9BBD0',
  coral: '#EE5B4A', violet: '#7A63D6', teal: '#1FD1A8', amber: '#FFB23E', skinA: '#F7A58C', skinY: '#FFC4A6'};
export type Col = 'navy' | 'royal' | 'blue' | 'sky' | 'cream' | 'peach' | 'pink' | 'coral' | 'violet' | 'teal' | 'amber';
export const TEX = 'projects/mylife/tex/';
export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const soft = Easing.bezier(0.22, 0.9, 0.3, 1);
export const ap = (t: number, a: number, d = 0.5) => interpolate(t, [a, a + d], [0, 1], {...clamp, easing: soft});
export const lin = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], clamp);
export const back = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.8))});
export const rnd = (i: number, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
export const step12 = (t: number) => Math.floor(t * 12 + 1e-4) / 12;
// tiny hand-drawn wobble: a new offset every 1/12 s
export const jit = (t: number, i: number, a = 1) => (rnd(Math.floor(t * 12), i) - 0.5) * 2 * a;

const pick = (s: number) => (s <= 360 ? 256 : s <= 760 ? 512 : 1024);
let uid = 0;
/** Stippled shade clipped to a path, over the box x,y,w,h. dir = the dense side; kind rad = dense in the middle. */
export const Spray: React.FC<{d?: string; c: Col; x: number; y: number; w: number; h?: number; dir?: 'b' | 't' | 'l' | 'r'; kind?: 'lin' | 'rad'; o?: number}> =
  ({d, c, x, y, w, h = w, dir = 'b', kind = 'lin', o = 1}) => {
    const id = React.useMemo(() => `sp${uid++}`, []);
    const side = dir === 'l' || dir === 'r';
    const iw = side ? h : w, ih = side ? w : h, cx = x + w / 2, cy = y + h / 2;
    const rot = {b: 0, t: 180, l: 90, r: -90}[dir];
    return (
      <g>
        {d && <clipPath id={id}><path d={d} /></clipPath>}
        <g clipPath={d ? `url(#${id})` : undefined} opacity={o}>
          <image href={staticFile(`${TEX}${kind}_${c}_${pick(Math.max(w, h))}.png`)} x={cx - iw / 2} y={cy - ih / 2} width={iw} height={ih} preserveAspectRatio="none"
            transform={rot ? `rotate(${rot} ${cx} ${cy})` : undefined} />
        </g>
      </g>);
  };

/** paper + film grain over every drawn scene */
export const Grain: React.FC<{o?: number}> = ({o = 1}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const k = Math.floor((f / fps) * 12) % 4;
  const st: React.CSSProperties = {position: 'absolute', inset: 0, width: 1080, height: 1920};
  return (<>
    <img src={staticFile(TEX + 'paper.png')} style={{...st, mixBlendMode: 'soft-light', opacity: 0.55 * o}} />
    <img src={staticFile(`${TEX}grain${k}.png`)} style={{...st, mixBlendMode: 'overlay', opacity: 0.42 * o}} />
  </>);
};
// scene time: Main puts the SOURCE second (his edit) here, so a retimed montage never moves a drawing off its word
export const TimeCtx = React.createContext<number | null>(null);
export const useT = () => { const f = useCurrentFrame(); const {fps} = useVideoConfig(); const c = React.useContext(TimeCtx); return c ?? f / fps; };
export const img = (n: string) => staticFile('projects/mylife/' + n);
/** closed water / hill shape: wave line at y, filled down to `h` */
export const wave = (y: number, a: number, len: number, ph: number, h = 1920, x0 = -60, x1 = 1140) => {
  let d = `M${x0} ${h} L${x0} ${(y + a * Math.sin(x0 / len + ph)).toFixed(1)}`;
  for (let x = x0 + 30; x <= x1; x += 30) d += ` L${x} ${(y + a * Math.sin(x / len + ph) + a * 0.4 * Math.sin(x / len * 2.3 + ph * 1.7)).toFixed(1)}`;
  return d + ` L${x1} ${h}Z`; };
export const blinkAt = (t: number, k = 0) => (t + k) % 3.2 < 0.13;
/** speech bubble, one outline, centred on 0,0. side = where the tail points */
export const bubble = (w: number, h: number, side: 'l' | 'r' = 'l') => {
  const r = h * 0.42, x = w / 2, y = h / 2, k = side === 'l' ? 1 : -1;
  const p = `M${-x + r} ${-y} L${x - r} ${-y} Q${x} ${-y} ${x} ${-y + r} L${x} ${y - r} Q${x} ${y} ${x - r} ${y} L${-x + r + 26} ${y} L${-x + 4} ${y + 24} L${-x + r - 2} ${y - 2} Q${-x} ${y - 4} ${-x} ${y - r} L${-x} ${-y + r} Q${-x} ${-y} ${-x + r} ${-y}Z`;
  return {d: p, k}; };
export const Bub: React.FC<{x: number; y: number; w: number; h: number; c: string; sh?: Col; side?: 'l' | 'r'; rot?: number; s?: number; lines?: number; lc?: string; o?: number; children?: React.ReactNode}> =
  ({x, y, w, h, c, sh = 'royal', side = 'l', rot = 0, s = 1, lines = 0, lc = C.deep, o = 1, children}) => {
    const b = bubble(w, h, side);
    return (<g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${s.toFixed(3)})`} opacity={o}>
      <g transform={`scale(${b.k} 1)`}><path d={b.d} fill={c} /><Spray d={b.d} c={sh} x={-w / 2} y={-h * 0.35} w={w} h={h * 0.95} o={0.75} /></g>
      {Array.from({length: lines}, (_, i) => <rect key={i} x={-w / 2 + 24} y={-h / 2 + (h * (i + 1)) / (lines + 1) - 5} width={(w - 48) * (i === lines - 1 ? 0.55 : 0.94)} height={10} rx={5} fill={lc} opacity={0.5} />)}
      {children}</g>); };
