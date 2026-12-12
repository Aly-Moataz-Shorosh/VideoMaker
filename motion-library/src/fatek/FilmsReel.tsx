// «فاتك إيه؟» contest FILMS reel (Aly 2026-12-12, ep03): NO voice, only the winning AI films one after the other (countdown, biggest
// prize last), each with its cost (credits spent on its Higgsfield page x the lowest credit price) vs the prize it won as motion,
// a meter of the prize money revealed so far, the contest page screenshot on top, «made with AI» badge, every line English + Arabic
// (the reel can travel alone). Props: tools/recipes/fatek/make_films_reel_ep03.py
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, interpolate, OffthreadVideo, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss} from './Sting';

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const GRAIN = staticFile('projects/fatek/grain.png');
const rtl = {direction: 'rtl' as const, unicodeBidi: 'isolate' as const};
const ltr = {direction: 'ltr' as const, unicodeBidi: 'isolate' as const};
const RED = '#FF4D5E', GOLD = '#FFC83D';

const film = z.object({src: z.string(), qr: z.string(), title: z.string(), handle: z.string(), countryEn: z.string(), countryAr: z.string(),
  placeEn: z.string(), placeAr: z.string(), prize: z.number(), credits: z.number(), generations: z.number(),
  stack: z.array(z.tuple([z.string(), z.number()])), lost: z.boolean().default(false)});
export const filmsReelSchema = z.object({
  contest: z.object({nameEn: z.string(), nameAr: z.string(), shot: z.string(), total: z.number(), entered: z.number(), site: z.string()}).default(
    {nameEn: 'Higgsfield Talent Contest', nameAr: 'مسابقة المواهب من Higgsfield', shot: '', total: 1000000, entered: 0, site: 'higgsfield.ai'}),
  rate: z.number().default(150 / 9000), rateNote: z.string().default(''), rateNoteAr: z.string().default(''),
  films: z.array(film).default([]), hookDur: z.number().default(105), per: z.number().default(240), sumDur: z.number().default(150),
  end: z.object({thumb: z.string(), qr: z.string(), nameEn: z.string(), nameAr: z.string(), dur: z.number()}).default(
    {thumb: '', qr: '', nameEn: '', nameAr: '', dur: 150}),
  music: z.string().default('projects/fatek/theme_v4a.mp3'), musicFrom: z.number().default(21.04)});
type P = z.infer<typeof filmsReelSchema>;
type F = z.infer<typeof film>;

export const filmsReelLen = (p: P) => p.hookDur + p.films.length * p.per + p.sumDur + p.end.dur;
const usd = (x: number) => x >= 100 ? `$${Math.round(x).toLocaleString('en-US')}` : `$${x.toFixed(x < 10 ? 2 : 0)}`;
const num = (x: number) => Math.round(x).toLocaleString('en-US');

const Bg: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.ink}}>
    <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% ${32 + 6 * Math.sin(f / 90)}%, rgba(43,75,255,.32), transparent 65%)`}} />
    <AbsoluteFill style={{backgroundImage: 'linear-gradient(rgba(255,255,255,.03) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.03) 1px, transparent 1px)', backgroundSize: '64px 64px'}} />
    <AbsoluteFill style={{backgroundImage: `url(${GRAIN})`, opacity: .16, mixBlendMode: 'overlay'}} />
  </AbsoluteFill>;
};

// contest page screenshot + names (always on top: «علشان نبقى عارفين ده تبع ايه»)
const Banner: React.FC<{p: P}> = ({p}) => <div style={{position: 'absolute', left: 40, top: 60, width: 1000, height: 240, display: 'flex', gap: 24, alignItems: 'center'}}>
  <div style={{width: 384, height: 240, borderRadius: 16, overflow: 'hidden', background: '#000', flexShrink: 0, boxShadow: '0 0 0 1.5px rgba(255,255,255,.25), 0 18px 40px rgba(0,0,0,.5)', position: 'relative'}}>
    {p.contest.shot && <Img src={staticFile(p.contest.shot)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top'}} />}
    <div style={{position: 'absolute', left: 0, bottom: 0, right: 0, background: 'rgba(11,16,38,.85)', color: C.lime, fontFamily: 'Montserrat', fontWeight: 700,
      fontSize: 20, padding: '4px 12px', ...ltr}}>{p.contest.site}</div>
  </div>
  <div style={{flex: 1, minWidth: 0, display: 'flex', flexDirection: 'column', gap: 6}}>
    <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 34, color: '#fff', lineHeight: 1.05, whiteSpace: 'nowrap', ...ltr}}>{p.contest.nameEn}</div>
    <div style={{fontFamily: 'Safaa', fontSize: 34, color: '#fff', lineHeight: 1.15, textAlign: 'right', whiteSpace: 'nowrap', ...rtl}}>{p.contest.nameAr}</div>
    <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 6, background: 'rgba(200,255,46,.12)', color: C.lime, borderRadius: 10, padding: '4px 14px'}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 30, whiteSpace: 'nowrap', ...ltr}}>${num(p.contest.total)}</span>
      <span style={{fontFamily: 'Safaa', fontSize: 32, whiteSpace: 'nowrap', ...rtl}}>جوايز</span>
    </div>
    <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: 'rgba(255,255,255,.06)', color: 'rgba(255,255,255,.8)', borderRadius: 10, padding: '4px 14px'}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 21, whiteSpace: 'nowrap', ...ltr}}>{num(p.contest.entered)} films entered</span>
      <span style={{fontFamily: 'Safaa', fontSize: 27, whiteSpace: 'nowrap', ...rtl}}><bdi>{num(p.contest.entered)}</bdi> فيلم اشترك</span>
    </div>
  </div>
</div>;

const AiBadge: React.FC<{big?: boolean}> = ({big}) => <div style={{display: 'inline-flex', alignItems: 'center', gap: 12, background: 'rgba(11,16,38,.75)', color: '#fff',
  border: '1.5px solid rgba(255,92,170,.7)', borderRadius: 999, padding: big ? '6px 22px' : '3px 16px'}}>
  <span style={{width: big ? 12 : 9, height: big ? 12 : 9, borderRadius: 9, background: C.mag}} />
  <span style={{fontFamily: 'Montserrat', fontWeight: 700, letterSpacing: 1.5, fontSize: big ? 28 : 19, ...ltr}}>MADE WITH AI</span>
  <span style={{fontFamily: 'Safaa', fontSize: big ? 34 : 25, ...rtl}}>معمول بالـ AI</span>
</div>;

// prize money revealed so far (the reason to keep watching)
const Meter: React.FC<{p: P; value: number}> = ({p, value}) => <div style={{position: 'absolute', left: 60, top: 1796, width: 960, opacity: .85}}>
  <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}>
    <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 20, color: 'rgba(255,255,255,.75)', whiteSpace: 'nowrap', ...ltr}}>PRIZES SO FAR</span>
    <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 34, color: GOLD, whiteSpace: 'nowrap', ...ltr}}>${num(value)}<span style={{color: 'rgba(255,255,255,.55)', fontSize: 22}}> / ${num(p.contest.total)}</span></span>
    <span style={{fontFamily: 'Safaa', fontSize: 28, color: 'rgba(255,255,255,.8)', whiteSpace: 'nowrap', ...rtl}}>الجوايز لحد دلوقتي</span>
  </div>
  <div style={{height: 8, borderRadius: 4, background: 'rgba(255,255,255,.1)', marginTop: 8, overflow: 'hidden'}}>
    <div style={{width: `${(value / p.contest.total) * 100}%`, height: '100%', borderRadius: 4, background: GOLD}} />
  </div>
</div>;

const Clip: React.FC<{src: string; y: number; f: number; vol?: number; dur: number}> = ({src, y, f, vol = 1, dur}) => {
  const s = interpolate(f, [0, 10], [1.04, 1], {...cl, easing: Easing.out(Easing.cubic)});      // hard cut in (no fade from an empty card)
  return <div style={{position: 'absolute', left: 20, top: y, width: 1040, height: 585, borderRadius: 18, overflow: 'hidden', background: '#000',
    transform: `scale(${s})`, boxShadow: '0 30px 70px rgba(0,0,0,.55), 0 0 0 1.5px rgba(255,255,255,.18)'}}>
    <OffthreadVideo src={staticFile(src)} volume={(fr) => vol * interpolate(fr, [0, 6, dur - 8, dur], [0, 1, 1, 0], cl)} style={{width: '100%', height: '100%', objectFit: 'contain'}} />
  </div>;
};

// ---- money stack (Aly 2026-12-12 «الدنيا دوشة… اهدى وفني اكتر… stack فلوس بتتحط فوق بعض») ----
// bills drop one by one onto a 3D pile; pile height ~ amount^(1/4) (so $6 and $500,000 both fit), the exact number is written under it
const SOFT_RED = '#FF8F8F', SOFT_GREEN = '#B9EC8C';
const billsFor = (x: number) => x <= 0 ? 0 : Math.max(1, Math.min(24, Math.round(Math.pow(x, 0.25))));
const Bill: React.FC<{i: number}> = ({i}) => <div style={{position: 'absolute', inset: 0, borderRadius: 5, border: '2px solid #2E5230',
  background: `linear-gradient(135deg, #79A873, #557F51)`, filter: `brightness(${i % 2 ? 0.9 : 1})`, boxShadow: '0 2px 0 #24402A'}}>
  <div style={{position: 'absolute', inset: 9, borderRadius: 3, border: '1.5px solid rgba(235,255,225,.45)'}} />
  <div style={{position: 'absolute', left: '50%', top: '50%', width: 56, height: 56, marginLeft: -28, marginTop: -28, borderRadius: 28, background: 'rgba(235,255,225,.22)',
    display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 34, color: 'rgba(235,255,225,.8)'}}>$</div>
</div>;
const MoneyStack: React.FC<{amount: number; cx: number; baseY: number; start: number; step: number}> = ({amount, cx, baseY, start, step}) => {
  const f = useCurrentFrame(); const n = billsFor(amount);
  return <div style={{position: 'absolute', left: cx - 200, top: baseY - 330, width: 400, height: 400, perspective: 1500}}>
    <div style={{position: 'absolute', left: 70, top: 300, width: 260, height: 120, transformStyle: 'preserve-3d', transform: 'rotateX(60deg) rotateZ(-22deg)'}}>
      <div style={{position: 'absolute', inset: -30, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(0,0,0,.55), transparent)'}} />
      {Array.from({length: n}, (_, i) => {
        const t0 = start + i * step;
        const d = interpolate(f, [t0, t0 + 9], [1, 0], {...cl, easing: Easing.out(Easing.cubic)});
        const jit = Math.sin(i * 12.9898) * 4;                                   // a little messy, like a real pile
        return <div key={i} style={{position: 'absolute', inset: 0, opacity: f < t0 ? 0 : 1,
          transform: `translateZ(${i * 9 + d * 300}px) translate(${Math.cos(i * 7.1) * 5}px, ${Math.sin(i * 3.3) * 4}px) rotateZ(${jit}deg)`}}><Bill i={i} /></div>;
      })}
    </div>
  </div>;
};
const StackLabel: React.FC<{cx: number; y: number; value: string; en: string; ar: string; color: string; a: number}> = ({cx, y, value, en, ar, color, a}) =>
  <div style={{position: 'absolute', left: cx - 240, top: y, width: 480, textAlign: 'center', opacity: a}}>
    <div style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 54, color, lineHeight: 1.1, ...ltr}}>{value}</div>
    <div style={{display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 12, marginTop: 4, whiteSpace: 'nowrap'}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 20, letterSpacing: 2, color: 'rgba(255,255,255,.6)', ...ltr}}>{en}</span>
      <span style={{color: 'rgba(255,255,255,.3)'}}>·</span>
      <span style={{fontFamily: 'Safaa', fontSize: 28, color: 'rgba(255,255,255,.7)', ...rtl}}>{ar}</span>
    </div>
  </div>;

const FilmCard: React.FC<{p: P; x: F; k: number; before: number}> = ({p, x, k, before}) => {
  const f = useCurrentFrame();
  const a = (d: number, len = 12) => interpolate(f, [d, d + len], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const cost = x.credits * p.rate;
  const nC = billsFor(cost), nP = x.lost ? 0 : billsFor(x.prize);
  const cS = 24, cStep = 4, pS = cS + nC * cStep + 10, pStep = 3;              // cost pile first, then the prize pile
  const cEnd = cS + nC * cStep + 9, pEnd = pS + nP * pStep + 9;
  const cA = interpolate(f, [cS, cEnd], [0, 1], cl), pA = interpolate(f, [pS, pEnd], [0, 1], cl);
  const mult = x.lost || cost <= 0 ? 0 : x.prize / cost;
  const meter = before + (x.lost ? 0 : x.prize * a(pEnd, 24));
  const rank = p.films.length - k;
  return <AbsoluteFill>
    <Bg />
    <Banner p={p} />
    <Clip src={x.src} y={380} f={f} dur={p.per} />
    <div style={{position: 'absolute', left: 20, top: 318}}><AiBadge /></div>
    <div style={{position: 'absolute', right: 24, top: 316, fontFamily: 'Montserrat', fontWeight: 800, fontSize: 32, color: 'rgba(255,255,255,.85)', ...ltr}}>{x.lost ? 'MY FILM' : `#${rank}`}</div>
    {/* title + creator + place, QR to the full film on the right */}
    <div style={{position: 'absolute', left: 60, top: 996, width: 790, opacity: a(2), transform: `translateY(${(1 - a(2)) * 12}px)`}}>
      <div style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: x.title.length > 30 ? 32 : x.title.length > 20 ? 38 : 48, color: '#fff', lineHeight: 1.05, whiteSpace: 'nowrap', ...ltr}}>{x.title}</div>
      <div style={{fontFamily: 'Montserrat', fontWeight: 500, fontSize: 24, color: 'rgba(255,255,255,.6)', marginTop: 8, ...ltr}}>by @{x.handle}{x.countryEn ? ` · ${x.countryEn}` : ''}</div>
      <div style={{display: 'flex', gap: 14, marginTop: 10, alignItems: 'baseline', whiteSpace: 'nowrap', color: x.lost ? SOFT_RED : GOLD}}>
        <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 22, letterSpacing: 1.5, ...ltr}}>{x.placeEn}</span>
        <span style={{opacity: .4}}>·</span>
        <span style={{fontFamily: 'Safaa', fontSize: 28, ...rtl}}>{x.placeAr}{x.countryAr ? ` · ${x.countryAr}` : ''}</span>
      </div>
    </div>
    <div style={{position: 'absolute', left: 880, top: 990, width: 150, textAlign: 'center', opacity: a(8)}}>
      <div style={{background: '#fff', padding: 7, borderRadius: 10, width: 126, margin: '0 auto'}}><Img src={staticFile(x.qr)} style={{width: 112, height: 112, display: 'block'}} /></div>
      <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 15, color: 'rgba(255,255,255,.7)', marginTop: 4, whiteSpace: 'nowrap', ...ltr}}>WATCH FULL FILM</div>
      <div style={{fontFamily: 'Safaa', fontSize: 21, color: 'rgba(255,255,255,.7)', whiteSpace: 'nowrap', ...rtl}}>شوف الفيلم كامل</div>
    </div>
    {/* the two piles */}
    <MoneyStack amount={cost} cx={290} baseY={1420} start={cS} step={cStep} />
    <StackLabel cx={290} y={1552} value={`≈ ${usd(cost * cA)}`} en="COST" ar="التكلفة تقريبًا" color={SOFT_RED} a={a(cS)} />
    <div style={{position: 'absolute', left: 50, top: 1664, width: 480, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 500, fontSize: 19, color: 'rgba(255,255,255,.45)', opacity: a(cEnd), ...ltr}}>
      {num(x.credits)} credits · {num(x.generations)} generations</div>
    {x.lost
      ? <div style={{position: 'absolute', left: 550, top: 1380, width: 480, textAlign: 'center', opacity: a(pS)}}>
          <div style={{fontFamily: 'Safaa', fontSize: 64, color: SOFT_RED, ...rtl}}>مكسبش 🙂</div>
          <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 30, letterSpacing: 2, color: 'rgba(255,255,255,.6)', marginTop: 6, ...ltr}}>DIDN'T WIN</div>
        </div>
      : <>
          <MoneyStack amount={x.prize} cx={790} baseY={1420} start={pS} step={pStep} />
          <StackLabel cx={790} y={1552} value={`$${num(x.prize * pA)}`} en="PRIZE" ar="الجايزة" color={SOFT_GREEN} a={a(pS)} />
        </>}
    {!x.lost && <div style={{position: 'absolute', left: 60, top: 1716, width: 960, display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 16, whiteSpace: 'nowrap', opacity: a(pEnd + 4, 14)}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 24, color: 'rgba(255,255,255,.75)', ...ltr}}>won <b style={{color: '#fff'}}>×{num(mult)}</b> what it cost</span>
      <span style={{color: 'rgba(255,255,255,.3)'}}>·</span>
      <span style={{fontFamily: 'Safaa', fontSize: 32, color: 'rgba(255,255,255,.8)', ...rtl}}>كسب قد تكلفته <bdi>{num(mult)}</bdi> مرة</span>
    </div>}
    <Meter p={p} value={meter} />
    {!x.lost && <Sequence from={pEnd} layout="none"><Audio src={staticFile('sfx/cash.wav')} volume={0.3} /></Sequence>}
  </AbsoluteFill>;
};

const Hook: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame();
  const top = p.films[p.films.length - 1];
  const cost = top.credits * p.rate;
  const a = (d: number) => interpolate(f, [d, d + 14], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const line = (d: number, en: string, ar: React.ReactNode, color: string) => <div style={{opacity: a(d), transform: `translateY(${(1 - a(d)) * 14}px)`, textAlign: 'center', marginTop: 30}}>
    <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 44, color, lineHeight: 1.1, whiteSpace: 'nowrap', ...ltr}}>{en}</div>
    <div style={{fontFamily: 'Safaa', fontSize: 48, color, lineHeight: 1.25, marginTop: 4, whiteSpace: 'nowrap', ...rtl}}>{ar}</div>
  </div>;
  return <AbsoluteFill>
    <Bg />
    <Banner p={p} />
    <Clip src={top.src} y={380} f={f + 40} dur={p.hookDur + 60} vol={0.8} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 990, display: 'flex', justifyContent: 'center'}}><AiBadge big /></div>
    <div style={{position: 'absolute', left: 40, right: 40, top: 1090}}>
      {line(0, `This AI film cost ≈ ${usd(cost)}`, <>الفيلم ده كلّف حوالي <bdi>{usd(cost)}</bdi></>, '#fff')}
      {line(30, `…and won $${num(top.prize)}`, <>…وكسب <bdi>${num(top.prize)}</bdi></>, SOFT_GREEN)}
      {line(62, `${p.films.filter(x => !x.lost).length} winning films · countdown ↓`, <><bdi>{p.films.filter(x => !x.lost).length}</bdi> فيلم كسبوا · العد التنازلي ↓</>, GOLD)}
    </div>
    <Sequence from={30} layout="none"><Audio src={staticFile('sfx/cash.wav')} volume={0.3} /></Sequence>
  </AbsoluteFill>;
};

const Summary: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame();
  const W = p.films.filter(x => !x.lost);
  const cr = W.reduce((s, x) => s + x.credits, 0), cost = cr * p.rate, won = W.reduce((s, x) => s + x.prize, 0);
  const cheap = [...W].sort((a, b) => a.credits - b.credits)[0], dear = [...W].sort((a, b) => b.credits - a.credits)[0];
  const a = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
  const row = (d: number, en: string, val: string, ar: string, color: string) => <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline',
    opacity: a(d), transform: `translateX(${(1 - a(d)) * 60}px)`, marginBottom: 26}}>
    <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 28, color: 'rgba(255,255,255,.8)', width: 300, whiteSpace: 'nowrap', ...ltr}}>{en}</span>
    <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 60, color, ...ltr}}>{val}</span>
    <span style={{fontFamily: 'Safaa', fontSize: 34, color: 'rgba(255,255,255,.85)', width: 300, textAlign: 'right', whiteSpace: 'nowrap', ...rtl}}>{ar}</span>
  </div>;
  return <AbsoluteFill>
    <Bg />
    <Banner p={p} />
    <div style={{position: 'absolute', left: 60, right: 60, top: 400}}>
      <div style={{textAlign: 'center', marginBottom: 40, opacity: a(0)}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 56, color: '#fff', ...ltr}}>ALL {W.length} WINNING FILMS</div>
        <div style={{fontFamily: 'Safaa', fontSize: 60, color: '#fff', ...rtl}}>الـ <bdi>{W.length}</bdi> فيلم مع بعض</div>
      </div>
      {row(10, 'TOTAL COST ≈', usd(cost), 'التكلفة كلها', RED)}
      {row(22, 'PRIZES', `$${num(won)}`, 'الجوايز', C.lime)}
      {row(34, 'CHEAPEST WIN', usd(cheap.credits * p.rate), 'أرخص فيلم كسب', GOLD)}
      <div style={{textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 700, fontSize: 28, color: GOLD, marginTop: -14, marginBottom: 26, opacity: a(34), ...ltr}}>{cheap.title}</div>
      {row(46, 'MOST CREDITS', num(dear.credits), 'أكتر واحد صرف', '#fff')}
      <div style={{textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 700, fontSize: 28, color: '#fff', marginTop: -14, opacity: a(46), ...ltr}}>{dear.title}</div>
    </div>
    <div style={{position: 'absolute', left: 60, right: 60, top: 1430, opacity: a(60), background: 'rgba(255,255,255,.07)', borderRadius: 16, padding: '18px 26px'}}>
      <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 22, color: 'rgba(255,255,255,.75)', lineHeight: 1.35, ...ltr}}>{p.rateNote}</div>
      <div style={{fontFamily: 'Cairo', fontWeight: 600, fontSize: 25, color: 'rgba(255,255,255,.75)', lineHeight: 1.45, marginTop: 8, textAlign: 'right', ...rtl}}>{p.rateNoteAr}</div>
    </div>
    <Sequence from={22} layout="none"><Audio src={staticFile('sfx/coins.wav')} volume={0.45} /></Sequence>
  </AbsoluteFill>;
};

const End: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame(); const e = p.end;
  const a = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
  return <AbsoluteFill>
    <Bg />
    <div style={{position: 'absolute', left: 40, right: 40, top: 230, textAlign: 'center', opacity: a(0)}}>
      <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 40, whiteSpace: 'nowrap', color: '#fff', ...ltr}}>All this week's news in one episode</div>
      <div style={{fontFamily: 'Safaa', fontSize: 52, color: '#fff', marginTop: 10, whiteSpace: 'nowrap', ...rtl}}>شوف النشرة بتاعت الأسبوع كاملة</div>
    </div>
    <div style={{position: 'absolute', left: 60, top: 480, width: 960, height: 540, borderRadius: 20, overflow: 'hidden', opacity: a(6),
      transform: `scale(${0.9 + 0.1 * a(6)}) rotate(${-1.2 + 0.3 * Math.sin(f / 40)}deg)`, boxShadow: '0 30px 70px rgba(0,0,0,.6), 0 0 0 6px rgba(200,255,46,.9)'}}>
      {e.thumb && <Img src={staticFile(e.thumb)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}
    </div>
    <div style={{position: 'absolute', left: 60, right: 60, top: 1080, textAlign: 'center', opacity: a(12)}}>
      <div style={{fontFamily: 'Safaa', fontSize: 66, color: '#fff', ...rtl}}>{e.nameAr}</div>
      <div style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 32, color: C.lime, ...ltr}}>{e.nameEn}</div>
    </div>
    <div style={{position: 'absolute', left: 390, top: 1300, background: '#fff', padding: 16, borderRadius: 16, opacity: a(18), transform: `scale(${0.8 + 0.2 * a(18)})`}}>
      {e.qr ? <Img src={staticFile(e.qr)} style={{width: 270, height: 270, display: 'block'}} />
        : <div style={{width: 270, height: 270, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Cairo', fontSize: 30, color: C.ink, textAlign: 'center', ...rtl}}>QR الحلقة<br />(بعد الرفع)</div>}
    </div>
  </AbsoluteFill>;
};

export const FatekFilmsReel: React.FC<P> = (p) => {
  const before = (k: number) => p.films.slice(0, k).reduce((s, x) => s + (x.lost ? 0 : x.prize), 0);
  const t0 = p.hookDur, tS = t0 + p.films.length * p.per;
  return <AbsoluteFill style={{background: C.ink}}>
    <style>{fatekFontCss}</style>
    <Sequence durationInFrames={p.hookDur} layout="none"><Hook p={p} /></Sequence>
    {p.films.map((x, k) => <Sequence key={k} from={t0 + k * p.per} durationInFrames={p.per} layout="none"><FilmCard p={p} x={x} k={k} before={before(k)} /></Sequence>)}
    <Sequence from={tS} durationInFrames={p.sumDur} layout="none"><Summary p={p} /></Sequence>
    <Sequence from={tS + p.sumDur} durationInFrames={p.end.dur} layout="none"><End p={p} /></Sequence>
    <Sequence from={tS} durationInFrames={p.sumDur + p.end.dur} layout="none">
      <Audio src={staticFile(p.music)} startFrom={Math.round(p.musicFrom * 30)} volume={(fr) => interpolate(fr, [0, 12, p.sumDur + p.end.dur - 20, p.sumDur + p.end.dur], [0, 0.6, 0.6, 0], cl)} />
    </Sequence>
  </AbsoluteFill>;
};
