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
  shots: z.array(z.object({at: z.number(), src: z.string(), thumb: z.boolean().optional(), video: z.boolean().optional(), vfrom: z.number().optional(), rel: z.boolean().optional(),
    full: z.boolean().optional(), label: z.string().optional(), inset: z.boolean().optional()})).optional(),   // ep03 note 3: official video FULL frame + «الفيديو: …» credit
  thumbs: z.array(z.string()).optional(), qr: z.string().optional(), logo: z.string().optional(), calm: z.boolean().optional(),
  logos: z.array(z.object({at: z.number(), src: z.string()})).optional(),             // review_03 note 20: logo on its word
  qrs: z.array(z.object({at: z.number(), src: z.string()})).optional(),               // QR on its word (his film / his reel / his video)
  badges: z.array(z.object({at: z.number(), text: z.string()})).optional(),           // note 5a: «من N أيام»
  ad: z.boolean().optional(),                                                         // note 22: ad sign on the studio screen + ad strip
  date: z.string().optional(), adSignOnly: z.boolean().optional(),              // ep02: ad strip runs at episode level (adStrip)
                                                         // ep02: week date chip on studio shots («اكتب تاريخ النشرة»)
  clips: z.array(z.object({at: z.number(), src: z.string()})).optional(),            // note 1: generated hook clips
  noFace: z.boolean().optional(),                                                     // ep03: hook voice not rendered -> no presenter circle
  per: z.number().optional(), boardTitle: z.string().optional(), clipSrc: z.string().optional(), clipFrom: z.number().optional(), label: z.string().optional(), sub: z.string().optional(), vo: z.string().optional(), voAt: z.number().optional(), voDur: z.number().optional(),   // ep03 'watch' hold (+ presenter voice over)
                                                         // ep03 'winners': frames per film
  films: z.array(z.object({src: z.string(), qr: z.string(), title: z.string(), place: z.string(), prize: z.string(), lost: z.boolean().optional(),
    country: z.string().optional(), handle: z.string()})).optional()});
export const episodeSchema = z.object({presenter: z.string().default('projects/fatek/ep01/presenter.mp4'),
  voice: z.string().default('projects/fatek/ep01/voice.wav'), bed: z.string().default('projects/fatek/bed_A.wav'),
  segs: z.array(seg).default([]), total: z.number().default(300), still: z.boolean().default(false), week: z.string().default('EP 01 · 2026'), adStrip: z.number().default(-1),
  caps: z.array(z.object({from_: z.number(), to: z.number(), top: z.boolean().optional(),
    words: z.array(z.object({t: z.number(), w: z.string()}))})).default([])});        // note 4: captions = the SCRIPT on word times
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

// logo tag (white pill so dark logos read on navy), pops on its word and stays ~3 s or until the next one
const LogoTag: React.FC<{f: number; list?: {at: number; src: string}[]; x: number; y: number; w: number; h: number}> = ({f, list, x, y, w, h}) => {
  const cur = (list || []).filter(l => f >= l.at && f < l.at + 100).pop();
  if (!cur) return null;
  const p = interpolate(f, [cur.at, cur.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
  const o = interpolate(f, [cur.at + 88, cur.at + 100], [1, 0], cl);
  return <div style={{position: 'absolute', left: x, top: y, width: w, height: h, display: 'flex', alignItems: 'center', justifyContent: 'center',
    background: '#fff', borderRadius: 18, boxShadow: '0 14px 30px rgba(0,0,0,.45), 0 0 0 4px rgba(200,255,46,.85)', opacity: p * o,
    transform: `scale(${0.7 + 0.3 * p}) rotate(${(1 - p) * -6}deg)`}}>
    <Img src={staticFile(cur.src)} style={{maxWidth: w - 36, maxHeight: h - 30, objectFit: 'contain'}} />
  </div>;
};
const Badge: React.FC<{f: number; list?: {at: number; text: string}[]; x: number; y: number}> = ({f, list, x, y}) => {
  const cur = (list || []).filter(b => f >= b.at && f < b.at + 150).pop();
  if (!cur) return null;
  const p = interpolate(f, [cur.at, cur.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
  const o = interpolate(f, [cur.at + 138, cur.at + 150], [1, 0], cl);
  return <div style={{position: 'absolute', left: x, top: y, background: C.lime, color: C.ink, fontFamily: 'Safaa', fontSize: 32, lineHeight: 1.2, padding: '1px 16px 4px',
    clipPath: 'polygon(4% 0, 100% 0, 96% 100%, 0 100%)', opacity: p * o, transform: `translateY(${(1 - p) * -20}px)`, whiteSpace: 'nowrap', ...rtl}}>{cur.text}</div>;
};
// «مساحة إعلانية» sign on the studio's big screen (top of the glass, clear of the cartoon's head)
const AdScreen: React.FC<{f: number}> = ({f}) => {
  const p = interpolate(f, [6, 18], [0, 1], cl); const glow = 0.85 + 0.15 * Math.sin(f * 0.12);
  return <div style={{position: 'absolute', left: 380, width: 1160, top: 70, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8, opacity: p * glow}}>
    <div style={{border: `3px solid ${C.lime}`, padding: '8px 40px 14px', position: 'relative', boxShadow: '0 0 30px rgba(200,255,46,.25)', background: 'rgba(11,16,38,.35)'}}>
      <span style={{fontFamily: 'Safaa', fontSize: 64, color: '#fff', lineHeight: 1, textShadow: '0 0 24px rgba(120,160,255,.55)', ...rtl}}>مساحة إعلانية</span>
      <div style={{position: 'absolute', left: -3, top: -26, background: C.lime, color: C.ink, font: '700 16px Consolas, monospace', padding: '2px 8px'}}>AD_SLOT</div>
    </div>
    <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 18, letterSpacing: 7, color: C.lime}}>YOUR BRAND HERE</span>
  </div>;
};
// captions from the SCRIPT (exact words), short groups, current word lime; bottom band, or top when a strip uses the bottom
const Captions: React.FC<{caps: {from_: number; to: number; top?: boolean; words: {t: number; w: string}[]}[]}> = ({caps}) => {
  const f = useCurrentFrame();
  const g = caps.find(c => f >= c.from_ && f < c.to);
  if (!g) return null;
  const p = interpolate(f, [g.from_, g.from_ + 4], [0, 1], cl);
  const said = g.words.filter(x => f >= x.t).length;
  return <div style={{position: 'absolute', left: 0, right: 0, top: g.top ? 884 : 972, display: 'flex', justifyContent: 'center', opacity: p}}>
    <div style={{background: 'rgba(11,16,38,.78)', borderRadius: 14, padding: '6px 22px 10px', border: '1px solid rgba(200,255,46,.35)', maxWidth: 1500,
      fontFamily: 'Cairo', fontWeight: 700, fontSize: 36, lineHeight: 1.3, color: '#fff', textAlign: 'center', whiteSpace: 'nowrap', ...rtl}}>
      {g.words.map((w, k) => <span key={k} style={{color: k === said - 1 ? C.lime : k < said ? '#fff' : 'rgba(255,255,255,.55)'}}>{w.w}{' '}</span>)}
    </div>
  </div>;
};

// ---- HOOK: big readable lines in the middle (first 3 s rule), presenter circle ----
const Hook: React.FC<{s: Seg; presenter: string; still: boolean}> = ({s, presenter, still}) => {
  const f = useCurrentFrame(); const L = s.lines || [];
  const cur = L.filter(l => f >= l.at - 4).pop();
  const i = cur ? L.indexOf(cur) : -1;
  const p = cur ? interpolate(f, [cur.at - 4, cur.at + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))}) : 0;
  const clip = (s.clips || []).filter(c => f >= c.at).pop() || (s.clips || [])[0];
  const small = !!(s.clips && s.clips.length);                         // note 1: generated clip fills the frame, title smaller at the TOP
  return <AbsoluteFill>
    <BoardBg />
    {clip && <Sequence from={clip.at} layout="none"><OffthreadVideo src={staticFile(clip.src)} muted style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover'}} /></Sequence>}
    {cur && <div style={{position: 'absolute', left: 120, right: 120, top: small ? 60 : 330, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: `url(${PAPER})`, clipPath: tornPoly(77 + i * 31, 2.2, 40), padding: small ? '18px 46px 26px' : '34px 70px 44px', transform: `scale(${(0.6 + 0.4 * p) * (1 + 0.025 * Math.min(f - (cur.at - 4), 120) / 120)}) rotate(${(i % 2 ? 1.5 : -1.5) * (2 - p) + 0.4 * Math.sin(f / 20)}deg) translateY(${3 * Math.sin(f / 15)}px)`, opacity: p,
        boxShadow: '0 30px 60px rgba(0,0,0,.55)'}}>
        <span style={{fontFamily: 'Safaa', fontSize: small ? 58 : 92, color: C.ink, lineHeight: 1.25, textAlign: 'center', display: 'block', whiteSpace: small ? 'nowrap' : 'normal', ...rtl}}>{cur.text}</span>
      </div>
    </div>}
    {!s.noFace && <Circle src={presenter} vFrom={s.vFrom || 0} cx={1640} cy={798} r={125} still={still} />}
  </AbsoluteFill>;
};

// week date chip (top-right corner of the studio, clear of the ad sign + logo tag)
const DateChip: React.FC<{text?: string}> = ({text}) => {
  const f = useCurrentFrame();
  if (!text) return null;
  const p = interpolate(f, [2, 12], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  return <div style={{position: 'absolute', right: 60, top: 34, display: 'flex', alignItems: 'center', gap: 10, opacity: p, transform: `translateY(${(1 - p) * -14}px)`,
    background: 'rgba(11,16,38,.82)', borderBottom: `3px solid ${C.lime}`, padding: '4px 16px 7px', borderRadius: 6}}>
    <span style={{fontFamily: 'Cairo', fontWeight: 700, fontSize: 24, color: '#fff', whiteSpace: 'nowrap', ...rtl}}>{text}</span>
    <div style={{width: 10, height: 10, borderRadius: 5, background: C.lime}} />
  </div>;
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
    {item && <LogoTag f={f} list={s.logos} x={830} y={96} w={260} h={120} />}
    {item && <Badge f={f} list={s.badges} x={420} y={110} />}
    {s.ad && <AdScreen f={f} />}
    <DateChip text={s.date} />
    {s.ad && !s.adSignOnly && <Sequence from={60} durationInFrames={210} layout="none"><FatekTicker bg={false} ad /></Sequence>}
    {s.ticker && <Sequence from={30} durationInFrames={210} layout="none"><FatekTicker bg={false} ad={false} /></Sequence>}
  </AbsoluteFill>;
};

// the latest fact card ON the full-frame video (top-right, clear of the credit top-left, the circle and the captions)
const FactOver: React.FC<{fact: {at: number; big: string; small?: string}; f: number}> = ({fact, f}) => {
  const p = interpolate(f, [fact.at, fact.at + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
  return <div style={{position: 'absolute', right: 96, top: 110, maxWidth: 640, background: 'rgba(11,16,38,.86)', borderRight: `6px solid ${C.lime}`, borderRadius: 8,
    padding: '10px 22px 14px', opacity: p, transform: `translateX(${(1 - p) * 40}px)`, boxShadow: '0 16px 40px rgba(0,0,0,.5)', ...rtl}}>
    <div style={{fontFamily: 'Safaa', fontSize: 46, color: '#fff', lineHeight: 1.25}}>{fact.big}</div>
    {fact.small && <div style={{fontFamily: 'Cairo', fontSize: 26, color: C.lime, lineHeight: 1.3}}>{fact.small}</div>}
  </div>;
};
// «الفيديو: …» credit, top-left (clear of the circle bottom-right and the captions)
const Credit: React.FC<{text: string; right?: boolean}> = ({text, right}) => <div style={{position: 'absolute', ...(right ? {right: 96, top: 60} : {left: 96, top: 120}),
  background: 'rgba(11,16,38,.82)', borderRight: `4px solid ${C.lime}`,
  padding: '3px 14px 6px', fontFamily: 'Cairo', fontWeight: 700, fontSize: 24, color: '#fff', borderRadius: 4, ...rtl}}>{text}</div>;
// ---- HOLD (ep03 note 3 «مشوفتش حاجة»): a few seconds of the product's own video with ITS sound, no voice ----
const Hold: React.FC<{s: Seg}> = ({s}) => {
  const f = useCurrentFrame(); const d = s.dur;
  const p = interpolate(f, [d - 6, d], [1, 0], cl);                     // starts on a cut (a fade from dark flashed after a bright board)
  return <AbsoluteFill style={{background: C.ink}}>
    <OffthreadVideo src={staticFile(s.clipSrc || '')} startFrom={Math.round((s.clipFrom || 0) * 30)}
      volume={(t: number) => 0.8 * interpolate(t, [0, 8, d - 10, d], [0, 1, 1, 0], cl) *
        (s.vo ? interpolate(t, [(s.voAt || 0) - 6, s.voAt || 0, (s.voAt || 0) + (s.voDur || 0), (s.voAt || 0) + (s.voDur || 0) + 9], [1, 0.22, 0.22, 1], cl) : 1)}
      style={{width: '100%', height: '100%', objectFit: 'contain', opacity: p}} />
    {s.vo && <Sequence from={s.voAt || 0} layout="none"><Audio src={staticFile(s.vo)} /></Sequence>}
    {s.label && <Credit text={s.label} right />}
    {s.sub && <div style={{position: 'absolute', left: 260, right: 260, bottom: 235, textAlign: 'center', ...rtl}}>
      <span style={{background: 'rgba(11,16,38,.85)', color: '#fff', fontFamily: 'Cairo', fontWeight: 700, fontSize: 40, lineHeight: 1.6, padding: '4px 18px 8px',
        boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{s.sub}</span></div>}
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
  const prevFull = ci > 0 && !!shots[ci - 1].full && !!shots[ci - 1].video;   // coming back from a full-frame video: no fade from faint (flicker)
  const swap = prevFull ? 1 : interpolate(since, [0, 9], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const zoom = 1;                                                       // no zoom: pictures always whole (Aly note 5)
  const facts = (s.facts || []).filter(x => f >= x.at);
  const shown = facts.slice(-3);                                       // max 3 cards (column ends above the circle): older ones slide out (no crowding)
  const titleP = interpolate(f, [head, head + 10], [0, 1], cl);
  if (cur && cur.full && cur.video) {                                   // ep03 note 2/3: the product's own video fills the frame, circle stays
    const p = 1;                                                        // Aly 2026-12-12 «FLICKER»: a fade-in from empty = a flash of the bare board -> hard cut
    return <AbsoluteFill style={{background: C.ink}}>
      {cur.inset && <BoardBg />}
      <Sequence from={(cur.rel ? Math.max(cur.at, head) - head : 0) - Math.round((cur.vfrom || 0) * 30)} layout="none"><OffthreadVideo src={staticFile(cur.src)} muted
        style={cur.inset   // inset: the video's own name/headline bar ends above our captions (FOX 32, House floor)
          ? {position: 'absolute', left: 144, top: 40, width: 1632, height: 918, borderRadius: 14, boxShadow: '0 0 0 4px rgba(43,75,255,.6)', objectFit: 'contain', background: C.ink, opacity: p}
          : {width: '100%', height: '100%', objectFit: 'contain', background: C.ink, opacity: p}} /></Sequence>
      {cur.label && <Credit text={cur.label} />}
      {facts.length > 0 && <FactOver fact={facts[facts.length - 1]} f={f} />}
      <Badge f={f} list={(s.badges || []).filter(b => b.at >= head)} x={110} y={60} />
      <Circle src={presenter} vFrom={(s.vFrom || 0) + head} cx={1640} cy={798} r={125} still={still} />
    </AbsoluteFill>;
  }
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
      {/* rel (vclip:) = clip time vfrom ON its word; Board's own frame 0 = item frame head */}
      {cur.video ? <Sequence from={(cur.rel ? Math.max(cur.at, head) - head : 0) - Math.round((cur.vfrom || 0) * 30)} layout="none"><OffthreadVideo src={staticFile(cur.src)} muted
          style={{width: '100%', height: '100%', objectFit: 'contain', background: C.ink}} /></Sequence>
        : <Img src={staticFile(cur.src)} style={{width: '100%', height: '100%', objectFit: 'contain', background: cur.thumb ? C.ink : '#fff', objectPosition: 'center',
        transform: `scale(${zoom})`, transformOrigin: cur.thumb ? '50% 50%' : '50% 45%'}} />}
      {cur.label && <div style={{position: 'absolute', right: 12, top: 12, background: 'rgba(11,16,38,.8)', color: '#fff', fontFamily: 'Cairo', fontSize: 20,
        padding: '2px 12px 4px', borderRadius: 6, ...rtl}}>{cur.label}</div>}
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
    {(() => { const q = (s.qrs || []).filter(x => f >= x.at).pop(); return q && <div style={{position: 'absolute', left: 1240, top: 712, background: '#fff', padding: 10, borderRadius: 10,
      opacity: interpolate(f, [q.at, q.at + 8], [0, 1], cl)}}><Img src={staticFile(q.src)} style={{width: 120, height: 120}} /></div>; })()}
    {!(s.qrs || []).some(x => f >= x.at) && <LogoTag f={f} list={(s.logos || []).filter(l => l.at >= head)} x={1236} y={700} w={256} h={150} />}
    <Badge f={f} list={(s.badges || []).filter(b => b.at >= head)} x={110} y={138} />
    <Circle src={presenter} vFrom={(s.vFrom || 0) + head} cx={1640} cy={798} r={125} still={still} />
  </AbsoluteFill>;
};

// ---- WINNERS (ep03, Aly: «مقطع من كل فيديو كسب + QR + البلد»): one contest film per `per` frames, its own sound low ----
const Winners: React.FC<{s: Seg}> = ({s}) => {
  const f = useCurrentFrame(); const per = s.per || 180; const films = s.films || [];
  const i = Math.min(films.length - 1, Math.floor(f / per)); const w = films[i]; const lf = f - i * per;
  if (!w) return null;
  const inP = interpolate(lf, [0, 10], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const outP = interpolate(lf, [per - 8, per], [1, 0], cl);
  const titleP = interpolate(f, [0, 12], [0, 1], cl);
  const ltr = {direction: 'ltr' as const, unicodeBidi: 'isolate' as const};
  return <AbsoluteFill>
    <BoardBg />
    <div style={{position: 'absolute', right: 96, left: 96, top: 66, display: 'flex', alignItems: 'center', gap: 18, flexDirection: 'row-reverse', opacity: titleP}}>
      <div style={{background: C.lime, color: C.ink, fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40, padding: '4px 16px', lineHeight: 1.1,
        clipPath: 'polygon(6% 0, 100% 0, 94% 100%, 0 100%)', ...ltr}}>{String(i + 1).padStart(2, '0')}/{films.length}</div>
      <span style={{fontFamily: 'Safaa', fontSize: 56, color: '#fff', ...rtl}}>{s.boardTitle || 'الأفلام الكسبانة في Higgsfield Talent Contest'}</span>
    </div>
    <div style={{position: 'absolute', right: 96, top: 140, fontFamily: 'Cairo', fontSize: 22, color: C.lime, opacity: titleP * .9, ...rtl}}>المصدر: higgsfield.ai · امسح الـ QR وشوف الفيلم كامل</div>
    {films.map((x, k) => <Sequence key={k} from={k * per} durationInFrames={per} layout="none">
      <Audio src={staticFile(x.src)} volume={(t: number) => 0.45 * interpolate(t, [0, 8, per - 10, per], [0, 1, 1, 0], cl)} />
    </Sequence>)}
    <div style={{position: 'absolute', left: 110, top: 200, width: 1056, height: 704, borderRadius: 16, overflow: 'hidden', background: C.ink,
      boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 4px rgba(43,75,255,.6)', opacity: inP * outP, transform: `translateX(${(1 - inP) * -60}px)`}}>
      <Sequence from={i * per} durationInFrames={per} layout="none"><OffthreadVideo key={w.src} src={staticFile(w.src)} muted
        style={{width: '100%', height: '100%', objectFit: 'contain', background: C.ink}} /></Sequence>
    </div>
    <div style={{position: 'absolute', left: 1230, width: 594, top: 200, opacity: inP * outP, transform: `translateX(${(1 - inP) * 80}px)`}}>
      <div style={{background: `url(${PAPER})`, clipPath: tornPoly(i * 13 + 5, 1.6, 30), padding: '16px 28px 22px', boxShadow: '0 14px 30px rgba(0,0,0,.45)', textAlign: 'right', ...rtl}}>
        <div style={{fontFamily: 'Safaa', fontSize: 40, color: C.ink, lineHeight: 1.15}}>{w.place}</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: w.title.length > 24 ? 30 : 38, color: C.ink, lineHeight: 1.15, marginTop: 8, textAlign: 'left', ...ltr}}>{w.title}</div>
        {w.lost ? <div style={{fontFamily: 'Safaa', fontSize: 50, color: '#c0392b', marginTop: 8, lineHeight: 1.15}}>{w.prize}</div>
          : <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 52, color: '#1f8a3a', marginTop: 8, textAlign: 'left', ...ltr}}>{w.prize}</div>}
        <div style={{fontFamily: 'Cairo', fontWeight: 700, fontSize: 26, color: '#33406b', marginTop: 6}}>{w.country ? `البلد: ${w.country}` : 'البلد: مش مكتوب في البروفايل'}</div>
        <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 22, color: '#33406b', marginTop: 2, textAlign: 'left', ...ltr}}>@{w.handle}</div>
      </div>
    </div>
    <div style={{position: 'absolute', left: 1236, top: 672, display: 'flex', alignItems: 'center', gap: 18, opacity: inP * outP}}>
      <div style={{background: '#fff', padding: 8, borderRadius: 10}}><Img src={staticFile(w.qr)} style={{width: 170, height: 170, display: 'block'}} /></div>
      <span style={{fontFamily: 'Safaa', fontSize: 36, color: '#fff', lineHeight: 1.2, ...rtl}}>شوف الفيلم<br />كامل</span>
    </div>
    <div style={{position: 'absolute', left: 110, top: 922, display: 'flex', gap: 8}}>
      {films.map((_, k) => <div key={k} style={{width: 44, height: 8, borderRadius: 4, background: k === i ? C.lime : k < i ? 'rgba(200,255,46,.4)' : 'rgba(255,255,255,.18)'}} />)}
    </div>
  </AbsoluteFill>;
};

const Item: React.FC<{s: Seg; presenter: string; still: boolean}> = ({s, presenter, still}) => <>
  <Sequence durationInFrames={s.head} layout="none"><Studio s={s} presenter={presenter} still={still} item /></Sequence>
  <Sequence from={s.head} layout="none"><Board s={s} presenter={presenter} still={still} /></Sequence>
</>;

export const FatekEpisode: React.FC<z.infer<typeof episodeSchema>> = ({presenter, voice, bed, segs, still, caps, week, adStrip}) => {
  return <AbsoluteFill style={{background: C.ink}}>
    <style>{fatekFontCss}</style>
    {segs.map((s, i) => <Sequence key={i} from={s.from_} durationInFrames={s.dur} layout="none">
      {s.kind === 'hook' && <Hook s={s} presenter={presenter} still={still} />}
      {s.kind === 'intro' && <OffthreadVideo src={staticFile('projects/fatek/ep01/intro_v13.mp4')} style={{width: '100%', height: '100%'}} />}
      {s.kind === 'open' && <AbsoluteFill><OffthreadVideo src={staticFile('projects/fatek/open_line.mp4')} style={{width: '100%', height: '100%'}} /><DateChip text={s.date} /></AbsoluteFill>}
      {s.kind === 'sting' && <OffthreadVideo src={staticFile('projects/fatek/ep01/sting_v12.mp4')} style={{width: '100%', height: '100%'}} />}
      {s.kind === 'studio' && <Studio s={s} presenter={presenter} still={still} />}
      {s.kind === 'item' && <Item s={s} presenter={presenter} still={still} />}
      {s.kind === 'winners' && <Winners s={s} />}
      {s.kind === 'hold' && <Hold s={s} />}
      {s.kind === 'outro' && <FatekOutro week={week} sound music="projects/fatek/theme_v4a.mp3" musicFrom={21.04} />}
      {['hook', 'studio', 'item'].includes(s.kind) && <>
        <Audio src={staticFile(voice)} startFrom={s.vFrom || 0} />
        {s.kind === 'item' && <Audio src={staticFile(bed)} startFrom={(i * 397) % 2400} volume={0.55} />}
      </>}
    </Sequence>)}
    {adStrip >= 0 && <Sequence from={adStrip} durationInFrames={210} layout="none"><FatekTicker bg={false} ad /></Sequence>}
    <Captions caps={caps} />
  </AbsoluteFill>;
};
