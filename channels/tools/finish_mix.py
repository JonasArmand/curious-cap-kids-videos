"""finish_mix.finish(voice, music, sfx, SR, out): voice first, then music and effects around it. One mix for both channels.
Method from the finishing standards in JonasArmand/claude-skills (tools/STANDARDS.md): measure the voice, set the music under it with a dip
where speech lives, duck it while somebody talks, keep effects below the voice, end at -14 LUFS with a limiter. Own code.
music and sfx keep the shape made in audio.py; only their overall level is set here. Mono in, stereo out (folds back to mono cleanly)."""
import numpy as np, soundfile as sf, subprocess, re, tempfile, os
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.ndimage import maximum_filter1d
db = lambda r: 20 * np.log10(max(float(r), 1e-9)); amp = lambda d: 10 ** (d / 20)
def _f(x, kind, f, SR, o=2): return sosfiltfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def level(x, SR):                                   # loudness of the parts that actually sound
    n = int(.1 * SR); p = np.add.reduceat(x * x, np.arange(0, len(x), n)) / n; p = p[p > 1e-6]
    return np.sqrt(p[p > p.mean() * amp(-24)].mean()) if len(p) else 0.
def limit(x, ceil, SR):
    a = np.abs(x).max(0) if x.ndim == 2 else np.abs(x); w = int(.004 * SR) | 1; pk = maximum_filter1d(a, w); g = np.minimum(1, ceil / np.maximum(pk, 1e-9))
    k = np.hanning(w); g = np.minimum(g, np.convolve(np.pad(g, w, mode='edge'), k / k.sum(), 'same')[w:-w]); return x * g, db(g.min())
def lufs(path):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1]
    return float(re.search(r'I:\s+(-?[\d.]+)', e)[1]), float(re.search(r'Peak:\s+(-?[\d.]+)', e)[1])
def finish(voice, music, sfx, SR, out, music_db=-17, sfx_db=-6, duck_db=-5, target=-14., ceil=-1.6):
    v, m, s = (np.asarray(x, float) for x in (voice, music, sfx)); N = len(v); m, s = (np.pad(x[:N], (0, max(0, N - len(x)))) for x in (m, s))
    v = _f(v, 'highpass', 70, SR); v = v + .22 * _f(v, 'bandpass', [2500, 6000], SR, 1)                                   # clean bottom, a little more presence
    e = np.convolve(np.abs(v), np.ones(int(.05 * SR)) / int(.05 * SR), 'same'); L = level(v, SR); talk = np.clip((db_a(e) - db(L) + 26) / 10, 0, 1)
    talk = maximum_filter1d(talk, int(.18 * SR)); k = np.hanning(int(.3 * SR)); talk = np.convolve(talk, k / k.sum(), 'same')
    m = m - .42 * _f(m, 'bandpass', [900, 4000], SR, 1); m = m * L * amp(music_db) / max(level(m, SR), 1e-9) * amp(duck_db * talk) * amp(3)
    s = s * L * amp(sfx_db) / max(level(s, SR), 1e-9); s, cut = limit(s, .8 * np.abs(v).max(), SR); s = s * amp(-2 * talk)
    d = int(.011 * SR); side = .38 * np.concatenate([np.zeros(d), _f(m, 'highpass', 350, SR)[:-d]]); es = .16 * np.concatenate([np.zeros(d), _f(s, 'highpass', 500, SR)[:-d]])
    mid = v + m + s; x = np.stack([mid + side + es, mid - side - es]); t = tempfile.mktemp('.wav')
    x = x / np.abs(x).max() * .7
    for _ in range(3):
        sf.write(t, x.T, SR, subtype='FLOAT'); I, _p = lufs(t); x, g = limit(x * amp(target - I), amp(ceil), SR)
    sf.write(out, x.T, SR, subtype='PCM_24'); I, p = lufs(out); os.remove(t)
    print(f'mix: music {db(level(m, SR) / L):+.1f} dB and effects {db(level(s, SR) / L):+.1f} dB vs voice; {I:.1f} LUFS, true peak {p:.1f} dB, limiter {g:.1f} dB, effect limiter {cut:.1f} dB')
def db_a(x): return 20 * np.log10(np.maximum(x, 1e-9))
