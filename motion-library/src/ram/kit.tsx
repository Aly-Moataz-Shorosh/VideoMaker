import React from 'react';
import {staticFile, useCurrentFrame, interpolate, Easing, delayRender, continueRender, Img} from 'remotion';
/** One palette for the whole series, measured on the pictures he sent (petrol 395860, orange, deep black; F96B01 was 3x stronger than any colour in his shot: beside him use EMBER, full screens use yel) and on his room (red desk, gold frame). No cream / beige: it looked like Claude's own colours (Aly 2026-12-27). */
export const K = {ink: '#0A1316', paper: '#EEF3F3', red: '#C4141C', deepred: '#5E0C10', yel: '#DD5510', gold: '#E0AC4A', beige: '#9DB6BB', black: '#070B0D', blue: '#0E3059', petrol: '#395860', deep: '#132A31'};
/** petrol wall with light in the middle = depth */
/** amber with light from above, for big shapes beside his picture */
export const EMBER = 'linear-gradient(180deg, #E09A4A, #CC7D2B 55%, #9C5817)';
export const WALL = 'radial-gradient(1500px 950px at 50% 42%, #54808B, #395860 48%, #152B32 100%)';
const FONTS: [string, string][] = [['Safaa', 'TS-Safaa-Bold.otf'], ['Cairo', 'Cairo.ttf'], ['Ruqaa', 'ArefRuqaa.ttf'], ['Amiri', 'Amiri.ttf'], ['Mont', 'Montserrat.ttf']];
if (typeof document !== 'undefined') for (const [n, f] of FONTS) { const h = delayRender('font ' + n); new FontFace(n, `url(${staticFile('fonts/' + f)})`, n === 'Cairo' || n === 'Mont' ? {weight: '200 1000'} : {}).load().then((q) => { (document as any).fonts.add(q); continueRender(h); }).catch(() => continueRender(h)); }
export const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const out3 = Easing.bezier(0.16, 1, 0.3, 1), io = Easing.bezier(0.65, 0, 0.35, 1);
export const ap = (t: number, a: number, d = 0.5) => interpolate(t, [a, a + d], [0, 1], {...cl, easing: out3});
export const mv = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], {...cl, easing: io});
export const lin = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], cl);
export const pop = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], {...cl, easing: Easing.out(Easing.back(1.7))});
export const rnd = (i: number, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
export const jit = (t: number, i: number, a = 1, r = 12) => (rnd(Math.floor(t * r), i) - 0.5) * 2 * a;
export const mix = (a: number, b: number, k: number) => a + (b - a) * k;
export const useS = () => useCurrentFrame() / 30;
export const pic = (n: string) => staticFile('pics/' + n);
const full: React.CSSProperties = {position: 'absolute', inset: 0};
/** boiling film grain + paper fibre */
export const Grain: React.FC<{o?: number; paper?: number}> = ({o = 0.4, paper = 0}) => { const k = Math.floor(useCurrentFrame() / 30 * 12) % 4;
  return <>{paper > 0 && <Img src={staticFile('tex/paper.png')} style={{...full, width: 1920, height: 3413, mixBlendMode: 'soft-light', opacity: paper}} />}
    <Img src={staticFile(`tex/grain${k}.png`)} style={{...full, width: 1920, height: 3413, mixBlendMode: 'overlay', opacity: o}} /></>; };
/** stippled spray (dense side dir) clipped to a path */
let uid = 0;
export const Spray: React.FC<{d?: string; c: string; x: number; y: number; w: number; h?: number; dir?: 'b' | 't' | 'l' | 'r'; kind?: 'lin' | 'rad'; o?: number}> = ({d, c, x, y, w, h = w, dir = 'b', kind = 'lin', o = 1}) => {
  const id = React.useMemo(() => `rs${uid++}`, []); const side = dir === 'l' || dir === 'r', iw = side ? h : w, ih = side ? w : h, cx = x + w / 2, cy = y + h / 2, rot = {b: 0, t: 180, l: 90, r: -90}[dir];
  return <g>{d && <clipPath id={id}><path d={d} /></clipPath>}<g clipPath={d ? `url(#${id})` : undefined} opacity={o}><image href={staticFile(`tex/${kind}_${c}_${Math.max(w, h) > 760 ? 1024 : 512}.png`)} x={cx - iw / 2} y={cy - ih / 2} width={iw} height={ih} preserveAspectRatio="none" transform={rot ? `rotate(${rot} ${cx} ${cy})` : undefined} /></g></g>; };
export const Svg: React.FC<{children: React.ReactNode; style?: React.CSSProperties; vb?: string}> = ({children, style, vb = '0 0 1920 1080'}) => <svg width={1920} height={1080} viewBox={vb} style={{...full, overflow: 'visible', ...style}}>{children}</svg>;
/** Arabic text, right to left, never reordered */
export const Ar: React.FC<{wrap?: boolean; x: number; y: number; s: number; c?: string; f?: string; w?: number; a?: 'r' | 'c'; o?: number; wt?: number; lh?: number; r?: number; children: React.ReactNode; style?: React.CSSProperties}> = ({x, y, s, c = K.ink, f = 'Safaa', w = 900, a = 'c', o = 1, wt = 700, lh = 1.25, r = 0, children, style}) =>
  <div dir="rtl" style={{position: 'absolute', left: a === 'c' ? x - w / 2 : x - w, top: y, width: w, display: 'flex', justifyContent: a === 'c' ? 'center' : 'flex-start', whiteSpace: 'nowrap', fontFamily: f, fontWeight: wt, fontSize: s, lineHeight: lh, color: c, opacity: o, transform: r ? `rotate(${r}deg)` : undefined, ...style}}><span>{children}</span></div>;
/** rough hand-drawn stroke that draws itself, a new wobble 8 times a second */
export const Ink: React.FC<{d: string; k: number; c?: string; w?: number; o?: number}> = ({d, k, c = K.red, w = 9, o = 1}) => k <= 0 ? null : <path d={d} pathLength={1} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${k} 2`} opacity={o} />;
export const loop = (cx: number, cy: number, rx: number, ry: number, seed = 1, turns = 1.12, a0 = -2.2) => { let d = ''; const n = 44; for (let i = 0; i <= n; i++) { const a = a0 + (i / n) * turns * Math.PI * 2, q = 1 + 0.05 * Math.sin(a * 2.3 + seed) + (i / n) * 0.05; d += `${i ? 'L' : 'M'}${(cx + Math.cos(a) * rx * q).toFixed(1)} ${(cy + Math.sin(a) * ry * q).toFixed(1)} `; } return d; };
/** torn paper outline for clip-path, percent based */
export const torn = (seed: number, amp = 1.2, n = 34) => { const p: string[] = []; const e = (i: number, k: number) => rnd(i, seed + k) * amp; for (let i = 0; i <= n; i++) p.push(`${(100 * i / n).toFixed(2)}% ${e(i, 1).toFixed(2)}%`); for (let i = 0; i <= n; i++) p.push(`${(100 - e(i, 2)).toFixed(2)}% ${(100 * i / n).toFixed(2)}%`);
  for (let i = n; i >= 0; i--) p.push(`${(100 * i / n).toFixed(2)}% ${(100 - e(i, 3)).toFixed(2)}%`); for (let i = n; i >= 0; i--) p.push(`${e(i, 4).toFixed(2)}% ${(100 * i / n).toFixed(2)}%`); return `polygon(${p.join(',')})`; };
/** a picture on torn paper: white fibre edge + shadow, optional halftone black and white */
export const Torn: React.FC<{src?: string; x: number; y: number; w: number; h: number; r?: number; seed?: number; bw?: boolean; tint?: string; fit?: string; pos?: string; edge?: number; o?: number; children?: React.ReactNode; bg?: string}> = ({src, x, y, w, h, r = 0, seed = 1, bw, tint, fit = 'cover', pos = '50% 50%', edge = 12, o = 1, children, bg = '#F6F9F9'}) =>
  <div style={{position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, transform: `rotate(${r}deg)`, opacity: o, filter: 'drop-shadow(0 14px 16px rgba(0,0,0,.38))'}}>
    <div style={{...full, background: bg, clipPath: torn(seed, 1.6)}} />
    <div style={{position: 'absolute', inset: edge, clipPath: torn(seed + 9, 1.3), overflow: 'hidden', background: tint}}>{src && <Img src={src} style={{width: '100%', height: '100%', objectFit: fit as any, objectPosition: pos, filter: bw ? 'grayscale(1) contrast(1.35)' : undefined, mixBlendMode: tint ? 'multiply' : undefined}} />}{children}</div></div>;
/** small cross marks + thin grid of the archive looks */
export const Grid: React.FC<{c?: string; o?: number; dx?: number}> = ({c = '#D5E6E9', o = 0.35, dx = 0}) => <Svg><g opacity={o} stroke={c}>{[240, 720, 1200, 1680].map((x) => <path key={x} d={`M${x + dx} 0V1080`} strokeWidth={1.5} opacity={0.5} />)}{[216, 540, 864].map((y) => <path key={y} d={`M0 ${y}H1920`} strokeWidth={1.5} opacity={0.5} />)}
  {[240, 720, 1200, 1680].flatMap((x) => [216, 540, 864].map((y) => <path key={x + '_' + y} d={`M${x + dx - 13} ${y}h26M${x + dx} ${y - 13}v26`} strokeWidth={4} />))}</g></Svg>;
/** the small, quiet Ramadan line (intro + outro only) */
export const Ram: React.FC<{x: number; y: number; c?: string; o?: number; s?: number}> = ({x, y, c = K.ink, o = 0.75, s = 30}) => <div dir="rtl" style={{position: 'absolute', left: x - 200, top: y, width: 400, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 12, opacity: o, color: c, fontFamily: 'Cairo', fontWeight: 700, fontSize: s}}>
  <svg width={s} height={s} viewBox="0 0 24 24"><path d="M15.5 2.2A10 10 0 1 0 21.8 15.6 8.2 8.2 0 1 1 15.5 2.2Z" fill={c} /></svg><span>رمضان 2027</span></div>;
export {full, Img, staticFile};
/** a term is always written in both languages (Aly, S3): Arabic big, English under it, never mixed in one line */
export const Term: React.FC<{x: number; y: number; ar: string; en: string; t: number; a: number; s?: number; c?: string; e?: string; al?: 'c' | 'r'; w?: number}> = ({x, y, ar, en, t, a, s = 96, c = K.paper, e = '#E8935A', al = 'c', w = 900}) => { const k = ap(t, a, 0.5), q = ap(t, a + 0.22, 0.45); return <>
  <Ar x={x} y={y + 30 * (1 - k)} s={s} c={c} a={al} w={w} o={k}>{ar}</Ar><div dir="ltr" style={{position: 'absolute', left: al === 'c' ? x - w / 2 : x - w, top: y + s * 1.22, width: w, textAlign: al === 'c' ? 'center' : 'right', fontFamily: 'Mont', fontWeight: 800, fontSize: s * 0.44, lineHeight: 1.25, letterSpacing: 0.5, color: e, opacity: q}}>{en}</div></>; };
/** a strip of paper / ink with Arabic text; Latin runs stay in order */
export const Strip: React.FC<{x: number; y: number; s?: number; bg?: string; c?: string; o?: number; r?: number; f?: string; seed?: number; wt?: number; w?: number; children: React.ReactNode; style?: React.CSSProperties; tornE?: boolean}> = ({x, y, s = 40, bg = K.ink, c = K.paper, o = 1, r = 0, f = 'Cairo', seed = 3, wt = 800, w = 700, children, style, tornE = true}) => o <= 0 ? null :
  <div style={{position: 'absolute', left: x - w / 2, top: y, width: w, display: 'flex', justifyContent: 'center', opacity: o, transform: `rotate(${r}deg)`, filter: 'drop-shadow(0 9px 10px rgba(10,5,0,.42))', ...style}}><div dir="rtl" style={{background: bg, color: c, fontFamily: f, fontWeight: wt, fontSize: s, lineHeight: 1.5, padding: `${s * 0.12}px ${s * 0.62}px ${s * 0.2}px`, textAlign: 'center', clipPath: tornE ? torn(seed, 2.2) : undefined, borderRadius: tornE ? 0 : 8}}>{children}</div></div>;
/** where a fact comes from: white, readable (rule 5) */
export const Src: React.FC<{x: number; y: number; o?: number; s?: number; w?: number; a?: 'r' | 'c'; children: React.ReactNode; bg?: boolean}> = ({x, y, o = 1, s = 30, w = 700, a = 'c', children, bg = true}) => <Ar x={x} y={y} s={s} f="Cairo" wt={700} a={a} w={w} c="#FFFFFF" o={o} lh={1.4}><span style={bg ? {background: 'rgba(8,16,19,.82)', padding: '5px 18px 8px', borderRadius: 6} : undefined}>{children}</span></Ar>;
export const En: React.FC<{children: React.ReactNode; f?: string}> = ({children, f = 'Mont'}) => <bdi dir="ltr" style={{fontFamily: f, unicodeBidi: 'isolate', fontWeight: 800}}>{children}</bdi>;

