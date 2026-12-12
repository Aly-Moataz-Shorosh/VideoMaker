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
  stack: z.array(z.tuple([z.string(), z.number()])), lost: z.boolean().default(false),
  noteAr: z.string().default(''), noteEn: z.string().default('')});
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

// ---- MONEY (Aly 2026-12-12 v2 «فلوس اتصرفت / فلوس كسبها… ممتع اوي في الحركة… sound زي Purchasing… مكنة حاجة سريعة») ----
// SPENT = a card taps a POS machine (beep beep), a receipt prints the credits x price and the total, money flies away.
// WON   = bills rain onto a 3D pile with a bounce, a trophy lands on top, coins burst, cash-register ka-ching.
const SOFT_RED = '#FF8F8F', SOFT_GREEN = '#B9EC8C';
const ICON = (n: string) => staticFile(`fluent/${n}.png`);
const billsFor = (x: number) => x <= 0 ? 0 : Math.max(1, Math.min(24, Math.round(Math.pow(x, 0.25))));
const Bill: React.FC<{i: number}> = ({i}) => <div style={{position: 'absolute', inset: 0, borderRadius: 5, border: '2px solid #2E5230',
  background: `linear-gradient(135deg, #8BC37F, #5B8C55)`, filter: `brightness(${i % 2 ? 0.9 : 1})`, boxShadow: '0 2px 0 #24402A'}}>
  <div style={{position: 'absolute', inset: 9, borderRadius: 3, border: '1.5px solid rgba(235,255,225,.5)'}} />
  <div style={{position: 'absolute', left: '50%', top: '50%', width: 56, height: 56, marginLeft: -28, marginTop: -28, borderRadius: 28, background: 'rgba(235,255,225,.25)',
    display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 34, color: 'rgba(235,255,225,.85)'}}>$</div>
</div>;
// bills rain onto a pile: each falls from high, spinning, and lands with a bounce
const MoneyRain: React.FC<{amount: number; cx: number; baseY: number; start: number; step: number}> = ({amount, cx, baseY, start, step}) => {
  const f = useCurrentFrame(); const n = billsFor(amount);
  return <div style={{position: 'absolute', left: cx - 200, top: baseY - 330, width: 400, height: 400, perspective: 1500}}>
    <div style={{position: 'absolute', left: 70, top: 300, width: 260, height: 120, transformStyle: 'preserve-3d', transform: 'rotateX(60deg) rotateZ(-22deg)'}}>
      <div style={{position: 'absolute', inset: -30, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(0,0,0,.55), transparent)'}} />
      {Array.from({length: n}, (_, i) => {
        const t0 = start + i * step;
        const d = interpolate(f, [t0, t0 + 12], [1, 0], {...cl, easing: Easing.bounce});
        const jit = Math.sin(i * 12.9898) * 5;
        return <div key={i} style={{position: 'absolute', inset: 0, opacity: f < t0 ? 0 : interpolate(d, [0.35, 0.65], [1, 0], cl),   // fades in low: never crosses the labels
          transform: `translateZ(${i * 9 + d * 380}px) translate(${Math.cos(i * 7.1) * 6 + d * 60 * Math.sin(i)}px, ${Math.sin(i * 3.3) * 5}px) rotateZ(${jit + d * 220 * (i % 2 ? 1 : -1)}deg)`}}><Bill i={i} /></div>;
      })}
    </div>
  </div>;
};
// POS machine + printing receipt (money that LEFT the pocket)
const Pos: React.FC<{cx: number; baseY: number; start: number; credits: number; rate: number}> = ({cx, baseY, start, credits, rate}) => {
  const f = useCurrentFrame();
  const card = interpolate(f, [start - 10, start, start + 8, start + 16], [-260, -40, -40, -320], {...cl, easing: Easing.inOut(Easing.cubic)});
  const paid = f >= start + 2;
  const prog = interpolate(f, [start + 10, start + 34], [0, 1], cl);
  const h = 196 * Math.floor(prog * 10) / 10;                                  // jerky, like a real receipt printer
  const shake = f >= start && f < start + 6 ? Math.sin(f * 3) * 3 : 0;
  const tot = interpolate(f, [start + 34, start + 42], [0, 1], {...cl, easing: Easing.out(Easing.back(3))});
  const fly = (k: number) => { const q = interpolate(f, [start + 38 + k * 4, start + 70 + k * 4], [0, 1], cl);
    return <Img key={k} src={ICON('money_with_wings')} style={{position: 'absolute', left: cx - 170 - q * (240 + k * 70), top: baseY - 230 + k * 55 - q * 50,
      width: 80, height: 80, opacity: q > 0 && q < 1 ? 1 - q * q : 0, transform: `rotate(${-20 - q * 40}deg)`}} />; };
  const top = baseY - 150;                                                     // receipt slot
  return <>
    {/* receipt */}
    <div style={{position: 'absolute', left: cx - 100, top: top - h, width: 200, height: h, overflow: 'hidden', background: '#F6F2E8',
      boxShadow: '0 6px 18px rgba(0,0,0,.35)', clipPath: 'polygon(0 6px, 5% 0, 10% 6px, 15% 0, 20% 6px, 25% 0, 30% 6px, 35% 0, 40% 6px, 45% 0, 50% 6px, 55% 0, 60% 6px, 65% 0, 70% 6px, 75% 0, 80% 6px, 85% 0, 90% 6px, 95% 0, 100% 6px, 100% 100%, 0 100%)'}}>
      <div style={{position: 'absolute', left: 14, right: 14, top: 16, fontFamily: 'Montserrat', color: '#2A2A2A', ...ltr}}>
        <div style={{fontWeight: 800, fontSize: 15, letterSpacing: 3, textAlign: 'center', opacity: .6}}>HIGGSFIELD</div>
        <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 20, fontWeight: 600, marginTop: 10}}><span>credits</span><span>{num(credits)}</span></div>
        <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 20, fontWeight: 600, marginTop: 4}}><span>× price</span><span>${rate.toFixed(2)}</span></div>
        <div style={{borderTop: '2px dashed #999', margin: '10px 0 8px'}} />
        <div style={{textAlign: 'center', fontWeight: 900, fontSize: 34, color: '#D33A3A', transform: `scale(${0.6 + 0.4 * tot})`, opacity: tot}}>−{usd(credits * rate)}</div>
      </div>
    </div>
    {/* the machine */}
    <div style={{position: 'absolute', left: cx - 115 + shake, top, width: 230, height: 150, borderRadius: 22, background: 'linear-gradient(180deg, #2B3358, #1A2040)',
      border: '2px solid rgba(255,255,255,.18)', boxShadow: '0 16px 30px rgba(0,0,0,.45)'}}>
      <div style={{position: 'absolute', left: 30, right: 30, top: -6, height: 12, borderRadius: 6, background: '#0B0F22'}} />
      <div style={{position: 'absolute', left: 22, right: 22, top: 26, height: 50, borderRadius: 8, background: paid ? '#1F5F3A' : '#123',
        display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 22, color: paid ? '#B9EC8C' : 'rgba(255,255,255,.4)', ...ltr}}>
        {paid ? 'PAID ✓' : 'TAP CARD'}</div>
      <div style={{position: 'absolute', left: 30, right: 30, top: 92, display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 8}}>
        {Array.from({length: 8}, (_, k) => <div key={k} style={{height: 18, borderRadius: 4, background: 'rgba(255,255,255,.14)'}} />)}</div>
    </div>
    <Img src={ICON('credit_card')} style={{position: 'absolute', left: cx + card, top: top + 10, width: 110, height: 110, transform: 'rotate(-12deg)',
      opacity: f >= start - 10 && f < start + 16 ? 1 : 0}} />
    {[0, 1, 2].map(fly)}
  </>;
};
const ColHead: React.FC<{cx: number; y: number; icon: string; en: string; ar: string; color: string; a: number}> = ({cx, y, icon, en, ar, color, a}) =>
  <div style={{position: 'absolute', left: cx - 240, top: y, width: 480, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 12, whiteSpace: 'nowrap',
    opacity: a, transform: `translateY(${(1 - a) * 12}px)`}}>
    <Img src={ICON(icon)} style={{width: 54, height: 54}} />
    <span style={{fontFamily: 'Montserrat', fontWeight: 800, fontSize: 26, letterSpacing: 2, color, ...ltr}}>{en}</span>
    <span style={{color: 'rgba(255,255,255,.3)'}}>·</span>
    <span style={{fontFamily: 'Safaa', fontSize: 36, color, ...rtl}}>{ar}</span>
  </div>;
const Amount: React.FC<{cx: number; y: number; text: string; color: string; a: number}> = ({cx, y, text, color, a}) =>
  <div style={{position: 'absolute', left: cx - 240, top: y, width: 480, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 60, color,
    opacity: a, transform: `scale(${0.7 + 0.3 * a})`, textShadow: '0 6px 18px rgba(0,0,0,.5)', ...ltr}}>{text}</div>;

const FilmCard: React.FC<{p: P; x: F; k: number; before: number}> = ({p, x, k, before}) => {
  const f = useCurrentFrame();
  const a = (d: number, len = 12) => interpolate(f, [d, d + len], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const pop = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(2.4))});
  const cost = x.credits * p.rate;
  const cS = 22;                                   // card taps the machine
  const nP = x.lost ? 0 : billsFor(x.prize), pS = 66, pStep = 3, pEnd = pS + nP * pStep + 12;
  const pA = interpolate(f, [pS, pEnd], [0, 1], cl);
  const mult = x.lost || cost <= 0 ? 0 : x.prize / cost;
  const meter = before + (x.lost ? 0 : x.prize * a(pEnd, 24));
  const rank = p.films.length - k;
  const coins = x.lost ? null : Array.from({length: 9}, (_, i) => { const q = interpolate(f, [pEnd, pEnd + 22], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    const ang = -Math.PI / 2 + (i - 4) * 0.36; const r = 40 + q * 210;
    return <Img key={i} src={ICON(i % 3 ? 'coin' : 'sparkles')} style={{position: 'absolute', left: 790 - 26 + Math.cos(ang) * r, top: 1300 + Math.sin(ang) * r * 0.8 + q * q * 90,
      width: 52, height: 52, opacity: q > 0 ? 1 - q : 0, transform: `rotate(${q * 300 * (i % 2 ? 1 : -1)}deg)`}} />; });
  const trophy = pop(pEnd - 2);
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
    {/* SPENT (left) */}
    <ColHead cx={290} y={1196} icon="money_with_wings" en="SPENT" ar="اتصرف" color={SOFT_RED} a={a(cS - 10)} />
    <Pos cx={290} baseY={1590} start={cS} credits={x.credits} rate={p.rate} />
    <Amount cx={290} y={1600} text={`−${usd(cost)}`} color={SOFT_RED} a={pop(cS + 40)} />
    {/* WON (right) */}
    <ColHead cx={790} y={1196} icon={x.lost ? 'cross_mark' : 'trophy'} en="WON" ar="كسب" color={x.lost ? SOFT_RED : SOFT_GREEN} a={a(pS - 10)} />
    {x.lost
      ? <div style={{position: 'absolute', left: 560, top: 1280, width: 460, textAlign: 'center', opacity: a(pS)}}>
          <div style={{fontFamily: 'Safaa', fontSize: 60, color: SOFT_RED, ...rtl}}>مكسبش 🙂</div>
          <div style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 26, letterSpacing: 2, color: 'rgba(255,255,255,.6)', marginTop: 2, ...ltr}}>DIDN'T WIN</div>
          {x.noteAr && <div style={{marginTop: 22, background: '#F3EBD6', color: '#2A2A2A', borderRadius: 6, padding: '14px 18px', transform: `rotate(-1.5deg) scale(${0.85 + 0.15 * pop(pS + 16)})`,
            opacity: pop(pS + 16), boxShadow: '0 12px 26px rgba(0,0,0,.4)'}}>
            <div style={{fontFamily: 'Safaa', fontSize: 34, lineHeight: 1.3, ...rtl}}>{x.noteAr}</div>
            <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 20, lineHeight: 1.3, marginTop: 6, color: '#555', ...ltr}}>{x.noteEn}</div>
          </div>}
        </div>
      : <>
          <MoneyRain amount={x.prize} cx={790} baseY={1550} start={pS} step={pStep} />
          <Img src={ICON('trophy')} style={{position: 'absolute', left: 790 - 55, top: Math.max(1262, 1550 - 70 - nP * 8 - 105) - (1 - trophy) * 60, width: 100, height: 100, opacity: trophy}} />
          {coins}
          <Amount cx={790} y={1600} text={`+$${num(x.prize * pA)}`} color={SOFT_GREEN} a={a(pS)} />
        </>}
    {!x.lost && <div style={{position: 'absolute', left: 60, top: 1700, width: 960, display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 16, whiteSpace: 'nowrap', opacity: a(pEnd + 6, 14)}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 24, color: 'rgba(255,255,255,.75)', ...ltr}}>won <b style={{color: '#fff'}}>×{num(mult)}</b> what it cost</span>
      <span style={{color: 'rgba(255,255,255,.3)'}}>·</span>
      <span style={{fontFamily: 'Safaa', fontSize: 32, color: 'rgba(255,255,255,.8)', ...rtl}}>كسب قد اللي اتصرف <bdi>{num(mult)}</bdi> مرة</span>
    </div>}
    <Meter p={p} value={meter} />
    <Sequence from={cS} layout="none"><Audio src={staticFile('sfx/pos_buy.wav')} volume={0.55} /></Sequence>
    {!x.lost && <Sequence from={pS} layout="none"><Audio src={staticFile('sfx/rustle.wav')} volume={0.25} /></Sequence>}
    {!x.lost && <Sequence from={pEnd - 2} layout="none"><Audio src={staticFile('sfx/kaching.wav')} volume={0.55} /></Sequence>}
  </AbsoluteFill>;
};

// HOOK: pictures + numbers, almost no words (Aly v2 «كلام كتير اوي… عبر بصورة و icons»)
const Hook: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame();
  const top = p.films[p.films.length - 1];
  const nW = p.films.filter(x => !x.lost).length;
  const pop = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(2.4))});
  const tile = (d: number, icon: string, val: string, en: string, ar: string, color: string) => <div style={{width: 400, textAlign: 'center', opacity: pop(d), transform: `scale(${0.6 + 0.4 * pop(d)})`}}>
    <Img src={ICON(icon)} style={{width: 150, height: 150, transform: `translateY(${Math.sin((f - d) / 8) * 6}px)`}} />
    <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 64, color, marginTop: 6, whiteSpace: 'nowrap', ...ltr}}>{val}</div>
    <div style={{display: 'flex', justifyContent: 'center', alignItems: 'baseline', gap: 10, whiteSpace: 'nowrap'}}>
      <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 22, letterSpacing: 2, color: 'rgba(255,255,255,.65)', ...ltr}}>{en}</span>
      <span style={{fontFamily: 'Safaa', fontSize: 32, color: 'rgba(255,255,255,.75)', ...rtl}}>{ar}</span>
    </div>
  </div>;
  return <AbsoluteFill>
    <Bg />
    <Banner p={p} />
    <Clip src={top.src} y={380} f={f + 40} dur={p.hookDur + 60} vol={0.8} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 996, display: 'flex', justifyContent: 'center'}}><AiBadge big /></div>
    <div style={{position: 'absolute', left: 40, right: 40, top: 1110, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
      {tile(6, 'money_with_wings', `−${usd(top.credits * p.rate)}`, 'SPENT', 'اتصرف', SOFT_RED)}
      <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 80, color: 'rgba(255,255,255,.5)', opacity: pop(26)}}>→</div>
      {tile(30, 'trophy', `+$${num(top.prize)}`, 'WON', 'كسب', SOFT_GREEN)}
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1560, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 18, opacity: pop(58), whiteSpace: 'nowrap'}}>
      <Img src={ICON('clapper_board')} style={{width: 76, height: 76}} />
      <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 56, color: GOLD, ...ltr}}>{nW}</span>
      <span style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 56, color: GOLD, transform: `translateY(${Math.abs(Math.sin(f / 6)) * 10}px)`}}>↓</span>
    </div>
    <Sequence from={6} layout="none"><Audio src={staticFile('sfx/pos_buy.wav')} volume={0.5} /></Sequence>
    <Sequence from={30} layout="none"><Audio src={staticFile('sfx/kaching.wav')} volume={0.5} /></Sequence>
  </AbsoluteFill>;
};

const Summary: React.FC<{p: P}> = ({p}) => {
  const f = useCurrentFrame();
  const W = p.films.filter(x => !x.lost);
  const cr = W.reduce((s, x) => s + x.credits, 0), cost = cr * p.rate, won = W.reduce((s, x) => s + x.prize, 0);
  const cheap = [...W].sort((a, b) => a.credits - b.credits)[0], dear = [...W].sort((a, b) => b.credits - a.credits)[0];
  const a = (d: number) => interpolate(f, [d, d + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
  const row = (d: number, icon: string, en: string, val: string, ar: string, color: string, sub = '') => <div style={{display: 'flex', alignItems: 'center', gap: 22,
    opacity: a(d), transform: `translateX(${(1 - a(d)) * 60}px)`, marginBottom: 30}}>
    <Img src={ICON(icon)} style={{width: 76, height: 76, flexShrink: 0}} />
    <div style={{flex: 1, minWidth: 0}}>
      <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', whiteSpace: 'nowrap'}}>
        <span style={{fontFamily: 'Montserrat', fontWeight: 700, fontSize: 22, letterSpacing: 1.5, color: 'rgba(255,255,255,.7)', ...ltr}}>{en}</span>
        <span style={{fontFamily: 'Safaa', fontSize: 32, color: 'rgba(255,255,255,.8)', ...rtl}}>{ar}</span>
      </div>
      <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 54, color, lineHeight: 1.1, whiteSpace: 'nowrap', ...ltr}}>{val}</div>
      {sub && <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 24, color: 'rgba(255,255,255,.6)', whiteSpace: 'nowrap', ...ltr}}>{sub}</div>}
    </div>
  </div>;
  return <AbsoluteFill>
    <Bg />
    <Banner p={p} />
    <div style={{position: 'absolute', left: 90, right: 90, top: 370}}>
      <div style={{textAlign: 'center', marginBottom: 36, opacity: a(0)}}>
        <div style={{fontFamily: 'Montserrat', fontWeight: 900, fontSize: 50, color: '#fff', ...ltr}}>ALL {W.length} WINNING FILMS</div>
        <div style={{fontFamily: 'Safaa', fontSize: 56, color: '#fff', ...rtl}}>الـ <bdi>{W.length}</bdi> فيلم مع بعض</div>
      </div>
      {row(10, 'receipt', 'TOTAL SPENT ≈', `−${usd(cost)}`, 'اتصرف كله', SOFT_RED)}
      {row(22, 'trophy', 'PRIZES', `+$${num(won)}`, 'الجوايز', SOFT_GREEN)}
      {row(34, 'coin', 'LOWEST COST FILM', `≈ ${usd(cheap.credits * p.rate)}`, 'أقل فيلم تكلفة', GOLD, cheap.title)}
      {row(46, 'fire', 'MOST CREDITS', `${num(dear.credits)} credits ≈ ${usd(dear.credits * p.rate)}`, 'أكتر فيلم صرف', '#fff', dear.title)}
    </div>
    <div style={{position: 'absolute', left: 60, right: 60, top: 1500, opacity: a(60), background: 'rgba(255,255,255,.07)', borderRadius: 16, padding: '18px 26px'}}>
      <div style={{fontFamily: 'Montserrat', fontWeight: 600, fontSize: 22, color: 'rgba(255,255,255,.75)', lineHeight: 1.35, ...ltr}}>{p.rateNote}</div>
      <div style={{fontFamily: 'Cairo', fontWeight: 600, fontSize: 25, color: 'rgba(255,255,255,.75)', lineHeight: 1.45, marginTop: 8, textAlign: 'right', ...rtl}}>{p.rateNoteAr}</div>
    </div>
    <Sequence from={22} layout="none"><Audio src={staticFile('sfx/kaching.wav')} volume={0.45} /></Sequence>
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
