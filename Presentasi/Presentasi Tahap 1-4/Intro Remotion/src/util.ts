import {Easing, random} from 'remotion';

export const FPS = 30;
export const W = 1920;
export const H = 1080;
export const DURASI = 16 * FPS; // 16 detik persis
export const sec = (s: number) => s * FPS;
export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));

export const OUT = Easing.bezier(0.2, 0.8, 0.2, 1);
export const INOUT = Easing.bezier(0.65, 0, 0.35, 1);
export const IN = Easing.bezier(0.55, 0, 0.9, 0.4);
export const LIN = (t: number) => t;

/** kemajuan 0..1 antara detik a dan b */
export const prog = (f: number, a: number, b: number, e: (t: number) => number = OUT) =>
  e(clamp01((f - sec(a)) / (sec(b) - sec(a))));

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const rnd = (seed: string | number) => random(String(seed));

export const C = {
  bg: '#050507',
  navy: '#12131f',
  blue: '#7db4ff',
  blueHi: '#c4dcff',
  teal: '#5eead4',
  amber: '#f5b062',
  red: '#ff5a4d',
  violet: '#b57bff',
  pink: '#ff7ad9',
};

export const STASIUN = [
  'Aotizhongxin', 'Changping', 'Dingling', 'Dongsi', 'Guanyuan', 'Gucheng',
  'Huairou', 'Nongzhanguan', 'Shunyi', 'Tiantan', 'Wanliu', 'Wanshouxigong',
];
export const SANS = "'Liberation Sans','DejaVu Sans',Arial,sans-serif";
export const MONO = "'Liberation Mono','DejaVu Sans Mono',monospace";
