import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, rnd, STASIUN, LIN, OUT, MONO, sec} from './util';

const COLW = 330;

/** Adegan 3: 12 pita deret waktu, satu per stasiun, kamera menyusur ke kanan */
export const Ribbons: React.FC = () => {
  const f = useCurrentFrame();
  const t = (f - sec(4.3)) / sec(1.7);
  const camX = lerp(-120, -1650, prog(f, 4.3, 6.0, LIN));
  const zoom = lerp(1.35, 1.08, prog(f, 4.3, 5.2));
  const tilt = lerp(-3, 1.5, t);
  const cols = STASIUN.map((name, i) => {
    const x0 = i * COLW;
    const pts: string[] = [];
    const peaks: {x: number; y: number}[] = [];
    for (let k = 0; k <= 60; k++) {
      const x = x0 + (k / 60) * COLW;
      const v = 0.5 + 0.28 * Math.sin(k * 0.23 + i * 1.7 + f / 26) + 0.14 * Math.sin(k * 0.61 + i * 0.9 - f / 17);
      const y = 800 - v * 520 - (i % 3) * 30;
      pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
      if (v > 0.78 && k % 4 === 0) peaks.push({x, y});
    }
    return (
      <g key={name}>
        <rect x={x0 + 6} y={150} width={COLW - 12} height={760} rx={18} fill={`rgba(94,234,212,${0.05 + (i % 2) * 0.03})`} stroke="rgba(94,234,212,.22)" />
        <polygon points={`${x0},880 ${pts.join(' ')} ${x0 + COLW},880`} fill={`url(#g${i % 2})`} opacity={0.75} />
        <polyline points={pts.join(' ')} fill="none" stroke={C.teal} strokeWidth={4} strokeLinejoin="round" />
        {peaks.map((p, j) => (
          <circle key={j} cx={p.x} cy={p.y} r={10 + Math.sin(f / 7 + j + i) * 3} fill={C.amber} stroke="#fff" strokeWidth={2} opacity={0.95} />
        ))}
        {/* daun data */}
        {[0, 1, 2].map((j) => (
          <ellipse key={j} cx={x0 + 60 + j * 100 + Math.sin(f / 30 + j) * 8} cy={210 + ((i + j) % 3) * 36} rx={34} ry={11} fill="rgba(120,230,150,.28)"
            transform={`rotate(${-24 + j * 22 + Math.sin(f / 25 + i) * 6} ${x0 + 60 + j * 100} ${210 + ((i + j) % 3) * 36})`} />
        ))}
        <text x={x0 + 24} y={940} fontFamily={MONO} fontSize={22} letterSpacing={3} fill="rgba(220,255,248,.82)">{String(i + 1).padStart(2, '0')} {name.toUpperCase()}</text>
      </g>
    );
  });
  return (
    <AbsoluteFill style={{background: 'radial-gradient(1200px 800px at 40% 40%, #0f4a3e, #082a24 65%, #041513)'}}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <defs>
          <linearGradient id="g0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5eead4" stopOpacity=".55" /><stop offset="1" stopColor="#5eead4" stopOpacity="0" /></linearGradient>
          <linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#7db4ff" stopOpacity=".5" /><stop offset="1" stopColor="#7db4ff" stopOpacity="0" /></linearGradient>
        </defs>
        <g transform={`translate(${W / 2},${H / 2}) rotate(${tilt}) scale(${zoom}) translate(${camX - W / 2 + 0},${-H / 2})`}>{cols}</g>
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,.55))'}} />
    </AbsoluteFill>
  );
};
