// «فاتك إيه؟» — reusable show pieces on Higgsfield clips (Aly 2026-11-29: Higgsfield intro + transition, logo on top,
// no radial lines). Logo = torn newspaper strip + ink word + lime/magenta echo outlines + neon ؟ + AI tracking box.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss, tornPoly} from './Sting';
import {SubscribePress} from '../templates/SubscribePress';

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
  const q = interpolate(t, [.25, .5, .7], [0, 1.35, 1], cl);   // the ؟ is born WITH the word (never an empty outline first)
  const eo = interpolate(t, [.5, .8], [0, 1], cl);              // echo outlines only after the solid word is there
  const wordS: React.CSSProperties = {position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', fontFamily: 'Safaa',
    fontSize: 215, lineHeight: 1, direction: 'rtl', whiteSpace: 'nowrap'};
  const sy = 1 - collapse * 0.985;
  return (
    <AbsoluteFill style={{transform: `scale(${scale}) scaleY(${sy})`, opacity: 1 - interpolate(collapse, [.8, 1], [0, 1], cl)}}>
      <style>{fatekFontCss}</style>
      <div style={{position: 'absolute', left: 420, top: 322, width: 1148, height: 306, background: `url(${PAPER})`, clipPath: tornPoly(1000),
        transform: `rotate(${-2.5 - (1 - strip) * 8}deg) scale(${0.3 + strip * 0.7})`, opacity: strip > 0 ? 1 : 0, boxShadow: '0 20px 50px rgba(0,0,0,.5)'}}>
        <div style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(11,16,38,.22) 1.4px, transparent 1.6px)', backgroundSize: '7px 7px', opacity: .55}} />
      </div>
      {word > 0 && <>
        <div style={{...wordS, color: 'transparent', WebkitTextStroke: `3px ${C.mag}`, opacity: .6 * eo, transform: `translate(${-28 * echo}px, ${-24 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
        <div style={{...wordS, color: 'transparent', WebkitTextStroke: `4px ${C.lime}`, opacity: .9 * eo, transform: `translate(${-14 * echo}px, ${-12 * echo}px) scale(${0.6 + word * 0.4})`}}>فاتك إيه؟</div>
        <div style={{...wordS, color: C.ink, transform: `scale(${0.6 + word * 0.4})`}}>فاتك إيه<span style={{color: C.lime, display: 'inline-block',
          transform: `scale(${q})`, textShadow: `0 0 ${25 + 20 * Math.sin(f * .9)}px rgba(200,255,46,.95)`}}>؟</span></div>
      </>}
      {box > 0 && <div style={{position: 'absolute', left: 330 - (1 - box) * 80, top: 290 - (1 - box) * 50, width: 1282 + (1 - box) * 160,
        height: 372 + (1 - box) * 100, border: '1.5px solid rgba(200,255,46,.85)', opacity: box}}>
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
  const t = interpolate(f, [3, 11], [0, 1], cl);           // build fast so the whole name reads for ~0.45 s
  const collapse = interpolate(f, [25, 30], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <OffthreadVideo src={staticFile('projects/fatek/trans_ramp.mp4')} muted style={{width: '100%', height: '100%'}} />
      {f >= 5 && <Logo t={t} collapse={collapse} week={week} scale={.92} />}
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

// ---- intro as ONE continuous flight (Aly 2026-11-29: «عايز الفيديو يكون كله مربوط ببعضه محسش اكن في قطعة») ----
// Segments overlap with a zoom-through (outgoing grows + fades, incoming comes from inside), every segment keeps pushing in,
// and the keyed characters fly past the camera ACROSS the joins so no join reads as a cut.
const seg = z.object({src: z.string(), from: z.number(), start: z.number(), end: z.number()});
const flyer = z.object({src: z.string(), start: z.number(), dur: z.number(), from: z.number().default(0),
  x0: z.number(), y0: z.number(), s0: z.number(), x1: z.number(), y1: z.number(), s1: z.number(), flip: z.boolean().default(false),
  r0: z.number().default(0), r1: z.number().default(0), wob: z.number().default(0), grade: z.boolean().default(false)});
export const flowSchema = z.object({
  week: z.string().default('WEEK 01 · 2026'), sound: z.boolean().default(true),
  music: z.string().default('projects/fatek/theme_v4a.mp3'), musicFrom: z.number().default(20.76),
  logoAt: z.number().default(216), T: z.number().default(10),
  push: z.number().default(0.1),   // slow zoom over each seg; 0 = the clip untouched (sharp, original camera motion)
  segs: z.array(seg).default([]), flyers: z.array(flyer).default([]),
  shouts: z.array(z.object({at: z.number(), vol: z.number().default(1)})).default([]),   // reverb vocal call (from theme B)
});
export const FatekIntroFlow: React.FC<z.infer<typeof flowSchema>> = ({week, sound, music, musicFrom, logoAt, T, push: pushAmt, segs, flyers, shouts}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [logoAt + 4, logoAt + 22], [0, 1], cl);
  const born = interpolate(f, [logoAt, logoAt + 8], [1, 0], {...cl, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{background: C.ink, overflow: 'hidden'}}>
      {segs.map((s, i) => {
        const a = s.start - (i ? T / 2 : 0), b = s.end + (i < segs.length - 1 ? T / 2 : 0);
        if (f < a || f > b) return null;
        const inP = i ? interpolate(f, [a, a + T], [0, 1], {...cl, easing: Easing.out(Easing.cubic)}) : 1;
        const outP = i < segs.length - 1 ? interpolate(f, [b - T, b], [0, 1], {...cl, easing: Easing.in(Easing.cubic)}) : 0;
        const push = interpolate(f, [a, b], [1, 1 + pushAmt], cl);
        const sc = push * (0.6 + 0.4 * inP) * (1 + 0.9 * outP);
        const op = Math.min(inP, 1 - outP);
        return <Sequence key={i} from={Math.round(a)} durationInFrames={Math.round(b - a) + 1} layout="none">
          <AbsoluteFill style={{transform: `scale(${sc})`, opacity: op, filter: outP > 0 || inP < 1 ? `blur(${outP * 6 + (1 - inP) * 4}px)` : 'none'}}>
            <OffthreadVideo src={staticFile(s.src)} startFrom={Math.round(s.from * 30)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </AbsoluteFill>
        </Sequence>;
      })}
      {flyers.map((c, i) => {
        if (f < c.start || f > c.start + c.dur) return null;
        const p = interpolate(f, [c.start, c.start + c.dur], [0, 1], {...cl, easing: Easing.bezier(.35, .1, .75, .9)});
        const x = c.x0 + (c.x1 - c.x0) * p, y = c.y0 + (c.y1 - c.y0) * p, s = c.s0 * Math.pow(c.s1 / c.s0, p);
        const op = interpolate(f, [c.start, c.start + 5, c.start + c.dur - 3, c.start + c.dur], [0, 1, 1, 0], cl);
        return <Sequence key={'f' + i} from={c.start} durationInFrames={c.dur + 1} layout="none">
          <div style={{position: 'absolute', left: x + Math.sin(f * 0.35) * c.wob, top: y + Math.cos(f * 0.27) * c.wob * 0.7, width: 1280, height: 720,
            transform: `translate(-50%,-50%) rotate(${c.r0 + (c.r1 - c.r0) * p + Math.sin(f * 0.4) * c.wob * 0.15}deg) scale(${s}) scaleX(${c.flip ? -1 : 1})`,
            opacity: op, filter: c.grade
              ? `brightness(.78) contrast(1.12) saturate(.8) sepia(.15) hue-rotate(185deg) saturate(1.1) drop-shadow(-3px 0 3px rgba(200,255,46,.75)) drop-shadow(4px 0 4px rgba(43,120,255,.8)) blur(${0.6 + (p > .8 ? (p - .8) * 8 : 0)}px)`
              : `drop-shadow(0 0 10px rgba(200,255,46,.55)) drop-shadow(0 0 2px rgba(43,75,255,.9)) brightness(.95) contrast(1.08) blur(${p > .8 ? (p - .8) * 10 : 0}px)`}}>
            <OffthreadVideo src={staticFile(c.src)} startFrom={Math.round(c.from * 30)} muted transparent style={{width: '100%', height: '100%'}} />
          </div>
        </Sequence>;
      })}
      {f >= logoAt && <Logo t={t} collapse={born} week={week} sub />}
      <Finish />
      {sound && <Audio src={staticFile(music)} startFrom={Math.round(musicFrom * 30)} />}
      {sound && shouts.map((h, i) => <Sequence key={'s' + i} from={h.at} layout="none"><Audio src={staticFile('projects/fatek/shout.wav')} volume={h.vol} /></Sequence>)}
    </AbsoluteFill>
  );
};

// ---- handles ticker (shown SOMETIMES in studio shots, Aly 2026-11-29): strip wipes in at the bottom, handles drift past, wipes out ----
export const tickerSchema = z.object({bg: z.boolean().default(false), ad: z.boolean().default(false)});   // ad = «مساحة إعلانية» strip
const IgIcon: React.FC<{s: number}> = ({s}) => (
  <svg width={s} height={s} viewBox="0 0 48 48">
    <defs><radialGradient id="igg" cx="30%" cy="107%" r="150%"><stop offset="0" stopColor="#fdf497" /><stop offset=".05" stopColor="#fdf497" />
      <stop offset=".45" stopColor="#fd5949" /><stop offset=".6" stopColor="#d6249f" /><stop offset=".9" stopColor="#285AEB" /></radialGradient></defs>
    <rect x="2" y="2" width="44" height="44" rx="12" fill="url(#igg)" />
    <rect x="11" y="11" width="26" height="26" rx="8" fill="none" stroke="#fff" strokeWidth="3.2" />
    <circle cx="24" cy="24" r="6.2" fill="none" stroke="#fff" strokeWidth="3.2" /><circle cx="32.4" cy="15.6" r="2" fill="#fff" />
  </svg>);
const AdLine: React.FC<{f: number}> = ({f}) => {
  const pop = interpolate(f, [8, 16], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
  return <div style={{flex: 1, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 28, transform: `scale(${pop})`, opacity: pop}}>
    <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 28, color: C.lime, letterSpacing: 4}}>AD SPACE</span>
    <span style={{width: 4, height: 40, background: C.lime}} />
    <span style={{fontFamily: 'Safaa', fontSize: 46, color: '#fff', direction: 'rtl', lineHeight: 1}}>مساحة إعلانية</span>
  </div>;
};
export const FatekTicker: React.FC<z.infer<typeof tickerSchema>> = ({bg, ad}) => {
  const f = useCurrentFrame();
  const D = 210;                                                   // 7 s
  const inP = interpolate(f, [0, 12], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const outP = interpolate(f, [D - 12, D], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  const W = 1920, H = 74, Y = 960;
  const x0 = (1 - inP) * 102, x1 = 102 - outP * 104;           // enters from the right, leaves to the left (same direction)
  const clip = `polygon(${x0 + 1.5}% 0, ${x1 + 1.5}% 0, ${x1}% 100%, ${x0}% 100%)`;
  const items: [React.ReactNode, string][] = [
    [<Img src={staticFile('projects/fatek/handles/youtube.png')} style={{width: 40, height: 40, objectFit: 'contain'}} />, '@AlyShorosh'],
    [<Img src={staticFile('projects/fatek/handles/tiktok.png')} style={{width: 40, height: 40, objectFit: 'contain'}} />, '@alyshorosh'],
    [<IgIcon s={40} />, '@alyshorosh'],
    [<Img src={staticFile('projects/fatek/handles/facebook.png')} style={{width: 38, height: 38, objectFit: 'contain', borderRadius: 8}} />, 'aly.shorosh'],
  ];
  const drift = interpolate(f, [0, D], [30, -30]);                 // slow pass, readable the whole time
  return (
    <AbsoluteFill style={{background: bg ? '#333a55' : 'transparent'}}>
      <style>{fatekFontCss}</style>
      <div style={{position: 'absolute', left: 0, top: Y, width: W, height: H, clipPath: clip}}>
        <div style={{position: 'absolute', inset: 0, background: C.blue, boxShadow: '0 10px 30px rgba(0,0,0,.45)'}} />
        <div style={{position: 'absolute', left: 0, top: 0, width: W, height: 5, background: C.lime}} />
        {/* «تابعنا» block: fills the strip's whole height to its right end (Aly: no paper look), skewed like the strip */}
        <div style={{position: 'absolute', right: 0, top: 0, width: 470, height: H, background: C.lime, clipPath: 'polygon(5% 0, 100% 0, 100% 100%, 0 100%)',
          display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 14, direction: 'rtl', paddingLeft: 20, paddingRight: 110, boxSizing: 'border-box'}}>
          {ad ? <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 34, color: C.ink, border: `4px solid ${C.ink}`, padding: '2px 12px'}}>AD</span>
            : <Img src={staticFile('projects/fatek/handles/face.png')} style={{width: 62, height: 62}} />}
          <span style={{fontFamily: 'Safaa', fontSize: 44, color: C.ink, lineHeight: 1}}>{ad ? 'إعلان' : 'تابعنا'}</span>
        </div>
        <div style={{position: 'absolute', left: 140 + drift, right: 520 - drift, top: 0, height: H, display: 'flex', alignItems: 'center',
          justifyContent: 'space-between', direction: 'ltr'}}>
          {ad ? <AdLine f={f} /> : items.map(([ic, t], i) => {
            const pop = interpolate(f, [8 + i * 5, 16 + i * 5], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
            return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 12, transform: `scale(${pop})`, opacity: pop}}>
              {ic}<span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 30, color: '#fff', letterSpacing: .5}}>{t}</span>
            </div>;
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ---- episode OUTRO (9 s): calm vortex bg, small logo, «المصادر كلها في الوصف» -> «نتقابل الجمعة الجاية», subscribe press, handles ticker ----
export const outroSchema = z.object({week: z.string().default('WEEK 01 · 2026'), sound: z.boolean().default(true),
  music: z.string().default('projects/fatek/theme_v4a.mp3'), musicFrom: z.number().default(21.04)});
const PaperLine: React.FC<{f: number; a: number; b: number; text: string; seed: number}> = ({f, a, b, text, seed}) => {
  const inP = interpolate(f, [a, a + 9], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
  const outP = interpolate(f, [b - 7, b], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  if (f < a || f > b) return null;
  return <div style={{position: 'absolute', left: 0, right: 0, top: 430, display: 'flex', justifyContent: 'center',
    transform: `translateX(${outP * -1400}px) rotate(${-2 + (1 - inP) * -6}deg) scale(${0.4 + 0.6 * inP})`, opacity: inP}}>
    <div style={{background: `url(${PAPER})`, clipPath: tornPoly(seed, 2.2, 40), padding: '22px 60px 30px', boxShadow: '0 20px 50px rgba(0,0,0,.5)'}}>
      <span style={{fontFamily: 'Safaa', fontSize: 96, color: C.ink, direction: 'rtl', whiteSpace: 'nowrap', lineHeight: 1}}>{text}</span>
    </div>
  </div>;
};
export const FatekOutro: React.FC<z.infer<typeof outroSchema>> = ({week, sound, music, musicFrom}) => {
  const f = useCurrentFrame();
  const logoT = interpolate(f, [0, 16], [0, 1], cl);
  const arrow = interpolate(f, [14, 22], [0, 1], cl) * (f < 132 ? 1 : 0);
  return (
    <AbsoluteFill style={{background: C.ink, overflow: 'hidden'}}>
      <style>{fatekFontCss}</style>
      <OffthreadVideo src={staticFile('projects/fatek/hq_v1.mp4')} muted playbackRate={0.5}
        style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(10px) brightness(.42) saturate(.9)', transform: 'scale(1.08)'}} />
      <AbsoluteFill style={{transform: 'translateY(-330px) scale(.42)'}}><Logo t={logoT} week={week} /></AbsoluteFill>
      <PaperLine f={f} a={6} b={134} text="المصادر كلها في الوصف" seed={311} />
      {arrow > 0 && <div style={{position: 'absolute', left: 0, right: 0, top: 610, textAlign: 'center', opacity: arrow,
        transform: `translateY(${Math.sin(f * 0.35) * 10}px)`}}>
        <svg width="70" height="70" viewBox="0 0 70 70"><path d="M35 8 V54 M14 34 L35 58 L56 34" stroke={C.lime} strokeWidth="9" fill="none"
          strokeLinecap="round" strokeLinejoin="round" style={{filter: 'drop-shadow(0 0 10px rgba(200,255,46,.8))'}} /></svg></div>}
      <PaperLine f={f} a={134} b={300} text="نتقابل السبت الجاي" seed={512} />
      {f > 146 && <div style={{position: 'absolute', left: 0, right: 0, top: 588, textAlign: 'center', opacity: interpolate(f, [146, 156], [0, 1], cl),
        transform: `translateY(${interpolate(f, [146, 156], [14, 0], cl)}px)`}}>
        <span style={{fontFamily: 'Safaa', fontSize: 52, color: C.lime, direction: 'rtl', textShadow: '0 0 18px rgba(200,255,46,.45)'}}>إن شاء الله</span></div>}
      <Sequence from={150} durationInFrames={120} layout="none">
        <SubscribePress pressAt={18} bellAt={30} signature={false} platform="youtube" x={0.5} y={0.66} previewBg="" />
      </Sequence>
      <Sequence from={60} durationInFrames={210} layout="none"><FatekTicker bg={false} ad={false} /></Sequence>
      <Finish />
      {sound && <Audio src={staticFile(music)} startFrom={Math.round(musicFrom * 30)} />}
    </AbsoluteFill>
  );
};


// ---- studio plate + content on its big screen (glass x 370-1549, y 67-532 @1920). screen 'ad' = «مساحة إعلانية» ----
export const studioSchema = z.object({screen: z.enum(['', 'ad']).default('ad')});
export const FatekStudio: React.FC<z.infer<typeof studioSchema>> = ({screen}) => {
  const f = useCurrentFrame();
  const glow = 0.85 + 0.15 * Math.sin(f * 0.12);
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <style>{fatekFontCss}</style>
      <Img src={staticFile('projects/fatek/studio_v3_final.png')} style={{width: '100%', height: '100%'}} />
      {screen === 'ad' && <div style={{position: 'absolute', left: 370, top: 67, width: 1179, height: 465, overflow: 'hidden'}}>
        <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 30%, rgba(43,75,255,.28), transparent 70%)'}} />
        <div style={{position: 'absolute', inset: 0, backgroundImage: 'repeating-linear-gradient(0deg, rgba(255,255,255,.035) 0 1px, transparent 1px 4px)'}} />
        <div style={{position: 'absolute', left: 0, right: 0, top: 46, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, opacity: glow}}>
          <div style={{border: `3px solid ${C.lime}`, padding: '14px 46px 22px', position: 'relative', boxShadow: '0 0 30px rgba(200,255,46,.25)'}}>
            <span style={{fontFamily: 'Safaa', fontSize: 92, color: '#fff', direction: 'rtl', lineHeight: 1, textShadow: '0 0 24px rgba(120,160,255,.55)'}}>مساحة إعلانية</span>
            <div style={{position: 'absolute', left: -3, top: -30, background: C.lime, color: C.ink, font: '700 18px Consolas, monospace', padding: '2px 8px'}}>AD_SLOT</div>
          </div>
          <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 22, letterSpacing: 8, color: C.lime}}>YOUR BRAND HERE</span>
        </div>
      </div>}
    </AbsoluteFill>
  );
};
