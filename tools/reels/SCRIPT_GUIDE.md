# How to write a reel script (tutor + learn method)

A reel is a 40-70 s overview that makes the idea click before the learner reads the lesson. It teaches
directly: no quiz questions, no "can you guess?". The viewer is a first-year student seeing the idea
for the first time, studying for an exam.

## The shape (6 beats)
1. **Hook (1 line, < 5 s).** Why this matters, in one concrete picture or claim. "Your CPU can't store a
   minus sign. So how does it store minus five?" Show something on frame 0.
2. **The route (optional, 1 line).** The few steps ahead, as short actions ("flip, add one, check").
3. **Build it one step at a time (3-6 lines).** One new idea per line. Show it the moment it is named.
   Use one running example with real numbers the whole way (the same 5, the same `add $t0, $s1, $s2`).
   Show what changes and what stays the same.
4. **The trap (1 line).** The mistake most students make on exactly this, and how to avoid it.
5. **Payoff (1 line).** The rule in one sentence, or the result of the running example, now obvious.
6. **End card** (automatic): lesson name and what comes next.

## Rules for the words
- Talk like you're sitting beside them: "you", contractions, short sentences.
- A new term is new. Explain it in plain words where it first appears, then name it.
  "The register that holds the next instruction's address, the program counter, or PC."
- With maths or bits: do it with numbers first, then name the rule. Read formulas back in words.
- One idea per sentence. No lists of more than three things spoken aloud; put lists on screen.
- Prefer the examiner's words for the key terms (from the lesson's explain and nutshell), so the video
  matches the exam.
- Never invent facts: every claim must come from the lesson content you were given. Use its numbers,
  its examples and its mistakes list (for the trap).

## Rules for the picture
- Every line's key noun appears on screen while it is said (time `do` events to the word).
- One running visual that grows: bits that flip, a table that fills, a datapath that builds. Avoid
  clearing the board more than twice.
- Captions carry the words; on-screen text carries only labels, numbers and the rule. Never put a full
  sentence on screen that the narrator is also saying.
- Highlight the exact cell, bit or code line being talked about (`hl`).
- End the build with the whole thing visible at once, so the payoff has something to point at.

## Choosing the kit
- `board` (3-D): the processor itself: datapath, control, pipelining, a CPU fetching and executing.
- `wb` (2-D whiteboard): numbers and bits, Boolean algebra, gates and K-maps, MIPS code and registers,
  tables, definitions. Most lessons.

## Checklist before handing in
- [ ] 40-70 s (about 100-170 spoken words), 6-11 lines.
- [ ] Hook in line 1 with something on screen at time 0.
- [ ] Every new term explained before or as it is named.
- [ ] One running example; numbers check out (recompute them).
- [ ] A trap line taken from the lesson's mistakes.
- [ ] `say` spelled for speech, `cap` in real notation with 1-3 *key* terms.
- [ ] Nothing outside the stage area; nothing overlaps (estimate widths: 56 px text ≈ 30 px per letter,
      40 px code ≈ 24 px per character).
