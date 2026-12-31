# Rules for everything a learner answers

These problems came back again and again. Each one is now solved in ONE place. Use that place; never build a second one.

| Problem we had | Rule | Where |
|---|---|---|
| `=>`, `<=`, `x^2`, `inf` refused because the answer has ⇒ ≤ x² ∞ | Compare typed words only with `typedOk()` (or `sameTerm()`). Never `===` | `web/src/lib/typed.ts` |
| Opposite accepted: "uncountable" for "countable" | Same place. Add the case to `tools/test_typed.ts` | `web/src/lib/typed.ts` |
| A long formula had to be typed word for word | Use `<WordBox>`: it offers the pieces to tap | `web/src/components/WordBox.tsx` |
| The checker still doesn't see that it's the same | Every typed question has the button "I typed the same thing" | `Ask.tsx`, `Checkpoint.tsx` |
| Right formula in another order or form refused | Maths goes in a maths box (`t: 'x'`, `set`, `ivl`, `tup` …), never in a text field | `web/src/answer/kinds.ts` |
| 39, 0.39 and 39%; a unit typed along | The unit stands beside the box (`r`), never in the answer | `web/src/answer/unit.ts` |
| Pen (XP-Pen, Wacom): the tap doesn't open the field, keys go nowhere, Windows handwriting opens | Solved for the whole site. Use normal `<input>`, `<textarea>`, `<button>`. No `touch-action: manipulation` on fields, no own pointer code | `web/src/lib/pen.ts`, `coach.css` |
| Pen: a shaky tap doesn't press the button | Same place. Things to tap are a real `<button>` at least 40 px high, never a `<div onClick>` | `web/src/lib/pen.ts` |
| The font shows `=>` as ⇒, so a wrong and a right answer look the same | Fields show exactly what was typed (ligatures off) | `coach.css` |
| A box asks for only part of the question, or a question has no box | One box per thing the question asks for | lesson JSON, `p` |
| Answer cut off, or the box refuses its own answer | `sh tools/test_answers.sh` must say 0 problems | |

## After every change to lessons or answer code
1. `sh tools/test_answers.sh` checks every typed answer and every box of all courses. It must end with "0 problems".
2. If a field, button or pen code changed: `node tools/test_pen.mjs <address>` (needs Playwright).
3. Answer one typed question in a class yourself, with the keyboard only: type, Enter, Enter.

## When he reports a refused answer
Add his exact words to `tools/test_typed.ts` first, see it fail, then fix `typed.ts`. Then the same mistake can't come back.
