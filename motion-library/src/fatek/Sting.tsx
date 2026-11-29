// «فاتك إيه؟» weekly news show — the ~1 s name sting between two news items (made once, reused every episode).
// Over transparent: blades wipe in over item A, name builds (torn strip + echo outlines + neon ؟ + AI box) over a Higgsfield clip,
// blades wipe out to item B. Look = docs/40 «Look proposal v1» (Aly approved 2026-11-29).
import React from 'react';
import {AbsoluteFill, Easing, interpolate, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';

export const C = {ink: '#0B1026', blue: '#2B4BFF', lime: '#C8FF2E', mag: '#FF2E9A', paper: '#EFE6D2'};
export const fatekFontCss = `@font-face{font-family:'Safaa';src:url('${staticFile('fonts/TS-Safaa-Bold.otf')}') format('opentype');}
@font-face{font-family:'Montserrat';src:url('${staticFile('fonts/Montserrat.ttf')}') format('truetype');font-weight:100 900;}`;
const PAPER = staticFile('projects/fatek/paper.jpg');
const GRAIN = staticFile('projects/fatek/grain.png');

export const stingSchema = z.object({
  bg: z.boolean().default(false),      // true = ink background for previews; false = alpha for overlay
  week: z.string().default('WEEK 01 · 2026'),
  video: z.string().default(''),        // Higgsfield clip under the name (public path); '' = plain ink
  videoFrom: z.number().default(0),     // second in that clip where the sting starts
  rate: z.number().default(1),          // playback rate of the clip (speed a 4 s clip into ~1 s)
});

const rnd = (seed: number) => { let s = seed; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
export const tornPoly = (seed: number, j = 2.4, n = 46) => {
  const r = rnd(seed), p: string[] = [];
  for (let k = 0; k <= n; k++) p.push(`${(k / n * 100).toFixed(2)}% ${(r() * j * 2).toFixed(2)}%`);
  for (let k = n; k >= 0; k--) p.push(`${(k / n * 100).toFixed(2)}% ${(100 - r() * j * 2).toFixed(2)}%`);
  return `polygon(${p.join(',')})`;
};
const ease = Easing.bezier(0.2, 0.9, 0.2, 1);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// one wipe = a wide skewed blue panel crossing right -> left with a lime bar on its leading and trailing edge.
// pass(a, b): the panel's LEADING edge crosses the frame in [a, mid], the TRAILING edge in [mid, b]; covered at mid.
const W = 2600;   // panel width (> frame + skew)
const Wipe: React.FC<{f: number; a: number; b: number}> = ({f, a, b}) => {
  const p = interpolate(f, [a, b], [0, 1], {...cl, easing: Easing.inOut(Easing.cubic)});
  if (p <= 0 || p >= 1) return null;
  const lead = interpolate(p, [0, 1], [2300, -2300 - W + 2600]);   // leading edge x
  const x = lead;                                                    // panel spans [x, x+W]
  return <div style={{position: 'absolute', top: -300, left: x - 300, width: W, height: 1700, transform: 'skewX(-22deg)', background: C.blue}}>
    <div style={{position: 'absolute', left: 0, top: 0, width: 60, height: '100%', background: C.lime}} />
    <div style={{position: 'absolute', left: 120, top: 0, width: 14, height: '100%', background: C.lime, opacity: .7}} />
    <div style={{position: 'absolute', right: 0, top: 0, width: 40, height: '100%', background: C.lime}} />
  </div>;
};
const Blades: React.FC<{f: number}> = ({f}) => <><Wipe f={f} a={0} b={9} /><Wipe f={f} a={23} b={33} /></>;

export const FatekSting: React.FC<z.infer<typeof stingSchema>> = ({bg, week, video, videoFrom, rate}) => {
  const f = useCurrentFrame();
  // the ink card that holds the name, visible between the two wipes
  const card = f >= 4 && f <= 28;   // switched while the wipe panel covers the frame
  const strip = interpolate(f, [7, 12], [0, 1], {...cl, easing: Easing.out(Easing.back(2.2))});
  const word = interpolate(f, [9, 13], [0, 1], {...cl, easing: Easing.out(Easing.back(2.6))});
  const echo = interpolate(f, [10, 17], [3, 1], {...cl, easing: ease});
  const box = interpolate(f, [13, 17], [0, 1], {...cl, easing: ease});
  const q = interpolate(f, [15, 18, 21], [0, 1.6, 1], cl);
  const flash = f === 4 || f === 5 ? (f === 4 ? C.mag : '#fff') : null;
  const wordS: React.CSSProperties = {position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', fontFamily: 'Safaa',
    fontSize: 215, lineHeight: 1, direction: 'rtl', whiteSpace: 'nowrap'};
  const pulse = 0.5 + 0.5 * Math.sin(f * 0.9);
  return (
    <AbsoluteFill style={{background: bg ? '#333a55' : 'transparent', overflow: 'hidden'}}>
      <style>{fatekFontCss}</style>
      {card && <AbsoluteFill style={{background: C.ink}}>
        {video && <OffthreadVideo src={staticFile(video)} startFrom={Math.round(videoFrom * 30)} playbackRate={rate} muted
          style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover'}} />}
        {/* torn newspaper strip */}
        <div style={{position: 'absolute', left: 420, top: 350, width: 1080, height: 260, background: `url(${PAPER})`, clipPath: tornPoly(1000),
          transform: `rotate(${-2.5 - (1 - strip) * 8}deg) scale(${0.3 + strip * 0.7})`, opacity: strip > 0 ? 1 : 0}}>
          <div style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(11,16,38,.22) 1.4px, transparent 1.6px)', backgroundSize: '7px 7px', opacity: .55}} />
        </div>
        {/* echo outlines (R6) then the word */}
        {word > 0 && <>
          <div style={{...wordS, color: 'transparent', WebkitTextStroke: `3px ${C.mag}`, opacity: .6,
            transform: `translate(${-28 * echo}px, ${-24 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
          <div style={{...wordS, color: 'transparent', WebkitTextStroke: `4px ${C.lime}`, opacity: .9,
            transform: `translate(${-14 * echo}px, ${-12 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
          <div style={{...wordS, color: C.ink, transform: `scale(${0.6 + word * 0.4})`}}>
            فاتك إيه<span style={{color: C.lime, display: 'inline-block', transform: `scale(${q})`,
              textShadow: `0 0 ${20 + pulse * 30}px rgba(200,255,46,.9)`}}>؟</span></div>
        </>}
        {/* AI tracking box (snaps in from bigger) */}
        {box > 0 && <div style={{position: 'absolute', left: 330 - (1 - box) * 80, top: 300 - (1 - box) * 50, width: 1260 + (1 - box) * 160,
          height: 370 + (1 - box) * 100, border: `1.5px solid rgba(200,255,46,.85)`, opacity: box}}>
          <div style={{position: 'absolute', left: -4, top: -4, width: 22, height: 22, borderLeft: `4px solid ${C.lime}`, borderTop: `4px solid ${C.lime}`}} />
          <div style={{position: 'absolute', right: -4, bottom: -4, width: 22, height: 22, borderRight: `4px solid ${C.lime}`, borderBottom: `4px solid ${C.lime}`}} />
          <div style={{position: 'absolute', left: 0, top: -30, background: C.lime, color: C.ink, font: '600 15px Consolas, monospace', padding: '2px 7px'}}>NEWS_DETECTED 0.99</div>
          <div style={{position: 'absolute', right: 0, bottom: -30, background: C.paper, color: C.ink, font: '600 15px Consolas, monospace', padding: '2px 7px'}}>{week}</div>
        </div>}
        <AbsoluteFill style={{background: `url(${GRAIN})`, mixBlendMode: 'overlay', opacity: .9}} />
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.55))'}} />
      </AbsoluteFill>}
      <Blades f={f} />
      {flash && <AbsoluteFill style={{background: flash, opacity: .85, mixBlendMode: f === 5 ? 'difference' : 'normal'}} />}
    </AbsoluteFill>
  );
};
