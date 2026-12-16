window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"L1", part:"Logic", title:"Statements and propositional logic",
  nutshell:"A **proposition** (statement) is a sentence that is definitely **True (T)** or **False (F)**. Questions, commands and sentences that depend on an unknown are not statements.",
  explain:[
    "Logic is a set of rules that help us reason about statements. **Propositional logic** studies how to join and modify statements to build more complicated ones. You use it when you design logic gates, write an {{if (condition)}} in C++ or Java, reason about networks, and in theoretical computer science.",
    "A **logic variable** is a letter like {{p, q, r}} that stands for a statement, so it takes the value T or F. We build bigger statements from variables with the connectives ¬ (not), ∧ (and), ∨ (or), → (implies), ↔ (if and only if). Each one has its own topic below.",
    {table:{head:["Sentence","Statement?","Why"],rows:[
      ["Nam can pass Linear Algebra","Yes","It is true or false once the facts are known"],
      ["x² ≥ 0 (x real)","Yes (T)","True for every real x"],
      ["1 + 1 = 5","Yes (F)","False, but still a statement"],
      ["What time is it?","No","A question has no truth value"],
      ["x + 1 = 5","No","Depends on x, so it is true for x = 4 and false otherwise"]
    ]}},
    "The last row can be repaired with a quantifier: **∃x, x + 1 = 5** is a statement (see topic L10)."
  ],
  example:[
    "Let p = \"It is raining\" and q = \"The match is cancelled\". Then \"If it is raining then the match is cancelled\" is the compound statement p → q, built from two logic variables and one connective."
  ],
  exercises:[
    {q:"Which of these are statements? (a) 7 is prime. (b) Close the door! (c) 2x = 10. (d) Every triangle has three sides. (e) Is it raining?",
     a:["(a) Yes, and it is T. (b) No, it is a command. (c) No, it depends on x. (d) Yes, and it is T. (e) No, it is a question."]},
    {q:"Turn the non-statement x + 1 = 5 into a statement in two different ways.",
     a:["Plug in a value: \"4 + 1 = 5\" (T) or \"2 + 1 = 5\" (F).","Or add a quantifier: {{∃x, x + 1 = 5}} is T (take x = 4), while {{∀x, x + 1 = 5}} is F (take x = 1)."]}
  ]
},

{ id:"L2", part:"Logic", title:"Negation, conjunction, disjunction",
  nutshell:"**¬p** flips the value of p. **p ∧ q** (and) is true only when **both** are true. **p ∨ q** (or) is true when **at least one** is true.",
  explain:[
    "**Negation** ¬p (also written p̄) is the statement \"it is not the case that p\". If p = \"It's 10 pm now\" then ¬p = \"It's not 10 pm now\".",
    "**Conjunction** p ∧ q gets T only if p = T and q = T. In English it is \"and\".",
    "**Disjunction** p ∨ q gets T if p is T, or q is T, or both are T. It is false only when p = F and q = F.",
    {note:"Watch out: ∨ is the inclusive \"or\". In everyday speech \"tea or coffee\" often means one of them but not both. In logic, both true still gives T."},
    "A **truth table** lists every possible combination of values of the variables and the resulting value of the compound statement. With n variables you get 2ⁿ rows."
  ],
  example:[
    "p = \"It's winter now\", q = \"L is very handsome\". Then p ∧ q is \"It's winter now and L is very handsome\", and it is T only if both parts are T.",
    {tt:"p ∧ q"},{tt:"p ∨ q"},{tt:"¬p"}
  ],
  exercises:[
    {q:"p = \"It is raining\", q = \"I have an umbrella\". Write \"It is not raining or I have an umbrella\" in symbols and find its value when p = T and q = F.",
     a:["Symbols: {{¬p ∨ q}}.","With p = T: ¬p = F. With q = F: the disjunction is F ∨ F = **F**."]},
    {q:"For which values of p, q is ¬(p ∧ ¬q) true?",
     a:["p ∧ ¬q is T only when p = T and q = F. So ¬(p ∧ ¬q) is false only in that one row.",{tt:"¬(p ∧ ¬q)"},"True for (T,T), (F,T), (F,F)."]},
    {q:"How many rows does the truth table of p ∨ (q ∧ ¬r) have?",
     a:["Three variables, so 2³ = **8** rows."]}
  ]
},

{ id:"L3", part:"Logic", title:"Implication and biconditional",
  nutshell:"**p → q** is false in exactly one case: p is true and q is false (a broken promise). **p ↔ q** is true when p and q have the **same** value.",
  explain:[
    "Think of a promise: \"If you finish all homework, you can play video games.\" The promise is broken only when you finish the homework **and** are not allowed to play. If you did not finish, the promise was never tested, so the implication counts as true.",
    {table:{head:["p","q","p → q","p ↔ q"],rows:[["T","T","T","T"],["T","F","F","F"],["F","T","T","F"],["F","F","T","T"]]}},
    {h:"Ways to say p → q"},
    {ul:["If p, then q","p implies q","q whenever p","q follows from p","**p only if q**  (the arrow points toward the condition)","q is necessary for p, or p is sufficient for q","q unless ¬p"]},
    "**p ↔ q** reads \"p if and only if q\". It is the same as (p → q) ∧ (q → p): each one implies the other."
  ],
  example:[
    "\"Khoa can finish all homework if and only if he can play video games.\" This is p ↔ q with p = \"Khoa can finish all homework\" and q = \"he can play video games\". It is T when both hold or both fail, and F when exactly one holds."
  ],
  exercises:[
    {q:"Find the value of (2 > 3) → (1 = 1).",
     a:["2 > 3 is F and 1 = 1 is T. So the statement is F → T = **T** (a false hypothesis makes the implication true)."]},
    {q:"Write \"You can enter only if you have a ticket\" as an implication.",
     a:["Let p = \"you can enter\", q = \"you have a ticket\". \"p only if q\" is {{p → q}}. The arrow points from entering to having the ticket, not the other way round."]},
    {q:"When p = F and q = F, what are the values of p → q, q → p and p ↔ q?",
     a:["All three are **T**. In the first two the hypothesis is false, and in the third both sides have the same value."]},
    {q:"Rewrite \"q unless ¬p\" using only ¬, ∨ and check that it equals p → q.",
     a:["\"q unless ¬p\" means q ∨ ¬p.",{tt:"(q ∨ ¬p)",vs:"p → q"},"The two columns match in every row, so {{q ∨ ¬p ≡ p → q}}."]}
  ],
  tools:["tt"]
},

{ id:"L4", part:"Logic", title:"Truth tables and operator priority",
  nutshell:"A truth table shows the output of a statement for **every** input combination. Evaluate in this order: **¬ first, then ∧, ∨, →, and ↔ last.**",
  explain:[
    {table:{head:["Priority","Operation"],rows:[["1","Negation ¬"],["2","Conjunction ∧"],["3","Disjunction ∨"],["4","Implication →"],["5","Equivalence ↔"]]}},
    "When you are unsure, add brackets. Work from the innermost bracket or highest priority outward, and give each sub-statement its own column in the table.",
    "For \"→\" chains such as p → q → r, bracket explicitly. The usual reading is p → (q → r)."
  ],
  example:[
    "Slide example: p → ¬q ∨ r ↔ p ∧ ¬r. By priority this is (p → ((¬q) ∨ r)) ↔ (p ∧ (¬r)).",
    {tt:"p → ¬q ∨ r ↔ p ∧ ¬r"}
  ],
  exercises:[
    {q:"How many rows are needed for a truth table with 4 variables?",
     a:["2⁴ = **16** rows."]},
    {q:"Add brackets showing the priority in ¬p ∨ q ∧ r → s.",
     a:["¬ first, then ∧, then ∨, then →:","{{((¬p) ∨ (q ∧ r)) → s}}"]},
    {q:"Evaluate p ∨ q → ¬p ∧ q when p = T and q = F.",
     a:["Left side: T ∨ F = T. Right side: ¬p ∧ q = F ∧ F = F.","So T → F = **F**."]}
  ],
  tools:["tt"]
},

{ id:"L5", part:"Logic", title:"Boolean functions",
  nutshell:"A **Boolean function** takes n inputs (each T or F) and returns T or F. There are exactly **2^(2ⁿ)** different Boolean functions of n variables.",
  explain:[
    "Formally f : {T,F}ⁿ → {T,F}. Every statement with n variables defines one, for example f(p, q) = ¬p ∨ q.",
    "Counting: there are 2ⁿ input tuples (rows of the truth table), and each row can be given output T or F independently. That gives 2 × 2 × … × 2 (2ⁿ times) = 2^(2ⁿ) functions.",
    {ul:["n = 1: 2² = 4 functions","n = 2: 2⁴ = 16 functions","n = 3: 2⁸ = 256 functions"]},
    "In contrast, there are **infinitely many expressions** with n variables (¬¬p, ¬¬¬¬p, …). They are not all different functions: many expressions are equivalent and describe the same function."
  ],
  example:[
    "n = 1. A function is a choice of (f(T), f(F)). The four possibilities are (T,T) constant T, (T,F) the function p, (F,T) the function ¬p, (F,F) constant F.",
    "n = 2. The four rows (T,T), (T,F), (F,T), (F,F) each get T or F: 2·2·2·2 = 2⁴ = 16 functions."
  ],
  exercises:[
    {q:"How many Boolean functions of 3 variables are there?",
     a:["2^(2³) = 2⁸ = **256**."]},
    {q:"Of the 16 functions of two variables, how many return T on exactly one row of the truth table?",
     a:["Choose which of the 4 rows is T: **4** functions (those are the four \"minterms\" p∧q, p∧¬q, ¬p∧q, ¬p∧¬q)."]},
    {q:"Name the four functions of one variable p as expressions.",
     a:["(f(T), f(F)) = (T,T): {{p ∨ ¬p}}. (T,F): {{p}}. (F,T): {{¬p}}. (F,F): {{p ∧ ¬p}}."]}
  ]
},

{ id:"L6", part:"Logic", title:"Equivalence, tautology, De Morgan",
  nutshell:"Two statements are **equivalent (≡)** if they have the same value for every input. A **tautology** is a statement that is always true.",
  explain:[
    "To show A ≡ B, make a truth table and compare the two columns, or show that A ↔ B is a tautology.",
    {h:"Tautologies from the lecture"},
    {ul:["Double negation: p ↔ ¬¬p","Idempotent: p ∧ p ↔ p and p ∨ p ↔ p","Complementation: p ∧ ¬p ↔ F and p ∨ ¬p ↔ T","**De Morgan:** ¬(p ∧ q) ↔ ¬p ∨ ¬q and ¬(p ∨ q) ↔ ¬p ∧ ¬q"]},
    "De Morgan in words: negating an \"and\" turns it into an \"or\" of the negations, and the other way round.",
    {h:"Two more worth memorising (lecture homework)"},
    {ul:["Contrapositive: p → q ≡ ¬q → ¬p","Implication as disjunction: p → q ≡ ¬p ∨ q"]}
  ],
  example:[
    "Proof of the first De Morgan law by truth table: the columns for ¬(p ∧ q) and ¬p ∨ ¬q are identical.",
    {tt:"¬(p ∧ q)",vs:"¬p ∨ ¬q"}
  ],
  exercises:[
    {q:"Show with a truth table that ¬(p ∨ q) ≡ ¬p ∧ ¬q.",
     a:[{tt:"¬(p ∨ q)",vs:"¬p ∧ ¬q"},"Both columns read F, F, F, T, so the statements are equivalent."]},
    {q:"Simplify ¬(p ∧ ¬q).",
     a:["De Morgan: ¬(p ∧ ¬q) ≡ ¬p ∨ ¬¬q ≡ ¬p ∨ q.","And ¬p ∨ q ≡ p → q, so ¬(p ∧ ¬q) ≡ **p → q**. Read the other way, the negation of an implication is ¬(p → q) ≡ p ∧ ¬q."]},
    {q:"Is p → q equivalent to q → p?",
     a:["No. Take p = F, q = T: p → q is T but q → p is F. (q → p is the **converse**, not the contrapositive.)"]},
    {q:"Prove p → q ≡ ¬q → ¬p with a truth table.",
     a:[{tt:"p → q",vs:"¬q → ¬p"}]}
  ],
  tools:["tt"]
},

{ id:"L7", part:"Logic", title:"CNF and DNF",
  nutshell:"**CNF** is an AND of ORs of literals. **DNF** is an OR of ANDs of literals. Any Boolean function can be written in either form straight from its truth table.",
  explain:[
    "A **literal** is a variable or the negation of a variable (p, ¬p, q, …).",
    {h:"Building a CNF (lecture method)"},
    {ol:["Write the truth table of f.","Look at the rows where f = **F**.","For each such row write a clause (an OR) that is false exactly on that row: use **¬p if p is T** in that row, and **p if p is F**.","Take the AND of all the clauses."]},
    "Building a DNF is the mirror image: use the rows where f = **T**, write an AND for each (p if p is T, ¬p if p is F), and OR them together.",
    "This is also how you can see that p → q ≡ ¬p ∨ q (a CNF with one clause)."
  ],
  example:[
    "p ↔ q is false on rows (T,F) and (F,T). Row (T,F) gives clause ¬p ∨ q. Row (F,T) gives clause p ∨ ¬q. So p ↔ q ≡ (¬p ∨ q) ∧ (p ∨ ¬q).",
    "Slide example with three variables, false on rows TTF, TFT, FTT: f = (¬p ∨ ¬q ∨ r) ∧ (¬p ∨ q ∨ ¬r) ∧ (p ∨ ¬q ∨ ¬r).",
    {tt:"(¬p ∨ ¬q ∨ r) ∧ (¬p ∨ q ∨ ¬r) ∧ (p ∨ ¬q ∨ ¬r)"}
  ],
  exercises:[
    {q:"Write the CNF of p → q.",
     a:["The only false row is (T,F). Clause: ¬p ∨ q. So the CNF is {{¬p ∨ q}}."]},
    {q:"Write the DNF of p → q.",
     a:["True rows: (T,T), (F,T), (F,F).","{{(p ∧ q) ∨ (¬p ∧ q) ∨ (¬p ∧ ¬q)}}"]},
    {q:"Write the CNF of p ⊕ q (exclusive or: true when exactly one of p, q is true).",
     a:["False rows: (T,T) and (F,F).","(T,T) gives ¬p ∨ ¬q; (F,F) gives p ∨ q.","{{(¬p ∨ ¬q) ∧ (p ∨ q)}}"]}
  ],
  tools:["tt"]
},

{ id:"L8", part:"Logic", title:"Contradiction, satisfiable, SAT",
  nutshell:"A **contradiction** is false for every input. A statement is **satisfiable** if at least one input makes it true. Deciding satisfiability (**SAT**) is hard in general.",
  explain:[
    {table:{head:["Kind","Meaning","Example"],rows:[
      ["Tautology","T for every input","p ∨ ¬p"],
      ["Contradiction","F for every input","p ∧ ¬p, or (1 + 1 = 5)"],
      ["Satisfiable","T for at least one input","p → q (take p = F)"]
    ]}},
    "Every tautology is satisfiable. A contradiction is not. A statement can be satisfiable without being a tautology.",
    "The **SAT problem** is the problem of deciding whether a statement is satisfiable. You can always try all 2ⁿ rows, but for large n that is far too slow. In general SAT is considered difficult: no \"efficient\" (polynomial-time) algorithm is known for solving it."
  ],
  example:[
    "(p → q) → (q → p) is satisfiable (p = T, q = T gives T) but not a tautology (p = F, q = T gives T → F = F).",
    {tt:"(p → q) → (q → p)",verdict:true},
    "(p ∨ q ∨ r) ∧ (¬p ∨ ¬q) ∧ (¬p ∨ ¬r) ∧ (¬q ∨ ¬r) is satisfiable: p = T, q = r = F makes every clause true."
  ],
  exercises:[
    {q:"Classify p ∨ ¬p, p ∧ ¬p and p → ¬p.",
     a:["p ∨ ¬p: tautology. p ∧ ¬p: contradiction.","p → ¬p: F when p = T, T when p = F. So it is satisfiable but not a tautology (it is equivalent to ¬p)."]},
    {q:"Is (p ∨ q) ∧ ¬p ∧ ¬q satisfiable?",
     a:["No. ¬p and ¬q both true forces p = F, q = F, but then p ∨ q = F. So it is a contradiction."]},
    {q:"Show that (x² + 4x + 4 ≥ 0) is satisfiable.",
     a:["Take x = 2: 4 + 8 + 4 = 16 ≥ 0, which is true. (In fact it is true for every x, since it equals (x+2)².)"]}
  ],
  tools:["tt"]
},

{ id:"L9", part:"Logic", title:"Inference rules and proof methods",
  nutshell:"An **inference rule** says: if the premises are true, the conclusion is true. Each rule is a **tautology**, and each matches a proof method used in mathematics.",
  explain:[
    "Inference rules are used to prove new statements from ones you already proved. Written with a bar: premises above, conclusion below.",
    {table:{head:["Lecture name","Premises ⊢ conclusion","Tautology behind it"],rows:[
      ["Direct proof (modus ponens)","p, p → q ⊢ q","(p ∧ (p → q)) → q"],
      ["Successive implications","p → q, q → r ⊢ p → r","((p → q) ∧ (q → r)) → (p → r)"],
      ["Contrapositive proof","p → q, ¬q ⊢ ¬p","(¬q ∧ (p → q)) → ¬p"],
      ["Proof with cases","p ∨ q, ¬p ⊢ q","((p ∨ q) ∧ ¬p) → q"],
      ["Proof by contradiction","assume ¬goal, derive a contradiction","—"]
    ]}},
    "To prove \"p → q\" by contrapositive, prove the equivalent statement ¬q → ¬p instead.",
    {note:"A common trap: p → q and q do **not** give p (affirming the conclusion). Take p = F, q = T: both premises are true and the conclusion is false."}
  ],
  example:[
    "**Direct proof.** Show x² ≥ 10 if x ≥ 4. From x ≥ 4 we get x² ≥ 16, and 16 ≥ 10, so x² ≥ 10.",
    "**Contrapositive.** If r is irrational then √r is irrational. Prove the contrapositive: suppose √r is rational, √r = m/n with integers m, n. Then r = m²/n² is rational.",
    "**Checking an argument.** p = \"it is sunny\", q = \"it is cold\", r = \"we go swimming\", s = \"we play soccer\", t = \"we go home by sunset\". Premises: ¬p ∧ q;  r → p;  ¬r → s;  s → t. Conclusion: t.",
    {ol:["From ¬p ∧ q we get ¬p.","From r → p and ¬p we get ¬r (contrapositive rule).","From ¬r → s and ¬r we get s (direct proof).","From s → t and s we get t.","So the argument is valid: we go home by sunset."]}
  ],
  exercises:[
    {q:"Which rule? \"If it rains the match is cancelled. It rains. So the match is cancelled.\"",
     a:["Direct proof (modus ponens): p, p → q ⊢ q."]},
    {q:"\"If I study I pass. If I pass I graduate. Therefore if I study I graduate.\" Which rule?",
     a:["Successive implications: p → q, q → r ⊢ p → r."]},
    {q:"Is this valid? \"If p then q. q. Therefore p.\"",
     a:["No. With p = F, q = T both premises are true and the conclusion p is false.",{tt:"((p → q) ∧ q) → p",verdict:true},"The last column is not always T, so it is not a tautology."]},
    {q:"Prove by contrapositive: if n² is even then n is even (n an integer).",
     a:["Contrapositive: if n is odd then n² is odd.","Let n = 2k + 1. Then n² = 4k² + 4k + 1 = 2(2k² + 2k) + 1, which is odd. ∎"]}
  ]
},

{ id:"L9b", part:"Logic", title:"Proofs in lecture format",
  nutshell:"Write each inference the way the lecture does: **premises above the line**, separated by ;, and the **conclusion below**. For a **proof by contradiction**, assume the negation of the goal and chain small inferences until you reach something that is always **F**.",
  explain:[
    {h:"The four basic steps (one tautology each)"},
    {inf:{prem:["p","p → q"],concl:"q",rule:"Direct proof"}},
    {inf:{prem:["p → q","q → r"],concl:"p → r",rule:"Successive implications"}},
    {inf:{prem:["p → q","¬q"],concl:"¬p",rule:"Contrapositive proof"}},
    {inf:{prem:["p ∨ q","¬p"],concl:"q",rule:"Proof with cases"}},
    {h:"Recipe for a proof by contradiction"},
    {ol:["Translate every sentence into a formula with p, q, r, …","Write the whole argument as one inference: all premises above the line, the goal below.","Assume the **negation of the goal** (for example ¬t).","Use the four steps above, one at a time, each as its own small inference.","Stop when two lines contradict each other, such as p and ¬p, and write the contradiction as a formula equal to F.","So the assumption was false, and the goal holds."]},
    {note:"Only use a premise or a line you already derived. If a step needs something you do not have yet, look for another rule that produces it first."}
  ],
  example:[
    "The lecture's swimming argument, done by contradiction. Premises: ¬p ∧ q;  r → p;  ¬r → s;  s → t. Goal: t.",
    {inf:{prem:["¬p ∧ q","r → p","¬r → s","s → t"],concl:"t",rule:"what we must show"}},
    "Assume ¬t.",
    {inf:{prem:["¬t","s → t"],concl:"¬s",rule:"Contrapositive"}},
    {inf:{prem:["¬s","¬r → s"],concl:"¬(¬r) = r",rule:"Contrapositive"}},
    {inf:{prem:["r","r → p"],concl:"p",rule:"Direct proof"}},
    {inf:{prem:["p","¬p ∧ q"],concl:"contradiction",rule:"p ∧ (¬p ∧ q) = F"}},
    "The assumption ¬t leads to a statement that is always false, so **t** is true: we go home by sunset."
  ],
  exercises:[
    {q:"Prove r from the premises p → q;  q → r;  p.",
     a:[{inf:{prem:["p","p → q"],concl:"q",rule:"Direct proof"}},{inf:{prem:["q","q → r"],concl:"r",rule:"Direct proof"}},"Or in one step: p → q, q → r give p → r (successive implications), then p gives r."]},
    {q:"Prove r from the premises p ∨ q;  ¬p;  q → r.",
     a:[{inf:{prem:["p ∨ q","¬p"],concl:"q",rule:"Proof with cases"}},{inf:{prem:["q","q → r"],concl:"r",rule:"Direct proof"}}]},
    {q:"Use proof by contradiction to show ¬p from p → q and ¬q.",
     a:["Assume p (the negation of the goal ¬p).",{inf:{prem:["p","p → q"],concl:"q",rule:"Direct proof"}},{inf:{prem:["q","¬q"],concl:"contradiction",rule:"q ∧ ¬q = F"}},"So p is false, which means ¬p holds."]},
    {q:"Prove ¬q from the premises (p ∧ q) → r;  ¬r;  p, by contradiction.",
     a:["Assume q.",{inf:{prem:["p","q"],concl:"p ∧ q",rule:"Conjunction"}},{inf:{prem:["p ∧ q","(p ∧ q) → r"],concl:"r",rule:"Direct proof"}},{inf:{prem:["r","¬r"],concl:"contradiction",rule:"r ∧ ¬r = F"}},"So ¬q."]},
    {q:"\"If it rains, the road is wet. If the road is wet, we come home late. We did not come home late.\" Conclusion: it did not rain. Translate and prove it in the lecture format.",
     a:["Let p = \"it rains\", q = \"the road is wet\", r = \"we come home late\".",{inf:{prem:["p → q","q → r","¬r"],concl:"¬p",rule:"what we must show"}},"Assume p.",{inf:{prem:["p","p → q"],concl:"q",rule:"Direct proof"}},{inf:{prem:["q","q → r"],concl:"r",rule:"Direct proof"}},{inf:{prem:["r","¬r"],concl:"contradiction",rule:"r ∧ ¬r = F"}},"So ¬p: it did not rain."]},
    {q:"Is this inference correct? Check it.",
     pre:{inf:{prem:["p → q","¬p"],concl:"¬q"}},
     a:["No. This mistake is called denying the hypothesis.","Counterexample: p = F, q = T. Then p → q = T and ¬p = T, so both premises are true, but ¬q = F.",{tt:"((p → q) ∧ ¬p) → ¬q",verdict:true}]},
    {q:"Prove t from the premises p → q;  ¬q ∨ r;  ¬r ∨ s;  ¬s ∨ t;  p.",
     a:["Turn each ¬a ∨ b into a → b (it is equivalent). Then:",{inf:{prem:["p","p → q"],concl:"q",rule:"Direct proof"}},{inf:{prem:["¬q ∨ r","q"],concl:"r",rule:"Proof with cases"}},{inf:{prem:["¬r ∨ s","r"],concl:"s",rule:"Proof with cases"}},{inf:{prem:["¬s ∨ t","s"],concl:"t",rule:"Proof with cases"}}]}
  ]
},

{ id:"L10", part:"Logic", title:"Quantifiers: for all and there exists",
  nutshell:"**∀x f(x)** means f(x) is true for **every** x. **∃x f(x)** means f(x) is true for **at least one** x. They turn \"x + 2 = 5\" into a real statement.",
  explain:[
    "\"x + 2 = 5\" is not a statement because its value depends on x. Put a quantifier in front and it becomes one.",
    {ul:["**∀** (for all, \"universal quantifier\"): ∀x f(x) is T if f(x) is T for any value of x.","**∃** (there exists, \"existential quantifier\"): ∃x f(x) is T if some value of x makes f(x) true."]},
    "Quick tests: to **disprove** a ∀-statement, one counterexample is enough. To **prove** an ∃-statement, one witness is enough.",
    "Quantifiers work with several variables: f(x, y, z, …). Each variable gets its own quantifier, as in ∀x ∃y f(x, y)."
  ],
  example:[
    "∀x, x + 2 = 5 is **false**: x = 1 gives 1 + 2 = 3 ≠ 5.",
    "∃x, x + 2 = 5 is **true**: x = 3 works."
  ],
  exercises:[
    {q:"Real numbers. Decide T or F: (a) ∀x, x² ≥ 0   (b) ∃x, x² = −1   (c) ∀x, x > 0 → x² > 0",
     a:["(a) **T**. (b) **F**, no real square is negative. (c) **T**, a positive number squared is positive."]},
    {q:"Find a counterexample to: ∀x, x² > x (x real).",
     a:["x = 0 gives 0 > 0, false. Another counterexample is x = 1/2: 1/4 > 1/2 is false."]},
    {q:"Write \"some student passed the exam\" using a quantifier, where P(x) means \"student x passed\".",
     a:["{{∃x P(x)}}. For \"every student passed\" you would write ∀x P(x)."]}
  ]
},

{ id:"L11", part:"Logic", title:"Quantifier order and negation",
  nutshell:"The **order** of mixed quantifiers matters: ∀x ∃y is not the same as ∃y ∀x. To **negate**, flip every quantifier (∀ ↔ ∃) and negate what is inside.",
  explain:[
    "Let x range over people, y over dreams, f(x, y) = T if person x has dream y.",
    {ul:["**∀x ∃y f(x, y)**: everyone has a dream (it may be a different dream for each person).","**∃y ∀x f(x, y)**: there is one dream that everybody has."]},
    "These are different statements, so swapping the order of ∀ and ∃ changes the meaning: ∃y ∀x f(x, y) ≠ ∀x ∃y f(x, y). Two quantifiers of the same kind can be swapped freely.",
    {h:"Negation rules"},
    {ul:["¬ ∀x f(x)  ≡  ∃x ¬f(x)","¬ ∃x f(x)  ≡  ∀x ¬f(x)","¬ ∀x ∀y f(x,y)  ≡  ∃x ∃y ¬f(x,y)","¬ ∀x ∃y f(x,y)  ≡  ∃x ∀y ¬f(x,y)","¬ ∃x ∀y f(x,y)  ≡  ∀x ∃y ¬f(x,y)","¬ ∃x ∃y f(x,y)  ≡  ∀x ∀y ¬f(x,y)"]},
    "The last four are lecture homework. They follow by applying the two basic rules one quantifier at a time, moving left to right."
  ],
  example:[
    "Over the natural numbers: ∀x ∃y (y > x) is **true** (take y = x + 1). But ∃y ∀x (y > x) is **false**: no y is bigger than every x, since x = y is one of the values of x."
  ],
  exercises:[
    {q:"Negate: \"Every student passes some exam\", i.e. ∀x ∃y P(x, y).",
     a:["Flip both quantifiers and negate inside: {{∃x ∀y ¬P(x, y)}}.","In words: some student passes no exam."]},
    {q:"Natural numbers: decide T or F. (a) ∀x ∃y (y = x + 1)   (b) ∃y ∀x (y ≥ x)",
     a:["(a) **T**: take y = x + 1.","(b) **F**: there is no largest natural number."]},
    {q:"Negate ∃x ∀y (x + y = 0) and decide which of the original and the negation is true for the real numbers.",
     a:["Negation: {{∀x ∃y (x + y ≠ 0)}}.","The original says one x works for all y, which is false (y = 1 − x breaks it). So the original is **F** and the negation is **T**: for any x take y = 1 − x, then x + y = 1 ≠ 0."]}
  ]
}

);
