# Answer boxes of the lesson exercises
`<course>.txt` has one line per exercise (`topic.index ;; label :: kind value ;; …`). After editing an exercise or a line, run

    node tools/answers/build.mjs      (Node 22.18 or newer)

It writes the boxes into `content/<course>.json` (fields `p` and `pn`) and tests each one: it must accept its own answer and refuse a wrong one.
The code is in `web/src/answer/`. It is separate from Ovaltine on purpose: changing one never changes the other.
