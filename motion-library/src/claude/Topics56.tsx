import React from 'react';
import {Img, interpolate, staticFile} from 'remotion';
import {AR, EN, ease} from '../film/kit';

// v3 (Aly 2026-12-04: «اكتب الـ 56 موضوع… كل واحد موشن جرافيك يوضح هو إيه» + «جملة واحدة دلوقتي»):
// Claude says ONE line («ودي الستة وخمسين موضوع، متقسمين على خمسة وعشرين فيديو») and the 56 topics run one by one, each with a
// small motion that SHOWS what it is (list: tools/recipes/motioncourse/topics56.py -> الـ56_موضوع.md). One topic on the stage at a
// time (never two together = overlap law), the 25-video strip on top tells which video it lives in.

const K = {ink: '#1F1E1C', dim: '#7A746A', card: '#FFFCF6', line: '#DCD2C0', clay: '#D97757', clayD: '#B4553A', aly: '#6B4EFF', alyL: '#E6E0FF',
  ok: '#2E9E6A', blue: '#5c9dff', teal: '#2bb3a3', orange: '#ff8a3d', red: '#E0483B', green: '#3BB54A', yel: '#FFC21A', sky: '#BFE3FF'};
const P = 'projects/claudeop/';
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ap = (t: number, a: number, d = 0.45) => interpolate(t, [a, a + d], [0, 1], {...cl, easing: ease});
const L = (a: number, b: number, u: number) => a + (b - a) * u;
const sm = (u: number) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
const en = (s: string) => <span style={{fontFamily: EN, direction: 'ltr', unicodeBidi: 'isolate'}}>{s}</span>;
const mx = (s: string) => s.split(/([A-Za-z0-9][A-Za-z0-9 .&+/\-]*[A-Za-z0-9]|[A-Za-z0-9])/).map((p, i) => (i % 2 ? <React.Fragment key={i}>{en(p)}</React.Fragment> : p));
const W = 700, H = 440;
const T: React.FC<{x: number; y: number; s?: number; c?: string; w?: number; en?: boolean; o?: number; children: React.ReactNode}> = ({x, y, s = 26, c = K.ink, w = 800, en: e, o = 1, children}) => (
  <text x={x} y={y} textAnchor="middle" dominantBaseline="middle" fontFamily={e ? EN : AR} fontWeight={w} fontSize={s} fill={c} opacity={o}>{children}</text>);
const Bee: React.FC<{x: number; y: number; r?: number; rot?: number}> = ({x, y, r = 1, rot = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${r})`}>
    <ellipse cx={-4} cy={-20} rx={16} ry={11} fill="#fff" opacity={0.85} stroke={K.line} /><ellipse cx={10} cy={-20} rx={13} ry={9} fill="#fff" opacity={0.85} stroke={K.line} />
    <ellipse rx={30} ry={20} fill={K.yel} stroke={K.ink} strokeWidth={3} />
    <rect x={-8} y={-19} width={8} height={38} fill={K.ink} /><rect x={8} y={-17} width={7} height={34} fill={K.ink} />
    <circle cx={26} cy={-5} r={3.5} fill={K.ink} />
  </g>);
const Man: React.FC<{x: number; y: number; s?: number; c?: string; arm?: number}> = ({x, y, s = 1, c = K.ink, arm = 0}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} stroke={c} strokeWidth={9} strokeLinecap="round" fill="none">
    <circle cx={0} cy={-95} r={22} fill={c} /><line x1={0} y1={-70} x2={0} y2={0} /><line x1={0} y1={0} x2={-25} y2={60} /><line x1={0} y1={0} x2={25} y2={60} />
    <line x1={0} y1={-55} x2={-35} y2={-20} /><line x1={0} y1={-55} x2={35 * Math.cos(arm)} y2={-55 + 45 * Math.sin(arm + 0.9)} />
  </g>);
const Sheep: React.FC<{x: number; y: number; c: string}> = ({x, y, c}) => (
  <g transform={`translate(${x} ${y})`}>
    {[[-40, 0], [-15, -18], [15, -18], [40, 0], [20, 16], [-20, 16], [0, 0]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={28} fill={c} stroke={K.ink} strokeWidth={2.5} />)}
    <ellipse cx={62} cy={-8} rx={18} ry={22} fill={K.ink} /><line x1={-25} y1={40} x2={-25} y2={68} stroke={K.ink} strokeWidth={7} /><line x1={25} y1={40} x2={25} y2={68} stroke={K.ink} strokeWidth={7} />
  </g>);
const Tree: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}><rect x={-10} y={0} width={20} height={70} fill="#8A5A3B" /><circle cx={0} cy={-20} r={55} fill={K.green} /></g>);
const File: React.FC<{x: number; y: number; ext: string; c?: string}> = ({x, y, ext, c = K.blue}) => (
  <g transform={`translate(${x} ${y})`}><path d="M -40 -52 H 18 L 40 -30 V 52 H -40 Z" fill={K.card} stroke={K.ink} strokeWidth={3} /><rect x={-40} y={10} width={80} height={30} fill={c} />
    <T x={0} y={26} s={20} c="#fff" en>{ext}</T></g>);
const Logo: React.FC<{k: 'ae' | 'ps' | 'ai'; x: number; y: number; s?: number}> = ({k, x, y, s = 90}) => k === 'ai' ? (
  <div style={{position: 'absolute', left: x - s / 2, top: y - s / 2, width: s, height: s, borderRadius: s * 0.2, background: '#330000', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EN, fontWeight: 800, fontSize: s * 0.48, color: '#FF9A00'}}>Ai</div>
) : <Img src={staticFile(P + (k === 'ae' ? 'after-effects.svg' : 'photoshop.svg'))} style={{position: 'absolute', left: x - s / 2, top: y - s / 2, width: s, height: s}} />;
const star = (n: number, r1: number, r2: number, rot = -90) => Array.from({length: n * 2}).map((_, i) => { const r = i % 2 ? r2 : r1; const a = ((rot + (i * 180) / n) * Math.PI) / 180; return [r * Math.cos(a), r * Math.sin(a)]; });
const poly = (pts: number[][], cx: number, cy: number) => pts.map(([x, y]) => `${cx + x},${cy + y}`).join(' ');
const mix = (A: number[][], B: number[][], u: number) => A.map(([x, y], i) => [L(x, B[i][0], u), L(y, B[i][1], u)]);
const S: React.FC<{children: React.ReactNode}> = ({children}) => <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>{children}</svg>;

// one motion per topic. u = 0..1 progress of the play part, lt = seconds since the topic appeared
const MO: ((u: number, lt: number) => React.ReactNode)[] = [
  // 1 cave drawing -> map of fields
  (u) => { const d = ap(u, 0, 0.35); const b = ap(u, 0.35, 0.4);
    const N: [number, number, string][] = [[520, 70, 'تصميم'], [600, 180, 'موشن'], [600, 290, '3D'], [520, 390, 'ألعاب']];
    return <S><rect x={30} y={90} width={230} height={260} rx={30} fill="#C9B79C" /><g opacity={1 - 0.5 * b}><Man x={145} y={300} s={0.95} c="#6B3B22" /></g>
      <path d="M 60 330 L 230 330" stroke="#6B3B22" strokeWidth={5} strokeDasharray={300} strokeDashoffset={300 * (1 - d)} />
      {N.map(([x, y, n], i) => { const a = ap(u, 0.4 + i * 0.1, 0.25); return <g key={i} opacity={a}><line x1={265} y1={220} x2={L(265, x - 60, a)} y2={L(220, y, a)} stroke={K.aly} strokeWidth={5} />
        <rect x={x - 70} y={y - 30} width={140} height={60} rx={30} fill={K.aly} /><T x={x} y={y} c="#fff" s={26}>{n}</T></g>; })}</S>; },
  // 2 static poster starts moving
  (u, lt) => { const m = ap(u, 0.25, 0.3); return <S><rect x={220} y={30} width={260} height={380} rx={16} fill={K.card} stroke={K.ink} strokeWidth={3} />
    <circle cx={350} cy={140 - m * Math.abs(Math.sin(lt * 5)) * 60} r={55} fill={K.clay} />
    <rect x={L(250, 250 + 60 * Math.sin(lt * 3), m)} y={235} width={200} height={30} rx={8} fill={K.aly} />
    <rect x={260} y={300} width={180 * (1 - m * 0.5 + m * 0.5 * Math.abs(Math.sin(lt * 4)))} height={16} rx={8} fill={K.dim} />
    <rect x={260} y={330} width={130} height={16} rx={8} fill={K.dim} transform={`rotate(${m * 8 * Math.sin(lt * 4)} 325 338)`} /></S>; },
  // 3 design rules: scattered squares line up
  (u) => { const a = sm(ap(u, 0.1, 0.6)); const C = [K.clay, K.aly, K.teal, K.yel];
    const A = [[90, 80, 40], [560, 330, -30], [280, 360, 60], [520, 60, -50]]; return <S>
    <line x1={60} y1={290} x2={640} y2={290} stroke={K.aly} strokeWidth={3} strokeDasharray="10 8" opacity={a} />
    {A.map(([x, y, r], i) => <rect key={i} x={L(x, 130 + i * 120, a) - 45} y={L(y, 245, a) - 45} width={90} height={90} rx={12} fill={C[i]} transform={`rotate(${L(r, 0, a)} ${L(x, 130 + i * 120, a)} ${L(y, 245, a)})`} />)}
    <T x={350} y={360} s={24} c={K.dim} o={ap(u, 0.7)}>توازن · محاذاة · تكرار</T></S>; },
  // 4 After Effects = Photoshop of video
  (u) => { const ph = ap(u, 0.35, 0.6); return <div><Logo k="ps" x={190} y={170} s={130} /><Logo k="ae" x={510} y={170} s={130} />
    <S><T x={350} y={170} s={60} c={K.dim} en>≈</T><rect x={410} y={280} width={200} height={14} rx={7} fill={K.line} /><rect x={410} y={280} width={200 * ph} height={14} rx={7} fill={K.aly} />
      <line x1={410 + 200 * ph} y1={265} x2={410 + 200 * ph} y2={310} stroke={K.red} strokeWidth={4} /><T x={190} y={300} s={26}>صورة</T><T x={510} y={340} s={26}>فيديو</T></S></div>; },
  // 5 resolution (pixels) + frame rate
  (u) => { const c = Math.round(L(8, 34, ap(u, 0.05, 0.55))); const R = 130, cx = 200, cy = 210; const cells: React.ReactNode[] = [];
    for (let x = cx - R; x < cx + R; x += c) for (let y = cy - R; y < cy + R; y += c) if ((x + c / 2 - cx) ** 2 + (y + c / 2 - cy) ** 2 < R * R) cells.push(<rect key={`${x}_${y}`} x={x} y={y} width={c - 1} height={c - 1} fill={K.clay} />);
    const fr = Math.min(24, Math.floor(ap(u, 0.3, 0.6) * 24) + 1);
    return <S>{cells}<rect x={430} y={80} width={220} height={200} rx={14} fill={K.card} stroke={K.ink} strokeWidth={3} />
      <circle cx={455 + fr * 7.5} cy={180 - Math.abs(Math.sin(fr / 4)) * 70} r={18} fill={K.aly} />
      <T x={540} y={320} s={30} en>{`${fr} / 24`}</T><T x={540} y={360} s={22} c={K.dim}>صورة في الثانية</T></S>; },
  // 6 the AE interface
  (u) => { const R: [number, number, number, number, string][] = [[30, 30, 190, 240, 'ملفاتك'], [240, 30, 430, 240, 'الشاشة'], [30, 290, 640, 120, 'خط الزمن']];
    return <S>{R.map(([x, y, w, h, n], i) => { const a = ap(u, 0.05 + i * 0.2, 0.3); return <g key={i} opacity={a} transform={`translate(${(1 - a) * 30} 0)`}><rect x={x} y={y} width={w} height={h} rx={12} fill={i === 1 ? '#2B2B33' : K.card} stroke={K.ink} strokeWidth={3} />
      <T x={x + w / 2} y={y + h / 2} s={30} c={i === 1 ? '#fff' : K.ink}>{n}</T></g>; })}</S>; },
  // 7 composition settings
  (u) => { const f = ap(u, 0.05, 0.4); const I = ['1920×1080', '30 fps', '10 s']; return <S>
    <rect x={60} y={90} width={360 * f} height={203} rx={6} fill="#2B2B33" stroke={K.aly} strokeWidth={4} strokeDasharray="14 8" />
    {I.map((s, i) => <T key={i} x={560} y={120 + i * 80} s={36} en c={i === 0 ? K.aly : K.ink} o={ap(u, 0.3 + i * 0.15, 0.25)}>{s}</T>)}</S>; },
  // 8 import + preview
  (u) => { const p = ap(u, 0.55, 0.15); return <S><path d="M 90 230 H 170 L 190 210 H 290 V 360 H 90 Z" fill={K.yel} stroke={K.ink} strokeWidth={3} />
    {[0, 1, 2].map((i) => { const a = sm(ap(u, i * 0.12, 0.35)); return <g key={i} opacity={1 - ap(u, 0.3 + i * 0.12, 0.1)}><File x={L(100 + i * 90, 190, a)} y={L(80, 280, a)} ext={['PNG', 'MP3', 'PSD'][i]} c={[K.teal, K.clay, K.blue][i]} /></g>; })}
    <rect x={380} y={100} width={280} height={180} rx={12} fill="#2B2B33" /><circle cx={420 + 200 * ap(u, 0.6, 0.4)} cy={190} r={20} fill={K.clay} opacity={p} />
    <rect x={440} y={320} width={160} height={56} rx={12} fill={p > 0.5 ? K.aly : K.card} stroke={K.ink} strokeWidth={3} /><T x={520} y={349} s={26} c={p > 0.5 ? '#fff' : K.ink} en>Space</T></S>; },
  // 9 layers: the top one covers
  (u) => { const sw = ap(u, 0.45, 0.3); const C = [K.clay, K.teal, K.aly]; const order = sw > 0.5 ? [2, 0, 1] : [0, 1, 2];
    return <S>{order.map((i) => <rect key={i} x={170 + i * 90 - (i === 2 ? sw * 30 : 0)} y={70 + i * 50} width={260} height={180} rx={16} fill={C[i]} stroke={K.ink} strokeWidth={3} />)}
      <T x={350} y={400} s={26} c={K.dim}>اللي فوق بيغطي اللي تحت</T></S>; },
  // 10 anchor point
  (u) => { const r1 = sm(ap(u, 0, 0.4)) * 180; const mv = ap(u, 0.42, 0.15); const r2 = sm(ap(u, 0.58, 0.4)) * 180; const ax = L(350, 410, mv), ay = L(220, 280, mv);
    return <S><g transform={`rotate(${r1} 350 220) rotate(${r2} 410 280)`}><rect x={290} y={160} width={120} height={120} rx={10} fill={K.aly} /></g>
      <circle cx={ax} cy={ay} r={12} fill="#fff" stroke={K.red} strokeWidth={5} /><line x1={ax - 22} y1={ay} x2={ax + 22} y2={ay} stroke={K.red} strokeWidth={3} /><line x1={ax} y1={ay - 22} x2={ax} y2={ay + 22} stroke={K.red} strokeWidth={3} /></S>; },
  // 11 keyframes: bee between two points
  (u) => { const p = ap(u, 0.15, 0.7); return <S><Bee x={L(130, 570, p)} y={170} r={1.4} />
    <rect x={60} y={320} width={580} height={70} rx={10} fill={K.card} stroke={K.ink} strokeWidth={3} />
    {[130, 570].map((x, i) => <rect key={i} x={x - 14} y={341} width={28} height={28} fill={K.yel} stroke={K.ink} strokeWidth={3} transform={`rotate(45 ${x} 355)`} opacity={ap(u, i * 0.1)} />)}
    <line x1={L(130, 570, p)} y1={305} x2={L(130, 570, p)} y2={400} stroke={K.red} strokeWidth={4} /></S>; },
  // 12 motion path + auto-orient + motion blur
  (u) => { const p = ap(u, 0.05, 0.85); const pt = (q: number) => { const x = L(70, 630, q); return [x, 300 - Math.sin(q * Math.PI) * 220]; };
    const [x, y] = pt(p); const [x2, y2] = pt(Math.min(1, p + 0.01)); const rot = (Math.atan2(y2 - y, x2 - x) * 180) / Math.PI;
    return <S><path d={Array.from({length: 41}).map((_, i) => `${i ? 'L' : 'M'} ${pt(i / 40).join(' ')}`).join(' ')} stroke={K.aly} strokeWidth={4} strokeDasharray="10 9" fill="none" />
      {[0.06, 0.045, 0.03, 0.015].map((d, i) => { const [a, b] = pt(Math.max(0, p - d)); return <g key={i} opacity={0.12 + i * 0.06}><Bee x={a} y={b} r={1.1} rot={rot} /></g>; })}<Bee x={x} y={y} r={1.1} rot={rot} /></S>; },
  // 13 render queue -> MP4
  (u) => { const p = ap(u, 0.1, 0.55); const f = ap(u, 0.7, 0.2); return <S><rect x={40} y={110} width={420} height={110} rx={14} fill={K.card} stroke={K.ink} strokeWidth={3} />
    <text x={70} y={152} fontFamily={EN} fontWeight={800} fontSize={26} fill={K.ink}>Render Queue</text><rect x={70} y={175} width={360} height={20} rx={10} fill={K.line} /><rect x={70} y={175} width={360 * p} height={20} rx={10} fill={K.ok} />
    <g opacity={f} transform={`translate(${580} ${170}) scale(${0.6 + 0.4 * f})`}><File x={0} y={0} ext="MP4" c={K.aly} /></g></S>; },
  // 14 FFmpeg one line
  (u) => { const cmd = 'ffmpeg -i in.mov out.mp4'; const n = Math.floor(ap(u, 0.05, 0.5) * cmd.length); const sw = ap(u, 0.7, 0.2);
    return <S><rect x={30} y={60} width={640} height={150} rx={14} fill="#16161A" /><text x={60} y={145} fontFamily="Consolas, monospace" fontSize={32} fill="#7CFC9A">{'> ' + cmd.slice(0, n)}</text>
      <g transform="translate(350 320)"><File x={0} y={0} ext={sw > 0.5 ? 'MP4' : 'MOV'} c={sw > 0.5 ? K.aly : K.dim} /></g></S>; },
  // 15 first task + live review
  (u) => { const st = ap(u, 0.45, 0.15); return <S><rect x={170} y={60} width={360} height={300} rx={18} fill={K.card} stroke={K.ink} strokeWidth={3} /><T x={350} y={120} s={40} w={900}>تاسك</T>
    {[0, 1, 2].map((i) => <rect key={i} x={220} y={175 + i * 45} width={260 - i * 50} height={16} rx={8} fill={K.line} />)}
    <g opacity={st} transform={`translate(470 300) scale(${2 - st}) rotate(-12)`}><circle r={62} fill="none" stroke={K.ok} strokeWidth={8} /><path d="M -28 0 L -8 22 L 30 -22" stroke={K.ok} strokeWidth={11} fill="none" strokeLinecap="round" /></g></S>; },
  // 16 raster vs vector
  (u) => { const z = L(1, 2.1, ap(u, 0.15, 0.6)); const R = 60, c = 14; const cells: React.ReactNode[] = [];
    for (let x = -R; x < R; x += c) for (let y = -R; y < R; y += c) if ((x + c / 2) ** 2 + (y + c / 2) ** 2 < R * R) cells.push(<rect key={`${x}_${y}`} x={x} y={y} width={c} height={c} fill={K.clay} />);
    return <S><g transform={`translate(190 200) scale(${z})`}>{cells}</g><g transform={`translate(510 200) scale(${z})`}><circle r={R} fill={K.aly} /></g>
      <T x={190} y={400} s={30} en>Raster</T><T x={510} y={400} s={30} en>Vector</T></S>; },
  // 17 Photoshop: picture split into layers in depth
  (u) => { const a = sm(ap(u, 0.15, 0.6)); const lay = (z: number, el: React.ReactNode, k: number) => (
    <div key={k} style={{position: 'absolute', left: 150, top: 40, width: 400, height: 300, transform: `translateZ(${-z * a}px) translateX(${z * a * 0.35}px)`, borderRadius: 14, overflow: 'visible'}}>{el}</div>);
    return <div style={{position: 'absolute', inset: 0, perspective: 900}}><div style={{position: 'absolute', inset: 0, transformStyle: 'preserve-3d', transform: `rotateY(${-22 * a}deg)`}}>
      {lay(260, <div style={{width: '100%', height: '100%', borderRadius: 14, background: `linear-gradient(${K.sky}, #FFE7C2)`, border: `3px solid ${K.ink}`}} />, 0)}
      {lay(130, <svg width={400} height={300}><Tree x={110} y={190} s={1.1} /></svg>, 1)}
      {lay(0, <svg width={400} height={300}><Man x={270} y={230} s={0.85} /></svg>, 2)}</div>
      <Logo k="ps" x={640} y={60} s={70} /></div>; },
  // 18 Illustrator: change colour -> AE updates
  (u) => { const a = ap(u, 0.2, 0.15), b = ap(u, 0.6, 0.15); const ar = ap(u, 0.3, 0.3);
    return <div><Logo k="ai" x={165} y={50} s={70} /><Logo k="ae" x={535} y={50} s={70} /><S><Sheep x={165} y={230} c={a > 0.5 ? K.red : '#fff'} /><Sheep x={535} y={230} c={b > 0.5 ? K.red : '#fff'} />
      <path d={`M 270 230 L ${270 + 150 * ar} 230`} stroke={K.aly} strokeWidth={6} /><polygon points="425,215 445,230 425,245" fill={K.aly} opacity={ar} /></S></div>; },
  // 19 mood board
  (u) => <S><rect x={50} y={30} width={600} height={380} rx={14} fill="#E9DDC8" />
    {[[90, 60, 220, 150, K.sky], [330, 60, 280, 110, '#F6C6A8'], [90, 230, 160, 150, '#B8D8B0'], [270, 190, 170, 120, '#C9B8F0']].map(([x, y, w, h, c], i) => { const a = ap(u, i * 0.1, 0.25);
      return <rect key={i} x={x as number} y={y as number} width={w as number} height={h as number} rx={8} fill={c as string} stroke="#fff" strokeWidth={6} opacity={a} transform={`rotate(${(i % 2 ? 3 : -3) * a} ${(x as number) + 40} ${(y as number) + 40})`} />; })}
    {[K.clay, K.aly, K.teal, K.yel, K.ink].map((c, i) => <circle key={i} cx={480 + (i % 3) * 55} cy={230 + Math.floor(i / 3) * 70} r={24 * ap(u, 0.45 + i * 0.07, 0.2)} fill={c} />)}</S>,
  // 20 keyframe types
  (u) => { const p = ap(u, 0.1, 0.8); const F = [(x: number) => x, sm, (x: number) => (x < 0.5 ? 0 : 1)]; const N = ['Linear', 'Ease', 'Hold'];
    const G = ['M -14 0 L 0 -14 L 14 0 L 0 14 Z', 'M -14 -14 L 14 -14 L 0 0 L 14 14 L -14 14 L 0 0 Z', 'M -13 -13 H 13 V 13 H -13 Z'];
    return <S>{F.map((f, i) => <g key={i} transform={`translate(0 ${80 + i * 130})`}><path d={G[i]} transform="translate(60 0)" fill={K.yel} stroke={K.ink} strokeWidth={3} />
      <text x={100} y={8} fontFamily={EN} fontWeight={800} fontSize={24} fill={K.ink}>{N[i]}</text><line x1={240} y1={0} x2={650} y2={0} stroke={K.line} strokeWidth={4} />
      <circle cx={L(250, 640, f(p))} cy={0} r={22} fill={[K.clay, K.aly, K.teal][i]} /></g>)}</S>; },
  // 21 Graph Editor: straight -> S curve
  (u, lt) => { const m = ap(u, 0.15, 0.4); const f = (x: number) => L(x, sm(x), m); const q = Math.min(1, (lt % 1.4) / 1.1);
    return <S><rect x={60} y={170} width={380} height={240} rx={10} fill={K.card} stroke={K.ink} strokeWidth={3} />
      <path d={Array.from({length: 41}).map((_, i) => `${i ? 'L' : 'M'} ${80 + i * 8.5} ${390 - f(i / 40) * 200}`).join(' ')} stroke={K.aly} strokeWidth={6} fill="none" />
      <line x1={80} y1={60} x2={640} y2={60} stroke={K.line} strokeWidth={4} /><circle cx={L(80, 640, f(q))} cy={60} r={26} fill={K.clay} />
      <T x={570} y={250} s={30} c={m > 0.5 ? K.ok : K.dim}>{m > 0.5 ? 'طبيعية' : 'آلية'}</T></S>; },
  // 22 motion blur
  (u, lt) => { const q = (lt % 0.8) / 0.8; const x = L(60, 640, q); return <S><circle cx={x} cy={120} r={34} fill={K.clay} />
    {[...Array(7)].map((_, i) => <circle key={i} cx={x - i * 16} cy={300} r={34} fill={K.aly} opacity={i ? 0.18 : 1} />)}
    <text x={30} y={200} fontFamily={EN} fontSize={22} fill={K.dim}>off</text><text x={30} y={380} fontFamily={EN} fontSize={22} fill={K.aly} fontWeight={800}>Motion Blur</text></S>; },
  // 23 task: a 20-30 s video
  (u) => { const v = Math.round(L(20, 30, ap(u, 0.1, 0.7))); const a = (v - 20) / 10; const r = 120, C = 2 * Math.PI * r;
    return <S><circle cx={350} cy={220} r={r} fill={K.card} stroke={K.line} strokeWidth={18} /><circle cx={350} cy={220} r={r} fill="none" stroke={K.aly} strokeWidth={18} strokeDasharray={C} strokeDashoffset={C * (1 - a)} transform="rotate(-90 350 220)" />
      <rect x={335} y={70} width={30} height={22} rx={5} fill={K.ink} /><T x={350} y={225} s={70} en>{`${v}s`}</T></S>; },
  // 24 Arabic text written correctly
  (u) => { const j = ap(u, 0.45, 0.25); return <S><g opacity={1 - j}>{['م', 'و', 'ش', 'ن'].map((c, i) => <T key={i} x={520 - i * 110} y={200 + Math.sin(i * 2) * 30} s={90} c={K.red}>{c}</T>)}</g>
    <g opacity={j} transform={`translate(350 210) scale(${0.8 + 0.2 * j})`}><T x={0} y={0} s={130} c={K.aly}>موشن</T></g><T x={350} y={380} s={26} c={K.dim} o={j}>الحروف اتلمّت صح</T></S>; },
  // 25 Effects & Presets
  (u) => { const d = sm(ap(u, 0.2, 0.4)); const g = ap(u, 0.6, 0.2); const N = ['Glow', 'Blur', 'Wave', 'Shadow'];
    return <S><rect x={30} y={40} width={200} height={360} rx={14} fill={K.card} stroke={K.ink} strokeWidth={3} />
      {N.map((n, i) => <g key={i} transform={i === 0 ? `translate(${d * 300} ${d * 120})` : ''} opacity={i === 0 ? 1 - g : 1}><rect x={50} y={70 + i * 80} width={160} height={52} rx={26} fill={i === 0 ? K.yel : K.line} /><T x={130} y={96 + i * 80} s={24} en>{n}</T></g>)}
      <text x={480} y={230} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={84} fill={g > 0.5 ? '#FFE8A0' : K.ink} style={{filter: g > 0.5 ? 'drop-shadow(0 0 14px #FFC21A) drop-shadow(0 0 28px #FF9A00)' : 'none'}}>Motion</text></S>; },
  // 26 text on a path + source text
  (u) => { const o = L(0, 45, ap(u, 0.05, 0.75)); const sw = ap(u, 0.75, 0.1) > 0.5;
    return <S><defs><path id="tp26" d="M 40 330 C 180 60, 420 60, 660 300" /></defs><use href="#tp26" stroke={K.line} strokeWidth={4} fill="none" strokeDasharray="10 8" />
      <text fontFamily={EN} fontWeight={900} fontSize={64} fill={sw ? K.clay : K.aly}><textPath href="#tp26" startOffset={`${o}%`}>{sw ? 'Graphic' : 'Motion'}</textPath></text></S>; },
  // 27 typewriter
  (u, lt) => { const s = 'After Effects'; const n = Math.floor(ap(u, 0.05, 0.75) * s.length); return <S>
    <text x={350} y={230} textAnchor="middle" fontFamily="Consolas, monospace" fontWeight={700} fontSize={70} fill={K.ink}>{s.slice(0, n) + (lt % 0.5 < 0.25 ? '|' : ' ') + ' '.repeat(s.length - n)}</text></S>; },
  // 28 a strong 360 spin
  (u) => <S><g transform={`rotate(${sm(ap(u, 0.1, 0.7)) * 360} 350 220)`}><text x={350} y={245} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={100} fill={K.aly}>Rotate</text></g>
    <path d="M 560 110 A 230 230 0 1 1 545 95" stroke={K.clay} strokeWidth={5} fill="none" strokeDasharray="12 10" opacity={0.6} /><T x={350} y={400} s={30} en c={K.clay}>360°</T></S>,
  // 29 Text Animator: every letter alone
  (u, lt) => { const s = 'Animator'; return <S>{s.split('').map((c, i) => <text key={i} x={120 + i * 66} y={240 - Math.max(0, Math.sin(lt * 6 - i * 0.6)) * 70 * ap(u, 0.1, 0.3)} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={88} fill={i % 2 ? K.aly : K.clay}>{c}</text>)}</S>; },
  // 30 parenting + null
  (u, lt) => { const p = ap(u, 0, 0.5) > 0 && u < 0.55 ? Math.sin(lt * 5) * 60 : 0; const nl = ap(u, 0.55, 0.15); const nx = nl > 0 ? Math.sin((u - 0.55) * 14) * 70 : 0;
    return <S><g transform={`translate(${nx} 0)`}><Bee x={200} y={200 + p} r={1.3} /><line x1={240} y1={200 + p} x2={400} y2={200 + p} stroke={K.aly} strokeWidth={4} strokeDasharray="8 6" />
      <text x={410} y={214 + p} fontFamily={EN} fontWeight={900} fontSize={54} fill={K.ink}>Friends</text>
      <g opacity={nl}><rect x={300} y={330} width={100} height={70} fill="none" stroke={K.red} strokeWidth={4} strokeDasharray="10 6" /><text x={350} y={372} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={22} fill={K.red}>Null</text></g></g></S>; },
  // 31 pen tool shape
  (u) => { const pts = [[160, 330], [250, 90], [450, 70], [560, 260], [380, 370]]; const n = ap(u, 0.05, 0.75) * pts.length; const k = Math.min(pts.length - 1, Math.floor(n));
    const d = pts.slice(0, k + 1).map(([x, y], i) => `${i ? 'L' : 'M'} ${x} ${y}`).join(' ') + (n >= pts.length - 0.01 ? ' Z' : '');
    return <S><path d={d} fill={n >= pts.length - 0.01 ? K.alyL : 'none'} stroke={K.aly} strokeWidth={5} />{pts.slice(0, k + 1).map(([x, y], i) => <rect key={i} x={x - 9} y={y - 9} width={18} height={18} fill="#fff" stroke={K.aly} strokeWidth={4} />)}
      <path d={`M ${pts[k][0]} ${pts[k][1]} l 18 -40 l 14 6 Z`} fill={K.ink} /></S>; },
  // 32 morph circle -> star -> square
  (u) => { const C = star(5, 130, 130), St = star(5, 150, 62), Sq = star(5, 120, 120, -54).map(([x, y]) => [Math.max(-120, Math.min(120, x * 1.3)), Math.max(-120, Math.min(120, y * 1.3))]);
    const a = sm(ap(u, 0.05, 0.4)), b = sm(ap(u, 0.55, 0.4)); return <S><polygon points={poly(mix(mix(C, St, a), Sq, b), 350, 220)} fill={b > 0.5 ? K.teal : a > 0.5 ? K.yel : K.clay} stroke={K.ink} strokeWidth={4} strokeLinejoin="round" /></S>; },
  // 33 fill + stroke order
  (u) => { const w = L(6, 46, ap(u, 0.05, 0.35)); const under = ap(u, 0.55, 0.1) > 0.5;
    return <S><rect x={200} y={90} width={300} height={260} rx={40} fill={K.blue} stroke={K.orange} strokeWidth={w} style={{paintOrder: under ? 'stroke' : 'normal'}} />
      <T x={350} y={410} s={26} c={K.dim}>{under ? 'الحدود تحت الحشو' : 'الحدود فوق الحشو'}</T></S>; },
  // 34 repeater
  (u) => { const n = 1 + Math.floor(ap(u, 0.05, 0.7) * 11.99); return <S>{[...Array(n)].map((_, i) => <ellipse key={i} cx={350} cy={130} rx={28} ry={90} fill={i % 2 ? K.clay : K.aly} opacity={0.75} transform={`rotate(${i * 30} 350 220)`} />)}<circle cx={350} cy={220} r={26} fill={K.yel} /></S>; },
  // 35 breaking down his real work: scene explodes into layers
  (u) => { const a = sm(ap(u, 0.15, 0.6)); const C = ['#3B4A6B', '#5B7BD5', '#F2EDE4', '#FFC21A']; return <div style={{position: 'absolute', inset: 0, perspective: 900}}>
    <div style={{position: 'absolute', inset: 0, transformStyle: 'preserve-3d', transform: `rotateX(${48 * a}deg) rotateZ(${-18 * a}deg)`}}>
      {C.map((c, i) => <div key={i} style={{position: 'absolute', left: 190, top: 90, width: 320, height: 220, borderRadius: 14, background: c, opacity: i === 0 ? 1 : 0.85, border: '3px solid #1F1E1C',
        transform: `translateZ(${i * 70 * a}px) scale(${i === 2 ? 0.5 : i === 3 ? 0.3 : i === 1 ? 0.75 : 1})`}} />)}</div></div>; },
  // 36 track matte: video inside the letters
  (u, lt) => <S><defs><clipPath id="cp36"><text x={350} y={290} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={190}>MATTE</text></clipPath></defs>
    <text x={350} y={290} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={190} fill="none" stroke={K.line} strokeWidth={3} />
    <g clipPath="url(#cp36)" opacity={ap(u, 0.1, 0.3)}>{[...Array(14)].map((_, i) => <rect key={i} x={-200 + i * 80 + ((lt * 160) % 160)} y={60} width={40} height={320} fill={i % 2 ? K.clay : K.aly} transform="rotate(20 350 220)" />)}</g></S>,
  // 37 mask reveal
  (u) => { const w = ap(u, 0.1, 0.7) * 520; return <S><defs><clipPath id="cp37"><rect x={90} y={30} width={w} height={380} rx={10} /></clipPath></defs>
    <rect x={90} y={30} width={520} height={380} rx={10} fill="none" stroke={K.line} strokeWidth={3} strokeDasharray="10 8" />
    <g clipPath="url(#cp37)"><rect x={90} y={30} width={520} height={380} fill={K.alyL} /><Man x={350} y={330} s={1.4} c={K.aly} /></g>
    <rect x={90 + w - 3} y={30} width={6} height={380} fill={K.yel} /></S>; },
  // 38 Harry Potter 2013 video opened into layers
  (u) => { const a = sm(ap(u, 0.3, 0.5)); const N = ['كروما', 'ماسك', 'تركيب']; return <S>
    {N.map((n, i) => <g key={i} transform={`translate(${L(0, (i - 1) * 200, a)} ${L(0, 40, a)})`} opacity={i === 1 ? 1 : a}><rect x={250} y={90} width={200} height={150} rx={12} fill={['#3BB54A', '#2B2B33', '#5B4A8B'][i]} stroke={K.ink} strokeWidth={3} />
      <T x={350} y={290} s={26} o={a}>{n}</T></g>)}
    <g opacity={1 - a}><rect x={250} y={90} width={200} height={150} rx={12} fill="#2B2B33" />{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={262 + i * 38} y={98} width={18} height={12} rx={3} fill="#fff" />)}
      <T x={350} y={180} s={54} c="#fff" en>2013</T></g></S>; },
  // 39 sound waveform + keys on the peaks
  (u) => { const h = [...Array(36)].map((_, i) => 0.2 + 0.8 * Math.abs(Math.sin(i * 0.7) * Math.cos(i * 0.23))); const pk = h.map((v, i) => (i > 0 && i < 35 && v > h[i - 1] && v > h[i + 1] && v > 0.55 ? i : -1)).filter((i) => i >= 0);
    return <S>{h.map((v, i) => <rect key={i} x={60 + i * 16.5} y={220 - v * 110} width={10} height={v * 220} rx={5} fill={K.teal} />)}
      {pk.map((i, k) => <rect key={i} x={60 + i * 16.5 - 9} y={370} width={20} height={20} fill={K.yel} stroke={K.ink} strokeWidth={3} transform={`rotate(45 ${60 + i * 16.5 + 1} 380)`} opacity={ap(u, 0.2 + k * 0.08, 0.15)} />)}</S>; },
  // 40 time remapping: slow, fast, stop
  (u) => { const q = ap(u, 0, 0.95); const ang = 360 * (q < 0.35 ? q * 0.6 : q < 0.7 ? 0.21 + (q - 0.35) * 3 : 1.26); const lab = q < 0.35 ? '×0.5' : q < 0.7 ? '×2' : '⏸';
    return <S><circle cx={300} cy={220} r={150} fill={K.card} stroke={K.ink} strokeWidth={6} />{[...Array(12)].map((_, i) => <line key={i} x1={300} y1={84} x2={300} y2={100} stroke={K.ink} strokeWidth={5} transform={`rotate(${i * 30} 300 220)`} />)}
      <line x1={300} y1={220} x2={300} y2={100} stroke={K.clay} strokeWidth={8} strokeLinecap="round" transform={`rotate(${ang} 300 220)`} /><circle cx={300} cy={220} r={10} fill={K.ink} />
      <T x={560} y={220} s={64} en c={K.aly}>{lab}</T></S>; },
  // 41 puppet pins
  (u, lt) => { const a = ap(u, 0.25, 0.2) > 0 ? -0.9 + Math.sin(lt * 5) * 0.8 : 0; return <S><Man x={350} y={330} s={2} c={K.aly} arm={a} />
    {[[350, 140], [280, 290], [420, 290], [350, 330], [350 + 70 * Math.cos(a), 220 + 90 * Math.sin(a + 0.9)]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={12} fill={K.yel} stroke={K.ink} strokeWidth={3} opacity={ap(u, i * 0.05, 0.15)} />)}</S>; },
  // 42 reference video -> copied motion
  (u, lt) => { const j = (d: number) => Math.max(0, Math.sin((lt - d) * 4)) * 90; return <S><rect x={40} y={60} width={290} height={300} rx={12} fill="#2B2B33" /><Man x={185} y={300 - j(0)} s={0.95} c="#fff" />
    <text x={185} y={395} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={24} fill={K.dim}>Reference</text><Man x={520} y={300 - j(0.25) * ap(u, 0.2, 0.2)} s={0.95} c={K.clay} /></S>; },
  // 43 chroma key
  (u) => { const k = ap(u, 0.25, 0.4); return <S><rect x={120} y={40} width={460} height={360} rx={12} fill={`url(#sky43)`} /><defs><linearGradient id="sky43" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#7EC8FF" /><stop offset="1" stopColor="#FFE2B8" /></linearGradient></defs>
    <rect x={120} y={40} width={460} height={360} rx={12} fill="#00C853" opacity={1 - k} /><Man x={350} y={330} s={1.5} c={K.ink} /></S>; },
  // 44 roto brush
  (u) => { const d = ap(u, 0.05, 0.6); const dim = ap(u, 0.65, 0.25); return <S><g opacity={1 - 0.75 * dim}>{[...Array(9)].map((_, i) => <rect key={i} x={120 + i * 52} y={40} width={26} height={360} fill={i % 2 ? '#E8D9BF' : '#CDBA99'} />)}</g>
    <Man x={350} y={330} s={1.5} c={K.aly} /><path d="M 350 120 C 440 120, 450 250, 430 330 L 400 430 L 300 430 L 270 330 C 250 250, 260 120, 350 120 Z" fill="none" stroke={K.ok} strokeWidth={6} strokeDasharray={1100} strokeDashoffset={1100 * (1 - d)} /></S>; },
  // 45 paint on video frame by frame
  (u) => { const n = Math.floor(ap(u, 0.05, 0.7) * 5.99); return <S>{[0, 1, 2, 3, 4].map((i) => <g key={i}><rect x={30 + i * 132} y={130} width={118} height={170} rx={8} fill="#2B2B33" opacity={i <= n ? 1 : 0.3} />
    {i <= n ? <path d={`M ${40 + i * 132} 280 Q ${60 + i * 132} ${200 - i * 15} ${80 + i * 132 + i * 6} ${170 + (i % 2) * 20}`} stroke={K.yel} strokeWidth={6} fill="none" strokeLinecap="round" /> : null}</g>)}</S>; },
  // 46 3D layers + camera + light
  (u, lt) => { const a = ap(u, 0.1, 0.5); return <div style={{position: 'absolute', inset: 0, perspective: 800}}>
    <div style={{position: 'absolute', inset: 0, transformStyle: 'preserve-3d', transform: `rotateY(${a * (25 + 12 * Math.sin(lt * 2))}deg) rotateX(${a * 12}deg)`}}>
      {[K.blue, K.teal, K.clay].map((c, i) => <div key={i} style={{position: 'absolute', left: 230 + i * 40, top: 90 + i * 20, width: 220, height: 160, borderRadius: 12, background: c, border: '3px solid #1F1E1C', transform: `translateZ(${(i - 1) * 140 * a}px)`}} />)}</div>
    <div style={{position: 'absolute', left: 560, top: 30, width: 90, height: 90, borderRadius: '50%', background: 'radial-gradient(#FFF6C8, rgba(255,214,90,0))', opacity: a}} /></div>; },
  // 47 3D programs and plugins
  (u) => <S>{[0, 1, 2].map((i) => { const a = ap(u, 0.1 + i * 0.15, 0.25); const x = 170 + i * 180, y = 230; return <g key={i} opacity={a} transform={`translate(${x} ${y + (1 - a) * 40})`}>
    <polygon points="0,-90 78,-45 0,0 -78,-45" fill="#B9A9F5" /><polygon points="-78,-45 0,0 0,90 -78,45" fill={K.aly} /><polygon points="78,-45 0,0 0,90 78,45" fill="#4A33C9" /></g>; })}
    <T x={350} y={390} s={44} en c={K.ink} o={ap(u, 0.6)}>3D</T></S>,
  // 48 precompose + Media Encoder
  (u) => { const f = sm(ap(u, 0.1, 0.35)); const m = sm(ap(u, 0.55, 0.35)); return <S>
    {[0, 1, 2].map((i) => <rect key={i} x={L(80, 120, f) + m * 330} y={L(110 + i * 70, 180, f)} width={L(280, 200, f)} height={L(50, 90, f)} rx={10} fill={[K.clay, K.teal, K.aly][i]} opacity={f > 0.9 && i < 2 ? 0 : 1} />)}
    <text x={220 + m * 330} y={235} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={26} fill="#fff" opacity={f}>Pre-comp</text>
    <rect x={430} y={330} width={240} height={70} rx={12} fill="none" stroke={K.ink} strokeWidth={3} strokeDasharray="10 6" /><text x={550} y={374} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={24} fill={K.ink}>Media Encoder</text></S>; },
  // 49 lip sync from the sound
  (u, lt) => { const v = Math.abs(Math.sin(lt * 9) * Math.sin(lt * 3.3)); return <S><circle cx={350} cy={170} r={130} fill={K.yel} stroke={K.ink} strokeWidth={5} />
    <circle cx={300} cy={130} r={14} fill={K.ink} /><circle cx={400} cy={130} r={14} fill={K.ink} /><ellipse cx={350} cy={220} rx={50} ry={6 + 40 * v * ap(u, 0.1, 0.2)} fill="#5A2418" />
    {[...Array(30)].map((_, i) => { const hh = Math.abs(Math.sin((lt - i * 0.03) * 9) * Math.sin((lt - i * 0.03) * 3.3)); return <rect key={i} x={110 + i * 16} y={380 - hh * 40} width={9} height={hh * 80 + 4} rx={4} fill={K.teal} />; })}</S>; },
  // 50 blending modes
  (u) => { const M = ['multiply', 'screen', 'difference'] as const; const k = Math.min(2, Math.floor(ap(u, 0.05, 0.85) * 3)); return <div style={{position: 'absolute', inset: 0}}>
    <div style={{position: 'absolute', left: 130, top: 40, width: 440, height: 300, borderRadius: 14, background: 'linear-gradient(90deg, #7EC8FF, #FFB27A)', isolation: 'isolate'}}>
      <div style={{position: 'absolute', left: 90, top: 30, width: 240, height: 240, borderRadius: '50%', background: K.aly, mixBlendMode: M[k]}} /></div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', fontFamily: EN, fontWeight: 800, fontSize: 40, color: K.ink}}>{M[k][0].toUpperCase() + M[k].slice(1)}</div></div>; },
  // 51 layer styles: shadow then glow
  (u) => { const s = ap(u, 0.15, 0.2), g = ap(u, 0.55, 0.2); return <S><text x={350} y={250} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={120} fill={g > 0.5 ? '#FFF3C4' : K.aly}
    style={{filter: `drop-shadow(${10 * s}px ${12 * s}px 0 rgba(0,0,0,${0.35 * s}))${g > 0.5 ? ' drop-shadow(0 0 18px #FFC21A) drop-shadow(0 0 36px #FF9A00)' : ''}`}}>Style</text>
    <T x={350} y={380} s={28} c={K.dim}>{g > 0.5 ? 'توهج' : s > 0.5 ? 'ظل' : ''}</T></S>; },
  // 52 steps of making a motion video
  (u) => { const N = ['فكرة', 'سكريبت', 'ستوري بورد', 'تحريك', 'صوت', 'رندر']; return <S>{N.map((n, i) => { const a = ap(u, i * 0.12, 0.2);
    return <g key={i} opacity={a}><rect x={560 - i * 100} y={360 - i * 55} width={120} height={50} rx={10} fill={i === 5 ? K.ok : K.aly} /><T x={620 - i * 100} y={385 - i * 55} s={20} c="#fff">{n}</T></g>; })}</S>; },
  // 53 plugins
  (u) => { const o = ap(u, 0.2, 0.3); return <S><rect x={230} y={200} width={240} height={160} rx={10} fill={K.clay} stroke={K.ink} strokeWidth={4} />
    <g transform={`rotate(${-70 * o} 230 200)`}><rect x={220} y={170} width={260} height={36} rx={8} fill={K.clayD} stroke={K.ink} strokeWidth={4} /></g>
    {[0, 1, 2, 3, 4].map((i) => { const a = ap(u, 0.4 + i * 0.06, 0.25); return <polygon key={i} points={poly(star(4, 24, 8), 350 + (i - 2) * 70 * a, 190 - 140 * a + Math.abs(i - 2) * 20)} fill={K.yel} opacity={a} />; })}
    <text x={350} y={300} textAnchor="middle" fontFamily={EN} fontWeight={900} fontSize={36} fill="#fff">Plugin</text></S>; },
  // 54 content-aware fill
  (u) => { const sel = ap(u, 0.1, 0.25); const gone = ap(u, 0.5, 0.3); return <S><rect x={90} y={40} width={520} height={360} rx={12} fill="#9FD3FF" /><rect x={90} y={250} width={520} height={150} fill="#C9B07A" />
    <g opacity={1 - gone}><ellipse cx={360} cy={270} rx={80} ry={55} fill="#7D7468" stroke={K.ink} strokeWidth={3} /></g>
    <ellipse cx={360} cy={270} rx={100} ry={75} fill="none" stroke={K.ink} strokeWidth={3} strokeDasharray="10 7" opacity={sel * (1 - gone)} /></S>; },
  // 55 tracking: text sticks to a moving thing
  (u, lt) => { const x = 110 + ((lt * 260) % 480), y = 260 + Math.sin(lt * 3) * 50; return <S><rect x={40} y={40} width={620} height={360} rx={12} fill="#2B2B33" />
    <rect x={x - 45} y={y - 25} width={90} height={50} rx={12} fill={K.clay} /><g opacity={ap(u, 0.1, 0.2)}><circle cx={x} cy={y} r={34} fill="none" stroke={K.yel} strokeWidth={3} /><line x1={x - 48} y1={y} x2={x + 48} y2={y} stroke={K.yel} strokeWidth={2} /><line x1={x} y1={y - 48} x2={x} y2={y + 48} stroke={K.yel} strokeWidth={2} /></g>
    <g opacity={ap(u, 0.35, 0.2)}><rect x={x - 70} y={y - 100} width={140} height={46} rx={23} fill="#fff" /><text x={x} y={y - 69} textAnchor="middle" fontFamily={EN} fontWeight={800} fontSize={24} fill={K.ink}>Tracked</text></g></S>; },
  // 56 stabilizer
  (u, lt) => { const amp = 22 * (1 - ap(u, 0.35, 0.35)); const dx = Math.sin(lt * 37) * amp, dy = Math.cos(lt * 29) * amp, r = Math.sin(lt * 23) * amp * 0.15;
    return <S><g transform={`translate(${dx} ${dy}) rotate(${r} 350 220)`}><rect x={130} y={60} width={440} height={300} rx={12} fill="#9FD3FF" stroke={K.ink} strokeWidth={4} /><rect x={130} y={250} width={440} height={110} fill={K.green} /><Tree x={250} y={200} s={0.8} /><circle cx={480} cy={130} r={36} fill={K.yel} /></g>
      <T x={350} y={410} s={26} c={amp < 1 ? K.ok : K.dim}>{amp < 1 ? 'ثابت' : 'مهزوز'}</T></S>; },
];

export type Mont = {t0: number; start: number; per: number; items: [string, number][]; vids: [number, string][]; w56: number; w25: number};

// board time t; window [t0, start + per*56 + 0.6]
export const Topics56: React.FC<{t: number; m: Mont}> = ({t, m}) => {
  const end = m.start + m.per * m.items.length + 0.5;
  if (!m.items.length || t < m.t0 - 0.1 || t > end + 0.5) return null;
  const vis = Math.min(ap(t, m.t0, 0.4), 1 - ap(t, end - 0.35, 0.35));
  const i = Math.max(-1, Math.min(m.items.length - 1, Math.floor((t - m.start) / m.per)));
  const lt = t - (m.start + i * m.per); const cur = i >= 0 ? m.items[i] : null; const vn = cur ? cur[1] : 0;
  const inn = ap(lt, 0.02, 0.16), out = ap(lt, m.per - 0.14, 0.12); const o = i >= 0 ? Math.min(inn, 1 - out) : 0;
  const u = Math.min(1, lt / (m.per - 0.3));
  const BX = 700, BR = 1810, SW = BR - BX;
  const segW = SW / m.vids.length;
  return (
    <div style={{position: 'absolute', inset: 0, opacity: vis}}>
      {/* title + counter */}
      <div style={{position: 'absolute', right: 1920 - BR, top: 140, display: 'flex', gap: 18, alignItems: 'center', direction: 'rtl'}}>
        <span style={{fontFamily: AR, fontWeight: 900, fontSize: 44, color: K.ink}}>{en(String(Math.round(56 * ap(t, m.w56 - 0.1, 0.8))))} موضوع</span>
        <span style={{fontFamily: AR, fontWeight: 900, fontSize: 44, color: K.dim, opacity: ap(t, m.w25 - 0.1)}}>←</span>
        <span style={{fontFamily: AR, fontWeight: 900, fontSize: 44, color: K.aly, opacity: ap(t, m.w25 - 0.1)}}>{en('25')} فيديو</span>
      </div>
      {i >= 0 ? <div style={{position: 'absolute', left: BX, top: 152, fontFamily: EN, fontWeight: 800, fontSize: 30, color: K.clay}}>{`${i + 1} / 56`}</div> : null}
      {/* the 25-video strip (video 1 on the right) */}
      {m.vids.map(([n], k) => { const a = ap(t, m.w25 - 0.05 + k * 0.035, 0.25); const on = n === vn; const done = n < vn;
        return <div key={n} style={{position: 'absolute', right: 1920 - BR + k * segW, top: 222, width: segW - 5, height: 40, borderRadius: 8, opacity: a,
          background: on ? K.aly : done ? '#B9AEF5' : K.card, boxShadow: '0 3px 10px rgba(80,60,30,0.08)', display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: EN, fontWeight: 800, fontSize: 17, color: on ? '#fff' : done ? '#fff' : K.dim, transform: `scale(${on ? 1.12 : 1})`}}>{n}</div>; })}
      {cur ? <div style={{position: 'absolute', right: 1920 - BR, left: BX, top: 276, textAlign: 'right', direction: 'rtl', fontFamily: AR, fontWeight: 800, fontSize: 26, color: K.aly}}>
        فيديو {en(String(vn))} · {mx(m.vids[vn - 1][1])}</div> : null}
      {/* stage: one topic at a time */}
      {cur ? <div style={{position: 'absolute', left: (BX + BR) / 2 - W / 2, top: 330, width: W, height: H, opacity: o, transform: `scale(${0.94 + 0.06 * inn})`}}>{MO[i](u, lt)}</div> : null}
      {cur ? <div style={{position: 'absolute', left: BX, right: 1920 - BR, top: 788, textAlign: 'center', direction: /[؀-ۿ]/.test(cur[0]) ? 'rtl' : 'ltr', opacity: o, fontFamily: AR, fontWeight: 900, fontSize: 44, color: K.ink}}>{mx(cur[0])}</div> : null}
    </div>
  );
};
