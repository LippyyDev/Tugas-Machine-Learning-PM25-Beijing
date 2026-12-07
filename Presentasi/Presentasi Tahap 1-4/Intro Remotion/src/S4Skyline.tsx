import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, rnd, LIN, OUT, INOUT, MONO, sec} from './util';

const layer = (seed: string, base: number, minH: number, maxH: number, fill: string, win: boolean) => {
  const out: React.ReactNode[] = [];
  let x = -100;
  let n = 0;
  while (x < 3400) {
    const w = 90 + rnd(seed + 'w' + n) * 150;
    const h = minH + rnd(seed + 'h' + n) * (maxH - minH);
    out.push(<rect key={'b' + n} x={x} y={base - h} width={w} height={h + 400} fill={fill} />);
    if (win) {
      for (let r = 0; r < Math.floor(h / 46); r++) for (let c = 0; c < Math.floor(w / 34); c++) {
        if (rnd(seed + n + 'x' + r + c) > 0.55) out.push(<rect key={`w${n}-${r}-${c}`} x={x + 12 + c * 34} y={base - h + 18 + r * 46} width={14} height={20} fill="rgba(255,214,150,.55)" />);
      }
    }
    x += w + 6; n++;
  }
  return out;
};

const FAR = layer('far', 760, 120, 360, '#7d5a4a', false);
const MID = layer('mid', 860, 180, 520, '#4a3430', true);
const NEAR = layer('near', 1000, 160, 640, '#1e1514', true);

/** Adegan 4: langit kota berkabut, tiga lapis gedung berparalaks, partikel PM2.5, alat ukur */
export const Skyline: React.FC = () => {
  const f = useCurrentFrame();
  const p = prog(f, 5.8, 7.6, LIN);
  const haze = prog(f, 5.9, 7.4, INOUT);
  const needle = lerp(-70, 62, prog(f, 6.05, 7.3, INOUT));
  const gx = 1530, gy = 360, R = 190;
  const particles = Array.from({length: 170}, (_, i) => {
    const sp = 0.4 + rnd('ps' + i) * 1.3;
    const x = ((rnd('px' + i) * 2600 - f * sp * 7 * (0.6 + p)) % 2600 + 2600) % 2600 - 300;
    const y = 80 + rnd('py' + i) * 900 + Math.sin(f / 22 + i) * 14;
    const show = rnd('pv' + i) < 0.25 + haze * 0.75;
    return show ? <circle key={i} cx={x} cy={y} r={2 + rnd('pr' + i) * 5.5} fill={`rgba(255,${200 - rnd('pc' + i) * 60},${130},${0.25 + rnd('po' + i) * 0.45})`} /> : null;
  });
  const arcs = ['#5eead4', '#c9e265', '#f5b062', '#ff7a4d', '#ff4d6a', '#b57bff'];
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.amber}ee 0%, #e89a62 38%, #9a6a66 75%, #3a2a3a 100%)`}}>
      <div style={{position: 'absolute', left: 560, top: 190, width: 220, height: 220, borderRadius: '50%', background: '#ffe9c4', filter: 'blur(12px)', opacity: lerp(0.95, 0.5, haze), boxShadow: '0 0 160px 60px rgba(255,220,160,.6)'}} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <g transform={`translate(${-p * 380}, ${lerp(30, -10, p)}) scale(1)`}>{FAR}</g>
        <g transform={`translate(${-p * 760}, ${lerp(20, -20, p)})`}>{MID}</g>
        <g transform={`translate(${-p * 1250}, 0)`}>{NEAR}</g>
        <g>{particles}</g>
        {/* alat ukur */}
        <g transform={`translate(${gx},${gy})`} opacity={prog(f, 6.0, 6.4)}>
          <rect x={-250} y={-250} width={500} height={420} rx={26} fill="rgba(12,10,20,.62)" stroke="rgba(255,255,255,.28)" strokeWidth={2} />
          {arcs.map((c, i) => {
            const a0 = (-180 + i * 30) * Math.PI / 180, a1 = (-180 + (i + 1) * 30 - 2) * Math.PI / 180;
            return <path key={i} d={`M${Math.cos(a0) * R},${Math.sin(a0) * R} A${R},${R} 0 0 1 ${Math.cos(a1) * R},${Math.sin(a1) * R}`} fill="none" stroke={c} strokeWidth={26} />;
          })}
          <g transform={`rotate(${needle})`}><line x1={0} y1={0} x2={0} y2={-R + 10} stroke="#fff" strokeWidth={7} strokeLinecap="round" transform="rotate(0)" /></g>
          <circle r={16} fill="#fff" />
          <text y={92} textAnchor="middle" fontFamily={MONO} fontSize={26} letterSpacing={5} fill="#fff">PM2.5</text>
          <text y={132} textAnchor="middle" fontFamily={MONO} fontSize={18} letterSpacing={3} fill="rgba(255,255,255,.6)">µg/m³ · ilustrasi</text>
        </g>
      </svg>
      <AbsoluteFill style={{background: `rgba(230,150,80,${0.12 + haze * 0.22})`, mixBlendMode: 'multiply'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 50%, rgba(20,8,10,.5))'}} />
    </AbsoluteFill>
  );
};
