import React from 'react';
import {K, clamp} from './kit';
import {Ar, Arrow, Ball, Big, Card, Check, COL, Cursor, Dia, En, INK, LayerBar, loop, mix, pop, pr, Scene, SkC, SkP, SkR, Slider, Stage} from './sk';

// shorts 20-38 (episodes 9-17)

// 20 mood board: pinned pictures (drawn) + the palette pulled out of them
const S20: React.FC<{t: number; v: number}> = ({t}) => {
  const pics = [{x: 60, y: 40, r: -4, d: <><rect width={240} height={170} fill="#FF9F6B" /><circle cx={160} cy={110} r={40} fill="#FFE07A" /><path d="M 0 170 L 70 90 L 140 170 Z" fill="#7A3FB0" /></>},
    {x: 330, y: 60, r: 3, d: <><rect width={240} height={170} fill="#9AD8FF" /><path d="M 40 170 L 120 50 L 200 170 Z" fill="#E8B04C" /><path d="M 120 50 L 200 170 L 150 170 Z" fill="#C98A2E" /></>},
    {x: 80, y: 260, r: 2, d: <><rect width={240} height={170} fill="#20133F" />{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={30 + i * 45} cy={40 + (i % 2) * 50} r={6} fill="#fff" />)}<rect x={100} y={60} width={40} height={110} fill={K.mag} /></>},
    {x: 350, y: 270, r: -3, d: <><rect width={240} height={170} fill="#35C2A0" /><circle cx={120} cy={85} r={55} fill="#fff" opacity={0.7} /><circle cx={120} cy={85} r={30} fill={K.mag} /></>}];
  const pal = ['#FF9F6B', '#7A3FB0', K.mag, '#35C2A0', '#FFE07A'];
  return (
    <Stage>
      <rect x={30} y={20} width={620} height={480} rx={16} fill="#B98A5E" stroke={INK} strokeWidth={4} opacity={pr(t, 0, 0.3)} />
      {pics.map((p, i) => { const q = pop(t, 0.3 + i * 0.4); return (
        <g key={i} transform={`translate(${p.x + 120} ${p.y + 85}) rotate(${p.r + (1 - Math.min(1, q)) * 20}) scale(${Math.max(0, q)}) translate(-120 -85)`} opacity={q > 0 ? 1 : 0}>
          <rect x={-8} y={-8} width={256} height={186} fill="#fff" stroke={INK} strokeWidth={3} />{p.d}
          <circle cx={120} cy={-4} r={11} fill={COL[i]} stroke={INK} strokeWidth={3} />
        </g>); })}
      {pal.map((c, i) => { const q = pop(t, 2.4 + i * 0.25); return <g key={i} transform={`translate(${780} ${70 + i * 90}) scale(${Math.max(0, q)})`}>
        <rect x={-90} y={-35} width={180} height={70} rx={12} fill={c} stroke={INK} strokeWidth={4} /></g>; })}
      <Ar x={340} y={580} s={38} t={t} a={3.8} c={K.violet}>الإحساس الأول.. قبل أي حركة</Ar>
      <En x={780} y={560} s={30} t={t} a={3.6}>Palette</En>
    </Stage>
  );
};

// 21 three keyframe types: same start + end, three different motions (Linear / Ease / Hold) — the thumbnail's three balls
const S21: React.FC<{t: number; v: number}> = ({t, v}) => {
  const rows = [{k: 'lin', n: 'Linear', c: K.mag, f: (x: number) => x}, {k: 'ease', n: 'Easy Ease', c: K.gold, f: (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2)},
    {k: 'hold', n: 'Hold', c: K.cyan, f: (x: number) => (x < 0.999 ? 0 : 1)}] as const;
  const q = loop(t - 1.2, 2.6);
  return (
    <Stage>
      {rows.map((r, i) => {
        const y = 110 + i * 190, x0 = 260, x1 = 900;
        const k = t < 1.2 ? 0 : q < 0.8 ? r.f(q / 0.8) : 1;
        return (
          <g key={r.n} opacity={pr(t, 0.1 + i * 0.25, 0.4)}>
            <line x1={x0} y1={y} x2={x1} y2={y} stroke={INK} strokeOpacity={0.2} strokeWidth={6} strokeLinecap="round" />
            {v ? Array.from({length: 9}, (_, j) => <circle key={j} cx={mix(x0, x1, r.f(j / 8))} cy={y} r={6} fill={r.c} opacity={0.8} />) : null}
            <Ball x={mix(x0, x1, k)} y={y} r={34} c={r.c} />
            <Dia x={x0} y={y + 70} s={20} kind={r.k} on={1} /><Dia x={x1} y={y + 70} s={20} kind={r.k} on={1} />
            <En x={40} y={y + 12} s={34} anchor="start" t={t} a={0.3 + i * 0.25}>{r.n}</En>
          </g>);
      })}
      <Ar x={500} y={690} s={36} t={t} a={2.2} c={K.violet}>{v ? 'النقط = مكان الكورة في كل فريم' : 'نفس البداية والنهاية.. 3 حركات مختلفة'}</Ar>
    </Stage>
  );
};

// 22 speed graph: flat line = constant speed; ease = a hill; the ball above follows
const S22: React.FC<{t: number; v: number}> = ({t, v}) => {
  const ease = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
  const sp = (x: number) => (v ? 1 : 6 * x * (1 - x) * 1.0);
  const q = loop(t - 1.5, 2.4), gx0 = 120, gx1 = 880, gy = 560, gh = 260;
  const pts = Array.from({length: 61}, (_, i) => { const x = i / 60; return `${i ? 'L' : 'M'} ${mix(gx0, gx1, x)} ${gy - sp(x) / 1.5 * gh}`; }).join(' ');
  const k = t < 1.5 ? 0 : Math.min(1, q / 0.85);
  return (
    <Stage>
      <line x1={120} y1={100} x2={880} y2={100} stroke={INK} strokeOpacity={0.2} strokeWidth={6} />
      <Ball x={mix(120, 880, v ? k : ease(k))} y={100} r={32} c={K.gold} />
      <rect x={90} y={200} width={820} height={400} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      {[0, 1, 2, 3].map((i) => <line key={i} x1={gx0} y1={gy - i * 90} x2={gx1} y2={gy - i * 90} stroke={INK} strokeOpacity={0.1} strokeWidth={2} />)}
      <SkP t={t} a={0.3} dur={1.2} d={pts} stroke={K.mag} sw={7} />
      <line x1={mix(gx0, gx1, k)} y1={220} x2={mix(gx0, gx1, k)} y2={585} stroke={K.cyan} strokeWidth={4} opacity={t > 1.5 ? 1 : 0} />
      <circle cx={mix(gx0, gx1, k)} cy={gy - sp(k) / 1.5 * gh} r={12} fill={K.cyan} stroke={INK} strokeWidth={3} opacity={t > 1.5 ? 1 : 0} />
      <En x={120} y={240} s={26} anchor="start" t={t} a={0.3} c="#6B5A8A">Speed</En>
      <Ar x={500} y={680} s={36} t={t} a={1.8} c={K.violet}>{v ? 'خط مستقيم = سرعة ثابتة' : 'بيبدأ بطيء.. يسرع.. ويهدى'}</Ar>
    </Stage>
  );
};

// 23 value graph: an S-curve whose bezier handles get pulled -> steeper middle, snappier move
const S23: React.FC<{t: number; v: number}> = ({t}) => {
  const h = 60 + 260 * pr(t, 1.4, 1.2);
  const A = {x: 140, y: 560}, B = {x: 860, y: 230};
  const d = `M ${A.x} ${A.y} C ${A.x + h} ${A.y} ${B.x - h} ${B.y} ${B.x} ${B.y}`;
  const bez = (k: number) => { const u = 1 - k; return {x: u * u * u * A.x + 3 * u * u * k * (A.x + h) + 3 * u * k * k * (B.x - h) + k * k * k * B.x, y: u * u * u * A.y + 3 * u * u * k * A.y + 3 * u * k * k * B.y + k * k * k * B.y}; };
  const q = loop(t - 1, 2.2), p = bez(Math.min(1, q / 0.85));
  return (
    <Stage>
      <rect x={90} y={170} width={820} height={440} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <path d={d} fill="none" stroke={K.mag} strokeWidth={7} />
      <line x1={A.x} y1={A.y} x2={A.x + h} y2={A.y} stroke={K.gold} strokeWidth={4} /><circle cx={A.x + h} cy={A.y} r={12} fill={K.gold} stroke={INK} strokeWidth={3} />
      <line x1={B.x} y1={B.y} x2={B.x - h} y2={B.y} stroke={K.gold} strokeWidth={4} /><circle cx={B.x - h} cy={B.y} r={12} fill={K.gold} stroke={INK} strokeWidth={3} />
      <Dia x={A.x} y={A.y} s={16} kind="ease" /><Dia x={B.x} y={B.y} s={16} kind="ease" />
      <Cursor x={B.x - h + 6} y={B.y + 6} press={t > 1.4 && t < 2.6} />
      <circle cx={p.x} cy={p.y} r={12} fill={K.cyan} stroke={INK} strokeWidth={3} />
      <Ball x={mix(140, 860, (A.y - p.y) / (A.y - B.y))} y={90} r={30} c={K.cyan} />
      <En x={120} y={210} s={26} anchor="start" t={t} a={0.2} c="#6B5A8A">Value</En>
      <Ar x={500} y={680} s={36} t={t} a={2.6} c={K.violet}>اسحب الـ Handles.. الحركة تبقى أشيك</Ar>
    </Stage>
  );
};

// 24 motion blur: the same fast swing, sharp vs smeared
const S24: React.FC<{t: number; v: number}> = ({t}) => {
  const on = t > 2.8;
  const x = 500 + 340 * Math.sin(t * 4.2);
  const vx = 340 * 4.2 * Math.cos(t * 4.2);
  return (
    <Stage>
      <defs><filter id="mb24" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation={`${on ? Math.min(40, Math.abs(vx) / 60) : 0} 0`} /></filter></defs>
      <rect x={60} y={80} width={880} height={360} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <g filter="url(#mb24)"><rect x={x - 60} y={200} width={120} height={120} rx={20} fill={K.mag} stroke={INK} strokeWidth={4} /></g>
      <g transform="translate(330 540)">
        <rect x={0} y={-36} width={130} height={72} rx={36} fill={on ? K.green : '#CFC6E0'} stroke={INK} strokeWidth={4} />
        <circle cx={on ? 94 : 36} cy={0} r={28} fill="#fff" stroke={INK} strokeWidth={4} />
      </g>
      <En x={700} y={555} s={40} t={t} a={0.3}>{`Motion Blur ${on ? 'ON' : 'OFF'}`}</En>
      <Ar x={500} y={665} s={36} t={t} a={3.0} c={K.violet}>زي الكاميرا بالظبط: الحركة السريعة بتسيّح</Ar>
    </Stage>
  );
};

// 25 Arabic text: letters fall apart (wrong) -> connected (right), then Fill / Stroke
const S25: React.FC<{t: number; v: number}> = ({t}) => {
  const ok = pr(t, 2.2, 0.5);
  const letters = ['ن', 'ش', 'و', 'م'];
  return (
    <Stage>
      <rect x={60} y={40} width={880} height={300} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <g opacity={1 - ok}>{letters.map((l, i) => <text key={i} x={260 + i * 160} y={230} textAnchor="middle" fontFamily="Cairo" fontWeight={900} fontSize={140} fill={K.red}
        transform={`rotate(${(i % 2 ? 8 : -6)} ${260 + i * 160} 190)`}>{l}</text>)}</g>
      <text x={500} y={250} textAnchor="middle" fontFamily="Safaa" fontSize={190} fill={K.mag} stroke={INK} strokeWidth={t > 4 ? 6 : 0} paintOrder="stroke" opacity={ok} direction="rtl">موشن</text>
      <Check x={120} y={110} t={t} a={0.6} ok={false} /><Check x={120} y={110} t={t} a={2.5} ok />
      {[['Fill', K.mag, 3.3], ['Stroke', INK, 4.0]].map(([n, c, a], i) => (
        <g key={i} opacity={pr(t, a as number, 0.3)}><rect x={230 + i * 300} y={420} width={240} height={90} rx={18} fill="#fff" stroke={INK} strokeWidth={4} />
          <rect x={250 + i * 300} y={440} width={50} height={50} rx={8} fill={i ? 'none' : (c as string)} stroke={c as string} strokeWidth={i ? 8 : 0} />
          <text x={400 + i * 300} y={478} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={INK}>{n as string}</text></g>))}
      <Ar x={500} y={640} s={38} t={t} a={2.6} c={K.violet}>الحروف لازم تتوصل صح</Ar>
    </Stage>
  );
};

// 26 Effects & Presets: drag a preset onto the text -> it animates by itself
const S26: React.FC<{t: number; v: number}> = ({t}) => {
  const drag = pr(t, 1.2, 1.0), go = t > 2.4;
  const cx = mix(170, 560, drag), cy = mix(230, 260, drag);
  const word = 'MOTION';
  return (
    <Stage>
      <Card x={40} y={40} w={300} h={500} t={t} a={0} fill="#fff">
        <rect x={0} y={0} width={300} height={56} rx={18} fill={K.aeBg} /><text x={150} y={38} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={22} fill={K.ae}>Effects &amp; Presets</text>
        {['Typewriter', 'Bounce In', 'Fade Up', 'Blur In', 'Wave'].map((n, i) => <g key={n}><rect x={16} y={80 + i * 80} width={268} height={60} rx={10} fill={i === 1 ? '#FFE9F9' : '#F4EFFF'} stroke={INK} strokeWidth={i === 1 ? 4 : 2} />
          <text x={34} y={120 + i * 80} fontFamily="Montserrat" fontWeight={700} fontSize={24} fill={INK}>{n}</text></g>)}
      </Card>
      <rect x={400} y={120} width={540} height={300} rx={16} fill="#1B1F4A" stroke={INK} strokeWidth={4} />
      {word.split('').map((c, i) => { const q = go ? pop(t, 2.5 + i * 0.12) : 1; const by = go ? (1 - Math.min(1.2, q)) * -160 : 0; return (
        <text key={i} x={470 + i * 70} y={300 + by} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={84} fill={COL[i % 3]} opacity={go ? (q > 0 ? 1 : 0) : 1}>{c}</text>); })}
      {drag > 0 && drag < 1 ? <g transform={`translate(${cx - 120} ${cy - 30})`}><rect width={240} height={56} rx={10} fill="#FFE9F9" stroke={INK} strokeWidth={3} opacity={0.9} /><text x={20} y={38} fontFamily="Montserrat" fontWeight={700} fontSize={24} fill={INK}>Bounce In</text></g> : null}
      <Cursor x={cx} y={cy} press={drag > 0 && drag < 1} />
      <Ar x={670} y={530} s={36} t={t} a={2.8} c={K.violet}>اسحب.. وارمي.. خلصت</Ar>
    </Stage>
  );
};

// 27 text on a path: the path draws, then the words run along it
const S27: React.FC<{t: number; v: number}> = ({t}) => {
  const d = 'M 80 420 C 250 120 420 120 500 330 S 760 560 920 240';
  const off = 100 * loop(t * 0.18, 1);
  return (
    <Stage>
      <defs><path id="p27" d={d} /></defs>
      <SkP t={t} a={0.1} dur={1.2} d={d} stroke={K.violet} sw={4} strokeDasharray="10 10" />
      {[[80, 420], [500, 330], [920, 240]].map(([x, y], i) => <rect key={i} x={x - 9} y={y - 9} width={18} height={18} fill={K.gold} stroke={INK} strokeWidth={3} opacity={pr(t, 0.4 + i * 0.3, 0.2)} />)}
      <text fontFamily="Montserrat" fontWeight={900} fontSize={56} fill={K.mag} opacity={pr(t, 1.5, 0.4)}>
        <textPath href="#p27" startOffset={`${8 + off * 0.4}%`}>TEXT ON A PATH</textPath>
      </text>
      <Ar x={500} y={640} s={38} t={t} a={2.4} c={K.violet}>ارسم Path.. والكلام يمشي عليه</Ar>
    </Stage>
  );
};

// 28 source text: the same layer switches words on hold keyframes
const S28: React.FC<{t: number; v: number}> = ({t}) => {
  const words = ['واحد', 'اتنين', 'تلاتة', 'يلا!'];
  const i = Math.min(3, Math.floor(Math.max(0, t - 0.6) / 1.2));
  const q = pop(t, 0.6 + i * 1.2);
  return (
    <Stage>
      <rect x={120} y={50} width={760} height={300} rx={16} fill="#1B1F4A" stroke={INK} strokeWidth={4} />
      <text x={500} y={250} textAnchor="middle" fontFamily="Safaa" fontSize={150} fill={COL[i]} direction="rtl" transform={`translate(500 200) scale(${Math.max(0.2, Math.min(1.15, q))}) translate(-500 -200)`}>{words[i]}</text>
      <LayerBar x={120} y={420} w={760} h={56} c="#E9E2F7" name="Source Text" t={t} a={0.1} />
      {words.map((_, j) => <Dia key={j} x={330 + j * 150} y={448} s={18} kind="hold" c={j <= i ? K.gold : '#fff'} on={pop(t, 0.6 + j * 1.2)} />)}
      <line x1={330 + Math.min(3, (t - 0.6) / 1.2) * 150} y1={400} x2={330 + Math.min(3, (t - 0.6) / 1.2) * 150} y2={500} stroke={K.red} strokeWidth={4} opacity={t > 0.6 ? 1 : 0} />
      <Ar x={500} y={600} s={38} t={t} a={1.2} c={K.violet}>طبقة واحدة.. والكلام يتغير</Ar>
    </Stage>
  );
};

// 29 typewriter: the name types itself; the Range Selector bar slides start -> end
const S29: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 0.6, 2.6);
  const txt = 'Aly Shorosh';
  const n = Math.floor(k * txt.length);
  return (
    <Stage>
      <rect x={80} y={60} width={840} height={260} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <text x={130} y={230} fontFamily="Montserrat" fontWeight={900} fontSize={96} fill={K.violet}>{txt.slice(0, n)}<tspan fill={K.mag} opacity={Math.floor(t * 3) % 2}>|</tspan></text>
      <En x={130} y={400} s={30} anchor="start" t={t} a={0.2}>Range Selector</En>
      <rect x={130} y={430} width={740} height={40} rx={10} fill="#F4EFFF" stroke={INK} strokeWidth={3} />
      <rect x={130} y={430} width={740 * k} height={40} rx={10} fill={K.gold} />
      <Dia x={130} y={520} s={16} on={pop(t, 0.6)} /><Dia x={870} y={520} s={16} on={pop(t, 3.2)} />
      <En x={130} y={570} s={26} t={t} a={0.6}>Start 0%</En><En x={870} y={570} s={26} t={t} a={3.2}>End 100%</En>
      <Ar x={500} y={660} s={38} t={t} a={3.4} c={K.violet}>حرف ورا حرف.. زي الآلة الكاتبة</Ar>
    </Stage>
  );
};

// 30 text animator: every letter pops with a rotation offset (per-character)
const S30: React.FC<{t: number; v: number}> = ({t}) => {
  const word = 'ANIMATE';
  return (
    <Stage>
      <rect x={60} y={60} width={880} height={320} rx={16} fill="#1B1F4A" stroke={INK} strokeWidth={4} />
      {word.split('').map((c, i) => { const q = pop(t, 0.5 + i * 0.18); const x = 150 + i * 118; return (
        <text key={i} x={x} y={270} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={120} fill={COL[i % 4]}
          transform={`translate(${x} 230) rotate(${(1 - Math.min(1, q)) * 160}) scale(${Math.max(0, q)}) translate(${-x} -230)`}>{c}</text>); })}
      <Card x={200} y={430} w={600} h={170} t={t} a={2.2} fill="#fff">
        <text x={24} y={50} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={INK}>Animate ▸ Rotation, Scale</text>
        <Slider x={40} y={110} w={520} k={pr(t, 2.6, 1.2)} label="" c={K.mag} />
      </Card>
      <Ar x={500} y={680} s={36} t={t} a={3.0} c={K.violet}>كل حرف بيتحرك لوحده</Ar>
    </Stage>
  );
};

// 31 wave: letters bob in a wave; the Offset slider moves the wave
const S31: React.FC<{t: number; v: number}> = ({t}) => {
  const word = 'WAVE WAVE';
  return (
    <Stage>
      <rect x={60} y={60} width={880} height={360} rx={16} fill="#1B1F4A" stroke={INK} strokeWidth={4} />
      {word.split('').map((c, i) => { const y = 270 - 60 * Math.sin(t * 3 - i * 0.6) * pr(t, 0.5, 0.8); return (
        <text key={i} x={130 + i * 95} y={y} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={96} fill={COL[i % 3]}>{c}</text>); })}
      <SkP t={t} a={0.6} d={Array.from({length: 61}, (_, i) => `${i ? 'L' : 'M'} ${100 + i * 13.5} ${560 - 40 * Math.sin(t * 3 - i * 0.18 * 3.3)}`).join(' ')} stroke={K.mag} sw={5} />
      <Slider x={200} y={660} w={600} k={0.5 + 0.5 * Math.sin(t * 0.9)} label="Offset" c={K.gold} />
    </Stage>
  );
};

// 32 parenting + null: a null moves and every child follows (pick-whip lines)
const S32: React.FC<{t: number; v: number}> = ({t}) => {
  const nx = 500 + 220 * Math.sin(t * 1.1) * pr(t, 2.2, 0.4), ny = 200 + 50 * Math.cos(t * 1.3) * pr(t, 2.2, 0.4);
  const kids = [[-220, 230, K.mag], [0, 260, K.gold], [220, 230, K.cyan]] as const;
  return (
    <Stage>
      <g transform={`translate(${nx} ${ny})`} opacity={pr(t, 0, 0.3)}>
        <rect x={-50} y={-50} width={100} height={100} fill="none" stroke={K.red} strokeWidth={4} />
        <line x1={-50} y1={-50} x2={50} y2={50} stroke={K.red} strokeWidth={3} /><line x1={50} y1={-50} x2={-50} y2={50} stroke={K.red} strokeWidth={3} />
        <text x={0} y={-66} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={26} fill={K.red}>Null</text>
      </g>
      {kids.map(([dx, dy, c], i) => { const x = nx + dx, y = ny + dy; return (
        <g key={i}>
          <path d={`M ${nx} ${ny + 50} Q ${nx + dx * 0.4} ${ny + dy * 0.2} ${x} ${y - 50}`} fill="none" stroke={K.violet} strokeWidth={3} strokeDasharray="6 8" opacity={pr(t, 0.6 + i * 0.3, 0.4)} />
          <g opacity={pr(t, 0.3 + i * 0.2, 0.3)} transform={`rotate(${t * 40 * (i - 1)} ${x} ${y})`}><rect x={x - 50} y={y - 50} width={100} height={100} rx={18} fill={c} stroke={INK} strokeWidth={4} /></g>
          {/* pick-whip spiral */}
          <path d={`M ${x + 70} ${y - 60} m -8 0 a 8 8 0 1 0 16 0 a 12 12 0 1 0 -24 0`} fill="none" stroke={INK} strokeWidth={3} opacity={pr(t, 0.8 + i * 0.3, 0.3)} />
        </g>); })}
      <Ar x={500} y={680} s={36} t={t} a={2.6} c={K.violet}>حرّك الأب.. والولاد يمشوا معاه</Ar>
    </Stage>
  );
};

// 33 pen tool: points clicked, a handle dragged -> the straight line becomes a curve
const S33: React.FC<{t: number; v: number}> = ({t}) => {
  const P = [[120, 450], [400, 180], [680, 460], [900, 220]];
  const n = Math.min(4, Math.floor(t / 0.5) + 1);
  const h = 170 * pr(t, 2.4, 1.0);
  const d = `M ${P[0][0]} ${P[0][1]} C ${P[0][0] + h * 0.6} ${P[0][1] - h} ${P[1][0] - h} ${P[1][1]} ${P[1][0]} ${P[1][1]} S ${P[2][0] - h} ${P[2][1]} ${P[2][0]} ${P[2][1]} S ${P[3][0] - h * 0.5} ${P[3][1]} ${P[3][0]} ${P[3][1]}`;
  const straight = 'M ' + P.slice(0, n).map((p) => p.join(' ')).join(' L ');
  return (
    <Stage>
      <path d={t > 2.4 ? d : straight} fill="none" stroke={K.mag} strokeWidth={7} strokeLinejoin="round" />
      {P.slice(0, n).map(([x, y], i) => <rect key={i} x={x - 10} y={y - 10} width={20} height={20} fill="#fff" stroke={INK} strokeWidth={4} />)}
      {t > 2.4 ? <g><line x1={P[1][0] - h} y1={P[1][1]} x2={P[1][0] + h} y2={P[1][1]} stroke={K.gold} strokeWidth={4} />
        <circle cx={P[1][0] - h} cy={P[1][1]} r={11} fill={K.gold} stroke={INK} strokeWidth={3} /><circle cx={P[1][0] + h} cy={P[1][1]} r={11} fill={K.gold} stroke={INK} strokeWidth={3} />
        <Cursor x={P[1][0] + h + 4} y={P[1][1] + 4} press /></g>
        : <g transform={`translate(${P[n - 1][0] + 10} ${P[n - 1][1] - 60})`}><path d="M 0 60 L 14 10 L 26 0 L 38 10 L 24 60 Z" fill={INK} /><circle cx={19} cy={30} r={5} fill="#fff" /></g>}
      <Ar x={500} y={640} s={38} t={t} a={2.8} c={K.violet}>{t > 2.4 ? 'اسحب وانت بتضغط = منحنى' : 'كليك كليك = خطوط مستقيمة'}</Ar>
    </Stage>
  );
};

// 34 morph: square -> circle -> star, one path, keyframed
const S34: React.FC<{t: number; v: number}> = ({t}) => {
  const N = 40;
  const shape = (s: number, i: number) => {
    const a = (i / N) * Math.PI * 2 - Math.PI / 2;
    if (s === 0) { const c = Math.cos(a), sn = Math.sin(a), m = Math.max(Math.abs(c), Math.abs(sn)); return [c / m * 150, sn / m * 150]; }
    if (s === 1) return [Math.cos(a) * 170, Math.sin(a) * 170];
    const r = i % 8 < 4 ? 190 - (i % 4) * 25 : 90 + (i % 4) * 25; return [Math.cos(a) * r, Math.sin(a) * r];
  };
  const ph = clamp((t - 0.6) / 1.6, 0, 2);
  const s0 = Math.min(1, Math.floor(ph)), k = ph >= 2 ? 1 : ph - s0;
  const e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  const pts = Array.from({length: N}, (_, i) => { const A = shape(s0, i), B = shape(Math.min(2, s0 + 1), i); return [500 + mix(A[0], B[0], e), 300 + mix(A[1], B[1], e)]; });
  const fill = [K.cyan, K.mag, K.gold][Math.round(ph)];
  return (
    <Stage>
      <path d={'M ' + pts.map((p) => p.join(' ')).join(' L ') + ' Z'} fill={fill} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <LayerBar x={120} y={560} w={760} h={50} c="#E9E2F7" name="Path" t={t} a={0} />
      {[0, 1, 2].map((i) => <Dia key={i} x={380 + i * 220} y={585} s={18} kind="ease" on={pop(t, 0.3 + i * 0.4)} />)}
      <Ar x={500} y={680} s={36} t={t} a={1.0} c={K.violet}>نفس الشكل.. بيتحول لشكل تاني</Ar>
    </Stage>
  );
};

// 35 fill / stroke / gradient: stroke above vs below the fill, then a gradient sweeping
const S35: React.FC<{t: number; v: number}> = ({t}) => {
  const g = 50 + 50 * Math.sin(t * 1.6);
  return (
    <Stage>
      <defs><linearGradient id="g35" x1="0" x2="1"><stop offset="0%" stopColor={K.mag} /><stop offset={`${g}%`} stopColor={K.gold} /><stop offset="100%" stopColor={K.cyan} /></linearGradient></defs>
      {[0, 1].map((i) => <g key={i} opacity={pr(t, 0.2 + i * 0.6, 0.4)}>
        <circle cx={230 + i * 270} cy={240} r={110} fill={K.violet} stroke={K.gold} strokeWidth={36} paintOrder={i ? 'fill' : 'stroke'} />
        <En x={230 + i * 270} y={430} s={26} t={t} a={0.5 + i * 0.6}>{i ? 'Stroke over Fill' : 'Fill over Stroke'}</En></g>)}
      <g opacity={pr(t, 2.0, 0.4)}><rect x={640} y={120} width={300} height={240} rx={24} fill="url(#g35)" stroke={INK} strokeWidth={5} />
        <En x={790} y={430} s={30} t={t} a={2.2}>Gradient</En></g>
      <Ar x={500} y={560} s={38} t={t} a={2.8} c={K.violet}>الترتيب بيفرق.. والجريدينت بيتحرك</Ar>
    </Stage>
  );
};

// 36 repeater: one petal -> copies around the centre -> a pattern
const S36: React.FC<{t: number; v: number}> = ({t}) => {
  const n = Math.max(1, Math.round(1 + 11 * pr(t, 0.8, 2.4)));
  return (
    <Stage>
      <g transform={`translate(500 300) rotate(${t * 18})`}>
        {Array.from({length: n}, (_, i) => <g key={i} transform={`rotate(${i * 360 / 12})`} opacity={i ? 1 : 1}>
          <path d="M 0 -30 C 40 -80 40 -160 0 -210 C -40 -160 -40 -80 0 -30 Z" fill={COL[i % 3]} stroke={INK} strokeWidth={4} /></g>)}
        <circle r={36} fill="#fff" stroke={INK} strokeWidth={4} />
      </g>
      <En x={500} y={590} s={56} c={K.mag} t={t} a={0.6}>{`Copies: ${n}`}</En>
      <Ar x={500} y={665} s={36} t={t} a={1.2} c={K.violet}>شكل واحد.. والـ Repeater يكمّل النقشة</Ar>
    </Stage>
  );
};

// 37 design breakdown: a finished frame explodes into its parts (EQUIPT-style exploded view) and comes back
const S37: React.FC<{t: number; v: number}> = ({t}) => {
  const e = Math.sin(clamp((t - 0.8) / 4) * Math.PI);
  const parts = [{n: 'BG', dx: 0, dy: 0, el: <rect x={-200} y={-150} width={400} height={300} rx={20} fill="#1B1F4A" />},
    {n: 'Shapes', dx: -260, dy: -90, el: <><circle cx={-70} cy={-40} r={70} fill={K.mag} /><rect x={30} y={-90} width={120} height={120} rx={20} fill={K.cyan} /></>},
    {n: 'Light', dx: 260, dy: -90, el: <circle cx={0} cy={0} r={150} fill={K.gold} opacity={0.25} />},
    {n: 'Text', dx: -240, dy: 140, el: <text x={0} y={110} textAnchor="middle" fontFamily="Safaa" fontSize={64} fill="#fff">موشن</text>},
    {n: 'Icon', dx: 250, dy: 140, el: <path d="M 110 60 l 30 60 l -60 0 Z" fill={K.green} />}];
  return (
    <Stage>
      {parts.map((p, i) => <g key={i} transform={`translate(${500 + p.dx * e} ${300 + p.dy * e}) scale(${1 - 0.25 * e})`} opacity={pr(t, 0.1 + i * 0.1, 0.3)}>
        {e > 0.2 ? <rect x={-205} y={-155} width={410} height={310} rx={22} fill="none" stroke={INK} strokeOpacity={0.4} strokeDasharray="8 8" strokeWidth={3} /> : null}
        {p.el}
        {e > 0.5 ? <text x={0} y={-170} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={INK}>{p.n}</text> : null}
      </g>)}
      <Ar x={500} y={680} s={36} t={t} a={1.2} c={K.violet}>الشغل الحلو = طبقات بسيطة فوق بعض</Ar>
    </Stage>
  );
};

// 38 track matte: big letters become a window to a moving picture
const S38: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 1.6, 0.8);
  return (
    <Stage>
      <defs>
        <clipPath id="tm38"><text x={500} y={360} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={250}>MATTE</text></clipPath>
        <linearGradient id="sky38" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#FF6FD8" /><stop offset="100%" stopColor="#FFB86B" /></linearGradient>
      </defs>
      <rect x={40} y={80} width={920} height={400} rx={16} fill="#1B1F4A" />
      {/* the picture (moves) */}
      <g clipPath={k > 0.5 ? 'url(#tm38)' : undefined} opacity={k > 0.5 ? 1 : 0.35}>
        <rect x={40} y={80} width={920} height={400} fill="url(#sky38)" />
        <circle cx={300 + 200 * Math.sin(t)} cy={220} r={80} fill="#FFF3A8" />
        <path d={`M 40 480 L ${200 + 40 * Math.sin(t)} 260 L 380 480 Z M 300 480 L 560 220 L 820 480 Z M 700 480 L 880 300 L 980 480 Z`} fill="#5B2A86" />
      </g>
      {k < 0.5 ? <text x={500} y={360} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={250} fill="#fff" opacity={pr(t, 0.4, 0.4)}>MATTE</text> : null}
      <LayerBar x={120} y={540} w={360} h={48} c="#fff" name="Text  (Matte)" t={t} a={0.4} />
      <LayerBar x={520} y={540} w={360} h={48} c={K.gold} name="Picture" t={t} a={0.6} />
      <Ar x={500} y={680} s={36} t={t} a={2.0} c={K.violet}>الكلام بقى شباك بتشوف منه الصورة</Ar>
    </Stage>
  );
};

export const scenes2: Record<string, Scene> = {
  '20': {name: 'Mood Board', C: S20}, '21': {name: 'Keyframe Types', C: S21}, '22': {name: 'Speed Graph', C: S22}, '23': {name: 'Value Graph', C: S23},
  '24': {name: 'Motion Blur', C: S24}, '25': {name: 'Arabic Text', C: S25}, '26': {name: 'Effects & Presets', C: S26}, '27': {name: 'Text on Path', C: S27},
  '28': {name: 'Source Text', C: S28}, '29': {name: 'Typewriter', C: S29}, '30': {name: 'Text Animator', C: S30}, '31': {name: 'Wave', C: S31},
  '32': {name: 'Parenting', C: S32}, '33': {name: 'Pen Tool', C: S33}, '34': {name: 'Morph', C: S34}, '35': {name: 'Fill & Stroke', C: S35},
  '36': {name: 'Repeater', C: S36}, '37': {name: 'Breakdown', C: S37}, '38': {name: 'Track Matte', C: S38},
};
