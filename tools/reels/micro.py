#!/usr/bin/env python3
"""Micro-lecture pipeline (2-minute maths videos, "kit": "math"). One spec in, one finished video out.

  python3 tools/reels/micro.py <spec.json> --check          layout check + contact sheet, estimated timing (2 s; use this while writing)
  python3 tools/reels/micro.py <spec.json> --at L4,L9,31.5  full-size stills (L4 = end of line 4, or seconds)
  python3 tools/reels/micro.py <spec.json> --voice          make the narration, then the same check with the real timing
  python3 tools/reels/micro.py <spec.json> --read           print how the voice will pronounce every line
  python3 tools/reels/micro.py <spec.json> --final [DIR]    narration, music, sounds, render, mix; writes DIR/<id>.mp4 + .jpg
Output (contact sheets, stills): $REELS_HOME/out/<id>/. The drawing engine is engine2/ (native canvas, about 150 frames a second).
"""
import fcntl, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
TOOLS = Path(__file__).resolve().parent; HUB = TOOLS.parents[1]; sys.path.insert(0, str(TOOLS)); import make  # noqa: E402  (long_music, paths)
HOME, TTS, VENDOR = make.HOME, make.TTS, make.VENDOR
VERBISH = r'(?:is|has|times|plus|minus|and|or|inverse|transpose|equals|squared|cubed|union|intersect\w*|cross|goes|becomes|does|to|must|can|can\'t|isn\'t|dot|sub|into|applied|star|gives|would|will|maps|sends|turns|moves|contains|implies|only|itself|alone|on|in|times|complement)'
SAY = [(r"L'H[ôo]s?pital", 'low pee tahl'), (r'B[ée]zout', 'bay zoo'), (r'\bHasse\b', 'hossuh'), (r'\b[Cc]oprime', 'co-prime'), (r'\bgcd\b', 'G C D'), (r'\b[Xx][Oo][Rr]\b', 'ex or'), (r'\bRSA\b', 'R S eh'), (r'\bSAT\b', 'sat'), (r'\bCNF\b', 'C N F'), (r'\bDNF\b', 'D N F'), (r'\bφ\b', 'phi')]

SAY2 = [(r'\bIEEE\b', 'I triple E'), (r'\bUARTs?\b', 'you art'), (r'\bIoT\b', 'I O T'), (r'\bASCII\b', 'askey'), (r'\bEBCDIC\b', 'eb-si-dick'), (r'\bReLU\b', 'ray-loo'), (r'\bNAND(s?)\b', r'nand\1'), (r'\bNOR(s?)\b', r'nor\1'), (r'\bANDs\b', 'ands'), (r'\bNOTs\b', 'nots'), (r'\bORs\b', 'ors'), (r'\bXORs\b', 'ex ors'), (r'\bALU\b', 'eh L you'), (r'\bSPI\b', 'S P I'), (r'\bXNOR\b', 'ex nor'), (r'\b[Mm]ux(es)?\b|\bMUX\b', 'mucks'), (r'\bRAM\b', 'ram'), (r'\bWi-?Fi\b', 'why-fye'), (r'\boneM2M\b', 'one M to M'), (r'\bM2M\b', 'M to M'), (r'\bI²C\b|\bI2C\b', 'I two C')]
def speak(t, course='algebra'):
    """Spelling for the voice. A lone 'A' is read 'uh', so letter names become 'eh'. Write [a] to force a letter."""
    t = re.sub(r'\[([aA])\]', 'eh', t); t = re.sub(r'\[([A-Za-z])\]', r'\1', t)
    for a, b in SAY: t = re.sub(a, b, t)
    if course != 'algebra':                                                                         # elsewhere a leading "A" is the article
        for a, b in SAY2: t = re.sub(a, b, t)
        return re.sub(r'(?<=[a-z0-9,] )A\b', 'eh', t)
    t = re.sub(r"\bA\b(?=(?:'s)?(?:[,.;:?!]|\s+" + VERBISH + r"\b|\s+[A-Z]\b|$))", 'eh', t)      # "A times B", "A, B", "A."
    t = re.sub(r'(?<=[a-z0-9,] )A\b', 'eh', t)                                                      # any capital A inside a sentence
    return t

def voice(spec, film):
    import numpy as np, soundfile as sf
    v, sp, cache = spec.get('voice', 'am_adam'), spec.get('speed', 0.93), TTS / 'lines'; cache.mkdir(exist_ok=True)
    F = [cache / (hashlib.sha1(f"{v}|{sp}|{speak(l['say'], spec.get('course', 'algebra'))}".encode()).hexdigest()[:16] + '.wav') for l in spec['lines']]
    if not all(f.exists() for f in F):
        with open(HOME / '.tts.lock', 'w') as lk:           # one narration at a time: the model wants both cores
            fcntl.flock(lk, fcntl.LOCK_EX)
            from kokoro_onnx import Kokoro
            k = Kokoro(str(TTS / 'kokoro-v1.0.onnx'), str(TTS / 'voices-v1.0.bin'))
            for l, f in zip(spec['lines'], F):
                if f.exists(): continue
                s, sr = k.create(speak(l['say'], spec.get('course', 'algebra')), voice=v, speed=sp, lang='en-us'); i = np.where(np.abs(s) > 0.01)[0]
                sf.write(f, s[max(0, i[0] - int(.03 * sr)):i[-1] + int(.08 * sr)], sr)
    clips = [sf.read(f)[0] for f in F]; t, tl = 0.3, []
    for l, s in zip(spec['lines'], clips): tl.append([round(t, 3), round(t + len(s) / 24000, 3)]); t += len(s) / 24000 + l.get('gap', spec.get('gap', 0.65))
    dur = round(tl[-1][1] + spec.get('tail', 2.6), 2); out = np.zeros(int(dur * 24000) + 10)
    for (a, _), s in zip(tl, clips): i = int(a * 24000); out[i:i + len(s)] += s
    (film / 'audio').mkdir(parents=True, exist_ok=True); sf.write(film / 'audio' / 'vo.wav', out, 24000); json.dump({'duration': dur, 'lines': tl}, open(film / 'timeline.json', 'w')); return dur

def node(*a): 
    r = subprocess.run(['node', str(TOOLS / 'engine2' / 'run.mjs'), *map(str, a)], text=True, capture_output=True, env={**os.environ, 'REELS_HOME': str(HOME)})
    if r.returncode: sys.exit((r.stdout + r.stderr).strip())
    return r.stdout.strip()

def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    p = Path(a[0]).resolve()
    try: spec = json.load(open(p, encoding='utf-8'))
    except json.JSONDecodeError as e: sys.exit(f'ERROR the spec is not valid JSON: {e} (in JSON every TeX backslash is written twice: "\\\\frac")')
    rid = spec['id']; film = HOME / rid; film.mkdir(parents=True, exist_ok=True); out = HOME / 'out' / rid; out.mkdir(parents=True, exist_ok=True)
    if '--read' in a:
        from kokoro_onnx import Kokoro
        k = Kokoro(str(TTS / 'kokoro-v1.0.onnx'), str(TTS / 'voices-v1.0.bin'))
        for i, l in enumerate(spec['lines']): print(i, speak(l['say'], spec.get('course', 'algebra')), '|', k.tokenizer.phonemize(speak(l['say'], spec.get('course', 'algebra')), 'en-us'))
        return
    if '--voice' in a or '--final' in a: voice(spec, film)
    tl = ['--tl', film / 'timeline.json'] if '--voice' in a or '--final' in a else []
    if '--at' in a: print(node(p, '--at', a[a.index('--at') + 1], out / 'stills', *([] if not (film / 'timeline.json').exists() else ['--tl', film / 'timeline.json']))); return
    if '--final' not in a: print(node(p, '--lint', '--contact', out / 'contact.jpg', *tl)); return
    t0 = time.time(); i = a.index('--final'); dst = Path(a[i + 1]) if len(a) > i + 1 else HUB / 'content' / 'media' / 'reels'; dst.mkdir(parents=True, exist_ok=True)
    dur = json.load(open(film / 'timeline.json'))['duration']; json.dump({'title': spec['title'], 'duration': dur, 'formats': ['hd']}, open(film / 'film.json', 'w'))
    print(node(p, '--lint', *tl)); make.long_music(film, dur, spec.get('music', {}))
    node(p, '--hits', out / 'hits.json', *tl); print(node(p, '--video', out / 'video_hd.mp4', *tl))
    make.sh(f'cd {HOME} && HITS_READY=1 node {VENDOR}/sfx.mjs {rid} && node {VENDOR}/mix.mjs {rid} --vo-db 8 --music-db -7 --sfx-db -6')
    mp4 = dst / f'{rid}.mp4'; make.sh(f'ffmpeg -loglevel error -y -i {out}/final.mp4 -c:v copy -c:a aac -b:a 96k -movflags +faststart {mp4}')
    pt = spec.get('poster'); pt = f'L{pt}' if isinstance(pt, int) else pt or f"L{len(spec['lines']) // 2}"
    f = node(p, '--at', pt, out / 'poster', *tl).splitlines()[-1]; make.sh(f'ffmpeg -loglevel error -y -i {f} -vf scale=960:-1 -q:v 4 {mp4.with_suffix(".jpg")}')
    tm = json.load(open(film / 'timeline.json'))['lines']; cf = TOOLS / 'chapters.json'; ch = json.loads(cf.read_text('utf-8')) if cf.exists() else {}   # chapters for the player
    ch[rid] = [[round(tm[k][0], 1) if k else 0.0, re.sub(r'[*]', '', l['head']['big'])] for k, l in enumerate(spec['lines']) if l.get('head')]; cf.write_text(json.dumps(dict(sorted(ch.items())), ensure_ascii=False, separators=(',', ':')), 'utf-8')
    print(f'done {mp4} {mp4.stat().st_size / 1e6:.1f} MB, {dur:.0f} s of film in {time.time() - t0:.0f} s')
if __name__ == '__main__': main()
