#!/usr/bin/env python3
"""Put class material into the site: python3 tools/reels/class/merge.py <course> <file.json> ...   (shape: _example.json, see ../WORKER.md)"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3] / 'content'; course = sys.argv[1]
cf, xf = R / f'{course}.json', R / 'extra' / f'{course}.json'; c, x = json.loads(cf.read_text('utf-8')), json.loads(xf.read_text('utf-8')); T = {t['id']: t for t in c['topics']}
for p in sys.argv[2:]:
    d = json.loads(Path(p).read_text('utf-8')); new = d.pop('newExercises', {})
    for t, L in new.items():
        for e in L:
            if e['q'] not in [q['q'] for q in T[t]['exercises']]: T[t]['exercises'].append(e)
    for t, v in d.items():
        L, H = T[t]['exercises'], v.pop('heads', [])
        for i, n in (v.pop('pn', None) or {}).items(): L[int(i)]['pn'] = n
        if v.get('nutshell'): T[t]['nutshell'] = v.pop('nutshell')
        ex = T[t]['explain']
        if H and not all(any(isinstance(b, dict) and b.get('h') == h for b in ex) for _, h in H):
            for i, h in sorted(H, reverse=True): ex.insert(int(i), {'h': h})
        have = {str(i) for i in range(len(L))}; assert set(v['hints']) <= have and set(v['walks']) <= have, t
        x['topics'].setdefault(t, {}).update(v); print(t, 'hints', len(v['hints']), 'of', len(L), 'cards', len(v['cards']))
raw = cf.read_text('utf-8'); cf.write_text(json.dumps(c, ensure_ascii=False, indent=1) if raw[:2] == '{\n' else json.dumps(c, ensure_ascii=False, separators=(',', ':')) if '": ' not in raw[:200] else json.dumps(c, ensure_ascii=False), 'utf-8')
xf.write_text(json.dumps(x, ensure_ascii=False, indent=1), 'utf-8')
