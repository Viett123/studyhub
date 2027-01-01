"""Question helpers for the Law deck. See build.py. law = keys of laws.py: the articles shown beside the question."""
import hashlib, html, random, re
from laws import GROUP, LAW
NEW = 'New question'
Q, TP, CH = [], [], []
cur = {'t': 0, 's': '', 'c': None}
def chapter(name, exam=0): CH.append({'name': name, **({'exam': 1} if exam else {})}); cur['c'] = len(CH) - 1
def topic(name, lesson, how, video=None):
    """how = the "how to start" hint of "I'm stuck": how to begin, never the answer."""
    TP.append({'n': name, 'c': cur['c'], 'l': lesson, 'v': video or lesson, 'h': how, 'law': GROUP[lesson].split()}); cur['t'] = len(TP) - 1; cur['s'] = NEW
def at(name): cur['t'] = next(i for i, t in enumerate(TP) if t['l'] == name); cur['c'] = TP[cur['t']]['c']
def md(s):
    """**bold**, `code`, blank line = new paragraph, "- " = list. Maths \\( \\) and <svg> stay as they are."""
    if s.lstrip().startswith('<'): return s
    keep = []; hide = lambda m: (keep.append(m[0]), f'\x00{len(keep)-1}\x00')[1]
    s = re.sub(r'\\\(.*?\\\)|<svg.*?</svg>|<table.*?</table>', hide, s, flags=re.S); s = html.escape(s, quote=False)
    s = re.sub(r'`( *)([^`]+)`', lambda m: '<code>' + '&nbsp;' * len(m[1]) + m[2] + '</code>', s); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); s = re.sub(r'(?<![\w*])\*([^*\n]+?)\*(?![\w*])', r'<i>\1</i>', s); out = []
    for b in re.split(r'\n\s*\n', s.strip()):
        L = b.split('\n')
        if all(x.startswith('- ') for x in L): out.append('<ul>' + ''.join(f'<li>{x[2:]}</li>' for x in L) + '</ul>')
        else: out.append('<p>' + '<br>'.join(L) + '</p>')
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m[1])], ''.join(out))
def add(kind, q, a, why, p=None, hint='', s=None, b=0, t=60, w=None, law=None, id=''):
    why = [x for x in (why if isinstance(why, list) else [why]) if x]; hint = [x for x in (hint if isinstance(hint, list) else [hint]) if x]; l = TP[cur['t']]['l']
    r = {'id': id or f"L-{l}-{hashlib.sha1((kind + q + str(p)).encode()).hexdigest()[:6]}", 'c': cur['c'], 'q': md(q), 'a': md(a), 'e': [md(x) for x in hint + why], 't': t, 'k': [cur['t']], 'g': [cur['t']], 's': cur['s'] if s is None else s}
    if hint: r['h'] = len(hint)
    if p: r['p'] = p
    if b: r['b'] = 1
    if w: r['w'] = [md(x) for x in w]
    law = (law.split() if isinstance(law, str) else law) or TP[cur['t']]['law'][:3]; assert all(x in LAW for x in law), (law, q); r['law'] = law
    assert r['id'] not in {x['id'] for x in Q}, q; Q.append(r)
def rng(q): return random.Random(int(hashlib.sha1(q.encode()).hexdigest()[:8], 16))
def mcq(q, o, why, **k):
    """o[0] is the right one; the order is mixed here."""
    i = list(range(len(o))); rng(q).shuffle(i); assert len(set(o)) == len(o), q
    add('mcq', q, f'**{o[0]}**', why, [{'s': {'t': 'pick', 'o': [o[x] for x in i], 'v': i.index(0), 'col': 1}}], **{'t': 45, **k})
def tf(q, right, why, **k): add('tf', q, f"**{'True' if right else 'False'}.**", why, [{'s': {'t': 'pick', 'o': ['True', 'False'], 'v': 0 if right else 1}}], **{'t': 25, 'b': 1, **k})
def multi(q, yes, no, why, **k):
    o = yes + no; i = list(range(len(o))); rng(q).shuffle(i); add('multi', q + '\n\nChoose **all** that are right.', '\n'.join('- ' + x for x in yes), why, [{'s': {'t': 'many', 'o': [o[x] for x in i], 'v': sorted(i.index(x) for x in range(len(yes)))}}], **{'t': 70, **k})
def fill(q, ok, why, **k):
    ok = ok if isinstance(ok[0], (list, tuple)) else [ok]; P = [{**({'x': f'({n + 1})'} if len(ok) > 1 else {}), 's': {'t': 'word', 'v': list(x)}} for n, x in enumerate(ok)]
    add('fill', q, '**' + '**, **'.join(x[0] for x in ok) + '**', why, P, **{'t': 40, **k})
def match(q, pairs, why='', **k):
    i = list(range(len(pairs))); r = rng(q)
    while any(x == n for n, x in enumerate(i)) and len(pairs) > 2 or i == sorted(i): r.shuffle(i)
    add('match', q, '\n'.join(f'- **{a}**: {b}' for a, b in pairs), why, [{'s': {'t': 'match', 'l': [a for a, _ in pairs], 'r': [pairs[x][1] for x in i], 'v': [i.index(n) for n in range(len(pairs))]}}], **{'t': 80, **k})
def order(q, items, why='', lab=None, **k):
    """lab = names of the places (Level 6, Level 5 ...) instead of 1, 2, 3."""
    i = list(range(len(items))); r = rng(k.get('was') or q)
    while i == sorted(i): r.shuffle(i)
    add('ord', q, '\n'.join(f'- **{lab[n]}**: {x}' if lab else f'{n + 1}. {x}' for n, x in enumerate(items)), why, [{'s': {'t': 'ord', 'o': [items[x] for x in i], 'v': [i.index(n) for n in range(len(items))]}}], **{'t': 80, **k})
    if lab: Q[-1]['p'][0]['s']['lab'] = lab
def short(q, points, model, **k): add('short', q, model, '', None, w=points, **{'t': 180, **k})
def spot(lead, lines, bad, why, **k):
    """Find the one wrong sentence. The order stays as written."""
    add('mcq', lead + '\n\nOne sentence is **wrong**. Which one?', f'**{lines[bad]}**', why, [{'s': {'t': 'pick', 'o': lines, 'v': bad, 'col': 1}}], **{'t': 55, **k})
def art(n): return [str(n), f'art {n}', f'article {n}', f'art {n} gdpr', f'article {n} gdpr', f'{n} gdpr', f'art. {n}']
def whoami(clues, n, law, why, **k): fill('**Which article am I?** Read the group of articles, then type the number.\n\n' + '\n'.join('- ' + c for c in clues), art(n), why, law=law, **{'t': 50, 'b': 0, **k})
def sort2(q, x, y, yes, no, why, **k):
    """Two boxes: which items belong to x? yes = items of x, no = items of y."""
    a, b_ = yes, no
    o = a + b_; i = list(range(len(o))); rng(q).shuffle(i); add('multi', f'{q}\n\nTap everything that belongs to **{x}**. The rest is {y}.', f'**{x}:** ' + '; '.join(a) + f'\n\n**{y[0].upper() + y[1:]}:** ' + '; '.join(b_), why, [{'s': {'t': 'many', 'o': [o[z] for z in i], 'v': sorted(i.index(z) for z in range(len(a)))}}], **{'t': 70, **k})
