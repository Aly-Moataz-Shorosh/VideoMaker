import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence} from 'remotion';
import {Bub, C, Spray, ap, back, blinkAt, img, jit, lin, rnd, step12, useT} from './kit';
import {AlyFull} from './people';
import {PaperBoat} from './song';
import {BC, Big, Lock, PdfIcon, Person, Phone, Sky, Svg, Tile, ease, fmt} from './parts';

const Plane: React.FC<{x: number; y: number; s?: number; r?: number; c?: string}> = ({x, y, s = 1, r = 0, c = C.cream}) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}><path d="M-60 0 L60 -40 L20 50 L6 14Z" fill={c} /><path d="M6 14 L60 -40 L-6 22Z" fill={C.sky} /></g>);
const Heart: React.FC<{x: number; y: number; s?: number; c?: string; o?: number}> = ({x, y, s = 1, c = C.coral, o = 1}) => (
  <path d="M0 24 C-50 -14 -26 -56 0 -28 C26 -56 50 -14 0 24Z" transform={`translate(${x} ${y}) scale(${s})`} fill={c} opacity={o} />);
const Lines: React.FC<{x: number; y: number; n: number; w: number; c?: string}> = ({x, y, n, w, c = C.royal}) => (
  <g>{Array.from({length: n}, (_, i) => <rect key={i} x={x} y={y + i * 30} width={w * (0.55 + 0.45 * rnd(i, x))} height={14} rx={7} fill={c} opacity={0.5} />)}</g>);

/** 217.8-224.3 : write a comment, send me a private message, in a second the PDF of our story comes back */
export const CommentScene: React.FC = () => {
  const T = useT(), t = step12(T); const typed = lin(T, 219.9, 220.35), sent = T > 220.4, dm = ease(T, 221.0, 221.6), pdf = back(T, 222.6, 0.5), story = ap(T, 223.4, 0.4);
  return (<Svg>
    <Sky base={C.royal} glow="pink" gy={1000} stars={22} t={t} />
    <Phone id="cm" x={540} y={1180} s={0.95} h={860}>
      <rect width={460} height={110} fill={C.navy} /><circle cx={60} cy={60} r={30} fill={C.peach} /><rect x={110} y={44} width={180} height={18} rx={9} fill={C.cream} opacity={0.8} />
      {/* the reel playing */}
      <rect x={20} y={130} width={420} height={330} rx={24} fill={C.violet} /><Spray d="M20 130 L440 130 L440 460 L20 460Z" c="navy" x={20} y={130} w={420} h={330} o={0.7} />
      <path d="M200 255 L270 295 L200 335Z" fill={C.cream} opacity={sent ? 0.3 : 0.9} />
      {/* comments list */}
      {[0, 1].map((i) => <g key={i}><circle cx={50} cy={510 + i * 80} r={22} fill={[C.sky, C.pink][i]} /><Lines x={86} y={498 + i * 80} n={1} w={260} /></g>)}
      {sent && <g transform={`translate(0 ${-80 * ap(T, 220.4, 0.3)})`} opacity={ap(T, 220.4, 0.2)}><circle cx={50} cy={750} r={22} fill={C.amber} /><rect x={86} y={732} width={300} height={40} rx={20} fill={C.amber} /><text x={236} y={761} textAnchor="middle" fontSize={28}>✍️ 🤍</text></g>}
      {/* comment box */}
      <rect x={20} y={780} width={420} height={60} rx={30} fill="#fff" stroke={C.royal} strokeWidth={3} />
      {!sent && <rect x={44} y={800} width={320 * typed} height={20} rx={10} fill={C.navy} opacity={0.7} />}
      <circle cx={404} cy={810} r={24} fill={sent ? C.teal : C.royal} /><path d="M394 798 L418 810 L394 822Z" fill="#fff" />
    </Phone>
    {/* private message: a paper plane to his inbox */}
    {dm > 0 && dm < 1 && <Plane x={540 + 300 * dm} y={1120 - 560 * dm} s={1.1} r={-20} />}
    {T > 221.0 && <g transform={`translate(860 520) scale(${back(T, 221.0, 0.4)})`}><circle r={74} fill={C.cream} /><path d="M-40 -24 L40 -24 L40 26 L-40 26Z M-40 -24 L0 6 L40 -24" fill="none" stroke={C.royal} strokeWidth={9} strokeLinejoin="round" />
      {T > 221.6 && <g transform="translate(50 -50)"><circle r={24} fill={C.coral} /><text y={10} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={28} fill="#fff">1</text></g>}</g>}
    {/* a second: stopwatch */}
    {T > 221.8 && T < 223.0 && <g transform={`translate(220 560) scale(${back(T, 221.8, 0.35)})`}><circle r={70} fill={C.cream} /><rect x={-14} y={-96} width={28} height={22} rx={6} fill={C.cream} />
      <path d={`M0 0 L${Math.sin(lin(T, 221.8, 222.8) * 6.283) * 50} ${-Math.cos(lin(T, 221.8, 222.8) * 6.283) * 50}`} stroke={C.coral} strokeWidth={9} strokeLinecap="round" /><circle r={9} fill={C.navy} /></g>}
    {/* the PDF comes back */}
    {pdf > 0 && <g transform={`translate(${860 - 320 * ease(T, 222.6, 223.3)} ${520 + 140 * ease(T, 222.6, 223.3)}) scale(${0.85 * pdf})`}><PdfIcon x={0} y={0} r={jit(t, 3, 3)} />
      {story > 0 && <g opacity={story}><PaperBoat x={-30} y={-20} s={0.3} /><PaperBoat x={30} y={-20} s={0.3} d={C.sky} /></g>}</g>}
  </Svg>);
};

/** 224.36-238.55 : share screenshots of our PDF on your stories with this reel; I mention you on mine */
export const ShareScene: React.FC = () => {
  const T = useT(), t = step12(T); const flash = T > 229.62 && T < 229.85 ? 1 - lin(T, 229.62, 229.85) : 0;
  const shot = ap(T, 229.62, 0.4), story = ease(T, 232.0, 232.6), reel = back(T, 232.66, 0.45), at = ease(T, 234.42, 235.2), fire = ap(T, 237.4, 0.3);
  return (<Svg>
    <Sky base={C.violet} glow="amber" gy={1200} stars={24} t={t} />
    {/* 1: people who got the PDF, a welcome */}
    {T < 229.62 && <g>{[0, 1, 2].map((i) => { const p = back(T, 224.5 + i * 0.4, 0.45), x = 230 + i * 310; return <g key={i} transform={`translate(${x} ${1270 - 30 * Math.sin(t * 3 + i)})`} opacity={p}>
      <Person x={0} y={260} s={0.9 * p} c={[C.sky, C.pink, C.peach][i]} sh="violet" lit={1} /><g transform="translate(60 -40)"><PdfIcon x={0} y={0} s={0.4 * p} r={10} /></g></g>; })}
      {T > 227.1 && <g transform={`translate(540 860) scale(${back(T, 227.1, 0.45)})`}><Spray c="amber" x={-260} y={-260} w={520} kind="rad" o={0.9} />
        <text y={34} textAnchor="middle" fontSize={140}>🤗</text></g>}</g>}
    {/* 2: a screenshot of a page */}
    {T >= 229.62 && <g>
      <Phone id="sh" x={story > 0 ? 540 - 230 * story : 540} y={1180} s={0.9 - 0.15 * story} h={880} bg={C.deep}>
        {story <= 0 ? <g transform={`translate(230 440) scale(${1 - 0.12 * shot})`}><image href={img('pdf/p05.jpg')} x={-200} y={-356} width={400} height={712} /></g>
          : <g>{/* story frame */}<rect width={460} height={880} fill={C.royal} />{[0, 1, 2].map((i) => <rect key={i} x={20 + i * 142} y={30} width={134} height={8} rx={4} fill="#fff" opacity={i === 0 ? 1 : 0.4} />)}
            <g transform="translate(230 400) rotate(-4)"><rect x={-150} y={-250} width={300} height={520} rx={10} fill="#fff" /><image href={img('pdf/p05.jpg')} x={-140} y={-240} width={280} height={498} /></g>
            {reel > 0 && <g transform={`translate(330 740) scale(${reel})`}><rect x={-80} y={-110} width={160} height={220} rx={20} fill={C.amber} /><path d="M-20 -30 L30 0 L-20 30Z" fill={C.navy} /><text y={90} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={30} fill={C.navy}>REEL</text></g>}</g>}
      </Phone>
      {story > 0 && [0, 1, 2, 3].map((i) => { const p = back(T, 232.24 + i * 0.12, 0.4); return <g key={i} transform={`translate(${780 + (i % 2) * 150} ${560 + Math.floor(i / 2) * 180}) scale(${p})`}><circle r={66} fill="none" stroke={i % 2 ? C.amber : C.coral} strokeWidth={10} /><circle r={52} fill={[C.sky, C.pink, C.peach, C.teal][i]} /><circle cy={-12} r={18} fill={C.navy} opacity={0.55} /><path d="M-32 42 Q-32 12 0 12 Q32 12 32 42Z" fill={C.navy} opacity={0.55} /></g>; })}
      {/* share arrow */}
      {reel > 0 && T < 234.42 && <g transform={`translate(860 1240) scale(${reel})`}><circle r={70} fill={C.cream} /><path d="M-30 30 Q-20 -20 30 -20 M10 -42 L34 -20 L10 2" fill="none" stroke={C.royal} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" /></g>}
      {/* mention */}
      {at > 0 && <g transform={`translate(${310 + 520 * at} ${1100 - 300 * Math.sin(at * 3.14) }) scale(${1.1 + 0.3 * Math.sin(at * 3.14)})`}><circle r={62} fill={C.teal} /><text y={26} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={80} fill="#fff">@</text></g>}
      {T > 235.2 && <g transform={`translate(830 1100) scale(${back(T, 235.2, 0.4)})`}><circle r={86} fill={C.teal} /><text y={30} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={90} fill="#fff">@</text>
        {[0, 1, 2, 3, 4].map((i) => { const a = i * 1.256 + t; return <circle key={i} cx={Math.cos(a) * 130} cy={Math.sin(a) * 130} r={10} fill={C.amber} />; })}</g>}
    </g>}
    <rect width={1080} height={1920} fill="#fff" opacity={flash * 0.85} />
    {fire > 0 && Array.from({length: 14}, (_, i) => { const a = rnd(i, 1) * 6.283, r = 200 + 260 * lin(T, 237.4 + rnd(i, 2) * 0.3, 238.5); return <path key={i} d="M0 -26 L7 -7 L26 0 L7 7 L0 26 L-7 7 L-26 0 L-7 -7Z" transform={`translate(${540 + Math.cos(a) * r} ${1150 + Math.sin(a) * r * 1.3}) scale(${fire * (0.7 + rnd(i, 3))})`} fill={i % 2 ? C.amber : C.cream} />; })}
  </Svg>);
};

/** 238.6-246.95 : the system is big, full of pages; I can't show any of it: very private. Clip = THE SYSTEM 3:00-4:00 sped up 6.5x, light blur, every bit of writing unreadable (work/sys_blur.py). */
export const SystemScene: React.FC<{from: number}> = ({from}) => {
  const T = useT(), t = step12(T); const tabs = lin(T, 241.1, 241.9), priv = ap(T, 242.0, 0.6), lk = back(T, 242.3, 0.45);
  const MX = 90, MY = 640, MW = 900, MH = 506;
  return (<AbsoluteFill>
    <Svg><Sky base={C.navy} glow="violet" gy={1000} stars={36} t={t} />
      {/* page tabs stacked behind: «مليان پيجز كتيرة» */}
      {Array.from({length: 9}, (_, i) => { const p = lin(tabs, i / 12, i / 12 + 0.3); return p > 0 ? <rect key={i} x={MX + 30 + i * 18} y={MY - 40 - i * 10 * p} width={MW - 60} height={MH} rx={18} fill={[C.royal, C.violet, C.blue][i % 3]} opacity={0.85} /> : null; })}
      <rect x={MX - 24} y={MY - 24} width={MW + 48} height={MH + 48} rx={30} fill={C.deep} /><rect x={500} y={MY + MH + 24} width={80} height={120} fill={C.deep} /><rect x={380} y={MY + MH + 140} width={320} height={26} rx={13} fill={C.deep} />
    </Svg>
    <div style={{position: 'absolute', left: MX, top: MY, width: MW, height: MH, overflow: 'hidden', borderRadius: 10}}>
      <Sequence from={from}><OffthreadVideo src={img('system_sel.mp4')} muted style={{width: MW, height: MH, objectFit: 'cover'}} /></Sequence>
      <div style={{position: 'absolute', inset: 0, background: `rgba(11,10,82,${0.3 * priv})`}} />
    </div>
    <Svg>
      {lk > 0 && <Lock x={540} y={MY + MH / 2 - 10} s={0.9 * lk} shut={ap(T, 242.8, 0.25)} />}
          </Svg>
  </AbsoluteFill>);
};

/** 247.0-256.1 : how I gathered the data, made the statistics, the system and details: all of it, without showing any data */
export const BlueprintScene: React.FC = () => {
  const T = useT(), t = step12(T); const cens = ap(T, 253.25, 0.4), lk = back(T, 253.6, 0.45);
  const items: [number, number, number][] = [[300, 760, 249.0], [780, 760, 249.9], [300, 1240, 251.9], [780, 1240, 252.35]];
  return (<Svg>
    <rect width={1080} height={1920} fill={C.royal} />
    {Array.from({length: 28}, (_, i) => <path key={i} d={i < 14 ? `M${i * 80} 0 L${i * 80} 1920` : `M0 ${(i - 14) * 140} L1080 ${(i - 14) * 140}`} stroke={C.sky} strokeWidth={2} opacity={0.18} />)}
    <Spray c="navy" x={-100} y={1300} w={1280} h={700} dir="b" />
    {items.map(([x, y, a], k) => { const p = back(T, a, 0.5); if (p <= 0) return null; return (<g key={k} transform={`translate(${x} ${y}) scale(${p})`}>
      <rect x={-200} y={-190} width={400} height={380} rx={26} fill="none" stroke={C.cream} strokeWidth={4} strokeDasharray="14 10" />
      {k === 0 && <g>{/* database + chats flowing in */}<ellipse cy={-70} rx={110} ry={34} fill={C.sky} /><path d="M-110 -70 L-110 80 A110 34 0 0 0 110 80 L110 -70" fill={C.blue} /><ellipse cy={5} rx={110} ry={34} fill="none" stroke={C.sky} strokeWidth={5} /><ellipse cy={-70} rx={110} ry={34} fill={C.sky} />
        {[0, 1, 2].map((i) => { const q = ((T - a) * 0.8 + i / 3) % 1; return <g key={i} transform={`translate(${-60 + i * 60} ${-170 + 100 * q}) scale(${0.35 * (1 - q)})`}><Bub x={0} y={0} w={150} h={60} c={BC[i][0]} sh={BC[i][1]} /></g>; })}</g>}
      {k === 1 && <g>{[0, 1, 2, 3].map((i) => { const h = 50 + 110 * rnd(i, 4) * ap(T, a + 0.2 + i * 0.1, 0.4); return <rect key={i} x={-130 + i * 70} y={110 - h} width={50} height={h} rx={8} fill={[C.amber, C.coral, C.teal, C.pink][i]} />; })}
        <path d="M-130 -40 L-60 -90 L10 -60 L130 -130" stroke={C.cream} strokeWidth={8} fill="none" strokeLinecap="round" /></g>}
      {k === 2 && <g><rect x={-160} y={-120} width={320} height={230} rx={14} fill={C.deep} /><rect x={-160} y={-120} width={320} height={36} rx={14} fill={C.navy} />
        {[0, 1, 2].map((i) => <circle key={i} cx={-136 + i * 22} cy={-102} r={7} fill={[C.coral, C.amber, C.teal][i]} />)}<rect x={-140} y={-66} width={70} height={160} rx={8} fill={C.violet} /><Lines x={-54} y={-60} n={5} w={180} c={C.sky} /></g>}
      {k === 3 && [[-60, -40, 1], [50, 40, -1], [-40, 100, -1]].map(([gx, gy, d], i) => <g key={i} transform={`translate(${gx} ${gy}) rotate(${t * 80 * d})`}><circle r={[64, 50, 36][i]} fill="none" stroke={[C.amber, C.cream, C.teal][i]} strokeWidth={22} strokeDasharray="16 12" /></g>)}
      {/* censor bars: no data */}
      {cens > 0 && <g opacity={cens}>{[-80, -10, 60].map((yy, i) => <rect key={i} x={-170 * cens} y={yy} width={340 * cens} height={42} rx={6} fill={C.deep} transform={`rotate(${(i % 2 ? 2 : -2)})`} />)}</g>}
    </g>); })}
    {lk > 0 && <g><circle cx={540} cy={1000} r={150 * lk} fill={C.navy} /><Lock x={540} y={1010} s={0.85 * lk} shut={ap(T, 254.0, 0.25)} /></g>}
  </Svg>);
};

/** 256.12-261.75 : big reach on this reel -> if it spreads, a video */
export const ReachScene: React.FC = () => {
  const T = useT(), t = step12(T); const v = ease(T, 256.4, 259.3), launch = ease(T, 259.3, 261.0), play = back(T, 261.2, 0.45);
  const ry = 1200 - 1600 * launch * launch;
  return (<Svg>
    <Sky base={C.royal} glow="amber" gy={1500} stars={40} t={t} />
    <g opacity={1 - lin(T, 259.6, 260.2)}>
      <Phone id="rc" x={540} y={1150} s={0.85} h={860} bg={C.violet}><path d="M190 380 L290 430 L190 480Z" fill={C.cream} /><text x={230} y={600} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={34} fill={C.cream}>REEL</text></Phone>
      <g transform="translate(540 620)"><rect x={-230} y={-60} width={460} height={110} rx={55} fill={C.deep} opacity={0.85} /><text y={20} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={60} fill={C.amber}>{fmt(1200000 * v * v)}</text></g>
      {Array.from({length: 12}, (_, i) => { const q = ((T - 256.5) * 0.7 + i / 12) % 1; return T > 256.5 ? <Heart key={i} x={180 + rnd(i, 1) * 720} y={1500 - 700 * q} s={0.6 + rnd(i, 2) * 0.6} c={[C.coral, C.pink, C.amber][i % 3]} o={1 - q} /> : null; })}
    </g>
    {T > 259.2 && <g transform={`translate(540 ${ry}) rotate(${jit(t, 2, 2)})`}>
      <path d={`M-40 120 Q0 ${260 + 80 * Math.abs(Math.sin(t * 20))} 40 120Z`} fill={C.amber} /><path d="M-22 120 Q0 200 22 120Z" fill={C.cream} />
      <path d="M0 -170 Q80 -80 70 120 L-70 120 Q-80 -80 0 -170Z" fill={C.cream} /><Spray d="M0 -170 Q80 -80 70 120 L-70 120 Q-80 -80 0 -170Z" c="peach" x={0} y={-170} w={80} h={300} dir="l" o={0.7} />
      <circle cy={-30} r={34} fill={C.sky} stroke={C.navy} strokeWidth={8} /><path d="M-70 40 L-120 130 L-70 110Z M70 40 L120 130 L70 110Z" fill={C.coral} /></g>}
    {play > 0 && <g transform={`translate(540 900) scale(${play})`}><rect x={-170} y={-120} width={340} height={240} rx={60} fill="#FF3B3B" /><path d="M-40 -60 L70 0 L-40 60Z" fill="#fff" /></g>}
  </Svg>);
};

/** 261.78-269.25 : tell me in a comment: a quick reel summary, or a long YouTube video that explains it */
export const PollScene: React.FC = () => {
  const T = useT(), t = step12(T); const a = back(T, 263.5, 0.5), b = back(T, 266.3, 0.5), bar = ease(T, 267.6, 268.8);
  return (<Svg>
    <Sky base={C.navy} glow="pink" gy={1100} stars={30} t={t} />
    <g transform={`translate(540 640) scale(${back(T, 262.2, 0.45)})`}><Bub x={0} y={0} w={420} h={170} c={C.cream} sh="peach" side="r" /><text y={20} textAnchor="middle" fontSize={84}>💬 ?</text></g>
    {a > 0 && <g transform={`translate(300 1160) scale(${a}) rotate(${-4 + jit(t, 1, 1)})`}><rect x={-130} y={-230} width={260} height={460} rx={40} fill={C.deep} /><rect x={-112} y={-212} width={224} height={424} rx={28} fill={C.violet} />
      <path d="M-60 -40 L0 0 L-60 40Z M0 -40 L60 0 L0 40Z" fill={C.amber} /><text y={140} textAnchor="middle" fontFamily="Montserrat" fontWeight={900} fontSize={40} fill="#fff">REEL</text></g>}
    {b > 0 && <g transform={`translate(780 1160) scale(${b}) rotate(${4 + jit(t, 2, 1)})`}><rect x={-200} y={-130} width={400} height={260} rx={30} fill={C.deep} /><rect x={-184} y={-114} width={368} height={210} rx={20} fill="#FF3B3B" />
      <path d="M-30 -50 L50 -9 L-30 32Z" fill="#fff" /><rect x={-184} y={104} width={368} height={10} rx={5} fill={C.cream} opacity={0.4} /><rect x={-184} y={104} width={368 * lin(T, 266.3, 269.2)} height={10} rx={5} fill={C.coral} /></g>}
    {bar > 0 && [[300, C.amber], [780, C.coral]].map(([x, c], i) => <g key={i}>{Array.from({length: 6}, (_, k) => { const p = back(T, 267.6 + k * 0.15 + i * 0.07, 0.35); return <circle key={k} cx={Number(x) - 100 + k * 40} cy={1490} r={14 * p} fill={String(c)} />; })}</g>)}
  </Svg>);
};

/** after his last word: follow, a new video every day, his platforms */
export const END = 150;
const H: [string, string][] = [['youtube-icon.svg', '@alyshorosh'], ['tiktok.svg', '@alyshorosh'], ['instagram.svg', '@alyshorosh'], ['facebook.svg', 'aly.shorosh']];
export const EndCard: React.FC<{e: number}> = ({e}) => {
  const t = step12(e); const wave = Math.sin(t * 9) * 0.5 + 0.5;
  // banner plane «فيديو جديد كل يوم»: comes in from the right behind him, circles him and leaves on the right in front of his legs
  const u = lin(e, 0.7, 4.7), th = -2 * Math.PI * u, rx = 470 + 520 * (Math.max(0, 1 - u * 5) + Math.max(0, (u - 0.8) * 5));
  const px = 540 + rx * Math.cos(th), py = 1250 + 150 * Math.sin(th), ps = 0.72 + 0.16 * Math.sin(th), dir = Math.sin(2 * Math.PI * u) > 0 ? -1 : 1;
  const plane = u > 0 && u < 1 ? (<g transform={`translate(${px.toFixed(1)} ${(py + Math.sin(t * 5) * 6).toFixed(1)}) scale(${ps.toFixed(3)})`}>
    <path d={`M0 0 L${-dir * 120} 6`} stroke={C.cream} strokeWidth={3} opacity={0.8} />
    <g transform={`translate(${-dir * (120 + 230)} ${8 + Math.sin(t * 7) * 4})`}><path d={`M-230 -40 L230 -40 Q${dir * 236} 0 230 40 L-230 40 Q${-dir * 222} ${Math.sin(t * 9) * 8} -230 -40Z`} fill={C.cream} />
      <text x={0} y={15} textAnchor="middle" direction="rtl" fontFamily="Cairo" fontWeight={900} fontSize={44} fill={C.navy}>فيديو جديد كل يوم</text></g>
    <g transform={`scale(${dir} 1)`}><path d="M-70 -14 Q-80 0 -70 14 L40 16 Q70 10 76 0 Q70 -10 40 -16Z" fill={C.coral} /><path d="M-10 -14 L-34 -58 L-14 -58 L22 -14Z" fill={C.amber} /><path d="M-10 14 L-26 44 L-10 44 L18 14Z" fill={C.amber} opacity={0.85} />
      <path d="M-62 -10 L-84 -40 L-70 -40 L-48 -12Z" fill={C.amber} /><circle cx={38} cy={-4} r={9} fill={C.sky} /><rect x={74} y={-30} width={6} height={60} rx={3} fill={C.cream} opacity={0.35 + 0.4 * Math.abs(Math.sin(t * 40))} /></g>
  </g>) : null;
  const behind = Math.sin(th) < 0;
  return (<AbsoluteFill style={{opacity: ap(e, 0, 0.35)}}>
    <Svg><Sky base={C.royal} glow="peach" gy={1200} stars={40} t={t} />
      <rect x={-20} y={1500} width={1120} height={440} fill={C.navy} /><Spray c="violet" x={-20} y={1490} w={1120} h={160} dir="t" o={0.8} />
      {behind && plane}
      <g transform={`translate(540 1520) scale(1.15)`}><AlyFull mood="smile" blink={blinkAt(t)} look={[0, 0]} armR={`M64 -312 L${130 + 10 * wave} -380 L${120 + 30 * wave} -470`} /></g>
      {!behind && plane}
      {H.map(([src], i) => <g key={i}><Tile x={180 + i * 240} y={720} s={0.68 * back(e, 0.9 + i * 0.12, 0.4)} src={src} /></g>)}
      <g opacity={ap(e, 1.4, 0.4)} fill="none" stroke={C.cream} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round">
        <path d="M150 790 L150 806 L690 806 L690 790" /><path d="M870 790 L870 806 L930 806 L930 790" /></g>
      <g opacity={ap(e, 1.4, 0.4)} fontFamily="Montserrat" fontWeight={800} fontSize={38} fill={C.cream} textAnchor="middle">
        <text x={420} y={860}>@alyshorosh</text><text x={900} y={860}>aly.shorosh</text></g>
    </Svg>
    <div dir="rtl" style={{position: 'absolute', left: 0, right: 0, top: 260, textAlign: 'center', transform: `scale(${back(e, 0.2, 0.5)})`}}>
      <div style={{fontFamily: 'Cairo', fontWeight: 900, fontSize: 120, color: C.cream, textShadow: '0 8px 30px rgba(5,4,54,.6)'}}>تابعني</div>
      <div style={{fontFamily: 'Cairo', fontWeight: 800, fontSize: 64, color: C.amber, marginTop: 10, opacity: ap(e, 0.6, 0.4)}}>فيديو جديد كل يوم</div>
    </div>
  </AbsoluteFill>);
};
