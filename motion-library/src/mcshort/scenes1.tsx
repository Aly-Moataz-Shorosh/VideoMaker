import React from 'react';
import {K, clamp} from './kit';
import {Ar, Arrow, Ball, Big, Card, Check, COL, Cursor, Dia, En, INK, LayerBar, loop, mix, pop, pr, Scene, SkC, SkP, SkR, Slider, Stage} from './sk';

// shorts 01-19 (episodes 1-8). Each insert = one idea drawn (sketch then colour), 7 s; phase 9 (hook) starts 3.4 s in = result.

// 01 history: cave wall -> spinning disc -> film strip -> screen with Ae; a ball keeps bouncing through all of them
const S01: React.FC<{t: number; v: number}> = ({t}) => {
  const xs = [125, 375, 625, 875];
  const bx = mix(60, 940, loop(t, 6)), by = 470 - Math.abs(Math.sin(t * 3.2)) * 120;
  return (
    <Stage>
      <SkP t={t} a={0} dur={1.4} d="M 40 520 L 960 520" sw={4} />
      {/* cave */}
      <SkP t={t} a={0.1} d="M 40 380 Q 60 230 125 220 Q 200 215 210 380 Z" fill="#C98B5A" />
      <SkP t={t} a={0.6} d="M 85 330 Q 110 300 150 310 Q 175 300 180 330 L 170 345 L 160 333 L 110 340 L 100 350 Z" stroke="#7A2E12" sw={4} fill="#7A2E12" />
      {/* phenakistiscope disc */}
      <g transform={`rotate(${t * 140} ${xs[1]} 300)`}>
        <SkC t={t} a={0.9} cx={xs[1]} cy={300} r={80} fill={K.gold} />
        {Array.from({length: 8}, (_, i) => <circle key={i} cx={xs[1] + 55 * Math.cos(i * Math.PI / 4)} cy={300 + 55 * Math.sin(i * Math.PI / 4)} r={10 + 4 * Math.sin(i)} fill={INK} opacity={pr(t, 1.5, 0.3)} />)}
      </g>
      {/* film strip */}
      <g opacity={pr(t, 1.7, 0.3)}>
        <rect x={xs[2] - 85} y={230} width={170} height={150} rx={6} fill={INK} />
        {[0, 1].map((i) => <rect key={i} x={xs[2] - 70 + i * 75} y={255} width={65} height={100} fill="#FFE9B0" />)}
        {Array.from({length: 7}, (_, i) => <rect key={i} x={xs[2] - 80 + i * 24} y={236} width={12} height={10} fill="#fff" />)}
        {Array.from({length: 7}, (_, i) => <rect key={'b' + i} x={xs[2] - 80 + i * 24} y={364} width={12} height={10} fill="#fff" />)}
        <circle cx={xs[2] - 37} cy={305 - 20 * Math.abs(Math.sin(t * 5))} r={14} fill={K.mag} /><circle cx={xs[2] + 38} cy={305} r={14} fill={K.mag} />
      </g>
      {/* screen */}
      <SkR t={t} a={2.4} x={xs[3] - 95} y={225} width={190} height={130} rx={12} fill="#1B1F4A" />
      <SkP t={t} a={2.7} d={`M ${xs[3] - 25} 355 L ${xs[3] - 35} 395 L ${xs[3] + 35} 395 L ${xs[3] + 25} 355`} fill={INK} />
      <g opacity={pr(t, 3.0, 0.3)}><rect x={xs[3] - 35} y={258} width={70} height={64} rx={14} fill={K.aeBg} stroke={K.ae} strokeWidth={4} />
        <text x={xs[3]} y={302} textAnchor="middle" fontFamily="Montserrat" fontWeight={700} fontSize={32} fill={K.ae}>Ae</text></g>
      {['الكهف', '1832', '1895', 'اليوم'].map((s, i) => <Ar key={i} x={xs[i]} y={470} s={36} t={t} a={0.4 + i * 0.8}>{s}</Ar>)}
      {[0, 1, 2].map((i) => <Arrow key={i} x1={xs[i] + 70} y1={150} x2={xs[i + 1] - 70} y2={150} t={t} a={0.8 + i * 0.8} bend={-0.15} c={K.violet} />)}
      <Ball x={bx} y={by + 120} r={22} c={K.cyan} o={pr(t, 3.2, 0.3)} />
      <Big x={500} y={640} s={54} t={t} a={3.6}>نفس الفكرة: صور ورا بعض</Big>
    </Stage>
  );
};

// 02 animation types: six tiles each with its own mini loop
const S02: React.FC<{t: number; v: number}> = ({t}) => {
  const tiles = [['2D', 'رسم يدوي'], ['Motion', 'موشن جرافيك'], ['3D', 'تلاتي الأبعاد'], ['Stop Motion', 'ستوب موشن'], ['Typo', 'كتابة متحركة'], ['VFX', 'مؤثرات']];
  return (
    <Stage>
      {tiles.map(([en, ar], i) => {
        const x = 40 + (i % 3) * 315, y = 30 + Math.floor(i / 3) * 330, a = 0.2 + i * 0.35, c = COL[i % COL.length];
        const cx = x + 147, cy = y + 130, k = loop(t, 2);
        return (
          <Card key={i} x={x} y={y} w={295} h={300} t={t} a={a} fill="#fff">
            <rect x={14} y={14} width={267} height={200} rx={12} fill={c} opacity={0.18} />
            {i === 0 ? <g transform={`translate(147 ${130 - 40 * Math.abs(Math.sin(t * 4))})`}><circle r={34} fill={c} stroke={INK} strokeWidth={4} /><circle cx={-10} cy={-6} r={5} fill={INK} /><circle cx={10} cy={-6} r={5} fill={INK} /></g> : null}
            {i === 1 ? <g>{[0, 1, 2].map((j) => <rect key={j} x={60 + j * 60} y={110 - 50 * Math.abs(Math.sin(t * 3 + j))} width={44} height={44} rx={8} fill={COL[j]} stroke={INK} strokeWidth={3} transform={`rotate(${t * 90 + j * 30} ${82 + j * 60} ${132})`} />)}</g> : null}
            {i === 2 ? <g transform="translate(147 120)">{(() => { const a2 = t * 1.4, c1 = Math.cos(a2) * 50, s1 = Math.sin(a2) * 20; return <>
              <path d={`M ${-c1} ${-30 + s1} L ${-s1 * 2.5} ${-55} L ${c1} ${-30 - s1} L ${s1 * 2.5} ${-5} Z`} fill={K.cyan} stroke={INK} strokeWidth={3} />
              <path d={`M ${-c1} ${-30 + s1} L ${s1 * 2.5} ${-5} L ${s1 * 2.5} ${60} L ${-c1} ${35 + s1} Z`} fill={K.violet} stroke={INK} strokeWidth={3} />
              <path d={`M ${c1} ${-30 - s1} L ${s1 * 2.5} ${-5} L ${s1 * 2.5} ${60} L ${c1} ${35 - s1} Z`} fill={K.mag} stroke={INK} strokeWidth={3} /></>; })()}</g> : null}
            {i === 3 ? <g transform={`translate(${70 + Math.floor(k * 6) * 26} 140)`}><ellipse rx={30} ry={24} fill="#FF7A45" stroke={INK} strokeWidth={3} /><circle cx={12} cy={-6} r={4} fill={INK} /></g> : null}
            {i === 4 ? <text x={147} y={150} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={70} fill={INK} letterSpacing={-4 + 14 * Math.abs(Math.sin(t * 2))}>TYPE</text> : null}
            {i === 5 ? <g>{Array.from({length: 9}, (_, j) => { const q = loop(t + j * 0.13, 1.2); return <circle key={j} cx={147 + Math.cos(j) * 90 * q} cy={120 + Math.sin(j * 2.1) * 70 * q} r={10 * (1 - q)} fill={K.gold} />; })}<circle cx={147} cy={120} r={16} fill="#fff" stroke={INK} strokeWidth={3} /></g> : null}
            <text x={147} y={252} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={INK}>{en}</text>
            <text x={147} y={288} textAnchor="middle" fontFamily="Cairo" fontWeight={800} fontSize={24} fill="#6B5A8A" direction="rtl">{ar}</text>
          </Card>);
      })}
    </Stage>
  );
};

// 03 what motion graphics means: a static poster -> the same poster moving (graphic + motion = motion graphics)
const S03: React.FC<{t: number; v: number}> = ({t}) => {
  const m = pr(t, 2.6, 0.4);
  const poster = (x: number, move: number) => (
    <g>
      <rect x={x} y={70} width={340} height={440} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <circle cx={x + 170 + move * 80 * Math.sin(t * 2.2)} cy={200 - move * 30 * Math.abs(Math.sin(t * 4))} r={60} fill={K.gold} stroke={INK} strokeWidth={4} />
      <rect x={x + 40} y={300} width={260 * (move ? 0.6 + 0.4 * Math.abs(Math.sin(t * 2)) : 1)} height={30} rx={8} fill={K.mag} />
      <rect x={x + 40} y={350} width={180} height={22} rx={8} fill={K.cyan} transform={move ? `translate(${30 * Math.sin(t * 3)} 0)` : undefined} />
      <path d={`M ${x + 40} 440 Q ${x + 170} ${440 - (move ? 50 * Math.sin(t * 3) : 0)} ${x + 300} 440`} stroke={INK} strokeWidth={6} fill="none" />
    </g>);
  return (
    <Stage>
      <g opacity={pr(t, 0, 0.5)}>{poster(60, 0)}</g>
      <Ar x={230} y={570} s={40} t={t} a={0.6}>جرافيك ثابت</Ar>
      <Big x={500} y={300} s={90} c={K.gold} t={t} a={1.6}>+</Big>
      <g opacity={m}>{poster(600, 1)}</g>
      {[0, 1, 2].map((i) => <path key={i} d={`M ${560 - i * 4} ${180 + i * 60} l -30 0`} stroke={K.mag} strokeWidth={6} strokeLinecap="round" opacity={m * (0.5 + 0.5 * Math.sin(t * 6 + i))} />)}
      <Ar x={770} y={570} s={40} t={t} a={2.9} c={K.mag}>نفس الجرافيك.. بيتحرك</Ar>
      <En x={500} y={660} s={50} t={t} a={3.6} c={K.violet}>Graphic + Motion</En>
    </Stage>
  );
};

// 04 design rules: messy layout snaps to a grid; alignment, contrast, breathing room checkmarks
const S04: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 1.6, 1.0);
  const els = [{x0: 130, y0: 90, x1: 110, y1: 90, w: 380, h: 70, c: INK}, {x0: 170, y0: 230, x1: 110, y1: 200, w: 260, h: 26, c: K.violet},
    {x0: 90, y0: 300, x1: 110, y1: 250, w: 320, h: 26, c: K.violet}, {x0: 250, y0: 420, x1: 110, y1: 330, w: 220, h: 220, c: K.gold}];
  return (
    <Stage>
      <rect x={60} y={50} width={520} height={560} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      {[110, 230, 350, 470].map((x) => <line key={x} x1={x} y1={60} x2={x} y2={600} stroke={K.cyan} strokeWidth={2} strokeDasharray="8 8" opacity={pr(t, 0.8, 0.6) * 0.9} />)}
      {els.map((e, i) => <rect key={i} x={mix(e.x0, e.x1, k)} y={mix(e.y0, e.y1, k)} width={e.w} height={e.h} rx={10} fill={e.c} transform={`rotate(${(1 - k) * (i % 2 ? 6 : -5)} ${e.x0} ${e.y0})`} />)}
      {[['محاذاة', 'Alignment'], ['تباين', 'Contrast'], ['مساحة فاضية', 'White space']].map(([ar, en], i) => (
        <g key={i}>
          <Check x={660} y={160 + i * 160} t={t} a={2.8 + i * 0.5} />
          <Ar x={850} y={160 + i * 160} s={40} t={t} a={2.9 + i * 0.5}>{ar}</Ar>
          <En x={850} y={200 + i * 160} s={24} c="#6B5A8A" t={t} a={3.0 + i * 0.5}>{en}</En>
        </g>))}
    </Stage>
  );
};

// 05 resolution + aspect ratio: a circle drawn with 10 px, then 100 px; frames 16:9 / 9:16 / 1:1
const S05: React.FC<{t: number; v: number}> = ({t, v}) => {
  const n = v ? 0 : t < 2.6 ? 10 : t < 4 ? 24 : 60;
  if (v) {
    const fr = [['16:9', 360, 202], ['9:16', 160, 284], ['1:1', 240, 240]];
    return (
      <Stage>
        {fr.map(([l, w, h], i) => { const x = 60 + i * 330, a = 0.2 + i * 0.6; return (
          <g key={i}>
            <SkR t={t} a={a} x={x + (300 - (w as number)) / 2} y={330 - (h as number) / 2} width={w as number} height={h as number} rx={10} fill={COL[i]} op={0.35} />
            <En x={x + 150} y={340} s={56} t={t} a={a + 0.5}>{l as string}</En>
            <Ar x={x + 150} y={560} s={32} t={t} a={a + 0.7}>{['يوتيوب', 'ريلز وشورتس', 'بوست'][i]}</Ar>
          </g>); })}
        <Ar x={500} y={660} s={40} t={t} a={2.8} c={K.violet}>Aspect Ratio = نسبة العرض للطول</Ar>
      </Stage>);
  }
  const size = 460, x0 = 270, y0 = 40, c = size / n;
  const cells: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const dx = (i + 0.5) / n - 0.5, dy = (j + 0.5) / n - 0.5;
    if (dx * dx + dy * dy < 0.16) cells.push(<rect key={i + '_' + j} x={x0 + i * c} y={y0 + j * c} width={c + 0.5} height={c + 0.5} fill={K.mag} />);
  }
  return (
    <Stage>
      <rect x={x0} y={y0} width={size} height={size} fill="#fff" stroke={INK} strokeWidth={4} />
      {cells}
      {n <= 24 ? Array.from({length: n + 1}, (_, i) => <g key={i}><line x1={x0 + i * c} y1={y0} x2={x0 + i * c} y2={y0 + size} stroke={INK} strokeOpacity={0.25} /><line x1={x0} y1={y0 + i * c} x2={x0 + size} y2={y0 + i * c} stroke={INK} strokeOpacity={0.25} /></g>) : null}
      <En x={500} y={580} s={64} t={t} a={0.3} c={K.violet}>{`${n * 10} × ${n * 10}`}</En>
      <Ar x={500} y={650} s={38} t={t} a={0.6}>بكسلات أكتر = تفاصيل أنعم</Ar>
    </Stage>
  );
};

// 06 frame rate: same ball, 12 fps (jumps) vs 60 fps (smooth); then slow motion = more frames per second
const S06: React.FC<{t: number; v: number}> = ({t, v}) => {
  const lane = (y: number, fps: number, c: string, label: string, a: number) => {
    const q = loop(Math.floor(t * fps) / fps, 2.4);
    const x = 110 + 760 * (q < 0.5 ? q * 2 : 2 - q * 2);
    const ghosts = Array.from({length: Math.min(8, Math.round(fps / 6))}, (_, i) => i);
    return (
      <g opacity={pr(t, a, 0.4)}>
        <line x1={100} y1={y} x2={900} y2={y} stroke={INK} strokeOpacity={0.2} strokeWidth={4} />
        {ghosts.map((i) => <circle key={i} cx={x - (q < 0.5 ? 1 : -1) * i * 14 * (60 / fps) * 0.4} cy={y - 40} r={28} fill={c} opacity={0.08} />)}
        <Ball x={x} y={y - 40} r={30} c={c} />
        <En x={60} y={y - 110} s={34} anchor="start" t={t} a={a}>{label}</En>
      </g>);
  };
  return (
    <Stage>
      {v ? <>
        {lane(250, 60, K.cyan, '60 fps → 24 fps', 0.1)}
        <Ar x={500} y={420} s={44} t={t} a={0.8}>صوّرت 60 وعرضت 24</Ar>
        <Big x={500} y={540} s={80} c={K.mag} t={t} a={1.6}>= سلو موشن 2.5×</Big>
      </> : <>
        {lane(220, 12, K.mag, '12 fps', 0.1)}
        {lane(470, 60, K.cyan, '60 fps', 0.9)}
        <Ar x={500} y={640} s={40} t={t} a={2.2}>عدد الصور في الثانية = نعومة الحركة</Ar>
      </>}
    </Stage>
  );
};

// 07 After Effects interface map: panels light up one by one with their names
const S07: React.FC<{t: number; v: number}> = ({t}) => {
  const P = [['Project', 40, 40, 220, 330, 'الملفات'], ['Composition', 280, 40, 470, 330, 'الشاشة'], ['Effects', 770, 40, 190, 330, 'الإفكتات'], ['Timeline', 40, 390, 920, 260, 'الوقت والطبقات']] as const;
  const hi = Math.floor(clamp((t - 0.6) / 1.1, 0, 3.99));
  return (
    <Stage>
      {P.map(([n, x, y, w, h, ar], i) => (
        <g key={n}>
          <SkR t={t} a={0.1 + i * 0.2} x={x} y={y} width={w} height={h} rx={14} fill={i === hi && t > 0.6 ? COL[i] : '#E9E2F7'} op={i === hi && t > 0.6 ? 0.9 : 1} />
          <En x={x + w / 2} y={y + h / 2 - 6} s={i === 3 ? 44 : 30} t={t} a={0.4 + i * 0.2}>{n}</En>
          <Ar x={x + w / 2} y={y + h / 2 + 40} s={28} c="#4B3D6B" t={t} a={0.5 + i * 0.2}>{ar}</Ar>
        </g>))}
      {[0, 1, 2].map((i) => <rect key={i} x={70} y={480 + i * 50} width={300 + i * 140} height={32} rx={8} fill={COL[i]} opacity={pr(t, 4 + i * 0.2, 0.3) * 0.9} />)}
      <line x1={mix(80, 900, loop(t, 4))} y1={400} x2={mix(80, 900, loop(t, 4))} y2={640} stroke={K.red} strokeWidth={4} opacity={pr(t, 4, 0.3)} />
    </Stage>
  );
};

// 08 first composition: the settings card fills itself, then the comp frame appears
const S08: React.FC<{t: number; v: number}> = ({t}) => {
  const rows = [['Width', '1920 px'], ['Height', '1080 px'], ['Frame Rate', '30 fps'], ['Duration', '0:00:10:00']];
  return (
    <Stage>
      <Card x={60} y={40} w={460} h={560} t={t} a={0} fill="#fff">
        <rect x={0} y={0} width={460} height={64} rx={18} fill={K.aeBg} />
        <text x={230} y={44} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={K.ae}>Composition Settings</text>
        {rows.map(([k, val], i) => { const typed = Math.floor(clamp((t - 0.6 - i * 0.55) / 0.4) * val.length); return (
          <g key={k}>
            <text x={30} y={140 + i * 110} fontFamily="Montserrat" fontWeight={700} fontSize={26} fill="#6B5A8A">{k}</text>
            <rect x={30} y={156 + i * 110} width={400} height={50} rx={10} fill="#F4EFFF" stroke={INK} strokeWidth={3} />
            <text x={46} y={191 + i * 110} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={INK}>{val.slice(0, typed)}</text>
          </g>); })}
      </Card>
      <Arrow x1={540} y1={320} x2={620} y2={320} t={t} a={3.0} c={K.mag} />
      <SkR t={t} a={3.3} x={640} y={215} width={320} height={180} rx={6} fill={K.cyan} op={0.4} />
      <Ball x={800 + 100 * Math.sin(t * 2)} y={305} r={24} c={K.gold} o={pr(t, 3.9, 0.3)} />
      <En x={800} y={450} s={34} t={t} a={3.8}>Comp 1</En>
      <Ar x={790} y={510} s={30} t={t} a={4.0}>المساحة اللي هتشتغل فيها</Ar>
    </Stage>
  );
};

// 09 timeline + layers: four bars, trimming in/out, order on top decides what you see
const S09: React.FC<{t: number; v: number}> = ({t}) => {
  const swap = pr(t, 3.4, 0.6);
  const trim = pr(t, 2.0, 0.8);
  return (
    <Stage>
      <rect x={560} y={40} width={400} height={260} rx={14} fill="#fff" stroke={INK} strokeWidth={4} />
      <circle cx={760} cy={170} r={80} fill={K.mag} opacity={1} />
      <rect x={mix(640, 720, swap)} y={120} width={150} height={100} rx={12} fill={K.gold} stroke={INK} strokeWidth={3} opacity={1} style={{}} />
      {swap > 0.5 ? <circle cx={760} cy={170} r={80} fill={K.mag} stroke={INK} strokeWidth={3} /> : null}
      <En x={760} y={340} s={26} t={t} a={0.4}>{swap > 0.5 ? 'Circle on top' : 'Square on top'}</En>
      {['Square', 'Circle', 'Text', 'BG'].map((n, i) => {
        const yy = 400 + (i === 0 ? mix(0, 1, swap) : i === 1 ? mix(1, 0, swap) : i) * 64;
        const x = 60 + (i === 2 ? 180 * trim : 0), w = 880 - (i === 2 ? 180 * trim + 200 * trim : 0);
        return <LayerBar key={n} x={x} y={yy} w={w} h={50} c={COL[i]} name={`${i + 1}  ${n}`} t={t} a={0.2 + i * 0.2} />;
      })}
      <Cursor x={i2(trim, 70 + 240, 70 + 400)} y={540} press={trim > 0 && trim < 1} />
      <Ar x={250} y={120} s={36} t={t} a={1.0}>اللي فوق.. بيغطي اللي تحت</Ar>
      <Ar x={250} y={200} s={32} c={K.violet} t={t} a={2.2}>وتقصّ الطبقة من أولها وآخرها</Ar>
    </Stage>
  );
};
const i2 = (k: number, a: number, b: number) => a + (b - a) * k;

// 10 anchor point: rotating around the corner swings wide; anchor moved to the centre -> spins in place
const S10: React.FC<{t: number; v: number}> = ({t}) => {
  const fix = t > 3.2;
  const ang = (t * 80) % 360;
  const box = (cx: number, ax: number, ay: number, c: string, label: string, a: number, ok: boolean) => (
    <g opacity={pr(t, a, 0.4)}>
      <g transform={`rotate(${ang} ${ax} ${ay})`}><rect x={cx - 90} y={210} width={180} height={180} rx={16} fill={c} stroke={INK} strokeWidth={4} /></g>
      <circle cx={ax} cy={ay} r={14} fill="#fff" stroke={INK} strokeWidth={4} /><line x1={ax - 24} y1={ay} x2={ax + 24} y2={ay} stroke={INK} strokeWidth={3} /><line x1={ax} y1={ay - 24} x2={ax} y2={ay + 24} stroke={INK} strokeWidth={3} />
      <Check x={cx} y={560} t={t} a={a + 0.6} ok={ok} />
      <Ar x={cx} y={640} s={34} t={t} a={a + 0.6}>{label}</Ar>
    </g>);
  return (
    <Stage>
      {box(260, 170, 210, K.mag, 'النقطة في الركن', 0.1, false)}
      {box(740, 740, 300, K.cyan, 'النقطة في النص', fix ? 3.2 : 99, true)}
      <En x={500} y={80} s={46} c={K.violet} t={t} a={0.5}>Anchor Point</En>
      <Ar x={500} y={130} s={30} t={t} a={0.9}>النقطة اللي الشكل بيلف حواليها</Ar>
    </Stage>
  );
};

// 11 keyframe: point A + point B, the computer draws every frame between (ghosts)
const S11: React.FC<{t: number; v: number}> = ({t, v}) => {
  const A = {x: 150, y: 420}, B = {x: 850, y: v ? 160 : 420};
  const g = pr(t, 2.0, 1.2), run = loop(t - 3.4, 2.2);
  const n = 9;
  return (
    <Stage>
      <SkP t={t} a={0.2} d={`M ${A.x} ${A.y} Q 500 ${v ? 120 : 180} ${B.x} ${B.y}`} stroke={K.violet} sw={4} strokeDasharray="1 1" />
      {Array.from({length: n}, (_, i) => { const k = (i + 1) / (n + 1); const x = (1 - k) * (1 - k) * A.x + 2 * k * (1 - k) * 500 + k * k * B.x, y = (1 - k) * (1 - k) * A.y + 2 * k * (1 - k) * (v ? 120 : 180) + k * k * B.y;
        return <circle key={i} cx={x} cy={y} r={30} fill={K.gold} opacity={g > k ? 0.28 : 0} stroke={INK} strokeOpacity={0.25} strokeWidth={2} />; })}
      <Ball x={A.x} y={A.y} r={36} c={K.mag} o={pr(t, 0, 0.3)} />
      <Ball x={B.x} y={B.y} r={36} c={K.mag} o={pr(t, 0.9, 0.3)} />
      {t > 3.4 ? (() => { const k = run; const x = (1 - k) * (1 - k) * A.x + 2 * k * (1 - k) * 500 + k * k * B.x, y = (1 - k) * (1 - k) * A.y + 2 * k * (1 - k) * (v ? 120 : 180) + k * k * B.y; return <Ball x={x} y={y} r={36} c={K.cyan} />; })() : null}
      <rect x={100} y={560} width={800} height={60} rx={14} fill="#fff" stroke={INK} strokeWidth={3} />
      <Dia x={150} y={590} on={pop(t, 0.3)} /><Dia x={850} y={590} on={pop(t, 1.1)} />
      {Array.from({length: n}, (_, i) => <line key={i} x1={150 + (i + 1) * 70} y1={575} x2={150 + (i + 1) * 70} y2={605} stroke={K.violet} strokeWidth={3} opacity={g > (i + 1) / (n + 1) ? 1 : 0} />)}
      <En x={150} y={540} s={34} t={t} a={0.3}>A</En><En x={850} y={540} s={34} t={t} a={1.1}>B</En>
      <Ar x={500} y={680} s={36} t={t} a={2.4} c={K.violet}>انت تحط نقطتين.. والبرنامج يكمّل الباقي</Ar>
    </Stage>
  );
};

// 12 the Info panel: values update while the ball moves (what nobody tells you)
const S12: React.FC<{t: number; v: number}> = ({t}) => {
  const x = 200 + 300 * (1 + Math.sin(t * 1.3)) / 2, y = 330 - 120 * Math.abs(Math.sin(t * 2));
  const col = [Math.round(224 + 20 * Math.sin(t)), Math.round(64 + 120 * (1 + Math.sin(t * 0.7)) / 2), 251];
  return (
    <Stage>
      <rect x={60} y={60} width={560} height={480} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <Ball x={x} y={y} r={40} c={`rgb(${col.join(',')})`} />
      <Cursor x={x + 20} y={y + 20} />
      <Card x={660} y={80} w={290} h={420} t={t} a={0.4} fill={K.aeBg}>
        <text x={24} y={50} fontFamily="Montserrat" fontWeight={800} fontSize={30} fill={K.ae}>Info</text>
        {[['R', col[0]], ['G', col[1]], ['B', col[2]], ['X', Math.round(x * 3)], ['Y', Math.round(y * 3)]].map(([k, val], i) => (
          <g key={i}><text x={30} y={120 + i * 62} fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={['#FF7A8A', '#5BE38F', '#62B6FF', '#fff', '#fff'][i]}>{k}:</text>
            <text x={250} y={120 + i * 62} textAnchor="end" fontFamily="Montserrat" fontWeight={700} fontSize={34} fill="#fff">{String(val)}</text></g>))}
      </Card>
      <Ar x={500} y={630} s={40} t={t} a={1.0} c={K.violet}>اللون ومكان الماوس بالأرقام</Ar>
    </Stage>
  );
};

// 13 motion path + auto-orient: a paper plane on a curve, nose fixed (off) vs nose follows (on)
const S13: React.FC<{t: number; v: number}> = ({t}) => {
  const path = (k: number, y0: number) => ({x: 90 + 820 * k, y: y0 - 90 * Math.sin(k * Math.PI * 2)});
  const plane = (y0: number, orient: boolean, a: number) => {
    const k = loop(t - a, 3.2), p = path(k, y0), p2 = path(Math.min(1, k + 0.01), y0);
    const ang = orient ? Math.atan2(p2.y - p.y, p2.x - p.x) * 180 / Math.PI : 0;
    return (
      <g opacity={pr(t, a, 0.4)}>
        <path d={Array.from({length: 41}, (_, i) => { const q = path(i / 40, y0); return `${i ? 'L' : 'M'} ${q.x} ${q.y}`; }).join(' ')} fill="none" stroke={K.violet} strokeWidth={3} strokeDasharray="2 12" strokeLinecap="round" />
        <g transform={`translate(${p.x} ${p.y}) rotate(${ang})`}><path d="M 34 0 L -26 -22 L -14 0 L -26 22 Z" fill={orient ? K.cyan : K.mag} stroke={INK} strokeWidth={3} strokeLinejoin="round" /></g>
      </g>);
  };
  return (
    <Stage>
      {plane(190, false, 0)}
      <En x={140} y={60} s={30} anchor="start" t={t} a={0.3}>Auto-Orient: OFF</En>
      {plane(480, true, 1.8)}
      <En x={140} y={350} s={30} anchor="start" t={t} a={2.0} c={K.violet}>Auto-Orient: ON</En>
      <Ar x={500} y={680} s={36} t={t} a={2.6}>المقدمة بتلف مع المسار لوحدها</Ar>
    </Stage>
  );
};

// 14 render: comp -> render queue progress -> the mp4 file
const S14: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 1.2, 2.2);
  return (
    <Stage>
      <SkR t={t} a={0} x={60} y={180} width={240} height={150} rx={10} fill={K.cyan} op={0.5} />
      <En x={180} y={265} s={30} t={t} a={0.3}>Comp</En>
      <Arrow x1={310} y1={255} x2={380} y2={255} t={t} a={0.7} c={K.mag} />
      <Card x={390} y={150} w={340} h={210} t={t} a={0.8} fill="#fff">
        <text x={20} y={46} fontFamily="Montserrat" fontWeight={800} fontSize={28} fill={INK}>Render Queue</text>
        <rect x={20} y={80} width={300} height={34} rx={10} fill="#EEE8FA" stroke={INK} strokeWidth={3} />
        <rect x={20} y={80} width={300 * k} height={34} rx={10} fill={K.green} />
        <text x={170} y={160} textAnchor="middle" fontFamily="Montserrat" fontWeight={800} fontSize={34} fill={INK}>{Math.round(k * 100)}%</text>
      </Card>
      <Arrow x1={740} y1={255} x2={800} y2={255} t={t} a={3.3} c={K.mag} />
      <g opacity={pr(t, 3.5, 0.3)} transform={`translate(880 255) scale(${Math.max(0, pop(t, 3.5))})`}>
        <path d="M -60 -80 L 30 -80 L 60 -50 L 60 80 L -60 80 Z" fill="#fff" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        <rect x={-50} y={0} width={100} height={44} rx={8} fill={K.mag} /><text x={0} y={32} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={30} fill="#fff">MP4</text>
      </g>
      <Ar x={500} y={520} s={42} t={t} a={3.8} c={K.violet}>اختار الصيغة الصح قبل ما ترندر</Ar>
    </Stage>
  );
};

// 15 raster vs vector: zoom into the same star -> squares vs a clean edge
const S15: React.FC<{t: number; v: number}> = ({t}) => {
  const z = 1 + 1.4 * pr(t, 1.5, 2.0);
  const star = 'M 0 -110 L 30 -35 L 110 -35 L 45 12 L 70 95 L 0 45 L -70 95 L -45 12 L -110 -35 L -30 -35 Z';
  const n = 14, c = 240 / n;
  const pix: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const x = -120 + (i + 0.5) * c, y = -120 + (j + 0.5) * c;
    const ang = Math.atan2(y, x), r = Math.hypot(x, y);
    const lim = 110 * (0.62 + 0.38 * Math.cos(5 * (ang + Math.PI / 2))) - 8;
    if (r < lim) pix.push(<rect key={i + '_' + j} x={-120 + i * c} y={-120 + j * c} width={c + 0.4} height={c + 0.4} fill={K.gold} />);
  }
  return (
    <Stage>
      <defs><clipPath id="cl15"><rect x={40} y={40} width={440} height={460} rx={16} /></clipPath><clipPath id="cr15"><rect x={520} y={40} width={440} height={460} rx={16} /></clipPath></defs>
      <rect x={40} y={40} width={440} height={460} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <rect x={520} y={40} width={440} height={460} rx={16} fill="#fff" stroke={INK} strokeWidth={4} />
      <g clipPath="url(#cl15)"><g transform={`translate(260 270) scale(${z}) translate(0 ${(z - 1) * 40})`}>{pix}</g></g>
      <g clipPath="url(#cr15)"><g transform={`translate(740 270) scale(${z}) translate(0 ${(z - 1) * 40})`}><path d={star} fill={K.gold} stroke={INK} strokeWidth={4 / z} /></g></g>
      <En x={260} y={570} s={44} t={t} a={0.2}>Raster</En><En x={740} y={570} s={44} t={t} a={0.4} c={K.violet}>Vector</En>
      <Ar x={260} y={640} s={32} t={t} a={3.2}>بيتكسّر مربعات</Ar><Ar x={740} y={640} s={32} t={t} a={3.4} c={K.violet}>بيفضل حاد</Ar>
      <En x={500} y={290} s={40} t={t} a={1.5} c={K.mag}>{`${Math.round(z * 100)}%`}</En>
    </Stage>
  );
};

// 16 cut the picture into layers: a flat landscape explodes into sky / sun / mountains / ground (exploded view)
const S16: React.FC<{t: number; v: number}> = ({t}) => {
  const e = pr(t, 1.2, 1.4);
  const L5 = [{c: '#9AD8FF', d: 'M 0 0 H 400 V 260 H 0 Z', n: 'Sky'}, {c: K.gold, d: 'M 300 70 m -45 0 a 45 45 0 1 0 90 0 a 45 45 0 1 0 -90 0', n: 'Sun'},
    {c: K.violet, d: 'M 0 260 L 110 110 L 200 220 L 280 130 L 400 260 Z', n: 'Mountains'}, {c: '#3FB37F', d: 'M 0 230 Q 200 190 400 230 V 260 H 0 Z', n: 'Ground'},
    {c: K.mag, d: 'M 150 230 m -18 0 a 18 18 0 1 0 36 0 a 18 18 0 1 0 -36 0 M 140 245 h 20 v -30 h -20 Z', n: 'Character'}];
  return (
    <Stage>
      {L5.map((l, i) => {
        const dx = 300 + e * (i - 2) * 40, dy = 200 + e * (i - 2) * 85;
        return (
          <g key={i} opacity={pr(t, 0.1 + i * 0.12, 0.3)}>
            <g transform={`translate(${dx} ${dy}) skewX(${-18 * e}) scale(1 ${1 - 0.45 * e})`}>
              {e > 0.05 ? <rect x={0} y={0} width={400} height={260} fill="#fff" fillOpacity={0.35} stroke={INK} strokeWidth={2} strokeDasharray="8 6" /> : null}
              <path d={l.d} fill={l.c} stroke={INK} strokeWidth={3} />
            </g>
            <En x={790} y={dy + 80 - 40 * e} s={26} anchor="start" t={t} a={2.6 + i * 0.15}>{`${i + 1}  ${l.n}`}</En>
          </g>);
      })}
      <Ar x={500} y={680} s={38} t={t} a={3.4} c={K.violet}>كل حاجة في طبقة لوحدها = تقدر تحرّكها</Ar>
    </Stage>
  );
};

// 17 Photoshop -> After Effects: PSD layers fly into the Ae timeline; the moustache layer starts to wiggle
const S17: React.FC<{t: number; v: number}> = ({t}) => {
  const k = pr(t, 1.4, 1.0);
  const wig = t > 3 ? 8 * Math.sin(t * 9) : 0;
  return (
    <Stage>
      <Card x={40} y={60} w={300} h={380} t={t} a={0} fill="#001E36">
        <text x={150} y={52} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={40} fill="#31A8FF">Ps</text>
        {['Moustache', 'Eyes', 'Face', 'BG'].map((n, i) => <g key={n}><rect x={20} y={80 + i * 70} width={260} height={56} rx={10} fill="#0B3556" stroke="#31A8FF" strokeWidth={2} />
          <text x={36} y={116 + i * 70} fontFamily="Montserrat" fontWeight={700} fontSize={24} fill="#cfe9ff">{n}</text></g>)}
      </Card>
      {['Moustache', 'Eyes', 'Face', 'BG'].map((n, i) => <g key={n} transform={`translate(${mix(-560, 0, k)} 0)`} opacity={k}><LayerBar x={600} y={60 + i * 62} w={360} h={48} c={COL[i]} name={n} t={t} a={1.4} /></g>)}
      <Arrow x1={350} y1={250} x2={590} y2={180} t={t} a={1.0} c={K.mag} bend={-0.2} />
      <g transform="translate(780 500)" opacity={pr(t, 2.4, 0.4)}>
        <circle r={110} fill="#FFD7A8" stroke={INK} strokeWidth={4} />
        <circle cx={-38} cy={-22} r={12} fill={INK} /><circle cx={38} cy={-22} r={12} fill={INK} />
        <g transform={`rotate(${wig} 0 30)`}><path d="M -70 40 Q -35 10 0 32 Q 35 10 70 40 Q 35 30 0 50 Q -35 30 -70 40 Z" fill="#3A2A12" /></g>
      </g>
      <Ar x={300} y={580} s={36} t={t} a={3.2} c={K.violet}>كل طبقة من فوتوشوب</Ar>
      <Ar x={300} y={630} s={36} t={t} a={3.4} c={K.violet}>بقت طبقة تتحرك</Ar>
    </Stage>
  );
};

// 18 Illustrator artboards: one file, many artboards, each becomes its own design
const S18: React.FC<{t: number; v: number}> = ({t}) => (
  <Stage>
    <rect x={30} y={30} width={940} height={560} rx={18} fill="#E7DFF5" stroke={INK} strokeWidth={4} opacity={pr(t, 0, 0.4)} />
    <text x={60} y={78} fontFamily="Montserrat" fontWeight={900} fontSize={34} fill="#FF9A00" opacity={pr(t, 0, 0.4)}>Ai</text>
    {[0, 1, 2, 3].map((i) => { const x = 70 + i * 225, a = 0.4 + i * 0.5; return (
      <g key={i}>
        <Card x={x} y={130} w={200} h={300} t={t} a={a} fill="#fff">
          {i === 0 ? <circle cx={100} cy={130} r={60} fill={K.mag} /> : i === 1 ? <rect x={40} y={70} width={120} height={120} rx={16} fill={K.cyan} transform={`rotate(${t * 40} 100 130)`} />
            : i === 2 ? <path d="M 100 60 L 160 190 L 40 190 Z" fill={K.gold} /> : <text x={100} y={150} textAnchor="middle" fontFamily="Safaa" fontSize={70} fill={K.violet}>علي</text>}
          <rect x={30} y={230} width={140} height={16} rx={6} fill="#D9D0EA" /><rect x={30} y={256} width={90} height={16} rx={6} fill="#D9D0EA" />
        </Card>
        <En x={x + 100} y={470} s={24} t={t} a={a + 0.3}>{`Artboard ${i + 1}`}</En>
      </g>); })}
    <Ar x={500} y={660} s={38} t={t} a={2.8} c={K.violet}>ملف واحد.. وكذا تصميم جواه</Ar>
  </Stage>
);

// 19 vector stays sharp: a pixel sheep vs a vector sheep while zooming in
const S19: React.FC<{t: number; v: number}> = ({t}) => {
  const z = 1 + 0.9 * pr(t, 1.2, 2.2);
  const sheep = (blur: boolean) => (
    <g>
      {[[-40, -10], [0, -30], [40, -10], [-20, 20], [25, 20]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={38} fill="#fff" stroke={blur ? 'none' : INK} strokeWidth={3} />)}
      <ellipse cx={72} cy={-28} rx={24} ry={30} fill={INK} /><circle cx={80} cy={-34} r={5} fill="#fff" />
      <rect x={-40} y={40} width={12} height={40} fill={INK} /><rect x={20} y={40} width={12} height={40} fill={INK} />
    </g>);
  return (
    <Stage>
      <defs>
        <clipPath id="c19a"><rect x={40} y={40} width={440} height={460} rx={16} /></clipPath><clipPath id="c19b"><rect x={520} y={40} width={440} height={460} rx={16} /></clipPath>
        <filter id="px19" x="-50%" y="-50%" width="200%" height="200%"><feMorphology operator="dilate" radius={0} /><feComponentTransfer><feFuncA type="discrete" tableValues="0 1" /></feComponentTransfer></filter>
      </defs>
      <rect x={40} y={40} width={440} height={460} rx={16} fill="#8FD18B" stroke={INK} strokeWidth={4} />
      <rect x={520} y={40} width={440} height={460} rx={16} fill="#8FD18B" stroke={INK} strokeWidth={4} />
      <g clipPath="url(#c19a)"><g transform={`translate(260 280) scale(${z})`}>
        {/* the raster sheep = coarse cells */}
        {Array.from({length: 18}, (_, i) => Array.from({length: 14}, (_, j) => { const x = -100 + i * 11.5, y = -70 + j * 11.5; const inS = [[-40, -10], [0, -30], [40, -10], [-20, 20], [25, 20]].some(([cx, cy]) => Math.hypot(x + 5 - cx, y + 5 - cy) < 40);
          const head = Math.hypot((x + 5 - 72) / 24, (y + 5 + 28) / 30) < 1; return inS || head ? <rect key={i + '_' + j} x={x} y={y} width={11.6} height={11.6} fill={head ? INK : '#F4F4F4'} /> : null; }))}
      </g></g>
      <g clipPath="url(#c19b)"><g transform={`translate(740 280) scale(${z})`}>{sheep(false)}</g></g>
      <En x={260} y={570} s={40} t={t} a={0.2}>PNG</En><En x={740} y={570} s={40} t={t} a={0.4} c={K.violet}>AI / SVG</En>
      <Ar x={500} y={650} s={36} t={t} a={3.2} c={K.violet}>كبّر براحتك.. الفيكتور مبيبوظش</Ar>
    </Stage>
  );
};

export const scenes1: Record<string, Scene> = {
  '01': {name: 'History of Animation', C: S01}, '02': {name: 'Animation Types', C: S02}, '03': {name: 'Graphic + Motion', C: S03},
  '04': {name: 'Design Rules', C: S04}, '05': {name: 'Resolution', C: S05}, '06': {name: 'Frame Rate', C: S06}, '07': {name: 'Ae Interface', C: S07},
  '08': {name: 'New Composition', C: S08}, '09': {name: 'Timeline & Layers', C: S09}, '10': {name: 'Anchor Point', C: S10}, '11': {name: 'Keyframes', C: S11},
  '12': {name: 'Info Panel', C: S12}, '13': {name: 'Auto-Orient', C: S13}, '14': {name: 'Render Queue', C: S14}, '15': {name: 'Raster vs Vector', C: S15},
  '16': {name: 'Layers', C: S16}, '17': {name: 'PSD to Ae', C: S17}, '18': {name: 'Artboards', C: S18}, '19': {name: 'Vector Zoom', C: S19},
};
