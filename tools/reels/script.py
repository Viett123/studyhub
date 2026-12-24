#!/usr/bin/env python3
"""Print a micro-lecture as plain text for a reviewer: what is said, what is on screen, the notes.
    python3 tools/reels/script.py algebra-T4 [algebra-T5a ...]"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent
def ev(e):
    f, a, o = e[0], e[1], e[2] if len(e) > 2 else {}
    if a in ('bot', 'zoom', 'pulse'): return None
    o = {k: v for k, v in o.items() if k not in ('x', 'y', 'size', 'color', 'w', 'h', 'align', 'dur', 'r', 'over', 'lh', 'cell_', 'lx', 'ly', 'ld', 'unit', 'grid', 'ticks', 'width', 'rowh', 'colw', 'side', 'span', 'nodes', 's')}
    i = o.pop('id', ''); t = o.pop('type', '')
    return f"{a} {i}{':' + t if t else ''} " + json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('\\\\', '\\') if o else f'{a} {i}'
for name in sys.argv[1:]:
    s = json.loads((R / f'specs/{name}.json').read_text('utf-8')); W = sum(len(l['say'].split()) for l in s['lines'])
    print(f"\n######## {name} | {s['title']} | {s.get('part') or 'single'} | {W} words, {len(s['lines'])} lines | {s['end'].get('next')}")
    for i, l in enumerate(s['lines']):
        if l.get('head'): print(f"== [{l['head']['small']}] {l['head']['big']}")
        print(f"L{i} SAY {l['say']}\n   CAP {l.get('cap', '-')}")
        b = [x for x in map(ev, l.get('do', [])) if x]
        if b: print('   BOARD ' + ' | '.join(b)[:700])
    n = s['notes']; print(f"NOTES understand: {n['understand']}\n  remember: " + ' // '.join(n['remember']) + f"\n  trap: {n['trap']}\n  check: {n['check']['q']} => {n['check']['a']}")
