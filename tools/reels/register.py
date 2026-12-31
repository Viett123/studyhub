#!/usr/bin/env python3
"""Put the finished micro-lectures of a course into the site.

    python3 tools/reels/register.py algebra

Reads every tools/reels/specs/<course>-<topic>[a|b|c|1|2].json that has a finished film in content/media/reels/
and writes topics.<topic>.videos in content/extra/<course>.json (title, part, length, understand/remember/trap/check).
Chapters: tools/reels/chapters.json, filled from the film's own timing by `micro.py --final`.
Pause question: tools/reels/asks/<course>.json {"L1a": {"q", "o": [right, wrong, wrong], "why"}}; the video stops before its last part.
"""
import json, re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; course = sys.argv[1]
topics = [t['id'] for t in json.loads((R / f'content/{course}.json').read_text('utf-8'))['topics']]
xf = R / f'content/extra/{course}.json'; topics += [t['id'] for t in (json.loads(xf.read_text('utf-8')).get('newTopics') or [] if xf.exists() else [])]   # lessons added later
plan = [l.split('|')[0].split('(')[0].split(',')[0].strip() for l in '\n'.join(p.read_text('utf-8') for p in sorted((R / 'tools/reels/micro').glob('PLAN*.md'))).splitlines() if l.startswith(course + '-')]
ids = sorted({p.stem for p in (R / 'tools/reels/specs').glob(course + '-*.json')}, key=lambda i: (plan.index(i) if i in plan else 999, i))
out, missing = {}, []
tex = lambda s: re.sub(r'\$([^$]+)\$', lambda m: '\\(' + re.sub(r'\\([RZNQ])(?![A-Za-z])', r'\\mathbb{\1}', m[1]) + '\\)', s)   # $..$ -> \(..\), as in the lessons
rd = lambda p: json.loads(p.read_text('utf-8')) if p.exists() else {}
CH, ASK = rd(R / 'tools/reels/chapters.json'), rd(R / f'tools/reels/asks/{course}.json')
def topic_of(v):
    for k in range(len(v), 0, -1):
        if v[:k] in topics: return v[:k]
for i in ids:
    s = json.loads((R / f'tools/reels/specs/{i}.json').read_text('utf-8')); v = i.split('-', 1)[1]; t = topic_of(v)
    mp4 = R / f'content/media/reels/{i}.mp4'
    if not s.get('notes') or not t: continue
    if not mp4.exists(): missing.append(i); continue
    sec = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mp4)], capture_output=True, text=True).stdout or 0)
    n = s['notes']; e = {'id': v, 'src': f'content/media/reels/{i}.mp4', 'title': re.sub(r'[*$]', '', s['title'])}
    if s.get('part') and s['part'] != '-': e['part'] = s['part']
    e['sec'] = round(sec); e['understand'] = n['understand']; e['remember'] = n['remember']; e['trap'] = n['trap']; e['check'] = [n['check']['q'], n['check']['a']]
    if i in CH: e['ch'] = [[a, tex(b)] for a, b in CH[i]]
    if v in ASK and i in CH: e['ask'] = [{'t': CH[i][-1][0], **ASK[v]}]
    out.setdefault(t, []).append(e)
f = R / f'content/extra/{course}.json'; x = json.loads(f.read_text('utf-8')); T = x.setdefault('topics', {})
for t in T.values(): t.pop('videos', None)
for t in topics:
    if t in out: T.setdefault(t, {})['videos'] = sorted(out[t], key=lambda e: e['id'])
f.write_text(json.dumps(x, ensure_ascii=False, indent=1), 'utf-8')
print(sum(map(len, out.values())), 'videos in', len(out), 'lessons;', 'not rendered yet: ' + ', '.join(missing) if missing else 'all rendered')
