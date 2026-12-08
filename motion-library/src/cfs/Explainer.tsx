import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {fontCss} from '../blocks/theme';
import {AR, EN, W, WORLD_OF, INK, DIM, PAPER, ON, ap} from './kit';
import * as A from './scenesA';
import * as B from './scenesB';
import type {SP} from './scenesA';

// «Computer From Scratch» — the whole series explained (EN voice + AR subtitles), Ramadan 2027 project, 2026-12-08.
// Props: projects/2026-12-07 youtube ramadanComputer/knowledge/video/build_voice.py -> public/projects/cfs/props.json
const line = z.object({en: z.string(), ar: z.string(), t0: z.number(), t1: z.number(), w: z.array(z.tuple([z.string(), z.number(), z.number()]))});
const scene = z.object({id: z.string(), world: z.string(), level: z.number(), title: z.string(), t0: z.number(), t1: z.number(), lines: z.array(line)});
export const cfsSchema = z.object({
  duration: z.number().default(10), voice: z.string().default(''), music: z.string().default('projects/claudeop/music.mp3'),
  scenes: z.array(scene).default([]), sim: z.any().default({}), pred: z.number().default(7), pct: z.number().default(98),
});
type Props = z.infer<typeof cfsSchema>;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

const MAP: Record<string, React.FC<SP>> = {Intro: A.Intro, Outro: B.Outro};
for (let i = 0; i <= 29; i++) MAP['L' + i] = ((i <= 14 ? A : B) as any)['L' + i];
const comp = (id: string) => MAP[id === 'intro' ? 'Intro' : id === 'outro' ? 'Outro' : id];
const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9+]/g, '');

// Latin runs inside Arabic stay LTR and isolated (Aly's bidi rule)
const arRich = (s: string) => s.split(/([(A-Za-z0-9−][A-Za-z0-9 +\-−=×./%()]*[A-Za-z0-9%)]|[A-Za-z0-9])/g).map((p, i) =>
  i % 2 ? <span key={i} style={{direction: 'ltr', unicodeBidi: 'isolate', whiteSpace: 'nowrap', fontFamily: EN, fontWeight: 700}}>{p}</span> : <span key={i}>{p}</span>);

const Hud: React.FC<{sc: Props['scenes'][number]; o: number}> = ({sc, o}) => {
  const isL = sc.id.startsWith('L');
  const wd = isL ? WORLD_OF(sc.level) : '';
  const [wname, emo, col, soft] = isL ? W[wd] : ['', '', INK, '#fff'];
  return (
    <div style={{position: 'absolute', left: 120, right: 120, top: 46, height: 92, display: 'flex', alignItems: 'center', gap: 24, opacity: o}}>
      {isL ? <>
        <div style={{display: 'flex', alignItems: 'center', gap: 12, background: soft, border: `3px solid ${col}`, borderRadius: 50, padding: '10px 26px',
          fontFamily: EN, fontWeight: 800, fontSize: 28, color: col}}><span style={{fontSize: 34}}>{emo}</span>{wname}</div>
        <div style={{fontFamily: EN, fontWeight: 900, fontSize: 40, color: INK}}>LEVEL {sc.level}<span style={{color: DIM, fontWeight: 700}}> · </span>{sc.title}</div>
      </> : <div style={{fontFamily: EN, fontWeight: 900, fontSize: 40, color: INK}}>{sc.title}</div>}
      <div style={{flex: 1}} />
      <div style={{display: 'grid', gridTemplateColumns: 'repeat(15, 16px)', gap: 5}}>
        {Array.from({length: 30}, (_, i) => {
          const c = W[WORLD_OF(i)][2];
          const done = isL && i < sc.level, cur = isL && i === sc.level;
          return <div key={i} style={{width: 16, height: 16, borderRadius: 4, background: done || cur ? c : 'transparent', border: `2px solid ${c}`,
            opacity: done ? 0.45 : 1, transform: cur ? 'scale(1.35)' : undefined, boxShadow: cur ? `0 0 10px ${c}` : undefined}} />;
        })}
      </div>
    </div>
  );
};

export const CfsExplainer: React.FC<Props> = (p) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const time = f / fps;
  const S = p.scenes;
  let si = S.findIndex((s) => time >= s.t0 && time < s.t1);
  if (si < 0) si = time < (S[0]?.t0 ?? 0) ? 0 : S.length - 1;
  const sc = S[si];
  if (!sc) return <AbsoluteFill style={{background: PAPER}} />;
  const t = time - sc.t0, d = sc.t1 - sc.t0;
  const L = sc.lines.map((l) => l.t0 - sc.t0), E = sc.lines.map((l) => l.t1 - sc.t0);
  const wt = (i: number, w: string) => {
    const ln = sc.lines[Math.min(i, sc.lines.length - 1)];
    if (!ln) return 0;
    const k = norm(w);
    const hit = ln.w.find((x) => norm(x[0]) === k) ?? ln.w.find((x) => norm(x[0]).startsWith(k));
    return (hit ? hit[1] : ln.t0) - sc.t0;
  };
  const inWord = sc.lines.some((l) => l.w.some(([, a, b]) => time >= a && time <= b + 0.05));
  const talk = inWord ? 0.35 + 0.65 * Math.abs(Math.sin(time * 17)) : 0;
  const isL = sc.id.startsWith('L');
  const col = isL ? W[WORLD_OF(sc.level)][2] : INK;
  const Comp = comp(sc.id);
  const fadeIn = ap(t, 0, 0.4), fadeOut = 1 - ap(t, d - 0.35, 0.35);
  const so = Math.min(fadeIn, si === S.length - 1 ? 1 : fadeOut);
  const cur = sc.lines.findIndex((l, i) => time >= l.t0 - 0.15 && time < (sc.lines[i + 1]?.t0 ?? sc.t1) - 0.1);
  const ln = cur >= 0 ? sc.lines[cur] : null;
  const lo = ln ? Math.min(ap(time, ln.t0 - 0.15, 0.2), 1 - ap(time, (sc.lines[cur + 1]?.t0 ?? sc.t1) - 0.3, 0.2)) : 0;
  // clock ticks for L12 / L13 (same clock as the drawing)
  const ticks: number[] = [];
  for (const s of S) if (s.id === 'L12' || s.id === 'L13') {
    const slow = s.id === 'L12' ? s.lines[2].t0 - s.t0 : 1e9;
    let last = 0;
    for (let tt = 0; tt < s.t1 - s.t0 - 0.3; tt += 1 / 30) { const ph = Math.floor(A.clockPhase(tt, slow) * 2); if (ph !== last && ph % 2 === 1) ticks.push(s.t0 + tt); last = ph; }
  }
  return (
    <AbsoluteFill style={{background: PAPER}}>
      <style>{fontCss}</style>
      <svg width={1920} height={1080} style={{position: 'absolute'}}>
        <defs><pattern id="g" width={48} height={48} patternUnits="userSpaceOnUse"><path d="M48 0 L0 0 0 48" fill="none" stroke="#eadfca" strokeWidth={1.2} /></pattern></defs>
        <rect width={1920} height={1080} fill="url(#g)" opacity={0.7} />
        <rect x={0} y={0} width={1920} height={10} fill={col} />
      </svg>
      <Hud sc={sc} o={so} />
      <svg viewBox="0 0 1680 600" width={1680} height={600} style={{position: 'absolute', left: 120, top: 190, overflow: 'visible', opacity: so,
        transform: `translateY(${(1 - fadeIn) * 24}px)`}}>
        {Comp ? <Comp t={t} L={L} E={E} d={d} wt={wt} sim={{...p.sim, pct: p.pct}} col={col} talk={talk} /> : null}
      </svg>
      <div style={{position: 'absolute', left: 160, right: 160, top: 838, height: 200, display: 'flex', flexDirection: 'column', alignItems: 'center',
        justifyContent: 'center', gap: 10, opacity: lo}}>
        {ln ? <>
          <div style={{fontFamily: EN, fontWeight: 700, fontSize: 38, color: INK, textAlign: 'center', lineHeight: 1.25}}>
            {ln.en.split(' ').map((w, i, all) => {
              const ws = ln.w[Math.min(ln.w.length - 1, Math.floor((i * ln.w.length) / all.length))];
              const said = ws ? time >= ws[1] : false;
              return <span key={i} style={{color: said ? INK : '#9aa3b2'}}>{w} </span>;
            })}
          </div>
          <div dir="rtl" style={{fontFamily: AR, fontWeight: 700, fontSize: 34, color: '#a0522d', textAlign: 'center', lineHeight: 1.35,
            background: '#fff3df', borderRadius: 14, padding: '4px 22px'}}>{arRich(ln.ar)}</div>
        </> : null}
      </div>
      {p.voice ? <Audio src={staticFile(p.voice)} /> : null}
      {p.music ? <Audio src={staticFile(p.music)} loop volume={(fr) => 0.055 * interpolate(fr / fps, [0, 1.5, p.duration - 3, p.duration], [0, 1, 1, 0], cl)} /> : null}
      {S.map((s, i) => i === 0 ? null : <Sequence key={'w' + i} from={Math.max(0, Math.round((s.t0 - 0.1) * fps))} durationInFrames={45}>
        <Audio src={staticFile(`sfx/whoosh_${(i % 3) + 1}.wav`)} volume={0.18} /></Sequence>)}
      {ticks.map((x, i) => <Sequence key={'t' + i} from={Math.round(x * fps)} durationInFrames={12}><Audio src={staticFile('sfx/tick.wav')} volume={0.07} /></Sequence>)}
    </AbsoluteFill>
  );
};
