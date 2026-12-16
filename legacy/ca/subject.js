window.SUBJECT = {
  key:"cag",examDate:"2026-12-23",
  binary:true,
  homeTitle:"Computer Architecture",
  homeSub:"One topic per screen, in course order: number systems, Boolean algebra, simplification, combinational circuits, then MIPS and the processor datapath. Follow the study plan, read the worked example, do the exercises, then mark the topic as studied so it comes back for review.",
  parts:[{name:"Foundations"},{name:"Number systems"},{name:"Boolean algebra and gates"},{name:"Simplification"},{name:"Combinational circuits"},{name:"Part 1 course (review)"},{name:"MIPS course (start here)"},{name:"MIPS assembly"},{name:"Processor course"},{name:"Processor: ISA and datapath"},{name:"Exercise sheets"}],
  tools:[{id:"tool-base",name:"Base converter",build:window.toolBase},{id:"tool-signed",name:"Signed numbers",build:window.toolSigned},{id:"tool-kmap",name:"K-map solver",build:window.toolKmap},{id:"tool-mips",name:"MIPS encoder",build:window.toolMips},{id:"tool-mtrace",name:"MIPS stepper",build:window.toolMipsTrace},{id:"tool-dpath",name:"Datapath tracer",build:window.toolDpath}],
  toolLinks:{dpath:["tool-dpath","Open the datapath tracer: run your own code through A–K"],mtrace:["tool-mtrace","Open the MIPS stepper: paste code and step through it"],base:["tool-base","Convert your own numbers"],signed:["tool-signed","Try your own signed numbers"],kmap:["tool-kmap","Check your own K-map"],mips:["tool-mips","Encode your own instruction"]},
  prereq:{
    I2:["I1"],N1:["I1"],N2:["N1"],N3:["N2"],N4:["N2"],N5:["N4"],N6:["N5"],N7:["N5","N2"],N8:["N1"],
    B1:["N1"],B2:["B1"],B3:["B2"],G1:["B1"],G2:["G1","B2"],
    K1:["B2"],K2:["B3"],K3:["K2"],K4:["K3"],
    A1:["K2","G1"],A2:["A1","N6"],M1:["A1","B3"],M2:["M1"],M3:["G1"],
    P1:["I2"],P2:["P1","N1"],P3:["P2","N5"],P4:["P3"],P5:["P4"],P6:["P3","N3"],P7:["P6","P5"],D1:["P1"],D2:["D1","P2"],D3:["D1","P6"],D4:["P6","D2"],D5:["D4"],
    X1:["K3","G2"],X2:["K4","M2","A2"],X3:["U9","P7"],U0:[],W1:["N5"],W2:["B2"],W3:["G1"],W4:["K2"],W5:["A1"],W6:["M2"],U1:["U0"],U2:["U1"],U3:["U2"],U4:["U2"],U5:["U4"],U6:["U5"],U7:["U3"],U8:["U7","U6"],U9:["U6","U8"],U10:["U3","U6"],V1:["U7"],V2:["V1","U7"],V3:["V2"],V4:["V3"],V5:["U6"],V6:["V4","V5"]
  },
  instr:"You are a sharp, direct tutor for a first-year computer science student in a Computer Architecture course (number systems and codes, Boolean algebra, logic gates, K-maps, combinational circuits, MSI components, MIPS assembly and instruction encoding). Use the lecturer's notation: A' for NOT A, · for AND, + for OR, ⊕ for XOR, Σm(...) and ΠM(...), MIPS registers like $s0 and $t0. Answer in plain text only: no markdown symbols (no #, *, backticks) and no LaTeX. Use short paragraphs and number steps as 1) 2) 3). Be concise, under 170 words, unless the student asks for more. Show binary arithmetic column by column when it helps. If you pose a practice question, do not include its answer in the same message. If the student shares their own work and it has a mistake, say exactly where it goes wrong and why.",
  exams:[
    {id:"caA",title:"Mock exam A: number systems and logic design",minutes:60,source:"made from lecture material, not a real past paper",questions:[
      {topic:"N2",points:1,q:"Convert 45.375 to binary and to hexadecimal.",a:["45 = 101101₂ (32 + 8 + 4 + 1), 0.375 = 0.011₂ (0.25 + 0.125).","**101101.011₂ = 2D.6₁₆** (0010 1101 . 0110)."]},
      {topic:"N5 N6",points:1.5,q:"In 8-bit 2s complement: (a) write −45; (b) compute 100 + 50 and say whether it overflows.",a:["(a) 45 = 00101101 → invert 11010010 → +1: **11010011**.","(b) 01100100 + 00110010 = 10010110, which reads as −106. Two positives gave a negative: **overflow** (150 > 127)."]},
      {topic:"N7",points:1,q:"Store −0.375 with a 1-bit sign, 5-bit normalised mantissa and 4-bit 2s-complement exponent.",a:["0.375 = 0.011₂ = 0.11 × 2⁻¹. Sign 1, mantissa 11000, exponent −1 = 1111.","**1 11000 1111**."]},
      {topic:"B2",points:1,q:"Prove (A + B)(A + C) = A + BC using the laws, naming each one.",a:["(A + B)(A + C) = AA + AC + AB + BC (distributive) = A + AC + AB + BC (idempotency) = A(1 + C + B) + BC (distributive) = A·1 + BC (one element) = **A + BC** (identity)."]},
      {topic:"B3",points:1,q:"F(x, y, z) = x'y + xz'. Write F as Σm(…) and as ΠM(…).",a:["x'y covers m₂, m₃; xz' covers m₄, m₆.","**F = Σm(2, 3, 4, 6) = ΠM(0, 1, 5, 7)**."]},
      {topic:"K3 K4",points:2,q:"Find the minimal SOP of F(A,B,C,D) = Σm(0, 1, 2, 5, 8, 9, 10) + d(13), and list its essential prime implicants.",a:[{kmap:{vars:["A","B","C","D"],ones:[0,1,2,5,8,9,10],dc:[13],groups:[{cells:[0,2,8,10],label:"B'·D'"},{cells:[1,5,9,13],label:"C'·D (uses X at m13)"}]}},"The prime implicants are B'D', C'D and B'C'. B'D' and C'D already cover every 1, so B'C' is not needed.","**F = B'D' + C'D**; both are essential (m₂ and m₅ each lie in only one prime implicant)."]},
      {topic:"G2",points:1,q:"Implement F = A·B + C' using only 2-input NAND gates. How many gates?",a:["F = NAND(NAND(A, B), C) because ((AB)'·C)' = AB + C'.","**2 NAND gates** (C' comes for free because the second NAND inverts C)."]},
      {topic:"M2",points:1.5,q:"Implement F(A,B,C) = Σm(0, 3, 4, 7) with a 4:1 multiplexer, using A and B as the select lines.",a:["AB = 00: rows m₀, m₁ → F = 1, 0 → **C'**. AB = 01: m₂, m₃ → 0, 1 → **C**. AB = 10: m₄, m₅ → 1, 0 → **C'**. AB = 11: m₆, m₇ → 0, 1 → **C**.","So I₀ = C', I₁ = C, I₂ = C', I₃ = C (in fact F = (B ⊕ C)', and A does not matter)."]}
    ]},
    {id:"caB",title:"Mock exam B: combinational circuits and MIPS",minutes:60,source:"made from lecture material, not a real past paper",questions:[
      {topic:"A1",points:1,q:"Give S and C of a full adder for X = 1, Y = 0, Z = 1, and write C in the form that uses one XOR.",a:["1 + 0 + 1 = 10₂: **S = 0, C = 1**.","C = XY + (X ⊕ Y)Z = 0 + 1·1 = 1."]},
      {topic:"A2",points:1,q:"In the lecture's delay model (every gate t), when are S₈ and C₉ ready in an 8-bit ripple-carry adder?",a:["Sₙ = 2n·t and Cₙ₊₁ = (2n + 1)·t: **S₈ = 16t, C₉ = 17t**."]},
      {topic:"M1",points:1,q:"Implement F(x, y, z) = Σm(1, 2, 3, 5, 6, 7) with a 3×8 decoder and one gate, using the gate with the fewest inputs.",a:["F is 0 only on m₀ and m₄, so F = (m₀ + m₄)': **a 2-input NOR** on decoder outputs 0 and 4 (instead of a 6-input OR)."]},
      {topic:"P3",points:1,q:"Translate f = (g − h) + 4·i into MIPS, with f, g, h, i in $s0–$s3.",a:[{code:{text:"sub $t0, $s1, $s2     # g - h\nsll $t1, $s3, 2       # 4 * i\nadd $s0, $t0, $t1     # f"}}]},
      {topic:"P4",points:1.5,q:"Translate A[5] = A[2] + A[i] with the base of A in $s3 and i in $s4.",a:[{code:{text:"lw  $t0, 8($s3)       # A[2]\nsll $t1, $s4, 2       # i * 4\nadd $t1, $s3, $t1     # &A[i]\nlw  $t2, 0($t1)       # A[i]\nadd $t0, $t0, $t2\nsw  $t0, 20($s3)      # A[5]"}}]},
      {topic:"P5",points:1.5,q:"Translate: while (i < 10) { s = s + i; i = i + 1; } with i in $s0, s in $s1. Use slt.",a:[{code:{text:"Loop: slti $t0, $s0, 10     # t0 = (i < 10)\n      beq  $t0, $zero, Exit\n      add  $s1, $s1, $s0\n      addi $s0, $s0, 1\n      j    Loop\nExit:"}}]},
      {topic:"P6",points:1.5,q:"Encode sub $8, $9, $10 and sw $8, 16($29) in hex.",a:["sub: opcode 0, rs 9, rt 10, rd 8, shamt 0, funct 34 → 000000 01001 01010 01000 00000 100010 = **0x012A4022**.","sw: opcode 43, rs 29, rt 8, imm 16 → 101011 11101 01000 0000000000010000 = **0xAFA80010**."]},
      {topic:"P7",points:1.5,q:"A beq at address 0x400 branches to address 0x3F0. What is its immediate field? And which two instructions load 0xDEAD0001 into $t0?",a:["Target = PC + 4 + imm·4 → imm = (0x3F0 − 0x404)/4 = (−20)/4 = **−5**.",{code:{text:"lui $t0, 0xDEAD\nori $t0, $t0, 0x0001"}}]}
    ]}
  ]
};
