import React from 'react';
import {useCurrentFrame, interpolate} from 'remotion';
import {K, EMBER, Ar, Grain, Grid, Img, Ink, Svg, ap, cl, full, io, jit, lin, loop, mix, mv, pic, pop, rnd, staticFile, torn, useS} from './kit';
// Motion layer behind him: the camera backs out of the studio, the room becomes a photo on a wall, slides clock <-> tablet, and returns. t0 = 301.4 s (marker 7)
const F = 1600, OR = '#D98A35';      // next to his picture: the gold of the frame behind him, not a pure orange
export const Vox: React.FC = () => {
  const f = useCurrentFrame(), t = useS(), go = mv(t, 0.35, 1.55) * (1 - mv(t, 8.75, 9.75));
  const pan = mix(-600, 700, mv(t, 5.35, 6.75)) * go, cam = {x: pan + 26 * Math.sin(t * 0.7) * go, y: -30 * go, z: 560 * go};
  const L = (X: number, Y: number, Z: number) => { const k = F / (F + Z + cam.z); return {k, x: 960 + (X - cam.x) * k, y: 540 + (Y - cam.y) * k}; };
  const at = (X: number, Y: number, Z: number, w: number, h: number, r = 0, extra: React.CSSProperties = {}): React.CSSProperties => { const p = L(X, Y, Z); return {position: 'absolute', left: 0, top: 0, width: w, height: h, transformOrigin: '0 0', transform: `translate(${(p.x - (w * p.k) / 2).toFixed(2)}px, ${(p.y - (h * p.k) / 2).toFixed(2)}px) scale(${p.k.toFixed(4)}) rotate(${r}deg)`, ...extra}; };
  const n = String(Math.min(f, 299)).padStart(4, '0'), room = L(0, -40 * go, 620 * go), me = {k: mix(1, 0.80, go), x: 960 + (0 - cam.x) * mix(1, 0.62, go)};
  const gl = t < 5 ? go : lin(go, 0.86, 0.99);      // on the way back the things on the wall are gone before the room fills the frame
  const sec = Math.round(60 * lin(t, 2.35, 3.65)), min = lin(t, 3.95, 5.25), C = 300;
  const tick = (i: number) => { const a = (i / 60) * 2 * Math.PI, r0 = i % 5 ? 252 : 236; return `M${C + Math.sin(a) * r0} ${C - Math.cos(a) * r0}L${C + Math.sin(a) * 274} ${C - Math.cos(a) * 274}`; };
  const arc = (k: number, r: number) => { const a = Math.min(k, 0.9999) * 2 * Math.PI; return `M${C} ${C}L${C} ${C - r}A${r} ${r} 0 ${a > Math.PI ? 1 : 0} 1 ${C + Math.sin(a) * r} ${C - Math.cos(a) * r}Z`; };
  const wall = L(0, 0, 900), thr = (() => { const a = L(-1013, 139, 300), b = L(1290, 210, 330), k = ap(t, 5.5, 1.3); return {d: `M${a.x} ${a.y} C${mix(a.x, b.x, .3)} ${a.y + 240 * a.k} ${mix(a.x, b.x, .7)} ${b.y + 260 * a.k} ${b.x} ${b.y}`, k}; })();
  return (<div style={{...full, background: K.paper, overflow: 'hidden'}}>
    {/* the wall */}
    <div style={{...full, transform: `translate(${(wall.x - 960) * 0.6}px,0)`}}><div style={{position: 'absolute', left: -900, top: -200, width: 3720, height: 1480, background: `radial-gradient(1500px 900px at 50% 42%, #5A8894, #3B5C65 55%, #182F36)`}} />
      <Grid o={0.22 * go} /></div>
    {(() => { const u = mv(t, 1.95, 2.4), s = mix(0.8, 0.42, u); return <div style={at(mix(-1290, -1268, u), mix(-40, -440, u), 262, 900, 620, 0, {opacity: gl * ap(t, 0.75, 0.35)})}><div style={{fontFamily: 'Mont', fontWeight: 900, fontSize: 600, lineHeight: '620px', textAlign: 'center', color: 'transparent', backgroundImage: EMBER, WebkitBackgroundClip: 'text', letterSpacing: -26, transform: `scale(${s * mix(1.2, 1, ap(t, 0.75, 0.4))})`}}>60</div></div>; })()}
    {/* studio photo */}
    <div style={{...full, transform: `translate(${room.x - 960}px, ${room.y - 540}px) scale(${mix(1, room.k * 0.92, go)}) rotate(${-1.6 * go}deg)`, filter: go > 0.02 ? `drop-shadow(0 26px 30px rgba(30,15,5,${0.45 * go}))` : undefined}}>
      <div style={{position: 'absolute', inset: -34 * go, background: '#DDE4E4', clipPath: go > 0.02 ? torn(4, 0.9) : undefined}} /><div style={{...full, overflow: 'hidden'}}><Img src={staticFile(`cut/sixty/bg_${n}.jpg`)} style={{width: 1920, height: 1080}} /><Img src={staticFile('cut/room_empty.jpg')} style={{...full, width: 1920, height: 1080, opacity: lin(go, 0.001, 0.014), filter: `brightness(${1 - 0.1 * go}) saturate(${1 - 0.45 * go})`}} /></div></div>
    {/* clock */}
    <div style={at(-1268, -10, 260, 600, 600, 0, {opacity: lin(t, 2.05, 2.35) * gl, filter: 'drop-shadow(0 22px 20px rgba(30,15,5,.45))'})}><svg width={600} height={600} style={{overflow: 'visible', transform: `rotate(${mix(-20, 0, ap(t, 2.05, 0.8))}deg)`}}>
      <defs><linearGradient id="ember" gradientUnits="userSpaceOnUse" x1={0} y1={C - 206} x2={0} y2={C + 206}><stop offset="0" stopColor="#E09A4A" /><stop offset=".55" stopColor="#CC7D2B" /><stop offset="1" stopColor="#9C5817" /></linearGradient><linearGradient id="face" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#DCE4E4" /><stop offset="1" stopColor="#A9B7B9" /></linearGradient></defs>
      <circle cx={C} cy={C} r={300} fill={K.ink} /><circle cx={C} cy={C} r={284} fill="url(#face)" /><path d={arc(min, 206)} fill="url(#ember)" opacity={min > 0 ? 1 : 0} />
      {Array.from({length: 60}, (_, i) => <path key={i} d={tick(i)} stroke={i < sec ? '#A3262A' : '#8C9FA3'} strokeWidth={i % 5 ? 9 : 14} strokeLinecap="round" />)}
      <path d={`M${C} ${C}L${C + Math.sin(min * 2 * Math.PI) * 190} ${C - Math.cos(min * 2 * Math.PI) * 190}`} stroke={K.ink} strokeWidth={18} strokeLinecap="round" /><path d={`M${C} ${C}L${C + Math.sin((sec / 60) * 2 * Math.PI) * 236} ${C - Math.cos((sec / 60) * 2 * Math.PI) * 236}`} stroke="#A3262A" strokeWidth={8} strokeLinecap="round" /><circle cx={C} cy={C} r={20} fill={K.ink} /></svg></div>
    <div style={at(-1268, 402, 240, 900, 130, 0, {opacity: gl * ap(t, 2.3, 0.4) * (1 - lin(t, 5.6, 6.2))})}><div style={{display: 'flex', justifyContent: 'center'}}><div dir="rtl" style={{background: K.ink, color: K.paper, fontFamily: 'Safaa', fontSize: 66, lineHeight: 1.5, padding: '4px 44px 10px', clipPath: torn(7, 3)}}>{t < 3.8 ? <>الدقيقة: <b style={{color: OR}}>{sec}</b> ثانية</> : <>الساعة: <b style={{color: OR}}>{Math.max(1, Math.round(min * 60))}</b> دقيقة</>}</div></div></div>
    <Svg>{thr.k > 0 && go > 0.05 && <><path d={thr.d} fill="none" stroke="rgba(40,15,5,.35)" strokeWidth={7} pathLength={1} strokeDasharray={`${thr.k} 2`} transform="translate(5 9)" opacity={gl} /><Ink d={thr.d} k={thr.k} w={6} c={OR} o={gl} /></>}</Svg>
    {/* tablet */}
    <div style={at(1320, -60, 330, 760, 526, 2.2, {opacity: lin(t, 1.0, 1.6) * gl, filter: 'drop-shadow(0 26px 22px rgba(30,15,5,.55))'})}><Img src={pic('tablet.png')} style={{width: 760}} />
      <svg width={760} height={526} style={{position: 'absolute', inset: 0, overflow: 'visible'}}><Ink d={loop(214, 96, 214, 62, 2)} k={ap(t, 6.7, 0.7)} w={11} c={OR} /></svg></div>
    <div style={at(1345, 338, 300, 1000, 230, 0, {opacity: gl * ap(t, 6.5, 0.45)})}><div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
      <div dir="rtl" style={{background: K.ink, color: K.paper, fontFamily: 'Safaa', fontSize: 66, lineHeight: 1.5, padding: '4px 44px 10px', clipPath: torn(3, 3)}}>ورثناها من <b style={{color: OR}}>البابليين</b></div>
      <div dir="rtl" style={{color: '#F4FAFB', fontFamily: 'Cairo', fontWeight: 800, fontSize: 44, whiteSpace: 'nowrap'}}>العراق زمان · المصدر: جامعة سانت أندروز</div></div></div>
    {/* grain on the paper world only: his face keeps every detail of the recording (Aly 2026-12-27) */}
    {go > 0 && <Grain o={0.3 * go} paper={0.35 * go} />}
    {/* him, always the nearest sharp layer, feet stay on the frame edge */}
    <div style={{position: 'absolute', left: 0, bottom: 0, width: 1920, height: 1080, transformOrigin: '50% 100%', transform: `translateX(${me.x - 960}px) scale(${me.k})`, opacity: go > 0 ? 1 : 0, filter: `drop-shadow(${18 * go}px ${10 * go}px ${24 * go}px rgba(20,8,0,${0.5 * go}))`}}><Img src={staticFile(`cut/sixty/me_${n}.webp`)} style={{width: 1920, height: 1080}} /></div>
    {/* out of focus foreground = depth */}
    {([[-1050, 560, -620, 'small1', 520, 0], [900, 610, -700, 'small3', 560, 40], [1700, 520, -520, 'big', 420, 10]] as [number, number, number, string, number, number][]).map(([X, Y, Z, s, w, r], i) => <div key={i} style={at(X, Y, Z, w, w * 0.8, r, {opacity: go, filter: 'blur(13px) brightness(.55)'})}><Img src={staticFile(`b3d/${s}.png`)} style={{width: w}} /></div>)}
  </div>);
};
