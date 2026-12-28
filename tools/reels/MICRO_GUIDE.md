# How to teach in a micro-lecture (about 2 minutes, one idea)

You are not summarising a textbook. You are **teaching a student who met this once, forgot most of it, and has an
exam in a few days**. The student is smart, has weak foundations, and is tired. They should finish thinking:
"Now I get what it means, why it works, and how to use it in the exam." Student understanding beats information density,
every time. Being academically impressive is not the job; making a hard thing feel simple is.

## Seven principles
1. **Assume rusty knowledge.** Re-explain any prerequisite in one plain sentence before you use it. Never "as you know", "obviously", "simply", "recall".
2. **Intuition first.** Say what the thing *means* in everyday words, with a picture, before its name or formula.
3. **One concept at a time.** Every line follows from the one before. No jumps. A second concept is a second video.
4. **Explain WHY.** Never just state a rule. Show what it stands for, why it is true (on the numbers), and when you'd reach for it.
5. **Concrete examples.** Small numbers, worked all the way, one operation per line, saying *why this step* and not only what.
6. **Exam-aware.** Teach how to *recognise* the question ("when you see ..., do ..."), what to write down, and the usual mistake.
7. **No needless complexity.** Plain spoken English. A technical word only if the exam uses it, explained the first time.

## The shape: five parts
| Part | Share | What happens |
|---|---|---|
| 1 Hook: why should I care? | about 12% | A puzzle, a small problem or an everyday situation that *needs* today's idea. Something on screen at once. |
| 2 Intuition: what is it? | 20% | The idea in plain words with a picture that stays true. Then its name. |
| 3 Explanation: how does it work? | 30% | The mechanism in small steps, each tied to the last, with the *why*. |
| 4 Example: show me | 28% | One exam-style example from the lesson, worked slowly. Real numbers from the lesson. |
| 5 Takeaway | 10% | The one thing to remember, one common trap (wrong version shown, crossed out, then right), last line. |
Bend the shape when the topic needs it (often 3 and 4 merge: learn the method on the example). Clarity wins.
Use a header (`head=`) for each part, 4-6 in total: small label + a short, meaningful title ("Why columns?" not "Part 3").

**Length:** 1:50-2:35 on the real voice. That is about 270-340 spoken words in 18-28 lines. If it doesn't fit, cut facts, never explanation.

## Before you write (do this in your head, it decides the quality)
- What does the student already need? Name at most two prerequisites and give each one sentence or one picture.
- What is the *one sentence* they must own at the end?
- Where do people get lost or make the mistake? Put your slowest, most visual moment there.
- Play the confused student: read your script and ask after every line "wait, why?" or "what's that word?". Fix every line that fails.

## Words
- Talk like you sit next to them: "you", "we", "let's", contractions, sentences of 4-16 words. One idea per sentence.
- Narrate the thinking: "Row two starts with a two, so take away two times row one."
- Each line is 1-2 short sentences. The caption says the same thing shorter, in real notation, with 1-2 *key* terms.
- Say the key idea three times: when it appears, when it is used, at the end.
- No filler intros ("In this video...", "Welcome..."), no hype, no "guess what". Ask a question only to set up what you explain next.
- Use the lesson's own terms, notation and conventions (it follows the lecturer). Extra examples are fine if simple and correct.
- **Every number is recomputed** (use python/sympy). Never invent facts, exam rules or theorems. If the lesson is wrong or missing something, say so in your report instead of papering over it.

## Pictures
- Every visual carries meaning. No decoration. If the idea is abstract, find the picture: a grid that shears, a path of arrows, a clock, boxes that never overlap, a truth table filling row by row.
- **Reveal step by step.** Never drop a finished diagram or table on the board: add the parts as they are named.
- The thing being said is the thing that moves or lights up (`hl`, `mark`, `set`). Something changes every 2-5 seconds.
- Big and few: 1-3 things on the board, filling the stage. Matrix/tex size 84-110, steps 60-84, text 56-72, table text 44-56. Centre the picture around y 540.
- Keep the example on the board while you work on it; clear only between parts.
- Never put a full sentence on the board that the caption already shows.
- Pip reacts 6-10 times, when it means something: `wave` at the hook, `think` at a real question, `point` with `look` at a new thing, `nod` when a step lands, `worried` at the trap, `cheer` at the end.

## Not boring (from v2.0)
- **Rotate the opening.** Never the same kind twice in a row within a course: *puzzle* (what does this print?), *something breaks* (the wrong way runs and visibly fails), *bet* (two answers, which one?), *small story* (one person, one problem, two sentences), *everyday object* (switches, parcels, a queue).
- **Let the wrong idea lose on screen.** Run the tempting wrong method for one or two lines until it gives an impossible result, then fix it. Say that it is wrong as soon as it breaks.
- **One thing travels.** The object from the opening is still there in the example and comes back in the last line.
- **Pip has a part.** He makes the usual mistake or carries the thing, at most 3 short jokes, always about the topic. No joke in the line that explains the key idea.
- Something meaningful moves every 2-5 s. Movement that explains nothing is cut: it costs attention.
- No facts squeezed in to be complete. The lesson page has them.

## The pause question
The player stops before the last part and asks. Write it in `tools/reels/asks/<course>.json`:
`"L1a": {"q": "...", "o": ["right", "wrong", "wrong"], "why": "one or two sentences"}`
- Answerable from what the video has **already taught**, in 10-20 seconds, with new numbers or a new case. Never the video's own example.
- The wrong options are the real mistakes (use the trap), as long as the right one. `why` says what the wrong pick got wrong.
- Chapters come by themselves from the `head=` lines (`micro.py --final` writes `chapters.json`), so give every part a short, clear title.

## Endings
- The last spoken line is a rule they can use tomorrow, not a goodbye.
- `V.notes(...)` is shown under the video: *understand* (what it means, 1-2 sentences), *remember* (max 3 things to know for the exam), *trap*, and a *check* question with its answer: a fresh exam-style question that is **not** the video's example, solvable in 1-2 minutes. Notes use plain text with unicode maths (A⁻¹, ≡, ∈, φ) and **bold**, no TeX.

## Hand-in checklist
- [ ] Would someone who forgot this topic follow every line? Is every term explained at first use?
- [ ] Is there a *why* for each rule or formula, shown on the board and not only claimed?
- [ ] No skipped step in the example; every number recomputed in python.
- [ ] Recognise + method + trap are all there.
- [ ] `--check` says "layout check: clean" and you looked at the contact sheet and 3+ full stills: nothing small, cramped, cut or off-centre.
- [ ] The opening is a different kind from the previous video's. The pause question is written and was not answered word for word in the last line before it.
- [ ] `say` is spelled for the voice (no symbols), captions use notation.
