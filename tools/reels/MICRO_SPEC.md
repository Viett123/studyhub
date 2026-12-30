# Writing a micro-lecture file

One Python file `tools/reels/micro/<id>.py` that uses `dsl.py` and saves `specs/<id>.json`. **Copy the pattern of
`micro/algebra-S2a.py`.** Use raw strings `r"..."` for TeX. Run from `/home/claude/alg`:

    python3 tools/reels/micro/<id>.py && python3 tools/reels/micro.py tools/reels/specs/<id>.json --check     # 2 s: layout check + contact sheet
    python3 tools/reels/micro.py tools/reels/specs/<id>.json --at L4,L9        # full-size stills: /home/claude/reels/out/<id>/stills/L4.jpg
Contact sheet: `/home/claude/reels/out/<id>/contact.jpg` (the board at the END of every line). Do **not** run `--voice` or `--final`: the boss does that.

## The frame: 1920 x 1080
Header top-left (y < 210). **Stage: x 90-1830, y 235-880.** Captions from y 900 down. Pip stands at x > 1650, y > 770: keep things out of there.
`V.line(say, caption, (fraction, action), ..., head=("small", "Big title"[, colour]), gap=seconds)`.
The fraction is where in the spoken line it happens (0 first word, 1 last word). Default gap 0.65 s; use 0.9-1.2 after a result or before a new part.
Colours: 0 blue, 1 violet, 2 orange, 3 green, 4 red/rose, or "cyan", "yellow", "dim", "ink", or a hex.

## Strings
Everywhere on screen (captions, headers, text, labels, cells, boxes): `*key term*` is cyan, `$...$` is TeX. `\R \Z \N \Q \T \F` are defined. In TeX you can colour with `\color{red}{..}` (red blue green orange violet cyan yellow gray) and name a part with `\cssId{k}{...}`.
Words go outside TeX, or in `\text{}` with plain letters. No unicode maths outside `$...$` (write `$\leq$`, not ≤).

**`say` is for the ear:** words only, no symbols. "A inverse", "x squared", "p implies q", "a sub one two", "three mod seven", "the square root of two". Capital A is handled; write a small letter a used as a variable as `[a]`: "`[a]` divides b". Letters x, y, n, u, v, R are read fine. gcd, RSA, Bézout, Hasse, coprime, φ are handled. Say "row two", "minus three", "the matrix with rows one two and three four".

## Actions
`add(id, type, ...)`, `set_(id, ...)` change it, `hl(id, ...)` light it up (`dur=`, `color=`), `move(id, x=, y=, s=)`, `rm(id, ...)`, `clear(*keep_ids)`, `cross(id)` strike it out in red, `set_(id, fade=.25)` dim it, `zoom(x, y, s)` / `zoom()` back, `pulse(arrow_id)`,
`card("line", "line", pill="result", side="right"|"left"|"center", y=300, size=46, span=1)` a panel for one line (span = extra lines), `pip(mood, say="OK", look=[x,y])` moods: wave point think worried cheer nod write wow; `say` is 1-5 characters.

## Elements (x, y = top-left unless noted; `size` = letter height in px)
| type | fields |
|---|---|
| `text` | `text, x, y` (baseline), `size`=54, `align`="center", `w`=wrap width, `color`. set: `text`, `color` |
| `tex` | `tex, x, y` (baseline), `size`=84, `align`, `color`, `hide=["k"]` parts hidden until `set_(id, show="k")`. hl: `part="k"`. set: `tex` (cross-fades) |
| `steps` | a calculation: `lines=[r"x &= 3", [r"&= 4", "short note"]]`, aligned at `&`, `n`=how many are shown at first (default 1), `set_(id, n=2)` reveals the next, `x, y` (first baseline), `size`=62, `lh`=.42. hl: `line=1` |
| `matrix` | `rows=[[1,2],[3,4]]`, `x, y`, `size`=58, `label=r"$A=$"`, `aug=3` (bar before that column), `bracket`="(" "[" "|", `align="center"`, `mark=[[r,c]]`. set: `row=1, vals=[..]`, `cell=[r,c], val=`, `rows=[[..]]`, `swap=[0,1]`, `op=[row, r"$R_2-2R_1$"]` (label right of the row; `op=[]` removes), `mark=[[r,c]], color=`, `unmark=True`, `dim={"row":0,"col":1}` / `dim=None` (fades a row and column: minors). hl: `row`, `col`, `cell`, `cells`, `diag=True`. Entries may be rich strings |
| `table` | `rows=[[head..],[..]]`, `x, y`, `size`=42, `rowh`=68, `colw=[..]`, `tf=True` (T green, F red), `vline=2`, `n`=rows shown at first (header counts) + `set_(id, n=3)`; set: `cell=[r,c], val=`; `mark=[[r,c]], color=`. hl: `row`, `col`, both |
| `tiles` | a row of squares: `cells=["1","0"]`, `cell`=92, `bits=True`, `under=[..]`, `over=[..]`, `label`, `mark={0: 3}`. set: `cells`, `i=, val=`, `mark`. hl: `cells=[0,2]` |
| `box` | `x, y, w, h, value, label, color, size` ; set `value`, `color` |
| `icon` | a lucide icon centred on x,y: `name="lock"`, `size`=160, `color`, `label`. Names: `ls /home/claude/reels/node_modules/lucide-static/icons | grep key` |
| `mark` | tick or cross centred on x,y: `kind="yes"|"no"`, `size` |
| `arrow`, `line` | `add("a","arrow", **{"from":[x,y],"to":[x,y]}, via=[[x,y]], label=, color=, width=)`; `pts=[[..],..]` |
| `plane` | 2-D axes with the **origin at x,y**: `unit`=80, `xr=[-1,6]`, `yr=[-1,4]`, `grid`, `ticks`. `set_(id, m=[a,b,c,d])` animates the grid by the matrix (a b / c d). 3-D: `three=True, xr=[0,4], yr=[0,4], zr=[0,4]` |
| on a plane (`on="p"`, plane coordinates) | `vec` `to=[3,2], from=[0,0], label, color, dash, head=False, tf=True` (follows the plane's matrix), `lpos=.5` label in the middle, `ld` label distance, `lx, ly`; `pt` `at, label`; `poly` `pts=[[..]..], label, color, tf`; `angle` `at, from, to, label, r, right=True`. set `to`, `from`, `at` animate. `"from"` is a python keyword: pass `**{"from": [1,1]}` |
| `graph` | relation or Hasse diagram: `nodes={"1":[x,y],..}` (absolute px; give no x,y), `edges=["1>2","2>2","a-b"]` (`>` directed, `-` line, loops fine), `names={"1": r"$\{1\}$"}`, `r`=42, `size`. set: `addEdge="1>3"` or list, `color=`, `dash=True`, `rmEdge`, `edgeColor=[..], color=`, `node="1", color=3`. hl: `edge=`, `node=` |
| `ring` | clock for mod n, centred: `n, r`=230, `at=0`, `label="mod 7"`, `labels`. set: `step=5` (runs 5 forward), `at=3`, `mark={3: 3}`. hl: `nums=[1,2]` |
| `venn` | centred: `r`=190, `labels`, `u=True` (universe box), `one=True` (one set), `fill`= A B and or diff rdiff sym notA notB nor nand all none, `items={"a":"1, 2","ab":"3","b":"4","o":"5"}`. set: `fill`, `color` |
| `map` | two ovals with arrows: `left=[..], right=[..], labels=["$X$","$Y$"], pairs=[[0,1]], w`=640, `h`=460. set: `addPair=[0,2]`. hl: `left=0`, `right=1` |
| `dots` | n squares in rows of `per`; the incomplete row is orange (the remainder): `n, per, sz`=50. set `n` |
| `shape` | centred `kind="rect"` `w,h` or an ellipse `rx, ry` / `r`; `label, fill, dash, color` (background, groups, blocks) |

## The checker
`--check` prints ERROR for anything cut off, overlapping, under the header, behind Pip or over the caption, with the boxes in pixels, and WARN for small text, an empty board or a long still. Fix every ERROR. A deliberate overlap: `over=True` on one of the two.

## Good to know (from writing the first 64)
- `map` takes x, y as its top-left corner; its labels sit about 75 px above. `move` takes absolute positions.
- `matrix` has no row or column headings: use `table` for a labelled matrix. `cellw` is the full column width (130-140 at size 92).
- `graph`: `bend={"a>b": -0.2}` bends one arrow. Nodes can't be added one at a time: use one small graph per node plus `line`.
- `poly`: `set_(id, flat=[x1,y1,x2,y2,...])` moves the corners. Without `on=` it takes screen pixels.
- `shape`: `fill` is an opacity number, not a colour. `mark={3: None}` removes a mark.
- `set_("p", m=...)` on a plane is not clipped: for big matrices move a `poly` instead.
- Two events for the same element need different fractions: `add` first, `set_`/`hl` later.
- The checker does not see labels of `pt`/`vec`, `mark` over text, or text wider than its `box`: look at the stills.
## Shipping a batch
`python3 tools/reels/micro.py <spec> --final` per film (writes `content/media/reels/<id>.mp4` + `.jpg`), then `python3 tools/reels/register.py algebra` puts them into the lessons.

## Elements for Intro CS
| type | fields |
|---|---|
| `gate` | logic gate **centred** on x,y: `kind`= and or not nand nor xor xnor buf, `w`=190 (height .7 w), `inputs`=2, `color`, `text` (default the name, `""` = none), `vals=["1","0"]` bits at the inputs, `out="1"` bit at the output. set: `vals`, `out`, `color`. Pins: output at (x+w/2+40, y), inputs at x-w/2-40, y ± .19 w (3 inputs: also y). The bits are drawn 22 px outside the pins, so leave them out where a wire is attached |
| wires | `add("w1","line", pts=[[x,y],[x,y],...], color="dim")`; set `color="yellow"` when the wire carries a 1; `hl` |
| `flow` | flowchart symbol **centred**: `kind`= start (pill, also "End") io (parallelogram) step (rectangle) if (diamond), `text`, `w`=340, `h`=110 (diamond 170), `size`=40. set: `text`, `color`; `hl` for "we are here". Connect with `arrow` |
| `wave` | digital signal, x,y = top-left: `bits="0110"` one cell per bit, `cellw`=100, `h`=100, `label` (left of it), `over=[..]`, `under=[..]` per cell, `color`, `n`= cells drawn at first + `set_(id, n=5)` draws on, `grid=False`. hl: `cells=[1,2]`. A clock is `bits="01010101"` |
| `net(id, [4,5,3], x=, y=, dx=, h=, names={"0.0": r"$x_1$"})` | helper: neural network as a `graph`; nodes are "layer.row", edges "0.0>1.2"; hl/set as for `graph` |
| `code` | pseudocode or a program, typed on: `lines=["READ n", "IF n > 10 THEN"]`, x,y = first baseline, `size`=48. hl: `line=1` |
| pixel grid | use `table` with `rowh`=80, `colw=[80]*7`, `mark=[[r,c]], color=`; the sliding filter is a `shape` rect (`w`=3*80, `over=True`) that you `move` |
| memory | a `table` with an address column, or `tiles` for one word; the program counter is an `arrow` or `shape` that you `move` |
Curves (loss, sigmoid): `line` with about 25 `pts` in screen pixels.
`arrow` and `line` take `set_(id, color=...)`; `pulse(arrow_id)` sends a light along it (a packet). An `icon` can `move` along a path in several steps.

## Icons in the header, curves and areas
- The small label of `head=` draws its own icon: The question, The idea, The rule, The method, The example, Watch out, Remember. Use exactly these labels, so the same kind of part always looks the same. Don't add icons that mean nothing.
- `curve(f, a, b, x, y, u)` gives the pixel points of a graph for a plane with its origin at x, y and unit u; `area(f, g, a, b, x, y, u)` the region between two graphs as a `poly`. Draw axes with `plane` at the same x, y, unit.
