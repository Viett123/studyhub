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
