import json
p='content/extra/ca.json'
e=json.load(open(p))
C=lambda s:{"code":{"text":s}}
t={
"id":"U4b","after":"U4","part":"MIPS course (start here)",
"title":"Lesson 4b: register groups and the calling convention ($t, $s, $a, $v, $ra, $sp)",
"nutshell":"MIPS has **32 registers** because each register field in an instruction is **5 bits** (2⁵ = 32). The names are a **software convention**: **$a0–$a3** carry arguments, **$v0–$v1** return results, **$t0–$t9** are scratch (the called function may destroy them), **$s0–$s7** are saved (the called function must give them back unchanged), **$ra** holds the return address and **$sp** the stack. `lw $t0, 4($s0)` loads the word at address **$s0 + 4**: the register in brackets is a **pointer**, and 4 is bytes (one word).",
"objectives":[
"Explain why MIPS has exactly 32 registers (5-bit register fields)",
"Name the register group for an argument, a result, a temporary and a value kept across a call",
"State the difference between caller-saved ($t) and callee-saved ($s) registers",
"Write a procedure that calls another and saves $ra, $s and any needed $a on the stack",
"Read lw/sw lines: base register, byte offset, alignment"],
"explain":[
{"h":"Why exactly 32 registers? (hardware)"},
"An R-type instruction has three register fields, **rs, rt, rd**, each **5 bits**: 2⁵ = **32** registers, numbered 0–31. More registers would need more bits per field, but the instruction is only 32 bits wide, and a bigger register file is also slower (*smaller is faster*).",
C("R-type:  | op 6 | rs 5 | rt 5 | rd 5 | shamt 5 | funct 6 |   = 32 bits"),
{"h":"Why $t0–$t9, $s0–$s7, $a0–$a3? (convention)"},
"The **hardware only sees numbers 0–31** (except $zero, which is wired to 0, and $ra, which `jal` writes). The groups are an agreement so that code written by different people can call each other. The sizes are a budget: most procedures take 4 or fewer arguments, so 4 argument registers; the rest go on the stack.",
{"table":{"head":["Number","Name","Count","Use"],"rows":[
["0","$zero","1","constant 0, writes ignored"],
["1","$at","1","reserved for the assembler"],
["2–3","$v0–$v1","2","return values (and syscall number in $v0)"],
["4–7","$a0–$a3","4","first four arguments"],
["8–15","$t0–$t7","8","temporaries"],
["16–23","$s0–$s7","8","saved registers"],
["24–25","$t8–$t9","2","more temporaries (so $t0–$t9 is 10 registers)"],
["26–27","$k0–$k1","2","reserved for the operating system"],
["28","$gp","1","global pointer"],
["29","$sp","1","stack pointer"],
["30","$fp","1","frame pointer"],
["31","$ra","1","return address (written by jal)"]]}},
"The number after the letter is only an **index**: $t0 and $t1 are two different boxes. $t0 is also register **8**.",
{"h":"The real difference: who protects the value across a call?"},
{"table":{"head":["Registers","Rule","In plain words"],"rows":[
["$t0–$t9","**caller-saved**","The called procedure may overwrite them. If the caller needs a value after the call, the **caller** saves it."],
["$s0–$s7","**callee-saved**","The called procedure must return them **unchanged**. If it uses one, it saves it on the stack first and restores it before `jr $ra`."],
["$a0–$a3","not preserved","carry arguments in; the callee may overwrite them"],
["$v0–$v1","not preserved","carry results out"],
["$ra","you must save it","`jal` overwrites it, so any procedure that calls another saves $ra first"],
["$sp","preserved","must have the same value on return as on entry"]]}},
{"note":"Rule of thumb: a value that **must survive a jal** goes in **$s** (and you save the old $s on entry). A value used only between two instructions goes in **$t**. A leaf procedure (calls nobody) that uses only $a, $v and $t needs **no stack frame** at all."},
{"h":"lw in detail: lw $t0, 0($s0) and lw $t1, 4($s0)"},
"`lw $t0, 0($s0)`: **address = $s0 + 0**; read the **4 bytes** there; write them into $t0. $s0 is a **pointer**: it holds *where* the data is, not the data. The second line is identical with offset **4**, so it loads the **next word** because a word is 4 bytes and memory is numbered by byte.",
{"table":{"head":["Address (if $s0 = 1000)","Word","Instruction"],"rows":[
["1000–1003","word 0","lw $t0, 0($s0)"],
["1004–1007","word 1","lw $t1, 4($s0)"],
["1008–1011","word 2","lw $t2, 8($s0)"]]}},
"Two facts: the address must be a **multiple of 4** (aligned) or the CPU raises an address error; and **$s0 does not change**, only the destination register does. `sw` is the mirror image: `sw $t0, 0($s0)` copies $t0 into memory."
],
"example":[
"**C:** `int sq(int x){return x*x;}  int sumSq(int a,int b){return sq(a)+sq(b);}`",
"**Plan.** sumSq calls sq twice, so it must (1) save **$ra** (the first jal overwrites it), (2) keep sq(a) alive across the second call → put it in **$s0**, so it must save the caller's $s0, (3) keep **b** alive across the first call, but $a1 is not preserved → save it on the stack itself.",
C("sq:\n    mult $a0, $a0         # x * x\n    mflo $v0              # result in $v0\n    jr   $ra              # leaf: no stack frame needed\n\nsumSq:                    # a in $a0, b in $a1\n    addi $sp, $sp, -12    # 3 words of stack\n    sw   $ra, 8($sp)      # jal will overwrite $ra\n    sw   $s0, 4($sp)      # I use $s0, so I save it\n    sw   $a1, 0($sp)      # $a1 is not preserved: save b\n    jal  sq               # sq(a), a already in $a0\n    move $s0, $v0         # keep sq(a) in a saved register\n    lw   $a0, 0($sp)      # reload b as the argument\n    jal  sq               # sq(b)\n    add  $v0, $s0, $v0    # sq(a) + sq(b)\n    lw   $s0, 4($sp)      # restore the caller's $s0\n    lw   $ra, 8($sp)      # restore return address\n    addi $sp, $sp, 12     # free the frame\n    jr   $ra"),
"If sumSq had kept sq(a) in **$t0**, the second `jal sq` would be allowed to destroy it. If b had been in **$s1**, sumSq would still have to save and restore $s1, but it would not need to save b separately, because sq must give $s1 back unchanged."
],
"exercises":[
{"q":"Why does MIPS have 32 registers and not 64? Use the R-type format in your answer.","hint":["Count the bits in the register fields, then in the whole instruction."],
"a":["Each register field (rs, rt, rd) is **5 bits**, so 2⁵ = **32** registers.","With 64 registers each field would need **6 bits**. Three fields would grow by 3 bits, so op (6) + 3×6 + shamt (5) + funct (6) = 35 bits: it no longer fits in a 32-bit instruction without shrinking another field. A bigger register file is also slower."]},
{"q":"Which register do you use for: (a) the 3rd argument of a procedure, (b) the result of a procedure, (c) a loop counter that must survive a `jal`, (d) a value used only by the next instruction, (e) the address to return to?","a":["(a) **$a2**   (b) **$v0**   (c) **$s0–$s7** (callee-saved, survives the call)   (d) **$t0–$t9**   (e) **$ra**."]},
{"q":"Is this safe? Explain.\n  li  $t0, 5\n  jal foo\n  add $t1, $t0, $t0     # expects $t0 = 5","hint":["Who is allowed to change $t registers during foo?"],
"a":["**Not safe.** $t registers are **caller-saved**: foo may overwrite $t0. The caller must either save $t0 on the stack before `jal foo` and reload it after, or keep the 5 in **$s0** (then foo must preserve it)."]},
{"q":"A procedure uses $s0 and $s1 and calls another procedure. How many bytes of stack does it need, and which three registers does it save?","a":["It saves **$ra, $s0, $s1** = 3 words = **12 bytes**: `addi $sp, $sp, -12`, three `sw`, and the mirror `lw` + `addi $sp, $sp, 12` before `jr $ra`."]},
{"q":"$s0 = 2000 and the memory word at address 2008 contains 42. (a) Which line loads 42 into $t3? (b) Which line loads A[3] if $s0 holds the base of int A[]? (c) What happens with `lw $t0, 6($s0)`?","a":["(a) `lw $t3, 8($s0)`: address 2000 + 8 = 2008.","(b) `lw $t0, 12($s0)`: offset = 4 × 3.","(c) address 2006 is **not a multiple of 4** → **address error** (misaligned word)."]},
{"q":"Write int triple(int x){ return 3*x; } in MIPS (x in $a0).","hint":["Leaf procedure: no stack frame needed.","3x = 2x + x."],
"a":[C("triple:\n    sll $t0, $a0, 1      # 2x\n    add $v0, $t0, $a0    # 2x + x\n    jr  $ra"),"It calls nobody and uses only $a0, $t0, $v0, so it needs no stack."]}
],
"cards":[
["Why does MIPS have 32 registers?","Register fields are **5 bits** (2⁵ = 32) in a 32-bit instruction."],
["Which registers carry the first four arguments?","**$a0–$a3** (registers 4–7); more go on the stack."],
["Which registers carry the result?","**$v0–$v1** (registers 2–3)."],
["$t registers: who must save them across a call?","The **caller** (they are caller-saved; the callee may overwrite them)."],
["$s registers: who must save them across a call?","The **callee** (it must return them unchanged: save on entry, restore on exit)."],
["What does jal do to $ra?","Writes **PC + 4** into $ra, so the callee can return with `jr $ra`."],
["Why must a procedure that calls another save $ra?","The inner `jal` **overwrites $ra**, losing its own return address."],
["Which register numbers are $t0–$t7, $s0–$s7, $a0–$a3?","**8–15, 16–23, 4–7**."],
["lw $t0, 4($s0): what is the address?","**$s0 + 4** (offset in bytes). $s0 is unchanged."],
["Why is the offset between consecutive words 4?","A word is **4 bytes** and memory is addressed **by byte**."],
["What happens with lw at an address that is not a multiple of 4?","A **misaligned access**: address error."],
["A procedure that calls nobody and uses only $a, $v, $t: does it need a stack frame?","**No** (a leaf procedure just does `jr $ra`)."]],
"pairs":[["$a0–$a3","arguments"],["$v0–$v1","results"],["$t0–$t9","caller-saved temporaries"],["$s0–$s7","callee-saved, survive calls"],["$ra","return address (written by jal)"],["$sp","top of the stack"],["$zero","always 0"]],
"mistakes":[
"Keeping a value in a **$t** register across a `jal` and expecting it to survive.",
"Forgetting to save **$ra** in a procedure that itself calls another one (infinite loop or wrong return).",
"Using an **$s** register without saving and restoring it: the caller's value is destroyed.",
"Thinking `$t0` means 'register 0': the number is only an index; $t0 is register **8**.",
"Using offset 1 for the next word: it is **4**, and `lw` needs an **aligned** address."],
"visual":[
{"blocks":{"w":620,"h":150,"cap":"A call: arguments in $a, result in $v, return address in $ra, saved registers on the stack.","nodes":[
{"id":"caller","label":"Caller","x":10,"y":40,"w":90,"h":50,"hi":1},
{"id":"callee","label":"Callee","x":260,"y":40,"w":90,"h":50},
{"id":"stack","label":"Stack ($sp)","x":490,"y":40,"w":110,"h":50}],
"wires":[["caller","callee","$a0–$a3, jal ($ra)"],["callee","stack","save $ra, $s"]]}},
{"table":{"head":["Group","Across a call","Who saves"],"rows":[["$t0–$t9","may change","caller"],["$s0–$s7","unchanged","callee"],["$a0–$a3, $v0–$v1","not preserved","nobody (they carry data)"],["$ra","overwritten by jal","callee, if it calls another"]]}}],
"real":"Real compilers follow exactly this convention (MIPS o32). It is why a library compiled years ago can still be called by your code: both sides agree on which registers are scratch and which are kept."
}
nt=e['newTopics']
nt[:]=[x for x in nt if x['id']!='U4b']+[t]
e['prereq']['U4b']=['U1','U4']
json.dump(e,open(p,'w'),ensure_ascii=False,indent=1)
print('ok',len(nt))
