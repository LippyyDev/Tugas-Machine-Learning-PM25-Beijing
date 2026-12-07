import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, sec, prog, clamp01, IN, INOUT, OUT} from './util';
import {Chips} from './S1Chips';
import {Emblem} from './S2Emblem';
import {Ribbons} from './S3Ribbons';
import {Skyline} from './S4Skyline';
import {Frame} from './S5Frame';
import {Collage} from './S6Collage';
import {Flash, Spark, Logo} from './S7Logo';

/** Penampil lapisan: tampil hanya di jendela [a,b] detik, dengan memudar masuk dan keluar */
const Layer: React.FC<{a: number; b: number; fin?: number; fout?: number; children: React.ReactNode}> = ({a, b, fin = 0.2, fout = 0.2, children}) => {
  const f = useCurrentFrame();
  if (f < sec(a) || f > sec(b)) return null;
  const o = Math.min(clamp01((f - sec(a)) / sec(fin || 0.001)), clamp01((sec(b) - f) / sec(fout || 0.001)));
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};

export const Intro: React.FC = () => {
  const f = useCurrentFrame();
  // Lompatan menyapu (whip) antara slide bingkai (S5) dan kolase (S6) pada 8,8 sampai 9,1 detik
  const whip = prog(f, 8.78, 9.08, INOUT);
  const whipBlur = Math.sin(Math.PI * whip) * 26;
  // Pemudaran akhir ke latar halaman slide
  const fade = prog(f, 15.62, 15.95, INOUT);

  return (
    <AbsoluteFill style={{background: C.bg, overflow: 'hidden'}}>
      <Layer a={1.0} b={2.9} fin={0.35} fout={0.4}><Chips /></Layer>
      <Layer a={2.45} b={4.5} fin={0.01} fout={0.25}><Emblem /></Layer>
      <Layer a={4.3} b={6.0} fin={0.25} fout={0.25}><Ribbons /></Layer>
      <Layer a={5.8} b={7.6} fin={0.25} fout={0.25}><Skyline /></Layer>
      <Layer a={7.4} b={9.1} fin={0.25} fout={0.01}>
        <AbsoluteFill style={{transform: `translateX(${-whip * 2300}px)`, filter: `blur(${whipBlur}px)`}}><Frame /></AbsoluteFill>
      </Layer>
      <Layer a={8.78} b={11.75} fin={0.01} fout={0.01}>
        <AbsoluteFill style={{transform: `translateX(${(1 - whip) * 2300}px)`, filter: `blur(${whipBlur}px)`}}><Collage /></AbsoluteFill>
      </Layer>
      <Flash />
      <Spark />
      <Logo />
      <AbsoluteFill style={{background: C.bg, opacity: fade, pointerEvents: 'none'}} />
    </AbsoluteFill>
  );
};
