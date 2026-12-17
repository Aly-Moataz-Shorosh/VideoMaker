import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, useCurrentFrame} from 'remotion';
import {C, Grain, TimeCtx, bubble, img, lin, soft} from './kit';
import {Kin, Lyric} from './Kinetic';
import {BtsScene, JarScene, PileScene} from './opening';
import {SongScene} from './song';
import {FollowCard, FollowStrip, NileScene, RealPage, Stamp} from './youssef';

// FINAL timeline: his edit, with the song cut in after «كانت هتفرق في الوداع» (frame F0). F0 sits in the silence after his last letter. Everything else is addressed in SOURCE seconds.
export const F0 = 2978, SONG = 314, SRC = 8298, TOTAL = SRC + SONG;
export const srcOf = (f: number) => (f < F0 ? f / 30 : f < F0 + SONG ? F0 / 30 : (f - SONG) / 30);
export const frameOf = (s: number) => { const f = Math.round(s * 30); return f < F0 ? f : f + SONG; };

const scaled = (d: string, s: number, x: number, y: number) => { let i = 0; return d.replace(/-?\d+(\.\d+)?/g, (n) => (Number(n) * s + (i++ % 2 ? y : x)).toFixed(1)); };
const clipAt = (kind: 'bubble' | 'circle', p: number, x: number, y: number) => kind === 'circle' ? `circle(${(p * 2100).toFixed(1)}px at ${x}px ${y}px)` : `path('${scaled(bubble(210, 230).d, p * 17, x, y)}')`;
/** a scene that opens out of a shape in the shot before it, and (close) folds back into him */
const Rev: React.FC<{T: number; a: number; b: number; x?: number; y?: number; kind?: 'bubble' | 'circle'; close?: [number, number]; rim?: string[]; children: React.ReactNode}> = ({T, a, b, x = 540, y = 900, kind = 'circle', close, rim = [C.peach, C.cream], children}) => {
  if (T < a || T >= b) return null;
  const D = 0.42, p = (d: number) => { const q = lin(T, a + d, a + d + D); return q * q * (2.2 - 1.2 * q); };
  const out = close ? 1 - soft(lin(T, b - 0.3, b)) : 1;
  if (close && T > b - 0.3) return <AbsoluteFill style={{clipPath: `circle(${(out * 1500).toFixed(1)}px at ${close[0]}px ${close[1]}px)`}}>{children}</AbsoluteFill>;
  const main = p(0.1);
  return (<>{main < 1 && rim.map((c, i) => <AbsoluteFill key={i} style={{background: c, clipPath: clipAt(kind, p(i * 0.05), x, y)}} />)}
    {main > 0 && <AbsoluteFill style={{clipPath: main < 1 ? clipAt(kind, main, x, y) : undefined}}>{children}</AbsoluteFill>}</>);
};

const TALK = (T: number) => { // calm push in on every return to him, never the same framing twice in a row
  const seg: [number, number, number, number][] = [[0, 1.4, 1.02, 1.07], [9.3, 12.3, 1.12, 1.17], [95, 99.2, 1.03, 1.1], [125, 128, 1.1, 1.14]];
  const s = seg.find((k) => T >= k[0] && T < k[1]); return s ? s[2] + (s[3] - s[2]) * lin(T, s[0], s[1]) : 1.04; };

export const Main: React.FC = () => {
  const f = useCurrentFrame(), T = srcOf(f), inSong = f >= F0 && f < F0 + SONG, sg = (f - F0) / 30;
  const drawn = (T > 1.1 && T < 9.5) || (T > 127.5 && T < 143.6);
  return (
    <AbsoluteFill style={{background: C.deep}}>
      <AbsoluteFill style={{transform: `scale(${TALK(T).toFixed(4)})`, transformOrigin: '54% 42%'}}>
        <Sequence durationInFrames={F0}><OffthreadVideo src={img('edited.mp4')} muted style={{width: 1080, height: 1920}} /></Sequence>
        <Sequence from={F0 + SONG}><OffthreadVideo src={img('edited.mp4')} startFrom={F0} muted style={{width: 1080, height: 1920}} /></Sequence>
      </AbsoluteFill>
      <AbsoluteFill style={{background: `linear-gradient(180deg, rgba(5,4,54,0) 52%, rgba(5,4,54,.62) 74%, rgba(5,4,54,.8) 100%)`}} />
      {!inSong && T > 96 && T < 99.2 && <AbsoluteFill style={{background: C.deep, opacity: 0.45 * lin(T, 97.4, 99.1)}} />}
      <TimeCtx.Provider value={inSong ? sg : T}>
        {!inSong && <>
          <Rev T={T} a={0.84} b={5.62} kind="bubble" x={600} y={960}><PileScene /></Rev>
          <Rev T={T} a={5.18} b={9.62} y={790} close={[580, 800]}><JarScene /></Rev>
          <Rev T={T} a={11.78} b={15} x={540} y={1250} rim={[C.teal, C.navy]}><BtsScene from={frameOf(11.85)} /></Rev>
          <Rev T={T} a={127.12} b={129.35} kind="bubble" x={600} y={960}><FollowCard at={127.3} out={129.35} /></Rev>
          <Rev T={T} a={128.95} b={143.5} x={240} y={1260} rim={[C.peach, C.pink]}><NileScene /></Rev>
        </>}
        {inSong && <Sequence from={F0} durationInFrames={SONG}><SongScene from={0} dur={SONG} /></Sequence>}
        {(drawn || (inSong && sg > 3)) && <Grain />}
        {!inSong ? <>
          <Kin g="الكام@0:l يوم@.32:l / اللي@.46 فاتوا@.6:a" out={0.94} />
          <Kin g="جمعت@.94 كل@1.4:l / المحادثات@1.7:A / وكل_الشاتس@2.32 بتاعتي@3.04:l" out={3.34} y={330} s={0.84} />
          <Kin g="من@3.34:l 2010@3.72:N / لـ@4.04:l 2026@4.3:N" out={5.4} y={340} s={0.9} />
          <Kin g="كل@5.6:l رسالة@5.8:a / بعتّها@6.22 واتبعتت_لي@6.68" out={7.2} y={330} s={0.95} />
          <Kin g="على@7.2:l واتساب@7.54 / وفيسبوك@7.98 / وإنستجرام@8.54 وتويتر@9.1" out={9.55} y={320} s={0.85} />
          <Kin g="وخدت@9.64:l كل@9.96:l / البيانات@10.28:a / والمعلومات@10.84 / الضخمة_دي@11.28:A" out={11.88} y={1330} s={0.92} />
          <Kin g="وقعدت@11.92:l أنا@12.42 / وكلود@12.6:A وكودكس@13.3:a" out={14.0} y={360} />
          <Kin g="نتكلم@14.02 / مع_بعض@14.52:a" out={15} y={360} />
          <Kin g="ونتعلّم@96.1:l حاجة@96.78:l / حتى@97.06 من_أغنية@97.32:a" out={97.88} />
          <Kin g="مية_مية@97.9:A / كانت@98.28 هتفرق@98.44 / في@98.7:l الوداع@98.8:A" out={99.25} />
          <Kin g="يعني@125.7:l مثلاً@126.1:l / تعالوا@126.42 نشوف@126.74 / حكايتي@126.9:a" out={127.28} />
          <Kin g="مع@127.28:l يوسف_محمد@127.44:A" out={128.06} y={290} />
          <Kin g="أول_حاجة@128.08:l / بعتّهاله@128.54:a" out={129.04} y={290} />
          <Kin g="كان_على@129.06:l / براوزر@129.38 جديد@129.74 / اسمه@130.02:l RockMelt@130.32:L" out={130.76} x={410} y={370} s={0.82} stag={30} />
          <Kin g="وفاكر@130.78:l إني_كنت@131.2:l / محبّه_أوي@131.54:A / البراوزر_ده@131.92" out={132.42} x={410} y={370} s={0.82} stag={30} />
          <Kin g="وعلى_فكرة@132.44:l / قعدت_عليه@133.02 / كتير_جداً@133.5:a" out={133.98} x={410} y={370} s={0.82} stag={30} />
          <Kin g="وكنت@134:l مضايق_أوي@134.42 / إن_هو@134.9:l وقف@135.14:A" out={135.5} x={410} y={350} s={0.82} stag={30} />
          <Kin g="واضطريت@135.52 أروح@135.94:l / لكروم@136.14:a" out={136.52} x={410} y={350} s={0.82} stag={30} />
          <Kin g="وكمان@136.54:l هيوضّح_لنا@137.02:l / كام_ألف_رسالة@137.76:a / اتكلمنا_فيها@138.72" out={139.4} x={410} y={370} s={0.82} stag={30} />
          <Kin g="ساعة@139.75 فويس_نوتس@140.3:a" out={141.2} x={400} y={560} s={0.82} />
          <Kin g="رسالة@142.24 فيها@142.94:l ضحك@143.14:A" out={143.47} x={400} y={560} s={0.82} />
          <RealPage n={2} at={129.5} out={136.6} /><RealPage n={3} at={137.1} out={143.5} />
          <Stamp at={129.95} out={132.4} a="15 APR" b="2012" x={540} y={800} />
          <FollowStrip at={129.6} out={134.2} />
        </> : <>
          <Lyric g="عيشوا@.07 بذمة@.6 وودّعوا@1.05" out={1.62} y={1330} />
          <Lyric g="كل@1.67 حاجة@2.11 بتعملوها@2.59" out={3.26} y={330} />
          <Lyric g="وكل@3.33 حد@3.69 بتشوفوه@4.11" out={4.82} y={330} />
          <Lyric g="وكل@4.89 كلمة@5.27 بتقولوها@5.73" out={6.38} y={330} />
          <Lyric g="وكل@6.45 لحن@6.83 بتسمعوه@7.27" out={8.4} y={330} />
          <Lyric g="وه@8.55 وه@9.3 وه@10.02" out={10.46} y={330} />
        </>}
      </TimeCtx.Provider>
    </AbsoluteFill>);
};
