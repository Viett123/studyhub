# Reel spec format (16:9)

A reel is one JSON file in `tools/reels/specs/<course>-<topic>.json`. The engine turns it into a narrated
video. Read SCRIPT_GUIDE.md first: it decides what the lines say. This file decides how to write them down.

```json
{
  "id": "ca-N5", "course": "ca", "topic": "N5",
  "kit": "wb",                       // "wb" whiteboard (2-D) or "board" (3-D circuit board)
  "title": "2s complement",
  "voice": "am_michael", "speed": 1.0,
  "end": { "small": "Lesson N5", "big": "2s complement", "next": "Next: adding and overflow" },
  "layout": { ... },                  // board kit only (see below)
  "lines": [ { "say": "...", "cap": "...", "head": {...}, "gap": 0.4, "do": [[0.2, "add", {...}], ...] } ]
}
```

## Lines
- `say`: exactly what the narrator speaks. Bit patterns are read digit by digit ("one one one one, zero one zero zero"), never as "eleven". Spell letters you want read as letters with spaces
  ("P C", "A L U", "R D", "M I P S"), numbers as words when it matters ("thirty-two"), and avoid symbols.
- `cap`: the caption shown (defaults to `say`). Use real notation here ("PC", "ALU", "$t0", "32").
  Wrap key terms in asterisks: `*PC*`, `*two's complement*` (cyan). One to three per line.
- `head`: `{ "small": "Step 1", "big": "Flip the bits", "color": 0 }` shows a title top-left until the next
  line with a head. `"head": {}` hides it. Colors: 0 blue, 1 violet, 2 orange, 3 green, 4 rose, or a hex.
- `gap`: seconds of silence after the line (default 0.6; 0.9-1.2 between steps and parts; 3-4 for the "your turn" pause).
- `do`: events `[fraction, verb, args]`. The fraction is where in the spoken line it happens:
  0 = first word, 1 = last word, can be < 0 or > 1. Time things to the words that name them.

Total length: 3:45-5:00. Budget about 2.3 spoken words per second at speed 1.0, plus gaps. Each line 1-2 short sentences.

## Screen
Logical frame 1920x1080. Header sits top-left (y < 250), captions at the bottom (y > 960).
Put content in the stage area: x 100-1820, y 280-900, and fill it: the frame is a laptop screen, so
think big. Main bits row cell 110-130, main text size 64-80, code size 44-52, tables size 40 rowh 76.
For long reels keep two zones: a slim **reference strip** (parts and route, y 280-400, labels 30-36) that
stays up, and the **work area** below it (y 440-900) where today's step is worked BIG: formulas and results
size 64-80, boxes at least 240x110 with 44+ text, tables size 40. A pilot came back with 24 px boxes and the
bottom half of the frame empty: check the contact sheet for that. Centre the main visual around y 600-660 in long reels (y 520-600 otherwise); put secondary things (sums, cards) below or beside it. Leave the left 600 px clear of tall content
while a header shows, and the bottom-right corner for Pip. Something new must happen every 2-4 seconds.

## Pip, the sidekick (both kits)
A small original chip-robot stands bottom-right (x 1650-1860, y 760-1010): keep the stage clear there.
He talks (mouth moves) while the narrator speaks. Make him react with
`[f, "bot", {"mood": "point", "look": [x, y], "say": "+4", "dur": 3, "x": 1500, "y": 1010, "s": 1.15}]` (all optional).
Moods: `wave`, `point`, `think` (? bubble), `worried` (! bubble, sweat), `cheer` (jump + confetti), `nod`,
`write` (holds a marker), `wow`, `idle`, `talk`. `look` turns his eyes to a board point; `say` is a short bubble
(1-4 characters: "+4", "x2", "OK", "?!"); a mood lasts `dur` seconds (default 2.2-3.2). Move him with `x`,`y`
and move him back to 1750, 1010 afterwards. `"bot": false` at the top level hides him.

## Cards (both kits)
- `["card", {"type": "note", "lines": ["$1 − $2 = *0*"], "pill": "isZero = 1", "side": "right", "y": 300}]`
  A panel of 1-3 short lines, optional green result pill. `side` left/right or `x`,`y`. Stays until the
  end of its line (`"span": 1` = one more line, `"dur": 2.5` = seconds).
- `["card", {"type": "bar", "segments": [["Fetch", 0], ["Decode", 1]], "label": "one clock cycle", "y": 860}]`
  Coloured segments filling left to right.
Only basic Latin plus − × ÷ ≤ ≥ ≠ – · are safe in the fonts. No arrows (→): write "to" or draw an arrow.

## Whiteboard kit (`"kit": "wb"`)
Add elements, then change them. Each element has an `id`.
- `add` text: `{"id","type":"text","text":"flip every bit, then *add 1*","x","y","size":56,"align":"center","font":"display|ui","color"}`
- `add` code: `{"type":"code","lines":["add $t0, $s1, $s2   # t0 = g + h"],"x","y","size":40}`; types itself on.
  Comments after # or // are dimmed.
- `add` bits: `{"type":"bits","bits":"0101","x","y","cell":96,"align":"center","label":"+5","under":[8,4,2,1],"group":4,"color":0}`
- `add` table: `{"type":"table","rows":[["A","B","Y"],["0","0","1"]],"x","y","colw":[120,120,120],"rowh":64,"size":34}` (row 0 = header; rows appear one by one)
- `add` box: `{"type":"box","x","y","w":220,"h":110,"label":"$t0","value":"5","color":1}` (registers, memory cells)
- `add` arrow: `{"type":"arrow","from":[x,y],"to":[x,y],"via":[[x,y]],"label":"out"}`; line: `{"type":"line","pts":[[x,y],...]}`
- `add` gate: `{"type":"gate","kind":"and|or|not|nand|nor|xor|xnor","x","y","label":"NAND"}` (input side at x, output at x+110)
- `set`: `{"id":"b","bits":"1010"}` (changed bits flip), `{"id":"t","text":"..."}`, `{"id":"r","value":"7"}`, `{"id":"tb","cell":[r,c],"val":"1"}`
- `hl`: highlight `{"id","dur":1.6}`, bits `{"id","cells":[0,3]}`, table `{"id","row":2}` or `{"id","row":2,"col":1}`, code `{"id","line":1}`
- `move`: `{"id","x","y","s"}` (springs there); `rm`: `{"id"}` or `{"id":["a","b"]}`; `clear`: `{"keep":["id"]}`
- `pulse`: a dot runs along an arrow or line `{"id","dur":0.8}`
- `zoom`: 2-D camera `{"x","y","s":1.4}` (centre on x,y); `{"s":1}` returns to the full board.

## Board kit (`"kit": "board"`)
World units, data flows left to right (+x), screen up = -z. Board centred at 0,0.
```json
"layout": {
  "size": [30, 14],
  "bands": [{"name": "1  Fetch", "x0": -15, "x1": -7, "color": 0}],
  "units": {"pc": [x, z, w, d, h, "PC", colorIndex, "box|alu|lamp"]},
  "muxes": {"m2": [x, z, "ALUSrc", "wireFor0", "wireFor1", rot]},
  "wires": {"a": [[x, z], [x, z], ...]}
}
```
Muxes: input 0 on the upper input, input 1 on the lower (rot 0 = inputs on the left). Units with no `rise`
event and muxes with no `drop` are there from the start; wires with no `draw` are there from the start.
Verbs: `cam {"at":[x,z],"d":14,"pitch":52,"top":false,"dur":1.0}` (d 10-14 close, 24-32 whole board),
`rise {"id"}`, `drop {"id"}`, `draw {"id": "a" | ["a","b"], "dur":0.5}`, `pulse {"route":["a",[x,z],"b"],"dur":0.6,"grey":false}`,
`glow {"id", "dur"}`, `dim {"id", "dur"}`, `sel {"id":"m2","v":1}`, `band {"i": 0 | "all" | null}`, `on {"id":"lamp"}`,
`comet {"from":-14,"to":14,"z":4,"dur":2.5,"follow":true}` (a hook shot racing along the board).
The first line should start with a `cam` event (`dur` 0.01) so frame 0 is a real shot.

## Commands
- `python3 tools/reels/make.py tools/reels/specs/<id>.json --preview` makes the narration and music, and a
  contact sheet (`/home/claude/reels/out/<id>/contact_hd_p1.png`). Check it before rendering.
- `--at 3.2,10` stills at those seconds.
- `--final` renders (about 8-20 min), mixes, encodes 720p and installs the reel into the lesson.
Examples: `specs/_smoke.json` (whiteboard), `specs/_smoke3d.json` (board).
