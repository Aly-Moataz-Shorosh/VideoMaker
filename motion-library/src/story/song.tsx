import React from 'react';
import {OffthreadVideo, Sequence} from 'remotion';
import {Bub, C, Spray, ap, blinkAt, img, jit, lin, rnd, step12, useT, wave} from './kit';
import {AlyFull} from './people';

const boat = (c: string, d: string, e: string) => <g><path d="M0 -120 L-74 -8 L0 -20Z" fill={c} /><path d="M0 -120 L74 -8 L0 -20Z" fill={d} /><path d="M-150 -24 L-74 -8 L0 -22 L74 -8 L150 -24 L96 56 L-96 56Z" fill={c} /><path d="M0 -22 L74 -8 L150 -24 L96 56 L0 56Z" fill={d} /><path d="M-150 -24 L-74 -8 L0 -22 L74 -8 L150 -24" stroke={e} strokeWidth={4} fill="none" opacity={0.5} /></g>;
export const PaperBoat: React.FC<{x: number; y: number; s?: number; rot?: number; c?: string; d?: string; e?: string; children?: React.ReactNode}> = ({x, y, s = 1, rot = 0, c = C.cream, d = C.pink, e = C.violet, children}) =>
  <g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(1)}) scale(${s})`}>{boat(c, d, e)}{children}</g>;
export const note = (c: string) => <path d="M-14 26 a16 12 0 1 1 -4 -10 L-18 -50 L34 -62 L34 14 a16 12 0 1 1 -8 -11 L26 -34 L-10 -26 L-10 22Z" fill={c} />;

// song time: 0 = «عيشوا» ; slow motion of him first, then the tide covers him and opens the farewell pier
const SUN = {x: 620, y: 1010};
export const SongScene: React.FC<{from: number; dur: number}> = ({from, dur}) => {
  const T = useT(), t = step12(T);
  const rise = lin(T, 2.35, 3.35), tide = 2050 - 2250 * rise * rise * (3 - 2 * rise), z = 1 + 0.10 * lin(T, 2.6, 10.4), end = lin(T, 9.7, 10.44);
  const boatX = 560 + 160 * lin(T, 3.2, 10.4), boatY = 1290 - 250 * ap(T, 3.2, 7), bs = 1 - 0.72 * lin(T, 3.2, 10);
  const L = 1 - 0.55 * end;
  return (<>
    {T < 3.5 && <Sequence from={from} durationInFrames={Math.min(dur, 110)}><OffthreadVideo src={img('slow.mp4')} muted style={{width: 1080, height: 1920, filter: 'saturate(.6) brightness(.92) contrast(1.06)', transform: `scale(${1.04 + 0.05 * lin(T, 0, 3.4)})`}} /></Sequence>}
    {T < 3.5 && <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse 70% 48% at 52% 42%, rgba(5,4,54,0) 30%, rgba(5,4,54,${0.4 + 0.4 * ap(T, 0, 1)}) 92%), linear-gradient(180deg, rgba(11,10,82,.28), rgba(11,10,82,.22) 50%, rgba(5,4,54,.72))`}} />}
    {T > 2.3 && <div style={{position: 'absolute', inset: 0, clipPath: rise < 1 ? `path('${wave(tide, 34, 130, t * 5)}')` : undefined}}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}>
        <g transform={`translate(540 1100) scale(${z}) translate(-540 -1100)`}>
          <rect x={-60} y={-60} width={1200} height={2040} fill={C.violet} /><Spray c="navy" x={-100} y={-100} w={1280} h={1050} dir="t" /><Spray c="peach" x={-100} y={620} w={1280} h={440} /><Spray c="cream" x={SUN.x - 420} y={SUN.y - 420} w={840} kind="rad" o={L} />
          {Array.from({length: 30}, (_, i) => <circle key={i} cx={rnd(i, 1) * 1080} cy={rnd(i, 2) * 620} r={1.6 + rnd(i, 3) * 3} fill={C.cream} opacity={0.25 + 0.6 * rnd(i + Math.floor(t * 5), 4)} />)}
          {/* echo: rings of light from the sun on every «وه» */}
          {[8.55, 9.3, 10.02].map((a, i) => { const p = lin(T, a, a + 1.5); return p > 0 && p < 1 ? <circle key={i} cx={SUN.x} cy={SUN.y - 60} r={180 + 620 * p} fill="none" stroke={C.cream} strokeWidth={14 * (1 - p)} opacity={0.8 * (1 - p)} /> : null; })}
          <circle cx={SUN.x} cy={SUN.y + 60 * lin(T, 3, 10.4) - 40} r={190} fill={C.cream} /><Spray d={`M${SUN.x - 190} ${SUN.y - 40} a190 190 0 1 0 380 0 a190 190 0 1 0 -380 0Z`} c="peach" x={SUN.x - 190} y={SUN.y - 120} w={380} h={300} />
          {/* far hills */}
          <path d="M-60 1060 Q120 930 300 1030 Q380 1010 440 1060Z" fill={C.navy} opacity={0.75} /><Spray d="M-60 1060 Q120 930 300 1030 Q380 1010 440 1060Z" c="violet" x={-60} y={940} w={520} h={130} dir="t" />
          {/* sea */}
          <path d={wave(1056, 5, 60, t * 2)} fill={C.royal} /><Spray d={wave(1056, 5, 60, t * 2)} c="peach" x={SUN.x - 620} y={760} w={1240} h={640} kind="rad" o={0.9 * L} /><Spray d={wave(1056, 5, 60, t * 2)} c="peach" x={-100} y={1040} w={1280} h={420} dir="t" o={0.55 * L} />
          {Array.from({length: 15}, (_, i) => { const y = 1084 + i * i * 2.7, w = (120 + i * 22) * (0.6 + 0.6 * rnd(i + Math.floor(t * 8), 3)); return <rect key={i} x={SUN.x - w / 2 + jit(t, i, 14)} y={y} width={w} height={5 + i * 0.7} rx={5} fill={C.cream} opacity={0.75 * L} />; })}
          {/* birds = the tune */}
          {T > 6.35 && Array.from({length: 7}, (_, i) => { const p = lin(T, 6.4 + i * 0.22, 9.4 + i * 0.22); return p > 0 && p < 1 ? <g key={i} transform={`translate(${430 + i * 62 + Math.sin(p * 8 + i) * 46} ${1130 - 640 * p}) rotate(${Math.sin(t * 6 + i) * 14}) scale(${0.75 + 0.5 * rnd(i, 1)})`} opacity={Math.min(1, p * 8, (1 - p) * 4)}>{note(i % 2 ? C.cream : C.amber)}</g> : null; })}
          {/* the friend leaves */}
          <g opacity={1 - 0.9 * lin(T, 9.2, 10.3)}>
            <PaperBoat x={boatX} y={boatY + Math.sin(t * 2.4) * 5} s={1.25 * bs} rot={Math.sin(t * 1.8) * 3}>
              <g transform="translate(0 -16)"><path d="M-30 0 C-34 -70 -24 -104 0 -106 C24 -104 34 -70 30 0Z" fill={C.navy} /><circle cy={-134} r={27} fill={C.navy} /><path d={`M18 -88 L44 -${128 + Math.round(Math.sin(t * 9) * 8)} L${52 + Math.sin(t * 9) * 12} -176`} stroke={C.navy} strokeWidth={15} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d="M24 -150 Q32 -134 24 -118" stroke={C.peach} strokeWidth={5} fill="none" /></g>
            </PaperBoat></g>
          <path d={wave(1400, 12, 120, -t * 1.6)} fill={C.royal} opacity={0.9} /><Spray d={wave(1400, 12, 120, -t * 1.6)} c="navy" x={-60} y={1380} w={1200} h={600} />
          {/* what was said: a bubble that lands on the water and stays as a ring */}
          {T > 4.8 && [0, 1, 2].map((i) => { const a = 4.9 + i * 0.42, p = lin(T, a, a + 1.1), q = lin(T, a + 1.0, a + 2.6); const x0 = 360, x1 = 560 + i * 170; return <g key={i}>
            {p > 0 && q < 0.35 && <Bub x={x0 + (x1 - x0) * p} y={1130 - 210 * Math.sin(p * 3.14) + 360 * p} w={150} h={84} c={[C.cream, C.peach, C.sky][i]} sh={(['peach', 'coral', 'blue'] as const)[i]} lines={2} rot={-8 + p * 16} s={Math.min(1, p * 5) * (1 - q * 2.6)} />}
            {q > 0 && q < 1 && [0, 0.35].map((k) => <ellipse key={k} cx={x1} cy={1500} rx={Math.max(0, (q - k * 0.5)) * 230} ry={Math.max(0, (q - k * 0.5)) * 50} fill="none" stroke={C.cream} strokeWidth={6} opacity={1 - q} />)}</g>; })}
          {/* pier + him */}
          <path d="M-60 1530 L430 1530 L470 1580 L-60 1580Z" fill={C.navy} /><Spray d="M-60 1530 L430 1530 L470 1580 L-60 1580Z" c="peach" x={120} y={1500} w={360} h={90} dir="r" o={0.7} />
          {[60, 230, 400].map((x) => <g key={x}><rect x={x} y={1575} width={34} height={420} fill={C.deep} /><Spray c="coral" x={x + 14} y={1575} w={22} h={240} dir="r" o={0.6} /></g>)}
          <ellipse cx={240} cy={1536} rx={110} ry={14} fill={C.deep} opacity={0.7} />
          <g transform="translate(240 1534) scale(1.2)"><AlyFull mood="sad" look={[1, -0.2]} blink={blinkAt(t, 0.4) || (T > 7.6 && T < 7.9)} armR={T > 4 && T < 6.6 ? `M64 -312 L112 ${-330 + jit(t, 1, 5)} L${150 + Math.sin(t * 8) * 16} -410` : 'M64 -312 L98 -236 L84 -166'} /></g>
        </g>
        <Spray c="navy" x={-200} y={1500} w={1480} h={520} o={0.8} />
      </svg></div>}
    {T > 2.3 && rise < 1 && <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', inset: 0}}><path d={wave(tide, 34, 130, t * 5)} fill="none" stroke={C.cream} strokeWidth={14} /></svg>}
    <div style={{position: 'absolute', inset: 0, background: C.deep, opacity: 0.25 * (1 - ap(T, 0, 0.3)) + lin(T, 10.2, 10.46) * 0.9}} />
  </>);
};
