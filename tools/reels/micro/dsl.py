"""Write a micro-lecture in Python; it saves the JSON spec next to the other specs.

  from dsl import *
  V = Video("algebra-S2a", topic="S2", title="Gaussian elimination", part="Part 1 of 2", next="Next: free variables")
  V.line("What the voice says.", r"Caption with *key* and $x^2$", (0, add("m", "matrix", rows=[[1, 4, 3]], x=200, y=300)),
         (.5, hl("m", row=0)), head=("The question", "Big title"), gap=.8)
  V.notes(understand="...", remember=["...", "..."], trap="...", check=("question", "answer"))
  V.save()
Use raw strings r"..." wherever there is TeX. Event = (fraction of the spoken line, action).
"""
import json, sys
from pathlib import Path
SPECS = Path(__file__).resolve().parents[1] / 'specs'
def add(id, type, **k): return ['add', {'id': id, 'type': type, **k}]
def set_(id, **k): return ['set', {'id': id, **k}]
def hl(id, **k): return ['hl', {'id': id, **k}]
def move(id, **k): return ['move', {'id': id, **k}]
def rm(*ids): return ['rm', {'id': list(ids)}]
def clear(*keep): return ['clear', {'keep': list(keep)}]
def cross(id): return ['cross', {'id': id}]
def zoom(x=None, y=None, s=1): return ['zoom', {k: v for k, v in dict(x=x, y=y, s=s).items() if v is not None}]
def pulse(id, **k): return ['pulse', {'id': id, **k}]
def card(*lines, **k): return ['card', {'type': 'note', 'lines': list(lines), **k}]
def pip(mood=None, say=None, look=None, **k): return ['bot', {**({'mood': mood} if mood else {}), **({'say': say} if say else {}), **({'look': look} if look else {}), **k}]
def net(id, layers, x=300, y=240, dx=360, h=560, names=None, **k):
    """A layered neural network as a graph. Nodes are "0.0", "0.1" (layer.row), edges "0.0>1.2". net("n", [2, 3, 1]). names={"0.0": r"$x_1$"}."""
    N = {f'{i}.{j}': [x + i * dx, y + h * (j + .5) / n] for i, n in enumerate(layers) for j in range(n)}
    E = [f'{i}.{a}>{i + 1}.{b}' for i in range(len(layers) - 1) for a in range(layers[i]) for b in range(layers[i + 1])]
    return add(id, 'graph', nodes=N, edges=E, names={**{n: '' for n in N}, **(names or {})}, **{'stagger': .03, **k})
def curve(f, a, b, x, y, u, v=None, n=48):
    """Pixel points of y = f(x) on [a, b] for a plane whose origin is at x, y with unit u (v = other unit upwards). add("c", "line", pts=curve(...), color=0, width=7)"""
    v = v or u; return [[round(x + u * t, 1), round(y - v * f(t), 1)] for t in (a + (b - a) * i / n for i in range(n + 1))]
def area(f, g, a, b, x, y, u, v=None, n=32):
    """Corners of the region between f and g on [a, b], for a poly in pixels: add("r", "poly", pts=area(...), color=1)"""
    return curve(f, a, b, x, y, u, v, n) + curve(g, a, b, x, y, u, v, n)[::-1]
class Video:
    def __init__(s, id, topic, title, part=None, next=None, course=None, **k):
        course = course or id.split('-')[0]; label = {'algebra': 'Algebra', 'ics': 'Intro CS', 'calc': 'Calculus', 'prog': 'Programming', 'law': 'Law', 'ca': 'Comp. Arch.'}.get(course, course)
        s.d = {'id': id, 'course': course, 'topic': topic, 'kit': 'math', 'voice': 'am_adam', 'title': title, 'part': part,
               'end': {'small': f'{label} {topic}' + (f' · {part}' if part else ''), 'big': title, 'next': next or ''}, 'lines': [], **k}
    def line(s, say, cap=None, *events, head=None, gap=None):
        l = {'say': say}
        if cap: l['cap'] = cap
        if head is not None: l['head'] = {} if head is False else {'small': head[0], 'big': head[1], **({'color': head[2]} if len(head) > 2 else {})}
        if gap is not None: l['gap'] = gap
        for e in events:
            if not (isinstance(e, tuple) and len(e) == 2 and isinstance(e[1], list)): raise SystemExit(f'line {len(s.d["lines"])}: an event must be (fraction, action), got {e!r}')
        l['do'] = [[f, *a] for f, a in events]; s.d['lines'].append(l); return s
    def notes(s, understand, remember, trap, check): s.d['notes'] = {'understand': understand, 'remember': remember, 'trap': trap, 'check': {'q': check[0], 'a': check[1]}}
    def save(s):
        if 'notes' not in s.d: raise SystemExit('V.notes(...) is missing')
        f = SPECS / f"{s.d['id']}.json"; f.write_text(json.dumps(s.d, ensure_ascii=False, indent=1), encoding='utf-8'); print('saved', f)
