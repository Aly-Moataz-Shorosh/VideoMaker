import React from 'react';
import {Img} from 'remotion';
import {Bub, C, Col, Spray, ap, back, blinkAt, img, jit, lin, rnd, step12, useT, wave} from './kit';
import {AlyBust, AlyFull, YoussefBust, YoussefFull} from './people';
import {PaperBoat} from './song';

/** the real page of the PDF, small, top right: real next to drawn */
export const RealPage: React.FC<{n: number; at: number; out: number}> = ({n, at, out}) => {
  const T = useT(); const p = ap(T, at, 0.45), q = lin(T, out - 0.2, out); if (T < at || T >= out) return null;
  return (<div style={{position: 'absolute', right: 56, top: 196, width: 214, transform: `translate(${(1 - p) * 340 + q * 340}px, 0) rotate(${3 + (1 - p) * 14}deg)`}}>
    <div style={{background: '#fff', padding: 8, borderRadius: 12, boxShadow: '0 18px 44px rgba(5,4,54,.55)'}}><Img src={img(`pdf/p${String(n).padStart(2, '0')}.jpg`)} style={{width: 198, display: 'block', borderRadius: 6}} /></div>
    <div dir="rtl" style={{marginTop: 10, textAlign: 'center', fontFamily: 'Cairo', fontWeight: 800, fontSize: 27, color: '#fff', textShadow: '0 2px 10px rgba(5,4,54,.9)'}}>الصفحة الحقيقية</div>
  </div>);
};

/** 127.3 : who Youssef is + where to follow. Shrinks to a strip that stays while the story starts. */
export const FollowCard: React.FC<{at: number; out: number}> = ({at, out}) => {
  const T = useT(), t = step12(T); const p = back(T, at, 0.42), q = lin(T, out - 0.2, out); if (T < at || T >= out) return null;
  const press = T > at + 1.0 && T < at + 1.14, done = T >= at + 1.14;
  const row = (src: string, txt: string, a: number) => { const k = ap(T, a, 0.3); return <div style={{display: 'flex', alignItems: 'center', gap: 16, opacity: k, transform: `translateX(${(1 - k) * 50}px)`}}><Img src={img(src)} style={{width: 52, height: 52, objectFit: 'contain'}} /><span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 37, color: C.navy}}>{txt}</span></div>; };
  return (<>
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0, opacity: 1 - q}}>
      <rect width={1080} height={1920} fill={C.royal} /><Spray c="navy" x={-100} y={-100} w={1280} h={900} dir="t" /><Spray c="peach" x={-160} y={100} w={1400} kind="rad" /><Spray c="cream" x={140} y={330} w={800} kind="rad" />
      {Array.from({length: 18}, (_, i) => { if (i > 10 && i < 17) return null; const a = (i / 18) * 6.283 + t * 0.12; return <path key={i} d={`M${540 + Math.cos(a) * 400} ${720 + Math.sin(a) * 400} L${540 + Math.cos(a) * 560} ${720 + Math.sin(a) * 560}`} stroke={C.cream} strokeWidth={9} strokeLinecap="round" opacity={0.7} />; })}
      <g transform={`translate(540 ${770 + (1 - p) * 500}) scale(1.85)`}><YoussefBust mood="smile" blink={blinkAt(t, 1.1)} look={[0, 0]} tilt={Math.sin(t * 2) * 2} /></g>
      <Spray c="navy" x={-100} y={1180} w={1280} h={800} />
    </svg>
    <div style={{position: 'absolute', left: 90, width: 900, top: 1230, transform: `translateY(${(1 - p) * 320 + q * 300}px) scale(${press ? 0.985 : 1})`, background: '#fff', borderRadius: 40, padding: '34px 40px', boxSizing: 'border-box', boxShadow: '0 30px 70px rgba(5,4,54,.5)', display: 'flex', gap: 34, alignItems: 'center', opacity: 1 - q}}>
      <Img src={img('ig_pic.jpg')} style={{width: 210, height: 210, borderRadius: 999, objectFit: 'cover', border: `8px solid ${C.peach}`, flex: 'none'}} />
      <div style={{display: 'flex', flexDirection: 'column', gap: 16}}>
        {row('instagram.svg', '@youssef.fathy.ai', at + 0.2)}{row('youtube-icon.svg', '@YoussefFathyAI', at + 0.4)}
        <div style={{alignSelf: 'flex-start', background: done ? C.teal : C.blue, color: '#fff', borderRadius: 22, padding: '8px 46px', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40, transform: `scale(${press ? 0.9 : 1})`}}>{done ? 'Following ✓' : 'Follow'}</div>
      </div>
    </div></>);
};
export const FollowStrip: React.FC<{at: number; out: number}> = ({at, out}) => {
  const T = useT(); const p = ap(T, at, 0.4), q = lin(T, out - 0.25, out); if (T < at || T >= out) return null;
  return (<div style={{position: 'absolute', left: 540, top: 1500, transform: `translate(-50%, ${(1 - p) * 120 + q * 120}px)`, opacity: p * (1 - q), background: 'rgba(255,255,255,.96)', borderRadius: 999, padding: '10px 34px 10px 12px', display: 'flex', alignItems: 'center', gap: 18, whiteSpace: 'nowrap', boxShadow: '0 14px 34px rgba(5,4,54,.45)'}}>
    <Img src={img('ig_pic.jpg')} style={{width: 78, height: 78, borderRadius: 99, objectFit: 'cover'}} /><span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 34, color: C.navy}}>Follow @youssef.fathy.ai</span></div>);
};

const LAUGH = (s: number) => <g transform={`scale(${s})`}><circle r={60} fill={C.amber} /><Spray d="M-60 0 a60 60 0 1 0 120 0 a60 60 0 1 0 -120 0Z" c="coral" x={-60} y={-20} w={120} h={82} o={0.8} /><path d="M-36 -10 Q-24 -26 -10 -10 M10 -10 Q24 -26 36 -10" stroke={C.deep} strokeWidth={8} fill="none" strokeLinecap="round" /><path d="M-32 8 L32 8 Q28 42 0 42 Q-28 42 -32 8Z" fill={C.deep} /><path d="M-48 2 Q-62 22 -50 30 Q-38 24 -48 2Z M48 2 Q62 22 50 30 Q38 24 48 2Z" fill={C.sky} /></g>;
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');
const Big: React.FC<{x: number; y: number; n: string; s?: number; c?: string}> = ({x, y, n, s = 190, c = C.cream}) => <text x={x} y={y} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={s} fill={c} style={{letterSpacing: -4}}>{n}</text>;

/** 129.2-143.5 one shot: the two banks and the first message, the browser sinks, Chrome comes up, then the camera dives through their numbers */
export const NileScene: React.FC = () => {
  const T = useT(), t = step12(T);
  const e = (a: number, b: number) => { const p = lin(T, a, b); return p * p * (3 - 2 * p); };
  const cam = 1500 * e(136.45, 137.5) + 1500 * e(138.95, 139.75) + 1500 * e(141.15, 141.9);
  const W = 1290; // water line
  const fold = ap(T, 129.9, 0.5), go = lin(T, 130.1, 131.6), ride = lin(T, 131.4, 134.2), sink = e(134.9, 136.1), up = back(T, 136.06, 0.45);
  const bx = 330 + 230 * go + 40 * Math.sin(ride * 5), by = W - 24 + Math.sin(t * 2.6) * 7 + sink * 520, br = Math.sin(t * 2) * 3 + sink * 38;
  const shade = ap(T, 136.45, 0.3);
  const cnt = fmt(13876 * ap(T, 137.3, 1.3)), hrs = Math.round(27 * ap(T, 139.42, 0.9)), lol = Math.round(711 * ap(T, 141.58, 0.7));
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
      <rect width={1080} height={1920} fill={C.navy} />
      <g transform={`translate(0 ${-cam.toFixed(1)})`}>
        {cam < 1900 && <g>
          <rect y={-200} width={1080} height={1500} fill={C.pink} /><Spray c="royal" x={-100} y={-260} w={1280} h={1150} dir="t" /><Spray c="royal" x={-100} y={-200} w={1280} h={900} dir="t" /><Spray c="peach" x={-100} y={560} w={1280} h={700} /><circle cx={540} cy={1040} r={190} fill={C.cream} /><Spray c="cream" x={110} y={610} w={860} kind="rad" o={0.9 - 0.5 * sink} />
          {/* city far away */}
          <g transform={`translate(0 ${W - 1240})`}><path d="M-20 1240 V1130 H60 V1090 H130 V1140 H190 V1060 Q215 1030 240 1060 V1140 H330 V1110 H400 V1160 H470 V1240Z M620 1240 V1150 H700 V1100 H760 V1150 H800 V1020 L815 980 L830 1020 V1150 H900 V1090 H980 V1140 H1100 V1240Z" fill={C.violet} /><Spray c="pink" x={-40} y={960} w={1160} h={280} dir="t" o={0.6} /></g>
          <path d={wave(W, 9, 90, t * 1.8, 2900)} fill={C.blue} /><Spray d={wave(W, 9, 90, t * 1.8, 2900)} c="cream" x={40} y={W - 480} w={1000} h={960} kind="rad" o={0.85} /><Spray c="navy" x={-60} y={W + 60} w={1200} h={1540} />
          {Array.from({length: 9}, (_, i) => { const w = 70 + i * 34 + 30 * rnd(i + Math.floor(t * 7), 2); return <rect key={i} x={540 - w / 2 + jit(t, i, 16)} y={W + 20 + i * 26} width={w} height={7} rx={4} fill={C.cream} opacity={0.7} />; })}
          {/* the first message becomes a boat with the browser on its sail */}
          <g opacity={1 - 0.75 * sink}><PaperBoat x={bx} y={by} s={0.6 + 0.95 * fold} rot={br} d={C.peach} e={C.coral}><image href={img('rm_globe.png')} x={-40} y={-100} width={80} height={81} /></PaperBoat></g>
          {sink > 0.1 && Array.from({length: 9}, (_, i) => { const p = ((T - 135) * 1.3 + i / 9) % 1; return T > 135 + i * 0.05 ? <circle key={i} cx={bx + (rnd(i, 4) - 0.5) * 190} cy={W + 420 - 420 * p} r={6 + rnd(i, 5) * 12} fill="none" stroke={C.cream} strokeWidth={5} opacity={(1 - p)} /> : null; })}
          <path d={wave(W + 44, 10, 100, -t * 1.5, 2900)} fill={C.royal} opacity={0.82} /><Spray c="navy" x={-60} y={W + 120} w={1200} h={1500} /><Spray c="navy" x={-60} y={W + 700} w={1200} h={930} /><Spray c="navy" x={-60} y={W + 1130} w={1200} h={500} />
          {/* hearts: he loved it */}
          {T > 131.4 && T < 134.6 && Array.from({length: 8}, (_, i) => { const p = lin(T, 131.5 + i * 0.28, 132.8 + i * 0.28); return p > 0 && p < 1 ? <path key={i} d="M0 14 C-34 -12 -18 -40 0 -20 C18 -40 34 -12 0 14Z" transform={`translate(${bx + (rnd(i, 1) - 0.5) * 150} ${W - 190 - 260 * p}) scale(${1.3 - 0.4 * p}) rotate(${jit(t, i, 12)})`} fill={i % 2 ? C.coral : C.peach} opacity={Math.min(1, (1 - p) * 3)} /> : null; })}
          {/* Chrome floats up as a buoy */}
          {T > 136.05 && <g transform={`translate(${560} ${W - 70 + (1 - up) * 260 + Math.sin(t * 3) * 6})`}><Spray c="cream" x={-210} y={-210} w={420} kind="rad" /><circle r={100} fill="#fff" /><image href={img('chrome.svg')} x={-84} y={-84} width={168} height={168} /></g>}
          {/* banks */}
          <path d={`M-60 ${W + 4} L250 ${W + 4} Q310 ${W + 30} 290 ${W + 110} L-60 ${W + 170}Z`} fill={C.navy} /><Spray d={`M-60 ${W + 4} L250 ${W + 4} Q310 ${W + 30} 290 ${W + 110} L-60 ${W + 170}Z`} c="violet" x={-60} y={W - 10} w={380} h={120} dir="t" />
          <path d={`M1140 ${W + 4} L820 ${W + 4} Q760 ${W + 30} 780 ${W + 110} L1140 ${W + 170}Z`} fill={C.navy} /><Spray d={`M1140 ${W + 4} L820 ${W + 4} Q760 ${W + 30} 780 ${W + 110} L1140 ${W + 170}Z`} c="violet" x={760} y={W - 10} w={380} h={120} dir="t" />
          <g transform={`translate(160 ${W + 14}) scale(1.14)`}><AlyFull mood={sink > 0.15 && up < 0.5 ? 'sad' : T < 131 ? 'talk' : 'smile'} mouth={0.3 + 0.3 * rnd(Math.floor(t * 8))} look={[1, 0]} blink={blinkAt(t)} armR={T < 131.3 ? 'M64 -312 L118 -290 L166 -322' : sink > 0.15 ? `M64 -312 L92 -380 L42 -446` : 'M64 -312 L104 -244 L92 -170'} /></g>
          <g transform={`translate(918 ${W + 14}) scale(1.14)`}><YoussefFull mood={sink > 0.15 ? 'calm' : 'smile'} look={[-1, 0.1]} blink={blinkAt(t, 1.4)} armL={T > 131 && T < 133.4 ? `M-58 -382 L-104 -420 L${-130 + Math.sin(t * 9) * 14} -490` : 'M-58 -382 L-84 -292 L-72 -212'} /></g>
        </g>}
        {/* no seam between one depth and the next */}
        <defs><linearGradient id="dn" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor={C.navy} stopOpacity="0" /><stop offset="1" stopColor={C.navy} /></linearGradient><linearGradient id="dp" x1="0" x2="0" y1="1" y2="0"><stop offset="0" stopColor={C.navy} stopOpacity="0" /><stop offset="1" stopColor={C.navy} /></linearGradient></defs>
        <rect y={2420} width={1080} height={484} fill="url(#dn)" />
        {/* 1: messages */}
        {cam > 300 && cam < 3000 && <g transform="translate(0 1500)">
          {Array.from({length: 74}, (_, i) => { const a = i * 2.4 + t * 0.35, r = 250 + (i % 9) * 46, x = 540 + Math.cos(a) * r * 1.02, y = 1000 + Math.sin(a) * r * 1.16; const aly = i % 2; const inR = Math.abs(x - 540) < 560 && Math.abs(y - 985) < 160; return inR ? null : <Bub key={i} x={x} y={y} w={120 + rnd(i, 1) * 70} h={58 + rnd(i, 2) * 22} c={aly ? C.sky : C.peach} sh={aly ? 'blue' : 'coral'} side={aly ? 'l' : 'r'} rot={Math.sin(a) * 12} s={ap(T, 136.9 + i * 0.012, 0.4)} lines={1 + (i % 2)} />; })}
          <Spray c="navy" x={60} y={760} w={960} h={480} kind="rad" o={0.9} /><Big x={540} y={1050} n={cnt} s={236} /></g>}
        {/* 2: voice notes */}
        {cam > 1700 && cam < 4500 && <g transform="translate(0 3000)">
          <Spray c="violet" x={-100} y={300} w={1280} kind="rad" o={0.85} />
          {[0, 1].map((k) => Array.from({length: 34}, (_, i) => { const h = 40 + 250 * Math.abs(Math.sin(i * 0.63 + t * (3 + k)) * Math.sin(i * 0.21 + t * 1.3 + k)) * ap(T, 139.2 + i * 0.015, 0.4); return <rect key={k + '-' + i} x={290 + i * 21.6} y={(k ? 1300 : 900) - h / 2} width={13} height={h} rx={8} fill={k ? C.peach : C.sky} opacity={0.95} />; }))}
          {[0, 1].map((k) => <g key={k} transform={`translate(160 ${k ? 1300 : 900})`}><circle r={104} fill={k ? C.royal : C.violet} /><clipPath id={'vn' + k}><circle r={104} /></clipPath><g clipPath={`url(#vn${k})`}><Spray c={k ? 'peach' : 'sky'} x={-104} y={-60} w={208} h={170} /><g transform="translate(0 4) scale(.6)">{k ? <YoussefBust mood="talk" mouth={0.2 + 0.7 * rnd(Math.floor(t * 9), 4)} look={[0.5, 0]} /> : <AlyBust mood="talk" mouth={0.2 + 0.7 * rnd(Math.floor(t * 9), 2)} look={[0.5, 0]} />}</g></g><circle r={104} fill="none" stroke={C.cream} strokeWidth={6} /></g>)}
</g>}
        {/* 3: laughs, both of them */}
        {cam > 3200 && <g transform="translate(0 4500)">
          <rect y={-60} width={1080} height={2140} fill={C.royal} /><Spray c="navy" x={-60} y={-70} w={1200} h={500} dir="t" /><Spray c="navy" x={-60} y={-70} w={1200} h={1080} dir="t" /><rect y={-400} width={1080} height={331} fill="url(#dn)" /><rect y={-70} width={1080} height={520} fill="url(#dp)" /><Spray c="peach" x={-100} y={560} w={1280} kind="rad" />

          {Array.from({length: 26}, (_, i) => { const a = 141.5 + i * 0.07, p = lin(T, a, a + 1.5); return p > 0 && p < 1 ? <g key={i} transform={`translate(${540 + (rnd(i, 1) - 0.5) * (300 + 1000 * p)} ${1280 - 440 * Math.sin(p * 2.6) * (0.5 + 0.55 * rnd(i, 2))}) rotate(${(rnd(i, 3) - 0.5) * 120 * p})`}>{LAUGH(0.55 + 0.6 * rnd(i, 4))}</g> : null; })}
          <g transform={`translate(290 ${1290 + Math.abs(Math.sin(t * 11)) * 16}) scale(1.02)`}><AlyBust mood="laugh" tilt={-7 + Math.sin(t * 11) * 4} /></g><g transform={`translate(800 ${1210 + Math.abs(Math.cos(t * 11)) * 16}) scale(1.02)`}><YoussefBust mood="laugh" tilt={7 + Math.cos(t * 11) * 4} /></g>
        </g>}
        <Spray c="navy" x={-60} y={4500 + 1560} w={1200} h={420} />
      </g>
      {/* the deep closes over us: words and the real page stay on clean water */}
      {shade > 0 && <><defs><linearGradient id="deepTop" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor={C.navy} /><stop offset=".78" stopColor={C.navy} /><stop offset="1" stopColor={C.navy} stopOpacity="0" /></linearGradient></defs><rect width={1080} height={760} fill="url(#deepTop)" opacity={shade} /></>}
      {cam > 2990 && cam < 3010 && <Big x={400} y={450} n={String(hrs)} s={270} />}{cam > 4490 && <Big x={400} y={450} n={String(lol)} s={240} />}
    </svg>);
};
/** date stamp, like a postmark */
export const Stamp: React.FC<{at: number; out: number; a: string; b: string; x: number; y: number}> = ({at, out, a, b, x, y}) => {
  const T = useT(); const p = lin(T, at, at + 0.16), q = lin(T, out - 0.2, out); if (T < at || T >= out) return null;
  return (<div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(-7deg) scale(${1.7 - 0.7 * p})`, opacity: p * (1 - q), border: `7px solid ${C.navy}`, borderRadius: 20, padding: '6px 30px 12px', textAlign: 'center', color: C.navy, fontFamily: 'Montserrat', fontWeight: 900, lineHeight: 1.1}}>
    <div style={{fontSize: 56}}>{a}</div><div style={{fontSize: 76}}>{b}</div></div>);
};
export type {Col};
