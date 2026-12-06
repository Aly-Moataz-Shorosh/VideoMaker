import React from 'react';
import {K, clamp} from './kit';
import {Ar, Arrow, Ball, Big, Card, Check, COL, Cursor, Dia, En, INK, LayerBar, loop, mix, pop, pr, Scene, SkC, SkP, SkR, Slider, Stage} from './sk';

// shorts 39-56 (episodes 17-25 + the closing)

const Hill: React.FC<{x: number; y: number; w: number; h: number; t?: number}> = ({x, y, w, h, t = 0}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill="#9AD8FF" />
    <circle cx={x + w * 0.72 + 10 * Math.sin(t)} cy={y + h * 0.3} r={h * 0.13} fill="#FFE07A" />
    <path d={`M ${x} ${y + h} L ${x + w * 0.3} ${y + h * 0.45} L ${x + w * 0.55} ${y + h} Z M ${x + w * 0.4} ${y + h} L ${x + w * 0.72} ${y + h * 0.55} L ${x + w} ${y + h} Z`} fill={K.violet} />
  </g>
);

// 39 masks: a circle mask on a picture, hard edge -> feathered
const S39: React.FC<{t: number; v: number}> = ({t}) => {
  const f = 40 * pr(t, 2.4, 1.0);
  const r = 160 * pr(t, 0.6, 1.0);
  return (
    <Stage>
      <defs>
        <filter id="fe39"><feGaussianBlur stdDeviation={f} /></filter>
        <mask id="m39"><circle cx={500} cy={280} r={Math.max(1, r)} fill="#fff" filter="url(#fe39)" /></mask>
      </defs>
      <rect x={200} y={60} width={600} height={440} rx={14} fill="#E9E2F7" stroke={INK} strokeWidth={3} strokeDasharray="10 8" />
      <g mask="url(#m39)"><Hill x={200} y={60} w={600} h={440} t={t} /></g>
      <circle cx={500} cy={280} r={Math.max(1, r)} fill="none" stroke={K.gold} strokeWidth={4} strokeDasharray="12 8" />
      {[0, 1, 2, 3].map((i) => <rect key={i} x={500 + r * Math.cos(i * Math.PI / 2) - 9} y={280 + r * Math.sin(i * Math.PI / 2) - 9} width={18} height={18} fill="#fff" stroke={INK} strokeWidth={3} opacity={r > 10 ? 1 : 0} />)}
      <Slider x={260} y={590} w={480} k={f / 40} label="Mask Feather" c={K.mag} />
      <Ar x={500} y={690} s={34} t={t} a={2.6} c={K.violet}>الحافة الناعمة = دمج أحلى</Ar>
    </Stage>
  );
};

// 40 Harry Potter composite (his 2013 work): plate + actor + magic + grade = the final shot, stacked
const S40: React.FC<{t: number; v: number}> = ({t}) => {
  const steps = ['Plate', 'Actor', 'Magic', 'Grade'];
  const s = Math.min(3, Math.floor(Math.max(0, t - 0.4) / 0.9));
  return (
    <Stage>
      <rect x={60} y={40} width={600} height={440} rx={14} fill="#0E1433" stroke={INK} strokeWidth={4} />
      <g opacity={1}>
        {/* plate: castle silhouette */}
        <path d="M 60 480 L 60 330 L 130 330 L 130 260 L 170 220 L 210 260 L 210 330 L 300 330 L 300 200 L 340 150 L 380 200 L 380 330 L 480 330 L 480 280 L 560 280 L 560 480 Z" fill="#2A2F5E" />
        {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={120 + i * 90} cy={80 + (i % 2) * 40} r={3} fill="#fff" />)}
        {s >= 1 ? <g transform="translate(430 360)"><circle cx={0} cy={-70} r={22} fill="#1A1A1A" /><path d="M -30 -45 L 30 -45 L 40 60 L -40 60 Z" fill="#1A1A1A" /><line x1={30} y1={-30} x2={90} y2={-80} stroke="#8B5A2B" strokeWidth={6} /></g> : null}
        {s >= 2 ? <g>{Array.from({length: 14}, (_, i) => { const q = loop(t + i * 0.09, 1); return <circle key={i} cx={520 + 60 * q * Math.cos(i)} cy={280 - 70 * q + 30 * Math.sin(i * 2)} r={8 * (1 - q) + 2} fill="#9FF7FF" opacity={1 - q} />; })}
          <circle cx={520} cy={280} r={16} fill="#E9FDFF" /></g> : null}
        {s >= 3 ? <rect x={60} y={40} width={600} height={440} rx={14} fill="#2E8BFF" opacity={0.22} style={{mixBlendMode: 'overlay' as any}} /> : null}
      </g>
      {steps.map((n, i) => <g key={n}>
        <Card x={710} y={50 + i * 110} w={240} h={84} t={t} a={0.4 + i * 0.9} fill={i <= s ? COL[i] : '#fff'}>
          <text x={120} y={54} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={32} fill={INK}>{`${i + 1}. ${n}`}</text></Card></g>)}
      <Ar x={360} y={560} s={38} t={t} a={3.4} c={K.violet}>مشهد سينمائي = طبقات</Ar>
      <En x={360} y={620} s={30} t={t} a={3.6}>2013</En>
    </Stage>
  );
};

// 41 time remapping: a clock + a frame strip that slows, freezes and runs backwards
const S41: React.FC<{t: number; v: number}> = ({t}) => {
  const curve = (x: number) => (x < 0.35 ? x * 1.6 : x < 0.55 ? 0.56 : x < 0.75 ? 0.56 - (x - 0.55) * 1.2 : 0.32 + (x - 0.75) * 2.7);
  const q = loop(t, 4);
  const sp = curve(q);
  return (
    <Stage>
      <g transform="translate(180 200)">
        <circle r={120} fill="#fff" stroke={INK} strokeWidth={6} />
        {Array.from({length: 12}, (_, i) => <line key={i} x1={0} y1={-100} x2={0} y2={-86} stroke={INK} strokeWidth={4} transform={`rotate(${i * 30})`} />)}
        <line x1={0} y1={0} x2={0} y2={-90} stroke={K.mag} strokeWidth={8} strokeLinecap="round" transform={`rotate(${sp * 720})`} />
        <circle r={10} fill={INK} />
      </g>
      <rect x={380} y={80} width={560} height={240} rx={14} fill="#fff" stroke={INK} strokeWidth={4} />
      <path d={Array.from({length: 61}, (_, i) => `${i ? 'L' : 'M'} ${400 + i * 8.6} ${300 - curve(i / 60) * 200}`).join(' ')} fill="none" stroke={K.violet} strokeWidth={6} />
      <circle cx={400 + q * 516} cy={300 - sp * 200} r={12} fill={K.gold} stroke={INK} strokeWidth={3} />
      {['عادي', 'وقوف', 'رجوع', 'سريع'].map((s, i) => <Ar key={i} x={460 + i * 135} y={360} s={26} t={t} a={0.6 + i * 0.3} c={COL[i]}>{s}</Ar>)}
      <g transform={`translate(${-((sp * 1200) % 120)} 0)`}>
        {Array.from({length: 11}, (_, i) => <g key={i}><rect x={40 + i * 120} y={440} width={110} height={110} rx={8} fill={INK} />
          <rect x={52 + i * 120} y={452} width={86} height={86} fill="#FFE9B0" /><circle cx={95 + i * 120} cy={500 - 20 * Math.abs(Math.sin(i))} r={14} fill={K.mag} /></g>)}
      </g>
      <Ar x={500} y={660} s={36} t={t} a={1.6} c={K.violet}>تتحكم في الوقت نفسه</Ar>
    </Stage>
  );
};

// 42 puppet pins: a character with pins, one pin dragged bends the body
const S42: React.FC<{t: number; v: number}> = ({t}) => {
  const k = t > 1.8 ? Math.sin((t - 1.8) * 2.2) : 0;
  const tip = {x: 700 + 60 * k, y: 200 - 120 * k};
  const mid = {x: 560 + 20 * k, y: 330 - 50 * k};
  return (
    <Stage>
      <path d={`M 300 500 Q 380 360 ${mid.x - 60} ${mid.y} Q ${mid.x + 40} ${mid.y - 20} ${tip.x} ${tip.y}`} fill="none" stroke={K.gold} strokeWidth={110} strokeLinecap="round" />
      <path d={`M 300 500 Q 380 360 ${mid.x - 60} ${mid.y} Q ${mid.x + 40} ${mid.y - 20} ${tip.x} ${tip.y}`} fill="none" stroke={INK} strokeWidth={3} strokeDasharray="6 10" opacity={0.5} />
      <circle cx={tip.x + 20} cy={tip.y - 10} r={10} fill={INK} /><circle cx={tip.x + 45} cy={tip.y - 6} r={10} fill={INK} />
      {[[300, 500], [mid.x - 60, mid.y], [tip.x, tip.y]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y}) scale(${Math.max(0, pop(t, 0.4 + i * 0.4))})`}>
        <circle r={16} fill="#FFDD33" stroke={INK} strokeWidth={4} /><circle r={5} fill={INK} /></g>)}
      <Cursor x={tip.x + 8} y={tip.y + 8} press={t > 1.8} />
      <En x={500} y={600} s={44} t={t} a={0.6} c={K.violet}>Puppet Pin</En>
      <Ar x={500} y={665} s={34} t={t} a={1.2}>دبابيس.. وتحرك الرسمة كأنها عجينة</Ar>
    </Stage>
  );
};

// 43 rig (DUIK / RubberHose): bones chain, the hand controller moves and the arm follows (IK)
const S43: React.FC<{t: number; v: number}> = ({t}) => {
  const S = {x: 300, y: 260}, L1 = 200, L2 = 190;
  const T = {x: 560 + 140 * Math.cos(t * 1.4), y: 360 + 120 * Math.sin(t * 1.9)};
  const d = Math.min(L1 + L2 - 1, Math.hypot(T.x - S.x, T.y - S.y));
  const a0 = Math.atan2(T.y - S.y, T.x - S.x);
  const a1 = a0 + Math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
  const E = {x: S.x + L1 * Math.cos(a1), y: S.y + L1 * Math.sin(a1)};
  const H = {x: E.x + L2 * Math.cos(Math.atan2(T.y - E.y, T.x - E.x)), y: E.y + L2 * Math.sin(Math.atan2(T.y - E.y, T.x - E.x))};
  const bone = (A: {x: number; y: number}, B: {x: number; y: number}, c: string) => {
    const an = Math.atan2(B.y - A.y, B.x - A.x), l = Math.hypot(B.x - A.x, B.y - A.y);
    return <g transform={`translate(${A.x} ${A.y}) rotate(${an * 180 / Math.PI})`}><path d={`M 0 0 L 26 -20 L ${l} 0 L 26 20 Z`} fill={c} stroke={INK} strokeWidth={4} strokeLinejoin="round" /></g>;
  };
  return (
    <Stage>
      <path d={`M ${S.x} ${S.y} Q ${E.x} ${E.y} ${H.x} ${H.y}`} fill="none" stroke="#FFCF9E" strokeWidth={60} strokeLinecap="round" opacity={pr(t, 1.4, 0.5)} />
      <g opacity={1 - 0.5 * pr(t, 1.4, 0.5)}>{bone(S, E, K.cyan)}{bone(E, H, K.mag)}</g>
      <circle cx={S.x} cy={S.y} r={18} fill="#fff" stroke={INK} strokeWidth={4} />
      <g transform={`translate(${T.x} ${T.y})`}><circle r={30} fill="none" stroke={K.red} strokeWidth={5} /><line x1={-40} y1={0} x2={40} y2={0} stroke={K.red} strokeWidth={3} /><line x1={0} y1={-40} x2={0} y2={40} stroke={K.red} strokeWidth={3} /></g>
      <En x={250} y={560} s={40} t={t} a={0.4} c={K.violet}>DUIK</En><En x={700} y={560} s={40} t={t} a={0.8} c={K.mag}>RubberHose</En>
      <Ar x={500} y={660} s={34} t={t} a={1.8}>تحرّك الإيد.. والدراع كله يمشي وراها</Ar>
    </Stage>
  );
};

// 44 motion reference: real reference poses on top, the animated character copies them below
const S44: React.FC<{t: number; v: number}> = ({t}) => {
  const poses = [[-40, 20, 30, -20], [-10, 60, 60, -50], [30, 90, 20, -80], [10, 40, -20, -30]];
  const fig = (x: number, y: number, p: number[], c: string, sk = false) => (
    <g transform={`translate(${x} ${y})`}>
      <circle cx={0} cy={-80} r={22} fill={sk ? 'none' : c} stroke={INK} strokeWidth={4} />
      <line x1={0} y1={-58} x2={0} y2={20} stroke={sk ? INK : c} strokeWidth={sk ? 4 : 14} strokeLinecap="round" />
      {[p[0], p[1]].map((a, i) => <line key={i} x1={0} y1={-40} x2={60 * Math.sin((a + (i ? 0 : 180)) * Math.PI / 180)} y2={-40 + 60 * Math.cos((a + (i ? 0 : 180)) * Math.PI / 180) * -1} stroke={sk ? INK : c} strokeWidth={sk ? 4 : 12} strokeLinecap="round" />)}
      {[p[2], p[3]].map((a, i) => <line key={i} x1={0} y1={20} x2={70 * Math.sin(a * Math.PI / 180)} y2={20 + 70 * Math.cos(a * Math.PI / 180)} stroke={sk ? INK : c} strokeWidth={sk ? 4 : 14} strokeLinecap="round" />)}
    </g>);
  const cur = Math.floor(loop(t, 3.2) * 4);
  return (
    <Stage>
      <En x={60} y={60} s={28} anchor="start" t={t} a={0.1}>Reference</En>
      {poses.map((p, i) => <g key={i} opacity={pr(t, 0.2 + i * 0.3, 0.3)}><rect x={70 + i * 225} y={90} width={200} height={230} rx={14} fill={i === cur ? '#FFE9F9' : '#fff'} stroke={INK} strokeWidth={i === cur ? 5 : 3} />{fig(170 + i * 225, 220, p, INK, true)}</g>)}
      <Arrow x1={500} y1={340} x2={500} y2={395} t={t} a={1.4} c={K.mag} />
      <g opacity={pr(t, 1.6, 0.4)}><rect x={300} y={400} width={400} height={230} rx={14} fill="#1B1F4A" />{fig(500, 520, poses[cur], K.gold)}</g>
      <Ar x={500} y={690} s={34} t={t} a={2.2} c={K.violet}>بص على الحقيقة.. قبل ما تحرّك</Ar>
    </Stage>
  );
};

// 45 chroma key: green screen -> one click -> the green is gone -> new background
const S45: React.FC<{t: number; v: number}> = ({t}) => {
  const key = pr(t, 1.6, 0.6), bg = pr(t, 2.8, 0.6);
  return (
    <Stage>
      <rect x={200} y={40} width={600} height={440} rx={14} fill="#E9E2F7" stroke={INK} strokeWidth={4} />
      <g opacity={bg}><Hill x={200} y={40} w={600} h={440} t={t} /></g>
      <rect x={200} y={40} width={600} height={440} rx={14} fill="#28C840" opacity={1 - key} />
      <g transform="translate(500 300)"><circle cx={0} cy={-120} r={50} fill="#FFCF9E" stroke={INK} strokeWidth={4} /><path d="M -90 180 Q -90 -50 0 -60 Q 90 -50 90 180 Z" fill={K.mag} stroke={INK} strokeWidth={4} /></g>
      <g transform="translate(250 560)" opacity={pr(t, 0.6, 0.3)}><rect width={500} height={70} rx={14} fill="#fff" stroke={INK} strokeWidth={3} />
        <text x={24} y={46} fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={INK}>Keylight</text>
        <rect x={300} y={14} width={70} height={42} rx={8} fill="#28C840" stroke={INK} strokeWidth={3} />
        <g transform="translate(400 22)"><path d="M 0 30 L 20 0 L 28 6 L 8 36 Z" fill={INK} /></g></g>
      <Cursor x={710} y={140} press={t > 1.4 && t < 1.9} />
      <Ar x={500} y={690} s={34} t={t} a={3.2} c={K.violet}>الأخضر يختفي.. وتحط أي خلفية</Ar>
    </Stage>
  );
};

// 46 roto brush + paint: the brush paints over the subject, the outline appears; then the clone paints an object away
const S46: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 0.4, 2.0), er = pr(t, 3.0, 1.0);
  const path = Array.from({length: 30}, (_, i) => { const a = (i / 30) * Math.PI * 2; return [500 + 120 * Math.cos(a) * (1 + 0.15 * Math.sin(a * 3)), 260 + 160 * Math.sin(a)]; });
  const n = Math.floor(k * 30);
  return (
    <Stage>
      <Hill x={160} y={40} w={680} h={460} />
      <g transform="translate(500 260)"><circle cx={0} cy={-90} r={50} fill="#FFCF9E" stroke={INK} strokeWidth={4} /><path d="M -80 160 Q -80 -40 0 -50 Q 80 -40 80 160 Z" fill={K.cyan} stroke={INK} strokeWidth={4} /></g>
      <path d={'M ' + path.slice(0, n + 1).map((p) => p.join(' ')).join(' L ')} fill="none" stroke={K.mag} strokeWidth={8} strokeLinecap="round" />
      {n > 0 && n < 30 ? <circle cx={path[n][0]} cy={path[n][1]} r={28} fill={K.mag} opacity={0.3} stroke={K.mag} strokeWidth={3} /> : null}
      <g opacity={1 - er}><rect x={700} y={360} width={60} height={110} rx={8} fill="#7A7A7A" stroke={INK} strokeWidth={4} /><text x={730} y={420} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={28} fill="#fff">X</text></g>
      {er > 0 && er < 1 ? <circle cx={730} cy={415} r={60} fill="none" stroke={K.gold} strokeWidth={5} strokeDasharray="10 8" /> : null}
      <En x={500} y={570} s={40} t={t} a={0.4} c={K.violet}>Roto Brush</En>
      <Ar x={500} y={640} s={34} t={t} a={3.2}>وتمسح أي حاجة مش عايزها</Ar>
    </Stage>
  );
};

// 46 (B11, Aly 2026-12-06) rotoscoping = the same outline drawn again on EVERY frame: a film strip of 4 frames, the figure moves, the
//    magenta outline is traced frame after frame, then the cut-out figure lifts off the strip
const S46R: React.FC<{t: number; v: number}> = ({t}) => {
  const lift = pr(t, 4.4, 0.8);
  return (
    <Stage>
      <rect x={60} y={150} width={880} height={250} rx={14} fill={INK} />
      {Array.from({length: 18}, (_, i) => <g key={i}><rect x={78 + i * 48} y={162} width={22} height={16} rx={3} fill="#FFFFFF" opacity={0.85} />
        <rect x={78 + i * 48} y={372} width={22} height={16} rx={3} fill="#FFFFFF" opacity={0.85} /></g>)}
      {[0, 1, 2, 3].map((i) => {
        const x0 = 80 + i * 215, fx = x0 + 70 + i * 22, k = pr(t, 0.5 + i * 0.8, 0.7);
        const r = 2 * Math.PI * 62 * k;
        return <g key={i}>
          <rect x={x0} y={190} width={195} height={170} rx={8} fill="#BFE6FF" />
          <rect x={x0} y={318} width={195} height={42} fill="#8FD18F" />
          <g transform={`translate(${fx} 290)`} opacity={1 - lift * 0.8}>
            <circle cx={0} cy={-52} r={20} fill="#FFCF9E" stroke={INK} strokeWidth={3} />
            <path d={`M -26 50 Q -26 -26 0 -30 Q 26 -26 26 50 Z`} fill={K.cyan} stroke={INK} strokeWidth={3} />
            <ellipse cx={0} cy={-6} rx={44} ry={70} fill="none" stroke={K.mag} strokeWidth={6} strokeDasharray={`${r} 999`} strokeLinecap="round" />
          </g>
          <text x={x0 + 97} y={384} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={20} fill="#FFFFFF" opacity={pr(t, 0.3, 0.4)}>{`F${i + 1}`}</text>
        </g>;
      })}
      <g transform={`translate(${720 + 60 * lift} ${300 - 140 * lift}) scale(${1 + 0.5 * lift})`} opacity={lift}>
        <circle cx={0} cy={-52} r={20} fill="#FFCF9E" stroke={INK} strokeWidth={3} />
        <path d="M -26 50 Q -26 -26 0 -30 Q 26 -26 26 50 Z" fill={K.cyan} stroke={INK} strokeWidth={3} />
      </g>
      <En x={500} y={520} s={40} t={t} a={0.4} c={K.violet}>Rotoscoping</En>
      <Ar x={500} y={600} s={34} t={t} a={2.0}>تحدد الحاجة على كل فريم.. فريم فريم</Ar>
    </Stage>
  );
};

// 53 (B26, Aly 2026-12-06): the NUMBERED list of every plugin in the short, shown from the start; the one he talks about now is lit
//    (gold card + bigger), the ones already shown get a check. items = [{t: scene seconds, text}] from make_mc (LIST2)
const S53L: React.FC<{t: number; v: number; d: number; items?: {t: number; text: string; sub?: string}[]}> = ({t, items = []}) => {
  const n = items.length, cur = items.reduce((a, it, i) => (t >= it.t ? i : a), -1);
  const sub = items.some((it) => it.sub);     // room for the explaining line inside the card (it sat on the card's edge)
  const h = Math.min(104, (sub ? 540 : 600) / Math.max(1, n)), y0 = (sub ? 335 : 360) - (h * n) / 2 + 10;
  return (
    <Stage>
      <text x={500} y={y0 - 30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill={K.violet} opacity={pr(t, 0.1, 0.4)}>{`${n} PLUGINS`}</text>
      {items.map((it, i) => {
        const on = i === cur, done = i < cur, a = pr(t, 0.2 + i * 0.12, 0.4), s = on ? 1.06 : 1;
        const y = y0 + i * h;
        return <g key={i} opacity={a} transform={`translate(500 ${y + h / 2}) scale(${s}) translate(-500 ${-(y + h / 2)})`}>
          <rect x={150} y={y + 8} width={700} height={h - 16} rx={18} fill={on ? K.gold : '#FFFFFF'} stroke={INK} strokeWidth={on ? 5 : 3} opacity={on || done ? 1 : 0.8} />
          <circle cx={205} cy={y + h / 2} r={(h - 30) / 2} fill={on ? INK : done ? K.green : K.violet} />
          <text x={205} y={y + h / 2 + 12} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#FFFFFF">{done ? '✓' : String(i + 1)}</text>
          <text x={260} y={y + h / 2 + 12} textAnchor="start" fontFamily="Montserrat" fontWeight={900} fontSize={on ? 38 : 34} fill={INK}>{it.text}</text>
        </g>;
      })}
      {/* C13 (review 3): the lit item can carry one line that explains it, under the list */}
      {cur >= 0 && items[cur].sub ? <Ar x={500} y={y0 + n * h + 48} s={34} t={t} a={items[cur].t + 0.4} c={K.violet}>{items[cur].sub!}</Ar> : null}
    </Stage>
  );
};

// 47 3D layers: three cards in depth, the camera dollies, far card blurs (DOF), a spotlight cone
const S47: React.FC<{t: number; v: number}> = ({t}) => {
  const cam = Math.sin(t * 0.9);
  const cards = [{z: 0, c: K.mag}, {z: 1, c: K.gold}, {z: 2, c: K.cyan}];
  return (
    <Stage>
      <defs><filter id="dof47"><feGaussianBlur stdDeviation={4 + 3 * cam} /></filter></defs>
      <path d={`M 840 40 L ${560 + 60 * cam} 520 L ${880 + 60 * cam} 520 Z`} fill="#FFF3A8" opacity={0.35 * pr(t, 2.2, 0.5)} />
      {cards.slice().reverse().map((c) => { const s = 1 - c.z * 0.22 + 0.06 * cam, x = 450 + c.z * 120 - 80 * cam * (2 - c.z) / 2, y = 300 - c.z * 40;
        return <g key={c.z} filter={c.z === 2 ? 'url(#dof47)' : undefined} transform={`translate(${x} ${y}) scale(${s}) skewY(-10)`} opacity={pr(t, 0.2 + c.z * 0.3, 0.4)}>
          <rect x={-140} y={-110} width={280} height={220} rx={16} fill={c.c} stroke={INK} strokeWidth={4} /></g>; })}
      <g transform={`translate(${140 + 40 * cam} 430)`} opacity={pr(t, 1.2, 0.4)}><rect x={-60} y={-40} width={100} height={80} rx={12} fill={INK} /><path d="M 40 -24 L 80 -44 L 80 44 L 40 24 Z" fill={INK} />
        <circle cx={-34} cy={-56} r={22} fill="none" stroke={INK} strokeWidth={6} /><circle cx={14} cy={-56} r={22} fill="none" stroke={INK} strokeWidth={6} /></g>
      {['Camera', 'Depth of Field', 'Spot Light'].map((n, i) => <En key={n} x={170 + i * 330} y={620} s={28} t={t} a={1.2 + i * 0.5} c={COL[i]}>{n}</En>)}
      <Ar x={500} y={690} s={34} t={t} a={2.6} c={K.violet}>تلاتي الأبعاد.. جوه البرنامج نفسه</Ar>
    </Stage>
  );
};

// 48 3D plugins: an extruded logo spins (Element 3D style)
const S48: React.FC<{t: number; v: number}> = ({t}) => {
  const a = t * 1.3, c = Math.cos(a), dz = 26 * Math.sin(a);
  return (
    <Stage>
      {Array.from({length: 12}, (_, i) => <text key={i} x={500 + dz * (12 - i) / 12} y={330 + i * 2} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={210} fill={i === 11 ? K.gold : '#B07A1E'}
        transform={`translate(500 260) scale(${Math.max(0.12, Math.abs(c))} 1) translate(-500 -260)`}>3D</text>)}
      {['Element 3D', 'Cinema 4D Lite', 'Blender'].map((n, i) => <Card key={n} x={60 + i * 310} y={470} w={260} h={80} t={t} a={0.6 + i * 0.4} fill={COL[i]}>
        <text x={130} y={52} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={INK}>{n}</text></Card>)}
      <Ar x={500} y={660} s={34} t={t} a={2.0} c={K.violet}>أدوات تانية لما تحتاج 3D أكتر</Ar>
    </Stage>
  );
};

// 49 lip sync with expressions: mouth shapes in a row, the slider picks one from the voice
const S49: React.FC<{t: number; v: number}> = ({t}) => {
  const vol = Math.abs(Math.sin(t * 7) * Math.sin(t * 2.3));
  const idx = Math.min(3, Math.floor(vol * 4));
  const mouth = (i: number) => [<line key={0} x1={-30} y1={0} x2={30} y2={0} stroke={INK} strokeWidth={6} strokeLinecap="round" />,
    <ellipse key={1} rx={30} ry={10} fill="#7A1E2E" stroke={INK} strokeWidth={4} />, <ellipse key={2} rx={26} ry={22} fill="#7A1E2E" stroke={INK} strokeWidth={4} />,
    <ellipse key={3} rx={34} ry={34} fill="#7A1E2E" stroke={INK} strokeWidth={4} />][i];
  return (
    <Stage>
      <g transform="translate(250 270)" opacity={pr(t, 0.1, 0.4)}>
        <circle r={150} fill="#FFCF9E" stroke={INK} strokeWidth={5} />
        <circle cx={-50} cy={-40} r={14} fill={INK} /><circle cx={50} cy={-40} r={14} fill={INK} />
        <g transform="translate(0 60)">{mouth(idx)}</g>
      </g>
      {[0, 1, 2, 3].map((i) => <g key={i} transform={`translate(${560 + i * 100} 140)`} opacity={pr(t, 0.4 + i * 0.2, 0.3)}>
        <rect x={-44} y={-44} width={88} height={88} rx={14} fill={i === idx ? K.gold : '#fff'} stroke={INK} strokeWidth={3} />{mouth(i)}</g>)}
      <path d={Array.from({length: 80}, (_, i) => `${i ? 'L' : 'M'} ${520 + i * 5.5} ${330 - 60 * Math.abs(Math.sin((t * 7 - i * 0.2)) * Math.sin(t * 2.3 - i * 0.05))}`).join(' ')} fill="none" stroke={K.mag} strokeWidth={4} opacity={pr(t, 1.0, 0.4)} />
      <Slider x={540} y={420} w={400} k={idx / 3} label="Mouth" c={K.cyan} />
      <En x={500} y={570} s={30} t={t} a={1.4} c={K.violet}>{'linear(audio, 0, 10, 0, 3)'}</En>
      <Ar x={500} y={660} s={34} t={t} a={2.0}>الصوت بيختار شكل البق لوحده</Ar>
    </Stage>
  );
};

// 50 blending modes: two circles overlap, the mode cycles
const S50: React.FC<{t: number; v: number}> = ({t}) => {
  const modes = ['normal', 'multiply', 'screen', 'overlay', 'difference'] as const;
  const i = Math.floor(Math.max(0, t - 0.6) / 1.1) % modes.length;
  return (
    <Stage>
      <rect x={180} y={40} width={640} height={440} rx={16} fill="#6B5A8A" />
      <div />
      <foreignObject x={180} y={40} width={640} height={440}>
        <div style={{position: 'relative', width: 640, height: 440, isolation: 'isolate'}}>
          <div style={{position: 'absolute', left: 120, top: 80, width: 260, height: 260, borderRadius: 130, background: K.gold}} />
          <div style={{position: 'absolute', left: 260, top: 100, width: 260, height: 260, borderRadius: 130, background: K.cyan, mixBlendMode: modes[i]}} />
        </div>
      </foreignObject>
      <En x={500} y={560} s={56} c={K.mag} t={t} a={0.6 + i * 1.1}>{modes[i][0].toUpperCase() + modes[i].slice(1)}</En>
      <Ar x={500} y={650} s={34} t={t} a={1.2} c={K.violet}>نفس الطبقتين.. نتيجة مختلفة</Ar>
    </Stage>
  );
};

// 51 layer styles: a button collects stroke, drop shadow, bevel, glow — ticked one by one
const S51: React.FC<{t: number; v: number}> = ({t}) => {
  const st = ['Stroke', 'Drop Shadow', 'Bevel', 'Outer Glow'];
  const on = (i: number) => t > 0.8 + i * 0.9;
  return (
    <Stage>
      <defs><filter id="gl51" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={18} /></filter>
        <filter id="sh51" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={8} /></filter><linearGradient id="bv51" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#fff" stopOpacity={on(2) ? 0.55 : 0} /><stop offset="50%" stopColor="#fff" stopOpacity={0} /><stop offset="100%" stopColor="#000" stopOpacity={on(2) ? 0.3 : 0} /></linearGradient></defs>
      {on(3) ? <rect x={150} y={160} width={400} height={200} rx={100} fill={K.mag} opacity={0.5} filter="url(#gl51)" /> : null}
      {on(1) ? <rect x={182} y={198} width={360} height={160} rx={80} fill="#000" opacity={0.4} filter="url(#sh51)" /> : null}
      <rect x={170} y={180} width={360} height={160} rx={80} fill={K.mag} stroke={on(0) ? K.gold : 'none'} strokeWidth={12} />
      <rect x={170} y={180} width={360} height={160} rx={80} fill="url(#bv51)" />
      <text x={350} y={282} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={56} fill="#fff">PLAY</text>
      {st.map((n, i) => <g key={n} transform={`translate(640 ${120 + i * 90})`} opacity={pr(t, 0.2 + i * 0.1, 0.3)}>
        <rect width={44} height={44} rx={8} fill={on(i) ? K.green : '#fff'} stroke={INK} strokeWidth={3} />
        {on(i) ? <path d="M 10 22 L 19 32 L 35 12" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" /> : null}
        <text x={64} y={34} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={INK}>{n}</text></g>)}
      <Ar x={500} y={620} s={36} t={t} a={3.8} c={K.violet}>زي فوتوشوب بالظبط.. بس بتتحرك</Ar>
    </Stage>
  );
};

// 52 how a motion video is made: idea -> script -> storyboard -> design -> animate -> sound -> render (a path of stations)
const S52: React.FC<{t: number; v: number}> = ({t}) => {
  const st = ['فكرة', 'سكريبت', 'ستوري بورد', 'تصميم', 'تحريك', 'صوت', 'رندر'];
  const P = st.map((_, i) => [120 + (i % 4) * 250 + (Math.floor(i / 4) ? 125 : 0), Math.floor(i / 4) ? 430 : 180]);
  const k = clamp((t - 0.3) / 3.6) * (st.length - 1);
  const bi = Math.floor(k), bf = k - bi;
  const bp = bi >= st.length - 1 ? P[st.length - 1] : [mix(P[bi][0], P[bi + 1][0], bf), mix(P[bi][1], P[bi + 1][1], bf)];
  return (
    <Stage>
      <SkP t={t} a={0} dur={1.6} d={'M ' + P.map((p) => p.join(' ')).join(' L ')} stroke={K.violet} sw={5} strokeDasharray="4 12" />
      {st.map((s, i) => <g key={i}>
        <Card x={P[i][0] - 95} y={P[i][1] - 55} w={190} h={110} t={t} a={0.3 + i * 0.5} fill={i <= k ? COL[i % COL.length] : '#fff'}>
          <text x={95} y={48} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={30} fill={INK}>{i + 1}</text>
          <text x={95} y={90} textAnchor="middle" fontFamily="Cairo" fontWeight={900} fontSize={28} fill={INK} direction="rtl">{s}</text>
        </Card></g>)}
      <Ball x={bp[0]} y={bp[1] - 90} r={22} c={K.gold} />
      <Ar x={500} y={640} s={36} t={t} a={3.8} c={K.violet}>التحريك خطوة واحدة من سبعة</Ar>
    </Stage>
  );
};

// 53 time-saving plugins: tiles light up, a stopwatch shows the time saved
const S53: React.FC<{t: number; v: number}> = ({t}) => {
  const P = ['Motion Tools', 'Overlord', 'Saber', 'Optical Flares', 'Flow', 'Duik'];
  const m = Math.round(60 - 50 * pr(t, 1.6, 2.4));
  return (
    <Stage>
      {P.map((n, i) => <Card key={n} x={40 + (i % 3) * 230} y={60 + Math.floor(i / 3) * 190} w={210} h={160} t={t} a={0.2 + i * 0.25} fill={COL[i % COL.length]}>
        <rect x={20} y={20} width={50} height={50} rx={12} fill="#fff" stroke={INK} strokeWidth={3} />
        <text x={105} y={128} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={24} fill={INK}>{n}</text></Card>)}
      <g transform="translate(850 230)" opacity={pr(t, 1.4, 0.4)}>
        <circle r={110} fill="#fff" stroke={INK} strokeWidth={6} /><rect x={-14} y={-140} width={28} height={26} rx={6} fill={INK} />
        <path d={`M 0 0 L 0 -90 A 90 90 0 ${m > 30 ? 1 : 0} 1 ${90 * Math.sin(m / 60 * Math.PI * 2)} ${-90 * Math.cos(m / 60 * Math.PI * 2)} Z`} fill={K.red} opacity={0.75} />
        <text x={0} y={180} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={44} fill={INK}>{`${m} min`}</text>
      </g>
      <Ar x={500} y={640} s={36} t={t} a={3.2} c={K.violet}>نفس الشغل.. في وقت أقل بكتير</Ar>
    </Stage>
  );
};

// 54 content-aware fill: select the object -> it disappears from every frame
const S54: React.FC<{t: number; v: number}> = ({t}) => {
  const sel = pr(t, 0.8, 0.8), gone = pr(t, 2.4, 0.8);
  return (
    <Stage>
      {[0, 1, 2].map((i) => <g key={i} transform={`translate(${70 + i * 300} 90)`}>
        <rect width={260} height={200} rx={10} fill="#fff" stroke={INK} strokeWidth={4} />
        <g transform="scale(0.4333)"><Hill x={0} y={0} w={600} h={461} /></g>
        <g opacity={1 - gone}><rect x={150 + i * 12} y={110} width={40} height={70} rx={6} fill="#7A7A7A" stroke={INK} strokeWidth={3} /></g>
        <rect x={140 + i * 12} y={100} width={60} height={90} fill="none" stroke={K.gold} strokeWidth={4} strokeDasharray="8 6" opacity={sel * (1 - gone)} />
      </g>)}
      <g transform="translate(250 400)" opacity={pr(t, 1.6, 0.3)}><rect width={500} height={80} rx={16} fill={K.aeBg} />
        <text x={250} y={52} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={32} fill={K.ae}>Content-Aware Fill</text></g>
      <Cursor x={480} y={440} press={t > 2.2 && t < 2.6} />
      <Ar x={500} y={600} s={36} t={t} a={3.0} c={K.violet}>اختار الحاجة.. وتختفي من كل الفريمات</Ar>
    </Stage>
  );
};

// 55 tracking + stabilizer: tracker points follow a moving card, the text sticks to it; then shaky -> steady
const S55: React.FC<{t: number; v: number}> = ({t, v}) => {
  const x = 500 + 220 * Math.sin(t * 1.2), y = 250 + 80 * Math.sin(t * 1.9);
  const sh = v ? (t < 2.6 ? 1 : 0) : 0;
  const jx = sh * 18 * Math.sin(t * 23), jy = sh * 14 * Math.cos(t * 19);
  return (
    <Stage>
      <g transform={`translate(${jx} ${jy})`}>
        <rect x={60} y={40} width={880} height={440} rx={16} fill="#1B1F4A" />
        {v ? <Hill x={60} y={40} w={880} h={440} t={t} /> : <>
          <g transform={`translate(${x} ${y}) rotate(${10 * Math.sin(t)})`}><rect x={-110} y={-70} width={220} height={140} rx={12} fill="#fff" stroke={INK} strokeWidth={4} />
            <text x={0} y={16} textAnchor="middle" fontFamily="Cairo" fontWeight={900} fontSize={42} fill={K.mag} direction="rtl" opacity={pr(t, 2.0, 0.4)}>لازق فيه!</text></g>
          {[[-110, -70], [110, -70], [-110, 70], [110, 70]].map(([dx, dy], i) => <g key={i} opacity={pr(t, 0.6 + i * 0.15, 0.3)}>
            <rect x={x + dx - 18} y={y + dy - 18} width={36} height={36} fill="none" stroke={K.gold} strokeWidth={3} /><circle cx={x + dx} cy={y + dy} r={4} fill={K.gold} /></g>)}
        </>}
      </g>
      <En x={500} y={570} s={44} t={t} a={0.4} c={K.violet}>{v ? (sh ? 'Shaky…' : 'Warp Stabilizer ✓') : 'Track Motion'}</En>
      <Ar x={500} y={650} s={34} t={t} a={1.0}>{v ? 'والكاميرا المهزوزة تثبت' : 'الكلام بيمشي مع الحاجة اللي بتتحرك'}</Ar>
    </Stage>
  );
};

// 56 the whole course in one map: 25 diamonds light up along a winding road, then the finish check
const S56: React.FC<{t: number; v: number}> = ({t}) => {
  const pts = Array.from({length: 25}, (_, i) => { const row = Math.floor(i / 5), col = i % 5; const x = row % 2 ? 860 - col * 180 : 140 + col * 180; return [x, 70 + row * 110]; });
  const k = clamp((t - 0.2) / 4.2) * 25;
  return (
    <Stage>
      <path d={'M ' + pts.map((p) => p.join(' ')).join(' L ')} fill="none" stroke={INK} strokeOpacity={0.2} strokeWidth={8} strokeLinejoin="round" />
      {pts.map(([x, y], i) => <Dia key={i} x={x} y={y} s={20} c={i < k ? K.gold : '#fff'} on={i < k ? 1 + 0.2 * Math.max(0, 1 - (k - i)) : 0.8} />)}
      {pts.map(([x, y], i) => i < k ? <text key={'n' + i} x={x} y={y + 50} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={20} fill={INK}>{i + 1}</text> : null)}
      <Check x={500} y={630} t={t} a={4.6} s={42} />
      <Ar x={500} y={700} s={30} t={t} a={4.8} c={K.violet}>25 حلقة.. خلصت الرحلة</Ar>
    </Stage>
  );
};

export const scenes3: Record<string, Scene> = {
  '39': {name: 'Masks', C: S39}, '40': {name: 'Compositing', C: S40}, '41': {name: 'Time Remap', C: S41}, '42': {name: 'Puppet Pin', C: S42},
  '43': {name: 'Rigging', C: S43}, '44': {name: 'Reference', C: S44}, '45': {name: 'Chroma Key', C: S45}, '46': {name: 'Roto Brush', C: S46}, '46r': {name: 'Rotoscoping', C: S46R}, '57': {name: 'Roto Brush', C: S46},
  '47': {name: '3D Layers', C: S47}, '48': {name: '3D Plugins', C: S48}, '49': {name: 'Lip Sync', C: S49}, '50': {name: 'Blending Modes', C: S50},
  '51': {name: 'Layer Styles', C: S51}, '52': {name: 'Workflow', C: S52}, '53': {name: 'Plugins', C: S53}, '53L': {name: 'Plugins', C: S53L}, '54': {name: 'Content-Aware Fill', C: S54},
  '55': {name: 'Tracking', C: S55}, '56': {name: 'Course Map', C: S56},
};
