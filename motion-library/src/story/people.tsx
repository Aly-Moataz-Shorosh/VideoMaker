import React from 'react';
import {C, Spray} from './kit';

// Faces traced from face landmarks (work/lm.py): unit = face width 200, (0,0) between the ears.
export type Mood = 'smile' | 'talk' | 'calm' | 'sad' | 'laugh';
type HeadP = {mood?: Mood; blink?: boolean; look?: [number, number]; mouth?: number; rim?: 'l' | 'r'};

const Eye: React.FC<{x: number; y: number; w: number; blink?: boolean; look: [number, number]; sad?: boolean; laugh?: boolean}> = ({x, y, w, blink, look, laugh}) => {
  if (blink || laugh) return <path d={`M${x - w} ${y + (laugh ? 4 : 0)} Q${x} ${y + (laugh ? -13 : 9)} ${x + w} ${y + (laugh ? 4 : 0)}`} fill="none" stroke={C.deep} strokeWidth={5.5} strokeLinecap="round" />;
  return (<g>
    <path d={`M${x - w} ${y + 2} Q${x - w * 0.2} ${y - 13} ${x + w} ${y} Q${x} ${y + 11} ${x - w} ${y + 2}Z`} fill={C.cream} />
    <circle cx={x + look[0] * 5} cy={y - 1 + look[1] * 3} r={7.6} fill={C.deep} />
    <circle cx={x + look[0] * 5 + 2.4} cy={y - 3.6 + look[1] * 3} r={2.1} fill="#fff" />
    <path d={`M${x - w - 2} ${y + 2} Q${x - w * 0.2} ${y - 15} ${x + w + 2} ${y}`} fill="none" stroke={C.deep} strokeWidth={5} strokeLinecap="round" />
  </g>);
};

const Mouth: React.FC<{y: number; w: number; mood: Mood; open: number; lip: string}> = ({y, w, mood, open, lip}) => {
  if (mood === 'calm') return <path d={`M${-w} ${y} Q0 ${y + 7} ${w} ${y}`} stroke={lip} strokeWidth={8} fill="none" strokeLinecap="round" />;
  if (mood === 'sad') return <path d={`M${-w * 0.8} ${y + 6} Q0 ${y - 7} ${w * 0.8} ${y + 6}`} stroke={lip} strokeWidth={8} fill="none" strokeLinecap="round" />;
  if (mood === 'talk') { const h = 6 + open * 26; return (<g>
    <path d={`M${-w} ${y} Q0 ${y - 13} ${w} ${y} Q${w * 0.7} ${y + h + 8} 0 ${y + h + 10} Q${-w * 0.7} ${y + h + 8} ${-w} ${y}Z`} fill={lip} />
    <path d={`M${-w + 9} ${y + 1} Q0 ${y - 4} ${w - 9} ${y + 1} Q${w * 0.55} ${y + h} 0 ${y + h + 1} Q${-w * 0.55} ${y + h} ${-w + 9} ${y + 1}Z`} fill={C.deep} />
    <path d={`M${-w + 14} ${y + 1} Q0 ${y - 3} ${w - 14} ${y + 1} L${w - 18} ${y + 6} Q0 ${y + 8} ${-w + 18} ${y + 6}Z`} fill={C.cream} /></g>); }
  const b = mood === 'laugh' ? 34 : 22; // smile with teeth
  return (<g>
    <path d={`M${-w - 5} ${y - 5} Q0 ${y + 5} ${w + 5} ${y - 5} Q${w * 0.7} ${y + b + 5} 0 ${y + b + 6} Q${-w * 0.7} ${y + b + 5} ${-w - 5} ${y - 5}Z`} fill={lip} />
    <path d={`M${-w + 2} ${y} Q0 ${y + 8} ${w - 2} ${y} Q${w * 0.6} ${y + b - 2} 0 ${y + b - 1} Q${-w * 0.6} ${y + b - 2} ${-w + 2} ${y}Z`} fill={C.cream} />
    {mood === 'laugh' && <path d={`M${-w * 0.62} ${y + 18} Q0 ${y + 25} ${w * 0.62} ${y + 18} Q0 ${y + b + 6} ${-w * 0.62} ${y + 18}Z`} fill={C.deep} />}
  </g>);
};

const A_SKULL = 'M-108 8 C-114 -58 -104 -118 -64 -148 C-36 -168 36 -168 64 -148 C104 -118 114 -58 108 8 C109 56 98 96 70 124 C46 146 22 150 0 150 C-22 150 -46 146 -70 124 C-98 96 -109 56 -108 8Z';
const A_HAIR = 'M-111 20 C-120 -60 -110 -122 -66 -154 C-36 -175 36 -175 66 -154 C110 -122 120 -60 111 20 L102 6 C104 -26 101 -58 92 -86 C86 -106 78 -118 66 -126 C60 -138 40 -147 20 -149 C8 -151 -8 -151 -20 -149 C-40 -147 -60 -138 -66 -126 C-78 -118 -86 -106 -92 -86 C-101 -58 -104 -26 -102 6Z';
const A_BEARD = 'M-111 0 C-113 54 -102 98 -73 128 C-48 151 -22 156 0 156 C22 156 48 151 73 128 C102 98 113 54 111 0 L103 8 C102 40 94 62 76 74 C62 82 52 70 46 50 C40 34 16 31 0 37 C-16 31 -40 34 -46 50 C-52 70 -62 82 -76 74 C-94 62 -102 40 -103 8Z';

export const AlyHead: React.FC<HeadP> = ({mood = 'smile', blink, look = [0, 0], mouth = 0.5, rim = 'r'}) => (
  <g>
    <path d="M-106 -22 C-129 -30 -131 24 -106 32Z" fill={C.skinA} /><path d="M106 -22 C129 -30 131 24 106 32Z" fill={C.skinA} />
    <Spray d="M-106 -22 C-129 -30 -131 24 -106 32Z" c="coral" x={-136} y={-50} w={60} h={110} dir="l" />
    <path d={A_SKULL} fill={C.skinA} />
    {/* light comes from one side: far half sinks into coral, a light triangle stays on the cheek */}
    <Spray d={A_SKULL} c="coral" x={-150} y={-190} w={190} h={370} dir="l" o={0.85} />
    <Spray d={A_SKULL} c="cream" x={-6} y={-170} w={130} h={130} kind="rad" o={0.8} />
    <path d="M-88 -12 L-34 6 L-64 52Z" fill={C.skinA} opacity={0.8} />
    {/* stubble on the cheeks, then the beard itself */}
    <Spray d={A_SKULL} c="navy" x={-130} y={6} w={260} h={150} o={0.5} />
    <path d={A_HAIR} fill={C.deep} />
    <Spray d={A_HAIR} c="royal" x={10} y={-200} w={130} h={180} kind="rad" o={0.8} />
    <path d={A_BEARD} fill={C.deep} />
    <Spray d={A_BEARD} c="royal" x={30} y={40} w={110} h={130} kind="rad" o={0.75} />
    <path d="M-22 100 Q0 92 22 100" stroke={C.skinA} strokeWidth={5} opacity={0.35} fill="none" strokeLinecap="round" />
    {/* nose */}
    <path d="M-4 -44 C-8 -20 -12 -4 -27 12 C-24 24 -10 22 0 25 C10 22 24 24 27 12 C24 4 18 6 14 -2Z" fill={C.skinA} />
    <path d="M-4 -44 C-8 -20 -12 -4 -27 12 C-24 24 -10 22 0 25 L-1 8Z" fill={C.coral} opacity={0.62} />
    <path d="M-17 19 Q-10 14 -5 20 M5 20 Q10 14 17 19" stroke={C.deep} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.75} />
    <Mouth y={58} w={33} mood={mood} open={mouth} lip="#C8413E" />
    {/* brows: thick, close */}
    <g transform={mood === 'sad' ? 'translate(0 -2)' : undefined}>
      <path d={mood === 'sad' ? 'M-84 -58 C-66 -78 -40 -86 -18 -90 L-20 -76 C-42 -72 -62 -68 -80 -54Z' : 'M-84 -62 C-70 -84 -42 -90 -17 -82 L-18 -67 C-42 -75 -64 -72 -80 -56Z'} fill={C.deep} />
      <path d={mood === 'sad' ? 'M84 -58 C66 -78 40 -86 18 -90 L20 -76 C42 -72 62 -68 80 -54Z' : 'M84 -62 C70 -84 42 -90 17 -82 L18 -67 C42 -75 64 -72 80 -56Z'} fill={C.deep} />
    </g>
    <Eye x={-47} y={-42} w={19} blink={blink} look={look} laugh={mood === 'laugh'} /><Eye x={47} y={-42} w={19} blink={blink} look={look} laugh={mood === 'laugh'} />
    <path d="M-64 -28 Q-48 -20 -33 -27 M64 -28 Q48 -20 33 -27" stroke={C.coral} strokeWidth={3} fill="none" opacity={0.6} strokeLinecap="round" />
    <path d="M114 -14 C120 -66 110 -120 68 -152 C54 -163 36 -169 22 -170" fill="none" stroke={C.cream} strokeWidth={4} strokeLinecap="round" transform={rim === 'l' ? 'scale(-1 1)' : undefined} />
  </g>);

const Y_SKULL = 'M-98 -20 C-100 -90 -84 -128 -46 -140 C-20 -148 20 -148 46 -140 C84 -128 100 -90 98 -20 C97 30 90 66 72 104 C56 138 30 160 0 160 C-30 160 -56 138 -72 104 C-90 66 -97 30 -98 -20Z';
const Y_HAIR = 'M-100 -18 C-108 -50 -110 -96 -98 -120 C-104 -140 -84 -152 -74 -150 C-70 -170 -46 -176 -34 -168 C-24 -186 2 -186 12 -174 C28 -184 50 -178 56 -164 C74 -168 90 -154 90 -140 C106 -128 108 -70 100 -18 L91 -30 C91 -62 88 -84 78 -100 C64 -92 56 -104 46 -100 C34 -92 24 -104 10 -100 C-4 -94 -14 -106 -28 -100 C-40 -94 -52 -106 -64 -98 C-76 -94 -90 -70 -91 -30Z';

export const YoussefHead: React.FC<HeadP> = ({mood = 'smile', blink, look = [0, 0], mouth = 0.5, rim = 'l'}) => (
  <g>
    <path d="M-97 -30 C-121 -36 -121 22 -95 28Z" fill={C.skinY} /><path d="M97 -30 C121 -36 121 22 95 28Z" fill={C.skinY} />
    <Spray d="M97 -30 C121 -36 121 22 95 28Z" c="coral" x={76} y={-60} w={60} h={110} dir="r" o={0.8} />
    <path d={Y_SKULL} fill={C.skinY} />
    <Spray d={Y_SKULL} c="coral" x={-20} y={-180} w={150} h={370} dir="r" o={0.8} />
    <path d="M84 -8 L34 12 L58 56Z" fill={C.skinY} opacity={0.8} />
    {/* shaved beard: only a light shade on the jaw */}
    <Spray d={Y_SKULL} c="navy" x={-120} y={56} w={240} h={150} o={0.3} />
    <path d={Y_HAIR} fill={C.deep} />
    <Spray d={Y_HAIR} c="blue" x={-130} y={-210} w={140} h={150} kind="rad" o={0.7} />
    <path d="M-66 -146 q10 -12 22 -2 M-22 -158 q12 -12 24 0 M28 -156 q12 -10 22 4 M-84 -116 q8 -10 18 -4 M58 -136 q12 -6 18 6" stroke={C.royal} strokeWidth={5} fill="none" strokeLinecap="round" />
    {/* nose: long, straight */}
    <path d="M6 -40 C10 -10 12 10 27 30 C22 42 10 40 0 43 C-10 40 -22 42 -27 30 C-22 20 -16 18 -12 8Z" fill={C.skinY} />
    <path d="M6 -40 C10 -10 12 10 27 30 C22 42 10 40 0 43 L2 22Z" fill={C.coral} opacity={0.55} />
    <path d="M-17 37 Q-10 32 -5 38 M5 38 Q10 32 17 37" stroke={C.deep} strokeWidth={3.6} fill="none" strokeLinecap="round" opacity={0.65} />
    <Mouth y={78} w={34} mood={mood} open={mouth} lip="#D4504C" />
    <path d="M-86 -54 C-72 -74 -44 -76 -20 -70 L-20 -55 C-44 -63 -66 -62 -82 -48Z" fill={C.deep} /><path d="M86 -54 C72 -74 44 -76 20 -70 L20 -55 C44 -63 66 -62 82 -48Z" fill={C.deep} />
    <Eye x={-46} y={-30} w={18} blink={blink} look={look} laugh={mood === 'laugh'} /><Eye x={46} y={-30} w={18} blink={blink} look={look} laugh={mood === 'laugh'} />
    {/* glasses: dark upper frame, thin lower rim */}
    <g fill="none" strokeLinejoin="round" strokeLinecap="round">
      <path d="M-86 -46 L-12 -44 C-12 -18 -18 -4 -30 -3 L-66 -4 C-80 -6 -86 -22 -86 -46Z M86 -46 L12 -44 C12 -18 18 -4 30 -3 L66 -4 C80 -6 86 -22 86 -46Z" stroke={C.navy} strokeWidth={3.4} fill="rgba(124,203,255,0.16)" />
      <path d="M-98 -40 L-88 -47 L-12 -45 Q0 -36 12 -45 L88 -47 L98 -40" stroke={C.deep} strokeWidth={8} />
      <path d="M-72 -12 L-56 -38 M28 -12 L44 -38" stroke="#fff" strokeWidth={4} opacity={0.55} />
    </g>
    <path d="M101 -30 C106 -70 106 -112 95 -128" fill="none" stroke={C.cream} strokeWidth={4} strokeLinecap="round" transform={rim === 'l' ? 'scale(-1 1)' : undefined} />
  </g>);

// ---- bust (camera close) ----
const A_BODY = 'M-330 560 C-330 360 -300 260 -200 222 C-140 200 -96 190 -66 168 L66 168 C96 190 140 200 200 222 C300 260 330 360 330 560Z';
export const AlyBust: React.FC<HeadP & {tilt?: number}> = ({tilt = 0, ...p}) => (
  <g>
    <path d="M-62 96 L-66 200 L0 250 L66 200 L62 96Z" fill={C.skinA} /><Spray d="M-62 96 L-66 200 L0 250 L66 200 L62 96Z" c="navy" x={-100} y={110} w={200} h={150} dir="t" o={0.9} />
    <path d={A_BODY} fill="#1F6CA6" /><Spray d={A_BODY} c="navy" x={-340} y={140} w={380} h={440} dir="l" /><Spray d={A_BODY} c="sky" x={110} y={170} w={280} h={300} kind="rad" o={0.65} />
    {/* polo collar + zip + his small mic */}
    <path d="M-72 158 L-126 206 L-104 262 L0 250Z" fill="#2C86C4" /><path d="M72 158 L126 206 L104 262 L0 250Z" fill="#2C86C4" />
    <Spray d="M-72 158 L-126 206 L-104 262 L0 250Z" c="navy" x={-140} y={140} w={150} h={140} dir="l" />
    <path d="M0 250 L0 430" stroke={C.deep} strokeWidth={7} /><rect x={-6} y={424} width={12} height={34} rx={5} fill={C.deep} />
    <rect x={-58} y={236} width={34} height={50} rx={10} fill={C.deep} /><circle cx={-41} cy={252} r={5} fill={C.teal} />
    <g transform={`rotate(${tilt} 0 130)`}><AlyHead {...p} /></g>
  </g>);

const Y_BODY = 'M-340 620 C-340 400 -310 290 -206 250 C-140 226 -96 214 -62 190 L62 190 C96 214 140 226 206 250 C310 290 340 400 340 620Z';
export const YoussefBust: React.FC<HeadP & {tilt?: number}> = ({tilt = 0, ...p}) => (
  <g>
    <path d="M-112 196 C-110 150 -70 140 0 140 C70 140 110 150 112 196 L70 300 L-70 300Z" fill="#B98B74" />
    <path d={Y_BODY} fill="#E9C6A2" /><Spray d={Y_BODY} c="coral" x={-60} y={170} w={420} h={480} dir="r" o={0.75} /><Spray d={Y_BODY} c="cream" x={-380} y={190} w={280} h={320} kind="rad" />
    <path d="M-76 196 L76 196 L60 300 L0 334 L-60 300Z" fill={C.deep} />
    <path d="M-54 100 L-58 206 Q0 262 58 206 L54 100Z" fill={C.skinY} /><Spray d="M-54 100 L-58 206 Q0 262 58 206 L54 100Z" c="coral" x={-90} y={130} w={180} h={130} dir="t" o={0.95} />
    <path d="M-120 208 C-100 180 -78 180 -62 186 L0 286 L-20 340 C-70 310 -110 262 -120 208Z" fill="#F3D6B6" /><path d="M120 208 C100 180 78 180 62 186 L0 286 L20 340 C70 310 110 262 120 208Z" fill="#D9A987" />
    <path d="M0 300 L0 600" stroke={C.deep} strokeWidth={4} opacity={0.6} /><path d="M-28 320 L-34 420 M28 320 L34 400" stroke={C.cream} strokeWidth={7} strokeLinecap="round" />
    <g transform={`rotate(${tilt} 0 130)`}><YoussefHead {...p} /></g>
  </g>);

// ---- full figure, feet at (0,0). Aly = 1.00, Youssef = 1.13 tall (about 20 cm) ----
const limb = (pts: string, w: number, c: string, k?: string) => <path key={k} d={pts} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" />;
export const AlyFull: React.FC<HeadP & {armL?: string; armR?: string}> = ({armL = 'M-64 -312 L-100 -236 L-86 -166', armR = 'M64 -312 L100 -236 L86 -166', ...p}) => (
  <g>
    {limb('M-26 -170 L-30 -84 L-32 -14', 44, '#14124F')}{limb('M26 -170 L30 -84 L32 -14', 44, '#1C1A6E')}
    <path d="M-58 4 L-56 -16 L-14 -16 L-14 4Z M58 4 L56 -16 L14 -16 L14 4Z" fill={C.cream} />
    {limb(armL, 32, '#17527F')}
    <path d="M-78 -330 C-60 -356 60 -356 78 -330 C92 -280 86 -220 74 -152 L-74 -152 C-86 -220 -92 -280 -78 -330Z" fill="#1F6CA6" />
    <Spray d="M-78 -330 C-60 -356 60 -356 78 -330 C92 -280 86 -220 74 -152 L-74 -152 C-86 -220 -92 -280 -78 -330Z" c="navy" x={-84} y={-380} w={110} h={240} dir="l" />
    {limb(armR, 32, '#2C86C4')}
    <circle cx={Number(armL.split(/[ L]+/).slice(-2)[0])} cy={Number(armL.split(/[ L]+/).slice(-1)[0]) + 8} r={14} fill={C.skinA} /><circle cx={Number(armR.split(/[ L]+/).slice(-2)[0])} cy={Number(armR.split(/[ L]+/).slice(-1)[0]) + 8} r={14} fill={C.skinA} />
    <path d="M-20 -372 L-22 -340 L0 -326 L22 -340 L20 -372Z" fill={C.coral} /><path d="M0 -334 L0 -270" stroke={C.deep} strokeWidth={4} />
    <g transform="translate(0 -418) scale(0.43)"><AlyHead {...p} /></g>
  </g>);
export const YoussefFull: React.FC<HeadP & {armL?: string; armR?: string}> = ({armL = 'M-58 -382 L-84 -292 L-72 -212', armR = 'M58 -382 L84 -292 L72 -212', ...p}) => (
  <g>
    {limb('M-24 -216 L-28 -108 L-30 -14', 42, '#2B3570')}{limb('M24 -216 L28 -108 L30 -14', 42, '#222B60')}
    <path d="M-56 4 L-54 -16 L-12 -16 L-12 4Z M56 4 L54 -16 L12 -16 L12 4Z" fill={C.cream} />
    {limb(armR, 31, '#CF9F7E')}
    <path d="M-72 -392 C-54 -420 54 -420 72 -392 C80 -330 70 -270 62 -200 L-62 -200 C-70 -270 -80 -330 -72 -392Z" fill="#E9C6A2" />
    <Spray d="M-72 -392 C-54 -420 54 -420 72 -392 C80 -330 70 -270 62 -200 L-62 -200 C-70 -270 -80 -330 -72 -392Z" c="coral" x={-30} y={-440} w={120} h={260} dir="r" o={0.8} />
    {limb(armL, 31, '#F3D6B6')}
    <circle cx={Number(armL.split(/[ L]+/).slice(-2)[0])} cy={Number(armL.split(/[ L]+/).slice(-1)[0]) + 8} r={14} fill={C.skinY} /><circle cx={Number(armR.split(/[ L]+/).slice(-2)[0])} cy={Number(armR.split(/[ L]+/).slice(-1)[0]) + 8} r={14} fill={C.skinY} />
    <path d="M-18 -438 L-20 -404 L0 -388 L20 -404 L18 -438Z" fill={C.coral} /><path d="M-40 -410 L0 -376 L40 -410 L26 -366 L-26 -366Z" fill="#F3D6B6" />
    <g transform="translate(0 -484) scale(0.41)"><YoussefHead {...p} /></g>
  </g>);
