#!/usr/bin/env python3
"""Print one lesson's source material for a reel script (run from the Study Hub root).

  python3 tools/reels/lesson.py ca V5            the lesson (title, nutshell, explain, example, real,
                                                 objectives, mistakes, exercises with worked answers)
  python3 tools/reels/lesson.py ca V5 --brief    just title + nutshell + objectives (for the "last time" recap)
Only use facts from this output.
"""
import json, sys
from pathlib import Path
HUB = Path(__file__).resolve().parents[2]

def load(course, tid):
    base = json.load(open(HUB / 'content' / f'{course}.json', encoding='utf-8'))
    xp = HUB / 'content' / 'extra' / f'{course}.json'
    extra = json.load(open(xp, encoding='utf-8')) if xp.exists() else {}
    topics = {t['id']: t for t in base['topics']}
    for t in extra.get('newTopics', []): topics[t['id']] = t
    t = dict(topics[tid]); t.update({k: v for k, v in extra.get('topics', {}).get(tid, {}).items() if k not in ('reel',)})
    return t

def show(v, ind=''):
    if isinstance(v, str): return ind + v
    if isinstance(v, list): return '\n'.join(show(x, ind) for x in v)
    if isinstance(v, dict):
        if 'table' in v: tb = v['table']; return '\n'.join(ind + ' | '.join(map(str, r)) for r in [tb.get('head', [])] + tb.get('rows', []))
        return '\n'.join(f'{ind}{k}: ' + (show(x).replace('\n', '\n' + ind + '  ') if not isinstance(x, str) else x) for k, x in v.items())
    return ind + str(v)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    t = load(a[0], a[1])
    keys = ['title', 'nutshell', 'objectives'] if '--brief' in a else ['title', 'nutshell', 'objectives', 'explain', 'example', 'real', 'mistakes', 'exercises', 'walks', 'keys']
    for k in keys:
        if k in t and t[k]: print(f'===== {k.upper()}'); print(show(t[k]))
