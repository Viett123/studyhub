"""Merge tutor-style hints and walkthroughs into content/extra/<course>.json.
Every module in tools/tutor (except this one) may define W = {course: {(topic, index): {"hint": [...], "walk": {...}}}}.
Run from the repo root: python3 tools/tutor/build.py"""
import json, os, sys, glob, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
ALL = {}; ALLM = {}
for f in sorted(glob.glob(os.path.join(HERE, '*.py'))):
    name = os.path.basename(f)[:-3]
    if name == 'build': continue
    mod = importlib.import_module(name)
    for c, items in getattr(mod, 'M', {}).items():
        for k, v in items.items():
            if k in ALLM.setdefault(c, {}): print('duplicate mcq', c, k, 'in', name)
            ALLM[c][k] = v
    for c, items in getattr(mod, 'W', {}).items():
        for k, v in items.items():
            if k in ALL.setdefault(c, {}): print('duplicate', c, k, 'in', name)
            ALL[c][k] = v
errors = []
for c in ALLM:
    ALL.setdefault(c, {})
for c, items in ALL.items():
    base = json.load(open(os.path.join(ROOT, f'content/{c}.json'), encoding='utf-8'))
    xp = os.path.join(ROOT, f'content/extra/{c}.json')
    extra = json.load(open(xp, encoding='utf-8')) if os.path.exists(xp) else {}
    topics = {t['id']: t for t in base['topics'] + extra.get('newTopics', [])}
    over = extra.setdefault('topics', {})
    for o in over.values(): o.pop('walks', None); o.pop('hints', None)
    for (tid, i), v in items.items():
        t = topics.get(tid); exs = (over.get(tid, {}).get('exercises') or (t or {}).get('exercises') or [])
        if not t or i >= len(exs): errors.append(f'{c} {tid}#{i}: no such exercise'); continue
        if len(v.get('hint', [])) < 2: errors.append(f'{c} {tid}#{i}: fewer than 2 hints')
        w = v.get('walk', {})
        if len(w.get('steps', [])) < 2: errors.append(f'{c} {tid}#{i}: fewer than 2 steps')
        o = over.setdefault(tid, {})
        if v.get('hint'): o.setdefault('hints', {})[str(i)] = v['hint']
        if w: o.setdefault('walks', {})[str(i)] = w
    if c in ALLM:
        bank = {m['id']: m for m in base.get('mcq', []) + extra.get('mcq', [])}
        mk = extra.setdefault('mcqKeys', {})
        for qid, v in ALLM[c].items():
            q = bank.get(qid)
            if not q: errors.append(f'{c} mcq {qid}: no such question'); continue
            if len(v['whyNot']) != len(q['options']): errors.append(f'{c} mcq {qid}: {len(v["whyNot"]) - 1} reasons for {len(q["options"]) - 1} wrong options')
            if len(v['walk']['steps']) < 2: errors.append(f'{c} mcq {qid}: fewer than 2 steps')
            mk[qid] = {'hint': v['hint'], 'walk': v['walk'], 'whyNot': v['whyNot']}
        print(f'{c}: {len(ALLM[c])} of {len(bank)} multiple-choice questions keyed')
    if not errors:
        json.dump(extra, open(xp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    total = sum(len(t.get('exercises', [])) for t in topics.values())
    print(f'{c}: {len(items)} of {total} exercises have tutor walkthroughs')
if errors: print('\n'.join(errors)); sys.exit(1)
