"""Sintesis suara orisinal untuk intro 16 detik (tanpa sampel, tanpa musik berhak cipta).
Semua bunyi dibangkitkan dari gelombang sinus, derau, dan filter FFT. Keluaran: intro_suara.wav (stereo 44,1 kHz)."""
import sys
import numpy as np
import wave

SR = 44100
DUR = 16.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)

def tt(n): return np.arange(n) / SR

def add(sig, t0, pan=0.0, gain=1.0):
    i0 = int(t0 * SR)
    if i0 >= N: return
    n = min(len(sig), N - i0)
    gl = np.cos((pan + 1) * np.pi / 4); gr = np.sin((pan + 1) * np.pi / 4)
    L[i0:i0 + n] += sig[:n] * gain * gl
    R[i0:i0 + n] += sig[:n] * gain * gr

def env(n, a, d, sus=0.0, r=None):
    """amplop cepat naik, turun eksponensial"""
    t = tt(n)
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
    return e

def sine(f, dur, a=0.005, d=0.3, ph=0.0):
    n = int(dur * SR); t = tt(n)
    return np.sin(2 * np.pi * f * t + ph) * env(n, a, d)

def bell(f, dur=1.6, d=0.5):
    n = int(dur * SR); t = tt(n)
    s = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / (d / (1 + 0.6 * k))) for k, (r, a) in enumerate([(1, 1), (2.76, .35), (5.4, .15), (0.5, .4)]))
    return s * np.minimum(1, t / 0.003)

def noise_band(dur, f0, f1, curve='lin', q=1.0):
    """derau dengan pusat frekuensi menyapu f0 ke f1 (filter FFT per blok)"""
    n = int(dur * SR); x = rng.standard_normal(n)
    out = np.zeros(n); blk = 2048; hop = blk // 2; w = np.hanning(blk)
    for i in range(0, n - blk, hop):
        k = i / n
        fc = f0 * (f1 / f0) ** k
        X = np.fft.rfft(x[i:i + blk] * w)
        fr = np.fft.rfftfreq(blk, 1 / SR)
        g = np.exp(-0.5 * (np.log2(np.maximum(fr, 1) / fc) * q * 2.2) ** 2)
        out[i:i + blk] += np.fft.irfft(X * g, blk) * w
    return out / (np.max(np.abs(out)) + 1e-9)

def whoosh_at(t0, dur, f0, f1, gain=0.5, peak=0.7, pan=0.0):
    n = int(dur * SR); t = np.linspace(0, 1, n)
    e = np.sin(np.pi * t ** peak) ** 2
    add(noise_band(dur, f0, f1, q=0.7) * e, t0, pan, gain)

def kick(t0, f=52, d=0.55, gain=0.9):
    n = int(1.2 * SR); t = tt(n)
    fr = f * (1 + 4 * np.exp(-t / 0.05))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    add(np.sin(ph) * np.exp(-t / d) * np.minimum(1, t / 0.002), t0, 0, gain)

def pad(t0, dur, freqs, gain=0.12, a=1.2, r=1.2):
    n = int(dur * SR); t = tt(n)
    s = np.zeros(n)
    for j, f in enumerate(freqs):
        for det in (-0.12, 0.0, 0.12):
            s += np.sin(2 * np.pi * (f + det) * t + j) / 3
    e = np.minimum(1, t / a) * np.minimum(1, (dur - t) / r)
    add(s * e, t0, 0, gain)

# 0 sampai 1 s: ruang sunyi
add(noise_band(2.5, 120, 400, q=0.5) * np.linspace(0, 1, int(2.5 * SR)) ** 2, 0, 0, 0.05)

# 1,0 sampai 2,5 s: enam denting kaca naik (pentatonik), lalu penyatuan
for i, f in enumerate([523.25, 587.33, 659.25, 783.99, 880.0, 1046.5]):
    add(bell(f, 1.4, 0.55), 1.0 + i * 0.07, pan=(i - 2.5) / 3, gain=0.22)
add(sine(1318.5, 1.2, 0.2, 0.6) * np.linspace(0.2, 1, int(1.2 * SR)), 1.55, 0, 0.0)
sweep = np.sin(2 * np.pi * np.cumsum(np.linspace(300, 2400, int(0.9 * SR)) ) / SR) * np.linspace(0, 1, int(0.9 * SR)) ** 2
add(sweep, 1.6, 0, 0.12)

# 2,45: lingkaran terbuka (dentum rendah + kilau)
kick(2.42, 48, 0.9, 0.55)
add(bell(1568, 2.0, 0.9), 2.45, 0, 0.12)
whoosh_at(2.35, 0.9, 400, 6000, 0.22, 0.6)

# bantalan ambient 2,5 sampai 11,2 (Am9 lembut)
pad(2.4, 9.0, [110, 164.8, 220, 329.6, 493.9], gain=0.085, a=1.5, r=1.2)

# peralihan adegan
for t0, g, pn in [(4.2, .30, -.3), (5.7, .30, .3), (7.3, .32, -.2)]:
    whoosh_at(t0, 0.55, 500, 5000, g, 0.7, pn)
    add(bell(880, 0.8, 0.25), t0 + 0.22, pn, 0.05)
# denyut halus tiap peralihan
for t0 in (4.35, 5.85, 7.45): kick(t0, 60, 0.25, 0.35)

# whip 8,8 dan dentuman kolase 9,0
whoosh_at(8.72, 0.42, 300, 9000, 0.7, 0.55)
kick(9.0, 50, 0.7, 1.0)
for i in range(10):  # panel muncul
    add(sine(900 + 130 * (i % 5), 0.2, 0.001, 0.05), 9.02 + i * 0.05, rng.uniform(-.7, .7), 0.12)
# denyut tempo kolase
for i, t0 in enumerate(np.arange(9.5, 10.55, 0.35)): kick(t0, 55, 0.22, 0.45)

# riser 10,55 sampai 11,2 lalu ledakan emas
n = int(0.7 * SR); tr = np.linspace(0, 1, n)
add(noise_band(0.7, 500, 9000, q=0.5) * tr ** 2, 10.5, 0, 0.55)
rise = np.sin(2 * np.pi * np.cumsum(np.linspace(160, 1500, n)) / SR) * tr ** 2
add(rise, 10.5, 0, 0.22)
kick(11.2, 40, 1.4, 1.0)
add(noise_band(1.2, 3000, 200, q=0.6) * np.exp(-tt(int(1.2 * SR)) / 0.35), 11.2, 0, 0.5)

# 11,5 bintang berkilau, 12,15 lencana
for k, f in enumerate([1568, 2093, 2637, 3136]):
    add(bell(f, 1.6, 0.7), 11.55 + k * 0.08, rng.uniform(-.5, .5), 0.12)
n = int(0.9 * SR); t = tt(n)
add(np.sin(2 * np.pi * np.cumsum(np.linspace(220, 880, n)) / SR) * np.linspace(0, 1, n) ** 2, 12.1, 0, 0.12)
# denting penetapan logo 13,0 dan akord penutup (D mayor 9)
for k, f in enumerate([293.66, 440, 587.33, 739.99, 880, 1174.7]):
    add(bell(f, 3.0, 1.2), 13.0 + k * 0.05, (k - 2.5) / 5, 0.13)
pad(12.9, 3.1, [73.42, 146.8, 220, 293.66, 369.99], gain=0.12, a=0.9, r=1.0)
kick(13.0, 46, 1.2, 0.7)
add(bell(2349, 2.0, 0.8), 14.5, 0.3, 0.07)   # kilau pada sapuan cahaya

# master: batas lembut dan pemudaran akhir
m = np.maximum(np.abs(L), np.abs(R)).max()
L /= m; R /= m
L = np.tanh(L * 1.1) * 0.89; R = np.tanh(R * 1.1) * 0.89
fo = np.ones(N); nf = int(0.5 * SR); fo[-nf:] = np.linspace(1, 0, nf)
fi = np.ones(N); ni = int(0.35 * SR); fi[:ni] = np.linspace(0, 1, ni)
L *= fo * fi; R *= fo * fi
pcm = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', DUR, 's')
