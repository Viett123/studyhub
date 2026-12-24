# Review brief (one reviewer, two hats)

62 micro-lecture scripts for first-year students who sit their Algebra final on 28 December. They were written by ten different writers.
You are the last person who reads every word before the voice is recorded. Rules for teaching: `tools/reels/MICRO_GUIDE.md`. Format: `tools/reels/MICRO_SPEC.md`.

**Read** the scripts as text, about 8 at a time, in course order (V, S, X, D, W, F, then L, R, T, E1):
`cd /home/claude/alg && python3 tools/reels/script.py algebra-V1a algebra-V1b ...` (SAY = voice, CAP = caption, BOARD = what appears, NOTES = shown under the video).
Compare with the lesson when something looks doubtful: `python3 tools/reels/lesson.py algebra V1`.

**Hat 1, the student** who saw this once in October and forgot it. Stop at every line: do I know every word and symbol used here? Do I see *why* this is true, or was I only told? Is a step missing? Is it clear what I'd write in the exam? Does the example come too fast? If yes: rewrite that line.
**Hat 2, the professor.** Is every statement true as said, with its conditions (invertible, coprime, square, non-empty)? Recompute every number, matrix, truth table, class count and closure with python/sympy, including the NOTES check question and its answer. Is the notation the lecturer's (the lesson's)? Do caption, board and voice say the same thing? Do parts 1/2/3 fit together and is each "Next:" line right?

**Fix it yourself**, directly in `tools/reels/micro/<id>.py` (small, precise edits; keep the timing fractions sensible), then run
`python3 tools/reels/micro/<id>.py && python3 tools/reels/micro.py tools/reels/specs/<id>.json --check` until it says clean, and look at a still when you changed something on the board (`--at L7`, saved in `/home/claude/reels/out/<id>/stills/`).
Keep each film between about 270 and 370 words. Prefer replacing words over adding them. Don't polish lines that already work: every changed line has to be voiced again, so change it only if a student or a professor would really stumble.
If a film misses its goal as a whole (a jump the student can't follow, the wrong example), rewrite that part properly.

Known traps: a lone small letter a in `say` must be `[a]`; no symbols in `say`; an element must exist before `set_`/`hl` (later fraction).
Someone else checks the pictures; you only report a visual problem if you see one. Don't touch the engine or the guides, no `--voice`, no `--final`, no git, no sub-agents.

**Reply with only:** a list `id: what was wrong -> what you changed` (one line each, only real changes), then "content errors found in the lessons themselves" (exact quote + correct value), then films you consider the weakest three and why.
