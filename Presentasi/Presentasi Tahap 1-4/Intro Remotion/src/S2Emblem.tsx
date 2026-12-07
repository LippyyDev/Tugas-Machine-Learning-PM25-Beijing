import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, rnd, OUT, INOUT, LIN, MONO, sec} from './util';

const arc = (r1: number, r2: number, a0: number, a1: number) => {
  const p = (r: number, a: number) => [Math.cos(a) * r, Math.sin(a) * r];
  const [x1, y1] = p(r2, a0), [x2, y2] = p(r2, a1), [x3, y3] = p(r1, a1), [x4, y4] = p(r1, a0);
  return `M${x1},${y1} A${r2},${r2} 0 0 1 ${x2},${y2} L${x3},${y3} A${r1},${r1} 0 0 0 ${x4},${y4} Z`;
};

/** Adegan 2: lambang melingkar. 16 distrik, 12 stasiun, sayap dari batang nilai PM2.5 */
export const Emblem: React.FC = () => {
  const f = useCurrentFrame();
  const open = prog(f, 2.45, 3.15, OUT);
  const t = (f - sec(2.45)) / sec(2.0); // 0..1 selama adegan
  const scale = lerp(0.74, 1.34, prog(f, 2.45, 4.45, LIN));
  const rot = lerp(-3, 3.2, t);
  const draw = prog(f, 2.55, 3.5);
  const spin = f * 0.18;

  const stations = Array.from({length: 12}, (_, i) => {
    const a = (i * 30 + 12) * Math.PI / 180;
    const r = 150 + ((i * 7) % 4) * 58;
    return {a, r, x: Math.cos(a) * r, y: Math.sin(a) * r};
  });

  const wing = (side: 1 | -1) => Array.from({length: 11}, (_, i) => {
    const h = 70 + Math.sin(i * 0.7 + (side > 0 ? 0 : 1.7)) * 20 + (10 - i) * 18;
    const grow = prog(f, 2.7 + i * 0.03, 3.4 + i * 0.03);
    const bob = Math.sin(f / 9 + i * 0.6 + side) * 6;
    const x = side * (560 + i * 40);
    const y = -40 - i * 14;
    return (
      <rect key={i} x={side > 0 ? x : x - 22} y={y - (h + bob) * grow} width={22} height={(h + bob) * grow} rx={6}
        fill={`hsl(${205 + i * 5},85%,${70 - i * 2}%)`} opacity={0.88 - i * 0.03} transform={`rotate(${side * (-14 + i * 1.5)} ${x} ${y})`} />
    );
  });

  return (
    <AbsoluteFill style={{background: 'radial-gradient(1300px 900px at 50% 45%, #14264a, #0a1226 70%, #060a16)', clipPath: `circle(${open * 1500}px at 50% 50%)`}}>
      {/* kabut hangat melayang */}
      {[0, 1, 2, 3].map((i) => (
        <div key={i} style={{position: 'absolute', left: 300 + i * 400 + Math.sin(f / 40 + i) * 60, top: 200 + (i % 2) * 400, width: 520, height: 380, borderRadius: '50%',
          background: i % 2 ? 'rgba(245,176,98,.16)' : 'rgba(125,180,255,.14)', filter: 'blur(70px)'}} />
      ))}
      <svg width={W} height={H} viewBox={`${-W / 2} ${-H / 2} ${W} ${H}`} style={{position: 'absolute', inset: 0}}>
        <g transform={`scale(${scale}) rotate(${rot})`}>
          {/* sayap batang nilai */}
          <g transform="translate(0,60)">{wing(1)}{wing(-1)}</g>
          {/* cincin */}
          {[110, 250, 372, 470].map((r, i) => (
            <circle key={r} r={r * draw} fill="none" stroke={`rgba(125,180,255,${0.55 - i * 0.1})`} strokeWidth={i === 3 ? 3 : 1.5} strokeDasharray={i === 1 ? '3 9' : undefined} />
          ))}
          {/* 16 distrik */}
          {Array.from({length: 16}, (_, i) => {
            const a0 = (i * 22.5 + 1.8) * Math.PI / 180, a1 = ((i + 1) * 22.5 - 1.8) * Math.PI / 180;
            const lvl = 0.25 + rnd('d' + i) * 0.75;
            const g = prog(f, 2.6 + i * 0.025, 3.3 + i * 0.025);
            return <path key={i} d={arc(386, 386 + 52 * g, a0, a1)} fill={`rgba(${lerp(125, 245, lvl)},${lerp(180, 160, lvl)},${lerp(255, 80, lvl)},${0.55 + lvl * 0.3})`} />;
          })}
          {/* tulisan melingkar */}
          <defs><path id="rimtext" d="M-520,0 A520,520 0 1,1 520,0 A520,520 0 1,1 -520,0" /></defs>
          <g transform={`rotate(${spin})`}>
            <text fontFamily={MONO} fontSize={22} letterSpacing={9} fill="rgba(196,220,255,.75)">
              <textPath href="#rimtext">PM2.5 · 24 JAM KE DEPAN · 12 STASIUN · 35.064 JAM TIAP STASIUN · BEIJING · VALIDASI BERURUTAN WAKTU · </textPath>
            </text>
          </g>
          {/* garis data dan stasiun */}
          {stations.map((s, i) => {
            const k = ((f / 38 + i * 0.13) % 1);
            const on = prog(f, 2.8 + i * 0.04, 3.2 + i * 0.04);
            return (
              <g key={i} opacity={on}>
                <line x1={0} y1={0} x2={s.x} y2={s.y} stroke="rgba(125,180,255,.35)" strokeWidth={1.4} />
                <circle cx={s.x * (1 - k)} cy={s.y * (1 - k)} r={4.5} fill={C.teal} />
                <circle cx={s.x} cy={s.y} r={13} fill="#0a1226" stroke={C.blueHi} strokeWidth={3} />
                <circle cx={s.x} cy={s.y} r={5.5 + Math.sin(f / 6 + i) * 1.5} fill={i % 5 === 0 ? C.amber : C.blue} />
              </g>
            );
          })}
          {/* inti Beijing */}
          <g opacity={draw}>
            <polygon points="-62,-36 -20,-66 36,-58 66,-14 52,40 6,66 -48,48 -70,6" fill="rgba(125,180,255,.12)" stroke={C.blueHi} strokeWidth={2.5} />
            <text y={8} textAnchor="middle" fontFamily={MONO} fontSize={22} letterSpacing={4} fill="#fff">BEIJING</text>
          </g>
        </g>
      </svg>
    </AbsoluteFill>
  );
};
