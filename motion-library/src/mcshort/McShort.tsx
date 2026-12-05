import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {Artboard, Band, Clip, EndCard, Footer, Iris, K, lin, McBg, McCaptions, mcFontCss, MiniTimeline, Pills, Rewind, ShotView, Strip, tc, WindowFrame} from './kit';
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
  const endAt = p.end ? p.end.at : p.duration;
  // which explainer scene is open (diamond iris in 0.5 s, out 0.45 s)
  const sc = p.scenes.find((s) => t >= s.t && t < s.t + s.d);
  const iris = sc ? Math.min(sc.t === 0 ? 1 : lin(t, sc.t, sc.t + 0.5), 1 - lin(t, sc.t + sc.d - 0.45, sc.t + sc.d)) : 0;
  const key = (s: {scene?: string}) => s.scene ?? p.id;
  const S = SCENES[sc ? key(sc) : p.id] ?? SCENES['11'];
  const shot = p.shots.find((s) => t >= s.at && t < s.at + s.d + 0.5) ?? p.shots[p.shots.length - 1];
  const inEnd = !!p.end && t >= p.end.at;
  const label = inEnd ? `▶  FULL EPISODE ${p.ep > 25 ? '' : p.ep}` : sc && iris > 0.5 ? `Artboard · ${S.name}`
    : shot ? `Ae  ·  EP ${p.ep > 25 ? 'END' : String(p.ep).padStart(2, '0')}  ·  ${tc(shot.src + (t - shot.at))}` : 'Ae';
  const marks = p.pills.map((q) => q.t);
  return (
    <AbsoluteFill style={{background: K.bg}}>
      <style>{mcFontCss(staticFile)}</style>
      <McBg />
      <Band ep={p.ep} title={p.title} hook={p.hook} hookD={Math.max(p.hookD, p.hookShow)} />
      <WindowFrame label={label} glow={sc && iris > 0.5 ? K.gold : inEnd ? K.mag : K.neon}>
        {/* the course recording: one Sequence per piece (muted; the voice plays below) */}
        {p.shots.map((s, i) => (
          <Sequence key={i} from={Math.round(s.at * fps)} durationInFrames={Math.round((s.d + (p.shots[i + 1] ? p.shots[i + 1].at - s.at - s.d : 0.4)) * fps) + 1} layout="none">
            <ShotView s={s} />
          </Sequence>))}
        {p.hookD > 0 ? <Rewind p={lin(t, p.hookD - 0.45, p.hookD + 0.05)} /> : null}
        {sc ? (
          <Iris p={iris}>
            <Artboard name={S.name}>
              <S.C t={(t - sc.t) + (sc.phase === 9 ? 3.4 : 0)} v={sc.phase === 2 ? 1 : 0} d={sc.d} />
            </Artboard>
          </Iris>) : null}
        {p.end ? <Clip at={p.end.at} d={p.end.d + 1}><EndCard thumb={p.end.thumb} qr={p.end.qr} ep={p.ep} /></Clip> : null}
      </WindowFrame>
      <MiniTimeline dur={p.duration} marks={marks} />
      <Pills pills={p.pills} until={endAt} />
      <McCaptions words={p.words} hide={(x) => x >= endAt} />
      <Strip ep={p.ep} />
      <Footer dir={p.handles} />
      {p.voice.map((v, i) => <Sequence key={'v' + i} from={Math.round(v.at * fps)} durationInFrames={Math.round(v.d * fps) + 2} layout="none"><Audio src={staticFile(v.file)} /></Sequence>)}
      {p.sfx.map((s, i) => <Sequence key={'s' + i} from={Math.max(0, Math.round(s.t * fps))} layout="none"><Audio src={staticFile(s.file)} volume={s.vol} /></Sequence>)}
    </AbsoluteFill>
  );
};
