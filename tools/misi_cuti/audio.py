"""Skor muzik dan SFX MISI CUTI, dijana sepenuhnya dengan numpy (tiada lagu luar)."""
import subprocess
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def t_arr(dur):
    return np.arange(int(dur * SR)) / SR


def env(n, a=0.01, r=0.2):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lp_fast(x, k):
    """Purata bergerak (penapis lulus rendah murah)."""
    k = max(1, int(k))
    return np.convolve(x, np.ones(k) / k, mode="same")


def noise(dur):
    return rng.standard_normal(int(dur * SR))


# ---------- SFX ----------
def heartbeat(dur=1.0, vol=0.9):
    out = np.zeros(int(dur * SR))
    for off, amp in ((0.0, 1.0), (0.22, 0.7)):
        t = t_arr(0.18)
        thump = np.sin(2 * np.pi * (55 - 20 * t / 0.18) * t) * np.exp(-t * 22) * amp
        s = int(off * SR)
        out[s:s + len(thump)] += thump
    return out * vol


def ping(freq=1760, vol=0.25):
    t = t_arr(0.35)
    return (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 1.5 * t)) * np.exp(-t * 14) * vol


def glitch(dur=0.6, vol=0.35):
    n = noise(dur)
    # bitcrush + gating
    n = np.round(n * 4) / 4
    gate = (np.floor(t_arr(dur) * 37) % 3 != 0).astype(float)
    tone = np.sign(np.sin(2 * np.pi * 220 * t_arr(dur)))
    return (n * 0.6 + tone * 0.4) * gate * env(len(n), 0.005, 0.1) * vol


def siren(dur=3.0, vol=0.22):
    t = t_arr(dur)
    f = 700 + 250 * np.sin(2 * np.pi * 0.9 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(len(t), 0.2, 0.5) * vol


def boom(dur=2.0, vol=0.9):
    t = t_arr(dur)
    f = 70 * np.exp(-t * 1.5) + 28
    ph = 2 * np.pi * np.cumsum(f) / SR
    low = np.sin(ph) * np.exp(-t * 2.2)
    crack = lp_fast(noise(dur), 6) * np.exp(-t * 9) * 0.6
    return (low + crack) * vol


def shatter(dur=1.2, vol=0.5):
    t = t_arr(dur)
    n = noise(dur) - lp_fast(noise(dur), 3)  # bunyi frekuensi tinggi
    tinkles = np.zeros_like(t)
    for _ in range(40):
        s = rng.integers(0, len(t) - 6000)
        f = rng.uniform(3000, 7000)
        tt = t_arr(0.12)
        tinkles[s:s + len(tt)] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 40) * 0.3
    return (n * np.exp(-t * 6) + tinkles) * vol


def whoosh(dur=0.8, vol=0.4, up=True):
    t = t_arr(dur)
    n = noise(dur)
    k = np.linspace(40, 3, len(t)) if up else np.linspace(3, 40, len(t))
    # sapuan penapis kasar: purata bergerak berubah dibuat dengan dua lapisan
    lo, hi = lp_fast(n, 40), lp_fast(n, 3)
    w = (k - 3) / 37
    return (lo * w + hi * (1 - w)) * np.sin(np.pi * t / dur) * vol * 2


def power_zap(freq=440, dur=0.7, vol=0.3):
    t = t_arr(dur)
    f = freq * (1 + 1.5 * t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(3 * ph)) * env(len(t), 0.01, 0.4) * vol + whoosh(dur, vol * 0.5)


def phone_dead(vol=0.4):
    t = t_arr(0.6)
    f = 880 * np.exp(-t * 3)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * env(len(t), 0.005, 0.2) * vol


def crowd(dur=4.0, vol=0.25):
    n = lp_fast(noise(dur), 12) - lp_fast(noise(dur), 60)
    am = 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 0.7 * t_arr(dur)))
    return n * am * env(len(n), 0.4, 1.2) * vol * 3


def breath(vol=0.15):
    n = lp_fast(noise(1.4), 20) - lp_fast(noise(1.4), 120)
    return n * np.sin(np.pi * t_arr(1.4) / 1.4) ** 2 * vol * 4


# ---------- Muzik ----------
def note(freq, dur, kind="saw", vol=0.1):
    t = t_arr(dur)
    if kind == "sine":
        w = np.sin(2 * np.pi * freq * t)
    else:
        w = sum(np.sin(2 * np.pi * freq * k * t) / k for k in range(1, 8))
    return w * vol


def pad(freqs, dur, vol=0.08, cutoff_k=8, a=1.0, r=1.5):
    x = sum(note(f, dur) + note(f * 1.005, dur) for f in freqs)
    x = lp_fast(x, cutoff_k)
    return x * env(len(x), a, r) * vol


def drone(dur, root=55.0, vol=0.18):
    t = t_arr(dur)
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * t)
    x = (np.sin(2 * np.pi * root * t) + 0.5 * np.sin(2 * np.pi * root * 1.5 * t + 1)
         + 0.25 * np.sin(2 * np.pi * root * 2.02 * t))
    return x * lfo * env(len(t), 2, 2) * vol


def kick():
    t = t_arr(0.35)
    f = 120 * np.exp(-t * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def snare():
    t = t_arr(0.25)
    return (lp_fast(noise(0.25), 2) * 0.7 + np.sin(2 * np.pi * 190 * t) * 0.4) * np.exp(-t * 16)


def hat():
    t = t_arr(0.06)
    return (noise(0.06) - lp_fast(noise(0.06), 2)) * np.exp(-t * 60) * 0.5


def drums(dur, bpm=120, vol=0.5, intensity=1.0):
    out = np.zeros(int(dur * SR) + SR)
    beat = 60 / bpm
    n_beats = int(dur / beat)
    for b in range(n_beats):
        s = int(b * beat * SR)
        if b % 4 in (0, 2) or (intensity > 1 and b % 2 == 1 and b % 8 == 7):
            k = kick(); out[s:s + len(k)] += k
        if b % 4 in (1, 3):
            sn = snare(); out[s:s + len(sn)] += sn * 0.8
        for h in range(2):
            hs = int((b + h / 2) * beat * SR)
            hh = hat(); out[hs:hs + len(hh)] += hh * 0.6
        # tom berulang setiap 8 ketukan
        if intensity > 1 and b % 8 == 6:
            for j in range(4):
                ts = int((b + j / 4) * beat * SR)
                tt = t_arr(0.2)
                tom = np.sin(2 * np.pi * (140 - j * 15) * tt) * np.exp(-tt * 14)
                out[ts:ts + len(tom)] += tom * 0.7
    return out[:int(dur * SR)] * vol


def ostinato(dur, root=110.0, bpm=120, vol=0.08):
    """Bas pulsa aksi (1/8) ikut pola minor."""
    out = np.zeros(int(dur * SR) + SR)
    step = 60 / bpm / 2
    pattern = [1, 1, 1.189, 1, 1.335, 1, 1.189, 0.891]
    for i in range(int(dur / step)):
        f = root * pattern[i % len(pattern)]
        x = note(f, step * 0.9) * env(int(step * 0.9 * SR), 0.005, 0.05)
        s = int(i * step * SR)
        out[s:s + len(x)] += x
    return lp_fast(out[:int(dur * SR)], 6) * vol


def riser(dur, vol=0.25):
    t = t_arr(dur)
    f = 200 * (4 ** (t / dur))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return (tone * 0.5 + whoosh(dur, 0.5)) * (t / dur) ** 2 * vol


# ---------- Pemuat VO ----------
def load_audio(path, bosan=False):
    af = "aresample=48000"
    if bosan:
        # suara virus: pic turun, gema, sedikit getaran
        af = "asetrate=48000*0.82,aresample=48000,atempo=1.08,aecho=0.8:0.7:60|120:0.35|0.2,tremolo=f=11:d=0.25"
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


class Mix:
    def __init__(self, dur):
        self.music = np.zeros(int(dur * SR) + SR * 3)
        self.sfx = np.zeros_like(self.music)
        self.vo = np.zeros_like(self.music)
        self.dur = dur

    def add(self, track, at, x, gain=1.0):
        buf = getattr(self, track)
        s = int(at * SR)
        e = min(len(buf), s + len(x))
        buf[s:e] += x[:e - s] * gain

    def render(self, silence=()):
        """silence: senarai (mula, tamat) di mana muzik disenyapkan."""
        m = self.music.copy()
        for a, b in silence:
            sa, sb = int(a * SR), int(b * SR)
            fade = min(int(0.08 * SR), sb - sa)
            m[sa:sa + fade] *= np.linspace(1, 0, fade)
            m[sa + fade:sb] = 0
        # ducking muzik bila ada dialog
        venv = lp_fast(np.abs(self.vo), int(0.15 * SR))
        duck = 1 - 0.6 * np.clip(venv / (venv.max() + 1e-9) * 4, 0, 1)
        out = m * duck + self.sfx + self.vo * 1.4
        out = out[:int(self.dur * SR)]
        out /= max(1e-9, np.abs(out).max()) / 0.95
        return out.astype(np.float32)
