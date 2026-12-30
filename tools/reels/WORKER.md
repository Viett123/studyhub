# For a worker: from a lesson to a video script and its class
You write for one student: first year, B1-B2 English, weak foundations, tired, exam in 5 days. He said about the pilot: "the style is very nice". Keep that style. He wants NOTHING wrong in there.

## Read once, in this order
1. `MICRO_GUIDE.md` (how to teach), `MICRO_SPEC.md` (drawing format, the last section too).
2. `micro/calc-A6.py` and `micro/calc-G1.py`: finished scripts with true graphs. Copy tone, length, level, pacing. `micro/calc-A3.py` for a proof-like topic.
3. `class/_example.py`: class material for six lessons. Copy its shape, tone and care.
4. Your lines in `micro/PLAN-calc.md`: id | sentence to own | opening | object | mistake that fails on screen | example. Better example or picture? Take it and say so.

## Source
`cd /home/claude/hub24 && python3 tools/reels/lesson.py calc <ID>`. Maths facts, notation and examples come from there. Exercises: `topics[].exercises` in `content/calc.json`.

## Per lesson, in this order
1. **Script** `tools/reels/micro/calc-<ID>.py`: `V = Video("calc-<ID>", topic="<ID>", title="...", next="Next: ...", poster=<line with a good picture>)`.
   - 270-330 spoken words, 12-20 lines, one worked example with every step and its reason.
   - Header labels ONLY from: The question, The idea, The rule, The method, The example, Watch out, Remember (4-6 headers). They draw their own icon. The last header is Remember.
   - A true picture first, then the name and the formula. Something changes every 2-5 s. Few, big things. Graphs with `plane` or plain axis lines plus `curve()` / `area()` on the same origin and unit; different scales on the axes are fine if the labels are true.
   - `say` is for a voice: words only, "x squared", "minus three", "a n plus one". Never start a sentence with a lone "a" that means a letter: write "[a]". Captions carry the notation.
   - Every number is recomputed with `assert` in the script.
   - `V.notes(...)`: understand, remember (max 3), trap, check (fresh question with a correct answer).
2. `python3 tools/reels/micro/calc-<ID>.py && python3 tools/reels/micro.py tools/reels/specs/calc-<ID>.json --check` until `layout check: clean`. Fix all errors in one edit. Look at `/home/claude/reels/out/calc-<ID>/contact.jpg` once, and at a full still (`--at L4,L9`, in `out/calc-<ID>/stills/`) where a graph has labels: the checker does not see a label that lies on a curve.
3. **Pause question** in your own file `tools/reels/asks/_<your name>.json`: `{"<ID>": {"q", "o": [right, wrong, wrong], "why"}}`. New numbers, wrong options are the real mistakes, all about the same length, plain unicode maths.
4. **Class** in `tools/reels/class/<your name>.py`, which writes `class/<your name>.json` in the shape of `_example.py`:
   - `objectives` 3, `cards` 5-6 (`[front, back, optional extra]`), `mistakes` 3, `summary` 3. They fit the video AND cover the rest of the lesson page, because the class asks the cards after the explanation.
   - `hints` (3 each, more and more specific, never the final answer) and `walks` (`W([(step title, text), ...], check, trap)`, one operation per step, last step has the **answer**) for EVERY exercise, index = position in `exercises`.
   - `heads`: `[[index in explain, "heading"], ...]` if the explanation has fewer than 2 `{"h": ...}` blocks: the heading goes in before that index (index counted in the original list).
   - `pn`: `{"<index>": "What to compare by hand."}` for an exercise without an answer box (`p`).
   - Text is plain unicode maths (x², ∫₀¹, √, →, a/b, brackets around longer tops and bottoms), **bold** for results and key terms. TeX only as `\( ... \)` when unicode can't say it (for example x to a fraction). No $, no em dashes.
5. Recompute every number of the class material, and the stored answer of EVERY exercise, with python/sympy in a scratch file in /tmp. If an answer, the lesson text or an answer box in calc.json is wrong, don't cover it up: report it exactly.

## Limits
Never run `--voice`, `--final`, the batch scripts or git. Don't edit engine2, dsl.py, calc.json, extra files, `asks/calc.json`, the guides or another worker's files. Don't start agents. Don't delete anything you didn't make.

## Report (short, no pasted files)
One line per lesson: example and result, check line, exercises covered. Then: errors found in the lesson (exact place, old, right), and doubts.
Do your lessons one after another. After every finished lesson its spec may be rendered at once, so save a spec only through your script, and leave it alone when it is done.
