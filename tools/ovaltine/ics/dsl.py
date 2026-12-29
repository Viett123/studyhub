"""Question helpers for the Intro CS deck. See build.py."""
import hashlib, html, random, re
Q, TP, CH = [], [], []
cur = {'t': 0, 's': '', 'c': None}
def chapter(name, exam=0): CH.append({'name': name, **({'exam': 1} if exam else {})}); cur['c'] = len(CH) - 1
def topic(name, lesson, video=None, src=''):
    TP.append({'n': name, 'c': cur['c'], 'l': lesson, **({'v': video} if video else {})}); cur['t'] = len(TP) - 1; cur['s'] = src
def at(name): cur['t'] = next(i for i, t in enumerate(TP) if t['l'] == name)
def md(s):
    """**bold**, `code`, blank line = new paragraph, "- " = list. Maths \\( \\) and <svg> stay as they are."""
    if s.lstrip().startswith('<'): return s
    keep = []; hide = lambda m: (keep.append(m[0]), f'\x00{len(keep)-1}\x00')[1]
    s = re.sub(r'\\\(.*?\\\)|<svg.*?</svg>|<table.*?</table>', hide, s, flags=re.S); s = html.escape(s, quote=False)
    s = re.sub(r'`( *)([^`]+)`', lambda m: '<code>' + '&nbsp;' * len(m[1]) + m[2] + '</code>', s); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); out = []
    for b in re.split(r'\n\s*\n', s.strip()):
        L = b.split('\n')
        if all(x.startswith('- ') for x in L): out.append('<ul>' + ''.join(f'<li>{x[2:]}</li>' for x in L) + '</ul>')
        else: out.append('<p>' + '<br>'.join(L) + '</p>')
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m[1])], ''.join(out))
def add(kind, q, a, why, p=None, hint='', s=None, b=0, t=60, v=None, w=None, fig='', cs='', was='', id=''):
    """cs = blocks of the cheat sheet (keys in sheet.py). was = the old wording, when only the wording of a question changes: it keeps the id and with it the learner's progress. id = the same when the parts change too."""
    why = why if isinstance(why, list) else [why]; l = TP[cur['t']]['l']; e = ([hint] if hint else []) + [x for x in why if x]
    r = {'id': f"I-{l}-{hashlib.sha1((kind + (was or q) + str(p)).encode()).hexdigest()[:6]}", 'c': cur['c'], 'q': md(q) + fig, 'a': md(a), 'e': [md(x) for x in e], 't': t, 'k': [cur['t']], 'g': [cur['t']], 's': cur['s'] if s is None else s}
    if id: r['id'] = id
    if hint: r['h'] = 1
    if p: r['p'] = p
    if b: r['b'] = 1
    if v: r['v'] = v
    if w: r['w'] = [md(x) for x in w]
    if cs: r['_cs'] = cs.split()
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
def num(q, parts, why, **k):
    """parts: a value, or [(label, value, unit)]"""
    ps = parts if isinstance(parts, list) else [('', parts, '')]; f = lambda v: str(int(v)) if float(v) == int(v) else repr(round(float(v), 6))
    P = [{**({'x': l} if l else {}), 's': {'t': 'x', 'v': f(v)}, **({'r': u} if u else {})} for l, v, u in ps]; add('num', q, ', '.join(f"{l + ' ' if l else ''}**{f(v)}{' ' + u if u else ''}**" for l, v, u in ps), why, P, **{'t': 90, **k})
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
def bits(q, v, why, cut=None, lab=None, names=None, **k):
    c = cut or [4] * (len(v) // 4); g, n = [], 0
    for x in c: g.append(v[n:n + x]); n += x
    assert n == len(v) and set(v) <= {'0', '1'}, q
    add('bits', q, '`' + ' '.join(g) + '`', why, [{'s': {'t': 'bits', 'v': v, **({'cut': cut} if cut else {}), **({'lab': [str(x) for x in lab]} if lab else {}), **({'names': names} if names else {})}}], **{'t': 80, **k})
W8 = [128, 64, 32, 16, 8, 4, 2, 1]
def table(q, ins, outs, why, rows=None, **k):
    """outs: [(name, function of the input bits)] or [(name, 'column')]"""
    rows = rows or [format(i, f'0{len(ins)}b') for i in range(2 ** len(ins))]; col = [f if isinstance(f, str) else ''.join(str(int(bool(f(*map(int, r))))) for r in rows) for _, f in outs]
    T = '<table><tr>' + ''.join(f'<th>{html.escape(x)}</th>' for x in ins + [n for n, _ in outs]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in (r.split(' ') if ' ' in r else r)) + ''.join(f'<td><b>{c[i]}</b></td>' for c in col) + '</tr>' for i, r in enumerate(rows)) + '</table>'
    add('tt', q, T, why, [{'s': {'t': 'tt', 'in': ins, 'rows': rows, 'out': [n for n, _ in outs], 'v': col}}], **{'t': 100, **k})
def lamps(q, c, given, a, why, **k): add('circ', q + '\n\nClick each lamp until it shows the right value.', a, why, [{'s': {'t': 'circ', 'c': c, 'set': given}}], **{'t': 70, **k})
def switch(q, c, want, a, why, **k): add('circ', q + '\n\nClick the switches on the left.', a, why, [{'s': {'t': 'circ', 'c': c, 'want': want}}], **{'t': 60, **k})
def wave(q, n, v, why, rows=(), lab=None, **k): add('wave', q + '\n\nClick a section to set the line high or low.', '`' + ' '.join(v) + '` (1 = high, 0 = low)', why, [{'s': {'t': 'wave', 'rows': [list(r) for r in rows], 'n': n, 'v': v, **({'lab': lab} if lab else {})}}], **{'t': 100, **k})
def grid(q, v, why, **k): add('mat', q, '; '.join(' '.join(map(str, r)) for r in v), why, [{'s': {'t': 'mat', 'v': [[str(x) for x in r] for r in v]}}], **{'t': 120, **k})
def short(q, points, model, **k): add('short', q, model, '', None, w=points, **{'t': 180, **k})
def g2(rows, hi=()): return '<table class="ov-px">' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table>'
NB = 'Your NotebookLM quiz'
