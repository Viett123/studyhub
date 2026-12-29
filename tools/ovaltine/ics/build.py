"""Builds content/ovaltine/ics.json from the q files. Run: python3 tools/ovaltine/ics/build.py
To add a question: write one line in the right q file (helpers in dsl.py), then run this and check.sh.
Each question also gets its place on the cheat sheet: where.json (blocks) and sheet.json (made from the PDF by sheet.py)."""
import json, os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q1, q2, q3, q3b, q5, q4
from dsl import Q, TP, CH
for i, c in enumerate(CH): c['n'] = sum(q['c'] == i for q in Q)
H = os.path.dirname(os.path.abspath(__file__)); SH, WH = (json.load(open(os.path.join(H, f))) for f in ('sheet.json', 'where.json'))
for q in Q:  # where.json: which blocks of the cheat sheet answer the question, and what is missing there
    w = {'at': q.pop('_cs')} if '_cs' in q else WH.get(q['id'])
    if not w: print('no cheat sheet place yet:', q['id'], q['q'][:80]); continue
    q['cs'] = [[b['p'], b['t'], b['at'], b['in'], *([b['tip']] if 'tip' in b else [])] for b in (SH[k] for k in w['at'])]
    if 'gap' in w: q['csx'] = w['gap']
D = {'course': 'ics', 'min': 90, 'mix': {'mcq': .35, 'short': .2}, 'chapters': CH, 'skills': [t['n'] for t in TP], 'tp': TP, 'q': Q}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../content/ovaltine/ics.json')
json.dump(D, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(Q), 'questions:', ', '.join(f"{c['name']} {c['n']}" for c in CH))
