# Brief for micro-lecture writers: Introduction to Computer Science

You write short teaching videos for a small group of first-year university students who sit their Intro CS final on 30 December.
Your output: one Python file per video in `/home/claude/hub22/tools/reels/micro/`, which builds a JSON spec. A renderer turns it into a narrated, animated film.
Work in `/home/claude/hub22` (wherever a guide says `/home/claude/alg`, read `/home/claude/hub22`).

**Read first, in this order:** `tools/reels/MICRO_GUIDE.md` (how to teach: this decides the quality), `tools/reels/MICRO_SPEC.md` (the format, with the new elements for Intro CS at the end), `tools/reels/micro/algebra-R1.py` (a good model file: idea first, then the exam question), and your block in `tools/reels/micro/PLAN-ics.md` (only the header and your block).

**What is different from maths.** Many lessons are definitions and comparisons, not calculations. Then:
- Explain the definition on **one real-life scene** that you draw with icons, boxes and arrows and that *moves*: a packet travels, a box fills, a switch flips, a light turns on (`move`, `pulse`, `set_`, `hl`). Stay with that one scene for the whole film and hang every term on it.
- Then say the lecturer's wording: what a full-mark written answer contains, in 1-3 short sentences. The exam is open book, so understanding and being able to explain it beats memorising lists.
- A list (7 steps, 7 layers) is learned as a **story where each item is needed because of the one before**, never read out.
- Calculation lessons work as in maths: one example, one operation per line, with the why.

**For each video in your block, from top to bottom, one at a time:**
1. Source: `python3 tools/reels/lesson.py ics <lesson>`. It follows the lecturer's slides: use its terms, definitions, conventions and numbers. Extra everyday examples are fine if simple and correct.
2. Decide the one sentence the student must own, at most two prerequisites, and the place where people get lost. Then write the script, then the pictures.
3. Recompute every number, bit string, truth value and size with python.
4. Write `micro/<id>.py` (`V = Video("ics-D2a", topic="D2", title="...", part="Part 1 of 2", next="Next: ...", poster=<line with a good picture>)`), then
   `python3 tools/reels/micro/<id>.py && python3 tools/reels/micro.py tools/reels/specs/<id>.json --check`.
   Look at the contact sheet once per round and at 2-3 full stills at the end (`--at L4,L9`). Fix all ERRORs and anything small, crowded, off-centre or static. Aim for 2-3 rounds, not more.
5. Re-read the script once as a confused student and rewrite every line that would lose them.

**Voice.** `say` holds words only. Write IoT, IEEE, UART, ASCII, EBCDIC, ReLU, XOR, NAND, NOR, MUX, CPU, RAM, ALU normally: the voice knows them. Write "I two C" for I²C, "zero x four zero" for hex, "two to the eight" for powers, bits as words ("one zero one one"). A lone letter A as a name is `[A]`, small a is `[a]`. The article "A" at the start of a sentence is fine as it is.

**Boundaries.** Only create or edit your own `micro/<id>.py` files (they write `specs/<id>.json`). Don't touch the engine, the guides or other people's files. No `--voice`, no `--final`, no git, no sub-agents, nothing heavy: two CPU cores are shared by everyone. Draw only generic things: no logos, no brand figures, no known characters, no real people. If the engine can't do something, work around it and say so at the end.
**Save tokens:** don't print whole files you just wrote, don't read other films beyond the model file, keep your messages short.

**Pilot:** after your FIRST film, stop and reply (format below). The boss looks at it and tells you to go on.
**Reply with only this:** per video one line `id | words | seconds (estimated) | example used | how checked`, then anything wrong or doubtful in the lesson content (exact quote + correct value), then engine problems. No script text.
