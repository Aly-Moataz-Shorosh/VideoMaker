// Shorts v2 (Aly's shorts review 2026-11-28, review_shorts_notes.md): «show better than text».
// Hand-authored vertical scenes (work/scripts/shorts2_*.py): mind maps that GROW and stay (one picture, the camera pans down a tall
// canvas instead of cards popping in/out), icons/pictures/clips with a SMALL white label under them (no pill), small numbers, a step row
// in ONE line, a red AI stamp, before -> after rows, the talking twin in a circle that stays the whole short, or the twin full frame
// under a dark layer (note 27). Times in props are OUTPUT seconds. Overlap = 0 is checked by the props builder.
import React from 'react';
import {AbsoluteFill, Easing, Img, Loop, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {fontCss} from '../blocks/theme';
import {E, stickerBorder} from '../enta/kit';
import {enter} from '../blocks/anim';
import {Rtl} from './V4';

const gold = '#E9B949', ink = '#F3EEDF', navy = '#0B1430', red = '#E0352B', green = '#4CD37A';
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const S = (p?: string) => (p ? staticFile(p) : '');

const item = z.record(z.string(), z.any());
export const vshort2Schema = z.object({
  fps: z.number().default(25), duration: z.number().default(10), title: z.string().default(''),
  bg: z.string().default('stars'), bgVideo: z.string().optional(), bgSkip: z.number().optional(), dim: z.number().default(0.55),
  face: z.object({x: z.number(), y: z.number(), r: z.number(), fx: z.number().default(0.53), fy: z.number().default(0.3), zoom: z.number().default(2.4), ar: z.number().default(9 / 16),
    bz: z.number().optional(),
    segs: z.array(z.object({src: z.string().optional(), img: z.string().optional(), from: z.number(), dur: z.number(), skip: z.number().default(0), fx: z.number().optional(), fy: z.number().optional(), ar: z.number().optional()}))}).optional(),
  cam: z.array(z.array(z.number())).default([]),
  items: z.array(item).default([]),
  words: z.array(z.object({a: z.number(), b: z.number(), w: z.string()})).default([]),
  capTop: z.number().default(1480),
  end: z.object({from: z.number(), thumb: z.string(), qr: z.string().optional(), line1: z.string(), line2: z.string()}).optional(),
});
type P = z.infer<typeof vshort2Schema>;
type It = Record<string, any>;

// ---------- background ----------
const VStars: React.FC = () => {
  const f = useCurrentFrame();
  const Wd = 13 * 92, drift = f * 0.22;
  const st: React.ReactNode[] = [];
  for (let r = 0; r < 25; r++) for (let c = 0; c < 13; c++) {
    const k = r * 13 + c, x = (((c * 92 + (r % 2) * 46 + drift) % Wd) + Wd) % Wd - 70, y = r * 80 - 20, s = 1 + ((r * 7 + c) % 3) * 0.12;
    st.push(<g key={k} transform={`translate(${x},${y}) rotate(${(k * 37) % 72}) scale(${s})`} opacity={0.22 + 0.15 * Math.sin(f / 40 + k)}>
      {[0, 72, 144, 216, 288].map((q) => <line key={q} x1={0} y1={0} x2={0} y2={-9} stroke={gold} strokeWidth={1.8} strokeLinecap="round" transform={`rotate(${q})`} />)}</g>);
  }
  return (
    <AbsoluteFill style={{background: `radial-gradient(120% 70% at 50% 40%, #16245a 0%, ${navy} 55%, #050815 100%)`, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>{st}</svg>
    </AbsoluteFill>
  );
};

// ---------- timing ----------
const useVis = (d: It) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const a = Math.round((d.at ?? 0) * fps), o = d.out != null ? Math.round(d.out * fps) : 1e9;
  const p = enter(f, fps, a), fade = interpolate(f, [o - 8, o], [1, 0], clamp);
  return {f, fps, a, o, p, op: f < a ? 0 : Math.min(1, p * 1.6) * fade, show: f >= a - 1 && f < o};
};

const Label: React.FC<{text?: string; w?: number; size?: number; color?: string}> = ({text, w, size = 30, color = ink}) => text ? (
  <div style={{marginTop: 10, maxWidth: w ? Math.max(w, 220) : 420, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 800, fontSize: size, lineHeight: 1.25,
    color, textShadow: '0 2px 8px rgba(0,0,0,.9)', direction: /[؀-ۿ]/.test(text) ? 'rtl' : 'ltr', unicodeBidi: 'isolate'}}><Rtl text={text} hi={gold} /></div>) : null;   // v3 note 67: Arabic label = RTL even when it starts with an English word

// a picture or a clip with a thin white border + small label under it
const Card: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, p, op, show} = useVis(d);
  if (!show) return null;
  const w = d.w ?? 420, h = d.h ?? Math.round(w / (d.ar ?? 16 / 9));
  const vid = /\.(mp4|webm|mov)$/i.test(d.src);
  const len = d.len ? Math.max(1, Math.round(d.len * fps)) : 0;
  const media = vid ? (
    <Sequence from={a} layout="none">
      {len ? <Loop durationInFrames={len} layout="none"><OffthreadVideo src={S(d.src)} muted startFrom={Math.round((d.skip ?? 0) * fps)} playbackRate={d.rate ?? 1}
        style={{width: '100%', height: '100%', objectFit: d.fit ?? 'cover', objectPosition: d.pos ?? '50% 50%'}} /></Loop>
        : <OffthreadVideo src={S(d.src)} muted startFrom={Math.round((d.skip ?? 0) * fps)} playbackRate={d.rate ?? 1}
        style={{width: '100%', height: '100%', objectFit: d.fit ?? 'cover', objectPosition: d.pos ?? '50% 50%'}} />}
    </Sequence>) : <Img src={S(d.src)} style={{width: '100%', height: '100%', objectFit: d.fit ?? 'cover', objectPosition: d.pos ?? '50% 50%'}} />;
  const zoom = d.kb ? interpolate(f, [a, a + (d.kb * fps)], [1, 1.08], clamp) : 1;
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y - h / 2, width: w, display: 'flex', flexDirection: 'column', alignItems: 'center',
      opacity: d.full ? 1 : op * (d.dimAt != null && f >= d.dimAt * fps ? 0.35 : 1), transform: d.full ? 'none' : `translateY(${(1 - Math.min(1, p)) * 30}px) scale(${0.85 + 0.15 * Math.min(1, p)})`}}>
      <div style={{width: w, height: h, borderRadius: d.full ? 0 : d.round ? '50%' : 16, overflow: 'hidden', border: d.full ? 'none' : `${d.bw ?? 5}px solid ${d.border ?? E.white}`,
        boxShadow: d.full ? 'none' : d.glow ? `0 0 0 4px ${gold}, 0 0 34px ${gold}` : '0 16px 34px rgba(0,0,0,.55)', background: '#0b0f1c', position: 'relative'}}>
        <div style={{width: '100%', height: '100%', transform: `scale(${zoom * (d.zs ?? 1)})`, transformOrigin: d.zo ?? '50% 50%'}}>{media}</div>
        {d.badge ? <div style={{position: 'absolute', top: 10, right: 10, background: d.badge === '✓' ? green : d.badge === '✗' ? red : gold, color: '#fff',
          fontFamily: 'Montserrat', fontWeight: 900, fontSize: 30, width: 50, height: 50, borderRadius: 25, display: 'flex', alignItems: 'center', justifyContent: 'center',
          boxShadow: '0 4px 12px rgba(0,0,0,.5)'}}>{d.badge}</div> : null}
        {d.dur ? <div style={{position: 'absolute', bottom: 10, right: 10, background: 'rgba(0,0,0,.85)', color: '#fff', fontFamily: 'Montserrat', fontWeight: 800,
          fontSize: d.durSize ?? 26, padding: '2px 10px', borderRadius: 8}}>{d.dur}</div> : null}
      </div>
      <Label text={d.label} w={w} size={d.ls} color={d.lc} />
    </div>
  );
};

// an icon (Fluent emoji) or a tool logo with a small label under it
const Icon: React.FC<{d: It}> = ({d}) => {
  const {f, fps, p, op, show} = useVis(d);
  if (!show) return null;
  const s = d.size ?? 110;
  const hid = d.sil != null && f < d.sil * fps, rk = d.sil != null ? interpolate(f, [d.sil * fps, d.sil * fps + 8], [0, 1], clamp) : 1;
  const bob = d.bob ? Math.sin(f / 9) * 5 : 0;
  return (
    <div style={{position: 'absolute', left: d.x - 200, top: d.y - s / 2, width: 400, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: op * (d.dim ? 0.35 : 1),
      transform: `translateY(${bob}px) scale(${(0.5 + 0.5 * Math.min(1.08, p)) * (d.sil != null ? 0.92 + 0.08 * rk + 0.1 * Math.sin(Math.PI * rk) : 1)})`}}>
      <div style={{width: s, height: s, borderRadius: d.logo ? s * 0.22 : 0, background: d.logo && !d.bare ? E.white : 'transparent', display: 'flex', alignItems: 'center',
        justifyContent: 'center', boxShadow: d.logo && !d.bare ? '0 10px 24px rgba(0,0,0,.45)' : 'none',
        filter: hid ? 'brightness(0) drop-shadow(0 0 2px rgba(233,185,73,.55))' : d.emo ? 'drop-shadow(0 8px 14px rgba(0,0,0,.5))' : 'none', opacity: hid ? 0.75 : 1}}>
        <Img src={d.emo ? staticFile(`fluent/${d.emo}.png`) : S(d.logo)} style={{width: d.logo && !d.bare ? s * 0.72 : s, height: d.logo && !d.bare ? s * 0.72 : s, objectFit: 'contain'}} />
      </div>
      {hid ? <div style={{marginTop: 10, fontFamily: 'Montserrat', fontWeight: 900, fontSize: (d.ls ?? 30) * 1.1, color: gold, opacity: 0.8}}>?</div>
        : <div style={{opacity: rk}}><Label text={d.label} size={d.ls} color={d.lc} /></div>}
    </div>
  );
};

// the small centre of a mind map: a paper pill (the one place with a background)
const Hub: React.FC<{d: It}> = ({d}) => {
  const {p, op, show} = useVis(d);
  if (!show) return null;
  return (
    <div style={{position: 'absolute', left: d.x, top: d.y, transform: `translate(-50%,-50%) scale(${0.6 + 0.4 * Math.min(1.05, p)})`, opacity: op * (d.dim ? 0.4 : 1),
      display: 'flex', alignItems: 'center', gap: 14, background: d.bgc ?? E.paper, color: E.ink, borderRadius: 18, padding: '10px 26px', ...stickerBorder(5),
      fontFamily: 'Cairo', fontWeight: 900, fontSize: d.size ?? 40, whiteSpace: 'nowrap', direction: 'rtl'}}>
      {d.emo ? <Img src={staticFile(`fluent/${d.emo}.png`)} style={{width: (d.size ?? 40) * 1.3, height: (d.size ?? 40) * 1.3}} /> : null}
      {d.logo ? <Img src={S(d.logo)} style={{width: (d.size ?? 40) * 1.2, height: (d.size ?? 40) * 1.2, objectFit: 'contain'}} /> : null}
      <Rtl text={d.text} hi={E.orange} />
    </div>
  );
};

// a line that draws itself (mind-map branch or arrow)
const Link: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, op, show} = useVis(d);
  if (!show) return null;
  const L = Math.hypot(d.x2 - d.x1, d.y2 - d.y1), k = interpolate(f, [a, a + 12], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const ang = Math.atan2(d.y2 - d.y1, d.x2 - d.x1), c = d.color ?? gold, ex = d.x1 + (d.x2 - d.x1) * k, ey = d.y1 + (d.y2 - d.y1) * k;
  const flow = d.flow ? (f - a) * 2.2 : 0;
  return (
    <svg width={1080} height={8000} style={{position: 'absolute', left: 0, top: 0, opacity: op * (d.op ?? 1), overflow: 'visible'}}>
      <line x1={d.x1} y1={d.y1} x2={ex} y2={ey} stroke={c} strokeWidth={d.sw ?? 5} strokeLinecap="round" strokeDasharray={d.dash ? '14 12' : undefined}
        strokeDashoffset={-flow} />
      {d.arrow && k > 0.9 ? <polygon points="0,0 -26,-14 -26,14" fill={c} transform={`translate(${d.x2},${d.y2}) rotate(${(ang * 180) / Math.PI})`} /> : null}
      {d.dot ? <circle cx={d.x1} cy={d.y1} r={9} fill={c} /> : null}
      {L < 0 ? null : null}
    </svg>
  );
};

// red rubber stamp that slams in
const Stamp: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, op, show} = useVis(d);
  if (!show) return null;
  const ar = /[؀-ۿ]/.test(d.text ?? '');   // Arabic stamp text: Cairo, one line, right-to-left (v3: «ده كله AI.. صوت وصورة»)
  const k = interpolate(f, [a, a + 6], [2.4, 1], {...clamp, easing: Easing.in(Easing.cubic)}), shake = f < a + 10 ? Math.sin((f - a) * 2.5) * (10 - (f - a)) : 0;
  return (
    <div style={{position: 'absolute', left: d.x, top: d.y, transform: `translate(-50%,-50%) translate(${shake}px,0) rotate(${d.rot ?? -12}deg) scale(${k})`, opacity: op * 0.95,
      border: `12px solid ${red}`, borderRadius: 26, padding: ar ? '10px 34px' : '6px 46px', color: red, fontFamily: ar ? 'Cairo' : 'Montserrat', fontWeight: 900, fontSize: d.size ?? 150,
      letterSpacing: ar ? 0 : 6, whiteSpace: 'nowrap', direction: ar ? 'rtl' : 'ltr', width: 'max-content',
      background: 'rgba(224,53,43,.08)', textShadow: '0 0 1px rgba(0,0,0,.3)', boxShadow: `inset 0 0 0 4px rgba(224,53,43,.35)`, mixBlendMode: 'normal', lineHeight: ar ? 1.25 : 1}}>
      {ar ? <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
        {String(d.text).split('|').map((ln: string, i: number) => <div key={i} style={{whiteSpace: 'nowrap', direction: 'rtl', unicodeBidi: 'plaintext', lineHeight: 1.35,
          fontSize: i ? (d.size ?? 150) * 0.72 : d.size ?? 150}}>{ln}</div>)}</div> : (d.text ?? 'AI')}
    </div>
  );
};

// numbered badge (small)
const Num: React.FC<{d: It}> = ({d}) => {
  const {p, op, show} = useVis(d);
  if (!show) return null;
  const s = d.size ?? 62;
  return (
    <div style={{position: 'absolute', left: d.x - s / 2, top: d.y - s / 2, width: s, height: s, borderRadius: s / 2, background: d.bgc ?? gold, color: E.ink,
      fontFamily: 'Montserrat', fontWeight: 900, fontSize: s * 0.52, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: op,
      transform: `scale(${0.5 + 0.5 * Math.min(1.1, p)})`, boxShadow: '0 6px 16px rgba(0,0,0,.5)', border: `4px solid ${E.white}`}}>{d.n}</div>
  );
};

// steps in ONE row: done = ✓ green, current = gold and a bit bigger
const Steps: React.FC<{d: It}> = ({d}) => {
  const {f, fps, op, show} = useVis(d);
  if (!show) return null;
  const t = f / fps, n = d.n ?? 11, cur = [...(d.cur as number[][])].reverse().find((c) => t >= c[0])?.[1] ?? 0, s = d.size ?? 62, gap = d.gap ?? 20;
  const W = n * s + (n - 1) * gap;
  return (
    <div style={{position: 'absolute', left: d.x - W / 2, top: d.y - s / 2, width: W, display: 'flex', flexDirection: 'row-reverse', gap, opacity: op}}>
      {Array.from({length: n}, (_, i) => {
        const k = i + 1, done = k < cur, on = k === cur;
        return <div key={i} style={{width: s, height: s, borderRadius: s / 2, background: on ? gold : done ? green : 'rgba(243,238,223,.16)', color: on || done ? E.ink : ink,
          border: `3px solid ${on ? E.white : 'rgba(243,238,223,.35)'}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900,
          fontSize: s * 0.42, transform: `scale(${on ? 1.18 : 1})`, boxShadow: on ? '0 0 22px rgba(233,185,73,.7)' : 'none'}}>{done ? '✓' : k}</div>;
      })}
    </div>
  );
};

// a bar that grows (prices / credits): h = horizontal, v = vertical
const Bar: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, op, show} = useVis(d);
  if (!show) return null;
  const k = interpolate(f, [a + 4, a + 22], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  if (d.dir === 'v') {
    const H = (d.h ?? 500) * d.val * k, w = d.w ?? 150;
    return (
      <div style={{position: 'absolute', left: d.x - w / 2, top: d.base - H - 160, width: w, height: H + 160 + 90, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: op}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 46, color: gold, height: 60}}>{d.value}</div>
        <div style={{flex: 'none', width: w * 0.7, height: H, borderRadius: '14px 14px 0 0', background: `linear-gradient(180deg, ${d.color ?? gold}, ${d.color2 ?? '#b8862e'})`, marginTop: 'auto'}} />
        <div style={{display: 'flex', alignItems: 'center', gap: 8, marginTop: 12, height: 80, flexDirection: 'column'}}>
          {d.logo ? <Img src={S(d.logo)} style={{width: 54, height: 54, objectFit: 'contain', background: E.white, borderRadius: 12, padding: 4}} /> : null}
          <div style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 26, color: ink, whiteSpace: 'nowrap', direction: 'ltr'}}>{d.label}</div>
        </div>
      </div>);
  }
  const W = (d.w ?? 520) * d.val * k;
  return (
    <div style={{position: 'absolute', right: 1080 - d.x0, top: d.y - 40, height: 80, display: 'flex', alignItems: 'center', gap: 18, direction: 'rtl', opacity: op}}>
      {d.logo ? <Img src={S(d.logo)} style={{width: 72, height: 72, objectFit: 'contain', background: E.white, borderRadius: 16, padding: 6, boxShadow: '0 6px 14px rgba(0,0,0,.4)'}} /> : null}
      <div style={{width: W, height: 40, borderRadius: 20, background: `linear-gradient(270deg, ${d.color ?? gold}, ${d.color2 ?? '#b8862e'})`}} />
      <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40, color: gold, whiteSpace: 'nowrap', opacity: k, direction: 'ltr'}}>{d.value}</div>
    </div>
  );
};

// a live sound wave (bars)
const Wave: React.FC<{d: It}> = ({d}) => {
  const {f, op, show} = useVis(d);
  if (!show) return null;
  const n = d.n ?? 24, w = d.w ?? 420, h = d.h ?? 120, bw = w / n * 0.55;
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y - h / 2, width: w, height: h, display: 'flex', alignItems: 'center', justifyContent: 'space-between', opacity: op}}>
      {Array.from({length: n}, (_, i) => {
        const v = d.still ? 0.25 : 0.25 + 0.75 * Math.abs(Math.sin(f / 3.2 + i * 1.7) * Math.cos(f / 5.1 + i * 0.6));
        return <div key={i} style={{width: bw, height: h * v, borderRadius: bw, background: d.color ?? gold}} />;
      })}
    </div>
  );
};

// small plain text (rare)
const Txt: React.FC<{d: It}> = ({d}) => {
  const {p, op, show} = useVis(d);
  if (!show) return null;
  return (
    <div style={{position: 'absolute', left: d.x - 480, top: d.y - (d.size ?? 34) * 0.7, width: 960, textAlign: 'center', fontFamily: d.font ?? 'Cairo', fontWeight: 800, fontSize: d.size ?? 34,
      color: d.color ?? ink, opacity: op, transform: `scale(${0.8 + 0.2 * Math.min(1, p)})`, textShadow: '0 3px 10px rgba(0,0,0,.9)', direction: d.ltr ? 'ltr' : 'rtl'}}>
      <Rtl text={d.text} hi={gold} /></div>
  );
};

// an airplane window with his talking face inside and clouds passing (note 13: «لما أقول إني مسافر جيبني وأنا مسافر»)
const Window: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, p, op, show} = useVis(d);
  if (!show) return null;
  const w = d.w ?? 360, h = d.h ?? 500, r = w * 0.45;
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y - h / 2, width: w, height: h, opacity: op, transform: `scale(${0.8 + 0.2 * Math.min(1, p)})`}}>
      <div style={{position: 'absolute', inset: 0, borderRadius: r, background: 'linear-gradient(180deg,#d9dde6,#9aa3b5)', boxShadow: '0 18px 40px rgba(0,0,0,.55)'}} />
      <div style={{position: 'absolute', inset: 26, borderRadius: r * 0.85, overflow: 'hidden', background: 'linear-gradient(180deg,#5fa8ff,#bfe0ff)'}}>
        {[0, 1, 2, 3].map((i) => {
          const x = ((i * 170 - (f - a) * (2 + i * 0.6)) % (w + 240) + (w + 240)) % (w + 240) - 160;
          return <div key={i} style={{position: 'absolute', left: x, top: 40 + i * 95, width: 170, height: 60, borderRadius: 40, background: 'rgba(255,255,255,.92)', filter: 'blur(3px)'}} />;
        })}
        {d.face ? <div style={{position: 'absolute', left: '50%', bottom: 18, width: w * 0.62, height: w * 0.62, transform: 'translateX(-50%)', borderRadius: '50%', overflow: 'hidden',
          border: `5px solid ${E.white}`, boxShadow: '0 8px 20px rgba(0,0,0,.45)'}}>
          <Sequence from={a} layout="none"><OffthreadVideo src={S(d.face)} muted startFrom={Math.round((d.skip ?? 0) * fps)} style={{position: 'absolute', width: d.fw ?? 520,
            left: d.fl ?? -150, top: d.ft ?? -40}} /></Sequence></div> : null}
      </div>
      <Label text={d.label} />
    </div>
  );
};

// the dashed «jet» outline behind the 6 families (07 note 24, same drawing as v11)
const Jet: React.FC<{d: It}> = ({d}) => {
  const {op, show} = useVis(d);
  if (!show) return null;
  return (
    <svg width={1080} height={1920} viewBox="-540 -960 1080 1920" style={{position: 'absolute', left: 0, top: (d.y ?? 960) - 960, opacity: op}}>
      <g transform={`translate(0,${d.dy ?? -80}) scale(${d.s ?? 1.55})`}>
        <path d="M0,-330 L50,-120 L290,0 L290,45 L50,10 L35,190 L100,240 L100,265 L0,245 L-100,265 L-100,240 L-35,190 L-50,10 L-290,45 L-290,0 L-50,-120 Z"
          fill="rgba(95,211,230,.08)" stroke="#5FD3E6" strokeOpacity={0.7} strokeWidth={2} strokeDasharray="10 7" />
      </g>
    </svg>
  );
};

// a book page with the lines being read; the line read now is marked (04 note 16)
const Page: React.FC<{d: It}> = ({d}) => {
  const {f, fps, p, op, show} = useVis(d);
  if (!show) return null;
  const t = f / fps, w = d.w ?? 760, lines: [number, number, string][] = d.lines ?? [];
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y, width: w, opacity: op, transform: `translateY(${(1 - Math.min(1, p)) * 30}px) rotate(-1deg)`,
      background: '#f4ecd8', borderRadius: 6, padding: '34px 44px', boxShadow: '0 18px 40px rgba(0,0,0,.55), inset 0 0 60px rgba(120,90,40,.18)', direction: 'rtl'}}>
      {d.head ? <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 24, color: '#8a6d3b', marginBottom: 8, textAlign: 'center'}}>{d.head}</div> : null}
      {lines.map(([a, b, txt], i) => {
        const on = t >= a && t < b, done = t >= b;
        return <div key={i} style={{fontFamily: 'Cairo', fontWeight: 700, fontSize: d.size ?? 34, lineHeight: 1.6, color: on ? '#1b1b1b' : done ? '#6b5d45' : '#a39578',
          background: on ? 'rgba(233,185,73,.55)' : 'transparent', borderRadius: 6, padding: '0 8px'}}>{txt}</div>;
      })}
    </div>
  );
};

// a prompt box that types itself (09 note 32)
const Typed: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, p, op, show} = useVis(d);
  if (!show) return null;
  const w = d.w ?? 760, txt: string = d.text, n = Math.floor(interpolate(f, [a + 4, a + (d.dur ?? 3) * fps], [0, txt.length], clamp));
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y - 10, width: w, opacity: op, transform: `scale(${0.85 + 0.15 * Math.min(1, p)})`,
      background: '#151a2e', border: `3px solid ${gold}`, borderRadius: 18, padding: '16px 22px', boxShadow: '0 14px 30px rgba(0,0,0,.55)'}}>
      <div style={{fontFamily: 'Cairo', fontWeight: 800, fontSize: 24, color: gold, marginBottom: 6, direction: 'rtl'}}>{d.head ?? 'البرومبت'}</div>
      <div style={{fontFamily: 'Cairo', fontWeight: 700, fontSize: d.size ?? 28, color: ink, lineHeight: 1.45, direction: 'rtl', minHeight: (d.size ?? 28) * 1.45 * (d.rows ?? 3)}}>
        {txt.slice(0, n)}<span style={{opacity: f % 16 < 8 ? 1 : 0, color: gold}}>|</span></div>
    </div>
  );
};

// a phone with a real reel playing inside: shots one after another + a caption line + music note (09 note 33)
const Phone: React.FC<{d: It}> = ({d}) => {
  const {f, fps, a, p, op, show} = useVis(d);
  if (!show) return null;
  const w = d.w ?? 340, h = w * 16 / 9, shots: {src: string; dur: number; skip?: number; pos?: string}[] = d.shots ?? [];
  const lt = (f - a) / fps, total = shots.reduce((x, s) => x + s.dur, 0), lp = total > 0 ? lt % total : 0;
  const cap = (d.caps ?? []).find((c: [number, number, string]) => lp >= c[0] && lp < c[1]);
  let o = 0; const cur = shots.find((s) => { const ok = lp >= o && lp < o + s.dur; if (!ok) o += s.dur; return ok; });
  return (
    <div style={{position: 'absolute', left: d.x - w / 2 - 14, top: d.y - h / 2 - 14, opacity: op, transform: `scale(${0.85 + 0.15 * Math.min(1, p)})`,
      padding: 14, background: '#0d0d10', borderRadius: 46, boxShadow: '0 20px 44px rgba(0,0,0,.6), 0 0 0 3px #3a3a44'}}>
      <div style={{width: w, height: h, borderRadius: 34, overflow: 'hidden', position: 'relative', background: '#000'}}>
        {cur ? <Sequence key={cur.src + o} from={f - Math.round((lp - o) * fps)} layout="none">
          <OffthreadVideo src={S(cur.src)} muted startFrom={Math.round((cur.skip ?? 0) * fps)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: cur.pos ?? '50% 50%'}} />
        </Sequence> : null}
        {cap ? <div style={{position: 'absolute', left: 10, right: 10, bottom: h * 0.2, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 900, fontSize: w * 0.085, color: '#fff',
          textShadow: '0 3px 10px rgba(0,0,0,.95)', direction: 'rtl'}}><Rtl text={cap[2]} hi={gold} /></div> : null}
        <div style={{position: 'absolute', top: 14, left: 14, display: 'flex', alignItems: 'center', gap: 6, background: 'rgba(0,0,0,.55)', borderRadius: 20, padding: '4px 10px'}}>
          <Img src={staticFile('fluent/musical_notes.png')} style={{width: 26, height: 26, transform: `rotate(${Math.sin(f / 5) * 12}deg)`}} />
          {[0, 1, 2, 3].map((i) => <div key={i} style={{width: 4, height: 6 + 12 * Math.abs(Math.sin(f / 3 + i)), background: gold, borderRadius: 2}} />)}
        </div>
      </div>
      <Label text={d.label} w={w} size={d.ls} />
    </div>
  );
};

// grey text lines drawing themselves under an icon = «a long list» (05 note 19)
const Lines: React.FC<{d: It}> = ({d}) => {
  const {f, a, op, show} = useVis(d);
  if (!show) return null;
  const n = d.n ?? 5, w = d.w ?? 260;
  return (
    <div style={{position: 'absolute', left: d.x - w / 2, top: d.y, width: w, opacity: op, direction: 'rtl'}}>
      {Array.from({length: n}).map((_, i) => {
        const k = interpolate(f, [a + i * 5, a + i * 5 + 10], [0, 1], clamp), lw = w * (0.55 + 0.45 * ((i * 37) % 10) / 10);
        return <div key={i} style={{height: 9, width: lw * k, marginBottom: 13, marginLeft: 'auto', borderRadius: 5, background: 'rgba(243,238,223,.55)'}} />;
      })}
    </div>
  );
};

const Item: React.FC<{d: It}> = ({d}) => {
  switch (d.k) {
    case 'jet': return <Jet d={d} />;
    case 'page': return <Page d={d} />;
    case 'typed': return <Typed d={d} />;
    case 'phone': return <Phone d={d} />;
    case 'lines': return <Lines d={d} />;
    case 'card': return <Card d={d} />;
    case 'icon': return <Icon d={d} />;
    case 'hub': return <Hub d={d} />;
    case 'link': return <Link d={d} />;
    case 'stamp': return <Stamp d={d} />;
    case 'num': return <Num d={d} />;
    case 'steps': return <Steps d={d} />;
    case 'bar': return <Bar d={d} />;
    case 'wave': return <Wave d={d} />;
    case 'text': return <Txt d={d} />;
    case 'window': return <Window d={d} />;
    default: return null;
  }
};

// the talking twin in a circle that stays the whole short (notes 21 / 26)
const FaceCircle: React.FC<{c: NonNullable<P['face']>}> = ({c}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const D = c.r * 2;
  // frames of each window are exact (start = round(from), end = round(from + dur)): rounding each one apart left an EMPTY frame between two windows
  // (Aly, shorts v3 review note 3: «flicker أسود على صورتي» in 04 at 0:15)
  const fr = c.segs.map((g) => [Math.round(g.from * fps), Math.max(Math.round(g.from * fps) + 1, Math.round((g.from + g.dur) * fps))]);
  // c.hide: no still frame in the holes — the circle leaves while he is silent and comes back when he talks (note 2, short 04)
  let k = enter(f, fps, 0);
  if ((c as It).hide) {
    // visible only inside a window (never an empty ring): pops in over 5 frames from the window start, out over the last 5 frames of a run
    const inSeg = fr.find(([a, b]) => f >= a && f < b);
    if (!inSeg) return null;
    let a0 = inSeg[0], b0 = inSeg[1];
    for (let moved = true; moved;) {moved = false; for (const [x, y] of fr) {if (x <= b0 + 1 && y > b0) {b0 = y; moved = true;} if (y >= a0 - 1 && x < a0) {a0 = x; moved = true;}}}
    k = Math.min(1, (f - a0 + 1) / 5, (b0 - f) / 5);
    if (k <= 0) return null;
  }
  return (
    <div style={{position: 'absolute', left: c.x - c.r, top: c.y - c.r, width: D, height: D, borderRadius: '50%', overflow: 'hidden', border: `6px solid ${E.white}`,
      boxShadow: '0 14px 30px rgba(0,0,0,.55)', background: navy, transform: `scale(${0.7 + 0.3 * Math.min(1, k)})`, opacity: (c as It).hide ? Math.min(1, k) : 1}}>
      {c.segs.map((g, i) => {
        const ar = g.ar ?? c.ar ?? 9 / 16, VH = D * (ar > 1 ? ((c as It).bz ?? 2.9) : (c.zoom ?? 2.4) * 16 / 9), VW = VH * ar, fx = g.fx ?? (ar > 1 ? 0.51 : (c.fx ?? 0.53)), fy = g.fy ?? (ar > 1 ? 0.42 : (c.fy ?? 0.3));
        return (
          <Sequence key={i} from={fr[i][0]} durationInFrames={fr[i][1] - fr[i][0]} layout="none">
            {g.img ? <Img src={S(g.img)} style={{position: 'absolute', width: VW, height: VH, left: c.r - fx * VW, top: c.r - fy * VH}} />
              : <OffthreadVideo src={S(g.src)} muted startFrom={Math.round((g.skip ?? 0) * fps)} style={{position: 'absolute', width: VW, height: VH, left: c.r - fx * VW, top: c.r - fy * VH}} />}
          </Sequence>);
      })}
    </div>
  );
};

const runs = (ws: {a: number; b: number; w: string}[]) => {
  const out: {ar: boolean; w: typeof ws}[] = [];
  // v3 (Aly «غلطة متكررة»): «Adobe Firefly،» / «وDeepSeek V4.1،» = ONE left-to-right run: Arabic punctuation at the end and a lone «و» before
  // an English word (dropped on screen) don't make the word Arabic
  for (const w of ws) {
    const core = w.w.replace(/[.،,:؟?!؛]+$/, ''), m = core.match(/^([؀-ۿ]+)([A-Za-z0-9].*)$/);
    const ar = !(/^[A-Za-z0-9]/.test(core) || (m && m[1] === 'و'));
    const l = out[out.length - 1]; if (l && !ar && !l.ar) l.w.push(w); else out.push({ar, w: [w]});
  }
  return out;
};
const Caps: React.FC<{words: P['words']; t: number; top: number}> = ({words, t, top}) => {
  const groups: {a: number; b: number; w: P['words']}[] = [];
  for (const w of words) {
    const g = groups[groups.length - 1];
    if (!g || g.w.length >= 4 || w.a - g.b > 0.35 || /[.؟?!،,:]$/.test(g.w[g.w.length - 1].w)) groups.push({a: w.a, b: w.b, w: [w]});
    else {g.w.push(w); g.b = w.b;}
  }
  const g = groups.find((x, i) => t >= x.a - 0.05 && t < (groups[i + 1]?.a ?? x.b + 0.4) && t < x.b + 0.6);
  if (!g) return null;
  return (
    <div style={{position: 'absolute', top, left: 60, right: 60, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '2px 16px', direction: 'rtl'}}>
      {runs(g.w).map((r, i) => <bdi key={i} style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 54, textShadow: '0 5px 18px rgba(0,0,0,.85)', display: 'inline-flex', gap: '0 14px',
        direction: r.ar ? 'rtl' : 'ltr', flexWrap: 'wrap', justifyContent: 'center'}}>{r.w.map((w, j) => {
          const txt = w.w.replace(/[.،,:؟?!]+$/, ''), m = txt.match(/^([؀-ۿ]+)([A-Za-z0-9].*)$/), c = t >= w.a ? gold : ink;
          if (m && m[1] === 'و') return <span key={j} style={{color: c}}>{m[2]}</span>;   // «وRemotion»: the lone «و» reads like «g» beside English (Aly) -> captions show the English word only
          return m ? <span key={j} style={{color: c, display: 'inline-flex', flexDirection: 'row-reverse', gap: 10, whiteSpace: 'nowrap', direction: 'ltr'}}><span>{m[1]}</span><span>{m[2]}</span></span>
            : <span key={j} style={{color: c}}>{txt}</span>;
        })}</bdi>)}
    </div>
  );
};

const Footer: React.FC = () => (
  <div style={{position: 'absolute', left: 0, right: 0, top: 1700, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 16, direction: 'ltr', opacity: 0.9}}>
    <Img src={staticFile('projects/aiworld/v6/imgs/v7__logo_face_full.png')} style={{width: 46, filter: 'drop-shadow(0 2px 6px rgba(0,0,0,.6))'}} />
    {[['youtube.png', '@AlyShorosh'], ['tiktok.png', '@alyshorosh'], ['instagram.ico', '@alyshorosh'], ['facebook.png', 'aly.shorosh']].map(([l, t]) => (
      <div key={l} style={{display: 'flex', alignItems: 'center', gap: 6}}>
        <Img src={staticFile('projects/aiworld/v6/logos/' + l)} style={{width: 24, height: 24, objectFit: 'contain'}} />
        <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 21, color: ink, textShadow: '0 2px 6px rgba(0,0,0,.85)'}}>{t}</span></div>))}
  </div>
);

const Title: React.FC<{text: string; right: number}> = ({text, right}) => {
  const f = useCurrentFrame(); const k = enter(f, 25, 0);
  if (!text) return null;
  return (
    <div style={{position: 'absolute', top: 110, left: 50, right, display: 'flex', justifyContent: 'center'}}>
      <div style={{background: E.paper, color: E.ink, fontFamily: 'Cairo', fontWeight: 900, fontSize: 40, padding: '2px 24px', borderRadius: 12, ...stickerBorder(4),
        transform: `rotate(-1deg) scale(${0.7 + 0.3 * Math.min(1, k)})`, opacity: Math.min(1, k * 1.6), textAlign: 'center', lineHeight: 1.35}}><Rtl text={text} hi={E.orange} /></div>
    </div>
  );
};

const EndCard: React.FC<{e: NonNullable<P['end']>}> = ({e}) => {
  const f = useCurrentFrame(); const k = enter(f, 25, 0);
  return (
    <AbsoluteFill style={{background: 'rgba(5,8,21,.92)', alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: 30, opacity: Math.min(1, k * 1.6)}}>
      <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 54, color: gold}}><Rtl text={e.line1} /></div>
      <div style={{width: 900, aspectRatio: '16/9', borderRadius: 18, overflow: 'hidden', ...stickerBorder(8), transform: `scale(${0.8 + 0.2 * Math.min(1, k)})`}}>
        <Img src={staticFile(e.thumb)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /></div>
      <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 42, color: ink}}><Rtl text={e.line2} /></div>
      {e.qr ? (
        <div style={{display: 'flex', alignItems: 'center', gap: 30, opacity: interpolate(f, [12, 24], [0, 1], clamp)}}>
          <div style={{width: 300, height: 300, background: '#fff', borderRadius: 18, padding: 14, ...stickerBorder(6)}}>
            <Img src={staticFile(e.qr)} style={{width: '100%', height: '100%'}} /></div>
          <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 40, color: gold, maxWidth: 440, lineHeight: 1.3}}><Rtl text="امسح الكود وشوف الفيديو كامل" /></div>
        </div>) : null}
    </AbsoluteFill>
  );
};

const camY = (cam: number[][], t: number) => {
  if (!cam.length) return 0;
  let y = 0;
  for (const [t0, y1, d = 0.9] of cam) {
    if (t < t0) break;
    y = interpolate(t, [t0, t0 + d], [y, y1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  }
  return y;
};

export const AiWorldVShort12: React.FC<P> = (p) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const t = f / fps;
  const cy = camY(p.cam ?? [], t);
  return (
    <AbsoluteFill style={{background: navy, overflow: 'hidden'}}>
      <style>{fontCss}</style>
      {p.bg === 'face' && p.bgVideo ? (
        <AbsoluteFill><OffthreadVideo src={S(p.bgVideo)} muted startFrom={Math.round(((p as It).bgSkip ?? 0) * fps)} style={{width: 1080, height: 1920, objectFit: 'cover'}} />
          <AbsoluteFill style={{background: `rgba(5,8,21,${p.dim ?? 0.55})`}} /></AbsoluteFill>) : <VStars />}
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 8000, transform: `translateY(${-cy}px)`}}>
        {(p.items ?? []).filter((d) => d.k === 'link' || d.k === 'jet').map((d, i) => <Item key={'l' + i} d={d} />)}
        {(p.items ?? []).filter((d) => d.k !== 'link' && d.k !== 'jet').map((d, i) => <Item key={i} d={d} />)}
      </div>
      <Title text={p.title} right={p.face ? 2 * p.face.r + 80 : 50} />
      {p.face ? <FaceCircle c={p.face} /> : null}
      <Caps words={p.words ?? []} t={t} top={p.capTop ?? 1480} />
      <Footer />
      {p.end ? <Sequence from={Math.round(p.end.from * fps)}><EndCard e={p.end} /></Sequence> : null}
    </AbsoluteFill>
  );
};
