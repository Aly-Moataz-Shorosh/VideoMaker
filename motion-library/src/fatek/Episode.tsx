// «فاتك إيه؟» full EPISODE (ep01, 2026-11-29). Presenter = his CARTOON at the studio desk (HeyGen render on the joined voice file,
// so presenter time == voice time). Segments come from projects/<ep>/work/make_props_epNN.py:
// hook -> intro -> studio -> [sting -> item]* -> studio -> outro. Item = studio head (title on the big screen + lower third)
// then a BOARD: real source page (marked quote) on the left, fact cards on their word on the right, presenter circle under them.
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss, tornPoly} from './Sting';
import {FatekOutro, FatekTicker} from './Show';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const PAPER = staticFile('projects/fatek/paper.jpg');
const GRAIN = staticFile('projects/fatek/grain.png');
const seg = z.object({kind: z.string(), from_: z.number(), dur: z.number(), vFrom: z.number().optional(), ticker: z.boolean().optional(),
  lines: z.array(z.object({at: z.number(), text: z.string()})).optional(), head: z.number().optional(), n: z.number().optional(),
  title: z.string().optional(), src: z.string().optional(),
  facts: z.array(z.object({at: z.number(), big: z.string(), small: z.string()})).optional(),
  shots: z.array(z.object({at: z.number(), src: z.string(), thumb: z.boolean().optional()})).optional(),
  thumbs: z.array(z.string()).optional(), qr: z.string().optional(), logo: z.string().optional(), calm: z.boolean().optional()});
export const episodeSchema = z.object({presenter: z.string().default('projects/fatek/ep01/presenter.mp4'),
  voice: z.string().default('projects/fatek/ep01/voice.wav'), bed: z.string().default('projects/fatek/bed_A.wav'),
  segs: z.array(seg).default([]), total: z.number().default(300), still: z.boolean().default(false)});
type Seg = z.infer<typeof seg>;
const rtl = {direction: 'rtl' as const, unicodeBidi: 'isolate' as const};
const FACE = {x: 962, y: 372};                                        // cartoon face centre in the presenter frame (measured on the look)

// presenter as a talking circle (face centred), used on boards + hook
const Circle: React.FC<{src: string; vFrom: number; cx: number; cy: number; r: number; still: boolean}> = ({src, vFrom, cx, cy, r, still}) => {
  const s = (r * 2) / 470;                                            // head + shoulders inside the circle (Aly: face was too big)
  return <div style={{position: 'absolute', left: cx - r, top: cy - r, width: r * 2, height: r * 2, borderRadius: '50%', overflow: 'hidden',
    border: `5px solid ${C.lime}`, boxShadow: '0 0 0 6px rgba(43,75,255,.55), 0 18px 40px rgba(0,0,0,.55)', background: C.ink}}>
    <div style={{position: 'absolute', left: r - FACE.x * s, top: r - (FACE.y + 70) * s, width: 1920 * s, height: 1080 * s}}>
      {!still ? <OffthreadVideo src={staticFile(src)} startFrom={vFrom} muted style={{width: '100%', height: '100%'}} />
        : <Img src={staticFile('projects/fatek/ep01/presenter_still.png')} style={{width: '100%', height: '100%'}} />}
    </div>
  </div>;
};
const BoardBg: React.FC<{calm?: boolean}> = ({calm}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.ink}}>
    <AbsoluteFill style={{background: `radial-gradient(ellipse at ${30 + 8 * Math.sin(f / 90)}% 40%, rgba(43,75,255,${calm ? .18 : .32}), transparent 62%)`}} />
    <AbsoluteFill style={{backgroundImage: 'linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px)',
      backgroundSize: '64px 64px'}} />
    <AbsoluteFill style={{backgroundImage: `url(${GRAIN})`, opacity: .16, mixBlendMode: 'overlay'}} />
  </AbsoluteFill>;
};
const Chip: React.FC<{n: number; s?: number}> = ({n, s = 1}) => <div style={{background: C.lime, color: C.ink, fontFamily: 'Montserrat', fontWeight: 900,
  fontSize: 44 * s, padding: `${4 * s}px ${16 * s}px`, lineHeight: 1.1, clipPath: 'polygon(6% 0, 100% 0, 94% 100%, 0 100%)'}}>{String(n).padStart(2, '0')}</div>;

// ---- HOOK: big readable lines in the middle (first 3 s rule), presenter circle ----
const Hook: React.FC<{s: Seg; presenter: string; still: boolean}> = ({s, presenter, still}) => {
  const f = useCurrentFrame(); const L = s.lines || [];
  const cur = L.filter(l => f >= l.at - 4).pop();
  const i = cur ? L.indexOf(cur) : -1;
  const p = cur ? interpolate(f, [cur.at - 4, cur.at + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))}) : 0;
  return <AbsoluteFill>
    <BoardBg />
    {cur && <div style={{position: 'absolute', left: 120, right: 120, top: 330, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: `url(${PAPER})`, clipPath: tornPoly(77 + i * 31, 2.2, 40), padding: '34px 70px 44px', transform: `scale(${(0.6 + 0.4 * p) * (1 + 0.025 * Math.min(f - (cur.at - 4), 120) / 120)}) rotate(${(i % 2 ? 1.5 : -1.5) * (2 - p) + 0.4 * Math.sin(f / 20)}deg) translateY(${3 * Math.sin(f / 15)}px)`, opacity: p,
        boxShadow: '0 30px 60px rgba(0,0,0,.55)'}}>
        <span style={{fontFamily: 'Safaa', fontSize: 92, color: C.ink, lineHeight: 1.25, textAlign: 'center', display: 'block', ...rtl}}>{cur.text}</span>
      </div>
    </div>}
    <Circle src={presenter} vFrom={s.vFrom || 0} cx={1640} cy={798} r={125} still={still} />
  </AbsoluteFill>;
};

// ---- STUDIO: presenter full frame; on items = title on the big screen (above his head) + lower third ----
const Studio: React.FC<{s: Seg; presenter: string; still: boolean; item?: boolean}> = ({s, presenter, still, item}) => {
  const f = useCurrentFrame();
  const inP = interpolate(f, [4, 14], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  return <AbsoluteFill style={{background: C.ink}}>
    {!still ? <OffthreadVideo src={staticFile(presenter)} startFrom={s.vFrom || 0} muted style={{width: '100%', height: '100%'}} />
      : <Img src={staticFile('projects/fatek/ep01/presenter_still.png')} style={{width: '100%', height: '100%'}} />}
    {item && <>
      {/* title ONLY at the bottom (note 4), coming in from the RIGHT side, not centred (note 6) */}
      <div style={{position: 'absolute', right: 96, bottom: 122, display: 'flex', flexDirection: 'column', alignItems: 'flex-end',
        transform: `translateX(${(1 - inP) * 160}px)`, clipPath: `inset(0 0 0 ${(1 - inP) * 100}%)`}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 12, background: C.blue, padding: '4px 20px 6px', borderTop: `4px solid ${C.lime}`}}>
          <span style={{fontFamily: 'Safaa', fontSize: 38, color: '#fff', whiteSpace: 'nowrap', lineHeight: 1.25, ...rtl}}>{s.title}</span><Chip n={s.n || 1} s={.65} />
        </div>
        <div style={{background: 'rgba(11,16,38,.88)', padding: '2px 16px', fontFamily: 'Cairo', fontSize: 19, color: C.lime, ...rtl}}>المصدر: {s.src}</div>
      </div>
    </>}
    {s.ticker && <Sequence from={90} durationInFrames={210} layout="none"><FatekTicker bg={false} ad={false} /></Sequence>}
  </AbsoluteFill>;
};

// ---- BOARD (after the studio head) ----
const Board: React.FC<{s: Seg; presenter: string; still: boolean}> = ({s, presenter, still}) => {
  const f = useCurrentFrame() + (s.head || 0);                        // f = frame inside the item
  const head = s.head || 0;
  const shots = s.shots || [];
  const cur = shots.filter(x => f >= x.at).pop() || shots[0];
  const ci = cur ? shots.indexOf(cur) : 0;
  const since = cur ? f - Math.max(cur.at, head) : 0;
  const swap = interpolate(since, [0, 9], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const zoom = 1;                                                       // no zoom: pictures always whole (Aly note 5)
  const facts = (s.facts || []).filter(x => f >= x.at);
  const shown = facts.slice(-3);                                       // max 3 cards (column ends above the circle): older ones slide out (no crowding)
  const titleP = interpolate(f, [head, head + 10], [0, 1], cl);
  return <AbsoluteFill>
    <BoardBg calm={s.calm} />
    {/* title bar */}
    <div style={{position: 'absolute', right: 96, left: 96, top: 66, display: 'flex', alignItems: 'center', justifyContent: 'flex-start', gap: 18, flexDirection: 'row-reverse',
      opacity: titleP}}>
      <Chip n={s.n || 1} />
      <span style={{fontFamily: 'Safaa', fontSize: 58, color: '#fff', ...rtl}}>{s.title}</span>
      {s.logo && <Img src={staticFile(s.logo)} style={{height: 54, marginRight: 8}} />}
    </div>
    <div style={{position: 'absolute', right: 96, top: 140, fontFamily: 'Cairo', fontSize: 22, color: C.lime, opacity: titleP * .9, ...rtl}}>المصدر: {s.src}</div>
    {/* source page / thumbnail card */}
    {cur && <div style={{position: 'absolute', left: 110, top: 200, width: 1056, height: 704, borderRadius: 16, overflow: 'hidden', background: '#fff',
      boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 4px rgba(43,75,255,.6)', opacity: .35 + .65 * swap,
      // the WHOLE card floats (no zoom inside the picture = nothing cropped, Aly note 5; a still page reads as a freeze)
      transform: `translate(${(1 - swap) * -60 + 5 * Math.sin(f / 37)}px, ${4 * Math.cos(f / 51)}px) scale(${1 + 0.012 * Math.min(since, 240) / 240}) rotate(${0.25 * Math.sin(f / 63)}deg)`}}>
      <Img src={staticFile(cur.src)} style={{width: '100%', height: '100%', objectFit: 'contain', background: cur.thumb ? C.ink : '#fff', objectPosition: 'center',
        transform: `scale(${zoom})`, transformOrigin: cur.thumb ? '50% 50%' : '50% 45%'}} />
      {shots.length > 1 && <div style={{position: 'absolute', left: 16, bottom: 14, display: 'flex', gap: 8}}>
        {shots.map((_, k) => <div key={k} style={{width: 34, height: 8, borderRadius: 4, background: k === ci ? C.lime : 'rgba(11,16,38,.35)'}} />)}</div>}
    </div>}
    {/* fact cards on their word */}
    <div style={{position: 'absolute', left: 1230, width: 594, top: 196, height: 460, overflow: 'hidden', display: 'flex', flexDirection: 'column', gap: 14, justifyContent: 'flex-start'}}>
      {shown.map((x, k) => {
        const p = interpolate(f, [x.at, x.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.8))});
        const isNew = k === shown.length - 1;
        return <div key={x.at + x.big} style={{background: isNew ? `url(${PAPER})` : 'rgba(239,230,210,.92)', clipPath: tornPoly(x.at % 97 + 3, 1.6, 30),
          padding: '14px 26px 18px', transform: `translateX(${(1 - p) * 120}px) scale(${0.85 + 0.15 * p})`, opacity: p * (isNew ? 1 : .78),
          boxShadow: '0 14px 30px rgba(0,0,0,.45)', textAlign: 'right', ...rtl}}>
          <div style={{fontFamily: 'Safaa', fontSize: x.big.length > 18 ? 38 : 46, color: C.ink, lineHeight: 1.15}}>{x.big}</div>
          {x.small && <div style={{fontFamily: 'Cairo', fontWeight: 600, fontSize: 23, color: '#33406b', marginTop: 4}}>{x.small}</div>}
        </div>;
      })}
    </div>
    {s.qr && f > (s.facts?.[s.facts.length - 1]?.at || 0) && <div style={{position: 'absolute', left: 1240, top: 712, background: '#fff', padding: 10, borderRadius: 10}}>
      <Img src={staticFile(s.qr)} style={{width: 120, height: 120}} /></div>}
    <Circle src={presenter} vFrom={(s.vFrom || 0) + head} cx={1640} cy={798} r={125} still={still} />
  </AbsoluteFill>;
};

const Item: React.FC<{s: Seg; presenter: string; still: boolean}> = ({s, presenter, still}) => <>
  <Sequence durationInFrames={s.head} layout="none"><Studio s={s} presenter={presenter} still={still} item /></Sequence>
  <Sequence from={s.head} layout="none"><Board s={s} presenter={presenter} still={still} /></Sequence>
</>;

export const FatekEpisode: React.FC<z.infer<typeof episodeSchema>> = ({presenter, voice, bed, segs, still}) => {
  return <AbsoluteFill style={{background: C.ink}}>
    <style>{fatekFontCss}</style>
    {segs.map((s, i) => <Sequence key={i} from={s.from_} durationInFrames={s.dur} layout="none">
      {s.kind === 'hook' && <Hook s={s} presenter={presenter} still={still} />}
      {s.kind === 'intro' && <OffthreadVideo src={staticFile('projects/fatek/ep01/intro_v13.mp4')} style={{width: '100%', height: '100%'}} />}
      {s.kind === 'sting' && <OffthreadVideo src={staticFile('projects/fatek/ep01/sting_v12.mp4')} style={{width: '100%', height: '100%'}} />}
      {s.kind === 'studio' && <Studio s={s} presenter={presenter} still={still} />}
      {s.kind === 'item' && <Item s={s} presenter={presenter} still={still} />}
      {s.kind === 'outro' && <FatekOutro week="EP 01 · 2026" sound music="projects/fatek/theme_v4a.mp3" musicFrom={21.04} />}
      {['hook', 'studio', 'item'].includes(s.kind) && <>
        <Audio src={staticFile(voice)} startFrom={s.vFrom || 0} />
        {s.kind === 'item' && <Audio src={staticFile(bed)} startFrom={(i * 397) % 2400} volume={0.55} />}
      </>}
    </Sequence>)}
  </AbsoluteFill>;
};
