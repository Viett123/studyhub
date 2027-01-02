# Ovaltine

Maths practice from the VGU Algebra and Calculus Anki decks.

- `read_deck.py` turns an `.apkg` file into cards and pictures.
- `build.mjs` writes `content/ovaltine/<course>.json`. `spec.mjs` works out how each answer can be checked, and `fixes.mjs` holds the corrections made by hand. A card that can't be checked safely becomes self-graded.
- The site code is in `web/src/ovaltine`: `maths.ts` reads and compares maths, `check.ts` checks one blank.

To update a deck (Node 22.18 or newer):

    python3 -I read_deck.py vgu-algebra.apkg /tmp/algebra && node build.mjs algebra /tmp/algebra
    python3 -I read_deck.py vgu-calculus.apkg /tmp/calc && node build.mjs calc /tmp/calc

Progress is stored per question id, so rebuilding keeps it.

Then run `node topics.mjs` (always after a build). It gives every question its topics, which Arena and the topic map need. `--list` prints them.
Arena's rules are at the top of `web/src/ovaltine/arena.ts` (`RULES`).

## Calculus: textbook questions for the final
`tools/ovaltine/calc/` holds the Stewart questions from the lecturer's range (`bank1.py`, `bank2.py`) and Mock tests 1-4. Order: `build.mjs`, `topics.mjs`, `more.mjs`, `basics.mjs`, then `python3 tools/ovaltine/calc/build.py` last. It also writes the textbook example and two exercises into 11 lessons of `content/calc.json`, and can be run again safely. `sh tools/ovaltine/calc/check.sh` recomputes every answer and tests every answer box.

`stewart8.py` turns the deck's numbers (from the 9th edition) into section, number and page of the course book, the 8th edition; `build.py` writes them as the source of every question. `hints.py` has one "how to start" hint per topic.

`prep.py` adds the 185 multiple-choice questions "Final Exam Prep" (`prep.json`, from the deck of 1 Jan 2027) to the exam topics. Run it after `build.py`. `prep_check.py` recalculates 138 answers from the question; the other 47 (formulas, statements, pictures) were checked by hand.

## Climb and "I'm stuck"
- **Climb** (`web/src/ovaltine/climb.ts` decides, `Climb.tsx` draws): `#/ovaltine/<course>/climb/<topic>`. Example, easy (the basics), medium, exam level. The order within a topic comes from time, steps, answers and length of the solution, so a new deck gets levels by itself. Progress is in `climb` of the saved state. Mock test questions never come up.
- **I'm stuck** (`Question.tsx`): the topic's hint (`tp[i].h`) or the question's own hints, the first step, a similar question of the same topic, then step by step. Offered after 5 minutes. Any use counts as "with help".

## Law

`sh tools/ovaltine/law/check.sh` builds `content/ovaltine/law.json` and checks every answer, citation and repeated question.

- `laws.py`: the short law texts beside the questions (citation, name, text) and the group of articles of each topic. Shortened. 12 key GDPR articles were compared with gdpr-info.eu, the Vietnamese ones with the English text of Law 91/2025, the rest with the lessons and slides.
- `s1.py`, `s2.py`: the lecturer's class sheets, word for word. They have no answer key, so answers and reasons are ours.
- `teacher.py`: the lecturer's quizzes from the site's Law course, unchanged. It also finds the article for each question.
- `q1.py`, `q2.py`, `q3.py`: topics with their "how to start" hint, and the new questions. One line per question, helpers in `dsl.py`.
- A question shows its law text open if you type or write the answer. Everywhere else opening it counts as a hint.
- Never open the Law Assignment folder. The assignment questions come from the lessons that were already on the site.
