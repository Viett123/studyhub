#!/usr/bin/env python3
"""python3 tools/reels/class/todo.py <ID> [class/<name>.json]: what a Law lesson still needs"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]/'content'; c=json.loads((R/'law.json').read_text('utf-8')); x=json.loads((R/'extra/law.json').read_text('utf-8')); id=sys.argv[1]
t={a['id']:a for a in c['topics']+x['newTopics']}[id]; o=x['topics'].get(id,{}); ex=o.get('exercises') or t['exercises']
v=json.loads(Path(sys.argv[2]).read_text('utf-8')).get(id,{}) if len(sys.argv)>2 else {}
get=lambda k: v.get(k) or o.get(k) or t.get(k)
miss=[k for k in ('objectives','cards','pairs','mistakes','summary','visual') if not get(k)]
if sum(1 for b in t['explain'] if isinstance(b,dict) and b.get('h'))+len(v.get('heads',[]))<2: miss.append('heads')
for i,e in enumerate(ex):
    for k,n in (('hint','hints'),('walk','walks')):
        if not e.get(k) and str(i) not in v.get(n,{}): miss.append(f'{n} {i}')
    if not (e.get('p') or e.get('pn')) and str(i) not in v.get('p',{}) and str(i) not in v.get('pn',{}): miss.append(f'p or pn {i}')
q=[m for m in c['mcq']+x['mcq'] if m['topic']==id and not (m.get('hint') or x['mcqKeys'].get(m['id'],{}).get('hint') or m['id'] in v.get('mcqHints',{}))]
print(id,'MISSING:' if miss else 'lesson part complete',', '.join(miss)); print(len(q),'questions without a hint')
if len(sys.argv)<3 or q:
    for m in q: k=x['mcqKeys'].get(m['id'],{}); print(f"\n[{m['id']}] {m['q']}\n  RIGHT: {m['options'][0]}\n  " + '\n  '.join('wrong: '+z for z in m['options'][1:]) + '\n  key: ' + ' '.join(m.get('key') or k.get('key') or [m.get('why','')]))
