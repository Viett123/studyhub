"""Short helpers for the lessons of chapters 7-9 (ch7.py, ch8.py, ch9.py). Built by build26.py."""
H = lambda s: {"h": s}
UL = lambda *a: {"ul": list(a)}
OL = lambda *a: {"ol": list(a)}
N = lambda s: {"note": s}
T = lambda head, *rows: {"table": {"head": head, "rows": [list(r) for r in rows]}}
def FLOW(title, steps, end): return {"flow": {"title": title, "steps": [{"q": q, "yes": y} for q, y in steps], "end": end}}
def PICK(x, o, v): return {"x": x, "s": {"t": "pick", "o": o, "v": v}}
def MANY(x, o, v): return {"x": x, "s": {"t": "many", "o": o, "v": v}}
def ORD(x, o, show): return {"x": x, "s": {"t": "ord", "o": o, "show": show}}
def EX(q, a, hint, steps, check, trap, src, terms=None, p=None, pn=None, key=None):
    e = {"q": q, "a": a if isinstance(a, list) else [a], "src": src, "hint": hint, "walk": {"steps": [{"t": t, "b": b} for t, b in steps], "check": check, "trap": trap}}
    if terms: e["walk"]["terms"] = [list(t) for t in terms]
    if p: e["p"] = p
    if pn: e["pn"] = pn
    if key: e["key"] = key
    return e
