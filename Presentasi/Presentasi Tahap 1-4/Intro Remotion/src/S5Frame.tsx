import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, rnd, LIN, OUT, INOUT, MONO, sec} from './util';

const hist = (k: number) => 0.52 + 0.2 * Math.sin(k * 0.33) + 0.1 * Math.sin(k * 0.9 + 1) + 0.05 * Math.sin(k * 2.1);

/** Adegan 5: bingkai berpilar, jendela ramalan: riwayat, garis putus t sampai t+24, dua sensor */
export const Frame: React.FC = () => {
  const f = useCurrentFrame();
  const zoom = lerp(0.9, 1.22, prog(f, 7.4, 9.0, LIN));
  const drawH = prog(f, 7.55, 8.2, OUT);
  const drawF = prog(f, 8.1, 8.75, OUT);
  const X0 = 480, X1 = 1440, Y0 = 280, Y1 = 780;
  const px = (k: number) => X0 + ((X1 - X0) * k) / 100;
  const py = (v: number) => Y1 - v * (Y1 - Y0);
  const n = 62; // titik riwayat
  const pastPts = Array.from({length: n + 1}, (_, k) => `${px(k)},${py(hist(k))}`);
  const futPts = Array.from({length: 38 + 1}, (_, k) => `${px(n + k)},${py(hist(n + k) + 0.04 * Math.sin(k * 0.5))}`);
  const band = [
    ...Array.from({length: 39}, (_, k) => `${px(n + k)},${py(hist(n + k) + 0.015 * k + 0.03)}`),
    ...Array.from({length: 39}, (_, k) => `${px(n + 38 - k)},${py(hist(n + 38 - k) - 0.015 * (38 - k) - 0.03)}`),
  ];
  const col = (x: number) => (
    <g transform={`translate(${x},0)`}>
      <rect x={-70} y={140} width={140} height={800} fill="url(#stone)" />
      <rect x={-96} y={110} width={192} height={44} rx={6} fill="#98a4c8" />
      <rect x={-96} y={926} width={192} height={44} rx={6} fill="#98a4c8" />
      {[-40, -14, 14, 40].map((dx) => <line key={dx} x1={dx} y1={170} x2={dx} y2={910} stroke="rgba(20,24,50,.28)" strokeWidth={3} />)}
    </g>
  );
  return (
    <AbsoluteFill style={{background: 'linear-gradient(180deg,#1f2a60 0%,#4b63ad 45%,#a9bff0 100%)'}}>
      <div style={{position: 'absolute', left: 1260, top: 90, width: 420, height: 200, borderRadius: 200, background: 'rgba(255,255,255,.16)', filter: 'blur(40px)'}} />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <defs>
          <linearGradient id="stone" x1="0" x2="1"><stop offset="0" stopColor="#7e8ab4" /><stop offset=".5" stopColor="#c4cdee" /><stop offset="1" stopColor="#6f7aa3" /></linearGradient>
          <linearGradient id="bandg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffd08a" stopOpacity=".55" /><stop offset="1" stopColor="#ffd08a" stopOpacity=".12" /></linearGradient>
        </defs>
        <g transform={`translate(960,540) scale(${zoom}) translate(-960,-540)`}>
          {/* lengkung atas */}
          <path d="M270,160 Q960,-90 1650,160 L1650,230 Q960,10 270,230 Z" fill="#8c98c2" opacity={0.9} />
          {col(330)}{col(1590)}
          {/* panel jendela */}
          <rect x={X0 - 60} y={Y0 - 70} width={X1 - X0 + 120} height={Y1 - Y0 + 140} rx={24} fill="rgba(10,16,44,.78)" stroke="rgba(196,220,255,.55)" strokeWidth={3} />
          {[0.25, 0.5, 0.75].map((v) => <line key={v} x1={X0} x2={X1} y1={py(v)} y2={py(v)} stroke="rgba(196,220,255,.14)" />)}
          <polygon points={band.join(' ')} fill="url(#bandg)" opacity={drawF} />
          <polyline points={pastPts.join(' ')} fill="none" stroke={C.blueHi} strokeWidth={6} strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - drawH} />
          <polyline points={futPts.join(' ')} fill="none" stroke={C.amber} strokeWidth={6} strokeDasharray="14 12" strokeLinejoin="round" opacity={drawF} />
          {/* penanda t dan t+24 */}
          <line x1={px(n)} x2={px(n)} y1={Y0 - 30} y2={Y1 + 30} stroke="#fff" strokeWidth={2.5} strokeDasharray="4 8" opacity={drawH} />
          <text x={px(n)} y={Y0 - 44} textAnchor="middle" fontFamily={MONO} fontSize={26} letterSpacing={3} fill="#fff" opacity={drawH}>t</text>
          <text x={px(100)} y={Y0 - 44} textAnchor="end" fontFamily={MONO} fontSize={26} letterSpacing={3} fill={C.amber} opacity={drawF}>t + 24 jam</text>
          <circle cx={px(n)} cy={py(hist(n))} r={12} fill="#fff" opacity={drawH} />
          <circle cx={px(100)} cy={py(hist(100))} r={14} fill={C.amber} stroke="#fff" strokeWidth={3} opacity={drawF} />
          {/* dua sensor berpasangan */}
          {[0, 1].map((s) => {
            const cx = 700 + s * 520, cy = 880 + Math.sin(f / 10 + s * 2) * 6;
            return <g key={s} opacity={prog(f, 7.8, 8.3)}><circle cx={cx} cy={cy} r={16} fill="none" stroke={s ? C.amber : C.blueHi} strokeWidth={4} /><circle cx={cx} cy={cy} r={6} fill={s ? C.amber : C.blueHi} /></g>;
          })}
          <text x={1060} y={Y1 + 52} textAnchor="middle" fontFamily={MONO} fontSize={20} letterSpacing={4} fill="rgba(255,255,255,.6)" opacity={drawF}>NAIVE · RIDGE</text>
        </g>
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(8,10,34,.55))'}} />
    </AbsoluteFill>
  );
};
