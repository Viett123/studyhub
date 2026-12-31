#!/usr/bin/env python3
"""python3 tools/reels/class/merge_law.py <file.json> ...: class material of Law lessons into content/ (exercises may live in extra)"""
import json, sys
from pathlib import Path
R=Path(__file__).resolve().parents[3]/'content'; cf,xf=R/'law.json',R/'extra/law.json'; c,x=json.loads(cf.read_text('utf-8')),json.loads(xf.read_text('utf-8'))
B={t['id']:t for t in c['topics']}; N={t['id']:t for t in x['newTopics']}
for p in sys.argv[1:]:
    for t,v in json.loads(Path(p).read_text('utf-8')).items():
        src=B.get(t) or N[t]; o=x['topics'].setdefault(t,{}); L=o.get('exercises') or src['exercises']
        for k in ('p','pn'):
            for i,b in (v.pop(k,None) or {}).items(): L[int(i)][k]=b
        for i,h in sorted(v.pop('heads',[]),reverse=True):
            if not any(isinstance(b,dict) and b.get('h')==h for b in src['explain']): src['explain'].insert(int(i),{'h':h})
        for q,h in (v.pop('mcqHints',None) or {}).items():
            m=[a for a in x['mcq'] if a['id']==q]
            if m: m[0]['hint']=h
            else: assert any(a['id']==q for a in c['mcq']),q; x['mcqKeys'].setdefault(q,{})['hint']=h
        for i,h in v.pop('hints',{}).items(): L[int(i)]['hint']=h
        for i,w in v.pop('walks',{}).items(): L[int(i)]['walk']=w
        o.update(v) if t in B else src.update(v)
        if not o: x['topics'].pop(t)
        print(t,'exercises',len(L),'with walk',sum(1 for e in L if e.get('walk')))
cf.write_text(json.dumps(c,ensure_ascii=False,separators=(',',':')),'utf-8'); xf.write_text(json.dumps(x,ensure_ascii=False,indent=1),'utf-8')
