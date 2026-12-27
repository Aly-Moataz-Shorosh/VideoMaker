import React from 'react';
import {K, Ar, Img, Ink, Svg, ap, full, jit, lin, loop, mix, mv, pop, rnd, staticFile, torn, useS} from './kit';
// Layers that live INSIDE his room, transparent.
/** the one correction shape of the whole series: a proof-reader's slip. t0 = 246.0 s (marker 6) */
export const Fix: React.FC = () => {
  const t = useS(), k = pop(t, 0.05, 0.5), o = 1 - mv(t, 6.25, 6.7), X = 1560;
  return (<div style={full}><div style={{position: 'absolute', left: X - 290, top: 470, width: 580, height: 470, transform: `translateX(${(1 - k) * 640 + (1 - o) * 640}px) rotate(${mix(7, -1.6, k)}deg)`, filter: 'drop-shadow(0 20px 18px rgba(0,0,0,.5))'}}>
    <div style={{...full, background: K.paper, clipPath: torn(12, 1.4)}}><div style={{...full, backgroundImage: 'repeating-linear-gradient(0deg, transparent 0 57px, rgba(57,88,96,.22) 57px 60px)'}} /></div>
    <Ar x={540} y={28} s={44} a="r" w={300} c={K.red} f="Safaa" r={0}>تصحيح</Ar>
    <svg width={64} height={64} viewBox="0 0 64 64" style={{position: 'absolute', left: 40, top: 30, transform: `rotate(${jit(t, 1, 3, 6)}deg)`}}><path d="M6 58L12 40L44 8L56 20L24 52Z" fill={K.red} /><path d="M6 58L12 40L24 52Z" fill="#E8C79A" /><path d="M6 58L9 49L15 55Z" fill={K.ink} /></svg>
    <Ar x={290} y={96} s={62} w={540} c="#7C8F94" f="Cairo" wt={800}>أرقام عشرية</Ar>
    <Ar x={290} y={208} s={41} w={540} c={K.ink} f="Safaa" o={ap(t, 1.35, 0.4)}>أرقام النظام العشري</Ar>
    <svg width={580} height={470} style={{...full, overflow: 'visible'}}><Ink d="M128 142Q220 122 300 140T462 126" k={ap(t, 0.85, 0.35)} w={11} /><Ink d={loop(290, 236, 262, 52, 3)} k={ap(t, 1.75, 0.6)} w={7} />
      {Array.from({length: 10}, (_, i) => { const q = pop(t, 2.3 + i * 0.09, 0.3); return <g key={i} transform={`translate(${60 + i * 51} 330) scale(${q})`}><rect x={-22} y={-28} width={44} height={56} rx={6} fill={K.ink} /><text textAnchor="middle" y={13} fontFamily="Mont" fontWeight={900} fontSize={36} fill={K.paper}>{i}</text></g>; })}
      <g opacity={ap(t, 3.7, 0.3)}><text x={196} y={424} textAnchor="middle" fontFamily="Mont" fontWeight={900} fontSize={50} fill={K.ink}>0.5</text><Ink d="M140 432L252 386" k={ap(t, 4.0, 0.25)} w={9} /></g></svg>
    <Ar x={545} y={376} s={40} a="r" w={260} f="Cairo" wt={800} o={ap(t, 3.6, 0.3)}>مش الكسور، زي</Ar>
  </div></div>);
};
/** a split-flap digit on his wall */
const Flap: React.FC<{x: number; y: number; ev: [number, string][]; t: number; w?: number; h?: number}> = ({x, y, ev, t, w = 176, h = 214}) => {
  let i = 0; while (i + 1 < ev.length && t >= ev[i + 1][0]) i++; const cur = ev[i][1], prev = i ? ev[i - 1][1] : cur, p = i ? lin(t, ev[i][0], ev[i][0] + 0.2) : 1;
  const half = (s: string, top: boolean, extra: React.CSSProperties = {}) => <div style={{position: 'absolute', left: 0, top: top ? 0 : h / 2, width: w, height: h / 2, overflow: 'hidden', background: top ? 'linear-gradient(#1D2A2F,#121B1F)' : 'linear-gradient(#0D1417,#18242A)', borderRadius: top ? '16px 16px 3px 3px' : '3px 3px 16px 16px', ...extra}}><div style={{position: 'absolute', left: 0, top: top ? 0 : -h / 2, width: w, height: h, lineHeight: `${h}px`, textAlign: 'center', fontFamily: s === '؟' ? 'Safaa' : 'Mont', fontWeight: 900, fontSize: 170, color: K.paper}}>{s}</div></div>;
  return <div style={{position: 'absolute', left: x - w / 2, top: y, width: w, height: h, filter: 'drop-shadow(16px 20px 14px rgba(20,8,0,.5))', perspective: 900}}>{half(cur, true)}{half(p < 1 ? prev : cur, false)}
    {p < 0.5 && half(prev, true, {transformOrigin: '50% 100%', transform: `rotateX(${-180 * p}deg)`})}{p >= 0.5 && p < 1 && half(cur, false, {transformOrigin: '50% 0%', transform: `rotateX(${180 * (1 - p)}deg)`})}
    <div style={{position: 'absolute', left: 0, right: 0, top: h / 2 - 2, height: 4, background: '#000'}} />{[8, w - 16].map((l) => <div key={l} style={{position: 'absolute', left: l, top: h / 2 - 15, width: 8, height: 30, borderRadius: 3, background: '#D9A441'}} />)}</div>;
};
/** stones + digits on a shelf on his own wall; columns never move. t0 = 378.2 s (markers 9-11) */
export const Stones: React.FC = () => {
  const t = useS(), S = [0.6, 1.18, 1.64, 2.3, 2.86, 3.13, 3.4, 3.64, 3.92], inn = ap(t, 0, 0.55), out = 1 - mv(t, 22.95, 23.35), U = 452, D = 214, Y = 676, w = 74, go = 7.0;
  const pos: [number, number][] = [[-84, 0], [-28, 2], [28, 0], [84, 2], [-56, -46], [0, -48], [56, -46], [-28, -92], [28, -92]];
  const st = (i: number, x: number, y: number, W: number, src: string, o = 1, sc = 1) => <React.Fragment key={i}><div style={{position: 'absolute', left: x - W * 0.55 * sc, top: y - W * 0.1, width: W * 1.1 * sc, height: W * 0.2, borderRadius: '50%', background: 'rgba(15,5,0,.55)', filter: 'blur(7px)', opacity: o * (i < 4 || i === 99 ? 1 : 0)}} /><Img src={staticFile(`b3d/${src}.png`)} style={{position: 'absolute', left: x - W / 2, top: y - W * 0.72, width: W, opacity: o, transform: `scale(${sc}) rotate(${(rnd(i, 3) - 0.5) * 50}deg)`, filter: 'drop-shadow(5px 6px 5px rgba(15,5,0,.4))'}} /></React.Fragment>;
  const big = pop(t, go + 0.42, 0.45);
  return (<div style={{...full, opacity: inn * out}}><div style={{...full, transform: `translateX(${-90 * (1 - inn)}px)`}}>
    <div style={{position: 'absolute', left: 54, top: Y + 26, width: 580, height: 70, background: 'rgba(15,5,0,.45)', filter: 'blur(20px)', borderRadius: 30, transform: 'translate(16px, 16px)'}} />
    <Img src={staticFile('b3d/shelf.png')} style={{position: 'absolute', left: 64, top: Y - 20, width: 540, height: 100}} />
    {t < go + 0.55 && S.map((a, i) => { if (t < a - 0.18) return null; const q = lin(t, a - 0.18, a + 0.06), b = Math.max(0, Math.sin(lin(t, a + 0.06, a + 0.3) * Math.PI)) * 12, fly = mv(t, go + i * 0.015, go + 0.42 + i * 0.015), x = mix(U + pos[i][0], D, fly), y = mix(Y + pos[i][1] - (1 - q * q) * 300 - b, Y - 40 - Math.sin(fly * Math.PI) * 130, fly); return st(i, x, y, w, 'small' + (i * 2) % 5, lin(q, 0, 0.3), 1 - 0.5 * lin(fly, 0.8, 1)); })}
    {big > 0 && st(99, D, Y + 2, 176, 'big', 1, big)}
    {t > 18 && <svg width={700} height={1080} style={full}><Ink d={loop(U, Y - 44, 104, 40, 2)} k={ap(t, 18.1, 0.6)} w={7} c={'#D98A35'} o={1 - lin(t, 21.4, 21.8)} /></svg>}
    <Flap x={U} y={282} t={t} ev={[[-1, '0'], ...S.map((a, i) => [a, String(i + 1)] as [number, string]), [go + 0.3, '؟'], [22.0, '0']]} /><Flap x={D} y={282} t={t} ev={[[-1, ''], [13.9, '1']]} />
    {([[U, 'آحاد'], [D, 'عشرات']] as [number, string][]).map(([x, s], i) => <div key={s} dir="rtl" style={{position: 'absolute', left: x - 90, top: Y + 84, width: 180, textAlign: 'center', opacity: i ? ap(t, go + 0.7, 0.4) : 1}}><span style={{background: i ? K.red : K.paper, color: i ? K.paper : K.ink, fontFamily: 'Cairo', fontWeight: 900, fontSize: 36, padding: '2px 22px 6px', borderRadius: 8, boxShadow: '0 8px 14px rgba(0,0,0,.4)'}}>{s}</span></div>)}
  </div></div>);
};
