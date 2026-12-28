import React from 'react';
import {K, Ar, Ink, ap, full, jit, loop, mix, mv, pop, torn, useS} from './kit';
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
