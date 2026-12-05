import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {activePill, Artboard, Band, Clip, EndCard, Footer, Iris, K, L, lin, McBg, McCaptions, mcFontCss, MiniTimeline, Pills, Rewind, ShotView, SplitInfo, Strip, tc, WindowFrame} from './kit';
import {SCENES} from './scenes';

// Motion-course shorts, style 32 'keyframe-studio' (Aly 2026-12-05). Props: tools/recipes/motioncourse/shorts/make_mc.py
export const mcShortSchema = z.object({
  id: z.string().default('11'), ep: z.number().default(5), typ: z.string().default('A'),
  title: z.string().default('Keyframe'), hook: z.string().default(''), hookD: z.number().default(0), hookShow: z.number().default(0),
  voice: z.array(z.object({file: z.string(), at: z.number(), d: z.number()})).default([]),
  shots: z.array(z.object({file: z.string(), at: z.number(), d: z.number(), src: z.number(), keys: z.array(z.object({t: z.number(), sx: z.number(), sy: z.number(), sw: z.number()}))})).default([]),
  scenes: z.array(z.object({t: z.number(), d: z.number(), phase: z.number(), scene: z.string().optional()})).default([]),
  words: z.array(z.object({w: z.string(), start: z.number(), end: z.number()})).default([]),
  pills: z.array(z.object({t: z.number(), text: z.string()})).default([]),
  sfx: z.array(z.object({t: z.number(), file: z.string(), vol: z.number().default(0.2)})).default([]),
  end: z.object({at: z.number(), d: z.number(), thumb: z.string(), qr: z.string(), url: z.string()}).nullable().default(null),
  duration: z.number().default(10),
  handles: z.string().default('projects/mcshorts/handles'),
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
  const grey = H > 0 ? 1 - lin(t, H - 0.35, H + 0.1) : 0;
  const lerp = (a: number, b: number) => a + (b - a) * m;
  const cH = lerp(L.cH, L.cH2);
  const bx = lerp(0, L.miniX), by = lerp(0, L.miniY), bw = lerp(L.winW, L.miniW), bh = lerp(L.cH, L.miniH);
  const pi = activePill(p.pills, t, p.end ? p.end.at : p.duration);
  return (
    <AbsoluteFill style={{background: K.bg}}>
      <style>{mcFontCss(staticFile)}</style>
      <AbsoluteFill style={{filter: grey > 0.001 ? `grayscale(${grey})` : undefined}}>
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
                <S.C t={(t - sc.t) + (sc.phase === 9 ? 3.4 : 0)} v={sc.phase === 2 ? 1 : 0} d={sc.d} />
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
      {p.voice.map((v, i) => <Sequence key={'v' + i} from={Math.round(v.at * fps)} durationInFrames={Math.round(v.d * fps) + 2} layout="none"><Audio src={staticFile(v.file)} /></Sequence>)}
      {p.sfx.map((s, i) => <Sequence key={'s' + i} from={Math.max(0, Math.round(s.t * fps))} layout="none"><Audio src={staticFile(s.file)} volume={s.vol} /></Sequence>)}
    </AbsoluteFill>
  );
};
