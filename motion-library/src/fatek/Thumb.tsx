// «فاتك إيه؟» THUMBNAIL template (Aly 2026-11-30): catchy, built from the biggest things in the episode, and the SAME show identity
// every week (logo top-right, navy + lime + torn paper, EP chip) so viewers know the show at a glance. Render a still at 1920x1080.
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {z} from 'zod';
import {C, fatekFontCss, tornPoly} from './Sting';
import {Logo} from './Show';

const PAPER = staticFile('projects/fatek/paper.jpg');
const GRAIN = staticFile('projects/fatek/grain.png');
export const thumbSchema = z.object({
  bg: z.string().default('projects/fatek/thumb/ep01_math.png'),
  headline: z.string().default('الـ AI حلّ مسألة عمرها 167 سنة!'),
  cards: z.array(z.object({src: z.string(), x: z.number(), y: z.number(), w: z.number(), h: z.number(), rot: z.number(), tag: z.string().default('')})).default([]),
  toon: z.string().default('projects/fatek/thumb/toon_point.png'),
  ep: z.string().default('01'),
});
export const FatekThumb: React.FC<z.infer<typeof thumbSchema>> = ({bg, headline, cards, toon, ep}) => (
  <AbsoluteFill style={{background: C.ink, overflow: 'hidden'}}>
    <style>{fatekFontCss}</style>
    <Img src={staticFile(bg)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(.75) saturate(1.15)'}} />
    <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(11,16,38,.15) 0%, rgba(11,16,38,.55) 55%, rgba(11,16,38,.92) 100%)'}} />
    <AbsoluteFill style={{backgroundImage: `url(${GRAIN})`, opacity: .18, mixBlendMode: 'overlay'}} />
    {cards.map((c, i) => <div key={i} style={{position: 'absolute', left: c.x, top: c.y, width: c.w, height: c.h, transform: `rotate(${c.rot}deg)`,
      border: `10px solid ${C.lime}`, borderRadius: 18, overflow: 'hidden', boxShadow: '0 30px 60px rgba(0,0,0,.7), 0 0 40px rgba(200,255,46,.35)', background: '#000'}}>
      <Img src={staticFile(c.src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      {c.tag && <div style={{position: 'absolute', left: 0, bottom: 0, background: C.blue, color: '#fff', fontFamily: 'Montserrat', fontWeight: 900, fontSize: 46, padding: '4px 18px'}}>{c.tag}</div>}
    </div>)}
    {/* show identity: logo top-right, small (same place every episode) */}
    <AbsoluteFill style={{transform: 'translate(560px, -380px) scale(.42)'}}><Logo t={1} /></AbsoluteFill>
    {/* headline on torn paper */}
    <div style={{position: 'absolute', right: 70, top: 640, maxWidth: 1180, background: `url(${PAPER})`, clipPath: tornPoly(901, 2, 44), padding: '26px 54px 40px',
      transform: 'rotate(-2deg)', boxShadow: '0 30px 60px rgba(0,0,0,.6)'}}>
      <span style={{fontFamily: 'Safaa', fontSize: 118, color: C.ink, lineHeight: 1.12, direction: 'rtl', display: 'block', textAlign: 'right'}}>{headline}</span>
    </div>
    {/* his cartoon points at the news */}
    <Img src={staticFile(toon)} style={{position: 'absolute', left: -30, bottom: -10, height: 760, filter: 'drop-shadow(0 20px 40px rgba(0,0,0,.6))'}} />
    <div style={{position: 'absolute', left: 50, top: 46, background: C.lime, color: C.ink, fontFamily: 'Montserrat', fontWeight: 900, fontSize: 64, padding: '4px 26px',
      clipPath: 'polygon(5% 0, 100% 0, 95% 100%, 0 100%)'}}>EP {ep}</div>
  </AbsoluteFill>
);
