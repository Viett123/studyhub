"""Ultimate Computer Architecture exam review: writes one spec per chapter (specs/ca-ULT01..10.json)."""
import json
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / 'specs'
CH = []
import re
def speak(t):
    """Spell letters so the voice reads them right: a lone 'A' is read 'uh' and beq is read 'beck'."""
    t = t.replace('A L U', 'eh L U').replace('A beq', 'a b e q').replace('beq', 'b e q').replace('Beq', 'B e q').replace('RegDst', 'Reg Dest').replace('bracket a t', 'bracket eh t').replace("that's a t", "that's eh t")
    t = re.sub(r'\bA to K\b', 'eh to K', t)
    t = re.sub(r'\b(Machine|machine|Type|class|So|equals) A\b', r'\1 eh', t)
    t = re.sub(r"\bA is (the|two|twenty)", r'Eh is \1', t).replace("what's A for", "what's eh for")
    return t
class Ch:
    def __init__(s, n, big, nxt, kit='wb', bot=True, layout=None):
        s.d = {'id': f'ca-ULT{n:02d}', 'course': 'ca', 'topic': f'_ult{n:02d}', 'kit': kit, 'title': big, 'voice': 'am_adam', 'speed': 1.02, 'tail': 2.4, 'capWhole': True,
               'end': {'small': f'Part {n} of 10' , 'big': big, 'next': nxt}, 'lines': []}
        if not bot: s.d['bot'] = False
        if layout: s.d['layout'] = layout; s.d['headPanel'] = True
        CH.append(s)
    def L(s, say, cap, do=(), head=None, gap=None):
        say = speak(say)
        l = {'say': say, 'cap': cap, 'do': [list(e) if len(e) > 2 else [e[0], e[1], {}] for e in do]}
        if head: l['head'] = {'small': head[0], 'big': head[1], 'color': head[2]}
        if gap is not None: l['gap'] = gap
        s.d['lines'].append(l)
def T(f, id, text, x, y, size=64, color=None, align='center', font='display'):
    return [f, 'add', {'id': id, 'type': 'text', 'text': text, 'x': x, 'y': y, 'size': size, 'align': align, 'font': font, **({'color': color} if color is not None else {})}]
def code(f, id, lines, x=140, y=360, size=44, w=None, dur=None):
    return [f, 'add', {'id': id, 'type': 'code', 'lines': lines, 'x': x, 'y': y, 'size': size, **({'w': w} if w else {}), **({'dur': dur} if dur else {})}]
def box(f, id, x, y, w, h, label, value, color=None, size=44):
    return [f, 'add', {'id': id, 'type': 'box', 'x': x, 'y': y, 'w': w, 'h': h, 'label': label, 'value': value, 'size': size, 'ls': 34, **({'color': color} if color is not None else {})}]
def tab(f, id, rows, x, y, colw, rowh=76, size=40, stagger=0.12, bsize=None):
    return [f, 'add', {'id': id, 'type': 'table', 'rows': rows, 'x': x, 'y': y, 'colw': colw, 'rowh': rowh, 'size': size, 'stagger': stagger, **({'bsize': bsize} if bsize else {})}]
def bits(f, id, b, x, y, cell=96, label=None, color=0, group=4, under=None):
    return [f, 'add', {'id': id, 'type': 'bits', 'bits': b, 'x': x, 'y': y, 'cell': cell, 'align': 'center', 'group': group, 'color': color, **({'label': label} if label else {}), **({'under': under} if under else {})}]
def S(f, id, **k): return [f, 'set', {'id': id, **k}]
def H(f, id, dur=1.6, **k): return [f, 'hl', {'id': id, 'dur': dur, **k}]
def R(f, *ids): return [f, 'rm', {'id': list(ids)}]
def C(f=0): return [f, 'clear', {}]
def B(f, mood, say=None, dur=2.4, look=None): return [f, 'bot', {'mood': mood, 'dur': dur, **({'say': say} if say else {}), **({'look': look} if look else {})}]
def cell(f, id, r, c, v): return [f, 'set', {'id': id, 'cell': [r, c], 'val': v}]

# ================================================================ 1 the map
c = Ch(1, 'The machine', 'Next: machine code')
c.L("One video. Everything from MIPS to the datapath, the way we practiced it.", "Everything from *MIPS* to the *datapath*",
    [T(0, 'a', 'MIPS  ·  ISA  ·  Datapath', 960, 540, 120), T(0.55, 'b', 'the full exam review', 960, 670, 60, 'key'), B(0, 'wave')], ('Exam review', 'The last class', 0))
c.L("Your exam is two hours, and open book. So you don't need to memorize. You need to know which steps to follow, and which traps to avoid.", "Open book: know the *steps* and the *traps*",
    [C(), box(0.05, 'x1', 200, 400, 440, 220, 'time', '120 min', 0, 76), box(0.25, 'x2', 740, 400, 440, 220, 'notes', 'open book', 1, 68), box(0.7, 'x3', 1280, 400, 440, 220, 'your job', 'steps + traps', 3, 54), B(0.7, 'point', None, 2.4, [1500, 510])], gap=0.8)
c.L("Here's the route. Machine code. Branches and jumps. Writing MIPS. ISA design. Then the datapath, the A to K table, control, and performance.", "The route: *eight topics*, then an exam plan",
    [C(), tab(0.02, 'r', [['Part', 'Topic'], ['2', 'machine code'], ['3', 'branches, jumps'], ['4', 'writing MIPS'], ['5', 'ISA design']], 200, 330, [140, 580], 92, 46, 0.5),
     tab(0.5, 'r2', [['Part', 'Topic'], ['6', 'the datapath'], ['7', 'the A–K table'], ['8', 'control, timing'], ['9', 'performance']], 960, 330, [140, 520], 92, 46, 0.4)], ('The route', 'Ten short parts', 2), 0.9)
c.L("First, the machine itself. The processor only computes on registers. There are thirty-two of them, and each one holds thirty-two bits.", "*32 registers*, *32 bits* each",
    [C(), box(0.05, 'r1', 160, 350, 420, 150, '$s0  (number 16)', '1000', 0, 72), box(0.25, 'r2', 160, 580, 420, 150, '$t0  (number 8)', '?', 0, 72), T(0.6, 'n', '32 registers × 32 bits', 420, 850, 44, 'dim', font='ui')], ('Warm-up', 'Registers and memory', 0))
c.L("Memory is much bigger, and it's numbered byte by byte. A word is four bytes, so word addresses go up by four.", "Word addresses go up by *4*",
    [box(0.1, 'm0', 1160, 330, 440, 110, '1000', '7', 3, 48), box(0.2, 'm1', 1160, 500, 440, 110, '1004', '12', 3, 48), box(0.3, 'm2', 1160, 670, 440, 110, '1008', '55', 3, 48), H(0.75, 'm1'), B(0.7, 'nod', '+4')])
c.L("MIPS is a load-store machine. l w brings a word from memory into a register. s w puts it back. Only loads and stores touch memory.", "Only *loads* and *stores* touch memory",
    [[0.3, 'add', {'id': 'ar', 'type': 'arrow', 'from': [1140, 725], 'to': [600, 655], 'label': 'lw'}], [0.4, 'pulse', {'id': 'ar'}], [0.62, 'add', {'id': 'as', 'type': 'arrow', 'from': [600, 425], 'to': [1140, 385], 'label': 'sw'}], [0.7, 'pulse', {'id': 'as'}]])
c.L("Read it like this. l w, t zero, eight, bracket s zero. The register in the brackets is the base. Add the offset: one thousand plus eight. So t zero gets fifty-five.", "*lw $t0, 8($s0)*: address = 1000 + 8",
    [R(0, 'as', 'n'), code(0.05, 'c', ['lw $t0, 8($s0)'], 560, 880, 60), H(0.4, 'r1'), H(0.65, 'm2'), [0.72, 'pulse', {'id': 'ar'}], S(0.88, 'r2', value='55'), B(0.88, 'nod', 'OK')], gap=0.9)
c.L("One rule to carry through the whole exam. Most constants are sign-extended: the sign bit is copied to the left. But and i, or i, and x or i fill with zeros.", "*andi, ori, xori* fill with *zeros*. The rest copy the sign",
    [C(), tab(0.1, 't', [['Extension', 'Instructions'], ['copy the sign bit', 'addi, lw, sw, beq, bne, slti'], ['fill with zeros', 'andi, ori, xori']], 180, 400, [560, 880], 120, 46, 0.6), H(0.75, 't', 2.4, row=2), B(0.8, 'point', None, 2.4, [900, 700])], ('Remember', 'Two ways to extend', 4))

# ================================================================ 2 machine code
def fields(f, pre, y, spec, vals=None, h=120, size=44, x0=240, u=45):
    out = []; x = x0
    for i, (n, w, col) in enumerate(spec):
        out.append(box(f + i * 0.04, f'{pre}{i}', x, y, w * u - 8, h, f'{n} {w}', (vals[i] if vals else ''), col, size)); x += w * u
    return out
RF = [('op', 6, 0), ('rs', 5, 1), ('rt', 5, 1), ('rd', 5, 4), ('shamt', 5, 3), ('funct', 6, 2)]
IF = [('op', 6, 0), ('rs', 5, 1), ('rt', 5, 1), ('immediate', 16, 2)]
JF = [('op', 6, 0), ('target', 26, 2)]
c = Ch(2, 'Machine code', 'Next: branches and jumps')
c.L("Every MIPS instruction is thirty-two bits, cut into fields. R format is for register math, like add.", "*R format*: 6 · 5 · 5 · 5 · 5 · 6 bits",
    fields(0.02, 'r', 330, RF, ['0', '', '', '', '', 'which']) + [B(0.1, 'wave')], ('Topic 1', 'Three formats', 0))
c.L("I format carries a sixteen bit constant: add i, l w, s w, and the branches. J format is just an opcode and a big target.", "*I format* has a 16-bit constant, *J format* a 26-bit target",
    fields(0.02, 'i', 520, IF) + fields(0.65, 'j', 710, JF) + [H(0.15, 'i3')], gap=0.9)
c.L("Here's the first trap. The order you write isn't the order in the bits. You write add r d, r s, r t. In binary it's r s, r t, then r d.", "Written: *rd, rs, rt*. In binary: *rs, rt, rd*",
    [H(0.55, 'r1', 1), H(0.75, 'r2', 1), H(0.85, 'r3', 1.6), B(0.1, 'worried', '!'), [0.2, 'card', {'type': 'note', 'lines': ['add *rd*, rs, rt'], 'x': 1250, 'y': 90, 'size': 48}]], gap=0.9)
c.L("Let's encode one. Add, register ten, register seven, register five.", "Encode *add $10, $7, $5*",
    [C(), code(0.1, 'q', ['add $10, $7, $5'], 700, 350, 56)] + fields(0.5, 'e', 450, RF, ['', '', '', '', '', '']), ('Worked example', 'Assembly to hex', 3))
c.L("The opcode is zero. r s is seven, r t is five, and r d is ten. No shift. And funct thirty-two means add.", "op 0 · rs *7* · rt *5* · rd *10* · shamt 0 · funct *32*",
    [S(0.08, 'e0', value='0'), S(0.25, 'e1', value='7'), S(0.38, 'e2', value='5'), S(0.52, 'e3', value='10'), S(0.68, 'e4', value='0'), S(0.85, 'e5', value='32'), B(0.2, 'write', None, 4)])
c.L("Write each number in binary, then cut the thirty-two bits into groups of four. Each group is one hex digit.", "Binary, then groups of *4 bits* = 1 hex digit",
    [S(0.1, 'e0', value='000000'), S(0.15, 'e1', value='00111'), S(0.2, 'e2', value='00101'), S(0.25, 'e3', value='01010'), S(0.3, 'e4', value='00000'), S(0.35, 'e5', value='100000'),
     T(0.55, 'g', '0000 0000 1110 0101 0101 0000 0010 0000', 960, 710, 54, None, font='ui')])
c.L("Zero, zero, E, five, five, zero, two, zero. That's the machine code.", "= *0x00E55020*",
    [T(0.05, 'h', '0x00E55020', 960, 860, 110, 'key'), B(0.7, 'cheer', None, 2.4)], gap=1.0)
c.L("Now backwards. You're given a hex word. Write it in binary, and look at the first six bits.", "Decode *0x8C220004*: first look at *6 bits*",
    [C(), T(0.1, 'h', '0x8C220004', 960, 380, 100, 'key'), T(0.45, 'g', '1000 1100 0010 0010 0000 0000 0000 0100', 960, 500, 54, None, font='ui')], ('Worked example', 'Hex to assembly', 2))
c.L("One zero zero, zero one one is thirty-five. That's l w. The opcode isn't zero, so split five, five, sixteen.", "100011 = 35 = *lw*, so split *5 · 5 · 16*",
    fields(0.35, 'd', 590, IF, ['100011', '00001', '00010', '0000 0000 0000 0100']) + [H(0.3, 'd0'), B(0.5, 'write', None, 3)])
c.L("r s is one, that's a t. r t is two, that's v zero. The constant is four. So it's l w, v zero, four, bracket a t.", "= *lw $v0, 4($at)*",
    [S(0.05, 'd1', value='1 = $at'), S(0.3, 'd2', value='2 = $v0'), S(0.5, 'd3', value='4'), T(0.7, 'an', 'lw $v0, 4($at)', 960, 850, 84, 'key', font='ui'), B(0.85, 'nod', 'OK')], gap=0.9)
c.L("In practice, you once copied the registers from the example on your sheet. Decode the word in front of you, field by field, every time.", "Decode *this* word, not the example on your sheet",
    [H(0.55, 'g', 2), B(0.1, 'worried', '!', 3), H(0.75, 'd1', 1.2), H(0.85, 'd2', 1.2)], ('Trap', 'Copying the example', 4), 0.9)
c.L("Negative constants. Use the flip trick. Take minus twenty. Twenty in hex is one four.", "*−20*: start with 20 = 0x0014",
    [C(), T(0.15, 's0', '−20', 960, 400, 110), T(0.6, 's1', '0014', 460, 620, 110, None, font='ui')], ('Quick tool', 'Negative hex', 1))
c.L("Flip every digit: fifteen minus the digit. That gives F, F, E, B. Then add one: F, F, E, C.", "flip: *FFEB*, then +1: *FFEC*",
    [T(0.45, 's2', 'FFEB', 960, 620, 110, None, font='ui'), T(0.75, 's3', 'FFEC', 1430, 620, 110, 'key', font='ui'), T(0.2, 'l2', 'flip', 960, 720, 48, 'dim', font='ui'), T(0.7, 'l3', '+ 1', 1430, 720, 48, 'dim', font='ui'), T(0.02, 'l1', 'start', 460, 720, 48, 'dim', font='ui'), B(0.75, 'nod', '+1')])
c.L("Don't forget the plus one. Without it, you're one too low: F, F, E, B is minus twenty-one.", "Forget the +1 and you get *−21*", [H(0.55, 's2', 2.2), B(0.1, 'worried', '!')])

# ================================================================ 3 branches and jumps
c = Ch(3, 'Branches and jumps', 'Next: writing MIPS')
c.L("Which instructions have a target? Only the branches and the jumps. Everything else just goes on to P C plus four, so write that.", "Only *beq, bne, j, jal* have a target",
    [box(0.1, 'a', 200, 380, 660, 200, 'branches', 'beq   bne', 2, 80), box(0.3, 'b', 1000, 380, 620, 200, 'jumps', 'j   jal', 1, 80), T(0.6, 'n', 'everything else:  PC + 4', 910, 760, 64, 'dim'), B(0, 'wave')], ('Topic 2', 'Who has a target?', 2), 0.8)
c.L("You asked me about four formulas. They're really two pairs. When you encode, you need the number stored inside the instruction.", "*Encoding*: the number stored inside",
    [C(), tab(0.1, 'f', [['', 'beq, bne', 'j, jal'], ['encode', '(target − (PC + 4)) ÷ 4', 'address ÷ 4'], ['decode', '', '']], 140, 360, [240, 820, 500], 130, 50, 0.3), H(0.7, 'f', 2.6, row=1)], ('Topic 2', 'Two pairs of formulas', 0))
c.L("When you decode, you need the address it goes to. For a branch: P C plus four, plus the immediate times four. For a jump: the field times four.", "*Decoding*: the address it goes to",
    [cell(0.35, 'f', 2, 1, '(PC + 4) + imm × 4'), cell(0.8, 'f', 2, 2, 'field × 4'), H(0.2, 'f', 3, row=2), B(0.8, 'nod', 'x4')], gap=0.9)
c.L("Decode a branch. It sits at address four hundred thousand and eight, with an immediate of three. Start from P C plus four. That ends in zero C.", "Start from *PC + 4* = 0x0040000C",
    [C(), code(0.05, 'c', ['0x00400008  beq $t0, $zero, +3', '0x0040000C  addu ...   # PC + 4', '0x00400010  addiu ...', '0x00400014  j ...', '0x00400018  addu ...'], 170, 380, 50, 1150), H(0.75, 'c', 2.4, line=1)], ('Worked example', 'Forward branch', 3))
c.L("Three instructions forward: one, two, three. The target ends in one eight.", "target = 0x0040000C + 12 = *0x00400018*",
    [H(0.35, 'c', 0.9, line=2), H(0.55, 'c', 0.9, line=3), H(0.72, 'c', 2.4, line=4), T(0.75, 't', '0x00400018', 960, 860, 84, 'key', font='ui'), B(0.8, 'nod', '+3')], gap=0.9)
c.L("Backwards is the same, but negative. P C plus four ends in one four, and the immediate is minus three. Count back: one zero, zero C, zero eight.", "14, then *10, 0C, 08*",
    [C(), T(0.1, 'a', 'PC + 4 = 0x00400014     imm = −3', 960, 390, 56, None, font='ui'), box(0.35, 'k0', 260, 520, 260, 150, 'start', '14', 0, 72), box(0.6, 'k1', 580, 520, 260, 150, '1 back', '10', 1, 72), box(0.75, 'k2', 900, 520, 260, 150, '2 back', '0C', 1, 72), box(0.9, 'k3', 1220, 520, 260, 150, '3 back', '08', 3, 72)], ('Worked example', 'Backward branch', 2))
c.L("Careful. That one four is hex, so it means twenty. Twenty minus twelve is eight. If you do fourteen minus twelve, you get two, and that's wrong.", "0x14 = *20*, so 20 − 12 = 8",
    [T(0.25, 'x', '0x14 = 1×16 + 4 = 20', 960, 840, 72, 'key', font='ui'), H(0.05, 'k0', 2.4), B(0.6, 'worried', '!'), H(0.4, 'k3', 1.8)], ('Trap', 'Hex is not decimal', 4), 0.9)
c.L("Encoding a branch, the classic slide. A beq at address twelve jumps back to address zero. Target minus P C plus four: zero minus sixteen.", "(0 − *16*) ÷ 4",
    [C(), T(0.05, 'a', 'beq at 12, back to 0', 960, 400, 64), T(0.6, 'b', '(0 − 16) ÷ 4', 960, 560, 90, None, font='ui')], ('Worked example', 'Find the offset', 0))
c.L("Divide by four. That's minus four, so the field is F, F, F, C.", "= −4 = *0xFFFC*",
    [T(0.25, 'd', '= −4', 960, 700, 90, None, font='ui'), T(0.6, 'e', '0xFFFC', 960, 860, 110, 'key', font='ui'), B(0.8, 'cheer')])
c.L("Jumps are easier. Take zero eight, one zero, zero zero, zero two. The opcode is two, so it's a jump. The field times four gives address four hundred thousand and eight.", "0x100002 × 4 = *0x00400008*",
    [C(), T(0.1, 'a', '0x08100002', 960, 430, 110, None, font='ui'), T(0.45, 'b', 'op 2 = j     field 0x100002', 960, 590, 60, 'dim', font='ui'), T(0.7, 'd', '× 4 = 0x00400008', 960, 780, 92, 'key', font='ui')], ('Worked example', 'A jump', 1))
c.L("And jal does one extra thing. It saves the return address in r a, so j r, r a can come back.", "*jal* saves PC + 4 in *$ra*",
    [C(), code(0.05, 'c', ['jal  func      # $ra = PC + 4', '...', 'func:  ...', 'jr   $ra       # go back'], 380, 440, 56, 1160), H(0.35, 'c', 1.8, line=0), H(0.75, 'c', 1.8, line=3), B(0.8, 'point', None, 2, [700, 680])])

# ================================================================ 4 writing MIPS
c = Ch(4, 'Writing MIPS', 'Next: ISA design')
c.L("Now writing code. Start with a plain expression. One operation per instruction, and temporaries for the pieces.", "One operation per instruction",
    [T(0, 'a', 'f = (g + h) − (i + j)', 960, 380, 84), code(0.45, 'c', ['add $t0, $s1, $s2    # g + h', 'add $t1, $s3, $s4    # i + j', 'sub $s0, $t0, $t1    # f'], 330, 520, 54, 1260), B(0, 'wave')], ('Topic 3', 'Expressions', 0), 0.8)
c.L("An if. For less-than, s l t gives one when it's true, and zero when it's false. Then you branch away when the condition fails.", "*slt* gives 1 or 0, then branch when it *fails*",
    [C(), T(0, 'a', 'if (a < b)  x = x + 1;', 960, 370, 68), code(0.25, 'c', ['      slt  $t0, $s0, $s1    # a < b ?', '      beq  $t0, $zero, skip  # no: skip', '      addi $s2, $s2, 1', 'skip: ...'], 230, 500, 52, 1360), H(0.35, 'c', 2, line=0), H(0.7, 'c', 2.4, line=1)], ('Topic 3', 'If', 1))
c.L("A loop is that same idea with a jump back. Test at the top and leave when it's finished. Work in the middle. At the bottom, add one and jump to loop.", "Loop: *test, work, i++, jump back*",
    [C(), code(0.05, 'c', ['      addi $t0, $zero, 0   # i = 0', 'loop: slt  $t1, $t0, $s1    # i < n ?', '      beq  $t1, $zero, end', '      ...                  # the work', '      addi $t0, $t0, 1     # i++', '      j    loop', 'end:'], 230, 350, 50, 1330, 2.2),
     H(0.35, 'c', 2.2, line=1), H(0.45, 'c', 1.6, line=2), H(0.66, 'c', 1.2, line=3), H(0.8, 'c', 1.2, line=4), H(0.92, 'c', 1.6, line=5)], ('Topic 3', 'The loop template', 2), 0.9)
c.L("Arrays. Remember three words: shift, add, load. Here's one from your teacher's sheet. B of eight equals A of i minus j.", "Arrays: *shift, add, load*",
    [C(), [0.6, 'card', {'type': 'note', 'lines': ['*B[8] = A[i − j]*'], 'x': 1180, 'y': 80, 'size': 56, 'span': 1}], box(0.15, 's1', 200, 310, 420, 100, None, '1  shift', 0, 48), box(0.25, 's2', 740, 310, 420, 100, None, '2  add base', 1, 48), box(0.35, 's3', 1280, 310, 420, 100, None, '3  load', 3, 48)], ('Topic 3', 'Arrays', 3))
c.L("Subtract to get the index. Shift left by two, because a word is four bytes. Add the base. Load. Then store at offset thirty-two, since eight times four is thirty-two.", "index × 4, + base, lw. *B[8] is offset 32*",
    [code(0.02, 'c', ['sub $t0, $s3, $s4    # i - j', 'sll $t0, $t0, 2      # x 4', 'add $t0, $t0, $s6    # + base of A', 'lw  $t1, 0($t0)      # A[i-j]', 'sw  $t1, 32($s7)     # B[8]'], 270, 510, 52, 1280, 2.0),
     H(0.05, 'c', 1.2, line=0), H(0.2, 'c', 2, line=1), H(0.2, 's1', 1.6), H(0.45, 'c', 1.2, line=2), H(0.45, 's2', 1.2), H(0.56, 'c', 1.2, line=3), H(0.56, 's3', 1.2), H(0.72, 'c', 2.4, line=4), B(0.85, 'nod', '32')], gap=0.9)
c.L("Strings are different. A character is one byte, so there's no shift, and you load with l b u. And copy first, then test. That way the zero at the end gets copied too.", "Strings: *no shift*, *lbu*, copy *then* test",
    [C(), code(0.05, 'c', ['      addi $v0, $zero, 0', 'loop: add  $t1, $a1, $v0', '      lbu  $t2, 0($t1)     # load byte', '      add  $t1, $a0, $v0', '      sb   $t2, 0($t1)     # copy', '      beq  $t2, $zero, end # then test', '      addi $v0, $v0, 1', '      j    loop', 'end:  jr   $ra'], 230, 330, 44, 1240, 2.4),
     H(0.4, 'c', 1.8, line=2), H(0.62, 'c', 1.4, line=4), H(0.7, 'c', 2.2, line=5)], ('Topic 3', 'Strings', 0))
c.L("When you wrote this one, your loop was perfect, but nothing was put in v zero. So before you finish, ask: what does the question want back, and where?", "Trap: the answer must be in *$v0*",
    [H(0.3, 'c', 2.4, line=0), H(0.42, 'c', 2.4, line=6), B(0.3, 'worried', '$v0', 3)], ('Trap', 'Return the answer', 4), 0.9)
c.L("Bit masks. Three goals. To set bits to one, use or. To flip bits, use x or. In both, the mask has ones where you want the change.", "*OR* sets, *XOR* flips: mask has *1* there",
    [C(), tab(0.05, 't', [['Goal', 'Use', 'Mask has'], ['set to 1', 'ori', '1 there'], ['flip', 'xori', '1 there'], ['clear to 0', 'and', '0 there']], 200, 310, [440, 360, 440], 96, 50, 0.4), H(0.35, 't', 1.6, row=1), H(0.55, 't', 1.6, row=2)], ('Topic 3', 'Bit masks', 1))
c.L("To clear bits, use and, with zeros where you want zeros. Example: clear bit zero. The mask is all ones, then a zero.", "*AND* clears: mask has *0* there",
    [H(0.05, 't', 2, row=3), bits(0.45, 'b', '1010 0111'.replace(' ', ''), 960, 780, 90, '$t1, low 8 bits', 0), S(0.92, 'b', bits='10100110')])
c.L("Here's the catch. and i fills the top half with zeros, so it would wipe the upper sixteen bits. So build the mask with add i, minus two, and then use and.", "Build a clear mask with *addi*, not andi",
    [R(0, 't', 'b'), code(0.45, 'c', ['addi $t2, $zero, -2    # 1111...1110', 'and  $t1, $t1, $t2     # clears bit 0'], 230, 470, 56, 1420), H(0.6, 'c', 2.4, line=0), B(0.1, 'worried', '!')], gap=0.8)
c.L("Need a full thirty-two bit constant? l u i for the top half, or i for the bottom half.", "32-bit constant: *lui*, then *ori*",
    [code(0.2, 'd', ['lui $t0, 0xAAAA', 'ori $t0, $t0, 0xBBBB   # 0xAAAABBBB'], 230, 730, 56, 1420), H(0.3, 'd', 1.4, line=0), H(0.7, 'd', 1.6, line=1)])
c.L("And divisible by eight? The last three bits must be zero. So and i with seven. Remember: add i adds, and i masks.", "Divisible by 8: *andi $t0, $s0, 7* gives 0",
    [C(), code(0.35, 'c', ['andi $t0, $s0, 7    # 0 means divisible'], 280, 400, 56, 1420), bits(0.15, 'b', '00011000', 960, 560, 110, 'x = 24', 0), H(0.25, 'b', 3, cells=[5, 6, 7]), B(0.8, 'point', None, 2, [700, 400])], ('Topic 3', 'Divisibility', 3), 0.8)
c.L("Last pattern: adding sixty-four bit numbers. Add the low words. If the result came out smaller than one of them, there was a carry. Then add the high words, plus that carry.", "64-bit add: low words, *carry*, high words",
    [C(), code(0.08, 'c', ['addu $v1, $a1, $a3    # low words', 'sltu $t0, $v1, $a1    # carry?', 'addu $v0, $a0, $a2    # high words', 'addu $v0, $v0, $t0    # + carry'], 280, 430, 56, 1330), H(0.3, 'c', 1.4, line=0), H(0.45, 'c', 2.4, line=1), H(0.8, 'c', 1.6, line=2), H(0.93, 'c', 1.8, line=3)], ('Topic 3', '64-bit add', 2))
c.L("Use s l t u, the unsigned one. The low word has no sign, so plain s l t can get it wrong.", "Carry test: *sltu*, never slt", [H(0.15, 'c', 2.6, line=1), B(0.1, 'point', 'u', 2.6, [600, 510])])

# ================================================================ 5 ISA
c = Ch(5, 'ISA design', 'Next: the datapath')
c.L("ISA design asks: what should a machine's instructions look like? First, where do the operands live? Take C equals A plus B.", "Where do the *operands* live?",
    [T(0, 'a', 'C = A + B', 960, 560, 140), B(0, 'wave')], ('Topic 4', 'Storage types', 0))
c.L("A stack machine pushes both, then add takes no operands at all. An accumulator has one hidden register, so you name only one operand.", "*Stack*: 0 operands. *Accumulator*: 1",
    [C(), tab(0.02, 't', [['Type', 'Code for C = A + B'], ['stack', 'push A · push B · add · pop C'], ['accumulator', 'load A · add B · store C'], ['register-memory', 'load R1,A · add R3,R1,B · store R3,C'], ['load-store', 'load · load · add · store']], 130, 330, [440, 1080], 108, 44, 0.5), H(0.15, 't', 2.4, row=1), H(0.6, 't', 2.6, row=2)])
c.L("Register-memory lets one operand come from memory. And load-store, that's MIPS, only computes on registers.", "MIPS is *load-store*", [H(0.05, 't', 2, row=3), H(0.55, 't', 2.4, row=4), B(0.6, 'nod', 'OK')], gap=0.9)
c.L("Byte order. Store this word at address one thousand. Big-endian, like MIPS on your slides, puts the big end first: zero F at one thousand.", "*Big-endian*: the big end comes first",
    [C(), T(0.08, 'w', '0x0F1E2D3C', 960, 370, 96, 'key', font='ui'), tab(0.3, 't', [['Address', '1000', '1001', '1002', '1003'], ['big-endian', '0F', '1E', '2D', '3C'], ['little-endian', '', '', '', '']], 200, 480, [420, 260, 260, 260, 260], 116, 52, 0.3), H(0.85, 't', 1.8, row=1, col=1)], ('Topic 4', 'Endianness', 3))
c.L("Little-endian, like x eighty-six, is the reverse: three C comes first.", "*Little-endian*: the little end comes first",
    [cell(0.3, 't', 2, 1, '3C'), cell(0.45, 't', 2, 2, '2D'), cell(0.6, 't', 2, 3, '1E'), cell(0.75, 't', 2, 4, '0F'), H(0.8, 't', 1.8, row=2, col=1)], gap=0.9)
c.L("Addressing modes. Read the brackets as: go to memory. No brackets, use the register itself. A hash sign, it's a constant.", "*( )* means go to memory",
    [C(), tab(0.02, 't', [['Mode', 'Written', 'Operand'], ['register', 'R3', 'R3'], ['immediate', '#3', '3'], ['displacement', '100(R1)', 'Mem[100 + R1]'], ['memory indirect', '@(R3)', 'Mem[Mem[R3]]'], ['auto-increment', '(R2)+', 'Mem[R2], then R2 + size']], 130, 310, [420, 340, 740], 98, 44, 0.25), H(0.55, 't', 1.4, row=1), H(0.8, 't', 1.4, row=2)], ('Topic 4', 'Addressing modes', 1))
c.L("A number in front gets added: one hundred plus R one. An at sign means go to memory twice. And a plus sign means the register moves on afterwards.", "*@* = memory twice. *+* = then move on",
    [H(0.05, 't', 2, row=3), H(0.4, 't', 2, row=4), H(0.7, 't', 2.4, row=5)])
c.L("How far does it move? By the size of the operand. Four for a word. Not by the value it read. That one caught you in practice.", "R2 goes up by the *size* (4), not the value",
    [H(0.05, 't', 3, row=5, col=2), B(0.45, 'worried', '+4', 3)], ('Trap', 'Auto-increment', 4), 0.9)
c.L("Expanding opcodes. It's only counting. A fourteen bit instruction. Type A has two operands of four bits. So six bits are left for the opcode.", "14 − 4 − 4 = *6 opcode bits*",
    [C(), box(0.2, 'o', 260, 330, 560, 120, 'opcode', '6 bits', 0, 52), box(0.4, 'p', 830, 330, 380, 120, 'operand', '4', 1, 52), box(0.5, 'q', 1220, 330, 380, 120, 'operand', '4', 1, 52)], ('Topic 4', 'Expanding opcodes', 2))
c.L("Two to the six is sixty-four codes. Type A uses thirty, so thirty-four are free.", "2^6 = 64. 64 − 30 = *34 free*",
    [T(0.1, 'a', 'A:   64 − 30 = *34* free', 260, 580, 62, None, 'left', 'ui')])
c.L("Type B gives up one operand, so each free code grows by sixteen. Thirty-four times sixteen is five hundred forty-four. B uses two hundred. Three hundred forty-four left.", "34 × 16 = 544. 544 − 200 = *344 free*",
    [T(0.3, 'b', 'B:   34 × 16 = 544,  − 200 = *344* free', 260, 700, 62, None, 'left', 'ui'), S(0.15, 'p', value='opcode +4'), B(0.4, 'nod', 'x16')])
c.L("Type C gives up the last one. Times sixteen again: five thousand, five hundred and four. Free, times sixteen, minus used. That's the whole method.", "344 × 16 = *5504*",
    [T(0.25, 'd', 'C:   344 × 16 = *5504*', 260, 820, 62, None, 'left', 'ui'), S(0.1, 'q', value='opcode +4'), B(0.75, 'cheer')])

# ================================================================ 6 datapath 3D
LAY = json.load(open(OUT / 'ca-V4.json'))['layout']
c = Ch(6, 'The datapath', 'Next: the A to K table', 'board', True, LAY)
def cam(f, x, z, d, dur=1.2, **k): return [f, 'cam', {'at': [x, z], 'd': d, 'dur': dur, **k}]
def card(f, lines, pill=None, **k): return [f, 'card', {'type': 'note', 'lines': lines, 'side': 'right', 'y': 50, **({'pill': pill} if pill else {}), **k}]
def P(f, route, dur=1.0): return [f, 'pulse', {'route': route, 'dur': dur}]
c.L("Now the hardware that runs all of that code. Five stages: fetch, decode, A L U, memory, write back.", "*Five stages*: fetch, decode, ALU, memory, write back",
    [cam(0, 0, -1, 31, 0.01, pitch=55), [0.3, 'band', {'i': 0}], [0.45, 'band', {'i': 1}], [0.55, 'band', {'i': 2}], [0.68, 'band', {'i': 3}], [0.82, 'band', {'i': 4}], B(0, 'wave')], ('Topic 5', 'The datapath', 0))
c.L("Let's ride along with l w, four, eight, bracket six. Load word is the only one that uses all five.", "Follow *lw $4, 8($6)*: it uses all five",
    [cam(0, -11, 0, 15), card(0.1, ['lw *$4*, 8(*$6*)', 'PC = 3000   $6 = 200'], None, span=1), [0, 'band', {'i': None}], B(0.4, 'point', None, 2.4, [-12, 0])], ('Example', 'lw $4, 8($6)', 3))
c.L("Fetch. The P C holds three thousand. Instruction memory hands over the instruction.", "1 *Fetch*: read the instruction at the PC",
    [[0, 'band', {'i': 0}], [0.2, 'glow', {'id': 'pcim'}], P(0.3, ['pcim', 'imrf'], 1.6), cam(0.6, -8, 0, 14)])
c.L("Decode. The registers read number six, and out comes the value two hundred. The eight is sign-extended.", "2 *Decode*: $6 gives *200*, the 8 is extended",
    [[0, 'band', {'i': 1}], cam(0, -3, 0.5, 13), P(0.35, ['r1'], 1.2), P(0.75, ['imm'], 1.2), card(0.45, ['Read data 1 = *200*'])])
c.L("A L U. It adds two hundred and eight. The result isn't the data yet. It's the address: two hundred and eight.", "3 *ALU*: 200 + 8 = *208*, the address",
    [[0, 'band', {'i': 2}], cam(0, 3, 0, 13), [0.05, 'sel', {'id': 'm_as', 'v': 1}], P(0.15, ['am'], 0.6), [0.3, 'glow', {'id': 'o'}], P(0.8, ['o'], 0.8), card(0.3, ['200 + 8 = *208*'], 'an address')])
c.L("Memory. Read address two hundred and eight. The value there is fifty-five. Then write back: fifty-five travels all the way home, into register four.", "4 *Memory* gives 55.  5 *Write back* into $4",
    [[0, 'band', {'i': 3}], cam(0, 10, 0, 14), card(0.2, ['Mem[208] = *55*']), [0.35, 'sel', {'id': 'm_mt', 'v': 1}], P(0.4, ['rdm'], 0.6), [0.5, 'band', {'i': 4}], cam(0.5, 3, 1, 24), P(0.6, ['wb'], 2.2), B(0.9, 'nod', '55')], gap=1.0)
c.L("Four switches make this work for every instruction. RegDst: which register do we write? r d for R-type, r t for l w and add i.", "*RegDst*: write rd (R-type) or rt (lw, addi)",
    [[0, 'band', {'i': None}], cam(0.2, -7, 1.5, 12), [0.5, 'sel', {'id': 'm_rd', 'v': 1}], [0.8, 'sel', {'id': 'm_rd', 'v': 0}], card(0.4, ['1 = *rd*', '0 = *rt*'], 'RegDst')], ('Four switches', 'The muxes', 1))
c.L("A L U source: is the second input a register, or the constant? You asked me this one. A beq has a constant too, but the A L U compares two registers. So it's zero.", "*ALUSrc*: beq compares registers, so *0*",
    [cam(0, 0, 0.8, 11), [0.15, 'sel', {'id': 'm_as', 'v': 0}], [0.3, 'sel', {'id': 'm_as', 'v': 1}], card(0.2, ['0 = register: R-type, *beq*', '1 = constant: addi, lw, sw'], 'ALUSrc'), [0.9, 'sel', {'id': 'm_as', 'v': 0}], B(0.5, 'think', '?', 2.4)])
c.L("Mem to Reg: only l w takes the value from memory. And P C source: the branch target, but only when the branch is really taken.", "*MemToReg*: only lw. *PCSrc*: only a taken branch",
    [cam(0, 12.4, 0, 12), [0.15, 'sel', {'id': 'm_mt', 'v': 1}], card(0.1, ['1 = memory: only *lw*'], 'MemToReg', dur=3.2), cam(0.45, -15.5, 0, 12), [0.75, 'sel', {'id': 'm_pc', 'v': 1}], card(0.55, ['1 = branch *taken*'], 'PCSrc'), B(0.8, 'nod', 'OK')])

# ================================================================ 7 A to K
c = Ch(7, 'The A to K table', 'Next: control', bot=False)
c.L("This is the table question. Eleven wires, A to K. Always fill them in this order, because each one uses the one before.", "*11 wires*, always in order",
    [tab(0, 't', [['', 'Wire', 'lw'], ['A', 'Inst[15:0]', ''], ['B', 'write register', ''], ['C', 'sign-extended A', ''], ['D', 'C × 4', ''], ['E', '(PC + 4) + D', ''], ['F', 'rs number', '']], 110, 320, [90, 450, 290], 84, 42, 0.15),
     tab(0.4, 'u', [['', 'Wire', 'lw'], ['G', 'value in rs', ''], ['H', 'ALU input 2', ''], ['I', 'ALU result', ''], ['J', 'write data', ''], ['K', 'next PC', '']], 990, 320, [90, 450, 290], 84, 42, 0.15)], ('Topic 5', 'The A–K table', 0))
c.L("Same instruction. l w, four, eight, bracket six. P C is three thousand, register six holds two hundred, and memory at two hundred and eight holds fifty-five.", "PC = 3000, $6 = 200, Mem[208] = 55",
    [[0.05, 'card', {'type': 'note', 'lines': ['lw $4, 8($6)   PC = *3000*', '$6 = *200*   Mem[208] = *55*'], 'x': 1010, 'y': 60, 'size': 40, 'span': 4}]], ('Worked example', 'lw $4, 8($6)', 3))
c.L("A is the constant in hex: zero zero zero eight. B is the register we write: four. C is eight.", "A = 0x0008, B = 4, C = 8",
    [cell(0.2, 't', 1, 2, '0x0008'), cell(0.65, 't', 2, 2, '4'), cell(0.9, 't', 3, 2, '8')])
c.L("D is C times four: thirty-two. E is P C plus four, plus D: three thousand and thirty-six. Yes, l w isn't a branch, but the adder still works, so fill it in.", "D = 32, E = 3004 + 32 = *3036*",
    [cell(0.15, 't', 4, 2, '32'), cell(0.5, 't', 5, 2, '3036')])
c.L("F is the register number: six. G is the value inside it: two hundred. H is the constant, eight. I is the sum, two hundred and eight.", "F = number 6, G = value 200, H = 8, I = 208",
    [cell(0.15, 't', 6, 2, '6'), cell(0.4, 'u', 1, 2, '200'), cell(0.62, 'u', 2, 2, '8'), cell(0.85, 'u', 3, 2, '208')])
c.L("J is what we write: from memory, fifty-five. And K, the next P C, is three thousand and four.", "J = Mem[208] = *55*, K = *3004*",
    [cell(0.45, 'u', 4, 2, '55'), cell(0.85, 'u', 5, 2, '3004')], gap=1.0)
c.L("Now a branch. beq, two, three, Skip. P C is six hundred, Skip is at six forty, and both registers hold five.", "*beq $2, $3, Skip*: PC = 600, Skip = 640",
    [cell(0, 't', 0, 2, 'beq'), cell(0, 'u', 0, 2, 'beq')] + [cell(0.02, 't', r, 2, '') for r in range(1, 7)] + [cell(0.02, 'u', r, 2, '') for r in range(1, 6)] +
    [[0.05, 'card', {'type': 'note', 'lines': ['beq $2, $3, Skip   PC = *600*', 'Skip = *640*   $2 = $3 = *5*'], 'x': 1010, 'y': 60, 'size': 40, 'span': 3}]], ('Worked example', 'beq $2, $3, Skip', 2))
c.L("A is the offset: six forty minus six oh four is thirty-six. Divided by four, nine. D is thirty-six again, and E lands exactly on six forty. That's your check.", "A = (640 − 604) ÷ 4 = *9*, E = *640*",
    [cell(0.45, 't', 1, 2, '0x0009'), cell(0.5, 't', 3, 2, '9'), cell(0.6, 't', 4, 2, '36'), cell(0.75, 't', 5, 2, '640'), H(0.85, 't', 1.8, row=5)])
c.L("F is two, G is five. H is the value in register three, also five. The A L U subtracts: zero. Zero means equal, so the branch is taken, and K is six forty.", "I = 5 − 5 = 0: *taken*, K = 640",
    [cell(0.05, 't', 6, 2, '2'), cell(0.12, 'u', 1, 2, '5'), cell(0.35, 'u', 2, 2, '5'), cell(0.55, 'u', 3, 2, '0'), cell(0.92, 'u', 5, 2, '640')])
c.L("B and J? A branch writes no register, and neither does store word. So they don't matter. Fill them in the way your lecturer's answer key does.", "B and J on *sw, beq, bne*: follow the lecturer's key",
    [cell(0.35, 't', 2, 2, 'X'), cell(0.35, 'u', 4, 2, 'X'), H(0.5, 't', 2.4, row=2), H(0.5, 'u', 2.4, row=4)], gap=1.0)
c.L("Three slips to check. E uses D, not C. F is a number, G is the value inside. And for add, H is the second register, not the constant.", "*E* uses D · *F* number, *G* value · add: *H* = register",
    [H(0.18, 't', 2, row=5), H(0.4, 't', 1.6, row=6), H(0.55, 'u', 1.6, row=1), H(0.75, 'u', 2.4, row=2)], ('Traps', 'Check these three', 4), 0.8)
c.L("And what's A for an add? It has no constant, but the wire still carries bits. Take r d times two thousand forty-eight, plus thirty-two. For add eight, eight, ten: sixteen thousand, four hundred sixteen.", "add: A = rd × 2048 + 32 = *16416*",
    [C(), T(0.1, 'a', 'add $8, $8, $10', 960, 420, 90, None, font='ui'), T(0.45, 'b', 'A = rd × 2048 + shamt × 64 + funct', 960, 590, 60, 'dim', font='ui'), T(0.75, 'd', '8 × 2048 + 32 = 16416', 960, 770, 90, 'key', font='ui')], ('Special case', 'Wire A for R-type', 1))

# ================================================================ 8 control
c = Ch(8, 'Control and timing', 'Next: performance', bot=False)
HD = ['', 'RegDst', 'ALUSrc', 'MemToReg', 'RegWrite', 'MemRead', 'MemWrite', 'Branch', 'ALUop']
ROWS = {'R-type': '1 0 0 1 0 0 0 10', 'lw': '0 1 1 1 1 0 0 00', 'sw': 'X 1 X 0 0 1 0 00', 'beq': 'X 0 X 0 0 0 1 01'}
NM = list(ROWS); V = {k: v.split() for k, v in ROWS.items()}
def colset(f, col): return [cell(f + i * 0.03, 't', i + 1, col, V[n][col - 1]) for i, n in enumerate(NM)]
c.L("The control unit reads the opcode, and sets every switch. You never have to memorize this table. You build each row by asking questions.", "Build the control table with *questions*",
    [tab(0, 't', [HD] + [[n] + [''] * 8 for n in NM], 110, 340, [180] + [190] * 8, 108, 35, 0.15, 48)], ('Topic 6', 'The control unit', 0))
c.L("Do we write r d? Only R-type. Is the second A L U input a constant? Yes for l w and s w.", "*RegDst*: rd?  *ALUSrc*: constant?", colset(0.25, 1) + colset(0.75, 2))
c.L("Does the written value come from memory? Only l w. Do we write a register at all? R-type and l w.", "*MemToReg*: from memory?  *RegWrite*: write at all?", colset(0.35, 3) + colset(0.8, 4))
c.L("Do we read memory? l w. Write memory? s w. Is it a branch? beq.", "*MemRead*, *MemWrite*, *Branch*", colset(0.25, 5) + colset(0.55, 6) + colset(0.85, 7))
c.L("And the X's? Store word and beq write no register. So which register, and which value, simply doesn't matter.", "RegWrite = 0, so RegDst and MemToReg are *X*",
    [H(0.1, 't', 3, row=3, col=1), H(0.1, 't', 3, row=3, col=3), H(0.25, 't', 3, row=4, col=1), H(0.25, 't', 3, row=4, col=3)], gap=0.9)
c.L("Last column: A L U op. Zero zero means add, for the address. Zero one means subtract, for beq. One zero means: go look at funct.", "ALUop *00* add · *01* subtract · *10* look at funct", [cell(0.25, 't', 2, 8, '00'), cell(0.28, 't', 3, 8, '00'), cell(0.55, 't', 4, 8, '01'), cell(0.85, 't', 1, 8, '10')], gap=0.9)
c.L("Then the A L U control turns that into four bits. When A L U op is zero zero or zero one, funct is X. You only look at funct for R-type.", "funct matters only when ALUop = *10*",
    [C(), tab(0.02, 'a', [['Instruction', 'ALUop', 'funct', 'ALU control', 'does'], ['lw, sw', '00', 'X', '0010', 'add'], ['beq', '01', 'X', '0110', 'subtract'], ['add', '10', '100000', '0010', 'add'], ['sub', '10', '100010', '0110', 'subtract'], ['and', '10', '100100', '0000', 'AND'], ['or', '10', '100101', '0001', 'OR'], ['slt', '10', '101010', '0111', 'set less than']], 190, 290, [320, 220, 320, 340, 340], 78, 40, 0.15), H(0.45, 'a', 2.4, row=1, col=2), H(0.5, 'a', 2.4, row=2, col=2)], ('Topic 6', 'ALU control', 1))
c.L("One warning. The slide prints the funct of sub with a typo. The right one is one zero zero, zero one zero.", "sub funct = *100010* (the slide has a typo)", [H(0.2, 'a', 3.4, row=4)], gap=0.9)
c.L("Timing. Add up only the parts an instruction uses. Memory takes two, registers one, the A L U two, data memory two, and writing back one.", "Add up only the parts it *uses*",
    [C(), tab(0.1, 'p', [['Inst. mem', 'Reg read', 'ALU', 'Data mem', 'Reg write'], ['2 ns', '1 ns', '2 ns', '2 ns', '1 ns']], 210, 320, [300] * 5, 92, 42, 0.2)], ('Topic 6', 'Single-cycle timing', 2))
c.L("R-type skips data memory: six. Load word uses everything: eight. Store word doesn't write back: seven. beq stops after the A L U: five.", "R-type 6 · lw *8* · sw 7 · beq 5 ns",
    [box(0.05, 'q1', 210, 600, 330, 150, 'R-type', '6 ns', 0, 64), box(0.3, 'q2', 600, 600, 330, 150, 'lw', '8 ns', 3, 64), box(0.55, 'q3', 990, 600, 330, 150, 'sw', '7 ns', 1, 64), box(0.8, 'q4', 1380, 600, 330, 150, 'beq', '5 ns', 2, 64)])
c.L("The clock must fit the slowest one. So the cycle is eight nanoseconds, for everybody. Even a beq waits the full eight.", "Clock cycle = slowest = *8 ns*, for all",
    [H(0.2, 'q2', 3), T(0.45, 'z', 'clock cycle = 8 ns', 960, 890, 76, 'key')])

# ================================================================ 9 performance
c = Ch(9, 'Performance', 'Next: your exam plan')
c.L("Performance comes down to one formula. Time equals instructions, times C P I, times cycle time. Or simply: cycles divided by frequency.", "time = instructions × CPI × cycle time",
    [T(0.2, 'f', 'time = instructions × CPI × cycle time', 960, 470, 78), T(0.75, 'g', 'time = cycles ÷ frequency', 960, 660, 78, 'key'), B(0, 'wave')], ('Topic 7', 'CPU time', 0), 0.8)
c.L("Question one from the sheet. Machine A takes ten seconds at four hundred megahertz. B must take six seconds, but needs one point two times the cycles.", "A: *10 s* at *400 MHz*.  B: *6 s*, *1.2×* cycles",
    [C(), box(0.1, 'a', 200, 320, 640, 130, 'Machine A', '10 s at 400 MHz', 0, 56), box(0.5, 'b', 960, 320, 660, 130, 'Machine B', '6 s, 1.2 × cycles', 1, 56)], ('Worked example', 'Find the clock', 3))
c.L("Go through the cycles. Ten times four hundred million is four thousand million. Times one point two: four thousand eight hundred million. Divide by six seconds: eight hundred megahertz.", "4000 M, then 4800 M, then ÷ 6 s = *800 MHz*",
    [T(0.12, 'x', 'A:  10 × 400 M = 4000 M cycles', 220, 580, 58, None, 'left', 'ui'), T(0.42, 'y', 'B:  × 1.2 = 4800 M cycles', 220, 700, 58, None, 'left', 'ui'), T(0.75, 'z', '4800 M ÷ 6 s = *800 MHz*', 220, 830, 66, None, 'left', 'ui'), B(0.9, 'cheer')], gap=0.9)
c.L("Comparing machines? Work out the time for one instruction: C P I times cycle time. A is two times ten: twenty nanoseconds. B is one point two times twenty: twenty-four.", "Time per instruction = *CPI × cycle time*",
    [C(), tab(0.1, 't', [['', 'CPI', 'cycle', 'per instruction'], ['A', '2.0', '10 ns', ''], ['B', '1.2', '20 ns', '']], 260, 360, [200, 300, 340, 520], 120, 54, 0.3), cell(0.65, 't', 1, 3, '20 ns'), cell(0.92, 't', 2, 3, '24 ns')], ('Topic 7', 'Which is faster?', 1))
c.L("Smaller is faster. So A wins, by twenty-four over twenty: one point two times. And a ratio has no unit.", "A is faster: 24 ÷ 20 = *1.2×*", [H(0.05, 't', 2.4, row=1), T(0.5, 'r', '24 ÷ 20 = *1.2 ×*', 860, 840, 80, None, font='ui'), B(0.8, 'nod', '1.2')], gap=0.9)
c.L("Average C P I is total cycles over total instructions. Two of class A, one B, two C, at one, two, and three cycles. That's ten cycles, over five instructions: two.", "average CPI = 10 cycles ÷ 5 = *2.0*",
    [C(), tab(0.3, 't', [['Class', 'count', 'cycles each', 'total'], ['A', '2', '1', '2'], ['B', '1', '2', '2'], ['C', '2', '3', '6']], 260, 320, [260, 300, 420, 340], 100, 50, 0.3), T(0.8, 'r', '10 ÷ 5 = *2.0*', 920, 860, 80, None, font='ui')], ('Topic 7', 'Average CPI', 2))
c.L("Amdahl's law. You speed up one part, and the rest stays the same. A program takes a hundred seconds, and eighty of them are multiply. We want it four times faster.", "Amdahl: only *part* of the time shrinks",
    [C(), box(0.35, 'a', 260, 340, 1000, 150, 'multiply', '80 s', 2, 64), box(0.35, 'b', 1270, 340, 250, 150, 'the rest', '20 s', 0, 64), T(0.85, 'q', '4 × faster  =  25 s in total', 890, 610, 64, None)], ('Topic 7', "Amdahl's law", 3))
c.L("Four times faster means twenty-five seconds. Twenty of those don't change. That leaves five for multiply. Eighty over five: sixteen times faster.", "25 − 20 = 5.  80 ÷ 5 = *16×*",
    [T(0.4, 'x', '25 − 20 = 5 s for multiply', 890, 730, 60, None, font='ui'), T(0.8, 'y', '80 ÷ 5 = *16 ×*', 890, 860, 84, None, font='ui'), H(0.25, 'b', 2), S(0.6, 'a', value='5 s'), B(0.9, 'wow', 'x16')])
c.L("Could it be five times faster? That needs twenty seconds, and the rest already takes twenty. Nothing is left for multiply. So it's impossible, and that sentence is your answer.", "5× needs 20 s: *impossible*",
    [R(0, 'x', 'y'), S(0.15, 'q', text='5 × faster  =  20 s in total'), H(0.35, 'b', 2.4), T(0.6, 'x2', '20 − 20 = 0 s  ·  impossible', 890, 770, 72, 4), B(0.6, 'worried', '0')], gap=0.9)
c.L("And here's the slip that costs you the most: units. You've written thirty nanoseconds for thirty seconds. Check the unit on the last line of every answer.", "Check the *unit* on every last line",
    [C(), box(0.35, 'w', 260, 440, 600, 220, 'wrong', '30 ns', 4, 100), box(0.6, 'r', 1000, 440, 600, 220, 'right', '30 s', 3, 100), T(0.75, 'n', '1 s = 1000 ms = 1,000,000 µs = 10^9 ns', 930, 800, 50, 'dim', font='ui'), B(0.3, 'worried', 'ns?', 3)], ('Trap', 'Units', 4))

# ================================================================ 10 plan
c = Ch(10, 'You are ready', 'Sleep well. Good luck!')
c.L("Now your plan for the exam room. First, read every question, and mark which topic of your cheatsheet it belongs to.", "1. Read it all, match each question to a *topic*",
    [T(0.35, 'a', '1   Match each question to a cheatsheet topic', 200, 390, 54, None, 'left'), B(0, 'wave')], ('Exam plan', 'In the room', 0))
c.L("Second, start with the ones that are pure steps: decoding, the A to K table, control signals. Those are safe points.", "2. *Safe points* first",
    [T(0.1, 'b', '2   Safe points first: decode, A–K, control', 200, 510, 54, None, 'left'), B(0.7, 'point', None, 2, [700, 500])])
c.L("Third, show every step. A wrong last line with right steps can still earn marks. And if you assume something, write it down.", "3. Show every *step*, write your *assumptions*",
    [T(0.05, 'd', '3   Show every step and every assumption', 200, 630, 54, None, 'left')])
c.L("Fourth, keep the last ten minutes for checking.", "4. Keep *10 minutes* to check", [T(0.1, 'e', '4   Keep 10 minutes to check', 200, 750, 54, None, 'left'), B(0.6, 'nod', '10')], gap=0.9)
c.L("Check what? These. Branches count from P C plus four. Hex one four is twenty. Negative hex needs its plus one.", "PC + 4 · 0x14 = 20 · flip *+ 1*",
    [C(), tab(0.02, 't', [['Code checks'], ['branch: from PC + 4'], ['0x14 is 20'], ['negative hex: + 1'], ['strings: no shift'], ['answer is in $v0']], 130, 320, [720], 92, 46, 0.5), H(0.2, 't', 1.6, row=1), H(0.5, 't', 1.4, row=2), H(0.8, 't', 1.6, row=3)], ('Checklist', 'Your last look', 4))
c.L("Strings don't shift. The answer goes in v zero. E uses D. For beq, A L U source is zero. And the unit on the last line.", "Strings · $v0 · E from D · beq ALUSrc = 0 · *units*",
    [tab(0.3, 'u', [['Processor checks'], ['E uses D, not C'], ['F number, G value'], ['beq: ALUSrc = 0'], ['add: H = register'], ['unit on the last line']], 890, 320, [720], 92, 46, 0.25), H(0.02, 't', 1.4, row=4), H(0.2, 't', 1.4, row=5), H(0.45, 'u', 1.4, row=1), H(0.65, 'u', 1.6, row=3), H(0.9, 'u', 2, row=5)], gap=1.0)
c.L("You've done this. You decoded the programs. You filled the A to K table with every wire correct. You got the control signals right the first time.", "You already did *all of this*",
    [C(), box(0.12, 'a', 180, 420, 460, 200, None, 'decoded', 0, 64), box(0.4, 'b', 730, 420, 460, 200, None, 'A–K: 11 / 11', 1, 58), box(0.75, 'd', 1280, 420, 460, 200, None, 'control', 3, 64), B(0.8, 'cheer', None, 3)], ('One last thing', 'You know this', 3))
c.L("So follow the steps, watch the traps, and check your units. Now get some sleep. You're ready.", "Follow the steps. *You're ready.*", [T(0.7, 'z', "You're ready.", 960, 820, 110, 'key'), B(0.7, 'cheer', None, 4)])

if __name__ == '__main__':
    tot = 0
    for c in CH:
        w = sum(len(l['say'].split()) for l in c.d['lines']); tot += w
        ids = set()
        for l in c.d['lines']:
            for f, v, a in l['do']:
                if v == 'add': ids.add(a['id'])
        json.dump(c.d, open(OUT / f"{c.d['id']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(c.d['id'], c.d['title'], len(c.d['lines']), 'lines', w, 'words')
    print('total', tot)
