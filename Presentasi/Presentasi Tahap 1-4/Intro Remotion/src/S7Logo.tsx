import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, INOUT, OUT, IN, MONO, sec, clamp01} from './util';

/** Kilatan emas yang menelan kolase (10,6 sampai 11,7 detik), lalu gelap kebiruan */
export const Flash: React.FC = () => {
  const f = useCurrentFrame();
  if (f < sec(10.6) || f > sec(11.8)) return null;
  const up = prog(f, 10.7, 11.15, IN);
  const down = prog(f, 11.2, 11.75, INOUT);
  const o = up * (1 - down);
  const navy = prog(f, 11.2, 11.7, INOUT);
  return (
    <>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% 50%, #fffbe8 0%, #ffd388 35%, #f08a3c 80%)`, opacity: o}} />
      <AbsoluteFill style={{background: 'radial-gradient(1100px 700px at 50% 50%, #1b1c2b, #0d0e17 70%)', opacity: navy * up}} />
    </>
  );
};

/** Kilau bintang empat sudut berpendar ungu dan biru, 11,5 sampai 12,4 detik */
export const Spark: React.FC = () => {
  const f = useCurrentFrame();
  if (f < sec(11.5) || f > sec(12.5)) return null;
  const k = prog(f, 11.5, 12.0, OUT);
  const gone = prog(f, 12.1, 12.45, INOUT);
  const s = k * (1 - gone * 0.6);
  const pts = '0,-150 14,-14 150,0 14,14 0,150 -14,14 -150,0 -14,-14';
  return (
    <AbsoluteFill style={{background: 'radial-gradient(1100px 700px at 50% 50%, #1b1c2b, #0d0e17 70%)', opacity: 1 - gone}}>
      <svg width={W} height={H} viewBox={`${-W / 2} ${-H / 2} ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <defs><radialGradient id="sg"><stop offset="0" stopColor="#c9a0ff" stopOpacity=".9" /><stop offset="1" stopColor="#7db4ff" stopOpacity="0" /></radialGradient></defs>
        <circle r={260 * s} fill="url(#sg)" opacity={0.5} />
        <g transform={`scale(${s * 1.0}) rotate(${lerp(-40, 0, k)})`} style={{filter: 'drop-shadow(0 0 22px rgba(181,123,255,.95)) drop-shadow(0 0 50px rgba(125,180,255,.7))'}}>
          <polygon points={pts} fill="#e8d6ff" />
        </g>
      </svg>
    </AbsoluteFill>
  );
};

/** Lencana logo "AI" rancangan sendiri: kotak bulat, huruf A dengan palang berupa garis ramalan, huruf I, titik sensor */
export const Logo: React.FC = () => {
  const f = useCurrentFrame();
  if (f < sec(12.15)) return null;
  const appear = prog(f, 12.15, 12.7, OUT);
  const box = prog(f, 12.25, 13.0, OUT);
  const letters = prog(f, 12.9, 13.7, OUT);
  const settle = prog(f, 13.6, 14.5, INOUT); // 0 = neon, 1 = putih
  const sweep = prog(f, 14.7, 15.4, INOUT);
  const S = 1.85; // skala lencana
  const A = 'M-62,40 L-32,-40 L-2,40';
  const cross = 'M-50,25 L-40,25 L-33,9 L-25,35 L-19,22 L-13,22';
  return (
    <AbsoluteFill style={{background: 'radial-gradient(1100px 700px at 50% 50%, #1b1c2b, #0d0e17 70%)', opacity: appear}}>
      <svg width={W} height={H} viewBox={`${-W / 2} ${-H / 2} ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <defs>
          <linearGradient id="neon" gradientUnits="userSpaceOnUse" x1="-110" y1="-110" x2="110" y2="110">
            <stop offset="0" stopColor={`rgb(${Math.round(lerp(255, 255, settle))},${Math.round(lerp(150, 255, settle))},${Math.round(lerp(90, 255, settle))})`} />
            <stop offset=".5" stopColor={`rgb(${Math.round(lerp(120, 255, settle))},${Math.round(lerp(180, 255, settle))},255)`} />
            <stop offset="1" stopColor={`rgb(${Math.round(lerp(190, 255, settle))},${Math.round(lerp(120, 255, settle))},255)`} />
          </linearGradient>
          <clipPath id="badge"><rect x={-110} y={-110} width={220} height={220} rx={48} /></clipPath>
          <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset=".5" stopColor="#fff" stopOpacity=".55" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
        </defs>
        <g transform={`scale(${S * lerp(1.22, 1, OUT(clamp01((f - sec(12.15)) / sec(1.2))))})`}>
          {/* pendar neon di belakang */}
          <g style={{filter: `blur(${lerp(14, 6, settle)}px)`}} opacity={(1 - settle) * 0.95}>
            <rect x={-110} y={-110} width={220} height={220} rx={48} fill="none" stroke="url(#neon)" strokeWidth={14} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - box} />
          </g>
          <rect x={-110} y={-110} width={220} height={220} rx={48} fill={`rgba(14,15,26,${0.9 * box})`} stroke="url(#neon)" strokeWidth={lerp(7, 4, settle)} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - box} />
          {/* isi lencana menyala lembut selama neon */}
          <rect x={-110} y={-110} width={220} height={220} rx={48} fill="url(#neon)" opacity={(1 - settle) * 0.16 * box} />
          <g stroke="url(#neon)" strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" fill="none" style={{filter: settle < 1 ? `drop-shadow(0 0 ${lerp(10, 0, settle)}px rgba(160,200,255,.9))` : undefined}}>
            <path d={A} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - prog(f, 12.9, 13.35)} />
            <path d={cross} strokeWidth={6} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - prog(f, 13.2, 13.7)} />
            <path d="M38,-40 L38,40" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - prog(f, 13.05, 13.5)} />
          </g>
          <circle cx={72} cy={72} r={10} fill="none" stroke="url(#neon)" strokeWidth={4} opacity={letters} />
          <circle cx={72} cy={72} r={3.5} fill="url(#neon)" opacity={letters} />
          {/* kilau cahaya melintas */}
          <g clipPath="url(#badge)"><rect x={lerp(-260, 260, sweep)} y={-140} width={90} height={280} fill="url(#shine)" transform={`skewX(-18)`} opacity={sweep > 0 && sweep < 1 ? 1 : 0} /></g>
        </g>
        <text y={lerp(300, 292, letters)} textAnchor="middle" fontFamily={MONO} fontSize={22} letterSpacing={9} fill="rgba(196,220,255,.7)" opacity={prog(f, 13.9, 14.6)}>PERAMALAN PM2.5 BEIJING</text>
      </svg>
    </AbsoluteFill>
  );
};
