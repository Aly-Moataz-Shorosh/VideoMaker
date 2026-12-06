import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, OffthreadVideo, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// Style 32 'keyframe-studio' (motion-course shorts, Aly 2026-12-05): the look of his course THUMBNAILS (navy + neon blue glass panel,
// gold 3D title, magenta / gold / cyan balls, Ae tile, 25-diamond strip, the bee) + art-direction refs he sent (Tabbbb / GiriBardo:
// soft paper + bold shapes, Keyframe sketches: sketch line first then colour, EQUIPT: clean exploded parts, coffee explainer: one idea
// drawn per sentence). The course recording sits in an artistic window (neon frame, title bar with timecode, paper card + sketch
// outline behind, bezier handles at the corners, a dotted motion path with a travelling keyframe) — never edge to edge.
export const K = {
  bg: '#090C24', bg2: '#140A30', navy: '#0E1433', neon: '#4FB6FF', neon2: '#8F7CFF', gold: '#F5B83D', gold2: '#FFE27A', gold3: '#C77A12',
  mag: '#E040FB', cyan: '#29D3F5', violet: '#7C5CFF', ink: '#241B3A', cream: '#FFF6DD', cream2: '#F3E6C4', soft: '#C9D1EC', dim: '#7F88AE',
  red: '#FF5A6E', green: '#35D07F', ae: '#9999FF', aeBg: '#00005B',
};
export const AR = 'Cairo, sans-serif', EN = 'Montserrat, sans-serif', SF = 'Safaa, Cairo, sans-serif';
export const mcFontCss = (sf: (p: string) => string) => `@font-face{font-family:'Safaa';src:url('${sf('fonts/TS-Safaa-Bold.otf')}') format('opentype');}
@font-face{font-family:'Cairo';src:url('${sf('fonts/Cairo.ttf')}') format('truetype');font-weight:200 1000;}
@font-face{font-family:'Montserrat';src:url('${sf('fonts/Montserrat.ttf')}') format('truetype');font-weight:100 900;}`;
// Arabic line with English runs: isolate each Latin/number run so "4K" never flips inside RTL text (Aly bidi rule 2026-10-28)
export const bi = (s: string) => (s ?? '').replace(/[A-Za-z0-9][A-Za-z0-9 .,+:>&\/'%-]*[A-Za-z0-9%]|[A-Za-z0-9]/g, (m) => '⁦' + m + '⁩');
export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = Easing.bezier(0.33, 0, 0.2, 1);
export const lin = (f: number, a: number, b: number, o0 = 0, o1 = 1, e = ease) => interpolate(f, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
export const spr = (f: number, fps: number, at: number, st = 160, dm = 14) => spring({frame: f - at, fps, config: {stiffness: st, damping: dm}});

// ---------- layout (1080 x 1920, every zone apart = no overlap by construction) ----------
export const L = {
  bandTop: 64, titleTop: 150, titleH: 180,
  winX: 40, winY: 370, winW: 1000, barH: 46, cH: 780,             // content box 1000 x 780 at y 416
  cH2: 936,                                                        // SPLIT (review 1): window grows over the timeline + pill rows (hidden first)
  miniX: 10, miniY: 8, miniW: 448, miniH: 252,                     // course screen in split = 16:9 wide frame, top-left
  artY: 270, artS: 666 / 780,                                      // artboard under it, scaled
  tlY: 1280, pillY: 1300, capY: 1400, capH: 140, stripY: 1578, footY: 1684,
};
export const CY = L.winY + L.barH; // content top

// ---------- background: navy-violet, faint comp grid, two neon glows, grain ----------
export const McBg: React.FC = () => {
  const f = useCurrentFrame();
  const x = 20 + 10 * Math.sin(f / 120), y = 30 + 12 * Math.cos(f / 150);
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, ${K.navy} 0%, ${K.bg} 55%, ${K.bg2} 100%)`}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at ${x}% ${y}%, ${K.neon}33 0%, transparent 38%)`}} />
      <AbsoluteFill style={{background: `radial-gradient(circle at ${85 - x / 3}% ${72 - y / 4}%, ${K.mag}2A 0%, transparent 40%)`}} />
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: 0.07}}>
        {Array.from({length: 19}, (_, i) => <line key={'v' + i} x1={i * 60} y1={0} x2={i * 60} y2={1920} stroke="#fff" strokeWidth={i % 3 ? 1 : 2} />)}
        {Array.from({length: 33}, (_, i) => <line key={'h' + i} x1={0} y1={i * 60} x2={1080} y2={i * 60} stroke="#fff" strokeWidth={i % 3 ? 1 : 2} />)}
      </svg>
      <Img src={staticFile(`bg/grain_${Math.floor(f / 2) % 3}.png`)} style={{position: 'absolute', width: 1080, height: 1920, opacity: 0.07, mixBlendMode: 'overlay'}} />
    </AbsoluteFill>
  );
};

// ---------- Ae tile ----------
export const AeTile: React.FC<{s?: number}> = ({s = 76}) => (
  <div style={{width: s, height: s, borderRadius: s * 0.22, background: `linear-gradient(160deg, #1B0F5A, ${K.aeBg})`, border: `${s * 0.05}px solid ${K.ae}`,
    boxSizing: 'border-box', display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: `0 0 24px ${K.ae}77`, flexShrink: 0}}>
    <span style={{fontFamily: EN, fontWeight: 700, fontSize: s * 0.48, color: K.ae, letterSpacing: -1}}>Ae</span>
  </div>
);

// gold 3D title (the thumbnails' gold words): gradient fill + stacked shadow + glow
export const GoldText: React.FC<{text: string; size: number; style?: React.CSSProperties}> = ({text, size, style}) => (
  <div style={{position: 'relative', fontFamily: SF, fontSize: size, lineHeight: 1.25, whiteSpace: 'nowrap', direction: 'rtl', ...style}}>
    <span style={{position: 'absolute', inset: 0, color: K.gold3, transform: `translateY(${size * 0.07}px)`, textShadow: `0 ${size * 0.1}px ${size * 0.25}px rgba(0,0,0,0.6)`}}>{bi(text)}</span>
    <span style={{position: 'relative', background: `linear-gradient(180deg, #FFF7C9 0%, ${K.gold2} 30%, ${K.gold} 62%, #E08A12 100%)`, WebkitBackgroundClip: 'text',
      backgroundClip: 'text', color: 'transparent', filter: `drop-shadow(0 0 ${size * 0.18}px ${K.gold}66)`}}>{bi(text)}</span>
  </div>
);

// ---------- band: Ae tile + course + episode, then the gold title (the hook sentence during the hook) ----------
export const Band: React.FC<{ep: number; title: string; hook: string; hookD: number}> = ({ep, title, hook, hookD}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const inHook = hook && f < hookD * fps;
  const txt = inHook ? hook : title;
  const sw = inHook ? 0 : Math.round(hookD * fps);
  const p = inHook || hookD <= 0 ? 1 : spr(f, fps, sw, 170, 15);   // no hook = the title is the cover from frame 0
  const len = [...txt].length;
  const two = len > 17;
  const size = two ? Math.min(78, Math.floor(1820 / (Math.max(6, len) * 0.56))) : Math.min(96, Math.floor(1000 / (Math.max(6, len) * 0.78)));   // one line: the gold font is ~0.75 em per letter (11 «فيكتور بيفضل حاد» overflowed)
  const top = 1;
  return (
    <>
      <div style={{position: 'absolute', left: 40, right: 40, top: L.bandTop, height: 76, display: 'flex', alignItems: 'center', gap: 18, direction: 'rtl', opacity: top}}>
        <AeTile />
        <div style={{fontFamily: AR, fontWeight: 800, fontSize: 36, color: K.soft, whiteSpace: 'nowrap'}}>{bi('كورس الموشن جرافيك')}</div>
        <div style={{flex: 1, height: 3, background: `linear-gradient(270deg, ${K.gold}, transparent)`, borderRadius: 2}} />
        <div style={{display: 'flex', alignItems: 'center', gap: 10, padding: '6px 20px', borderRadius: 40, border: `3px solid ${K.gold}`, background: '#1A1238'}}>
          <span style={{fontFamily: AR, fontWeight: 800, fontSize: 30, color: K.gold}}>{ep > 25 ? 'الختام' : 'الحلقة'}</span>
          {ep <= 25 ? <span style={{fontFamily: EN, fontWeight: 900, fontSize: 34, color: '#fff'}}>{ep}</span> : null}
        </div>
      </div>
      <div style={{position: 'absolute', left: 30, right: 30, top: L.titleTop, height: L.titleH, display: 'flex', alignItems: 'center', justifyContent: 'center',
        transform: `scale(${0.7 + 0.3 * p}) translateY(${(1 - p) * 30}px)`, opacity: Math.min(1, p * 1.5)}}>
        <GoldText text={txt} size={size} style={two ? {whiteSpace: 'normal', textAlign: 'center', width: 1000, lineHeight: 1.12} : undefined} />
      </div>
    </>
  );
};

// ---------- the bee (his thumbnails' mascot), flat vector ----------
export const Bee: React.FC<{s?: number; flap?: number}> = ({s = 64, flap = 0}) => {
  const w = 0.6 + 0.4 * Math.abs(Math.sin(flap * 1.7));
  return (
    <svg width={s} height={s} viewBox="0 0 64 64" style={{overflow: 'visible'}}>
      <ellipse cx={26} cy={18} rx={10} ry={14 * w} fill="#DDEBFF" opacity={0.85} stroke="#9FB7E8" strokeWidth={1.5} transform="rotate(-25 26 18)" />
      <ellipse cx={40} cy={17} rx={9} ry={13 * w} fill="#EAF2FF" opacity={0.85} stroke="#9FB7E8" strokeWidth={1.5} transform="rotate(20 40 17)" />
      <ellipse cx={32} cy={38} rx={20} ry={15} fill={K.gold} stroke="#3A2A12" strokeWidth={2.5} />
      <path d="M 24 25 Q 21 38 24 51 M 34 23.5 Q 31 38 34 52.5" stroke="#3A2A12" strokeWidth={5} fill="none" />
      <circle cx={48} cy={33} r={9.5} fill={K.gold2} stroke="#3A2A12" strokeWidth={2.5} />
      <circle cx={51} cy={31} r={2.3} fill="#2A1C0C" /><circle cx={51.8} cy={30.2} r={0.8} fill="#fff" />
      <path d="M 47 37 Q 51 40 54 36.5" stroke="#2A1C0C" strokeWidth={1.8} fill="none" strokeLinecap="round" />
      <path d="M 46 24 Q 46 16 50 13 M 50 25 Q 53 18 57 16" stroke="#2A1C0C" strokeWidth={1.8} fill="none" />
      <circle cx={50} cy={13} r={2} fill="#2A1C0C" /><circle cx={57} cy={16} r={2} fill="#2A1C0C" />
      <path d="M 12 38 L 5 40 L 12 42 Z" fill="#3A2A12" />
    </svg>
  );
};

// ---------- the course window: decorations around + crop of the recording (smart zoom keys) ----------
type Key = {t: number; sx: number; sy: number; sw: number};
type Mark = {t: number; d: number; x: number; y: number; w: number; h: number};
// review 3 (Aly 2026-12-06): optional extras per shot, all in SOURCE px (1920x1080). push = slow push-in (0 = none, C4/C7: no random motion);
// fit = the whole 16:9 frame, no crop (still); cur = the tracked mouse [t,x,y] -> soft gold halo so the eye follows it (C2);
// clicks = a ring where he clicks (C5); boxes = gold boxes on what he names (C3); rings = a crosshair that follows a point (anchor point)
export type Shot = {file: string; at: number; d: number; src: number; keys: Key[]; push?: number; fit?: boolean; cur?: number[][];
  clicks?: {t: number; x: number; y: number}[]; boxes?: Mark[]; rings?: number[][]};
const SRCW = 1920, SRCH = 1080, AR_C = L.winW / L.cH;
const cropAt = (keys: Key[], t: number) => {
  if (!keys.length) return {sx: 0, sy: 0, sw: SRCW * 0.72};
  let i = 0;
  while (i + 1 < keys.length && t >= keys[i + 1].t) i++;
  const a = keys[i], b = keys[Math.min(i + 1, keys.length - 1)];
  const span = Math.max(0.01, b.t - a.t);
  const k = b === a ? 0 : Easing.inOut(Easing.cubic)(clamp((t - a.t) / span));
  return {sx: a.sx + (b.sx - a.sx) * k, sy: a.sy + (b.sy - a.sy) * k, sw: a.sw + (b.sw - a.sw) * k};
};
const trackAt = (tr: number[][], t: number) => {      // linear between samples, null before the track starts
  if (!tr.length || t < tr[0][0] - 0.05) return null;
  let i = 0;
  while (i + 1 < tr.length && tr[i + 1][0] <= t) i++;
  const a = tr[i], b = tr[Math.min(i + 1, tr.length - 1)];
  if (b === a || b[0] - a[0] > 0.35) return t - a[0] > 0.45 ? null : {x: a[1], y: a[2]};   // lost mouse = no halo
  const k = clamp((t - a[0]) / Math.max(0.01, b[0] - a[0]));
  return {x: a[1] + (b[1] - a[1]) * k, y: a[2] + (b[2] - a[2]) * k};
};
export const ShotView: React.FC<{s: Shot; bw?: number; bh?: number}> = ({s, bw = L.winW, bh = L.cH}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const ar = bw / bh;
  let sx: number, sy: number, k: number;
  if (s.fit) {                                                   // C7: the whole frame, centred, nothing moves
    k = Math.min(bw / SRCW, bh / SRCH);
    sx = -(bw / k - SRCW) / 2; sy = -(bh / k - SRCH) / 2;
  } else {
    const c = cropAt(s.keys, t);
    let sw = c.sw * (1 - (s.push ?? 0.025) * clamp(t / Math.max(1, s.d))); // slow push-in inside each piece
    sw = Math.min(sw, SRCW, SRCH * ar);                           // a wider box keeps the crop inside the frame
    const sh = sw / ar;
    sx = clamp(c.sx + (c.sw - sw) / 2, 0, SRCW - sw); sy = clamp(c.sy + (c.sw / AR_C - sh) / 2, 0, SRCH - sh);
    k = bw / sw;
  }
  const X = (x: number) => (x - sx) * k, Y = (y: number) => (y - sy) * k;
  const m = s.cur ? trackAt(s.cur, t) : null;
  const rg = s.rings ? trackAt(s.rings, t) : null;
  const hr = 34 * Math.max(0.7, k);                              // halo radius on screen
  return <>
    <OffthreadVideo muted src={staticFile(s.file)} style={{position: 'absolute', left: -sx * k, top: -sy * k, width: SRCW * k, height: SRCH * k}} />
    {(s.boxes ?? []).filter((b) => t >= b.t && t < b.t + b.d).map((b, i) => {
      const o = Math.min(clamp((t - b.t) / 0.3), clamp((b.t + b.d - t) / 0.3));
      return <div key={'b' + i} style={{position: 'absolute', left: X(b.x) - 6, top: Y(b.y) - 6, width: b.w * k + 12, height: b.h * k + 12, borderRadius: 10,
        border: `4px solid ${K.gold}`, boxShadow: `0 0 18px ${K.gold}aa`, opacity: o}} />;
    })}
    {rg ? <svg width={bw} height={bh} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      <circle cx={X(rg.x)} cy={Y(rg.y)} r={24} fill="none" stroke={K.gold} strokeWidth={4} />
      <path d={`M ${X(rg.x) - 38} ${Y(rg.y)} H ${X(rg.x) + 38} M ${X(rg.x)} ${Y(rg.y) - 38} V ${Y(rg.y) + 38}`} stroke={K.gold} strokeWidth={3} />
    </svg> : null}
    {m ? <div style={{position: 'absolute', left: X(m.x) - hr, top: Y(m.y) - hr, width: 2 * hr, height: 2 * hr, borderRadius: '50%',
      background: `radial-gradient(circle, ${K.gold}55 0%, ${K.gold}22 55%, transparent 72%)`, border: `2px solid ${K.gold}99`}} /> : null}
    {(s.clicks ?? []).filter((c) => t >= c.t && t < c.t + 0.7).map((c, i) => {
      const p = clamp((t - c.t) / 0.7);
      return <div key={'c' + i} style={{position: 'absolute', left: X(c.x) - 14 - 40 * p, top: Y(c.y) - 14 - 40 * p, width: 28 + 80 * p, height: 28 + 80 * p,
        borderRadius: '50%', border: `${5 - 3 * p}px solid ${K.gold}`, opacity: 1 - p}} />;
    })}
  </>;
};
export const tc = (sec: number) => {
  const s = Math.max(0, sec), fr = Math.floor((s % 1) * 30);
  const p = (n: number) => String(Math.floor(n)).padStart(2, '0');
  return `${p(s / 3600)}:${p((s % 3600) / 60)}:${p(s % 60)}:${p(fr)}`;
};

// title bar + neon frame + decorations around (paper card, sketch outline, bezier handles, motion path with a travelling keyframe)
export const WindowFrame: React.FC<{label: string; children: React.ReactNode; glow?: string; cH?: number}> = ({label, children, glow = K.neon, cH = L.cH}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = 1;
  const X = L.winX, Y = L.winY, W = L.winW, H = L.barH + cH;
  // dotted motion path around the window (16 px outside) + a gold keyframe travelling on it
  const o = 18, px0 = X - o, py0 = Y - o, pw = W + 2 * o, ph = H + 2 * o, per = 2 * (pw + ph);
  const u = ((f * 5.5) % per + per) % per;
  const pt = u < pw ? [px0 + u, py0] : u < pw + ph ? [px0 + pw, py0 + u - pw] : u < 2 * pw + ph ? [px0 + pw - (u - pw - ph), py0 + ph] : [px0, py0 + ph - (u - 2 * pw - ph)];
  const handle = (x: number, y: number, dx: number, dy: number, i: number) => {
    const wob = 6 * Math.sin(f / 22 + i);
    return (
      <g key={i}>
        <line x1={x - dx * (14 + wob)} y1={y + dy * (14 + wob)} x2={x + dx * (14 + wob)} y2={y - dy * (14 + wob)} stroke={K.gold} strokeWidth={2} opacity={0.8} />
        <circle cx={x - dx * (14 + wob)} cy={y + dy * (14 + wob)} r={4.5} fill={K.bg} stroke={K.gold} strokeWidth={2} />
        <circle cx={x + dx * (14 + wob)} cy={y - dy * (14 + wob)} r={4.5} fill={K.bg} stroke={K.gold} strokeWidth={2} />
        <rect x={x - 6} y={y - 6} width={12} height={12} fill={K.gold} stroke="#3A2A12" strokeWidth={1.5} />
      </g>
    );
  };
  return (
    <div style={{position: 'absolute', inset: 0, opacity: Math.min(1, p * 1.3), transform: `translateY(${(1 - p) * 40}px)`}}>
      {/* violet paper card + sketch outline behind */}
      <div style={{position: 'absolute', left: X + 10, top: Y + 14, width: W, height: H, borderRadius: 26, background: 'linear-gradient(150deg, #2B1E66, #1A1342)',
        transform: `rotate(${-2.2 + 0.4 * Math.sin(f / 70)}deg)`, boxShadow: '0 30px 60px rgba(0,0,0,0.55)'}} />
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <rect x={X - 4} y={Y - 6} width={W + 8} height={H + 12} rx={28} fill="none" stroke={K.ae} strokeOpacity={0.45} strokeWidth={2.5} strokeDasharray="14 10"
          transform={`rotate(${1.6 + 0.3 * Math.cos(f / 60)} ${X + W / 2} ${Y + H / 2})`} />
        <rect x={px0} y={py0} width={pw} height={ph} rx={8} fill="none" stroke="#fff" strokeOpacity={0.22} strokeWidth={3} strokeDasharray="1 13" strokeLinecap="round" />
        <g transform={`translate(${pt[0]} ${pt[1]}) rotate(45)`}><rect x={-9} y={-9} width={18} height={18} fill={K.gold} stroke="#FFF2B8" strokeWidth={2} /></g>
      </svg>
      {/* the window */}
      <div style={{position: 'absolute', left: X, top: Y, width: W, height: H, borderRadius: 24, overflow: 'hidden', background: '#05060F',
        boxShadow: `0 0 0 4px ${glow}, 0 0 38px ${glow}AA, 0 0 110px ${glow}44`}}>
        <div style={{position: 'absolute', left: 0, top: 0, right: 0, height: L.barH, background: 'linear-gradient(180deg, #1A1F4A, #0F1333)', display: 'flex',
          alignItems: 'center', padding: '0 18px', gap: 10, borderBottom: `2px solid ${glow}55`}}>
          {[K.mag, K.gold, K.cyan].map((c) => <div key={c} style={{width: 16, height: 16, borderRadius: 8, background: c, boxShadow: `0 0 8px ${c}`}} />)}
          <div style={{flex: 1, textAlign: 'center', fontFamily: EN, fontWeight: 700, fontSize: 22, color: K.soft, letterSpacing: 1, whiteSpace: 'nowrap', overflow: 'hidden', direction: 'ltr'}}>{label}</div>
          <div style={{width: 64}} />
        </div>
        <div style={{position: 'absolute', left: 0, top: L.barH, width: W, height: cH, overflow: 'hidden'}}>{children}</div>
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible', pointerEvents: 'none'}}>
        {handle(X, Y, 1, 1, 0)}{handle(X + W, Y, 1, -1, 1)}{handle(X, Y + H, 1, -1, 2)}{handle(X + W, Y + H, 1, 1, 3)}
      </svg>
    </div>
  );
};

// diamond iris: the explainer artboard opens from the centre inside a growing diamond (gold edge)
export const Iris: React.FC<{p: number; children: React.ReactNode}> = ({p, children}) => {
  if (p <= 0.001) return null;
  const r = p * 140; // % of half size
  const clip = `polygon(50% ${50 - r}%, ${50 + r}% 50%, 50% ${50 + r}%, ${50 - r}% 50%)`;
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{clipPath: p >= 0.999 ? undefined : clip}}>{children}</AbsoluteFill>
      {p < 0.999 ? (
        <svg width={L.winW} height={L.cH} style={{position: 'absolute', inset: 0}}>
          <polygon points={`${500} ${390 - r * 7.8} ${500 + r * 10} ${390} ${500} ${390 + r * 7.8} ${500 - r * 10} ${390}`} fill="none" stroke={K.gold} strokeWidth={8} />
        </svg>) : null}
    </AbsoluteFill>
  );
};

// cream artboard (scene stage) with the 'Artboard · name' tab
export const Artboard: React.FC<{name: string; children: React.ReactNode}> = ({name, children}) => (
  <AbsoluteFill style={{background: K.cream}}>
    <svg width={L.winW} height={L.cH} style={{position: 'absolute', inset: 0}}>
      <defs><pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#D8C79C" /></pattern></defs>
      <rect width={L.winW} height={L.cH} fill="url(#dots)" />
      <rect x={14} y={14} width={L.winW - 28} height={L.cH - 28} rx={18} fill="none" stroke={K.gold} strokeWidth={3} />
    </svg>
    <div style={{position: 'absolute', left: 0, top: 34, width: L.winW, height: L.cH - 60}}>{children}</div>
  </AbsoluteFill>
);

// rewind swoop between the hook and the start (VHS-like streaks + ◀◀)
export const Rewind: React.FC<{p: number}> = ({p}) => {
  if (p <= 0 || p >= 1) return null;
  const a = Math.sin(p * Math.PI);
  return (
    <AbsoluteFill style={{background: `rgba(10,8,40,${0.55 * a})`}}>
      {Array.from({length: 9}, (_, i) => (
        <div key={i} style={{position: 'absolute', left: ((i * 137 + p * 2600) % 1300) - 300, top: 40 + i * 82, width: 260 + (i % 3) * 120, height: 6 + (i % 2) * 6,
          background: i % 2 ? K.cyan : K.mag, opacity: 0.6 * a, borderRadius: 4}} />))}
      <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: a}}>
        <svg width={260} height={160} viewBox="0 0 260 160"><path d="M 125 20 L 20 80 L 125 140 Z M 240 20 L 135 80 L 240 140 Z" fill="#fff" /></svg>
      </div>
    </AbsoluteFill>
  );
};

// ---------- mini timeline under the window: playhead ridden by the bee, a keyframe diamond for every keyword ----------
export const MiniTimeline: React.FC<{dur: number; marks: number[]; o?: number}> = ({dur, marks, o = 1}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps, x0 = 110, x1 = 970, y = L.tlY;
  const X = (s: number) => x0 + (x1 - x0) * clamp(s / dur);
  const ph = X(t);
  if (o <= 0.001) return null;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible', opacity: o}}>
      <line x1={x0} y1={y} x2={x1} y2={y} stroke="#ffffff33" strokeWidth={6} strokeLinecap="round" />
      <line x1={x0} y1={y} x2={ph} y2={y} stroke={K.neon} strokeWidth={6} strokeLinecap="round" />
      {Array.from({length: 44}, (_, i) => <line key={i} x1={x0 + i * 20} y1={y + 10} x2={x0 + i * 20} y2={y + (i % 5 ? 16 : 22)} stroke="#ffffff40" strokeWidth={2} />)}
      {marks.map((m, i) => {
        const on = t >= m, q = on ? spr(f, fps, m * fps, 260, 12) : 0;
        return <g key={i} transform={`translate(${X(m)} ${y}) rotate(45) scale(${on ? 0.8 + 0.4 * q : 0.8})`}>
          <rect x={-9} y={-9} width={18} height={18} fill={on ? K.gold : K.bg} stroke={on ? '#FFF2B8' : '#ffffff66'} strokeWidth={2.5} /></g>;
      })}
      <line x1={ph} y1={y - 16} x2={ph} y2={y + 18} stroke={K.mag} strokeWidth={3} />
      <g transform={`translate(${ph - 26} ${y - 56 + 2 * Math.sin(f / 4)})`}><foreignObject width={60} height={60}><Bee s={54} flap={f} /></foreignObject></g>
    </svg>
  );
};

// ---------- keyword pill (one at a time, its English term + a keyframe diamond) ----------
export const activePill = (pills: {t: number; text: string}[], t: number, until: number) =>
  pills.findIndex((p, j) => t >= p.t && t < Math.min(p.t + 2.4, pills[j + 1]?.t ?? 1e9, until));
export const Pills: React.FC<{pills: {t: number; text: string}[]; until: number; o?: number}> = ({pills, until, o: oo = 1}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const i = activePill(pills, t, until);
  if (i < 0 || oo <= 0.001) return null;
  const p = pills[i], q = spr(f, fps, p.t * fps, 220, 13), o = 1 - lin(t, Math.min(p.t + 2.4, until) - 0.25, Math.min(p.t + 2.4, until));
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: L.pillY, height: 84, display: 'flex', justifyContent: 'center', alignItems: 'center', opacity: o * oo}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 16, padding: '10px 30px 10px 22px', borderRadius: 50, direction: 'ltr',
        background: `linear-gradient(90deg, ${K.mag}, ${K.violet})`, boxShadow: `0 0 30px ${K.mag}77`, transform: `scale(${0.6 + 0.4 * q})`}}>
        <svg width={34} height={34} viewBox="0 0 34 34"><rect x={7} y={7} width={20} height={20} transform="rotate(45 17 17)" fill={K.gold} stroke="#FFF2B8" strokeWidth={2.5} /></svg>
        <span style={{fontFamily: EN, fontWeight: 800, fontSize: 44, color: '#fff', whiteSpace: 'nowrap'}}>{p.text}</span>
      </div>
    </div>
  );
};

// ---------- captions: max 4 words, current word gold, one line that shrinks to fit ----------
type W = {w: string; start: number; end: number};
const lat = (w: string) => /^[A-Za-z0-9\-.,:'"/%]+$/.test(w);
export const McCaptions: React.FC<{words: W[]; hide: (t: number) => boolean}> = ({words, hide}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  if (hide(t)) return null;
  const lines: W[][] = [];
  let cur: W[] = [];
  words.forEach((w, i) => {
    cur.push(w);
    const gap = i + 1 < words.length ? words[i + 1].start - w.end : 9;
    if (cur.length >= 4 || gap > 0.5 || /[.!?؟،]$/.test(w.w)) { lines.push(cur); cur = []; }
  });
  if (cur.length) lines.push(cur);
  const line = lines.find((l) => t >= l[0].start - 0.05 && t <= l[l.length - 1].end + 0.3);
  if (!line) return null;
  const chars = line.reduce((a, w) => a + [...w.w].length + 1, 0);
  const size = Math.min(70, Math.floor(1700 / Math.max(10, chars)));
  // group consecutive Latin words into one LTR run
  const groups: {ltr: boolean; ws: W[]}[] = [];
  line.forEach((w) => { const l = lat(w.w); const g = groups[groups.length - 1]; if (g && g.ltr && l) g.ws.push(w); else groups.push({ltr: l, ws: [w]}); });
  const q = spr(f, fps, line[0].start * fps, 240, 16);
  const one = (w: W, k: number) => {
    const on = t >= w.start && t <= w.end + 0.05;
    return <span key={k} style={{color: on ? K.gold : '#fff', display: 'inline-block', transform: `scale(${on ? 1.06 : 1})`, margin: lat(w.w) ? '0 0.24em' : '0 0.14em',   // English words had almost no space between them
      fontFamily: lat(w.w) ? EN : AR, fontWeight: lat(w.w) ? 800 : 900}}>{w.w.replace(/[.،,]$/, '')}</span>;
  };
  return (
    <div style={{position: 'absolute', left: 30, right: 30, top: L.capY, height: L.capH, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{direction: 'rtl', fontSize: size, lineHeight: 1.3, whiteSpace: 'nowrap', padding: '8px 30px', borderRadius: 26, background: 'rgba(8,10,34,0.72)',
        border: '2px solid #ffffff1F', textShadow: '0 4px 14px rgba(0,0,0,0.7)', transform: `translateY(${(1 - q) * 16}px)`, opacity: Math.min(1, q * 1.6)}}>
        {groups.map((g, i) => g.ltr ? <span key={i} style={{direction: 'ltr', unicodeBidi: 'isolate', display: 'inline-block'}}>{g.ws.map((w, k) => one(w, k))}</span>
          : <React.Fragment key={i}>{g.ws.map((w, k) => one(w, i * 10 + k))}</React.Fragment>)}
      </div>
    </div>
  );
};

// ---------- 25-diamond course strip (episode lit, like the thumbnails) ----------
export const Strip: React.FC<{ep: number}> = ({ep}) => {
  const f = useCurrentFrame();
  const n = 25, x0 = 70, x1 = 1010, y = L.stripY + 30;
  const X = (i: number) => x0 + (x1 - x0) * i / (n - 1);
  const cur = Math.min(ep, 25);
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      <line x1={x0} y1={y} x2={x1} y2={y} stroke="#ffffff30" strokeWidth={3} />
      <line x1={x0} y1={y} x2={X(cur - 1)} y2={y} stroke={K.gold} strokeWidth={3} />
      {Array.from({length: n}, (_, i) => {
        const me = i === cur - 1 && ep <= 25, done = i < cur - 1 || ep > 25;
        const s = me ? 1.9 + 0.08 * Math.sin(f / 8) : 1;
        return (
          <g key={i} transform={`translate(${X(i)} ${y}) rotate(45) scale(${s})`}>
            <rect x={-8} y={-8} width={16} height={16} fill={me ? K.gold : done ? K.gold : K.bg} stroke={me ? '#FFF2B8' : done ? K.gold : '#ffffff70'} strokeWidth={me ? 1.6 : 2} />
          </g>);
      })}
      {ep <= 25 ? <text x={X(cur - 1)} y={y + 9} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={22} fill="#241B3A">{cur}</text> : null}
    </svg>
  );
};

// ---------- footer: face + handles (Aly 2026-11-22: YT / TikTok / IG @alyshorosh + FB aly.shorosh, no LinkedIn/Behance) ----------
export const Footer: React.FC<{dir: string}> = ({dir}) => {
  const ic = (n: string) => <Img src={staticFile(`${dir}/${n}.png`)} style={{width: 40, height: 40, objectFit: 'contain'}} />;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: L.footY, height: 80, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 14, direction: 'ltr'}}>
      <Img src={staticFile(`${dir}/face.png`)} style={{width: 66, height: 66, borderRadius: 33, border: `3px solid ${K.gold}`, objectFit: 'cover'}} />
      {ic('youtube')}{ic('tiktok')}{ic('instagram')}
      <span style={{fontFamily: EN, fontWeight: 700, fontSize: 30, color: '#fff'}}>@alyshorosh</span>
      <div style={{width: 2, height: 36, background: '#ffffff44', margin: '0 4px'}} />
      {ic('facebook')}
      <span style={{fontFamily: EN, fontWeight: 700, fontSize: 30, color: '#fff'}}>aly.shorosh</span>
    </div>
  );
};

// ---------- end card inside the window: episode thumbnail + QR (never a YouTube QR without its thumbnail) ----------
export const EndCard: React.FC<{thumb: string; qr: string; ep: number}> = ({thumb, qr, ep}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = spr(f, fps, 0, 140, 15), b = spr(f, fps, 8, 160, 13);
  return (
    <AbsoluteFill style={{background: `linear-gradient(170deg, #121845, #0A0C24)`}}>
      <Img src={staticFile(thumb)} style={{position: 'absolute', left: 30, top: 26, width: 940, height: 529, borderRadius: 20, objectFit: 'cover',
        boxShadow: `0 0 0 4px ${K.gold}, 0 20px 50px rgba(0,0,0,0.6)`, transform: `scale(${0.8 + 0.2 * a})`, opacity: a}} />
      <div style={{position: 'absolute', left: 30, top: 580, width: 940, height: 180, display: 'flex', alignItems: 'center', gap: 28, direction: 'rtl', opacity: b,
        transform: `translateY(${(1 - b) * 30}px)`}}>
        <div style={{flex: 1}}>
          <div style={{fontFamily: SF, fontSize: 64, color: K.gold, lineHeight: 1.2}}>{ep > 25 ? 'الختام كامل' : `الحلقة ${ep} كاملة`}</div>
          <div style={{fontFamily: AR, fontWeight: 800, fontSize: 34, color: '#fff'}}>{bi('على القناة · امسح الكود')}</div>
        </div>
        <Img src={staticFile(qr)} style={{width: 170, height: 170, borderRadius: 14, border: `5px solid #fff`}} />
      </div>
    </AbsoluteFill>
  );
};

// a clip that only exists in [at, at+d] (frames)
export const Clip: React.FC<{at: number; d: number; children: React.ReactNode}> = ({at, d, children}) => {
  const {fps} = useVideoConfig();
  return <Sequence from={Math.round(at * fps)} durationInFrames={Math.max(1, Math.round(d * fps))} layout="none">{children}</Sequence>;
};

// ---------- SPLIT info (review 1, «حاسس الفيديوهات متوهاني»): beside the small course screen, says where you are ----------
export const SplitInfo: React.FC<{o: number; hook: boolean; ep: number; tcText: string; name: string; pill: string | null}> = ({o, hook, ep, tcText, name, pill}) => {
  if (o <= 0.001) return null;
  const left = L.miniX + L.miniW + 18, w = L.winW - left - 12;
  const arrowL = <svg width={30} height={30} viewBox="0 0 30 30"><path d="M 26 4 L 4 15 L 26 26 Z" fill={hook ? '#1A1238' : K.neon} /></svg>;
  return (
    <div style={{position: 'absolute', left, top: L.miniY, width: w, height: L.miniH, display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center',
      gap: 14, opacity: o}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 10, direction: 'ltr', padding: '6px 20px 6px 14px', borderRadius: 40,
        background: hook ? K.gold : 'transparent', border: `3px solid ${hook ? K.gold : K.neon}`}}>
        {arrowL}
        <span style={{fontFamily: AR, fontWeight: 900, fontSize: 32, color: hook ? '#1A1238' : '#fff', direction: 'rtl', whiteSpace: 'nowrap'}}>
          {hook ? 'لقطة من قدّام في الفيديو' : 'شاشة الكورس'}</span>
      </div>
      <div style={{fontFamily: EN, fontWeight: 700, fontSize: 26, color: K.soft, direction: 'ltr', whiteSpace: 'nowrap'}}>{`EP ${ep > 25 ? 'END' : String(ep).padStart(2, '0')}  ·  ${tcText}`}</div>
      {pill ? (
        <div style={{display: 'flex', alignItems: 'center', gap: 10, padding: '6px 22px 6px 16px', borderRadius: 40, direction: 'ltr',
          background: `linear-gradient(90deg, ${K.mag}, ${K.violet})`, boxShadow: `0 0 20px ${K.mag}66`}}>
          <svg width={24} height={24} viewBox="0 0 34 34"><rect x={7} y={7} width={20} height={20} transform="rotate(45 17 17)" fill={K.gold} stroke="#FFF2B8" strokeWidth={2.5} /></svg>
          <span style={{fontFamily: EN, fontWeight: 800, fontSize: 30, color: '#fff', whiteSpace: 'nowrap'}}>{pill}</span>
        </div>) : (
        <div style={{display: 'flex', alignItems: 'center', gap: 10, direction: 'ltr'}}>
          <svg width={24} height={24} viewBox="0 0 30 30"><path d="M 4 6 L 26 6 L 15 26 Z" fill={K.gold} /></svg>
          <span style={{fontFamily: EN, fontWeight: 800, fontSize: 26, color: K.gold, whiteSpace: 'nowrap'}}>{`Artboard · ${name}`}</span>
        </div>)}
    </div>
  );
};
