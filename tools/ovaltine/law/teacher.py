"""The lecturer's questions from the site's Law course: quizzes word for word, class exercises as the site has them. Long lists become one question per case.
Adds the citation (law), the hints and the explanation. Nothing in a question is changed here."""
import json, os, re
from dsl import TP, add, at, mcq, fill, cur
from laws import LAW, GROUP
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../content/'); C, X = (json.load(open(H + f)) for f in ('law.json', 'extra/law.json'))
T = {t['id']: t for t in C['topics'] + X['newTopics']}
def cite(text, lesson, n=3):
    """The articles a text names, as keys of laws.py. In the Vietnam lessons a plain "Art. 9" means the Vietnamese law."""
    out, vn = [], lesson[0] == 'V' or lesson == 'LA2'; text = text.replace('**', '')
    def put(k):
        if k in LAW and k not in out: out.append(k)
    for m in re.finditer(r'(?:Arts?\.|Articles?)\s*((?:\d+(?:\(\w+\))*(?:\s*(?:,|and|to|–|or)\s*(?=\d))?)+)', text):
        near = text[max(0, m.start() - 26):m.end() + 22]; before = text[max(0, m.start() - 26):m.start()]; after = text[m.end():m.end() + 8]
        for a in re.findall(r'\d+(?:\(\w+\))*', m[1]):
            num = re.match(r'\d+', a)[0]; one = re.match(r'\d+(?:\(\d+\))?(?:\(\w\))?', a)[0]
            if 'Decree' in before or 'Decree' in after: put({'3': 'v2', '4': 'v2s', '5': 'v5d', '6': 'v9'}.get(num, '')); continue
            if re.search(r'Constitution|ECHR|UDHR|ICCPR|Charter|Civil Code|AI Act|Cybersecurity', near): put({'P2': 'fr', 'W3': 'st'}.get(lesson, '')); continue
            if 'PDPL' in near and 'GDPR' not in after or vn and 'GDPR' not in near: put('v' + ({'25': '28', '26': '28', '27': '28', '29': '28', '32': '28', '38': '33', '12': '2', '24': '9', '37': '23'}.get(num, num))); continue
            for k in (one, re.match(r'\d+(?:\(\d+\))?', a)[0], num): 
                if k in LAW: put(k); break
            else:
                if num == '5': put('5(1)(a)')
                elif num == '6': put('6(1)')
                elif num == '9': put('9(1)'); put('9(2)')
                elif num == '83': put('83(2)')
                elif num in ('38', '39'): put('37')
                elif num == '29': put('28')
    g = GROUP[lesson].split(); out = out[:n]
    if not out: return g[:n]
    if not set(out) & set(g): out = out[:n - 1] + [g[0]]  # always one article of the topic itself
    return out
txt = lambda o: o if isinstance(o, str) else ' '.join(txt(x) for x in (o.values() if isinstance(o, dict) else o)) if isinstance(o, (dict, list)) else ''
def label(src): return re.sub(r'\s*\(.*$', '', src).replace(' · ', ', ')
def quizzes():
    for q in C['mcq'] + X['mcq']:
        if not q.get('src'): continue
        k = {**X['mcqKeys'].get(q.get('id'), {}), **{x: q[x] for x in ('key', 'whyNot', 'hint') if q.get(x)}}; at(q['topic']); key = k.get('key') or [q.get('why') or '']; key = key if isinstance(key, list) else [key]
        wrong = [f'- **{o}** {w}' for o, w in zip(q['options'], k.get('whyNot') or []) if w]
        mcq(q['q'], q['options'], ['\n\n'.join(key)] + (['**Why not the others?**\n\n' + '\n'.join(wrong)] if wrong else []), hint=k.get('hint') or [], s=label(q['src']), law=cite(txt(key) + ' ' + q['q'], q['topic']))
def lead(e):
    q = re.sub(r'(^|\n)(\d+\. )', r'\1\2', e['q']); pre = e.get('pre') or {}
    for k in ('ol', 'ul'):
        if k in pre: q += '\n\n' + '\n'.join((f'({n + 1}) ' if k == 'ol' else '') + x for n, x in enumerate(pre[k])).replace('\n', '\n\n')
    return q
def why(e):
    w = e.get('walk') or {}; out = []
    if w.get('terms'): out.append('**Words you need**\n\n' + '\n'.join(f'- **{a}**: {b}' for a, b in w['terms']))
    for s in w.get('steps', []): out.append(f"**{s['t']}.** {s['b']}")
    if w.get('check'): out.append('**Check.** ' + w['check'])
    if w.get('trap'): out.append('**Typical mistake.** ' + w['trap'])
    return out
def reasons(a):
    """(3) reason -> {3: reason}; "(2), (4): reason" counts for both."""
    out = {}
    for line in a:
        parts = re.split(r'(?:(?<=^)|(?<=[\s*]))((?:\(\d+\)(?:,\s*|\s+and\s+)?)+)(?=[\s:])', line)
        for k, v in zip(parts[1::2], parts[2::2]):
            v = re.sub(r'\*\*\s*$|^\W*\*\*\s*|^[:\s]+', '', v).strip(' ;'); v = re.sub(r'\s*\*\*[^*]+:?\*\*:?\s*$', '', v)
            for n in re.findall(r'\d+', k): out.setdefault(int(n), v)
    return out
