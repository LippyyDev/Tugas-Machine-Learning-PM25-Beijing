import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, W, H, prog, lerp, rnd, LIN, OUT, IN, INOUT, MONO, SANS, STASIUN, sec} from './util';

const heat = (v: number) => {
  // gelap, jingga, kuning, putih
  const r = Math.round(lerp(40, 255, Math.min(1, v * 1.4)));
  const g = Math.round(lerp(10, 220, Math.max(0, v - 0.3) * 1.5));
  const b = Math.round(lerp(30, 160, Math.max(0, v - 0.75) * 4));
  return `rgb(${r},${g},${b})`;
};

const Panel: React.FC<{x: number; y: number; w: number; h: number; rot: number; at: number; f: number; children: React.ReactNode; tone?: string}> = ({x, y, w, h, rot, at, f, children, tone = 'rgba(16,6,8,.78)'}) => {
  const k = prog(f, at, at + 0.4, OUT);
  return (
    <div style={{position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg) scale(${lerp(0.7, 1, k)}) translateY(${(1 - k) * 60}px)`, opacity: k,
      background: tone, border: '2px solid rgba(255,190,120,.45)', borderRadius: 18, overflow: 'hidden', boxShadow: '0 18px 50px rgba(0,0,0,.5)'}}>{children}</div>
  );
};

const Tape: React.FC<{y: number; rot: number; text: string; at: number; f: number; col: string}> = ({y, rot, text, at, f, col}) => {
  const k = prog(f, at, at + 0.5, OUT);
  return (
    <div style={{position: 'absolute', left: -100, top: y, width: W + 200, height: 54, transform: `rotate(${rot}deg) translateX(${(1 - k) * -900}px)`, background: col, display: 'flex', alignItems: 'center',
      fontFamily: MONO, fontSize: 24, letterSpacing: 6, color: '#1a0a08', whiteSpace: 'nowrap', overflow: 'hidden', opacity: k}}>
      <div style={{transform: `translateX(${-(f * 3) % 900}px)`}}>{(text + '   ◆   ').repeat(8)}</div>
    </div>
  );
};

/** Adegan 6: kolase padat bernuansa panas: peta panas, batang RMSE, lipatan waktu, ramalan t+24 */
export const Collage: React.FC = () => {
  const f = useCurrentFrame();
  const push = prog(f, 9.0, 10.7, LIN);
  const dive = prog(f, 10.6, 11.55, IN);
  const scale = lerp(1.0, 1.1, push) + dive * 2.3;
  const rot = lerp(0.6, -0.9, push);
  const shake = Math.sin(f * 1.7) * 2.2 * (1 - dive);
  const bright = 1 + dive * 0.9;

  const cells = [];
  for (let r = 0; r < 12; r++) for (let c = 0; c < 24; c++) {
    const v = 0.5 + 0.35 * Math.sin(c * 0.4 + r * 0.7) + 0.2 * (rnd('h' + r + c) - 0.5);
    cells.push(<rect key={r + '-' + c} x={c * 22} y={r * 22} width={20} height={20} rx={3} fill={heat(Math.max(0.05, Math.min(1, v)))} />);
  }
  const nb = prog(f, 9.45, 10.1);
  return (
    <AbsoluteFill style={{background: 'radial-gradient(1500px 1000px at 50% 55%, #7a2410, #3a0f0d 55%, #14080a)', transform: `translate(${shake}px,0) scale(${scale}) rotate(${rot}deg)`, filter: `brightness(${bright})`}}>
      {/* bara */}
      {Array.from({length: 70}, (_, i) => {
        const y = 1160 - ((f * (1.2 + rnd('e' + i) * 2.4) + rnd('ey' + i) * 1200) % 1300);
        const x = rnd('ex' + i) * W + Math.sin(f / 18 + i) * 26;
        return <div key={i} style={{position: 'absolute', left: x, top: y, width: 3 + rnd('es' + i) * 7, height: 3 + rnd('es' + i) * 7, borderRadius: '50%', background: i % 3 ? '#ffb347' : '#ff6a3a', boxShadow: '0 0 12px 3px rgba(255,140,60,.7)', opacity: 0.8}} />;
      })}

      <Tape y={30} rot={-3} text="NILAI HILANG DIISI MEDIAN DATA LATIH" at={9.0} f={f} col="#ffb347" />
      <Tape y={990} rot={2} text="VALIDASI BERURUTAN WAKTU · TANPA KEBOCORAN" at={9.1} f={f} col="#ff6a3a" />

      {/* peta panas stasiun x jam */}
      <Panel x={70} y={120} w={560} h={330} rot={-2} at={9.0} f={f}>
        <svg width={560} height={330}><g transform="translate(16,48)">{cells.map((c) => c)}</g>
          <text x={18} y={34} fontFamily={MONO} fontSize={19} letterSpacing={3} fill="#ffd9a0">12 STASIUN × 24 JAM</text></svg>
      </Panel>

      {/* judul besar t+24 */}
      <div style={{position: 'absolute', left: 640, top: 90, width: 700, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: 250, letterSpacing: -8, color: '#fff3dc',
        textShadow: '0 0 60px rgba(255,150,60,.8)', transform: `scale(${lerp(1.5, 1, prog(f, 9.05, 9.55))})`, opacity: prog(f, 9.05, 9.3)}}>t+24</div>
      <div style={{position: 'absolute', left: 640, top: 360, width: 700, textAlign: 'center', fontFamily: MONO, fontSize: 28, letterSpacing: 10, color: '#ffd9a0', opacity: prog(f, 9.3, 9.6)}}>JAM KE DEPAN</div>

      {/* batang RMSE */}
      <Panel x={1360} y={110} w={500} h={400} rot={2.2} at={9.12} f={f}>
        <svg width={500} height={400}>
          <text x={22} y={42} fontFamily={MONO} fontSize={20} letterSpacing={3} fill="#ffd9a0">RMSE VALIDASI</text>
          <rect x={80} y={380 - 300 * 0.868 * nb} width={130} height={300 * 0.868 * nb} rx={8} fill="#8f9bb8" />
          <rect x={290} y={380 - 300 * 0.728 * nb} width={130} height={300 * 0.728 * nb} rx={8} fill="#ffb347" />
          <text x={145} y={360 - 300 * 0.868 * nb} textAnchor="middle" fontFamily={MONO} fontSize={26} fill="#fff" opacity={nb}>86,82</text>
          <text x={355} y={360 - 300 * 0.728 * nb} textAnchor="middle" fontFamily={MONO} fontSize={26} fill="#fff" opacity={nb}>72,83</text>
          <text x={145} y={396} textAnchor="middle" fontFamily={MONO} fontSize={17} fill="rgba(255,255,255,.7)">NAIVE</text>
          <text x={355} y={396} textAnchor="middle" fontFamily={MONO} fontSize={17} fill="rgba(255,255,255,.7)">RIDGE</text>
        </svg>
      </Panel>

      {/* lima lipatan berurutan */}
      <Panel x={120} y={500} w={620} h={330} rot={1.6} at={9.22} f={f}>
        <svg width={620} height={330}>
          <text x={22} y={40} fontFamily={MONO} fontSize={19} letterSpacing={3} fill="#ffd9a0">5 FOLD BERURUTAN + JEDA 24 JAM</text>
          {[0, 1, 2, 3, 4].map((i) => {
            const g = prog(f, 9.3 + i * 0.07, 9.8 + i * 0.07);
            const tr = (150 + i * 74) * g;
            return (
              <g key={i} transform={`translate(24,${70 + i * 48})`}>
                <rect width={tr} height={30} rx={5} fill="#ff8a4d" opacity={0.9} />
                <rect x={tr + 8} width={20 * g} height={30} rx={5} fill="#fff" opacity={0.2} />
                <rect x={tr + 34} width={70 * g} height={30} rx={5} fill="#ffe08a" />
              </g>
            );
          })}
        </svg>
      </Panel>

      {/* sebar pencar ramalan lawan kenyataan */}
      <Panel x={790} y={520} w={420} h={400} rot={-1.8} at={9.32} f={f}>
        <svg width={420} height={400}>
          <text x={22} y={40} fontFamily={MONO} fontSize={19} letterSpacing={3} fill="#ffd9a0">RAMALAN × NYATA</text>
          <line x1={40} y1={360} x2={390} y2={70} stroke="rgba(255,255,255,.4)" strokeDasharray="6 8" />
          {Array.from({length: 70}, (_, i) => {
            const t = rnd('s' + i); const x = 50 + t * 330; const y = 350 - t * 280 + (rnd('sy' + i) - 0.5) * 120 * (0.4 + t);
            return <circle key={i} cx={x} cy={y} r={5.5} fill={t > 0.7 ? '#ff6a3a' : '#ffd08a'} opacity={prog(f, 9.4 + i * 0.004, 9.9)} />;
          })}
        </svg>
      </Panel>

      {/* kurva musim */}
      <Panel x={1290} y={560} w={560} h={330} rot={-1.2} at={9.4} f={f}>
        <svg width={560} height={330}>
          <text x={22} y={38} fontFamily={MONO} fontSize={19} letterSpacing={3} fill="#ffd9a0">POLA EMPAT MUSIM</text>
          {['#ffd08a', '#8fe3a8', '#ff8a6a', '#8fb5ff'].map((c, s) => (
            <polyline key={s} fill="none" stroke={c} strokeWidth={5} strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - prog(f, 9.5 + s * 0.08, 10.2 + s * 0.08)}
              points={Array.from({length: 40}, (_, k) => `${24 + k * 13.2},${250 - (0.5 + 0.28 * Math.sin(k * 0.35 + s * 1.5) + 0.1 * Math.sin(k * 1.1 + s)) * 170}`).join(' ')} />
          ))}
        </svg>
      </Panel>

      {/* label stasiun */}
      <div style={{position: 'absolute', left: 1230, top: 470, width: 160, display: 'flex', flexWrap: 'wrap', gap: 6, fontFamily: MONO, fontSize: 13, color: '#ffe5c0', opacity: prog(f, 9.6, 9.9)}}>
        {STASIUN.slice(0, 6).map((s) => <span key={s} style={{border: '1px solid rgba(255,190,120,.6)', borderRadius: 4, padding: '2px 6px'}}>{s.slice(0, 5)}</span>)}
      </div>
    </AbsoluteFill>
  );
};
