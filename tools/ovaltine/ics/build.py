"""Builds content/ovaltine/ics.json from the q files. Run: python3 tools/ovaltine/ics/build.py
To add a question: write one line in the right q file (helpers in dsl.py), then run this and check.sh."""
import json, os, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q1, q2, q3, q3b, q4
from dsl import Q, TP, CH
for i, c in enumerate(CH): c['n'] = sum(q['c'] == i for q in Q)
D = {'course': 'ics', 'min': 90, 'chapters': CH, 'skills': [t['n'] for t in TP], 'tp': TP, 'q': Q}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../content/ovaltine/ics.json')
json.dump(D, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(Q), 'questions:', ', '.join(f"{c['name']} {c['n']}" for c in CH))
