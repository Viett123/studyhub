#!/usr/bin/env python3
"""Is a lesson as complete as the best ones? Run it before a new lesson goes online.

  python3 tools/check_lesson.py <course>              every lesson, one line each
  python3 tools/check_lesson.py <course> B1 B2        these lessons, with everything that is missing
  python3 tools/check_lesson.py <file.json> B1        a course file that is not in content/ yet
  python3 tools/check_lesson.py --index               put the lesson and question counts into content/index.json
MISSING = a part of the class or lesson would be empty or weak. NOTE = fine without it, but look. Exit code 1 if something is missing.
It checks that things are there, not that they are correct: read the lesson and recompute every number yourself.
"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'content'
rd = lambda p: json.loads(p.read_text('utf-8')) if p.exists() else {}
lst = lambda x: x if isinstance(x, list) else [x] if x else []

def load(name):
    p = Path(name)
    if p.suffix == '.json': return rd(p), {}
    if not (R / f'{name}.json').exists(): sys.exit(f'No course "{name}" in content/')
    return rd(R / f'{name}.json'), rd(R / 'extra' / f'{name}.json')

def lessons(c, x):
    return [{**t, **x.get('topics', {}).get(t['id'], {})} for t in c['topics'] + x.get('newTopics', [])]

def check(t, c, x, ids):
    miss, note = [], []; need = lambda ok, s: ok or miss.append(s); tip = lambda ok, s: ok or note.append(s)
    n = t.get('nutshell') or ''; ex = t.get('exercises') or []
    need(n, 'nutshell (the idea in 2-4 sentences)'); need(len(re.findall(r'\*\*[^*]+\*\*', n)) >= 2, 'nutshell: 2+ **key terms** in bold (they become fill-in cards)')
    need(t.get('objectives'), 'objectives'); need(len(t.get('mistakes') or []) >= 2, 'mistakes: 2+ (the class step "Common mistakes")')
    need(sum(isinstance(b, dict) and 'h' in b for b in t.get('explain') or []) >= 2, 'explain: 2+ {"h"} headings (the class cuts the explanation there)')
    need(t.get('example'), 'example, solved line by line'); need(t.get('visual'), 'visual'); need(t.get('real'), 'real (a real use)'); need(t.get('summary'), 'summary')
    need(len(t.get('cards') or []) >= 4, 'cards: 4+ (the questions after each part of the class)'); tip(len(t.get('pairs') or []) >= 5, 'pairs: 5+ for the matching game')
    need(len(ex) >= 3, 'exercises: 3+ (one half done, two alone)')
    for i, e in enumerate(ex):
        h = t.get('hints', {}).get(str(i)) or lst(e.get('hint')); w = t.get('walks', {}).get(str(i)) or e.get('walk') or {}; k = f'exercise {i + 1}: '
        need(len(h) >= 3, k + f'3 hints (has {len(h)})'); need(len(set(h)) == len(h), k + 'two hints are the same')
        need(len(w.get('steps', [])) >= 2, k + 'walkthrough with steps'); need(not w or w.get('check') and w.get('trap'), k + 'walkthrough: check and trap')
        need(e.get('p') or e.get('pn') or t.get('written'), k + 'answer box (p), or a note what to compare by hand (pn)'); tip(e.get('src'), k + 'source (src)')
    tip(any(len((t.get('walks', {}).get(str(i)) or e.get('walk') or {}).get('steps', [])) >= 3 for i, e in enumerate(ex)), 'no walkthrough has 3+ steps, so the half-done exercise is very short')
    keys = x.get('mcqKeys', {}); mq = [{**q, **keys.get(q['id'], {})} for q in c.get('mcq', []) + x.get('mcq', []) if q['topic'] == t['id']]
    tip(len(mq) >= 4, f'multiple choice: 4+ if the exam has it (has {len(mq)})')
    for q in mq:
        k = f'question {q["id"]}: '; need(len(q['options']) >= 2 and len(set(q['options'])) == len(q['options']), k + 'different options, the right one first')
        need(len(q.get('whyNot') or []) == len(q['options']) and all((q.get('whyNot') or [0])[1:]), k + 'whyNot for every wrong option'); need(len(lst(q.get('hint'))) >= 2, k + '2 hints'); need(q.get('why') or q.get('key') or q.get('walk'), k + 'why')
        L = [len(o) for o in q['options']]; tip(L[0] <= 1.6 * max(L[1:]) + 6, k + 'the right option is much longer, which gives it away')
    pre = {**c.get('prereq', {}), **x.get('prereq', {})}; need(t['id'] in pre, 'prereq entry (may be [])'); need(all(p in ids for p in pre.get(t['id'], [])), 'prereq names a lesson that does not exist')
    need(t.get('part') in c['parts'] or any(n is not None and n.get('id') == t['id'] for n in x.get('newTopics', [])), 'part is not in the course parts')
    fm = x.get('formats') or c.get('formats') or []; tip(any(t['id'] in f['t'] for f in fm), 'answer format in exam layout (formats)'); tip(t.get('videos') or t.get('reel'), 'video (lesson-reel skill)')
    bad = [m for m in re.findall(r'\S*[A-Za-z_]->[A-Za-z_]\S*', re.sub(r'`[^`]*`', '', json.dumps([t.get(k) for k in ('nutshell', 'explain', 'mistakes', 'summary', 'cards')], ensure_ascii=False)))]; tip(not bad, '-> outside code style: ' + ', '.join(bad[:3]))
    return miss, note

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == '--index':
        ix = json.loads((R / 'index.json').read_text('utf-8'))
        for m in ix:
            c, x = load(m['id']); m['topics'] = len(c['topics']); m['mcq'] = len(c.get('mcq', []))
        (R / 'index.json').write_text(json.dumps(ix, ensure_ascii=False, indent=1), 'utf-8'); return print('index.json updated')
    c, x = load(a[0]); T = lessons(c, x); ids = {t['id'] for t in T}; only = a[1:]; bad = 0
    if set(only) - ids: sys.exit('No lesson ' + ', '.join(set(only) - ids))
    if len(ids) < len(T): print('MISSING two lessons share one id'); bad = 1
    if not a[0].endswith('.json') and c['id'] not in [m['id'] for m in rd(R / 'index.json')]: print('MISSING the course is not in content/index.json, so the site does not show it'); bad = 1
    for t in T:
        if t.get('tutorial') or only and t['id'] not in only: continue
        m, n = check(t, c, x, ids); bad += bool(m)
        if only: print(f"\n{t['id']} {t['title']}: " + ('complete' if not m else f'{len(m)} missing')); [print('  MISSING', s) for s in m]; [print('  NOTE   ', s) for s in n]
        else: print(f"{t['id']:5} {'ok' if not m else str(len(m)) + ' missing':12} " + ('; '.join(m[:3]) + (' ...' if len(m) > 3 else ''))[:150])
    if not only: print(f"\n{sum(1 for t in T if not t.get('tutorial')) - bad} of {sum(1 for t in T if not t.get('tutorial'))} lessons complete")
    sys.exit(1 if bad else 0)
if __name__ == '__main__': main()
