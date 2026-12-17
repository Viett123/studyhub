"""Build content/extra/law.json: class quiz, keys for the whole bank, new lessons, R5 additions.
Run from the repo root: python3 tools/law/build_law.py"""
import json, os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from classquiz1_keys import K as CQK
from keys1 import K as K1
from keys2 import K as K2
from keys3 import K as K3
import new_content as N

base = json.load(open(os.path.join(ROOT, 'content/law.json'), encoding='utf-8'))
xp = os.path.join(ROOT, 'content/extra/law.json')
extra = json.load(open(xp, encoding='utf-8'))
errors = []

# --- keys for the existing bank (base + LA2 true/false) -------------------------------
KEYS = {**K1, **K2, **K3}
mcq_keys = {}
la_mcq = [m for m in extra['mcq'] if m['id'].startswith('la')]
for m in base['mcq'] + la_mcq:
    k = KEYS.get(m['id'])
    if not k: errors.append('no key for ' + m['id']); continue
    key, whynot = k
    if len(whynot) != len(m['options']) - 1: errors.append(f"{m['id']}: {len(whynot)} reasons for {len(m['options'])-1} wrong options")
    mcq_keys[m['id']] = {'key': key, 'whyNot': [None] + whynot}

# --- class quiz -------------------------------------------------------------------------
raw = json.load(open(os.path.join(HERE, 'classquiz1_raw.json'), encoding='utf-8'))
cq = []
for r in raw:
    n = r['n']; topic, key, wn = CQK[n]
    ci = r['opts'].index(r['ans'])
    order = [ci] + [i for i in range(len(r['opts'])) if i != ci]
    for i in order[1:]:
        if i not in wn: errors.append(f'class quiz Q{n}: no reason for option {"abcd"[i]}')
    cq.append({'id': f'cq{n}', 'topic': topic, 'q': r['q'], 'options': [r['opts'][i] for i in order],
               'why': '', 'key': key, 'whyNot': [None] + [wn.get(i, '') for i in order[1:]],
               'src': f'Class quiz · Q{n}', 'verified': True})

# --- new scenario questions ---------------------------------------------------------------
new = []
for (id_, topic, q, opts, key, wn) in N.MCQ:
    if len(wn) != len(opts) - 1: errors.append(id_ + ': reasons mismatch')
    new.append({'id': id_, 'topic': topic, 'q': q, 'options': opts, 'why': '', 'key': key, 'whyNot': [None] + wn, 'src': 'Scenario drill'})

# --- lessons ------------------------------------------------------------------------------
keep = [t for t in extra['newTopics'] if t['id'] not in ('R6', 'X2')]
newTopics = keep + [N.R6, N.X2]
r5 = next(t for t in base['topics'] if t['id'] == 'R5')
add = copy.deepcopy(N.R5_EXTRA); ex_add = add.pop('exercises_add')
add['explain'] = r5['explain'] + N.R5_EXTRA_EXPLAIN
add['exercises'] = r5['exercises'] + ex_add
topics = extra.get('topics', {}); topics['R5'] = add

prereq = extra.get('prereq', {}); prereq.update({'R6': ['R5'], 'X2': ['X1', 'R5']})

total = len(base['mcq']) + len(la_mcq) + len(cq) + len(new)
course = dict(N.COURSE); course['method'] = course['method'].replace('a 200-question bank', f'a {total}-question bank')

out = {'course': course, 'newTopics': newTopics, 'topics': topics, 'mcq': la_mcq + cq + new, 'mcqKeys': mcq_keys, 'prereq': prereq}
for k in extra:
    if k not in out: out[k] = extra[k]
if errors:
    print('\n'.join(errors)); sys.exit(1)
json.dump(out, open(xp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'ok: {total} questions ({len(cq)} class quiz, {len(new)} new), {len(mcq_keys)} keyed from the old bank, lessons {[t["id"] for t in newTopics]}')
