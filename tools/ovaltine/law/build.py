"""Builds content/ovaltine/law.json. Run: sh tools/ovaltine/law/check.sh (builds and checks).
laws.py  the law texts beside the questions      teacher.py  the lecturer's quizzes from the site, unchanged
s1.py, s2.py  the lecturer's class sheets, word for word      q1.py, q2.py, q3.py  new questions and the topics"""
import json, os, re, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import q1, q2, q3, s1, s2, teacher
import dsl
from dsl import Q, TP, CH, at, add, md, chapter
from laws import LAW
NEWQ = len(Q)
s1.ch1(); s1.ch2(); s2.purpose(); s2.art9(); s2.informed(); s2.rights(); teacher.quizzes(); q3.assignments(); SHEETS = len(Q)
# exercises of the site. The long class lists are left out: s1.py and s2.py have every case of them.
SKIP = {('P1', 3), ('P1', 4), ('G1', 4), ('G2', 3), ('R1', 3), ('R1', 4), ('R2', 4), ('R4', 3), ('S1', 4), ('S1', 5), ('S1', 6), ('S2', 4), ('S3', 4), ('S3', 5), ('S3', 6), ('K1', 5), ('K1', 6), ('K2', 4),
        ('G1', 0), ('G1', 1), ('K1', 1), ('K1', 2), ('K1', 3)}  # the last five repeat cases of the sheets
for l, t in teacher.T.items():
    if l in ('LA1', 'LA2'): continue
    at(l)
    for n, e in enumerate(teacher.X['topics'].get(l, {}).get('exercises') or t['exercises']):
        if (l, n) in SKIP: continue
        p = [{**({'x': x['x']} if x.get('x') else {}), 's': {k: v for k, v in x['s'].items() if k != 'show'}} for x in e.get('p', [])]
        for x, y in zip(p, e.get('p', [])):
            if x['s']['t'] == 'ord': x['s'] = {'t': 'ord', 'o': [y['s']['o'][i] for i in y['s']['show']], 'v': [y['s']['show'].index(i) for i in range(len(y['s']['o']))]}
            if x['s']['t'] == 'pick' and max(map(len, x['s']['o'])) > 24: x['s']['col'] = 1
        w = e.get('key') or (e['a'] if not p else None); a = '\n\n'.join(e['a'])
        add('ex', teacher.lead(e), a, teacher.why(e), p or None, hint=e.get('hint') or [], s=teacher.label(e['src']) if e.get('src') else 'Study Hub exercise', w=w if not p or e.get('key') else None, law=teacher.cite(a + ' ' + ' '.join(s['t'] + ' ' + s['b'] for s in (e.get('walk') or {}).get('steps', [])) + ' ' + e['q'], l), t=min(300, 40 + 25 * max(len(p), 1) if p else 240))
# mock tests
for m, name, mins in (('lawDemo', "Lecturer's Demo Test", 60), ('lawF1', 'Final format, mock 1', 90), ('lawF2', 'Final format, mock 2', 90)):
    M = next(x for x in teacher.X['mocks'] if x['id'] == m); chapter(name, 1); CH[-1]['min'] = mins; c = len(CH) - 1
    for n, q in enumerate(M['questions']):
        at(q['topic']); dsl.cur['c'] = c; a = '\n\n'.join(q['a']); law = teacher.cite(a + ' ' + q['q'], q['topic'], 4); S = "Lecturer's Demo Test" if m == 'lawDemo' else 'Mock test'; i = f'L-{m[3:]}-{n + 1}'
        if 'options' in q: add('mcq', q['q'], f"**{q['options'][q['correct']]}**", a, [{'s': {'t': 'pick', 'o': q['options'], 'v': q['correct'], 'col': 1}}], s=S, law=law, t=60, id=i)
        else: add('short', q['q'], a, '', w=q['a'], s=S + ', 10 points', law=law, t=600, id=i)
# every topic needs three basics: if it has fewer, its shortest new questions become basics
for i, t in enumerate(TP):
    l = [q for q in Q if q['k'][0] == i and not CH[q['c']].get('exam')]; miss = 3 - sum(1 for q in l if q.get('b'))
    for q in sorted((q for q in l if not q.get('b') and q.get('p') and q['t'] <= 90), key=lambda q: (q['s'] != dsl.NEW, q['t'], len(q['q'])))[:max(miss, 0)]: q['b'] = 1
Q.sort(key=lambda q: (q['c'], CH[q['c']].get('exam') and 0 or q['k'][0], 0 if q.get('b') else 1) if not CH[q['c']].get('exam') else (q['c'], 0, 0))
for i, c in enumerate(CH): c['n'] = sum(q['c'] == i for q in Q)
D = {'course': 'law', 'min': 90, 'mix': {'mcq': .45, 'short': .12}, 'chapters': CH, 'skills': [t['n'] for t in TP], 'tp': [{**t, 'h': re.sub(r'^<p>|</p>$', '', md(t['h']))} for t in TP], 'laws': {k: [a, b, md(c)] for k, (a, b, c) in LAW.items()}, 'q': Q}
for t in D['tp']:
    if t['l'] in ('LA1', 'LA2'): del t['v']
json.dump(D, open(os.path.join(HERE, '../../../content/ovaltine/law.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(Q), 'questions:', NEWQ, 'new,', SHEETS - NEWQ, 'from class sheets, quizzes and assignments;', ', '.join(f"{c['name']} {c['n']}" for c in CH))
from collections import Counter
for i, t in enumerate(TP):
    l = [q for q in Q if q['k'][0] == i and not CH[q['c']].get('exam')]; b = sum(1 for q in l if q.get('b'))
    if b < 3 or len(l) < 6: print('thin topic:', t['l'], len(l), 'questions,', b, 'basics')
