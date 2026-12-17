"""Helper for writing walkthroughs compactly.
w(hints, steps, terms=None, check=None, trap=None); steps = [(title, body), ...]; body is a string, an item, or a list."""
def w(hints, steps, terms=None, check=None, trap=None):
    walk = {"steps": [{"t": t, "b": b} for t, b in steps]}
    if terms: walk["terms"] = [list(x) for x in terms]
    if check: walk["check"] = check
    if trap: walk["trap"] = trap
    return {"hint": hints, "walk": walk}
def code(text, cap=None):
    c = {"text": text}
    if cap: c["cap"] = cap
    return {"code": c}
def table(head, rows):
    return {"table": {"head": head, "rows": rows}}
