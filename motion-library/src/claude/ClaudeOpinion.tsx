import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {z} from 'zod';
import {fontCss} from '../blocks/theme';
import {AR, EN, ease} from '../film/kit';
import {Topics56} from './Topics56';

// "Claude's opinion" teaser for Aly's motion graphics course (2026-12-04).
// A talking Claude character (the spark with a face, mouth = voice envelope) on the LEFT, one data board per sentence on
// the RIGHT. Voice = ElevenLabs (voice Sattar, eleven_v4). Every number comes from the course analysis
// (projects/2026-10-20 youtube motionGraphics course/تحليل_الكورس.html). Times = word times of the generated voice.
// Props: tools/recipes/motioncourse/claude_teaser_props.py
export const claudeOpinionSchema = z.object({
  duration: z.number().default(92),
  env: z.array(z.number()).default([]),
  voice: z.string().default('projects/claudeop/voice.mp3'),
  music: z.string().default('projects/claudeop/music.mp3'),
  // v2: [new0, new1, old0, old1] -> board time (v1 voice time; 200+ = stats board, 300+ = topic-videos board)
  warp: z.array(z.array(z.number())).default([]),
  stats: z.record(z.string(), z.number()).default({}),
  topics: z.record(z.string(), z.number()).default({}),
  // v3 (Aly: «اكتب عنوان كل موضوع على كل لون»): treemap of the 16 fields [x, y, w, h, key, name, minutes] in a 1090x300 box
  fields: z.array(z.tuple([z.number(), z.number(), z.number(), z.number(), z.string(), z.string(), z.number()])).default([]),
  // v3 (Aly: الـ 56 موضوع + «جملة واحدة»): montage of the 56 topics in board time 400+ (Topics56.tsx); loud = video seconds of music-only
  mont: z.object({t0: z.number(), start: z.number(), per: z.number(), w56: z.number(), w25: z.number(), items: z.array(z.tuple([z.string(), z.number()])),
    vids: z.array(z.tuple([z.number(), z.string()]))}).optional(),
  loud: z.array(z.number()).default([]),
  vlist: z.array(z.tuple([z.string(), z.number()])).default([]),
  // v3b: free HUMAN voice (Wikimedia Commons pronunciations), one English word per topic, own track (not in the mouth env)
  words: z.string().optional(),
});
type Props = z.infer<typeof claudeOpinionSchema>;

const K = {bg: '#F4EFE6', bg2: '#E9E0CF', ink: '#1F1E1C', dim: '#7A746A', line: '#DCD2C0', card: '#FFFCF6', clay: '#D97757', clayD: '#B4553A',
  aly: '#6B4EFF', alyL: '#E6E0FF', grey: '#C3BBAE', ok: '#2E9E6A', warn: '#E09B00', none: '#EAE3D6'};
const P = 'projects/claudeop/';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ap = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], {...cl, easing: ease});
const vis = (t: number, a: number, b: number) => Math.min(ap(t, a, 0.4), 1 - ap(t, b - 0.35, 0.35));
const en = (s: string) => <span style={{fontFamily: EN, direction: 'ltr', unicodeBidi: 'isolate'}}>{s}</span>;
const mx = (s: string) => s.split(/([A-Za-z0-9][A-Za-z0-9 .&+\-]*[A-Za-z0-9]|[A-Za-z0-9])/).map((p, i) => (i % 2 ? <React.Fragment key={i}>{en(p)}</React.Fragment> : p));
const ar = (size: number, color = K.ink, weight = 800): React.CSSProperties => ({fontFamily: AR, fontSize: size, color, fontWeight: weight, direction: 'rtl', lineHeight: 1.25});
const BX = 700, BR = 1810; // board zone (x); character zone = x 110..640

// Scene windows (seconds, from the voice's word times).
const SC = {hook: [0, 8.55], progs: [8.55, 16.2], len: [16.2, 23.9], cov: [23.9, 31.35], mat: [31.35, 37.2], zero: [37.2, 45.55],
  graph: [45.55, 50.6], prep: [50.6, 56.9], areas: [56.9, 61.4], real: [61.4, 66.95], y26: [66.95, 72.45], honest: [72.45, 78.35],
  rec: [78.35, 84.6], end: [86.4, 92], stats: [200, 207.8], vids: [300, 304.4]} as const;

// ---------------- Claude character ----------------
const RAYS = [40, 30, 44, 34, 42, 28, 38, 46, 32, 40, 30, 36];
const Claude: React.FC<{t: number; a: number; happy: boolean; x: number; y: number; s: number}> = ({t, a, happy, x, y, s}) => {
  const bob = Math.sin(t * 1.7) * 7;
  const tilt = Math.sin(t * 0.8) * 4 + a * 3;
  const ph = t % 3.4; const blink = ph > 3.25 ? 0.12 : 1;
  const mw = 24 + a * 12, mh = 3 + a * 20;
  return (
    <div style={{position: 'absolute', left: x - 230 * s, top: y - 230 * s, width: 460 * s, height: 460 * s}}>
      <svg width={460 * s} height={460 * s} viewBox="-115 -115 230 230" style={{overflow: 'visible'}}>
        <ellipse cx={0} cy={108} rx={70 - bob * 1.2} ry={9} fill="rgba(60,40,20,0.13)" />
        <g transform={`translate(0 ${bob}) rotate(${tilt})`}>
          <g transform={`rotate(${t * 7})`}>
            {RAYS.map((l, i) => {
              const L = (l * 2.05) * (1 + 0.07 * a * Math.sin(i * 1.7 + t * 9));
              return <rect key={i} x={-9} y={-L} width={18} height={L} rx={9} fill={K.clay} transform={`rotate(${i * 30 + (i % 2) * 6})`} />;
            })}
          </g>
          <circle r={60} fill={K.card} stroke={K.clayD} strokeWidth={3} />
          {happy ? (
            <g stroke={K.ink} strokeWidth={5} fill="none" strokeLinecap="round">
              <path d="M -30 -10 Q -21 -22 -12 -10" /><path d="M 14 -10 Q 23 -22 32 -10" />
            </g>
          ) : (
            <g fill={K.ink}>
              <ellipse cx={-20} cy={-10} rx={8} ry={12 * blink} /><ellipse cx={23} cy={-10} rx={8} ry={12 * blink} />
              {blink > 0.5 ? <><circle cx={-17} cy={-14} r={2.6} fill="#fff" /><circle cx={26} cy={-14} r={2.6} fill="#fff" /></> : null}
            </g>
          )}
          <ellipse cx={2} cy={24} rx={mw / 2} ry={mh / 2 + 1.5} fill="#5A2418" />
          {mh > 10 ? <ellipse cx={2} cy={24 + mh / 4} rx={mw / 3.4} ry={mh / 5} fill="#E5806A" /> : null}
          <ellipse cx={-38} cy={16} rx={9} ry={5} fill="#F2A38C" opacity={0.6} /><ellipse cx={42} cy={16} rx={9} ry={5} fill="#F2A38C" opacity={0.6} />
        </g>
      </svg>
    </div>
  );
};

// ---------------- small parts ----------------
const Pill: React.FC<{children: React.ReactNode; bg?: string; c?: string; size?: number; style?: React.CSSProperties}> = ({children, bg = K.card, c = K.ink, size = 30, style}) => (
  <div style={{display: 'inline-flex', alignItems: 'center', gap: 10, padding: `${size * 0.22}px ${size * 0.6}px`, borderRadius: size, background: bg, color: c,
    fontFamily: AR, fontWeight: 800, fontSize: size, direction: 'rtl', whiteSpace: 'nowrap', boxShadow: '0 6px 18px rgba(80,60,30,0.10)', ...style}}>{children}</div>
);
const Title: React.FC<{t: number; a: number; children: React.ReactNode}> = ({t, a, children}) => (
  <div style={{position: 'absolute', right: 1920 - BR, top: 150, opacity: ap(t, a), transform: `translateY(${(1 - ap(t, a)) * 16}px)`, ...ar(44, K.ink, 900)}}>{children}</div>
);
const Src: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div style={{position: 'absolute', right: 1920 - BR, left: BX, top: 880, textAlign: 'right', ...ar(19, K.dim, 600)}}>{children}</div>
);
const Board: React.FC<{t: number; w: readonly [number, number]; children: React.ReactNode}> = ({t, w, children}) => {
  const v = vis(t, w[0], w[1]);
  if (v <= 0) return null;
  return <AbsoluteFill style={{opacity: v, transform: `translateX(${(1 - ap(t, w[0], 0.5)) * -40}px)`}}>{children}</AbsoluteFill>;
};
const count = (t: number, a: number, d: number, to: number) => Math.round(to * ap(t, a, d));
const hmsS = (s: number) => `${Math.floor(s / 3600)}:${String(Math.floor((s % 3600) / 60)).padStart(2, '0')}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

// ---------------- data (from the analysis) ----------------
const PROG = ['علي شُرُش', 'Almentor AE', 'Almentor Motion', 'AUC', 'Domestika', 'SoM Kickstart', 'SoM Bootcamp', 'SoM Expression', 'Ben Marriott', 'UCSD', 'FIT', 'VFS'];
const PLACE = ['مصر · ببلاش', 'عربي', 'عربي', 'مصر · حضوري', 'إسبانيا', 'أمريكا', 'أمريكا', 'أمريكا', 'أستراليا', 'أمريكا', 'أمريكا', 'كندا'];
const TOP = ['المصطلحات وقواعد التصميم', 'الواجهة والـ Composition', 'الكي فريمز', 'الـ Easing والـ Graph Editor', 'تجهيز فوتوشوب واليستريتور', 'الكتابة والـ Text Animators',
  'Shape Layers', 'Masks + Track Mattes', 'Parenting + Null', 'الصوت والسرعة', 'تحريك الشخصيات', 'Keying + Roto', 'Tracking + Stabilize', '3D كاميرا وإضاءة',
  'Expressions', 'التصدير', 'قوانين الأنيميشن الـ 12', 'الفكرة والستوري بورد'];
const M = [[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1, 1], [0, 2, 2, 1, 0, 2, 2, 1, 2, 2, 1, 2, 2, 2, 1, 2, 0, 0], [1, 2, 2, 1, 1, 1, 2, 0, 0, 1, 0, 0, 0, 1, 0, 2, 0, 2],
  [0, 2, 0, 0, 2, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 2, 0, 0], [2, 2, 2, 0, 2, 2, 2, 2, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0], [0, 2, 2, 2, 2, 2, 0, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0],
  [0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0], [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0],
  [0, 2, 2, 0, 0, 2, 0, 2, 0, 2, 0, 0, 0, 1, 0, 2, 0, 0], [2, 0, 2, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 0, 1, 0, 2, 2], [1, 0, 0, 0, 0, 2, 0, 1, 0, 0, 2, 1, 2, 2, 0, 0, 2, 1]];
const HRS: [string, number, boolean][] = [['علي شُرُش', 9.98, true], ['SoM Expression', 24.22, false], ['SoM Bootcamp', 18.66, false], ['SoM Kickstart', 16.47, false],
  ['Domestika', 14.03, false], ['Ben Marriott', 10, false], ['Coursera', 5, false], ['Almentor AE', 2.53, true], ['Almentor Motion', 2.4, true]];
const AREAS: [string, number, string][] = [['الحركة والجراف', 88, 'anim'], ['تجهيز فوتوشوب واليستريتور', 75, 'assets'], ['الكتابة', 66, 'text'], ['Shape Layers', 54, 'shapes'],
  ['الشخصيات والـ Lip Sync', 48, 'character'], ['المصطلحات والتصميم', 46, 'concepts'], ['واجهة البرنامج', 36, 'ui'], ['كروما وروتو وتراكينج', 32, 'vfx'],
  ['تفكيك شغل حقيقي', 32, 'breakdown'], ['الـ 3D', 27, '3d'], ['التشطيب والبلاجنز', 20, 'finish'], ['Masks + Mattes', 19, 'masks']];
const LIT: Record<string, number> = {text: 57.72, character: 58.32, vfx: 59.22, '3d': 60.68};
const SRC: [number, number, boolean, string][] = [[0, 8653, false, 'قديم'], [8653, 16043, false, 'قديم'], [16043, 19120, true, '2026'], [19120, 21315, false, 'قديم'],
  [21315, 34920, true, '2026'], [34920, 35925, false, 'قديم']];

const VIDS: [string, number][] = [["يعني إيه جرافيك وموشن جرافيك", 26], ["المصطلحات: الريزوليوشن والـ Aspect والفريم ريت", 16], ["واجهة After Effects وأول Composition", 36], ["أول أنيميشن: النحلة والكي فريمز", 42], ["الرندر والتصدير", 29], ["فوتوشوب للموشن", 51], ["اليستريتور للموشن", 24], ["الكي فريمز والـ Graph Editor", 42], ["الكتابة والعربي في After Effects", 32], ["تحريك الكتابة: Text Animators", 45], ["Parenting + Null Object", 11], ["Shape Layers: الـ Pen والمورف", 30], ["Shape Layers متقدم + تفكيك شغل حقيقي", 41], ["Track Mattes + Masks", 19], ["تفكيك شغل حقيقي: هاري بوتر 2013", 15], ["الصوت والسرعة: Time Remapping", 8], ["تحريك الشخصيات: DUIK + RubberHose", 30], ["الكروما والروتو والرسم على الفيديو", 16], ["الـ 3D في After Effects", 31], ["Lip Sync بالـ Expressions", 18], ["التشطيب: Blending + Layer Styles + بلاجنز", 20], ["Content-Aware + Tracking + Stabilizer", 17]];
const ROWS: [number, string][] = [[0, "concepts"], [840, "concepts"], [1200, "concepts"], [1380, "concepts"], [1560, "concepts"], [2550, "ui"], [3120, "ui"], [3480, "ui"], [3780, "ui"], [4200, "ui"], [4740, "anim"], [6360, "anim"], [7260, "export"], [7620, "export"], [8040, "practice"], [9000, "assets"], [9780, "assets"], [12047, "assets"], [13500, "concepts"], [13740, "anim"], [14520, "anim"], [15600, "anim"], [15840, "practice"], [16043, "text"], [17400, "effects"], [17940, "text"], [18540, "text"], [19122, "practice"], [19200, "text"], [20640, "anim"], [21315, "shapes"], [22140, "shapes"], [23100, "shapes"], [24120, "shapes"], [24540, "breakdown"], [25560, "masks"], [26220, "masks"], [26700, "breakdown"], [27600, "audio"], [27810, "audio"], [28080, "character"], [29040, "character"], [29850, "vfx"], [30060, "vfx"], [30540, "vfx"], [30780, "3d"], [31680, "3d"], [32400, "export"], [32640, "character"], [33720, "finish"], [34020, "finish"], [34320, "finish"], [34680, "finish"], [34920, "vfx"], [35100, "vfx"], [35760, "vfx"]];
const ACOL: Record<string, string> = {concepts: '#5c9dff', ui: '#8899aa', anim: '#7c5cff', export: '#c0392b', practice: '#b8a98c', assets: '#2bb3a3', text: '#ff8a3d',
  effects: '#f08c00', shapes: '#e8b400', breakdown: '#b06cd9', masks: '#4c6ef5', audio: '#12b886', character: '#ff5c8a', vfx: '#29a35a', '3d': '#00a3cc', finish: '#d97a5c'};

// ---------------- scenes ----------------
const Hook: React.FC<{t: number}> = ({t}) => {
  const scan = ap(t, 0.78, 3.6);
  return (
    <Board t={t} w={SC.hook}>
      <div style={{position: 'absolute', right: 1920 - BR, top: 165, opacity: ap(t, 1.2)}}>
        <Pill bg={K.alyL} c={K.aly} size={34}>كورس الموشن جرافيك · علي شُرُش</Pill>
      </div>
      {/* the transcript page being read */}
      <div style={{position: 'absolute', left: 1300, top: 270, width: 500, height: 560, background: K.card, borderRadius: 22, boxShadow: '0 16px 40px rgba(80,60,30,0.14)', overflow: 'hidden'}}>
        {Array.from({length: 17}).map((_, i) => {
          const w = 70 + ((i * 37) % 28);
          const read = scan * 17 > i;
          return <div key={i} style={{position: 'absolute', right: 34, top: 36 + i * 30, width: `${w}%`, height: 12, borderRadius: 6, background: read ? K.clay : K.line, opacity: read ? 0.55 : 1}} />;
        })}
        <div style={{position: 'absolute', left: 0, right: 0, top: 26 + scan * 510, height: 34, background: 'rgba(217,119,87,0.18)', borderTop: `3px solid ${K.clay}`}} />
      </div>
      <div style={{position: 'absolute', left: BX + 40, top: 300, width: 520, display: 'flex', flexDirection: 'column', gap: 50}}>
        <div style={{opacity: ap(t, 5.0)}}>
          <div style={{fontFamily: EN, fontWeight: 800, fontSize: 112, color: K.ink, direction: 'ltr', textAlign: 'right'}}>{hmsS(35924 * ap(t, 5.1, 1.1))}</div>
          <div style={{...ar(34, K.dim, 700), textAlign: 'right'}}>مدة الكورس كله</div>
        </div>
        <div style={{opacity: ap(t, 6.8)}}>
          <div style={{fontFamily: EN, fontWeight: 800, fontSize: 112, color: K.clay, direction: 'ltr', textAlign: 'right'}}>{count(t, 6.9, 1.1, 70395).toLocaleString('en-US')}</div>
          <div style={{...ar(34, K.dim, 700), textAlign: 'right'}}>كلمة قريتها</div>
        </div>
      </div>
    </Board>
  );
};

const Progs: React.FC<{t: number}> = ({t}) => {
  const hi = (i: number) => (i === 3 ? 12.12 : i === 1 || i === 2 ? 13.2 : i === 4 ? 14.06 : i >= 5 && i <= 7 ? 14.9 : 99);
  return (
    <Board t={t} w={SC.progs}>
      <Title t={t} a={8.66}>قارنته بـ {en('11')} كورس ومعهد</Title>
      <div style={{position: 'absolute', left: BX + 30, right: 1920 - BR, top: 250, display: 'flex', flexWrap: 'wrap', gap: 18, direction: 'rtl'}}>
        {PROG.slice(1).map((n, k) => {
          const i = k + 1; const a = ap(t, 9.2 + k * 0.12, 0.35); const h = ap(t, hi(i), 0.3);
          return (
            <div key={i} style={{width: 340, height: 120, borderRadius: 22, background: h > 0 ? `rgba(217,119,87,${0.12 + 0.88 * h})` : K.card, opacity: a,
              transform: `scale(${0.85 + 0.15 * a + 0.05 * h})`, boxShadow: '0 8px 22px rgba(80,60,30,0.10)', display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', gap: 4}}>
              <div style={{fontFamily: EN, fontWeight: 800, fontSize: 30, color: h > 0.5 ? '#fff' : K.ink}}>{n}</div>
              <div style={{...ar(22, h > 0.5 ? '#fff' : K.dim, 700)}}>{PLACE[i]}</div>
            </div>
          );
        })}
      </div>
      <Src>المصادر: صفحات الكورسات الرسمية (اللينكات في الوصف)</Src>
    </Board>
  );
};

const Len: React.FC<{t: number}> = ({t}) => {
  const max = 24.22, W = 640, x0 = BR - 330; // bars grow leftwards from x0
  const ri = (i: number) => 255 + i * 66;
  const four = ap(t, 21.3, 0.5);
  return (
    <Board t={t} w={SC.len}>
      <Title t={t} a={16.3}>عدد ساعات كل كورس</Title>
      {HRS.map(([n, h, arab], i) => {
        const g = ap(t, 17.2 + i * 0.1, 0.8); const me = i === 0;
        return (
          <React.Fragment key={n}>
            <div style={{position: 'absolute', right: 1920 - BR, top: ri(i), width: 320, height: 50, display: 'flex', alignItems: 'center', justifyContent: 'flex-start', gap: 10, direction: 'rtl'}}>
              <span style={{fontFamily: me ? AR : EN, fontWeight: 800, fontSize: me ? 30 : 26, color: me ? K.aly : K.ink, whiteSpace: 'nowrap'}}>{n}</span>
              {arab && !me ? <span style={{...ar(18, K.clayD, 800), background: '#FBE3D9', borderRadius: 10, padding: '1px 10px'}}>عربي</span> : null}
            </div>
            <div style={{position: 'absolute', left: x0 - (h / max) * W * g, top: ri(i) + 8, width: (h / max) * W * g, height: 34, borderRadius: 10, background: me ? K.aly : arab ? K.clay : K.grey}} />
            <div style={{position: 'absolute', left: x0 - (h / max) * W * g - 110, top: ri(i) + 6, width: 100, textAlign: 'right', fontFamily: EN, fontWeight: 800, fontSize: 26, color: K.ink, opacity: g}}>
              {Math.floor(h)}:{String(Math.round((h % 1) * 60)).padStart(2, '0')}</div>
          </React.Fragment>
        );
      })}
      {/* x4: Aly vs the Arabic Almentor courses, beside Aly's bar (nothing over the labels) */}
      <div style={{position: 'absolute', right: 1920 - (x0 - (9.98 / max) * W - 125), top: ri(0) - 6, opacity: four, transform: `scale(${0.6 + 0.4 * four})`, transformOrigin: 'right center'}}>
        <Pill bg={K.aly} c="#fff" size={26}>{en('×4')} قد {en('Almentor')}</Pill></div>
      <Src>{en('AUC')}: {en('80')} ساعة بس حضوري · الأرقام من صفحات الكورسات</Src>
    </Board>
  );
};

const Ring: React.FC<{t: number; a: number; p: number; n: string; head: string; logo?: string; c: string}> = ({t, a, p, n, head, logo, c}) => {
  const g = ap(t, a, 1.1); const r = 130, L = 2 * Math.PI * r;
  return (
    <div style={{width: 470, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16, opacity: ap(t, a - 0.6)}}>
      <div style={{position: 'relative', width: 320, height: 320}}>
        <svg width={320} height={320} viewBox="-160 -160 320 320">
          <circle r={r} fill="none" stroke={K.line} strokeWidth={28} />
          <circle r={r} fill="none" stroke={c} strokeWidth={28} strokeLinecap="round" strokeDasharray={`${L * (p / 100) * g} ${L}`} transform="rotate(-90)" />
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
          {logo ? <Img src={staticFile(P + logo)} style={{width: 64, height: 64, marginBottom: 4}} /> : null}
          <div style={{fontFamily: EN, fontWeight: 800, fontSize: 84, color: K.ink, lineHeight: 1}}>{Math.round(p * g)}%</div>
        </div>
      </div>
      <div style={{...ar(32, K.ink, 900), textAlign: 'center'}}>{head}</div>
      <div style={{...ar(24, K.dim, 700)}}>{n}</div>
    </div>
  );
};
const Cov: React.FC<{t: number}> = ({t}) => (
  <Board t={t} w={SC.cov}>
    <Title t={t} a={24.0}>التغطية</Title>
    <div style={{position: 'absolute', left: BX + 20, right: 1920 - BR, top: 250, display: 'flex', justifyContent: 'space-around', direction: 'rtl'}}>
      <Ring t={t} a={26.1} p={83} c={K.aly} logo="after-effects.svg" head={'امتحان Adobe الرسمي'} n={'34 من 41 بند اتشرح'} />
      <Ring t={t} a={29.1} p={80} c={K.clay} head="كورس Domestika" n={'20 من 25 درس'} />
    </div>
    <Src>{en('certifiedprofessional.adobe.com/after-effects')} · {en('domestika.org/en/courses/304')} · اتحسب اللي اتشرح بس، مش اللي اتذكر</Src>
  </Board>
);

const Mat: React.FC<{t: number}> = ({t}) => {
  const cw = 52, rh = 27, lx = BR - 330, top = 340; // label column at right; columns go leftwards from lx
  const colX = (j: number) => lx - (j + 1) * cw;
  const full = ap(t, 33.7, 0.4), part = ap(t, 35.0, 0.4);
  return (
    <Board t={t} w={SC.mat}>
      <Title t={t} a={31.4}>{en('18')} موضوع أساسي × {en('12')} كورس</Title>
      {PROG.map((n, j) => (
        <div key={j} style={{position: 'absolute', left: colX(j) + cw / 2 - 10, top: top - 16, transformOrigin: '0 0', transform: 'rotate(-58deg)', whiteSpace: 'nowrap',
          fontFamily: j === 0 ? AR : EN, fontWeight: 800, fontSize: j === 0 ? 22 : 17, color: j === 0 ? K.aly : K.ink, opacity: ap(t, 31.6 + j * 0.06)}}>{n}</div>
      ))}
      <div style={{position: 'absolute', left: colX(0) - 3, top: top - 4, width: cw + 6, height: rh * 19 + 10, border: `4px solid ${K.aly}`, borderRadius: 12, opacity: ap(t, 32.2)}} />
      {TOP.map((tp, i) => {
        const v0 = M[0][i];
        const glow = v0 === 2 ? full : part;
        return (
          <React.Fragment key={i}>
            <div style={{position: 'absolute', left: lx + 10, top: top + i * rh, width: 320, height: rh, textAlign: 'right', ...ar(19, K.ink, 700), lineHeight: `${rh}px`, whiteSpace: 'nowrap',
              background: glow > 0 ? (v0 === 2 ? `rgba(46,158,106,${0.16 * glow})` : `rgba(224,155,0,${0.25 * glow})`) : 'transparent', borderRadius: 6, paddingRight: 6}}>{mx(tp)}</div>
            {PROG.map((_, j) => {
              const v = M[j][i]; const a = ap(t, 31.7 + j * 0.11 + i * 0.012, 0.25);
              return <div key={j} style={{position: 'absolute', left: colX(j) + 6, top: top + i * rh + 3, width: cw - 12, height: rh - 6, borderRadius: 5, opacity: a,
                background: v === 2 ? K.ok : v === 1 ? K.warn : K.none}} />;
            })}
          </React.Fragment>
        );
      })}
      {PROG.map((_, j) => {
        const s = M[j].reduce((x, y) => x + y, 0) / 2;
        return <div key={j} style={{position: 'absolute', left: colX(j), top: top + 18 * rh + 6, width: cw, textAlign: 'center', fontFamily: EN, fontWeight: 800, fontSize: j === 0 ? 24 : 20,
          color: j === 0 ? K.aly : K.ink, opacity: ap(t, 32.6)}}>{s}</div>;
      })}
      <div style={{position: 'absolute', left: BX, top: 420, display: 'flex', flexDirection: 'column', gap: 24, alignItems: 'flex-start'}}>
        <div style={{opacity: full, transform: `scale(${0.7 + 0.3 * full})`}}><Pill bg={K.ok} c="#fff" size={30}>{en('14')} كامل</Pill></div>
        <div style={{opacity: part, transform: `scale(${0.7 + 0.3 * part})`}}><Pill bg={K.warn} c="#fff" size={30}>{en('4')} جزء</Pill></div>
      </div>
      <Src>أخضر = بيتشرح · أصفر = جزء أو ذكر · فاضي = مش في صفحتهم · المقارنة بعناوين المناهج، مش بعمق الشرح</Src>
    </Board>
  );
};

const Bee: React.FC<{x: number; y: number; r: number; o?: number}> = ({x, y, r, o = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${r})`} opacity={o}>
    <ellipse cx={-4} cy={-16} rx={12} ry={18} fill="rgba(255,255,255,0.85)" stroke="#9fb6c8" strokeWidth={2} transform="rotate(-20)" />
    <ellipse cx={8} cy={-15} rx={10} ry={15} fill="rgba(255,255,255,0.85)" stroke="#9fb6c8" strokeWidth={2} transform="rotate(20)" />
    <ellipse rx={30} ry={20} fill="#FFC21A" stroke={K.ink} strokeWidth={3} />
    <rect x={-10} y={-19} width={8} height={38} fill={K.ink} /><rect x={6} y={-18} width={8} height={36} fill={K.ink} />
    <circle cx={30} cy={-2} r={12} fill={K.ink} /><circle cx={34} cy={-5} r={3} fill="#fff" />
  </g>
);
const Zero: React.FC<{t: number}> = ({t}) => {
  const terms = [['Keyframe', 41.0], ['Frame Rate', 41.25], ['Composition', 41.5]] as const;
  const fly = ap(t, 43.8, 1.6);
  const pt = (u: number) => {
    const x0 = 140, y0 = 330, cx = 420, cy = 40, x1 = 760, y1 = 250;
    const x = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * cx + u * u * x1; const y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * cy + u * u * y1;
    const dx = 2 * (1 - u) * (cx - x0) + 2 * u * (x1 - cx); const dy = 2 * (1 - u) * (cy - y0) + 2 * u * (y1 - cy);
    return {x, y, r: (Math.atan2(dy, dx) * 180) / Math.PI};
  };
  const b = pt(fly);
  return (
    <Board t={t} w={SC.zero}>
      <Title t={t} a={37.3}>بيبدأ من الصفر</Title>
      <div style={{position: 'absolute', right: 1920 - BR, top: 245, display: 'flex', gap: 16, direction: 'rtl'}}>
        <Pill bg={K.alyL} c={K.aly} size={28} style={{opacity: ap(t, 41.0)}}>المصطلحات</Pill>
        {terms.map(([n, a]) => <Pill key={n} size={28} style={{opacity: ap(t, a), transform: `scale(${0.7 + 0.3 * ap(t, a, 0.3)})`}}>{en(n)}</Pill>)}
      </div>
      <div style={{position: 'absolute', left: BX + 120, top: 340, width: 940, height: 480, borderRadius: 24, background: '#2A2A2E', boxShadow: '0 18px 40px rgba(0,0,0,0.25)', opacity: ap(t, 42.7), overflow: 'hidden'}}>
        <div style={{position: 'absolute', right: 24, top: 16, ...ar(26, '#cfcfd6', 800)}}>أول حركة ليك</div>
        <svg width={940} height={480} viewBox="0 0 940 480" style={{position: 'absolute', inset: 0}}>
          <g transform="translate(800 300)">
            <rect x={-4} y={0} width={8} height={170} fill="#3E9B57" />
            {Array.from({length: 7}).map((_, i) => <ellipse key={i} cx={0} cy={-38} rx={20} ry={38} fill="#FF7AA8" transform={`rotate(${i * 51.4})`} />)}
            <circle r={22} fill="#FFC21A" />
          </g>
          {fly > 0 ? [5, 4, 3, 2, 1].map((k) => { const q = pt(Math.max(0, fly - k * 0.035)); return <Bee key={k} x={q.x} y={q.y} r={q.r} o={0.1 * (6 - k) / 2} />; }) : null}
          <Bee x={b.x} y={b.y} r={b.r} />
        </svg>
        <div style={{position: 'absolute', left: 24, bottom: 16, ...ar(22, '#9a9aa6', 700)}}>في الكورس: من الساعة {en('1:19')}</div>
      </div>
    </Board>
  );
};

const Graph: React.FC<{t: number}> = ({t}) => {
  const cyc = 1.7; const u = Math.min(1, ((Math.max(0, t - 46.6)) % (cyc + 0.5)) / cyc);
  const easeS = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  const row = (y: number, f: (x: number) => number, label: string, la: number, col: string) => {
    const pts = Array.from({length: 41}).map((_, i) => `${40 + i * 7},${y + 150 - f(i / 40) * 130}`).join(' ');
    return (
      <g>
        <rect x={20} y={y} width={320} height={170} rx={12} fill="#232327" />
        {[0, 1, 2, 3].map((k) => <line key={k} x1={40} x2={320} y1={y + 20 + k * 43} y2={y + 20 + k * 43} stroke="#33333a" />)}
        <polyline points={pts} fill="none" stroke={col} strokeWidth={5} />
        <circle cx={40 + u * 280} cy={y + 150 - f(u) * 130} r={9} fill="#fff" />
        <line x1={380} x2={900} y1={y + 85} y2={y + 85} stroke="#3a3a42" strokeWidth={4} strokeDasharray="6 10" />
        {Array.from({length: 9}).map((_, k) => <circle key={k} cx={400 + f(k / 8) * 480} cy={y + 85} r={12} fill={col} opacity={0.22} />)}
        <circle cx={400 + f(u) * 480} cy={y + 85} r={30} fill={col} />
      </g>
    );
  };
  return (
    <Board t={t} w={SC.graph}>
      <Title t={t} a={45.6}>الـ {en('Graph Editor')}</Title>
      <div style={{position: 'absolute', left: BX + 120, top: 260, width: 940, height: 470, borderRadius: 24, background: '#1B1B1F', boxShadow: '0 18px 40px rgba(0,0,0,0.25)'}}>
        <svg width={940} height={470} viewBox="0 0 940 470">
          {row(40, (x) => x, 'آلية', 48.6, '#8FA3B8')}
          {row(260, easeS, 'طبيعية', 50.1, K.clay)}
        </svg>
        <div style={{position: 'absolute', right: 30, top: 44, ...ar(32, '#8FA3B8', 900), opacity: ap(t, 48.6)}}>آلية</div>
        <div style={{position: 'absolute', right: 30, top: 264, ...ar(32, K.clay, 900), opacity: ap(t, 50.1)}}>طبيعية</div>
      </div>
      <Src>نفس المسافة ونفس الوقت، بس التوزيع مختلف: النقط الباهتة = مكان الحاجة في كل فريم</Src>
    </Board>
  );
};

const Prep: React.FC<{t: number}> = ({t}) => {
  const row = M.map((r) => r[4]);
  const miss = ap(t, 54.7, 0.4);
  return (
    <Board t={t} w={SC.prep}>
      <Title t={t} a={50.7}>تجهيز الملفات قبل الحركة</Title>
      <div style={{position: 'absolute', right: 1920 - BR, top: 260, display: 'flex', alignItems: 'center', gap: 30, direction: 'rtl', opacity: ap(t, 51.3)}}>
        <Img src={staticFile(P + 'photoshop.svg')} style={{width: 110, height: 110}} />
        <div style={{width: 110, height: 110, borderRadius: 22, background: '#330000', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EN, fontWeight: 800, fontSize: 56, color: '#FF9A00'}}>Ai</div>
        <div>
          <div style={{fontFamily: EN, fontWeight: 800, fontSize: 96, color: K.ink, direction: 'ltr'}}>{`1:${String(count(t, 51.9, 0.9, 15)).padStart(2, '0')}`}</div>
          <div style={{...ar(28, K.dim, 700)}}>ساعة من الكورس</div>
        </div>
      </div>
      <div style={{position: 'absolute', right: 1920 - BR, top: 520, ...ar(32, K.ink, 900), opacity: ap(t, 53.0)}}>مين بيشرح الجزء ده؟</div>
      <div style={{position: 'absolute', right: 1920 - BR, left: BX, top: 590, display: 'flex', flexWrap: 'wrap', gap: 14, direction: 'rtl'}}>
        {PROG.map((n, j) => {
          const v = row[j]; const a = ap(t, 53.1 + j * 0.06, 0.3);
          const shake = v === 0 ? Math.sin(t * 40) * 4 * miss * (1 - ap(t, 55.4, 0.4)) : 0;
          return <div key={j} style={{width: 168, height: 72, borderRadius: 16, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: a * (v === 0 ? 1 - 0.45 * miss : 1),
            transform: `translateX(${shake}px)`, background: v === 2 ? K.ok : v === 1 ? K.warn : K.none, color: v ? '#fff' : K.dim,
            fontFamily: j === 0 ? AR : EN, fontWeight: 800, fontSize: j === 0 ? 24 : 19, textAlign: 'center', padding: 4}}>{n}</div>;
        })}
      </div>
      <div style={{position: 'absolute', left: BX, top: 780, opacity: miss}}><Pill bg={K.ink} c="#fff" size={30}>{en('7')} من {en('11')} مش في منهجهم</Pill></div>
    </Board>
  );
};

const Areas: React.FC<{t: number}> = ({t}) => {
  const W = 560, x0 = BR - 380;
  return (
    <Board t={t} w={SC.areas}>
      <Title t={t} a={57.0}>دقايق كل موضوع في الكورس</Title>
      {AREAS.map(([n, m, k], i) => {
        const g = ap(t, 57.0 + i * 0.05, 0.6); const lit = LIT[k] !== undefined ? ap(t, LIT[k], 0.3) : 0;
        const y = 240 + i * 52;
        return (
          <React.Fragment key={k}>
            <div style={{position: 'absolute', right: 1920 - BR, top: y, width: 370, textAlign: 'right', ...ar(24, lit > 0.5 ? K.clayD : K.ink, lit > 0.5 ? 900 : 700), whiteSpace: 'nowrap'}}>{mx(n)}</div>
            <div style={{position: 'absolute', left: x0 - (m / 88) * W * g, top: y + 6, width: (m / 88) * W * g, height: 28, borderRadius: 8,
              background: lit > 0 ? `rgb(${Math.round(195 + (217 - 195) * lit)},${Math.round(187 + (119 - 187) * lit)},${Math.round(174 + (87 - 174) * lit)})` : K.grey,
              transform: `scaleY(${1 + 0.25 * lit})`}} />
            <div style={{position: 'absolute', left: x0 - (m / 88) * W * g - 90, top: y + 2, width: 80, textAlign: 'right', fontFamily: EN, fontWeight: 800, fontSize: 22, color: K.ink, opacity: g}}>{m}</div>
          </React.Fragment>
        );
      })}
      <Src>بالدقيقة، من الـ {en('transcript')} · من غير مراجعة تاسكات الطلبة</Src>
    </Board>
  );
};

const LAY = [['الخلفية', '#3B4A6B'], ['الأشكال', '#5B7BD5'], ['الكتابة', '#F2EDE4'], ['الشخصية', '#FFC21A'], ['الإضاءة', 'rgba(255,240,200,0.55)']] as const;
const Real: React.FC<{t: number}> = ({t}) => {
  const ex = ap(t, 63.7, 0.9);
  return (
    <Board t={t} w={SC.real}>
      <Title t={t} a={61.5}>بيفكك شغله الحقيقي قدامك</Title>
      <div style={{position: 'absolute', left: BX + 120, top: 330, width: 560, height: 480, perspective: 1600}}>
        <div style={{position: 'absolute', inset: 0, transformStyle: 'preserve-3d', transform: `rotateX(${52 * ex}deg) rotateZ(${-32 * ex}deg)`}}>
          {LAY.map(([n, c], i) => (
            <div key={n} style={{position: 'absolute', left: 60, top: 80, width: 440, height: 260, borderRadius: 14, transform: `translateZ(${i * 70 * ex}px)`,
              background: i === 0 ? 'linear-gradient(135deg,#27304A,#3B4A6B)' : 'transparent', border: ex > 0.05 ? '2px solid rgba(255,255,255,0.45)' : 'none',
              boxShadow: i === 0 ? '0 20px 40px rgba(0,0,0,0.3)' : 'none'}}>
              {i === 1 ? <><div style={{position: 'absolute', left: 40, top: 40, width: 120, height: 120, borderRadius: 60, background: c}} /><div style={{position: 'absolute', right: 50, bottom: 30, width: 150, height: 60, borderRadius: 12, background: '#E86A8E'}} /></> : null}
              {i === 2 ? <div style={{position: 'absolute', right: 30, top: 30, fontFamily: EN, fontWeight: 800, fontSize: 52, color: c}}>MOTION</div> : null}
              {i === 3 ? <svg width={440} height={260} style={{position: 'absolute', inset: 0}}><circle cx={230} cy={120} r={28} fill={c} /><rect x={205} y={150} width={50} height={80} rx={20} fill={c} /></svg> : null}
              {i === 4 ? <div style={{position: 'absolute', inset: 0, borderRadius: 14, background: `radial-gradient(circle at 70% 30%, ${c}, transparent 60%)`}} /> : null}
            </div>
          ))}
        </div>
      </div>
      <div style={{position: 'absolute', right: 1920 - BR, top: 300, display: 'flex', flexDirection: 'column-reverse', gap: 22}}>
        {LAY.map(([n], i) => <div key={n} style={{opacity: ap(t, 64.0 + i * 0.15), transform: `translateX(${(1 - ap(t, 64.0 + i * 0.15)) * 30}px)`}}>
          <Pill size={28}><span style={{width: 18, height: 18, borderRadius: 4, background: i === 4 ? '#F5D98B' : LAY[i][1], display: 'inline-block', border: '1px solid #ccc'}} />{n}</Pill></div>)}
      </div>
      <div style={{position: 'absolute', right: 1920 - BR, top: 760, opacity: ap(t, 65.0)}}><Pill bg={K.clay} c="#fff" size={30}>{en('32')} دقيقة تفكيك شغل حقيقي</Pill></div>
      <Src>رسم توضيحي للفكرة: الطبقات هنا مش من شغله</Src>
    </Board>
  );
};

const Y26: React.FC<{t: number}> = ({t}) => {
  const lit = ap(t, 67.9, 0.5); const W = 1000, x0 = BR - W; const END = 35925;
  const r = 110, L = 2 * Math.PI * r; const g = ap(t, 68.1, 1.0);
  return (
    <Board t={t} w={SC.y26}>
      <Title t={t} a={67.1}>اتسجل إمتى؟</Title>
      <div style={{position: 'absolute', left: x0, top: 270, width: W, height: 70, display: 'flex', flexDirection: 'row-reverse', borderRadius: 16, overflow: 'hidden'}}>
        {SRC.map(([a, b, n26], i) => <div key={i} style={{width: `${((b - a) / END) * 100}%`, height: '100%', borderLeft: '3px solid ' + K.bg,
          background: n26 ? `rgba(217,119,87,${0.35 + 0.65 * lit})` : '#B9C3D3'}} />)}
      </div>
      <div style={{position: 'absolute', left: x0, top: 350, width: W, display: 'flex', flexDirection: 'row-reverse'}}>
        {SRC.map(([a, b, n26, n], i) => <div key={i} style={{width: `${((b - a) / END) * 100}%`, textAlign: 'center', fontFamily: /\d/.test(n) ? EN : AR, fontWeight: 800, fontSize: 20,
          color: n26 ? K.clayD : K.dim, whiteSpace: 'nowrap', overflow: 'visible'}}>{(b - a) > 2000 ? n : ''}</div>)}
      </div>
      <div style={{position: 'absolute', right: 1920 - BR, top: 430, width: 300, height: 300, opacity: ap(t, 67.9)}}>
        <svg width={300} height={300} viewBox="-150 -150 300 300">
          <circle r={r} fill="none" stroke="#B9C3D3" strokeWidth={40} />
          <circle r={r} fill="none" stroke={K.clay} strokeWidth={40} strokeDasharray={`${L * 0.46 * g} ${L}`} transform="rotate(-90)" />
        </svg>
        <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EN, fontWeight: 800, fontSize: 64, color: K.ink}}>{Math.round(46 * g)}%</div>
      </div>
      <div style={{position: 'absolute', right: 1920 - BR + 330, top: 470, ...ar(34, K.ink, 900), opacity: ap(t, 68.6)}}>متسجل جديد سنة {en('2026')}</div>
      <div style={{position: 'absolute', right: 1920 - BR + 330, top: 530, ...ar(26, K.dim, 700), opacity: ap(t, 68.6)}}>والقديم تسجيلات {en('2019')} و {en('2021')}</div>
      <div style={{position: 'absolute', right: 1920 - BR + 330, top: 610, opacity: ap(t, 71.5), transform: `scale(${0.7 + 0.3 * ap(t, 71.5, 0.3)})`, transformOrigin: 'right center'}}>
        <Pill size={30}><Img src={staticFile(P + 'chatgpt.png')} style={{width: 40, height: 40}} />{en('AI')} جوه الشغل · الساعة {en('6:28')}</Pill></div>
    </Board>
  );
};

const Honest: React.FC<{t: number}> = ({t}) => {
  const w1 = Array.from({length: 26}).map((_, i) => 0.25 + 0.2 * Math.abs(Math.sin(i * 1.3)));
  const w2 = Array.from({length: 26}).map((_, i) => 0.55 + 0.4 * Math.abs(Math.sin(i * 0.9 + 1)));
  const wave = (w: number[], c: string) => <div style={{display: 'flex', alignItems: 'center', gap: 5, height: 90}}>{w.map((h, i) => <div key={i} style={{width: 7, height: 90 * h, borderRadius: 4, background: c}} />)}</div>;
  return (
    <Board t={t} w={SC.honest}>
      <Title t={t} a={72.5}>وعشان أكون أمين</Title>
      <div style={{position: 'absolute', left: BX + 40, right: 1920 - BR, top: 280, display: 'flex', gap: 40, direction: 'rtl'}}>
        <div style={{flex: 1, background: K.card, borderRadius: 24, padding: 30, opacity: ap(t, 73.6), boxShadow: '0 10px 28px rgba(80,60,30,0.10)'}}>
          <div style={{display: 'grid', gridTemplateColumns: 'repeat(6, 52px)', gap: 10, direction: 'ltr', marginBottom: 24}}>
            {Array.from({length: 12}).map((_, i) => <div key={i} style={{width: 52, height: 52, borderRadius: 12, border: `3px dashed ${K.warn}`, opacity: ap(t, 74.0 + i * 0.05)}} />)}
          </div>
          <div style={{...ar(32, K.ink, 900)}}>قوانين الأنيميشن الـ {en('12')}</div>
          <div style={{...ar(26, K.warn, 800), marginTop: 8}}>اتذكرت بس · الساعة {en('8:04')}</div>
        </div>
        <div style={{flex: 1, background: K.card, borderRadius: 24, padding: 30, opacity: ap(t, 76.4), boxShadow: '0 10px 28px rgba(80,60,30,0.10)'}}>
          <div style={{display: 'flex', gap: 24, direction: 'ltr', marginBottom: 24}}>
            <div>{wave(w1, '#B9C3D3')}<div style={{fontFamily: EN, fontWeight: 800, fontSize: 22, color: K.dim, textAlign: 'center'}}>2019 · 2021</div></div>
            <div>{wave(w2, K.clay)}<div style={{fontFamily: EN, fontWeight: 800, fontSize: 22, color: K.clayD, textAlign: 'center'}}>2026</div></div>
          </div>
          <div style={{...ar(32, K.ink, 900)}}>أجزاء قديمة صوتها مختلف</div>
          <div style={{...ar(26, K.dim, 800), marginTop: 8}}>تسجيلات {en('2019')} و {en('2021')} جنب {en('2026')}</div>
        </div>
      </div>
    </Board>
  );
};

const Rec: React.FC<{t: number}> = ({t}) => {
  const st = ap(t, 83.75, 0.25);
  return (
    <Board t={t} w={SC.rec}>
      <div style={{position: 'absolute', right: 1920 - BR, top: 170, display: 'flex', gap: 18, direction: 'rtl'}}>
        {([['مبتدئ', 79.3], ['بالمصري', 81.4], ['ببلاش', 82.5]] as const).map(([n, a]) => (
          <div key={n} style={{opacity: ap(t, a), transform: `scale(${0.6 + 0.4 * ap(t, a, 0.3)})`}}><Pill bg={K.ok} c="#fff" size={36}>✓ {n}</Pill></div>))}
      </div>
      <div style={{position: 'absolute', left: BX + 210, width: 640, height: 220, borderRadius: 30, border: `10px solid ${K.clay}`, display: 'flex', alignItems: 'center', justifyContent: 'center',
        opacity: st, transform: `rotate(-6deg) scale(${2.2 - 1.2 * st})`, ...ar(100, K.clay, 900), top: 380}}>برشّحلك</div>
    </Board>
  );
};

// v2/v3 (Aly: «زود معلومات وأرقام»; v3: no Mocha/DUIK — only mentioned; names written on every colour)
// voice: «وفيه ستة وخمسين موضوع، في ستاشر مجال، وبيشتغل فيه على After Effects، وفوتوشوب، واليستريتور»
const Stats: React.FC<{t: number; b: Record<string, number>; fields: [number, number, number, number, string, string, number][]}> = ({t, b, fields}) => {
  const n = b.n56 ?? 200.6, f16 = b.f16 ?? 202.3; const TW = 1090, TX = BR - TW, TY = 395;
  const tools: [string, number, React.ReactNode][] = [
    ['ae', b.ae ?? 204.8, <Img src={staticFile(P + 'after-effects.svg')} style={{width: 76, height: 76}} />],
    ['ps', b.ps ?? 205.8, <Img src={staticFile(P + 'photoshop.svg')} style={{width: 76, height: 76}} />],
    ['ai', b.ai ?? 206.7, <div style={{width: 76, height: 76, borderRadius: 16, background: '#330000', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EN, fontWeight: 800, fontSize: 38, color: '#FF9A00'}}>Ai</div>]];
  return (
    <Board t={t} w={SC.stats}>
      <Title t={t} a={200.1}>الكورس بالأرقام</Title>
      <div style={{position: 'absolute', right: 1920 - BR, top: 230, display: 'flex', gap: 22, direction: 'rtl', alignItems: 'flex-end'}}>
        {([[String(count(t, n - 0.2, 0.9, 56)), 'موضوع', n - 0.3, K.clay], ['16', 'مجال', f16 - 0.1, K.ink], ['11', 'دقيقة متوسط الموضوع', f16 + 0.4, K.ink]] as const).map(([v, l, a, c]) => (
          <div key={l} style={{background: K.card, borderRadius: 20, padding: '8px 26px', opacity: ap(t, a), boxShadow: '0 8px 22px rgba(80,60,30,0.10)', textAlign: 'center'}}>
            <div style={{fontFamily: EN, fontWeight: 800, fontSize: 68, color: c, lineHeight: 1.05}}>{v}</div>
            <div style={{...ar(22, K.dim, 800)}}>{l}</div>
          </div>))}
      </div>
      {/* the 16 fields, area = minutes, name + minutes written on every colour (biggest on the right) */}
      {fields.map(([x, y, w, h, k, name, m], i) => {
        const a2 = ap(t, f16 - 0.2 + i * 0.07, 0.3); const fs = Math.max(13, Math.min(24, w / 6.2, h / 3.6));
        return <div key={k} style={{position: 'absolute', left: TX + (TW - x - w) + 2, top: TY + y + 2, width: w - 4, height: h - 4, borderRadius: 10, background: ACOL[k], opacity: a2,
          transform: `scale(${0.85 + 0.15 * a2})`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: 3, boxSizing: 'border-box', overflow: 'hidden'}}>
          <div style={{fontFamily: AR, fontWeight: 900, fontSize: fs, color: '#fff', lineHeight: 1.1, direction: 'rtl', textShadow: '0 1px 4px rgba(0,0,0,0.35)'}}>{mx(name)}</div>
          <div style={{fontFamily: AR, fontWeight: 800, fontSize: fs * 0.8, color: 'rgba(255,255,255,0.92)', direction: 'rtl', marginTop: 2, textShadow: '0 1px 4px rgba(0,0,0,0.35)'}}>{en(String(m))} د</div>
        </div>;
      })}
      <div style={{position: 'absolute', right: 1920 - BR, top: 722, display: 'flex', gap: 20, direction: 'rtl', alignItems: 'center'}}>
        <span style={{...ar(30, K.ink, 900), opacity: ap(t, (b.ae ?? 204.8) - 0.9)}}>بيشتغل معاك على:</span>
        {tools.map(([k, a, el]) => <div key={k} style={{opacity: ap(t, a, 0.3), transform: `scale(${0.6 + 0.4 * ap(t, a, 0.3)})`}}>{el}</div>)}
      </div>
      <Src>المجالات والدقايق من تحليل Claude للـ {en('transcript')} · مساحة كل لون = وقته في الكورس</Src>
    </Board>
  );
};

// v2 (Aly: «يتقطعوا موضوع موضوع»): «وكل موضوع فيه هيبقى فيديو لوحده، فتتفرج على اللي انت محتاجه» -> the 22 topic videos
const Vids: React.FC<{t: number; b: Record<string, number>; vl: [string, number][]}> = ({t, b, vl}) => {
  const L = vl.length ? vl : VIDS; const pick = vl.length ? 9 : 7; const need = b.need ?? 303.5;
  const avg = Math.round(L.reduce((x, [, m]) => x + m, 0) / L.length); const rh = L.length > 22 ? 56 : 62;
  return (
    <Board t={t} w={SC.vids}>
      <div style={{position: 'absolute', right: 1920 - BR, top: 150, display: 'flex', gap: 18, alignItems: 'center', direction: 'rtl', opacity: ap(t, 300.0)}}>
        <span style={{...ar(44, K.ink, 900)}}>كل موضوع = فيديو</span>
        <Pill bg={K.aly} c="#fff" size={28}>{en(String(L.length))} فيديو · متوسط {en(String(avg))} دقيقة</Pill>
      </div>
      <div style={{position: 'absolute', left: BX, right: 1920 - BR, top: 236, display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: 9, direction: 'rtl'}}>
        {L.map(([n, m], i) => {
          const a = ap(t, (b.kol ?? 300.3) + i * 0.045, 0.3); const on = i === pick ? ap(t, need, 0.35) : 0;
          return <div key={i} style={{height: rh, borderRadius: 14, background: on > 0 ? K.aly : K.card, color: on > 0.5 ? '#fff' : K.ink, opacity: a * (1 - 0.35 * ap(t, need, 0.35) * (i === pick ? 0 : 1)),
            transform: `scale(${0.85 + 0.15 * a + 0.06 * on})`, display: 'flex', alignItems: 'center', gap: 10, padding: '0 12px', boxShadow: on > 0 ? '0 12px 30px rgba(107,78,255,0.35)' : '0 4px 12px rgba(80,60,30,0.08)'}}>
            <span style={{fontFamily: EN, fontWeight: 800, fontSize: 22, color: on > 0.5 ? '#fff' : K.clay, minWidth: 30, textAlign: 'center'}}>{i + 1}</span>
            <span style={{...ar(18, on > 0.5 ? '#fff' : K.ink, 800), flex: 1, lineHeight: 1.15}}>{mx(n)}</span>
            <span style={{fontFamily: AR, fontWeight: 700, fontSize: 16, color: on > 0.5 ? '#fff' : K.dim, whiteSpace: 'nowrap', direction: 'rtl'}}>{Math.round(m)} د</span>
          </div>;
        })}
      </div>
    </Board>
  );
};

const End: React.FC<{t: number}> = ({t}) => {
  const a = ap(t, SC.end[0], 0.6);
  return (
    <Board t={t} w={[SC.end[0], 999]}>
      <div style={{position: 'absolute', left: BX, right: 1920 - BR, top: 230, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26, opacity: a}}>
        <Img src={staticFile(P + 'ch_face.png')} style={{height: 220}} />
        <div style={{fontFamily: EN, fontWeight: 800, fontSize: 64, color: K.ink}}>Aly Shorosh</div>
        <div style={{...ar(40, K.aly, 900)}}>كورس الموشن جرافيك على القناة</div>
        <div style={{display: 'flex', gap: 30, alignItems: 'center', direction: 'ltr', marginTop: 10}}>
          <span style={{display: 'flex', alignItems: 'center', gap: 10}}>
            {['youtube-icon', 'tiktok', 'instagram'].map((i) => <Img key={i} src={staticFile(`logos/${i}.svg`)} style={{width: 40, height: 40}} />)}
            <span style={{fontFamily: EN, fontWeight: 800, fontSize: 32, color: K.ink}}>@alyshorosh</span></span>
          <span style={{display: 'flex', alignItems: 'center', gap: 10}}><Img src={staticFile('logos/facebook.svg')} style={{width: 40, height: 40}} />
            <span style={{fontFamily: EN, fontWeight: 800, fontSize: 32, color: K.ink}}>aly.shorosh</span></span>
        </div>
      </div>
    </Board>
  );
};

// sound effects: [second, file, volume]
const SFX: [number, string, number][] = [
  [0.75, 'paper', 0.35], [5.1, 'tick', 0.3], [6.9, 'tick', 0.3], [8.6, 'whoosh_1', 0.3], [12.1, 'pop_1', 0.35], [13.2, 'pop_2', 0.35], [14.06, 'pop_3', 0.35], [14.9, 'pop_1', 0.35],
  [16.3, 'whoosh_2', 0.3], [21.3, 'pop_2', 0.4], [24.0, 'whoosh_3', 0.3], [27.2, 'ding', 0.3], [30.2, 'ding', 0.3], [31.4, 'whoosh_1', 0.3], [33.7, 'pop_3', 0.35], [35.0, 'pop_1', 0.35],
  [37.3, 'whoosh_2', 0.3], [41.0, 'pop_2', 0.3], [43.8, 'swish', 0.4], [45.6, 'whoosh_3', 0.3], [50.7, 'whoosh_1', 0.3], [54.7, 'buzz_wrong', 0.18], [57.0, 'whoosh_2', 0.3],
  [61.4, 'whoosh_3', 0.3], [63.7, 'swoop_up', 0.35], [67.0, 'whoosh_1', 0.3], [71.5, 'pop_3', 0.35], [72.5, 'whoosh_2', 0.3], [78.4, 'whoosh_3', 0.3], [79.3, 'pop_1', 0.3],
  [81.4, 'pop_2', 0.3], [82.5, 'pop_3', 0.3], [83.75, 'stamp', 0.5], [86.4, 'whoosh_1', 0.3],
  [200.05, 'whoosh_2', 0.3], [200.6, 'pop_1', 0.3], [202.3, 'swish', 0.3], [204.77, 'pop_2', 0.3], [205.83, 'pop_3', 0.3], [206.73, 'pop_1', 0.3],
  [300.05, 'whoosh_3', 0.3], [303.47, 'click', 0.45]];
// board time -> video time (inverse of the warp)
const toNew = (warp: number[][], s: number) => { for (const [n0, n1, o0, o1] of warp) if (s >= o0 && s < o1) return n0 + ((s - o0) * (n1 - n0)) / (o1 - o0); return warp.length ? -1 : s; };

export const ClaudeOpinion: React.FC<Props> = ({duration, env, voice, music, warp, stats, topics, fields, mont, loud, vlist, words}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig(); const tv = f / fps;
  const seg = warp.find(([n0, n1]) => tv >= n0 && tv < n1);
  const t = seg ? seg[2] + ((tv - seg[0]) * (seg[3] - seg[2])) / (seg[1] - seg[0]) : warp.length ? 86.4 + tv - warp[warp.length - 1][0] : tv; // board time
  const a = env[f] ?? 0;
  const happy = (t > 37.3 && t < 38.9) || (t > 83.75 && t < 86.4) || (t > 87 && t < 150) || (t > 303.4 && t < 399) || t > 404.4;
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 22% 55%, #FBF6EC 0%, ${K.bg} 45%, ${K.bg2} 100%)`}}>
      <style>{fontCss}</style>
      <Audio src={staticFile(voice)} />
      {words ? <Audio src={staticFile(words)} volume={0.9} /> : null}
      <Audio src={staticFile(music)} volume={(fr) => (0.07 + (loud.length ? (words ? 0.05 : 0.1) * interpolate(fr / fps, [loud[0], loud[0] + 1.2, loud[1] - 1.2, loud[1]], [0, 1, 1, 0], cl) : 0)) * interpolate(fr / fps, [0, 1, duration - 3, duration], [0, 1, 1, 0], cl)} />
      {mont ? mont.items.map((_, k) => { const s0 = toNew(warp, mont.start + k * mont.per + 0.03); return s0 < 0 ? null : <Sequence key={'m' + k} from={Math.round(s0 * fps)} durationInFrames={Math.round(1.2 * fps)}><Audio src={staticFile('sfx/tick.wav')} volume={words ? 0.08 : 0.14} /></Sequence>; }) : null}
      {SFX.map(([s, n, v], i) => toNew(warp, s) < 0 ? null : <Sequence key={i} from={Math.round(toNew(warp, s) * fps)} durationInFrames={Math.round(2.5 * fps)}><Audio src={staticFile(`sfx/${n}.wav`)} volume={v} /></Sequence>)}
      {/* header */}
      <div style={{position: 'absolute', left: 110, top: 112, display: 'flex', alignItems: 'center', gap: 12, opacity: t >= SC.end[0] && t < 150 ? 1 - ap(t, SC.end[0]) : 1}}>
        <span style={{fontFamily: EN, fontWeight: 800, fontSize: 26, color: K.clayD}}>Claude</span>
        <span style={{...ar(24, K.dim, 700)}}>بيقول رأيه</span>
      </div>
      <Claude t={t} a={a} happy={happy} x={380} y={560} s={1.05} />
      <Hook t={t} /><Progs t={t} /><Len t={t} /><Cov t={t} /><Mat t={t} /><Zero t={t} /><Graph t={t} /><Prep t={t} /><Areas t={t} />
      <Real t={t} /><Y26 t={t} /><Honest t={t} /><Rec t={t} />
      <Stats t={t} b={stats} fields={fields} /><Vids t={t} b={topics} vl={vlist} />{mont ? <Topics56 t={t} m={mont} /> : null}{t < 150 ? <End t={t} /> : null}
    </AbsoluteFill>
  );
};
