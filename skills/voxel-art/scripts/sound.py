"""Small synthesised effects: chalk, tap, duster, bell, whistle, pluck, drum, pop, thud, whoosh, chime, tick, blow, rocket, page, flutter, fall, clap, bass, drop, splash.
   An event is [second, kind, volume, more]. pluck, bass and whistle need a note: [second, 'whistle', volume, 76]. flutter, fall, chalk, duster and rocket take their seconds: [second, 'flutter', volume, 3]"""
import numpy as np, wave
from scipy.signal import butter, sosfilt
SR = 44100
def band(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def tone(f, d, k, h=(1,)): t = np.arange(int(d * SR)) / SR; return sum(a * np.sin(2 * np.pi * f * (i + 1) * t) for i, a in enumerate(h)) * np.exp(-t * k) * np.minimum(1, t * 400)
def make(kind, g, note=60):
    N = lambda d: g.standard_normal(int(d * SR)); T = lambda d: np.arange(int(d * SR)) / SR; arc = lambda d: np.sin(np.pi * T(d) / d)
    if kind == 'pluck':   # a string: noise that goes round and round, softer each time
        p = SR / (440 * 2 ** ((note - 69) / 12)); n = int(p); b = g.uniform(-1, 1, n); b = (b + np.roll(b, 1)) / 2; y = []
        for _ in range(int(1.3 * SR / n)): y.append(b); b = .996 * (.5 * b + .5 * np.roll(b, 1))
        y = np.concatenate(y); t = np.arange(len(y)) / SR; return .55 * y * np.exp(-t * 2.2) * np.minimum(1, (t[-1] - t) * 20)
    if kind == 'drum': t = T(.4); return .9 * np.sin(2 * np.pi * np.cumsum(88 + 60 * np.exp(-t * 26)) / SR) * np.exp(-t * 10) + .16 * band(N(.4), 600, 2600) * np.exp(-t * 40)
    if kind == 'puff': t = T(.45); return .9 * band(N(.45), 700, 7000) * np.exp(-t * 10) * np.minimum(1, t * 90)
    if kind == 'kettle': d = note if note < 9 else 1.; t = T(d); f = 900 + 1300 * (t / d) ** .6 + 14 * np.sin(2 * np.pi * 17 * t); return (.3 * np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * band(N(d), 2500, 9000)) * np.minimum(1, t / d * 1.4) ** 1.5
    if kind == 'boing': t = T(.9); f = 190 + 120 * np.sin(2 * np.pi * 7 * t) * np.exp(-t * 3) + 60 * t; return .6 * np.sin(2 * np.pi * np.cumsum(f) / SR + 1.5 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)) * np.exp(-t * 4)
    if kind == 'creak': d = .6; t = T(d); return .7 * band(np.where(np.sin(2 * np.pi * np.cumsum(28 + 30 * t) / SR) > .93, 1., 0.) * (1 + N(d)), 500, 2600) * arc(d) ** .5
    if kind == 'glass': f = 440 * 2 ** ((note - 69) / 12); t = T(1.6); return .3 * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 5) + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 11)) * np.exp(-t * 2.6) * np.minimum(1, t * 600)
    if kind == 'pad': f = 440 * 2 ** ((note - 69) / 12); t = T(2.6); return .16 * sum(a * np.sin(2 * np.pi * f * k * t * (1 + .0015 * i)) for i, (k, a) in enumerate(((1, 1), (1.004, .8), (2, .4), (3, .2), (.5, .5)))) * arc(2.6) ** .7
    if kind == 'tile': t = T(.09); f = g.uniform(1500, 3200); return .5 * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.53 * t)) * np.exp(-t * 70) + .15 * band(N(.09), 2500, 9000) * np.exp(-t * 140)
    if kind == 'tiles':
        d = note if note < 9 else 1.; y = np.zeros(int(d * SR) + SR // 8)
        for s in np.sort(g.uniform(0, d, int(d * 46))): b = make('tile', g) * g.uniform(.2, .8); i = int(s * SR); y[i:i + len(b)] += b[:len(y) - i]
        return y
    if kind == 'guitar':
        p = SR / (440 * 2 ** ((note - 69) / 12)); n = int(p); b = g.uniform(-1, 1, n); b = np.convolve(np.r_[b, b], np.ones(4) / 4, 'same')[:n]; y = []
        for _ in range(int(1.6 * SR / n)): y.append(b); b = .997 * (.5 * b + .5 * np.roll(b, 1))
        y = np.concatenate(y); t = np.arange(len(y)) / SR; return .7 * (y + .3 * band(y, 90, 260)) * np.exp(-t * 1.7) * np.minimum(1, (t[-1] - t) * 20)
    if kind == 'chalk': d = note if note < 9 else .5; t = T(d); return .5 * band(N(d), 2200, 7500) * (.55 + .45 * np.abs(np.sin(2 * np.pi * 4.5 * t + g.uniform(0, 6)))) * np.minimum(1, t * 60) * np.minimum(1, (d - t) * 30)
    if kind == 'tap': t = T(.05); return .8 * band(N(.05), 900, 5000) * np.exp(-t * 110) + .4 * np.sin(2 * np.pi * 520 * t) * np.exp(-t * 90)
    if kind == 'duster': d = note if note < 9 else .8; t = T(d); return .7 * band(N(d), 250, 1700) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 2.6 * t))) * arc(d) ** .4
    if kind == 'rocket': d = note if note < 9 else 1.; return .9 * (band(N(d), 120, 900) + .5 * band(N(d), 1500, 6000)) * arc(d) ** .5
    if kind == 'whistle': f = 440 * 2 ** ((note - 69) / 12); t = T(.3); return .26 * np.sin(2 * np.pi * np.cumsum(f * (1 + .008 * np.sin(2 * np.pi * 6 * t)) + 30 * np.exp(-t * 40)) / SR) * np.minimum(1, t * 50) * np.minimum(1, (.3 - t) * 18)
    if kind == 'page': t = T(.5); return .9 * band(N(.5), 700, 6000) * (np.exp(-((t - .12) / .07) ** 2) + .7 * np.exp(-((t - .36) / .04) ** 2))
    if kind == 'flutter':   # a thumb that lets the pages go, one after another
        d = note; y = np.zeros(int(d * SR) + SR // 8)
        for s in np.arange(0, d, 1 / 12): t = T(.055); b = band(N(.055), 1100, 5200) * np.exp(-t * 85) * g.uniform(.45, .8); i = int((s + g.uniform(0, .008)) * SR); y[i:i + len(b)] += b
        return y * np.minimum(1, (d + .12 - np.arange(len(y)) / SR) * 4)
    if kind == 'fall': d = note; t = T(d); return .3 * np.sin(2 * np.pi * np.cumsum(1500 - 1050 * t / d + 25 * np.sin(t * 60)) / SR) * arc(d) ** .4
    if kind == 'clap': t = T(.22); return 1.1 * band(N(.22), 900, 4200) * sum(np.where(t >= d, np.exp(-(t - d) * a), 0) for d, a in ((0, 160), (.011, 160), (.024, 26)))
    if kind == 'bass': f = 440 * 2 ** ((note - 69) / 12); t = T(.2); p = 2 * np.pi * f * t; return .8 * np.tanh(1.8 * (np.sin(p) + .4 * np.sin(2 * p))) * np.exp(-t * 7) * np.minimum(1, t * 300) * np.minimum(1, (.2 - t) * 60)
    if kind == 'drop': t = T(.35); f = 620 + 900 * np.clip((t - .02) / .09, 0, 1); return .7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16) * np.minimum(1, t * 200)
    if kind == 'splash': t = T(.9); return 1.0 * band(N(.9), 500, 5200) * (np.exp(-t * 7) * np.minimum(1, t * 60))
    if kind == 'sand': d = note if note < 9 else .8; return .5 * band(N(d), 2600, 9500) * arc(d) ** .5 * (.75 + .25 * band(N(d), 4, 30) * 3)
    if kind == 'rub': d = note if note < 9 else .5; return .55 * band(N(d), 900, 4200) * arc(d) ** .7
    if kind == 'song': d = 1.7; t = T(d); f = 440 * 2 ** ((note - 69) / 12) * (1 + .5 * arc(d) ** 2 - .12 * t) * (1 + .012 * np.sin(2 * np.pi * 5 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return .5 * (np.sin(p) + .35 * np.sin(2 * p) + .12 * np.sin(3 * p)) * arc(d) ** .8
    if kind == 'roar': t = T(1.); f = 70 + 34 * arc(1.) + 6 * np.sin(t * 60); y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(t * 160)); return .9 * band(y + .9 * N(1.), 110, 1100) * arc(1.) ** .6
    if kind == 'match': t = T(.7); return .8 * band(N(.7), 1800, 8000) * (np.exp(-t * 26) + .3 * np.exp(-((t - .16) / .1) ** 2))
    if kind == 'blow': return 1.1 * band(N(.6), 300, 2600) * arc(.6) ** 1.4
    if kind == 'thud': t = T(.3); return np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 16)
    if kind == 'whoosh': return 1.3 * band(N(.7), 250, 1400) * arc(.7) ** 2
    if kind == 'scratch': return .9 * band(N(.35), 1500, 5000) * arc(.35) * (.5 + .5 * np.sin(T(.35) * 150))
    if kind == 'bell': return .5 * tone(660, 1.4, 3.2, (1, .5, .2, .25))
    if kind == 'chime':
        y = np.zeros(int(1.6 * SR))
        for i, f in enumerate((523, 659, 784, 1047)): s = .3 * tone(f, 1., 4, (1, .3)); j = int(i * .11 * SR); y[j:j + len(s)] += s
        return y
    if kind == 'tick': return .5 * band(N(.05), 1800, 6000) * np.exp(-T(.05) * 90)
    if kind == 'wave': return 1.2 * band(N(2.2), 200, 1100) * arc(2.2) ** 2
    if kind == 'blip': t = T(.14); return .28 * np.sign(np.sin(2 * np.pi * np.where(t < .06, 880, 1320) * t)) * np.exp(-t * 12)
    if kind == 'ring': t = T(.8); return .4 * (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 1108 * t)) * (np.sin(2 * np.pi * 22 * t) > 0) * arc(.8)
    t = T(.12); return .6 * np.sin(2 * np.pi * np.cumsum(280 + 450 * t / .12) / SR) * np.exp(-t * 36) * np.minimum(1, t * 600)
def mix(events, dur, out, level=.8):
    g = np.random.default_rng(3); y = np.zeros(int(dur * SR))
    for e in events:
        s = make(e[1], g, *e[3:4]) * (e[2] if len(e) > 2 else 1); i = int(e[0] * SR); s = s[:max(0, len(y) - i)]; y[i:i + len(s)] += s
    y = y / max(1e-6, abs(y).max()) * level; k = int(.15 * SR); y[-k:] *= np.linspace(1, 0, k)
    with wave.open(out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype('<i2').tobytes())
