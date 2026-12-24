> New videos are **micro-lectures**: about 2 minutes, one idea each. Follow `MICRO_GUIDE.md` (how to teach), `MICRO_SPEC.md` (format) and `micro/PLAN.md`. This file describes the older 4-5 minute reels.

# How to write a reel script (a short class, not a definition list)

A reel is a **4-5 minute mini-class** (3:45-5:00), like a good teacher at the start of a lecture: remind the
class where we are, put today's parts on the board, then teach the idea slowly with one example worked all
the way through. The viewer is a first-year student who is seeing this for the first time and wants to pass
the exam. The old 60 s reels failed because they ran through definitions: every line brought a new term and
nothing had time to sink in. **One idea at a time, said, shown, used, and said again.**

Method (from /tutor and /learn): teach directly (no guessing games, no "can you guess?"), show the route,
explain why something matters before naming it, do it with real numbers before the rule, keep one familiar
example going, show what changes and what stays the same, then let the learner try one fresh problem.

## The shape (9 parts, with rough timings)
1. **Hook (10-15 s).** One concrete picture or puzzle: why should I care? Something on screen at frame 0.
   Pip waves (`wave`).
2. **Last time (20-35 s).** "Last lesson we ..." Recap the previous lesson in 2-3 short lines, each with a
   small picture (a box, a formula, a code line) built on the board. Only what this lesson builds on. Header
   `{"small": "Last time", "big": "<previous topic>"}`. Facts come from the previous lesson's content.
3. **The parts we're using (25-45 s).** Like a teacher listing the pieces on the board before starting: name
   each component, unit or term this lesson works with, ONE plain-words sentence each, and put each on the
   board as it is named (a labelled box, a register, a table column). 3-5 parts. Leave them visible: the
   lesson will point back at them. Header `{"small": "Today we need", "big": "..."}`.
4. **The route (10-15 s).** Today's 3-4 steps as short actions, drawn as a small checklist/skill tree that
   ticks off as the reel goes ("1 Find the cycles  2 Use the clock  3 Compare").
5. **Teach, step by step (90-150 s).** For each step:
   a. *Why* we need it (one line, tied to the running example).
   b. *Do it* with the running example's real numbers, slowly, one operation per line, on screen.
   c. *Name it*: now give the exam term or rule, pointing at the numbers it came from. Read formulas back
      in words.
   d. *So far* (one line): what we have now, and how it connects to the parts from part 3.
   Pause between steps (`gap` 0.9-1.2). Pip points at the new thing (`point` with `look`) or nods when a
   result lands.
6. **Your turn (25-40 s).** One fresh problem: same method, new numbers. Show it, say "pause the video and
   try it", leave a 3-4 s gap with Pip thinking (`think`), then work it out step by step and show the
   answer. Take the problem from the lesson's exercises or examples where possible (its numbers and answer).
7. **The trap (15-25 s).** The mistake most students make here (from the lesson's mistakes list): show the
   wrong version, cross it out, show the right one. Pip `worried` on the wrong one.
8. **Summary (20-30 s).** "So today:" 3 bullets on screen, built one by one, each a rule they can use in
   the exam. Pip `cheer` on the last bullet.
9. **End card** (automatic): lesson name and what comes next.

## Rules for the words
- Talk like you're sitting beside them: "you", "we", contractions, short sentences (max ~18 words).
- **Repeat on purpose.** Say the key idea when you introduce it, use it in the example, say it again in
  the summary. Re-name the parts from part 3 every time you use them ("the ALU, the calculator in the middle").
- A new term is new. Explain it in plain words where it first appears, then name it.
  "The register that holds the next instruction's address: the program counter, or PC."
- With maths or bits: numbers first, then the rule. Read formulas back in words.
- One idea per sentence. Never more than three things in one spoken list; put lists on screen.
- Use the examiner's words for key terms (from the lesson's nutshell and explain), so the video matches
  the exam.
- Signpost: "First...", "Now...", "Here's the trick...", "Let's check...". It tells the learner where they are.
- Never invent facts: every claim comes from the lesson content (and the previous lesson for "last time").
  Use its numbers, examples, exercises and mistakes. Recompute every number.

## Rules for the picture
- Every line's key noun appears on screen while it is said (time `do` events to the word).
- Something moves every 2-4 seconds: a box pops in, a value changes, a highlight, an arrow pulse, Pip reacts.
  Long lines need two or three events spread across them.
- One running visual per section that grows. Clear the board only between the 9 parts (about 6-8 clears
  in total), never in the middle of a step. Keep the route checklist or the parts visible where it fits.
- Captions carry the words; on-screen text carries labels, numbers and rules. Never put a full sentence on
  screen that the narrator is also saying.
- Highlight the exact cell, bit, unit or code line being talked about (`hl`, `glow`).
- Use `zoom` (wb) or `cam` (board) to move close when working a detail and back out for the whole picture.
- Pip (the sidekick, bottom-right) reacts 10-20 times per reel, at moments that mean something:
  `wave` at the hook, `write` while working numbers, `point` + `look` at a new part or result, `nod` with a
  short `say` ("+4", "x2", "OK") when a step lands, `wow` at a surprising result, `think` during "your
  turn", `worried` at the trap, `cheer` (confetti) at the end of the summary. Don't cover the board with
  him; he stays bottom-right unless he needs to stand beside something (then `x`,`y` and back).

## Choosing the kit
- `board` (3-D): the processor itself: datapath, control, pipelining, a CPU fetching and executing.
- `wb` (2-D whiteboard): numbers, formulas, tables, MIPS code, definitions. Most lessons.
  A `board` reel can't show tables or long formulas: use cards for those.

## Checklist before handing in
- [ ] 3:45-5:00 (about 480-650 spoken words at speed 1.0), roughly 45-75 lines.
- [ ] All 9 parts present, in order, each with its header.
- [ ] "Last time" matches the previous lesson; "the parts" are each said in plain words and drawn.
- [ ] One running example through part 5; numbers recomputed and correct.
- [ ] "Your turn" has a 3-4 s pause and a full worked answer.
- [ ] A trap from the lesson's mistakes; a 3-bullet summary.
- [ ] `say` spelled for speech, `cap` in real notation with 1-3 *key* terms.
- [ ] Every contact-sheet page checked: nothing outside the stage, nothing overlapping, no empty stretches.
