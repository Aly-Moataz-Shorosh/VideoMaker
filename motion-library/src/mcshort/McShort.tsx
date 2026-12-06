import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {activePill, Artboard, Band, Clip, EndCard, Footer, Iris, K, L, lin, McBg, McCaptions, mcFontCss, MiniTimeline, Pills, Rewind, ShotView, SplitInfo, Strip, tc, WindowFrame} from './kit';
import {SCENES} from './scenes';

// Motion-course shorts, style 32 'keyframe-studio' (Aly 2026-12-05). Props: tools/recipes/motioncourse/shorts/make_mc.py
export const mcShortSchema = z.object({
  id: z.string().default('11'), ep: z.number().default(5), typ: z.string().default('A'),
  title: z.string().default('Keyframe'), hook: z.string().default(''), hookD: z.number().default(0), hookShow: z.number().default(0),
  voice: z.array(z.object({file: z.string(), at: z.number(), d: z.number(), vol: z.number().optional()})).default([]),   // vol 0 = picture only (C13)
  shots: z.array(z.object({file: z.string(), at: z.number(), d: z.number(), src: z.number(), keys: z.array(z.object({t: z.number(), sx: z.number(), sy: z.number(), sw: z.number()})),
    push: z.number().optional(), fit: z.boolean().optional(), cur: z.array(z.array(z.number())).optional(),
    clicks: z.array(z.object({t: z.number(), x: z.number(), y: z.number()})).optional(),
    boxes: z.array(z.object({t: z.number(), d: z.number(), x: z.number(), y: z.number(), w: z.number(), h: z.number()})).optional(),
    rings: z.array(z.array(z.number())).optional()})).default([]),
  scenes: z.array(z.object({t: z.number(), d: z.number(), phase: z.number(), scene: z.string().optional(),
    items: z.array(z.object({t: z.number(), text: z.string(), sub: z.string().optional()})).optional()})).default([]),   // items = a numbered list (B26, 53)
  words: z.array(z.object({w: z.string(), start: z.number(), end: z.number()})).default([]),
  pills: z.array(z.object({t: z.number(), text: z.string()})).default([]),
  sfx: z.array(z.object({t: z.number(), file: z.string(), vol: z.number().default(0.2)})).default([]),
  end: z.object({at: z.number(), d: z.number(), thumb: z.string(), qr: z.string(), url: z.string()}).nullable().default(null),
  duration: z.number().default(10),
  handles: z.string().default('projects/mcshorts/handles'),
  hookLook: z.enum(['plain', 'bw', 'duo', 'vhs', 'flash']).default('plain'),   // plain = v1 (Aly liked 28/32), no filter
});
type Props = z.infer<typeof mcShortSchema>;

export const McShort: React.FC<Props> = (p) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  // which explainer scene is open. Review 1 (Aly 2026-12-06): the course screen NEVER disappears -> SPLIT: timeline + pill fade (0.12 s),
  // the window grows and the screen shrinks to a 16:9 frame top-left (0.12-0.55 s), then the artboard opens under it (diamond iris).
  const sc = p.scenes.find((s) => t >= s.t && t < s.t + s.d);
  const env = (i0: number, i1: number, o0: number, o1: number) => !sc ? 0
    : Math.min(sc.t === 0 ? 1 : lin(t, sc.t + i0, sc.t + i1), 1 - lin(t, sc.t + sc.d - o1, sc.t + sc.d - o0));
  const hideRows = env(0, 0.12, 0, 0.12);             // timeline + pill row gone before the window grows
  const m = env(0.12, 0.55, 0.12, 0.55);              // split layout
  const iris = env(0.4, 0.85, 0.45, 0.85);            // artboard
  const key = (s: {scene?: string}) => s.scene ?? p.id;
  const S = SCENES[sc ? key(sc) : p.id] ?? SCENES['11'];
  const shot = p.shots.find((s) => t >= s.at && t < s.at + s.d + 0.5) ?? p.shots[p.shots.length - 1];
  const inEnd = !!p.end && t >= p.end.at;
  const tcNow = shot ? tc(shot.src + (t - shot.at)) : '';
  const epTag = p.ep > 25 ? 'END' : String(p.ep).padStart(2, '0');
  const label = inEnd ? `▶  FULL EPISODE ${p.ep > 25 ? '' : p.ep}` : m > 0.5 ? `Ae  ·  EP ${epTag}   |   Artboard · ${S.name}` : shot ? `Ae  ·  EP ${epTag}  ·  ${tcNow}` : 'Ae';
  const marks = p.pills.map((q) => q.t);
  // hook = a sentence from later: the WHOLE screen black & white, then ◀◀ and the colour comes back with the start
  const H = p.hookD;
  // review 1b («الابيض و اسود مش اللذ حاجة»): the hook look switches back at the middle of the ◀◀ (dark streaks cover the cut)
  const grey = H > 0 ? 1 - lin(t, H - 0.35, H + 0.1) : 0;
  const inHook = H > 0 && t < H + 0.02;            // the tape look stays through the ◀◀, colour snaps back with the start
  const look = p.hookLook;
  const lerp = (a: number, b: number) => a + (b - a) * m;
  const cH = lerp(L.cH, L.cH2);
  const bx = lerp(0, L.miniX), by = lerp(0, L.miniY), bw = lerp(L.winW, L.miniW), bh = lerp(L.cH, L.miniH);
  const pi = activePill(p.pills, t, p.end ? p.end.at : p.duration);
  return (
    <AbsoluteFill style={{background: K.bg}}>
      <style>{mcFontCss(staticFile)}</style>
      {inHook && look !== 'plain' ? <HookDefs f={f} burst={glitchBurst(f, fps, H)} /> : null}
      <AbsoluteFill style={{filter: look === 'plain' ? undefined : look === 'bw' ? (grey > 0.001 ? `grayscale(${grey})` : undefined) : inHook ? HOOK_FILTER[look] : undefined}}>
      <McBg />
      <Band ep={p.ep} title={p.title} hook={p.hook} hookD={Math.max(p.hookD, p.hookShow)} />
      <WindowFrame label={label} cH={cH} glow={m > 0.5 ? K.gold : inEnd ? K.mag : K.neon}>
        {/* the course recording: one Sequence per piece (muted; the voice plays below), full box or the small 16:9 frame */}
        <div style={{position: 'absolute', left: bx, top: by, width: bw, height: bh, overflow: 'hidden', borderRadius: 16 * m,
          boxShadow: m > 0 ? `0 0 0 ${3 * m}px ${K.neon}, 0 0 ${24 * m}px ${K.neon}99` : undefined}}>
          {p.shots.map((s, i) => (
            <Sequence key={i} from={Math.round(s.at * fps)} durationInFrames={Math.round((s.d + (p.shots[i + 1] ? p.shots[i + 1].at - s.at - s.d : 0.4)) * fps) + 1} layout="none">
              <ShotView s={s} bw={bw} bh={bh} />
            </Sequence>))}
        </div>
        <SplitInfo o={lin(m, 0.6, 1)} hook={!!sc && sc.t === 0 && H > 0} ep={p.ep} tcText={tcNow.slice(0, 8)} name={S.name} pill={pi >= 0 ? p.pills[pi].text : null} />
        {sc && iris > 0.001 ? (
          <div style={{position: 'absolute', left: (L.winW - L.winW * L.artS) / 2, top: L.artY, width: L.winW, height: L.cH, transform: `scale(${L.artS})`,
            transformOrigin: '0 0', borderRadius: 20, overflow: 'hidden'}}>
            <Iris p={iris}>
              <Artboard name={S.name}>
                <S.C t={(t - sc.t) + (sc.phase === 9 ? 3.4 : 0)} v={sc.phase === 2 ? 1 : 0} d={sc.d} items={sc.items} />
              </Artboard>
            </Iris>
          </div>) : null}
        {H > 0 ? <Rewind p={lin(t, H - 0.45, H + 0.05)} /> : null}
        {p.end ? <Clip at={p.end.at} d={p.end.d + 1}><EndCard thumb={p.end.thumb} qr={p.end.qr} ep={p.ep} /></Clip> : null}
      </WindowFrame>
      <MiniTimeline dur={p.duration} marks={marks} o={1 - hideRows} />
      <Pills pills={p.pills} until={p.end ? p.end.at : p.duration} o={1 - hideRows} />
      <McCaptions words={p.words} hide={(x) => x >= (p.end ? p.end.at : p.duration)} />
      <Strip ep={p.ep} />
      <Footer dir={p.handles} />
      </AbsoluteFill>
      {inHook && look !== 'bw' && look !== 'plain' ? <HookOverlay look={look} t={t} /> : null}
      {p.voice.map((v, i) => <Sequence key={'v' + i} from={Math.round(v.at * fps)} durationInFrames={Math.round(v.d * fps) + 2} layout="none"><Audio src={staticFile(v.file)} volume={v.vol ?? 1} /></Sequence>)}
      {p.sfx.map((s, i) => <Sequence key={'s' + i} from={Math.max(0, Math.round(s.t * fps))} layout="none"><Audio src={staticFile(s.file)} volume={s.vol} /></Sequence>)}
    </AbsoluteFill>
  );
};

// ---------- hook looks (the whole frame says «this is a preview from later») ----------
const HOOK_FILTER: Record<string, string> = {
  duo: 'url(#mcDuo)',                                          // brand duotone: deep violet shadows -> gold highlights
  vhs: 'url(#mcVhs) contrast(1.08)',                          // navy -> magenta -> cyan, like a tape playing fast
  flash: 'saturate(0.35) sepia(0.45) contrast(1.15) brightness(0.92)', // film flash-forward: warm, washed
};
// Aly picked look 3 («3 حلو يبان انه جليتش»): neon duotone + GLITCH = rows torn left/right (stepped noise displacement) + RGB split,
// strong bursts at the start, before the ◀◀ and now and then.
const rnd = (n: number) => { const x = Math.sin(n * 12.9898) * 43758.5453; return x - Math.floor(x); };
export const glitchBurst = (f: number, fps: number, H: number) => {
  const t = f / fps;
  if (f < 8 || (t > H - 0.6 && t < H + 0.05)) return 1;
  return rnd(Math.floor(f / 2)) < 0.14 ? 0.7 : 0;
};
const HookDefs: React.FC<{f: number; burst: number}> = ({f, burst}) => {
  const seed = Math.floor(f / 2) + 1;
  const sc = 8 + 70 * burst, ca = 3 + 9 * burst, fy = 0.006 + 0.02 * rnd(seed * 3.1);
  return (
  <svg width={0} height={0} style={{position: 'absolute'}}>
    <defs>
      <filter id="mcDuo" colorInterpolationFilters="sRGB">
        <feColorMatrix type="matrix" values="0.30 0.59 0.11 0 0  0.30 0.59 0.11 0 0  0.30 0.59 0.11 0 0  0 0 0 1 0" />
        <feComponentTransfer>
          <feFuncR type="table" tableValues="0.07 0.42 1.00 1.00" />
          <feFuncG type="table" tableValues="0.04 0.14 0.72 0.97" />
          <feFuncB type="table" tableValues="0.20 0.55 0.24 0.80" />
        </feComponentTransfer>
      </filter>
      <filter id="mcVhs" colorInterpolationFilters="sRGB" x="-5%" y="0%" width="110%" height="100%">
        <feColorMatrix in="SourceGraphic" type="matrix" values="0.30 0.59 0.11 0 0  0.30 0.59 0.11 0 0  0.30 0.59 0.11 0 0  0 0 0 1 0" result="lum" />
        <feComponentTransfer in="lum" result="duo">
          <feFuncR type="table" tableValues="0.05 0.85 0.45 0.92" />
          <feFuncG type="table" tableValues="0.04 0.12 0.92 1.00" />
          <feFuncB type="table" tableValues="0.22 0.62 1.00 1.00" />
        </feComponentTransfer>
        <feTurbulence type="fractalNoise" baseFrequency={`0.00001 ${fy}`} numOctaves={1} seed={seed} result="noise" />
        <feColorMatrix in="noise" type="matrix" values="1 0 0 0 0  0 0 0 0 0.5  0 0 0 0 0  0 0 0 0 1" result="map0" />
        <feComponentTransfer in="map0" result="map">
          <feFuncR type="discrete" tableValues="0.5 0.5 0.5 0.15 0.5 0.5 0.85 0.5 0.5 0.3 0.5 0.5" />
        </feComponentTransfer>
        <feDisplacementMap in="duo" in2="map" scale={sc} xChannelSelector="R" yChannelSelector="G" result="disp" />
        <feColorMatrix in="disp" type="matrix" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="rr" />
        <feOffset in="rr" dx={ca} dy={0} result="ro" />
        <feColorMatrix in="disp" type="matrix" values="0 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 1 0" result="gb" />
        <feOffset in="gb" dx={-ca * 0.5} dy={0} result="go" />
        <feComposite in="ro" in2="go" operator="arithmetic" k1={0} k2={1} k3={1} k4={0} />
      </filter>
    </defs>
  </svg>);
};
const HookOverlay: React.FC<{look: string; t: number}> = ({look, t}) => {
  // the label is the Arabic tag beside the small screen («لقطة من قدّام في الفيديو») — no English stamps (overlap law)
  const f = Math.round(t * 30), seed = Math.floor(f / 2);
  const burst = rnd(seed) < 0.14 || f < 8;
  if (look === 'vhs') return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {burst ? Array.from({length: 4}, (_, i) => (
        <div key={i} style={{position: 'absolute', left: -40 + 80 * rnd(seed + i * 7), top: 120 + 1650 * rnd(seed * 5 + i), width: 1160, height: 3 + 10 * rnd(seed + i),
          background: i % 2 ? 'rgba(255,60,200,0.55)' : 'rgba(110,250,255,0.55)', mixBlendMode: 'screen'}} />)) : null}
      <div style={{position: 'absolute', left: 0, right: 0, top: 1868, height: 22, opacity: 0.55,
        background: `repeating-linear-gradient(90deg, rgba(255,255,255,0.8) 0px, transparent ${2 + 4 * rnd(seed)}px, transparent ${7 + 9 * rnd(seed + 1)}px)`}} />
      <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.22) 0px, rgba(0,0,0,0.22) 2px, transparent 2px, transparent 5px)'}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: ((t * 520) % 2100) - 120, height: 70, background: 'linear-gradient(180deg, transparent, rgba(255,255,255,0.10), transparent)'}} />
    </AbsoluteFill>);
  if (look === 'flash') return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 45%, rgba(0,0,0,0.65) 100%)'}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 26, background: '#000'}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 26, background: '#000'}} />
    </AbsoluteFill>);
  // duo
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(20,8,50,0.55) 100%)'}} />
    </AbsoluteFill>);
};
