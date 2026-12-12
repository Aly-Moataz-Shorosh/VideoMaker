// «فاتك إيه؟» vertical REEL cut from an episode (ep02 Nosohy, 2026-12-05). ZERO extra HeyGen credits: the episode's ONE presenter
// render + voice (same vFrom), boards re-laid out for 9:16 (no 16:9 frame inside): real clip/page card on top, fact cards under it,
// talking circle + logo/QR beside it, whole-line captions, then the CTA end card (episode thumbnail + name + «فيها N خبر» + QR).
// Props: tools/recipes/fatek/make_reel_ep02.py
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss, tornPoly} from './Sting';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const PAPER = staticFile('projects/fatek/paper.jpg');
const GRAIN = staticFile('projects/fatek/grain.png');
const rtl = {direction: 'rtl' as const, unicodeBidi: 'isolate' as const};
const FACE = {x: 962, y: 372};
const at = z.object({at: z.number(), src: z.string()});
export const reelSchema = z.object({
  presenter: z.string().default('projects/fatek/ep02/presenter.mp4'), voice: z.string().default('projects/fatek/ep02/voice.wav'),
  bed: z.string().default('projects/fatek/bed_A.wav'), vFrom: z.number().default(0), dur: z.number().default(300), still: z.boolean().default(false),
  title: z.string().default(''), src: z.string().default(''),
  shots: z.array(z.object({at: z.number(), src: z.string(), video: z.boolean().optional(), vfrom: z.number().optional()})).default([]),
  facts: z.array(z.object({at: z.number(), big: z.string(), small: z.string()})).default([]),
  logos: z.array(at).default([]), qrs: z.array(at).default([]),
  // side NOTE = a taped paper with Aly's aside on a word (ep02 Nosohy reel: «بس الألوان محتاجة تتظبط 😉»); it takes the fact-card zone while on
  notes: z.array(z.object({at: z.number(), to: z.number(), big: z.string(), small: z.string().default(''), emoji: z.string().default('')})).default([]),
  caps: z.array(z.object({from_: z.number(), to: z.number(), words: z.array(z.object({t: z.number(), w: z.string()}))})).default([]),
  end: z.object({thumb: z.string(), qr: z.string(), name: z.string(), count: z.string(), line: z.string(), dur: z.number()}).default(
    {thumb: '', qr: '', name: '', count: '', line: '', dur: 150}),
  music: z.string().default('projects/fatek/theme_v4a.mp3'), musicFrom: z.number().default(21.04),
  // ep03 (2026-12-12): a chip over the title, earlier pieces BEFORE the item (an update's context from the previous episode),
  // and HOLDS after it (the product's own video with its sound + the presenter's voice-over line), like the episode
  tag: z.string().default(''),
  // HOOK before everything (Aly 2026-12-12, reel 1: «حط هوك لشكل الفيديو اللي في الاخر اللي معمول ب astra»): the product video big + one line
  hook: z.object({src: z.string(), clipFrom: z.number(), dur: z.number(), text: z.string(), label: z.string().default('')}).optional(),
  pre: z.array(z.object({presenter: z.string(), voice: z.string(), vFrom: z.number(), dur: z.number(), title: z.string(), src: z.string(), tag: z.string().default(''),
    shots: z.array(z.object({at: z.number(), src: z.string(), video: z.boolean().optional(), vfrom: z.number().optional()})).default([]),
    facts: z.array(z.object({at: z.number(), big: z.string(), small: z.string()})).default([]), logos: z.array(at).default([]), qrs: z.array(at).default([]),
    caps: z.array(z.object({from_: z.number(), to: z.number(), words: z.array(z.object({t: z.number(), w: z.string()}))})).default([])})).default([]),
  holds: z.array(z.object({dur: z.number(), src: z.string(), clipFrom: z.number().default(0), vo: z.string().default(''), voAt: z.number().default(0),
    voDur: z.number().default(0), label: z.string().default(''), sub: z.string().default(''),
    caps: z.array(z.object({from_: z.number(), to: z.number(), words: z.array(z.object({t: z.number(), w: z.string()}))})).default([])})).default([])});
type P = z.infer<typeof reelSchema>;
type H = P['holds'][number];
export const reelLen = (p: P) => (p.hook ? p.hook.dur : 0) + p.pre.reduce((s, x) => s + x.dur, 0) + p.dur + p.holds.reduce((s, x) => s + x.dur, 0) + p.end.dur;

const Bg: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.ink}}>
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% ${30 + 6 * Math.sin(f / 90)}%, rgba(43,75,255,.34), transparent 65%)`}} />
    <AbsoluteFill style={{backgroundImage: 'linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px)',
      backgroundSize: '64px 64px'}} />
    <AbsoluteFill style={{backgroundImage: `url(${GRAIN})`, opacity: .16, mixBlendMode: 'overlay'}} />
  </AbsoluteFill>;
};
const Circle: React.FC<{src: string; vFrom: number; cx: number; cy: number; r: number; still: boolean}> = ({src, vFrom, cx, cy, r, still}) => {
  const s = (r * 2) / 470;
  return <div style={{position: 'absolute', left: cx - r, top: cy - r, width: r * 2, height: r * 2, borderRadius: '50%', overflow: 'hidden',
    border: `6px solid ${C.lime}`, boxShadow: '0 0 0 7px rgba(43,75,255,.55), 0 18px 40px rgba(0,0,0,.55)', background: C.ink}}>
    <div style={{position: 'absolute', left: r - FACE.x * s, top: r - (FACE.y + 70) * s, width: 1920 * s, height: 1080 * s}}>
      {!still ? <OffthreadVideo src={staticFile(src)} startFrom={vFrom} muted style={{width: '100%', height: '100%'}} />
        : <Img src={staticFile('projects/fatek/ep01/presenter_still.png')} style={{width: '100%', height: '100%'}} />}
    </div>
  </div>;
};

// ---- the reel body (one item) ----
const Body: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame();
  const cur = p.shots.filter(x => f >= x.at).pop() || p.shots[0];
  const since = cur ? f - cur.at : 0;
  const swap = cur && cur.at === 0 ? 1 : interpolate(since, [0, 9], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});   // frame 0 = full picture
  const note = p.notes.find(x => f >= x.at && f < x.to);
  const facts = note ? [] : p.facts.filter(x => f >= x.at).slice(-2);
  const titleP = 1;                                                    // first frame = full picture + title (reach: visual first frame)
  const q = p.qrs.filter(x => f >= x.at).pop();
  const lg = !q ? p.logos.filter(l => f >= l.at && f < l.at + 100).pop() : undefined;
  const g = p.caps.find(c => f >= c.from_ && f < c.to);
  const said = g ? g.words.filter(x => f >= x.t).length : 0;
  return <AbsoluteFill>
    <Bg />
    {p.tag && <div style={{position: 'absolute', left: 0, right: 0, top: 70, display: 'flex', justifyContent: 'center'}}>
      <span style={{background: C.lime, color: C.ink, fontFamily: 'Safaa', fontSize: 40, padding: '2px 26px 8px', borderRadius: 10, ...rtl}}>{p.tag}</span></div>}
    {/* title */}
    <div style={{position: 'absolute', left: 60, right: 60, top: 150, textAlign: 'center', opacity: titleP, transform: `translateY(${(1 - titleP) * -20}px)`}}>
      <div style={{fontFamily: 'Safaa', fontSize: p.title.length > 14 ? 78 : 92, color: '#fff', lineHeight: 1.1, ...rtl}}>{p.title}</div>
      <div style={{fontFamily: 'Cairo', fontSize: 28, color: C.lime, marginTop: 6, ...rtl}}>المصدر: {p.src}</div>
    </div>
    {/* real clip / page card (16:9 picture, whole, no crop) */}
    {cur && <div style={{position: 'absolute', left: 40, top: 350, width: 1000, height: 562, borderRadius: 18, overflow: 'hidden', background: C.ink,
      boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 4px rgba(43,75,255,.6)', opacity: .35 + .65 * swap,
      transform: `translate(${(1 - swap) * -50 + 4 * Math.sin(f / 37)}px, ${3 * Math.cos(f / 51)}px) rotate(${0.25 * Math.sin(f / 63)}deg)`}}>
      {cur.video ? <Sequence from={cur.at - Math.round((cur.vfrom || 0) * 30)} layout="none"><OffthreadVideo src={staticFile(cur.src)} muted
          style={{width: '100%', height: '100%', objectFit: 'contain'}} /></Sequence>
        : <Img src={staticFile(cur.src)} style={{width: '100%', height: '100%', objectFit: 'contain'}} />}
    </div>}
    {/* fact cards (max 2, newest on top of the stack) */}
    <div style={{position: 'absolute', left: 60, right: 60, top: 950, height: 330, display: 'flex', flexDirection: 'column', gap: 16}}>
      {facts.map((x, k) => {
        const a = interpolate(f, [x.at, x.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.8))});
        const isNew = k === facts.length - 1;
        return <div key={x.at + x.big} style={{background: isNew ? `url(${PAPER})` : 'rgba(239,230,210,.9)', clipPath: tornPoly(x.at % 97 + 3, 1.4, 30),
          padding: '16px 30px 20px', transform: `translateX(${(1 - a) * 120}px) scale(${0.85 + 0.15 * a})`, opacity: a * (isNew ? 1 : .78),
          textAlign: 'right', ...rtl}}>
          <div style={{fontFamily: 'Safaa', fontSize: 52, color: C.ink, lineHeight: 1.15}}>{x.big}</div>
          {x.small && <div style={{fontFamily: 'Cairo', fontWeight: 600, fontSize: 28, color: '#33406b', marginTop: 4}}>{x.small}</div>}
        </div>;
      })}
    </div>
    {note && (() => { const a = interpolate(f, [note.at, note.at + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.7))});
      const o = interpolate(f, [note.to - 8, note.to], [1, 0], cl);
      return <div style={{position: 'absolute', left: 80, right: 80, top: 952, opacity: a * o,
        transform: `translateX(${(1 - a) * 160}px) rotate(${-2.2 + (1 - a) * 6}deg)`}}>
        <div style={{position: 'absolute', left: '50%', top: -22, width: 190, height: 46, marginLeft: -95, background: 'rgba(200,255,46,.75)',
          transform: 'rotate(3deg)', boxShadow: '0 4px 10px rgba(0,0,0,.25)', zIndex: 2}} />
        {note.emoji && <div style={{position: 'absolute', left: 14, top: -26, fontSize: 80, zIndex: 3, transform: `rotate(${-10 + 8 * Math.sin(f / 9)}deg) scale(${a})`}}>{note.emoji}</div>}
        <div style={{background: `url(${PAPER})`, clipPath: tornPoly(note.at % 97 + 7, 1.4, 30), padding: '24px 36px 22px', textAlign: 'right',
          boxShadow: '0 24px 50px rgba(0,0,0,.5)', ...rtl}}>
          <div style={{fontFamily: 'Safaa', fontSize: 50, color: C.ink, lineHeight: 1.15, paddingLeft: 84, whiteSpace: 'nowrap'}}>{note.big}</div>
          {note.small && <div style={{fontFamily: 'Cairo', fontWeight: 700, fontSize: 30, color: '#33406b', marginTop: 6, lineHeight: 1.3}}>{note.small}</div>}
        </div>
      </div>; })()}
    {/* talking circle + logo / QR beside it */}
    <Circle src={p.presenter} vFrom={p.vFrom} cx={250} cy={1390} r={170} still={p.still} />
    {lg && (() => { const a = interpolate(f, [lg.at, lg.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
      const o = interpolate(f, [lg.at + 88, lg.at + 100], [1, 0], cl);
      return <div style={{position: 'absolute', left: 520, top: 1295, width: 420, height: 190, display: 'flex', alignItems: 'center', justifyContent: 'center',
        background: '#fff', borderRadius: 20, boxShadow: '0 14px 30px rgba(0,0,0,.45), 0 0 0 4px rgba(200,255,46,.85)', opacity: a * o, transform: `scale(${0.7 + 0.3 * a})`}}>
        <Img src={staticFile(lg.src)} style={{maxWidth: 360, maxHeight: 150, objectFit: 'contain'}} /></div>; })()}
    {q && <div style={{position: 'absolute', left: 600, top: 1300, background: '#fff', padding: 14, borderRadius: 14, opacity: interpolate(f, [q.at, q.at + 8], [0, 1], cl)}}>
      <Img src={staticFile(q.src)} style={{width: 250, height: 250}} /></div>}
    {/* whole-line captions */}
    {g && <div style={{position: 'absolute', left: 60, right: 60, top: 1590, display: 'flex', justifyContent: 'center', opacity: interpolate(f, [g.from_, g.from_ + 4], [0, 1], cl)}}>
      <div style={{background: 'rgba(11,16,38,.8)', borderRadius: 16, padding: '8px 26px 12px', border: '1px solid rgba(200,255,46,.35)',
        fontFamily: 'Cairo', fontWeight: 700, fontSize: 46, lineHeight: 1.35, color: '#fff', textAlign: 'center', ...rtl}}>
        {g.words.map((w, k) => <span key={k} style={{color: k === said - 1 ? C.lime : k < said ? '#fff' : 'rgba(255,255,255,.55)'}}>{w.w}{' '}</span>)}
      </div>
    </div>}
  </AbsoluteFill>;
};

// ---- HOLD: the product's own video with its sound (+ the presenter's voice-over line, product ducked under it) ----
const Hold: React.FC<{p: P; h: H}> = ({p, h}) => {
  const f = useCurrentFrame(); const d = h.dur;
  const g = (h.caps || []).find(c => f >= c.from_ && f < c.to);
  const said = g ? g.words.filter(x => f >= x.t).length : 0;
  return <AbsoluteFill>
    <Bg />
    <div style={{position: 'absolute', left: 60, right: 60, top: 150, textAlign: 'center'}}>
      <div style={{fontFamily: 'Safaa', fontSize: p.title.length > 14 ? 78 : 92, color: '#fff', lineHeight: 1.1, ...rtl}}>{p.title}</div>
    </div>
    <div style={{position: 'absolute', left: 20, top: 400, width: 1040, height: 585, borderRadius: 18, overflow: 'hidden', background: '#000',
      boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 4px rgba(200,255,46,.8)'}}>
      <OffthreadVideo src={staticFile(h.src)} startFrom={Math.round(h.clipFrom * 30)}
        volume={(t: number) => 0.8 * interpolate(t, [0, 8, d - 10, d], [0, 1, 1, 0], cl) *
          (h.vo ? interpolate(t, [h.voAt - 6, h.voAt, h.voAt + h.voDur, h.voAt + h.voDur + 9], [1, 0.22, 0.22, 1], cl) : 1)}
        style={{width: '100%', height: '100%', objectFit: 'contain'}} />
    </div>
    {h.label && <div style={{position: 'absolute', left: 60, right: 60, top: 1010, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 700, fontSize: 30, color: C.lime, ...rtl}}>{h.label}</div>}
    {h.sub && <div style={{position: 'absolute', left: 70, right: 70, top: 1090, textAlign: 'center', ...rtl}}>
      <span style={{background: 'rgba(11,16,38,.85)', color: '#fff', fontFamily: 'Cairo', fontWeight: 700, fontSize: 44, lineHeight: 1.6, padding: '4px 18px 8px',
        boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{h.sub}</span></div>}
    {h.vo && <Sequence from={h.voAt} layout="none"><Audio src={staticFile(h.vo)} /></Sequence>}
    {g && <div style={{position: 'absolute', left: 60, right: 60, top: 1590, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: 'rgba(11,16,38,.8)', borderRadius: 16, padding: '8px 26px 12px', border: '1px solid rgba(200,255,46,.35)',
        fontFamily: 'Cairo', fontWeight: 700, fontSize: 46, lineHeight: 1.35, color: '#fff', textAlign: 'center', ...rtl}}>
        {g.words.map((w, k) => <span key={k} style={{color: k === said - 1 ? C.lime : k < said ? '#fff' : 'rgba(255,255,255,.55)'}}>{w.w}{' '}</span>)}
      </div>
    </div>}
  </AbsoluteFill>;
};

// ---- HOOK: the product video fills the frame (blurred copy behind), one big line, then the news ----
const HookCard: React.FC<{h: NonNullable<P['hook']>}> = ({h}) => {
  const f = useCurrentFrame(); const from = Math.round(h.clipFrom * 30);
  const z = interpolate(f, [0, h.dur], [1.0, 1.06]);
  const a = interpolate(f, [2, 12], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
  return <AbsoluteFill style={{background: C.ink}}>
    <OffthreadVideo src={staticFile(h.src)} startFrom={from} muted style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(28px) brightness(.45)', transform: 'scale(1.15)'}} />
    <div style={{position: 'absolute', left: 0, top: 560, width: 1080, height: 608, overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,.7)'}}>
      <OffthreadVideo src={staticFile(h.src)} startFrom={from} volume={(t: number) => interpolate(t, [0, 6, h.dur - 6, h.dur], [0, 1, 1, 0.4], cl)}
        style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})`}} />
    </div>
    <div style={{position: 'absolute', left: 50, right: 50, top: 230, textAlign: 'center', opacity: a, transform: `scale(${0.8 + 0.2 * a})`}}>
      <div style={{fontFamily: 'Safaa', fontSize: 104, color: '#fff', lineHeight: 1.1, textShadow: '0 8px 30px rgba(0,0,0,.7)', ...rtl}}>{h.text}</div>
    </div>
    {h.label && <div style={{position: 'absolute', left: 60, right: 60, top: 1200, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 700, fontSize: 32, color: C.lime, ...rtl}}>{h.label}</div>}
  </AbsoluteFill>;
};

// ---- CTA end card: that episode's thumbnail + name + news count + QR ----
const End: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame(); const e = p.end;
  const a = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
  return <AbsoluteFill>
    <Bg />
    <div style={{position: 'absolute', left: 70, right: 70, top: 170, textAlign: 'center', opacity: a(0), fontFamily: 'Safaa', fontSize: 56, color: '#fff', lineHeight: 1.25, ...rtl}}>{e.line}</div>
    <div style={{position: 'absolute', left: 60, top: 500, width: 960, height: 540, borderRadius: 20, overflow: 'hidden', opacity: a(6),
      transform: `scale(${0.9 + 0.1 * a(6)}) rotate(${-1.2 + 0.3 * Math.sin(f / 40)}deg)`, boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 6px rgba(200,255,46,.9)'}}>
      {e.thumb && <Img src={staticFile(e.thumb)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
    </div>
    <div style={{position: 'absolute', left: 60, right: 60, top: 1090, textAlign: 'center', opacity: a(12), ...rtl}}>
      <div style={{fontFamily: 'Safaa', fontSize: 70, color: '#fff'}}>{e.name}</div>
      <div style={{display: 'inline-block', marginTop: 10, background: C.lime, color: C.ink, fontFamily: 'Safaa', fontSize: 54, padding: '2px 30px 8px',
        clipPath: 'polygon(4% 0, 100% 0, 96% 100%, 0 100%)'}}>{e.count}</div>
    </div>
    <div style={{position: 'absolute', left: 390, top: 1340, background: '#fff', padding: 16, borderRadius: 16, opacity: a(18), transform: `scale(${0.8 + 0.2 * a(18)})`}}>
      {e.qr ? <Img src={staticFile(e.qr)} style={{width: 270, height: 270}} />
        : <div style={{width: 270, height: 270, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Cairo', fontSize: 30, color: C.ink, textAlign: 'center', ...rtl}}>QR الحلقة<br />(بعد الرفع)</div>}
    </div>
  </AbsoluteFill>;
};

export const FatekReel: React.FC<P> = (p) => {
  const hk = p.hook ? p.hook.dur : 0;
  const t0 = hk + p.pre.reduce((s, x) => s + x.dur, 0);
  const tH = t0 + p.dur, tE = tH + p.holds.reduce((s, x) => s + x.dur, 0);
  let tp = hk, th = tH;
  return <AbsoluteFill style={{background: C.ink}}>
  <style>{fatekFontCss}</style>
  {p.hook && <Sequence durationInFrames={p.hook.dur} layout="none">
    <HookCard h={p.hook} />
  </Sequence>}
  {p.hook && <Sequence from={p.hook.dur - 4} durationInFrames={30} layout="none"><Audio src={staticFile('sfx/whoosh_2.wav')} volume={0.35} /></Sequence>}
  {p.pre.map((x, k) => { const from = tp; tp += x.dur; return <Sequence key={'p' + k} from={from} durationInFrames={x.dur} layout="none">
    <Body p={{...p, ...x, notes: []}} />
    <Audio src={staticFile(x.voice)} startFrom={x.vFrom} endAt={x.vFrom + x.dur} />
    <Audio src={staticFile(p.bed)} startFrom={0} volume={0.55} />
  </Sequence>; })}
  <Sequence from={t0} durationInFrames={p.dur} layout="none">
    <Body p={p} />
    <Audio src={staticFile(p.voice)} startFrom={p.vFrom} endAt={p.vFrom + p.dur} />
    <Audio src={staticFile(p.bed)} startFrom={0} volume={0.55} />
  </Sequence>
  {p.holds.map((h, k) => { const from = th; th += h.dur; return <Sequence key={'h' + k} from={from} durationInFrames={h.dur} layout="none"><Hold p={p} h={h} /></Sequence>; })}
  <Sequence from={tE} durationInFrames={p.end.dur} layout="none">
    <End p={p} />
    <Audio src={staticFile(p.music)} startFrom={Math.round(p.musicFrom * 30)} volume={(f) => interpolate(f, [0, 10, p.end.dur - 20, p.end.dur], [0, 0.7, 0.7, 0], cl)} />
  </Sequence>
</AbsoluteFill>;
};
