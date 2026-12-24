# Brief for micro-lecture writers

You write short teaching videos for a small group of first-year university students who sit their Algebra final on 28 December.
Your output: one Python file per video in `/home/claude/alg/tools/reels/micro/`, which builds a JSON spec. A renderer turns it into a narrated, animated film.

**Read first, in this order:** `/home/claude/alg/tools/reels/MICRO_GUIDE.md` (how to teach: this decides the quality), `/home/claude/alg/tools/reels/MICRO_SPEC.md` (the format), `/home/claude/alg/tools/reels/micro/algebra-S2a.py` (the model file; also look at its contact sheet `/home/claude/reels/out/algebra-S2a/contact.jpg`), and your block in `/home/claude/alg/tools/reels/micro/PLAN.md`.

**For each video in your block, one at a time:**
1. Source: `cd /home/claude/alg && python3 tools/reels/lesson.py algebra <lesson>`. This lesson follows the lecturer's own notes and sheets: use its terms, notation, conventions and numbers. Read the neighbouring lesson with `--brief` if you need to know what came before.
2. Decide the one sentence the student must own, the two prerequisites at most, the place where people get lost. Then write the script, then the pictures.
3. Recompute every number, truth value and matrix with python (sympy is installed).
4. Write `micro/<id>.py`, run it and `micro.py ... --check`. Look at the contact sheet and at least 3 full stills (`--at`). Fix all ERRORs and anything that looks small, crowded, off-centre or static. Usually 2-4 rounds.
5. Re-read the script once as a confused student. Rewrite every line that would lose them.

**Boundaries.** Only create or edit your own `micro/<id>.py` files (they write `specs/<id>.json`). Do not touch the engine, the guides or other people's files. No `--voice`, no `--final`, no git. If the engine cannot do something or has a bug, work around it and tell the boss at the end. Two CPU cores are shared by ten writers: don't run anything heavy.
Don't start sub-agents.

**When your whole block is done, reply with only this:** per video one line `id | words | seconds (estimated) | example used | how checked`, then a list of anything wrong or doubtful in the lesson content (exact quote + correct value), then engine problems you met. No script text.
