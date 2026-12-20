#!/usr/bin/env python3
"""Lesson reel pipeline. One spec in, one installed video out.

  python3 tools/reels/make.py tools/reels/specs/ca-N5.json --preview   narration + music + contact sheet (fast, for review)
  python3 tools/reels/make.py tools/reels/specs/ca-N5.json --final     full render, sound, mix, 720p encode, install in the Study Hub
  python3 tools/reels/make.py tools/reels/specs/ca-N5.json --at 3,12   stills at given seconds (spot checks)

Run from the Study Hub root. Build folders live in $REELS_HOME (default /home/claude/reels), which holds
node_modules (playwright, three). Narration: Kokoro TTS (local, free); lines are cached by text.
"""
import hashlib, json, os, shutil, subprocess, sys, time
from pathlib import Path

HUB = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent
ENGINE, VENDOR = TOOLS / 'engine', TOOLS / 'vendor'
HOME = Path(os.environ.get('REELS_HOME', '/home/claude/reels'))
TTS = Path(os.environ.get('KOKORO_HOME', Path.home() / '.cache' / 'kokoro'))
ENV = {**os.environ, 'PLAYWRIGHT_BROWSERS_PATH': os.environ.get('PLAYWRIGHT_BROWSERS_PATH', '/opt/pw-browsers')}

def sh(cmd, **kw):
    r = subprocess.run(cmd, shell=True, env=ENV, text=True, capture_output=True, **kw)
    if r.returncode: sys.exit(f'FAILED: {cmd}\n{r.stdout[-2000:]}\n{r.stderr[-3000:]}')
    return r.stdout

def setup():
    HOME.mkdir(parents=True, exist_ok=True)
    if not (HOME / 'node_modules' / 'three').exists():
        if not (HOME / 'package.json').exists(): sh(f'cd {HOME} && npm init -y')
        sh(f'cd {HOME} && npm i -D playwright@1.63.0 && npm i three opentype.js')
    try: import kokoro_onnx  # noqa
    except ImportError: sh('pip install --break-system-packages -q kokoro-onnx soundfile')
    TTS.mkdir(parents=True, exist_ok=True)
    for f in ['kokoro-v1.0.onnx', 'voices-v1.0.bin']:
        if not (TTS / f).exists(): sh(f'curl -sSL -o {TTS / f} https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{f}')

def narrate(spec, film):
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    k = None; voice = spec.get('voice', 'am_michael'); speed = spec.get('speed', 1.0)
    cache = TTS / 'lines'; cache.mkdir(exist_ok=True)
    clips = []
    for line in spec['lines']:
        say = line['say']; key = hashlib.sha1(f'{voice}|{speed}|{say}'.encode()).hexdigest()[:16]; f = cache / f'{key}.wav'
        if not f.exists():
            k = k or Kokoro(str(TTS / 'kokoro-v1.0.onnx'), str(TTS / 'voices-v1.0.bin'))
            s, sr = k.create(say, voice=voice, speed=speed, lang='en-us')
            idx = np.where(np.abs(s) > 0.01)[0]; s = s[max(0, idx[0] - int(.03 * sr)):idx[-1] + int(.08 * sr)]
            sf.write(f, s, sr)
        s, sr = sf.read(f); clips.append(s)
    t = 0.3; tl = []
    for line, s in zip(spec['lines'], clips):
        tl.append([round(t, 3), round(t + len(s) / 24000, 3)]); t += len(s) / 24000 + line.get('gap', 0.6)
    dur = round(t - spec['lines'][-1].get('gap', 0.6) + spec.get('tail', 2.8), 2)
    out = np.zeros(int(dur * 24000) + 10)
    for (a, _), s in zip(tl, clips): i = int(a * 24000); out[i:i + len(s)] += s
    (film / 'audio').mkdir(exist_ok=True); sf.write(film / 'audio' / 'vo.wav', out, 24000)
    json.dump({'duration': dur, 'lines': tl}, open(film / 'timeline.json', 'w'))
    return dur, tl

def synth_music(name, mu):
    sh(f"cd {HOME} && uv run {VENDOR}/beats.py {name} --synth --flavor {mu.get('flavor', 'lofi')} --mode {mu.get('mode', 'dorian')} --tonic {mu.get('tonic', 'D')} --bpm {mu.get('bpm', 92)} --drop 2")

def long_music(film, dur, mu):
    """beats.py holds the whole film in memory and runs out of RAM past ~4 min. Instead synthesize one
    70 s bed per music style (cached), then loop its main section to the film's length on the same grid."""
    import numpy as np, soundfile as sf
    key = hashlib.sha1(json.dumps(mu, sort_keys=True).encode()).hexdigest()[:8]; bed = HOME / f'_bed_{key}'
    if not (bed / 'audio' / 'music.wav').exists():
        bed.mkdir(parents=True, exist_ok=True); (bed / 'audio').mkdir(exist_ok=True)
        json.dump({'title': 'bed', 'duration': 70, 'formats': ['hd']}, open(bed / 'film.json', 'w'))
        synth_music(bed.name, mu)
    b = json.load(open(bed / 'beats.json')); a, sr = sf.read(bed / 'audio' / 'music.wav')
    per, off = b['period'], b['offset']; m0 = next(s['beat'] for s in b['sections'] if s['name'] == 'main')
    i0 = int(round((off + m0 * per) * sr)); i1 = int(round((off + (m0 + 64) * per) * sr))
    n = int(dur * sr); parts = [a[:i0]]; total = i0
    while total < n: parts.append(a[i0:i1]); total += i1 - i0
    out = np.concatenate(parts)[:n].copy(); fl = int(2.5 * sr); out[-fl:] *= np.linspace(1, 0, fl)[:, None] if out.ndim > 1 else np.linspace(1, 0, fl)
    sf.write(film / 'audio' / 'music.wav', out, sr)
    beats = [round(off + i * per, 5) for i in range(int((dur - off) / per) + 1)]
    nb = len(beats); energy = b.get('bar_energy') or [0.1]; me = energy[m0 // 4:(m0 + 64) // 4] or energy
    json.dump({**b, 'beats': beats, 'detected': [], 'downbeats': beats[::4], 'duration': dur,
               'sections': [{'name': 'intro', 'beat': 0}, {'name': 'main', 'beat': m0}, {'name': 'end', 'beat': max(m0, (nb // 4 - 1) * 4)}],
               'bar_energy': (energy[:m0 // 4] + me * (nb // len(me) + 2))[:(nb + 3) // 4],
               'source': b.get('source', '') + f'; main section looped to {dur:.1f} s (make.py)'}, open(film / 'beats.json', 'w'), indent=1)

def build(spec_path):
    spec = json.load(open(spec_path)); rid = spec['id']; film = HOME / rid
    film.mkdir(parents=True, exist_ok=True)
    for name in ['index.html', 'film.js', 'lib', 'kits', 'fonts']:
        p = film / name
        if p.is_symlink() or p.exists():
            if p.is_dir() and not p.is_symlink(): shutil.rmtree(p)
            else: p.unlink()
        p.symlink_to(ENGINE / name)
    shutil.copy(spec_path, film / 'spec.json')
    dur, tl = narrate(spec, film)
    json.dump({'title': spec.get('title', rid), 'duration': dur, 'formats': ['hd'], 'poster': spec.get('poster', round(dur * 0.35, 2))}, open(film / 'film.json', 'w'))
    mu = spec.get('music', {}); mkey = json.dumps([mu, dur])
    stamp = film / 'audio' / '.music'
    if not (stamp.exists() and stamp.read_text() == mkey):
        if dur <= 80: synth_music(rid, mu)
        else: long_music(film, dur, mu)
        stamp.write_text(mkey)
    print(f'{rid}: {len(tl)} lines, {dur:.1f} s')
    return spec, rid, film, dur

def render(rid, *args, timeout=3600):
    return sh(f'cd {HOME} && node {VENDOR}/render.mjs --film {rid} --format hd --workers ' + os.environ.get('REEL_WORKERS', '2') + ' ' + ' '.join(args), timeout=timeout)

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    setup(); spec, rid, film, dur = build(a[0]); out = HOME / 'out' / rid
    if '--at' in a:
        render(rid, '--at', a[a.index('--at') + 1]); print('stills:', out / 'stills'); return
    if '--preview' in a or '--final' not in a:
        render(rid, '--contact', '--every', str(max(2, round(dur / 0.652 / 60))))
        print('contact sheet:', out / 'contact_hd_p1.png'); return
    t0 = time.time()
    render(rid, '--video-only', '--fps', '30')
    render(rid, '--hits')
    sh(f'cd {HOME} && node {VENDOR}/sfx.mjs {rid} && node {VENDOR}/mix.mjs {rid} --vo-db 8 --music-db -5 --sfx-db -4')
    src = out / 'final.mp4'
    dst = HUB / 'content' / 'media' / 'reels' / f'{rid}.mp4'; dst.parent.mkdir(parents=True, exist_ok=True)
    sh(f'ffmpeg -loglevel error -y -i {src} -c:v libx264 -crf 25 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart {dst}')
    poster = json.load(open(film / 'film.json'))['poster']
    sh(f'ffmpeg -loglevel error -y -ss {poster} -i {dst} -frames:v 1 -q:v 4 {dst.with_suffix(".jpg")}')
    course, topic = spec['course'], spec['topic']; xp = HUB / 'content' / 'extra' / f'{course}.json'
    x = json.load(open(xp, encoding='utf-8')) if xp.exists() else {}
    x.setdefault('topics', {}).setdefault(topic, {})['reel'] = f'content/media/reels/{rid}.mp4'
    json.dump(x, open(xp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'installed {dst} ({dst.stat().st_size / 1e6:.1f} MB, {dur:.0f} s) in {(time.time() - t0) / 60:.1f} min; registered {course}:{topic}')

if __name__ == '__main__':
    main()
