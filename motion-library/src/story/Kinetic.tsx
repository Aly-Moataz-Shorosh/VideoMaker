import React from 'react';
import {C, ap, lin, useT} from './kit';

// On-screen speech, the way of the Kreel reels: 2-3 short staggered lines, white bold + light italic, one serif word that glows teal / amber.
// g = "word@sec:style word@sec / next line"  style: b bold (default) · l light italic · a teal accent · A amber accent ; _ = space inside a token
type Tok = {w: string; t: number; s: string};
const parse = (g: string): Tok[][] => { let last = 0; return g.split('/').map((l) => l.trim().split(/\s+/).map((k) => {
  const m = k.match(/^(.+)@([\d.]+)(?::(\w))?$/); if (!m) { const n = k.match(/^(.+?)(?::(\w))?$/)!; return {w: n[1].replace(/_/g, ' '), t: last + 0.2, s: n[2] || 'b'}; }
  last = Number(m[2]); return {w: m[1].replace(/_/g, ' '), t: last, s: m[3] || 'b'}; })); };
const css: Record<string, React.CSSProperties> = {
  b: {fontFamily: 'Cairo', fontWeight: 800, fontSize: 84, color: '#fff'},
  l: {fontFamily: 'Cairo', fontWeight: 400, fontSize: 75, color: '#fff', transform: 'skewX(8deg)'},
  a: {fontFamily: 'ArefRuqaa', fontWeight: 700, fontSize: 136, color: C.teal, textShadow: '0 0 26px rgba(31,209,168,.75), 0 0 70px rgba(31,209,168,.45), 0 4px 10px rgba(0,0,0,.35)'},
  A: {fontFamily: 'ArefRuqaa', fontWeight: 700, fontSize: 136, color: C.amber, textShadow: '0 0 26px rgba(255,178,62,.75), 0 0 70px rgba(255,140,40,.5), 0 4px 10px rgba(0,0,0,.35)'},
  N: {fontFamily: 'Montserrat', fontWeight: 900, fontSize: 104, color: C.teal, direction: 'ltr', textShadow: '0 0 26px rgba(31,209,168,.7), 0 4px 12px rgba(5,4,54,.6)'},
  L: {fontFamily: 'Montserrat', fontWeight: 900, fontStyle: 'italic', fontSize: 84, color: C.teal, direction: 'ltr', textShadow: '0 0 26px rgba(31,209,168,.7), 0 4px 12px rgba(5,4,54,.6)'},
};
export const Kin: React.FC<{g: string; out: number; x?: number; y?: number; s?: number; stag?: number; after?: number}> = ({g, out, x = 540, y = 1330, s = 1, stag = 46, after = 0}) => {
  const t = useT(); const L = React.useMemo(() => parse(g), [g]); const first = L[0][0].t;
  if (t < first - 0.06 || t < after || t >= out) return null;  // after: a camera caption waits until the drawn scene over it has gone
  const bye = 1 - lin(t, out - 0.12, out);
  return (
    <div dir="rtl" style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${s})`, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: bye, filter: bye < 1 ? `blur(${(1 - bye) * 8}px)` : undefined}}>
      {L.map((ln, i) => {
        const acc = ln.some((k) => k.s === 'a' || k.s === 'A');
        return (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: 20, whiteSpace: 'nowrap', lineHeight: 1.16, marginTop: i ? (acc ? -14 : -6) : 0, marginLeft: L.length > 1 ? (i % 2 ? -stag : stag) * 2 : 0, position: 'relative', zIndex: acc ? 2 : 1}}>
            {ln.map((k, j) => {
              const p = ap(t, k.t - 0.06, 0.34); const st = css[k.s];
              return (<span key={j} style={{display: 'inline-block', opacity: p, filter: p < 0.98 ? `blur(${((1 - p) * 16).toFixed(1)}px)` : undefined, transform: `translateY(${((1 - p) * 26).toFixed(1)}px) scale(${(0.9 + 0.1 * p).toFixed(3)})`}}>
                <span style={{display: 'inline-block', textShadow: '0 4px 22px rgba(5,4,54,.75), 0 2px 6px rgba(5,4,54,.6)', ...st}}>{k.w}</span></span>);
            })}
          </div>);
      })}
    </div>);
};
/** sung line: whole line dim, every word rises a little and turns gold on its own time */
/** sigh = a breath, not a word: each one appears softly and fades away (Aly 2026-12-18: «هُـه… هُـه… هُـه») */
export const Lyric: React.FC<{g: string; out: number; y?: number; sigh?: boolean}> = ({g, out, y = 330, sigh}) => {
  const t = useT(); const L = React.useMemo(() => parse(g), [g]); const a = L[0][0].t - 0.12;
  if (t < a || t >= out) return null;
  const o = Math.min(ap(t, a, 0.2), 1 - lin(t, out - 0.16, out));
  return (<div dir="rtl" style={{position: 'absolute', left: 60, width: 960, top: y, transform: 'translateY(-50%)', textAlign: 'center', opacity: o, fontFamily: 'ArefRuqaa', fontWeight: 700, fontSize: 112, lineHeight: 1.25}}>
    {L[0].map((k, j) => { const p = ap(t, k.t, 0.25);
      if (sigh) { const f = p * (1 - 0.75 * lin(t, k.t + 0.25, k.t + 0.85));
        return <span key={j} style={{display: 'inline-block', margin: '0 18px', fontSize: 92, opacity: f, transform: `translateY(${(-18 * lin(t, k.t, k.t + 0.9)).toFixed(1)}px)`, color: C.amber, textShadow: '0 0 24px rgba(255,160,50,.5), 0 4px 14px rgba(5,4,54,.8)'}}>{k.w}</span>; }
      return (<span key={j} style={{display: 'inline-block', margin: '0 14px', transform: `translateY(${(-10 * p).toFixed(1)}px)`, color: p > 0.4 ? C.amber : 'rgba(255,240,210,.5)',
        textShadow: p > 0.4 ? '0 0 30px rgba(255,160,50,.7), 0 4px 14px rgba(5,4,54,.8)' : '0 4px 14px rgba(5,4,54,.8)'}}>{k.w}</span>); })}
  </div>);
};
