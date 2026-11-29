// «فاتك إيه؟» — reusable show pieces on Higgsfield clips (Aly 2026-11-29: Higgsfield intro + transition, logo on top,
// no radial lines). Logo = torn newspaper strip + ink word + lime/magenta echo outlines + neon ؟ + AI tracking box.
import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss, tornPoly} from './Sting';

const PAPER = staticFile('projects/fatek/paper.jpg');
const GRAIN = staticFile('projects/fatek/grain.png');
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// t = 0..1 build, collapse = 0..1 squash into a lime line (used when leaving)
export const Logo: React.FC<{t: number; collapse?: number; week?: string; scale?: number; sub?: boolean}> = ({t, collapse = 0, week = '', scale = 1, sub = false}) => {
  const f = useCurrentFrame();
  const strip = interpolate(t, [0, .45], [0, 1], {...cl, easing: Easing.out(Easing.back(2.2))});
  const word = interpolate(t, [.25, .6], [0, 1], {...cl, easing: Easing.out(Easing.back(2.6))});
  const echo = interpolate(t, [.3, 1], [3, 1], {...cl, easing: Easing.bezier(.2, .9, .2, 1)});
  const box = interpolate(t, [.55, .85], [0, 1], cl);
  const q = interpolate(t, [.7, .85, 1], [0, 1.6, 1], cl);
  const wordS: React.CSSProperties = {position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', fontFamily: 'Safaa',
    fontSize: 215, lineHeight: 1, direction: 'rtl', whiteSpace: 'nowrap'};
  const sy = 1 - collapse * 0.985;
  return (
    <AbsoluteFill style={{transform: `scale(${scale}) scaleY(${sy})`, opacity: 1 - interpolate(collapse, [.8, 1], [0, 1], cl)}}>
      <style>{fatekFontCss}</style>
      <div style={{position: 'absolute', left: 420, top: 350, width: 1080, height: 260, background: `url(${PAPER})`, clipPath: tornPoly(1000),
        transform: `rotate(${-2.5 - (1 - strip) * 8}deg) scale(${0.3 + strip * 0.7})`, opacity: strip > 0 ? 1 : 0, boxShadow: '0 20px 50px rgba(0,0,0,.5)'}}>
        <div style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(11,16,38,.22) 1.4px, transparent 1.6px)', backgroundSize: '7px 7px', opacity: .55}} />
      </div>
      {word > 0 && <>
        <div style={{...wordS, color: 'transparent', WebkitTextStroke: `3px ${C.mag}`, opacity: .6, transform: `translate(${-28 * echo}px, ${-24 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
        <div style={{...wordS, color: 'transparent', WebkitTextStroke: `4px ${C.lime}`, opacity: .9, transform: `translate(${-14 * echo}px, ${-12 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
        <div style={{...wordS, color: C.ink, transform: `scale(${0.6 + word * 0.4})`}}>فاتك إيه<span style={{color: C.lime, display: 'inline-block',
          transform: `scale(${q})`, textShadow: `0 0 ${25 + 20 * Math.sin(f * .9)}px rgba(200,255,46,.95)`}}>؟</span></div>
      </>}
      {box > 0 && <div style={{position: 'absolute', left: 330 - (1 - box) * 80, top: 300 - (1 - box) * 50, width: 1260 + (1 - box) * 160,
        height: 370 + (1 - box) * 100, border: '1.5px solid rgba(200,255,46,.85)', opacity: box}}>
        <div style={{position: 'absolute', left: -4, top: -4, width: 22, height: 22, borderLeft: `4px solid ${C.lime}`, borderTop: `4px solid ${C.lime}`}} />
        <div style={{position: 'absolute', right: -4, bottom: -4, width: 22, height: 22, borderRight: `4px solid ${C.lime}`, borderBottom: `4px solid ${C.lime}`}} />
        <div style={{position: 'absolute', left: 0, top: -30, background: C.lime, color: C.ink, font: '600 15px Consolas, monospace', padding: '2px 7px'}}>NEWS_DETECTED 0.99</div>
        {week && <div style={{position: 'absolute', right: 0, bottom: -30, background: C.paper, color: C.ink, font: '600 15px Consolas, monospace', padding: '2px 7px'}}>{week}</div>}
      </div>}
      {sub && <div style={{position: 'absolute', left: 0, right: 0, top: 735, textAlign: 'center', opacity: interpolate(t, [.8, 1], [0, 1], cl)}}>
        <span style={{background: C.blue, color: '#fff', font: '800 46px Cairo', padding: '6px 26px', direction: 'rtl', display: 'inline-block'}}>النشرة الأسبوعية · مع علي شُرُش</span>
      </div>}
    </AbsoluteFill>
  );
};

const Finish: React.FC = () => <>
  <AbsoluteFill style={{background: `url(${GRAIN})`, mixBlendMode: 'overlay', opacity: .8}} />
  <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.5))'}} />
</>;

// ---- sting between items: 34 frames (Higgsfield paper storm, ramped 4x) ----
export const hfStingSchema = z.object({week: z.string().default('WEEK 01 · 2026'), music: z.string().default('projects/fatek/theme_v1.mp3'),
  musicFrom: z.number().default(20), sound: z.boolean().default(true)});
export const FatekHfSting: React.FC<z.infer<typeof hfStingSchema>> = ({week, music, musicFrom, sound}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [5, 15], [0, 1], cl);
  const collapse = interpolate(f, [24, 29], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <OffthreadVideo src={staticFile('projects/fatek/trans_ramp.mp4')} muted style={{width: '100%', height: '100%'}} />
      {f >= 5 && <Logo t={t} collapse={collapse} week={week} scale={.92} />}
      {(f === 4 || f === 5) && <AbsoluteFill style={{background: f === 4 ? C.mag : '#fff', opacity: .7, mixBlendMode: 'screen'}} />}
      <Finish />
      {sound && <Audio src={staticFile(music)} startFrom={Math.round(musicFrom * 30)}
        volume={(fr) => interpolate(fr, [0, 26, 34], [1, 1, 0], cl)} />}
    </AbsoluteFill>
  );
};

// ---- intro: Higgsfield tunnel (6 s), logo is born from the lime flare at 5.1 s, holds ----
export const hfIntroSchema = z.object({week: z.string().default('WEEK 01 · 2026'), sound: z.boolean().default(true),
  video: z.string().default('projects/fatek/intro_hf.mp4'), music: z.string().default('projects/fatek/theme_v1.mp3'),
  flare: z.number().default(5.0),
  musicFrom: z.number().default(0)});   // start the music later so its big hit lands on the logo    // second of the lime flare in the clip = where the logo is born
export const FatekHfIntro: React.FC<z.infer<typeof hfIntroSchema>> = ({week, sound, video, music, flare, musicFrom}) => {
  const f = useCurrentFrame();
  const F = Math.round(flare * 30);
  const t = interpolate(f, [F + 4, F + 22], [0, 1], cl);
  const born = interpolate(f, [F, F + 8], [1, 0], {...cl, easing: Easing.out(Easing.cubic)});   // opens from the flare line
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <Sequence durationInFrames={300}><OffthreadVideo src={staticFile(video)} muted style={{width: '100%', height: '100%'}} /></Sequence>
      {f >= F && <Logo t={t} collapse={born} week={week} sub />}
      <Finish />
      {sound && <Audio src={staticFile(music)} startFrom={Math.round(musicFrom * 30)} volume={(fr) => interpolate(fr, [0, 274, 280], [1, 1, 0], cl)} />}
    </AbsoluteFill>
  );
};
