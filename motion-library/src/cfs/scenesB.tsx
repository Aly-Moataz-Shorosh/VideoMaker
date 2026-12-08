import React from 'react';
import {ap, vis, lerp, bits, T, Led, Wire, BitRow, bitW, Box, Arrow, Bit, Tag, INK, DIM, CARD, LINE, RED, ON, W, WORLD_OF} from './kit';
import type {SP} from './scenesA';

const BLUE = '#2D7FF9', VIO = '#8B5CF6', PINK = '#E8366F', GREEN = '#14A660';
const PROG: [string, string, string][] = [['0', 'LDA 14', '0001 1110'], ['1', 'ADD 15', '0010 1111'], ['2', 'OUT', '1110 0000'], ['3', 'HLT', '1111 0000']];
const RAMV: Record<number, number> = {0: 0x1e, 1: 0x2f, 2: 0xe0, 3: 0xf0, 14: 28, 15: 14};
const b8 = (n: number) => { const s = n.toString(2).padStart(8, '0'); return s.slice(0, 4) + ' ' + s.slice(4); };
const SimBadge: React.FC<{x: number; y: number; o?: number}> = ({x, y, o = 1}) => <Tag x={x} y={y} text="🖥 FREE SIMULATOR" bg={BLUE} s={22} o={o} />;

// mini computer map (simulator view) with one box lit
const MiniPC: React.FC<{x: number; y: number; lit: string; o?: number}> = ({x, y, lit, o = 1}) => {
  const B: [string, number, number][] = [['PC', 0, 0], ['RAM', 0, 110], ['CONTROL', 0, 220], ['A', 320, 0], ['ALU', 320, 110], ['B', 320, 220], ['OUT', 160, 330]];
  return (
    <g opacity={o} transform={`translate(${x} ${y})`}>
      <rect x={-30} y={-40} width={560} height={460} rx={20} fill="#0f1830" />
      <line x1={250} y1={-10} x2={250} y2={300} stroke="#5d6b8a" strokeWidth={10} />
      {B.map(([n, bx, by]) => (
        <g key={n}>
          {n === lit ? <rect x={bx - 12} y={by - 12} width={204} height={94} rx={16} fill={BLUE} opacity={0.45} /> : null}
          <rect x={bx} y={by} width={180} height={70} rx={10} fill={n === lit ? '#dceaff' : '#26324f'} stroke={n === lit ? BLUE : '#3d4a6b'} strokeWidth={3} />
          <T x={bx + 90} y={by + 36} s={22} w={800} c={n === lit ? INK : '#9fb0d0'}>{n}</T>
        </g>
      ))}
    </g>
  );
};

// ---------------- L15 RAM ----------------
export const L15: React.FC<SP> = ({t, L}) => {
  const sim = ap(t, L[2]);
  return (
    <g>
      <g transform={`translate(${lerp(0, -40, sim)} 0) scale(${lerp(1, 0.92, sim)})`}>
        <path d="M120,80 L520,20 L920,80 Z" fill="#2D7FF9" stroke={INK} strokeWidth={4} />
        <rect x={140} y={80} width={760} height={500} fill="#f4f7fc" stroke={INK} strokeWidth={4} />
        {Array.from({length: 16}, (_, i) => {
          const x = 160 + (i % 4) * 185, y = 100 + Math.floor(i / 4) * 118, k = ap(t, 0.3 + i * 0.08, 0.3);
          const has = RAMV[i] !== undefined;
          const hot = (i === 14 || i === 15) && t > L[1] + 0.8;
          return <g key={i} opacity={k}>
            <rect x={x} y={y} width={170} height={100} rx={10} fill={hot ? '#fff1c2' : CARD} stroke={hot ? ON : LINE} strokeWidth={hot ? 5 : 3} />
            <T x={x + 85} y={y + 26} s={18} c={BLUE} w={800}>flat {i} · {i.toString(2).padStart(4, '0')}</T>
            <T x={x + 85} y={y + 66} s={22} w={800} mono c={has ? INK : '#b9c0cc'}>{b8(RAMV[i] ?? 0)}</T>
          </g>;
        })}
        <g opacity={vis(t, L[1] + 0.2, L[2] + 0.2)}>
          <Tag x={1150} y={180} text="ADDRESS = the flat's number" bg={BLUE} s={24} />
          <Tag x={1150} y={260} text="1 BYTE = 8 bits inside" bg={INK} s={24} />
        </g>
      </g>
      <g opacity={sim}>
        <MiniPC x={1080} y={110} lit="RAM" />
        <SimBadge x={1330} y={30} />
      </g>
    </g>
  );
};

// ---------------- L16 program counter ----------------
export const L16: React.FC<SP> = ({t, L}) => {
  const pc = t < L[1] ? 0 : Math.min(3, Math.floor((t - L[1] - 0.6) / 1.1) + 1);
  return (
    <g>
      <Box x={520} y={40} w={760} h={420} fill={CARD} c={LINE} />
      {PROG.map(([a, w, b], i) => (
        <g key={i}>
          {i === pc ? <rect x={540} y={70 + i * 95} width={720} height={80} rx={12} fill="#DCEAFF" /> : null}
          <T x={600} y={110 + i * 95} s={30} c={BLUE} w={900}>{a}</T>
          <T x={700} y={110 + i * 95} s={34} w={800} a="start" mono>{w}</T>
          <T x={1220} y={110 + i * 95} s={28} c={DIM} a="end" mono>{b}</T>
        </g>
      ))}
      <g transform={`translate(0 ${lerp(0, 95, 0) + pc * 95})`}>
        <path d="M380,110 L490,110" stroke={RED} strokeWidth={12} strokeLinecap="round" />
        <path d="M500,110 L465,85 L465,135 Z" fill={RED} />
      </g>
      <Box x={110} y={60} w={240} h={140} fill="#fff1f1" c={RED} sw={4} />
      <T x={230} y={95} s={22} c={DIM} w={800}>PROGRAM COUNTER</T>
      <BitRow x={230 - bitW(4, 38, 10) / 2} y={155} v={bits(pc, 4)} size={38} gap={10} c={RED} />
      <g opacity={ap(t, L[1] + 0.4)}><Tag x={900} y={540} text="+1 AFTER EVERY INSTRUCTION" bg={RED} s={24} /></g>
    </g>
  );
};

// ---------------- L17 output ----------------
export const L17: React.FC<SP> = ({t, L}) => {
  const noise = t > L[1] ? Math.floor(t * 5) : 0;
  const bus = t < L[0] + 1.2 ? 42 : (noise * 97 + 13) % 256;
  const load = ap(t, L[0] + 0.9, 0.3);
  return (
    <g>
      <T x={840} y={40} s={24} c={DIM} w={800}>THE BUS (changes all the time)</T>
      <BitRow x={840 - bitW(8, 46, 14) / 2} y={110} v={bits(bus)} size={46} gap={14} c="#9aa6b8" />
      <Arrow x1={840} y1={160} x2={840} y2={270} k={t < L[0] + 1.3 ? ap(t, L[0] + 0.5) : 0} c={BLUE} />
      <T x={1010} y={215} s={22} c={BLUE} w={800} a="start" o={vis(t, L[0] + 0.4, L[0] + 1.6)}>OI: load now</T>
      <Box x={300} y={290} w={1080} h={250} fill="#111" c={INK} />
      <T x={840} y={325} s={22} c="#aaa" w={800}>OUTPUT REGISTER · 74LS273</T>
      {bits(42).map((b, i) => <Led key={i} x={440 + i * 115} y={420} on={b * load} r={30} />)}
      <T x={840} y={510} s={30} c="#fff" w={900} o={load}>0010 1010 = 42</T>
      <g opacity={ap(t, L[1] + 1.0)}><Tag x={840} y={580} text="IT KEEPS 42" bg={GREEN} s={24} /></g>
    </g>
  );
};

// ---------------- L18 BOSS: you are the control unit ----------------
const SWN = ['SW', 'AI', 'AO', 'BI', 'EO', 'SU', 'OI'];
export const L18: React.FC<SP> = ({t, L, wt, talk}) => {
  const tk = [wt(2, 'one'), wt(2, 'two'), wt(3, 'three'), wt(3, 'four')];
  const step = tk.filter((x) => t >= x).length; // 0..4
  const ON_SW = [['SW', 'AI'], ['SW', 'BI'], ['EO', 'AI'], ['AO', 'OI']];
  const cur = step > 0 && t - tk[step - 1] < 1.6 ? step : 0;
  const sw = cur ? ON_SW[cur - 1] : [];
  const A = step >= 3 ? 42 : step >= 1 ? 28 : 0, B = step >= 2 ? 14 : 0, OUT = step >= 4 ? 42 : 0, SWV = step >= 2 ? 14 : 28;
  const boxes: [string, number, number][] = [['SWITCHES', 40, SWV], ['A', 360, A], ['ALU (A+B)', 680, A + B], ['B', 1000, B], ['OUTPUT', 1320, OUT]];
  const talker = cur ? {1: 'SWITCHES', 2: 'SWITCHES', 3: 'ALU (A+B)', 4: 'A'}[cur] : '';
  const listener = cur ? {1: 'A', 2: 'B', 3: 'A', 4: 'OUTPUT'}[cur] : '';
  const cu = ap(t, L[4]);
  return (
    <g>
      <g opacity={1 - cu * 0.15}>
        <rect x={250} y={10} width={1180} height={120} rx={18} fill="#1d2430" />
        {SWN.map((n, i) => {
          const on = sw.includes(n);
          return <g key={n} transform={`translate(${330 + i * 160} 70)`}>
            <rect x={-28} y={-42} width={56} height={84} rx={28} fill={on ? ON : '#3a4152'} stroke="#000" strokeWidth={2} />
            <circle cx={0} cy={on ? -18 : 18} r={20} fill="#fff" />
            <T x={50} y={0} s={26} c={on ? ON : '#c9d1e3'} w={900} a="start">{n}</T>
          </g>;
        })}
      </g>
      <line x1={40} x2={1640} y1={330} y2={330} stroke="#cfd6e2" strokeWidth={14} strokeLinecap="round" />
      <T x={840} y={362} s={20} c={DIM} w={800}>BUS</T>
      {boxes.map(([n, x, v]) => {
        const isT = n === talker, isL = n === listener;
        return <g key={n}>
          <line x1={x + 140} x2={x + 140} y1={270} y2={330} stroke={isT ? RED : isL ? GREEN : '#cfd6e2'} strokeWidth={8} />
          <rect x={x} y={170} width={280} height={100} rx={14} fill={isT ? '#ffe3e3' : isL ? '#dcf5e6' : CARD} stroke={isT ? RED : isL ? GREEN : LINE} strokeWidth={isT || isL ? 5 : 3} />
          <T x={x + 140} y={200} s={20} c={DIM} w={800}>{n}</T>
          <T x={x + 140} y={242} s={36} w={900} c={n === 'OUTPUT' && v ? RED : INK}>{v}</T>
          {isT ? <T x={x + 140} y={150} s={20} c={RED} w={900}>TALKS</T> : null}
          {isL ? <T x={x + 140} y={150} s={20} c={GREEN} w={900}>LISTENS</T> : null}
        </g>;
      })}
      {[['1', 'SW · AI', '28 → A'], ['2', 'SW · BI', '14 → B'], ['3', 'EO · AI', 'sum → A'], ['4', 'AO · OI', 'A → output']].map(([n, s, d], i) => (
        <g key={n} opacity={step > i ? 1 : 0.3} transform={`translate(${120 + i * 380} 420)`}>
          <rect x={0} y={0} width={350} height={80} rx={14} fill={cur === i + 1 ? '#fff1c2' : CARD} stroke={cur === i + 1 ? ON : LINE} strokeWidth={4} />
          <T x={40} y={40} s={30} w={900} c={RED}>{n}</T>
          <T x={70} y={28} s={22} w={900} a="start">{s}</T>
          <T x={70} y={58} s={20} c={DIM} a="start">{d}</T>
        </g>
      ))}
      <g opacity={ap(t, wt(3, 'forty') - 0.1)}>
        <Tag x={840} y={560} text="0010 1010 = 42 · YOU DID IT!" bg={RED} s={26} />
      </g>
      <g opacity={cu}>
        <rect x={240} y={0} width={1200} height={140} rx={20} fill="#2D7FF9" opacity={0.95} />
        <T x={840} y={50} s={32} w={900} c="#fff">CONTROL UNIT</T>
        <T x={840} y={100} s={22} w={700} c="#e6efff">microcode: a list of which switches to flip on each tick</T>
      </g>
    </g>
  );
};

// ---------------- L19 first program ----------------
export const L19: React.FC<SP> = ({t, L, wt}) => {
  const tl = [wt(1, 'load'), wt(1, 'add'), wt(1, 'show'), wt(1, 'stop')];
  const pc = tl.filter((x) => t >= x).length - 1;
  const A = pc >= 1 ? 42 : pc >= 0 ? 28 : 0, OUT = pc >= 2 ? 42 : 0;
  const bld = ap(t, wt(2, 'real') - 0.2);
  return (
    <g>
      <g opacity={1 - bld}>
        <Box x={60} y={20} w={760} h={460} fill={CARD} c={LINE} />
        <T x={440} y={55} s={22} c={DIM} w={800}>RAM: the program</T>
        {[...PROG, ['14', '28', '0001 1100'], ['15', '14', '0000 1110']].map(([a, w, b], i) => (
          <g key={i}>
            {i === pc ? <rect x={80} y={78 + i * 66} width={720} height={58} rx={10} fill="#DCEAFF" /> : null}
            <T x={120} y={108 + i * 66} s={26} c={BLUE} w={900}>{a}</T>
            <T x={190} y={108 + i * 66} s={28} w={800} a="start" mono>{w}</T>
            <T x={780} y={108 + i * 66} s={24} c={DIM} a="end" mono>{b}</T>
          </g>
        ))}
        <Box x={900} y={20} w={330} h={150} fill={CARD} c={GREEN} sw={4}><T x={1065} y={55} s={22} c={DIM} w={800}>REGISTER A</T><T x={1065} y={115} s={52} w={900}>{A}</T></Box>
        <Box x={1290} y={20} w={330} h={150} fill="#111" c={INK}><T x={1455} y={55} s={22} c="#aaa" w={800}>OUTPUT</T><T x={1455} y={115} s={52} w={900} c={OUT ? RED : '#555'}>{OUT}</T></Box>
        {pc >= 3 ? <Tag x={1260} y={230} text="HALT" bg={INK} s={28} /> : null}
        <MiniPC x={1010} y={300} lit={pc >= 0 ? 'CONTROL' : 'RAM'} o={ap(t, L[2])} />
      </g>
      <g opacity={bld}>
        <T x={840} y={40} s={30} w={900}>PEOPLE WHO REALLY BUILT IT ON BREADBOARDS</T>
        {[['Ben Eater', 'eater.net/8bit', 'video series'], ['Mazen Gomaa', 'hackaday.io/project/190760', '8-bit educational computer'], ['Hussein Elsherbini', 'github.com/husseinelsherbini', '8-bit computer']].map(([n, u, d], i) => {
          const k = ap(t, wt(2, n.split(' ')[0].toLowerCase()) - 0.1);
          return <g key={n} opacity={k} transform={`translate(${70 + i * 520} ${110 + (1 - k) * 30})`}>
            <rect x={0} y={0} width={500} height={330} rx={22} fill={CARD} stroke={BLUE} strokeWidth={4} />
            <rect x={30} y={30} width={440} height={130} rx={10} fill="#f2efe6" />
            {Array.from({length: 6}, (_, j) => <rect key={j} x={50 + j * 70} y={60} width={50} height={70} rx={4} fill="#22252c" />)}
            {Array.from({length: 12}, (_, j) => <circle key={j} cx={60 + j * 34} cy={145} r={6} fill={j % 3 ? RED : ON} />)}
            <T x={250} y={205} s={32} w={900}>{n}</T>
            <T x={250} y={250} s={20} c={DIM}>{d}</T>
            <T x={250} y={292} s={19} c={BLUE} w={700}>{u}</T>
          </g>;
        })}
        <T x={840} y={520} s={24} c={DIM}>links in the description</T>
      </g>
    </g>
  );
};

// ---------------- L20 decide & repeat (3 x 4) ----------------
const MUL: [string, string][] = [['0', 'LDA 14'], ['1', 'ADD 13'], ['2', 'STA 14'], ['3', 'LDA 12'], ['4', 'SUB 15'], ['5', 'STA 12'], ['6', 'JZ 8'], ['7', 'JMP 0'], ['8', 'LDA 14'], ['9', 'OUT'], ['10', 'HLT']];
export const L20: React.FC<SP> = ({t, L}) => {
  const st = L[2] + 0.4, per = 0.28;
  // build the real trace
  const trace: {pc: number; y: number; p: number; z: number; out: number}[] = [];
  let y = 3, p = 0, a = 0, pc = 0, z = 0, out = 0;
  for (let n = 0; n < 60 && pc <= 10; n++) {
    trace.push({pc, y, p, z, out});
    const [, ins] = MUL[pc]; const [op, arg] = ins.split(' ');
    if (op === 'LDA') { a = arg === '14' ? p : y; pc++; }
    else if (op === 'ADD') { a += 4; pc++; }
    else if (op === 'STA') { if (arg === '14') p = a; else y = a; pc++; }
    else if (op === 'SUB') { a -= 1; z = a === 0 ? 1 : 0; pc++; }
    else if (op === 'JZ') { pc = z ? 8 : pc + 1; }
    else if (op === 'JMP') { pc = 0; }
    else if (op === 'OUT') { out = a; pc++; }
    else { trace.push({pc, y, p, z, out}); break; }
  }
  const i = t < st ? 0 : Math.min(trace.length - 1, Math.floor((t - st) / per));
  const s = trace[i];
  const run = t >= st;
  return (
    <g>
      <Box x={40} y={10} w={600} h={580} fill={CARD} c={LINE} />
      {MUL.map(([n, ins], k) => (
        <g key={n}>
          {run && k === s.pc ? <rect x={55} y={22 + k * 50} width={570} height={44} rx={8} fill="#DCEAFF" /> : null}
          <T x={100} y={45 + k * 50} s={22} c={BLUE} w={900}>{n}</T>
          <T x={150} y={45 + k * 50} s={26} w={800} a="start" mono c={ins.startsWith('J') ? RED : INK}>{ins}</T>
        </g>
      ))}
      <path d="M640,395 C760,395 760,45 640,45" fill="none" stroke={RED} strokeWidth={5} strokeDasharray="12 8" opacity={ap(t, L[1] + 0.4)} />
      <T x={790} y={220} s={22} c={RED} w={900} a="start" o={ap(t, L[1] + 0.4)}>JMP 0: back</T>
      <path d="M640,345 C700,345 700,445 640,445" fill="none" stroke={ON} strokeWidth={5} opacity={ap(t, L[1] + 1.6)} />
      <T x={680} y={490} s={20} c="#b07a00" w={900} a="start" o={ap(t, L[1] + 1.6)}>JZ 8: only if zero</T>
      <g transform="translate(1060 40)">
        {[['y (times left)', s.y], ['product', s.p], ['ZERO flag', s.z]].map(([n, v], k) => (
          <g key={String(n)} transform={`translate(0 ${k * 140})`}>
            <rect x={0} y={0} width={540} height={115} rx={16} fill={k === 2 && v ? '#fff1c2' : CARD} stroke={k === 2 && v ? ON : LINE} strokeWidth={4} />
            <T x={30} y={58} s={26} c={DIM} w={800} a="start">{n}</T>
            <T x={500} y={60} s={54} w={900} a="end" c={k === 1 ? PINK : INK}>{v}</T>
          </g>
        ))}
        <rect x={0} y={430} width={540} height={115} rx={16} fill="#111" />
        <T x={30} y={488} s={26} c="#aaa" w={800} a="start">OUTPUT</T>
        <T x={500} y={490} s={54} w={900} a="end" c={s.out ? RED : '#555'}>{s.out}</T>
      </g>
      <g opacity={ap(t, st + per * (trace.length - 1))}><Tag x={850} y={560} text="3 × 4 = 12 ✓" bg={GREEN} s={28} /></g>
    </g>
  );
};

// ---------------- L21 assembly ----------------
export const L21: React.FC<SP> = ({t, L}) => {
  const go = (i: number) => ap(t, L[1] + 2.5 + i * 0.7, 0.6);
  return (
    <g>
      <g opacity={vis(t, 0, L[1] + 0.5)}>
        <T x={840} y={160} s={30} c={DIM} w={800}>what the machine reads</T>
        {PROG.map(([, , b], i) => <T key={i} x={840} y={240 + i * 70} s={48} w={800} mono>{b}</T>)}
        <T x={840} y={540} s={60} w={900}>😵</T>
      </g>
      <g opacity={ap(t, L[1] + 0.3)}>
        <T x={300} y={60} s={26} c={VIO} w={900}>YOU WRITE</T>
        <T x={1380} y={60} s={26} c={DIM} w={900}>MACHINE READS</T>
        <rect x={700} y={170} width={280} height={260} rx={24} fill={VIO} />
        <T x={840} y={280} s={30} w={900} c="#fff">ASSEMBLER</T>
        <T x={840} y={330} s={60}>⚙️</T>
        {PROG.map(([, w, b], i) => (
          <g key={i}>
            <T x={300} y={140 + i * 100} s={44} w={800} mono c={VIO}>{w}</T>
            <Arrow x1={470} y1={140 + i * 100} x2={690} y2={300} k={go(i)} c="#c9b8f5" w={4} />
            <Arrow x1={990} y1={300} x2={1180} y2={140 + i * 100} k={go(i)} c="#c9d1e3" w={4} />
            <T x={1380} y={140 + i * 100} s={40} w={800} mono o={go(i)}>{b}</T>
          </g>
        ))}
      </g>
    </g>
  );
};

// ---------------- L22 tower of languages ----------------
export const L22: React.FC<SP> = ({t, L}) => {
  const lv: [string, string[], string, number][] = [
    ['PYTHON', ['print(28 + 14)'], VIO, 0.5], ['ASSEMBLY', ['LDA 14', 'ADD 15', 'OUT', 'HLT'], '#a47cf7', 2.2], ['MACHINE CODE', ['0001 1110', '0010 1111', '1110 0000', '1111 0000'], '#5b6475', 3.8]];
  return (
    <g>
      {lv.map(([n, lines, c, at], i) => {
        const k = ap(t, at, 0.5);
        return <g key={n} opacity={k} transform={`translate(0 ${(1 - k) * -30})`}>
          <rect x={360 - i * 60} y={20 + i * 195} width={960 + i * 120} height={170} rx={20} fill={c} />
          <T x={460 - i * 60} y={55 + i * 195} s={24} c="#fff" w={900} a="start">{n}</T>
          <T x={840} y={55 + i * 195} s={20} c="#ffffffcc" w={700} a="middle">{i === 0 ? 'easiest for people' : i === 2 ? 'what the chips read' : ''}</T>
          {lines.map((l, j) => <T key={j} x={lines.length === 1 ? 840 : 450 + j * 260 - i * 0} y={120 + i * 195} s={lines.length === 1 ? 52 : 34} c="#fff" w={800} mono a={lines.length === 1 ? 'middle' : 'start'}>{l}</T>)}
          {i < 2 ? <Arrow x1={1440 + i * 40} y1={110 + i * 195} x2={1440 + i * 40} y2={200 + i * 195} k={ap(t, at + 1.2)} c={INK} /> : null}
        </g>;
      })}
      <g opacity={ap(t, L[1] + 0.5)}><Tag x={1540} y={55} text="1 LINE → 4 LINES" bg={INK} s={22} /></g>
      <T x={1490} y={300} s={20} c={DIM} w={800} a="start" o={ap(t, 1.6)}>translated</T>
    </g>
  );
};

// ---------------- L23 five moves ----------------
export const L23: React.FC<SP> = ({t, L, wt}) => {
  const C: [string, string, string, string][] = [['VARIABLE', 'score = 0', 'a flat in RAM', 'variable'], ['MATH', 'score + 1', 'the ALU', 'math'], ['IF', 'if guess == n:', 'a conditional jump', 'if'],
    ['LOOP', 'while True:', 'a jump back', 'loop'], ['FUNCTION', 'def ask():', 'a black box', 'function']];
  const game = ap(t, L[2] - 0.1);
  const lines = ['I picked a number from 1 to 100.', 'guess: 50   → lower', 'guess: 25   → higher', 'guess: 37   → higher', 'guess: 42   → YES! 4 tries'];
  return (
    <g>
      <g transform={`translate(0 ${game * -10}) scale(${1 - game * 0.0})`} opacity={1 - game}>
        {C.map(([n, code, m, key], i) => {
          const k = ap(t, wt(1, key) - 0.15, 0.4);
          return <g key={n} opacity={k} transform={`translate(${30 + i * 330} ${40 + (1 - k) * 30})`}>
            <rect x={0} y={0} width={310} height={330} rx={20} fill={CARD} stroke={VIO} strokeWidth={4} />
            <circle cx={155} cy={52} r={30} fill={VIO} /><T x={155} y={54} s={30} w={900} c="#fff">{i + 1}</T>
            <T x={155} y={115} s={28} w={900} c={VIO}>{n}</T>
            <rect x={20} y={145} width={270} height={60} rx={8} fill="#1d2430" />
            <T x={155} y={176} s={22} w={700} c="#e8edf5" mono>{code}</T>
            <T x={155} y={245} s={20} c={DIM} w={700}>in our machine:</T>
            <T x={155} y={285} s={24} w={900}>{m}</T>
          </g>;
        })}
      </g>
      <g opacity={game} transform={`translate(0 ${(1 - game) * 40})`}>
        <rect x={360} y={230} width={960} height={350} rx={20} fill="#0f1420" />
        <circle cx={395} cy={260} r={9} fill="#ff5f57" /><circle cx={425} cy={260} r={9} fill="#febc2e" /><circle cx={455} cy={260} r={9} fill="#28c840" />
        <T x={840} y={262} s={20} c="#8892a6" w={700}>guess_the_number.py</T>
        {lines.map((l, i) => <T key={i} x={400} y={315 + i * 54} s={30} w={700} a="start" mono c={i === 4 ? '#7ee787' : '#e8edf5'} o={ap(t, L[2] + 0.6 + i * 0.6, 0.25)}>{l}</T>)}
      </g>
    </g>
  );
};

// ---------------- L24 function machine ----------------
export const L24: React.FC<SP> = ({t, L, wt}) => {
  const ex: [number, number, number][] = [[1, 3, wt(1, 'one')], [2, 5, wt(1, 'two')], [10, 21, wt(1, 'ten')]];
  const rev = ap(t, L[2]);
  return (
    <g>
      <rect x={620} y={130} width={440} height={300} rx={30} fill={PINK} />
      <T x={840} y={200} s={30} c="#fff" w={900}>NUMBER MACHINE</T>
      <T x={840} y={300} s={rev > 0.5 ? 60 : 110} c="#fff" w={900}>{rev > 0.5 ? '× 2 + 1' : '?'}</T>
      <Arrow x1={300} y1={280} x2={600} y2={280} k={1} c={DIM} />
      <Arrow x1={1080} y1={280} x2={1380} y2={280} k={1} c={DIM} />
      <T x={200} y={210} s={24} c={DIM} w={800}>IN (x)</T><T x={1480} y={210} s={24} c={DIM} w={800}>OUT (y)</T>
      {ex.map(([x, y, at], i) => {
        const kin = ap(t, at - 0.1, 0.6), kout = ap(t, at + 0.7, 0.6);
        return <g key={i}>
          <g opacity={kin * (1 - ap(t, at + 0.5, 0.2))} transform={`translate(${lerp(150, 600, kin)} 280)`}><circle r={46} fill={CARD} stroke={INK} strokeWidth={4} /><T x={0} y={2} s={36} w={900}>{x}</T></g>
          <g opacity={kout}><T x={200} y={360 + i * 70 - 40} s={34} w={800}>{x}</T><T x={1480} y={360 + i * 70 - 40} s={34} w={900} c={PINK}>{y}</T></g>
        </g>;
      })}
      <g opacity={rev}><Tag x={840} y={540} text="y = 2x + 1" bg={INK} s={30} /></g>
    </g>
  );
};

// ---------------- L25 neuron ----------------
export const L25: React.FC<SP> = ({t, L}) => {
  const i4 = t < L[2] ? 3 : Math.floor((t - L[2]) / 1.0) % 4;
  const IN = [[0, 0], [0, 1], [1, 0], [1, 1]][i4];
  const sum = IN[0] + IN[1], fire = sum >= 2 ? 1 : 0;
  const hand = ap(t, L[3]);
  return (
    <g>
      <g opacity={1 - hand}>
        {[0, 1].map((k) => (
          <g key={k}>
            <circle cx={150} cy={170 + k * 260} r={50} fill={IN[k] ? PINK : '#EEE7DA'} stroke={INK} strokeWidth={4} />
            <T x={150} y={172 + k * 260} s={34} w={900} c={IN[k] ? '#fff' : DIM}>{IN[k]}</T>
            <T x={150} y={95 + k * 260} s={22} c={DIM} w={800}>x{k + 1}</T>
            <line x1={200} y1={170 + k * 260} x2={560} y2={300} stroke={IN[k] ? PINK : '#cfd6e2'} strokeWidth={6} />
            <Tag x={380} y={(170 + k * 260 + 300) / 2 - 20} text="weight 1" bg={INK} s={18} />
          </g>
        ))}
        <circle cx={640} cy={300} r={80} fill={CARD} stroke={INK} strokeWidth={5} />
        <T x={640} y={290} s={54} w={900}>Σ</T><T x={640} y={340} s={26} w={900} c={PINK}>{sum}</T>
        <line x1={720} y1={300} x2={840} y2={300} stroke={INK} strokeWidth={6} />
        <rect x={840} y={240} width={220} height={120} rx={16} fill="#FFE0EA" stroke={PINK} strokeWidth={4} />
        <T x={950} y={285} s={24} w={900}>≥ 2 ?</T><T x={950} y={325} s={18} c={DIM}>threshold</T>
        <line x1={1060} y1={300} x2={1140} y2={300} stroke={fire ? PINK : INK} strokeWidth={6} />
        <Led x={1190} y={290} on={fire} r={36} c={PINK} />
        <T x={1190} y={380} s={24} w={900} c={fire ? PINK : DIM}>{fire ? 'FIRE!' : '…'}</T>
        <g transform="translate(1320 130)">
          {['x1', 'x2', 'out'].map((h, j) => <T key={h} x={j * 90} y={0} s={22} c={DIM} w={800}>{h}</T>)}
          {[[0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 1]].map((r, k) => (
            <g key={k}>
              {k === i4 && t >= L[2] ? <rect x={-40} y={22 + k * 50} width={270} height={44} rx={8} fill={ON} opacity={0.45} /> : null}
              {r.map((v, j) => <T key={j} x={j * 90} y={45 + k * 50} s={28} w={900} c={j === 2 && v ? PINK : INK}>{v}</T>)}
            </g>
          ))}
          <T x={90} y={270} s={30} w={900} o={ap(t, L[2] + 2.5)}>= AND!</T>
        </g>
      </g>
      <g opacity={hand}>
        <rect x={220} y={60} width={1240} height={480} rx={24} fill="#fffaf2" stroke={LINE} strokeWidth={3} />
        <T x={840} y={110} s={30} w={900}>ON THE ADDING MACHINE, BY HAND</T>
        {[['A', 'x1 + x2 = 2'], ['B', 'threshold 2'], ['SU on', 'A − B = 0'], ['carry', '≥ 0 → ON']].map(([a, b], i) => (
          <g key={a} opacity={ap(t, L[3] + 0.6 + i * 0.6)} transform={`translate(${280 + i * 290} 190)`}>
            <rect x={0} y={0} width={260} height={180} rx={16} fill={CARD} stroke={i === 3 ? PINK : GREEN} strokeWidth={4} />
            <T x={130} y={50} s={30} w={900} c={i === 3 ? PINK : GREEN}>{a}</T>
            <T x={130} y={120} s={24} w={800}>{b}</T>
          </g>
        ))}
        <Led x={840} y={440} on={ap(t, L[3] + 3.2)} r={40} c={ON} />
        <T x={1000} y={450} s={28} w={900} a="start" o={ap(t, L[3] + 3.2)} c={PINK}>= the neuron fires</T>
      </g>
    </g>
  );
};

// ---------------- L26 learning ----------------
export const L26: React.FC<SP> = ({t, L, sim}) => {
  const steps: [number, number][] = sim?.steps ?? [[0, 1]];
  const pts: [number, number][] = sim?.pts ?? [];
  const k = t < L[1] ? 0 : Math.max(0, Math.min(steps.length - 1, Math.floor((t - L[1] - 0.3) / 0.42)));
  const w = steps[k][0];
  const X = (x: number) => 120 + x * 130, Y = (y: number) => 540 - y * 42;
  const emax = steps[0][1];
  return (
    <g>
      <Box x={60} y={20} w={800} h={570} fill={CARD} c={LINE} />
      <line x1={110} y1={540} x2={840} y2={540} stroke={DIM} strokeWidth={3} /><line x1={120} y1={40} x2={120} y2={550} stroke={DIM} strokeWidth={3} />
      {pts.map(([x, y], i) => <g key={i}><line x1={X(x)} y1={Y(y)} x2={X(x)} y2={Y(w * x)} stroke={RED} strokeWidth={3} strokeDasharray="6 5" opacity={0.8} /><circle cx={X(x)} cy={Y(y)} r={11} fill={BLUE} /></g>)}
      <line x1={X(0)} y1={Y(0)} x2={X(5.5)} y2={Y(w * 5.5)} stroke={PINK} strokeWidth={7} strokeLinecap="round" />
      <T x={460} y={60} s={24} w={800}>guess: y = {w.toFixed(2)} · x</T>
      <T x={460} y={95} s={20} c={RED} w={700}>red = the mistakes</T>
      <Box x={920} y={20} w={700} h={570} fill={CARD} c={LINE} />
      <T x={1270} y={60} s={24} w={800}>MISTAKE after each step</T>
      {steps.map(([, e], i) => {
        const h = (e / emax) * 400;
        return <rect key={i} x={960 + i * 46} y={540 - h} width={34} height={h} rx={6} fill={i <= k ? PINK : '#eee6ea'} />;
      })}
      <T x={1270} y={575} s={20} c={DIM}>step {k + 1} of {steps.length}</T>
    </g>
  );
};

// ---------------- L27 picture = numbers ----------------
const Digit: React.FC<{img: number[][]; x: number; y: number; cell: number; nums?: number; o?: number}> = ({img, x, y, cell, nums = 0, o = 1}) => (
  <g opacity={o}>
    {img.map((row, r) => row.map((v, c) => {
      const g = Math.round(255 - (v / 16) * 255);
      return <g key={`${r}-${c}`}>
        <rect x={x + c * cell} y={y + r * cell} width={cell} height={cell} fill={`rgb(${g},${g},${g})`} stroke={nums ? '#c8c8c8' : 'none'} strokeWidth={1} />
        {nums > 0 ? <T x={x + c * cell + cell / 2} y={y + r * cell + cell / 2 + 1} s={cell * 0.38} w={800} c={v > 8 ? '#fff' : INK} o={nums}>{v}</T> : null}
      </g>;
    }))}
  </g>
);
export const L27: React.FC<SP> = ({t, L, sim}) => {
  const img: number[][] = sim?.img ?? [];
  const z = ap(t, L[0] + 1.6, 1.0);
  return (
    <g>
      <Digit img={img} x={150} y={240} cell={14} />
      <T x={206} y={380} s={20} c={DIM}>actual size</T>
      <Arrow x1={300} y1={296} x2={560} y2={296} k={z} c={DIM} />
      <g opacity={z}>
        <Digit img={img} x={600} y={10} cell={lerp(20, 72, z)} nums={ap(t, L[1] + 2.2)} />
      </g>
      <g opacity={ap(t, L[1] + 0.6)}>
        <T x={1420} y={180} s={30} w={900}>8 × 8 = 64</T>
        <T x={1420} y={225} s={24} c={DIM}>numbers</T>
        <T x={1420} y={330} s={24} c={DIM}>0 = white</T>
        <T x={1420} y={370} s={24} c={DIM}>16 = darkest</T>
      </g>
    </g>
  );
};

// ---------------- L28 filters (convolution) ----------------
export const L28: React.FC<SP> = ({t, L, sim}) => {
  const img: number[][] = sim?.img ?? [];
  const kern: number[][] = sim?.kern ?? [];
  const fmap: number[][] = sim?.fmap ?? [];
  const mx = Math.max(1, ...fmap.flat().map(Math.abs));
  const st = L[1] + 0.4, per = 0.16;
  const n = t < st ? -1 : Math.min(35, Math.floor((t - st) / per));
  const r0 = Math.floor(Math.max(0, n) / 6), c0 = Math.max(0, n) % 6;
  const cell = 52;
  return (
    <g>
      <Digit img={img} x={80} y={90} cell={cell} />
      {n >= 0 && n < 36 && t < st + 36 * per + 0.3 ? <rect x={80 + c0 * cell} y={90 + r0 * cell} width={cell * 3} height={cell * 3} fill="none" stroke={ON} strokeWidth={6} /> : null}
      <T x={288} y={60} s={22} c={DIM} w={800}>the picture</T>
      <g transform="translate(620 200)">
        <T x={120} y={-80} s={22} c={DIM} w={800}>edge filter (3×3)</T>
        {kern.map((row, r) => row.map((v, c) => (
          <g key={`${r}${c}`}><rect x={c * 80} y={r * 80 - 40} width={76} height={76} rx={8} fill={v > 0 ? '#ffd8b8' : v < 0 ? '#cfe0ff' : '#f2f2f2'} stroke={INK} strokeWidth={2} />
            <T x={c * 80 + 38} y={r * 80 - 2} s={30} w={900}>{v}</T></g>
        )))}
      </g>
      <T x={1330} y={60} s={22} c={DIM} w={800}>where it found edges</T>
      {fmap.map((row, r) => row.map((v, c) => {
        const idx = r * 6 + c, shown = idx <= n;
        const a = Math.abs(v) / mx;
        return <rect key={`${r}-${c}`} x={1100 + c * 76} y={90 + r * 76} width={72} height={72} rx={6}
          fill={!shown ? '#f4f1ea' : v >= 0 ? `rgba(242,107,29,${0.15 + 0.85 * a})` : `rgba(45,127,249,${0.15 + 0.85 * a})`} />;
      }))}
      <g opacity={ap(t, L[2] + 0.2)}><Tag x={840} y={575} text="A CNN LEARNS ITS OWN FILTERS: EDGES · CURVES · LOOPS" bg={PINK} s={22} /></g>
    </g>
  );
};

// ---------------- L29 final boss ----------------
export const L29: React.FC<SP> = ({t, L, sim, talk}) => {
  const img: number[][] = sim?.img ?? [];
  const prob: number[] = sim?.prob ?? Array(10).fill(0.1);
  const go = ap(t, L[1] + 0.5, 2.2);
  const ans = ap(t, L[2] - 0.1);
  const win = prob.indexOf(Math.max(...prob));
  const ys = (n: number, h: number) => Array.from({length: n}, (_, i) => 60 + (i + 0.5) * (h / n));
  const inY = ys(8, 480), hidY = ys(8, 480), outY = ys(10, 480);
  return (
    <g>
      <Digit img={img} x={40} y={200} cell={26} />
      <T x={144} y={430} s={20} c={DIM}>never seen before</T>
      {inY.map((y1, i) => hidY.map((y2, j) => <line key={`${i}-${j}`} x1={360} y1={y1} x2={640} y2={y2} stroke={PINK} strokeWidth={1.5} opacity={0.12 + 0.4 * go * ((i + j) % 3 === 0 ? 1 : 0.3)} />))}
      {hidY.map((y1, i) => outY.map((y2, j) => <line key={`${i}-${j}`} x1={640} y1={y1} x2={920} y2={y2} stroke={PINK} strokeWidth={1.5} opacity={j === win ? 0.15 + 0.7 * ans : 0.1} />))}
      {inY.map((y, i) => <circle key={i} cx={360} cy={y} r={14} fill={go > (i / 8) ? PINK : '#eee'} stroke={INK} strokeWidth={2} />)}
      {hidY.map((y, i) => <circle key={i} cx={640} cy={y} r={16} fill={go > 0.5 + i / 16 ? PINK : '#eee'} stroke={INK} strokeWidth={2} />)}
      <T x={360} y={572} s={18} c={DIM}>64 pixels</T><T x={640} y={572} s={18} c={DIM}>32 neurons</T>
      {outY.map((y, d) => {
        const p = prob[d] * ans;
        return <g key={d}>
          <circle cx={920} cy={y} r={18} fill={d === win && ans > 0.5 ? PINK : '#eee'} stroke={INK} strokeWidth={2} />
          <T x={970} y={y + 1} s={24} w={900}>{d}</T>
          <rect x={1000} y={y - 14} width={Math.max(2, p * 420)} height={28} rx={6} fill={d === win ? PINK : '#cfd6e2'} />
          {d === win ? <T x={1010 + p * 420 + 10} y={y + 1} s={22} w={900} a="start" c={PINK} o={ans}>{Math.round(prob[d] * 100)}%</T> : null}
        </g>;
      })}
      <g opacity={ap(t, L[2] + 1.0)}>
        <Tag x={1300} y={30} text={`IT SAYS: ${win}!`} bg={PINK} s={30} />
      </g>
      <Bit x={1590} y={470} s={1.1} t={t} talk={talk} mood={ans > 0.5 ? 'wow' : 'think'} />
    </g>
  );
};

// ---------------- OUTRO ----------------
export const Outro: React.FC<SP> = ({t, L, talk}) => {
  const order = ['A', 'B', 'C', 'D', 'E', 'F'];
  return (
    <g>
      {Array.from({length: 30}, (_, i) => {
        const wd = WORLD_OF(i);
        const col = W[wd][2];
        const row = Math.floor(i / 5), c = i % 5;
        const k = ap(t, 0.2 + i * 0.09, 0.3);
        return <g key={i} opacity={0.25 + 0.75 * k}>
          <rect x={200 + c * 92} y={530 - row * 86} width={84} height={78} rx={10} fill={k > 0.5 ? col : '#e9e4da'} stroke={INK} strokeWidth={2} />
          <T x={242 + c * 92} y={570 - row * 86} s={24} w={900} c="#fff">{i}</T>
        </g>;
      })}
      <Bit x={430} y={-10 + Math.sin(t * 2) * 4} s={1.3} t={t} talk={talk} mood="happy" />
      <g opacity={ap(t, L[1] - 0.3)}>
        <T x={1150} y={200} s={84} w={900}>COMPUTER</T>
        <T x={1150} y={300} s={84} w={900} c={RED}>FROM SCRATCH</T>
        <T x={1150} y={400} s={34} w={800} c={DIM}>30 levels · Ramadan</T>
        <g transform="translate(860 470)">{order.map((k, i) => <text key={k} x={i * 58} y={20} fontSize={40} textAnchor="middle">{W[k][1]}</text>)}</g>
      </g>
      <g opacity={vis(t, 0.3, L[1] - 0.3)}>
        <T x={1150} y={180} s={40} w={800} c={DIM}>sand → spark → machine → mind</T>
        <T x={1150} y={300} s={56} w={900}>every layer:</T>
        <T x={1150} y={380} s={56} w={900} c={RED}>a box you understand</T>
      </g>
    </g>
  );
};
