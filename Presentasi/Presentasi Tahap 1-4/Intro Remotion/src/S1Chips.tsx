import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, INOUT, OUT, IN, MONO} from './util';

const POL = ['PM2.5', 'PM10', 'SO2', 'NO2', 'CO', 'O3'];
const GLOW = ['#ff7ad9', '#d97bff', '#b57bff', '#8f9bff', '#7db4ff', '#5eead4'];

/** Adegan 1: enam polutan menyala berwarna, memutih, lalu menyatu jadi satu titik cahaya */
export const Chips: React.FC = () => {
  const f = useCurrentFrame();
  const white = prog(f, 1.55, 2.0, INOUT);
  const merge = prog(f, 2.0, 2.5, INOUT);
  const out = prog(f, 2.45, 2.9, OUT);
  return (
    <AbsoluteFill style={{background: `radial-gradient(1100px 700px at 50% 50%, #1b1c2b, #0d0e17 70%)`}}>
      {POL.map((p, i) => {
        const appear = prog(f, 1.0 + i * 0.06, 1.4 + i * 0.06);
        const baseX = (i - 2.5) * 150;
        const x = lerp(baseX, 0, merge);
        const col = white > 0.5 ? '#ffffff' : GLOW[i];
        const mix = (a: number, b: number) => lerp(a, b, white);
        const size = lerp(26, 8, merge) + (merge >= 1 ? out * 40 : 0);
        return (
          <React.Fragment key={p}>
            <div style={{position: 'absolute', left: W / 2 + x, top: H / 2, width: size, height: size, marginLeft: -size / 2, marginTop: -size / 2,
              borderRadius: '50%', background: white > 0.02 ? `rgb(255,255,${255})` : col, opacity: appear * (1 - out * 0.0),
              boxShadow: `0 0 ${lerp(36, 17, white)}px ${mix(8, 2)}px ${white > 0.5 ? 'rgba(255,255,255,.55)' : GLOW[i] + 'cc'}`,
              transform: `scale(${1 + Math.sin(f / 5 + i) * 0.06})`}} />
            <div style={{position: 'absolute', left: W / 2 + baseX, top: H / 2 + 50, transform: 'translateX(-50%)', fontFamily: MONO, fontSize: 20, letterSpacing: 3,
              color: 'rgba(255,255,255,.7)', opacity: appear * (1 - merge)}}>{p}</div>
          </React.Fragment>
        );
      })}
      {/* cahaya titik akhir sebelum jendela melebar */}
      <div style={{position: 'absolute', left: W / 2, top: H / 2, width: 20, height: 20, marginLeft: -10, marginTop: -10, borderRadius: '50%', background: '#fff',
        opacity: merge, boxShadow: `0 0 ${40 + out * 160}px ${10 + out * 70}px rgba(160,200,255,${0.7})`, transform: `scale(${1 + out * 14})`}} />
    </AbsoluteFill>
  );
};
