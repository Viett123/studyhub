from h import w, code, table
C = {}
W = {"prog": C}
OUT = lambda s: code(s, "Output")

# ---------------- C1
C[("C1", 0)] = w(
 ["Two kinds of comment in C: one between /* and */, one from // to the end of the line.",
  "Cross out everything that is inside a comment.",
  "What is left that actually calls printf?"],
 [("Block comment", "`/* printf(\"B\"); */` is a comment: it never runs."),
  ("Line comment", "`// printf(\"D\");` is a comment up to the end of the line."),
  ("What runs", "printf(\"A\") then printf(\"C\\n\")."),
  ("Output", OUT("AC"))],
 check="Only two printf calls are outside comments.",
 trap="Printing B or D: commented code is ignored by the compiler.")

C[("C1", 1)] = w(
 ["In twice(twice(3)), which call has to happen first?",
  "The inner call's result becomes the outer call's argument.",
  "twice doubles its input."],
 [("Inner call", "twice(3) = 6."),
  ("Outer call", "twice(6) = 12."),
  ("Output", OUT("12"))],
 check="2 × 2 × 3 = 12.",
 trap="Answering 6 by evaluating only one call.")

# ---------------- C2
C[("C2", 0)] = w(
 ["When both operands of / are ints, C does integer division.",
  "a = s / n: the division happens first, then the result is stored in a double.",
  "In b, the cast turns s into a double before dividing."],
 [("a", "9 / 2 with ints = 4 (fraction dropped), then stored as 4.0."),
  ("b", "(double)9 = 9.0; 9.0 / 2 = 4.5."),
  ("%.1f", "One decimal place each."),
  ("Output", OUT("4.0 4.5"))],
 terms=[("cast", "(double)x converts x to double before it is used")],
 check="The cast must be on an operand, not on the finished division.",
 trap="Thinking `double a = s / n` gives 4.5.")

C[("C2", 1)] = w(
 ["Characters are stored as numbers (ASCII). 'A' = 65.",
  "c − 'A' is a distance between letters. c + 3 moves 3 letters on.",
  "%d prints the number; %c prints the character."],
 [("'D'", "68."),
  ("k", "68 − 65 = 3."),
  ("d", "68 + 3 = 71 = 'G'."),
  ("Output", OUT("3 G"))],
 check="D is the 4th letter (index 3), G is 3 letters after D.",
 trap="Printing 71 for %c.")

C[("C2", 2)] = w(
 ["Assigning a double to an int drops the fraction (truncation).",
  "Integer division rounds toward zero, also for negatives.",
  "The remainder takes the sign of the left operand."],
 [("x = 3.99", "Truncated → 3."),
  ("y = −7 / 2", "−3.5 rounded toward zero → −3."),
  ("z = −7 % 2", "−7 = 2 × (−3) + (−1) → −1."),
  ("Output", OUT("3 -3 -1"))],
 check="y × 2 + z = −6 − 1 = −7. ✓",
 trap="Rounding 3.99 to 4, or −3.5 to −4.")

# ---------------- C3
C[("C3", 0)] = w(
 ["Precedence: * and % first, then +, then >, then &&.",
  "Work out y * 2 first.",
  "Any non-zero value counts as true; the result of && is 0 or 1."],
 [("y * 2", "6."),
  ("x + 6", "8."),
  ("8 > 7", "1 (true)."),
  ("y % 2", "3 % 2 = 1."),
  ("1 && 1", "1."),
  ("Output", OUT("1"))],
 check="Brackets that make the order visible: ((x + (y*2)) > 7) && (y % 2).",
 trap="Doing x + y first.")

C[("C3", 1)] = w(
 ["&& stops as soon as the left side is false; || stops as soon as the left side is true.",
  "Is a != 0 true?",
  "In 1 || (b = 99), is the right side ever evaluated?"],
 [("First if", "a != 0 is false, so `b / a` is never evaluated: no division by zero. Prints \"safe\"."),
  ("c = 1 || …", "The left side is already true, so `b = 99` never runs."),
  ("Values", "c = 1, b = 5."),
  ("Output", OUT("safe\n1 5"))],
 terms=[("short-circuit evaluation", "&& and || skip the right side when the left side already decides the result")],
 check="b keeps its starting value 5.",
 trap="Expecting a crash from b / a, or b = 99.")

C[("C3", 2)] = w(
 ["How many times is i changed in this one expression?",
  "C forbids changing the same variable twice without a sequence point in between.",
  "What is the only safe answer?"],
 [("Count the changes", "i-- and --i both modify i in the same expression."),
  ("Rule", "Modifying a variable twice without a sequence point is undefined behaviour."),
  ("Answer", "**Undefined behaviour**: any output is possible; gcc happens to print something, but don't rely on it.")],
 terms=[("undefined behaviour", "the C standard says nothing about what happens: any result is allowed")],
 check="Rewrite as two statements and the result becomes well defined.",
 trap="Working out a number as if the order were fixed.")

# ---------------- C4
C[("C4", 0)] = w(
 ["%6.2f: width 6, 2 decimals. %-4d: width 4, left-aligned. %03d: width 3, padded with zeros.",
  "Width counts every character, including the decimal point.",
  "Spaces go on the left unless there is a minus sign."],
 [("%6.2f of 3.14159", "\"3.14\" is 4 characters → 2 spaces in front: \"  3.14\"."),
  ("%-4d of 7", "Left-aligned in 4: \"7   \"."),
  ("%03d of 5", "Zero-padded to 3: \"005\"."),
  ("Output", OUT("[  3.14][7   ][005]"))],
 check="Count characters inside each pair of brackets: 6, 4, 3.",
 trap="Forgetting the decimal point counts toward the width.")

C[("C4", 1)] = w(
 ["printf also returns a value. What does it count?",
  "Count every character printed, including the newline.",
  "The first printf prints \"Hi!\" and a newline."],
 [("First line", "Prints \"Hi!\" and a newline."),
  ("Return value", "H, i, !, \\n = 4 characters → n = 4."),
  ("Output", OUT("Hi!\n4"))],
 check="The newline is one character.",
 trap="Answering 3 by forgetting the newline.")

C[("C4", 2)] = w(
 ["sscanf reads from a string as scanf reads from the keyboard.",
  "It returns how many items it stored successfully.",
  "Can \"abc\" be read as %d?"],
 [("First %d", "Reads 12 into a."),
  ("Second %d", "\"abc\" is not a number: reading stops."),
  ("Return value", "1 item stored → k = 1."),
  ("Output", OUT("1 12"))],
 check="b is left untouched (and isn't printed).",
 trap="Answering k = 2.")

# ---------------- C17
C[("C17", 0)] = w(
 ["gcc can stop at each build stage.",
  "-S stops after compiling to assembly; -c stops after assembling to an object file.",
  "The stages in order: preprocess, compile, assemble, link."],
 [("Assembly", "`gcc -S t.c` → **t.s**."),
  ("Object file", "`gcc -c t.c` → **t.o**."),
  ("All stages", "-E (preprocessed C) → -S → -c → link.")],
 check="S for aSsembly, c for compile-only.",
 trap="Swapping -S and -c.")

C[("C17", 1)] = w(
 ["What does && do between two shell commands?",
  "Does an error make gcc fail?",
  "Is a warning the same as an error?"],
 [("&&", "Runs the right side only if the left side succeeded."),
  ("Error", "gcc fails → ./t does **not** run (and no new t is built)."),
  ("Warning only", "gcc succeeds, so the program is built and runs.")],
 check="-Wall turns on warnings; it does not turn them into errors.",
 trap="Thinking a warning also stops the run.")

C[("C17", 2)] = w(
 ["gdb needs debug information to show line numbers.",
  "Run the program inside gdb until it crashes.",
  "Which command shows the chain of calls at the crash?"],
 [("Rebuild", "Compile with **-g**."),
  ("Run", "`gdb ./t`, then `run`."),
  ("Find the line", "After the crash, `bt` (backtrace) shows the function and line."),
  ("Inspect", "`print` the pointers on that line: often one is NULL or already freed.")],
 terms=[("segmentation fault", "the program touched memory it isn't allowed to")],
 check="Without -g, bt shows addresses instead of line numbers.",
 trap="Adding printf everywhere instead of using bt.")

# ---------------- C5
C[("C5", 0)] = w(
 ["switch jumps to the matching case.",
  "Without break, execution falls through into the next case.",
  "Where is the first break?"],
 [("Jump", "n = 2 → case 2: prints b."),
  ("Fall through", "No break → case 3: prints c."),
  ("break", "Stops after c; default is skipped."),
  ("Output", OUT("bc"))],
 terms=[("fall-through", "running into the next case because there was no break")],
 check="Only case 3 has a break.",
 trap="Printing only b.")

C[("C5", 1)] = w(
 ["The indentation is a trap: the compiler ignores it.",
  "An else belongs to the nearest if that has no else yet.",
  "Then evaluate x > 3 and x > 10."],
 [("Pair the else", "It belongs to `if (x > 10)`."),
  ("Outer if", "5 > 3 is true → go inside."),
  ("Inner if", "5 > 10 is false → else → prints B."),
  ("Output", OUT("B"))],
 terms=[("dangling else", "an else attaches to the nearest unmatched if")],
 check="With x = 2, nothing would print at all.",
 trap="Pairing the else with the outer if.")

C[("C5", 2)] = w(
 ["Look closely: `x = 0` or `x == 0`?",
  "An assignment has the value that was assigned. Is 0 true?",
  "The ternary picks the first value when the condition is true."],
 [("x = 0", "Assigns 0; the condition's value is 0 → false."),
  ("Branch", "else → prints \"not zero\"."),
  ("Ternary", "7 > 3 is true → m = 7."),
  ("Output", OUT("not zero\n7"))],
 check="Writing `if (0 == x)` would make the typo a compile error.",
 trap="Reading = as ==.")

# ---------------- C6
C[("C6", 0)] = w(
 ["continue skips the rest of this iteration; break leaves the loop.",
  "Which values of i are multiples of 3?",
  "At which i does break happen?"],
 [("i = 1, 2", "Added: s = 3."),
  ("i = 3", "Multiple of 3 → continue (skipped)."),
  ("i = 4, 5", "Added: s = 12."),
  ("i = 6", "Skipped."),
  ("i = 7", "Added: s = 19."),
  ("i = 8", "8 > 7 → break."),
  ("Output", OUT("19"))],
 check="1 + 2 + 4 + 5 + 7 = 19.",
 trap="Treating continue like break.")

C[("C6", 1)] = w(
 ["do-while runs the body before testing.",
  "What does the body print, and what is i afterwards?",
  "Then test the condition."],
 [("Body once", "Prints \"10 \", i becomes 11."),
  ("Test", "11 < 5 is false → stop."),
  ("After the loop", "Prints \"| 11\"."),
  ("Output", OUT("10 | 11"))],
 check="A while loop here would print nothing before the |.",
 trap="Saying the body never runs.")

C[("C6", 2)] = w(
 ["Look at the end of the for line.",
  "A lone ; is an empty statement: it is the whole loop body.",
  "So what runs after the loop finishes?"],
 [("Loop", "for (…); does nothing 5 times and ends with i = 5."),
  ("c++", "Not part of the loop: runs once → c = 1."),
  ("Output", OUT("5 1"))],
 check="The indentation makes it look like c++ is inside the loop; it isn't.",
 trap="Answering 5 5.")

# ---------------- C7
C[("C7", 0)] = w(
 ["In an array initialiser, elements you don't list are set to 0.",
  "sizeof(a) is the whole array in bytes; sizeof(a[0]) one element.",
  "Their ratio is the number of elements."],
 [("Contents", "{3, 1, 4, 0, 0, 0}."),
  ("Sum", "3 + 1 + 4 = 8."),
  ("Count", "sizeof(a) / sizeof(a[0]) = 6 (the declared size)."),
  ("Output", OUT("8 6"))],
 check="24 bytes / 4 bytes = 6 on a typical machine.",
 trap="Counting only the 3 listed values.")

C[("C7", 1)] = w(
 ["When you pass an array to a function, what is actually passed?",
  "The function receives the address of the first element.",
  "So changes to v[i] change the caller's array."],
 [("Passing", "a decays to a pointer to a[0]."),
  ("bump", "Doubles each element through that pointer."),
  ("Output", OUT("2 4 6"))],
 check="Unlike an int, an array argument is never copied.",
 trap="Expecting 1 2 3 as with call by value.")

C[("C7", 2)] = w(
 ["Row-major: row 0 first, then row 1, then row 2, each 4 elements long.",
  "Flat index k = row × 4 + column.",
  "m[i][j] = 10i + j."],
 [("p[6]", "6 = 1 × 4 + 2 → m[1][2] = 12."),
  ("m[2][1]", "10 × 2 + 1 = 21."),
  ("Output", OUT("12 21"))],
 terms=[("row-major order", "a 2-D array is stored row after row in memory")],
 check="m[0][0..3] are flat 0–3, m[1][0..3] are 4–7.",
 trap="Computing 6 = column × 3 + row.")

# ---------------- C8
C[("C8", 0)] = w(
 ["A string literal ends with a hidden '\\0'.",
  "sizeof counts all bytes of the array; strlen counts characters up to '\\0'.",
  "How many bytes does \"VGU\" take?"],
 [("Array", "'V', 'G', 'U', '\\0' → 4 bytes."),
  ("sizeof", "4."),
  ("strlen", "3."),
  ("Output", OUT("4 3"))],
 check="sizeof − strlen = 1, the terminator.",
 trap="Answering 3 3.")

C[("C8", 1)] = w(
 ["Follow b step by step: strcpy, strcat, then the change at index 1.",
  "Does changing b affect a?",
  "strcmp returns 0 for equal strings."],
 [("strcpy", "b = \"ab\"."),
  ("strcat", "b = \"abcd\"."),
  ("b[1] = 'X'", "b = \"aXcd\"."),
  ("a", "Unchanged: \"ab\"; strcmp(a, \"ab\") = 0."),
  ("Output", OUT("ab aXcd 0"))],
 check="strcpy copies characters; a and b are separate arrays.",
 trap="Thinking b shares memory with a.")

C[("C8", 2)] = w(
 ["sprintf writes formatted text into a string instead of the screen.",
  "%02d pads to 2 digits with a zero.",
  "sscanf reads a word and a number from a string."],
 [("sprintf", "buf = \"Lab-07\"."),
  ("sscanf", "name = \"Viet\", d = 19."),
  ("Output", OUT("Lab-07 Viet 19"))],
 check="d was 7 for sprintf, then overwritten to 19.",
 trap="Printing \"Lab-7\" without the zero.")

C[("C8", 3)] = w(
 ["Where does a C string end?",
  "s[2] = '\\0' puts a terminator in the middle.",
  "printf %s and strlen stop at the first '\\0'."],
 [("After the change", "'h', 'e', '\\0', 'l', 'o', '\\0'."),
  ("String", "\"he\"; length 2."),
  ("Output", OUT("he 2"))],
 check="The rest of the bytes are still in memory, just not part of the string.",
 trap="Printing \"helo\".")

# ---------------- C9
C[("C9", 0)] = w(
 ["f gets a copy of a's value; g gets b's address.",
  "Changing a copy doesn't affect the original.",
  "Writing through an address does."],
 [("f(a)", "Changes its own x; a stays 3."),
  ("g(&b)", "*x is b → b = 30."),
  ("Output", OUT("3 30"))],
 terms=[("call by value", "the function receives a copy"), ("call by pointer", "the function receives an address and can change the original")],
 check="Only g used *.",
 trap="Answering 30 30.")

C[("C9", 1)] = w(
 ["A static local variable is created once and keeps its value between calls.",
  "How many times is counter called before the printed call?",
  "Each call adds 1."],
 [("Call 1", "n = 1."),
  ("Call 2", "n = 2."),
  ("Call 3 (printed)", "n = 3."),
  ("Output", OUT("3"))],
 terms=[("static local", "a local variable that lives for the whole program")],
 check="Without static, every call would return 1.",
 trap="Answering 1.")

C[("C9", 2)] = w(
 ["Which x does show() see: the global one or main's local one?",
  "A local variable only hides the global inside its own function.",
  "Then main prints its own x."],
 [("show()", "Sees the global x = 5."),
  ("main", "Its local x = 9."),
  ("Output", OUT("5 9"))],
 terms=[("shadowing", "a local name hides a global one with the same name, only in that scope")],
 check="show() can't see inside main.",
 trap="Answering 9 9.")

# ---------------- C10
C[("C10", 0)] = w(
 ["The print comes after the recursive call. What does that do to the order?",
  "Trace p(13): it calls p(6), which calls p(3), …",
  "Each call prints n % 2 on the way back."],
 [("Calls", "p(13) → p(6) → p(3) → p(1) → p(0) returns."),
  ("Returning", "p(1) prints 1, p(3) prints 1, p(6) prints 0, p(13) prints 1."),
  ("Output", OUT("1101"))],
 check="13 = 8 + 4 + 1 = 1101 in binary.",
 trap="Printing the remainders in calling order (1011).")

C[("C10", 1)] = w(
 ["n % 10 is the last digit; n / 10 drops it.",
  "The function adds the last digit to s of the rest.",
  "Stop when n < 10."],
 [("s(4096)", "6 + s(409)."),
  ("s(409)", "9 + s(40)."),
  ("s(40)", "0 + s(4)."),
  ("s(4)", "4."),
  ("Total", "6 + 9 + 0 + 4 = 19."),
  ("Output", OUT("19"))],
 check="Same as adding the digits of 4096.",
 trap="Stopping at n == 0 and getting 19 anyway (works here, but read the code).")

C[("C10", 2)] = w(
 ["fib(5) = 5 is the easy part.",
  "For calls: calls(n) = 1 + calls(n − 1) + calls(n − 2), with calls(0) = calls(1) = 1.",
  "Build up from small n."],
 [("Result", "fib(5) = 5."),
  ("calls(2), calls(3)", "1 + 1 + 1 = 3; 1 + 3 + 1 = 5."),
  ("calls(4), calls(5)", "1 + 5 + 3 = 9; 1 + 9 + 5 = 15."),
  ("Output", OUT("5 15"))],
 check="The naive version recomputes the same values many times.",
 trap="Answering 5 calls.")

# ---------------- C12
C[("C12", 0)] = w(
 ["ops is an array of two function pointers: sub and maxi.",
  "The loop calls each one with (9, 4) and adds the results.",
  "sub returns a − b; maxi returns the larger."],
 [("ops[0]", "sub(9, 4) = 5."),
  ("ops[1]", "maxi(9, 4) = 9."),
  ("Sum", "5 + 9 = 14."),
  ("Output", OUT("14"))],
 terms=[("function pointer", "a variable that holds the address of a function")],
 check="Calling ops[i](9, 4) is just like calling sub or maxi directly.",
 trap="Adding 9 + 4.")

C[("C12", 1)] = w(
 ["set1 gets a copy of p. Does changing the copy change main's p?",
  "set2 gets the address of p, so it can change main's p.",
  "Print *p after each call."],
 [("set1(p)", "Changes its own copy → main's p still points at z → prints 0."),
  ("set2(&p)", "*pp = &w changes main's p → now points at w → prints 2."),
  ("Output", OUT("0 2"))],
 check="To change a pointer in a function, pass a pointer to it.",
 trap="Answering 1 2.")

C[("C12", 2)] = w(
 ["words is an array of 3 string pointers; w points at its first element.",
  "*(w + 2) is words[2]. **(w + 1) is the first character of words[1].",
  "w[0] is \"int\"."],
 [("*(w + 2)", "\"double\"."),
  ("**(w + 1)", "First char of \"char\" → 'c'."),
  ("strlen(w[0])", "strlen(\"int\") = 3."),
  ("Output", OUT("double c 3"))],
 check="One * gives a string; two give a character.",
 trap="Printing \"char\" for **(w + 1).")

# ---------------- C13
C[("C13", 0)] = w(
 ["realloc keeps the old values when it grows the block.",
  "List all 6 values after the two assignments.",
  "Then add them."],
 [("After the loop", "1, 2, 3, 4."),
  ("After realloc", "1, 2, 3, 4, ?, ? → then 10 and 20."),
  ("Sum", "1 + 2 + 3 + 4 + 10 + 20 = 40."),
  ("Output", OUT("40"))],
 check="realloc may move the block, which is why its result is assigned back to a.",
 trap="Thinking realloc clears the old values.")

C[("C13", 1)] = w(
 ["calloc differs from malloc in one way.",
  "What does calloc do to the new memory?",
  "So what do the three ints hold?"],
 [("calloc", "Allocates and sets every byte to zero."),
  ("Output", OUT("0 0 0"))],
 check="malloc would leave garbage values.",
 trap="Saying the values are unpredictable.")

C[("C13", 2)] = w(
 ["Memory from malloc stays valid until free, even after the function returns.",
  "make(3) fills p[i] = n − i.",
  "Read q[0] and q[2]."],
 [("Fill", "p = {3, 2, 1}."),
  ("Return", "Fine: heap memory survives the return."),
  ("Output", OUT("3 1"))],
 check="Returning the address of a local array would be the bug; heap memory is fine.",
 trap="Calling it a dangling pointer.")

# ---------------- C14
C[("C14", 0)] = w(
 ["moveA gets a copy of the struct; moveB gets its address.",
  "Which one changes the caller's a?",
  "`p->x` means `(*p).x`."],
 [("moveA(a)", "Changes a copy → a unchanged."),
  ("moveB(&a)", "a.x = 1 + 10 = 11."),
  ("Output", OUT("11 2"))],
 check="Structs are passed by value, like ints.",
 trap="Answering 21 2.")

C[("C14", 1)] = w(
 ["b = a copies the whole struct, including the char array.",
  "After the copy, a and b are separate.",
  "Then b's age and name change."],
 [("Copy", "b = {\"Lan\", 20}, separate from a."),
  ("Change b", "b.age = 21; b.name = \"Minh\"."),
  ("a", "Still {\"Lan\", 20}."),
  ("Output", OUT("Lan 20 Minh 21"))],
 check="Struct assignment copies arrays inside it (unlike assigning arrays directly).",
 trap="Thinking b.name shares memory with a.name.")

C[("C14", 2)] = w(
 ["The loop keeps the index of the highest GPA so far.",
  "`(p + i)->gpa` is `arr[i].gpa`.",
  "Compare 3.8 and 2.9 with the current best."],
 [("Start", "best = 0 (3.2)."),
  ("i = 1", "3.8 > 3.2 → best = 1."),
  ("i = 2", "2.9 > 3.8? No."),
  ("Output", OUT("2 3.8"))],
 check="arr[1] is {2, 3.8}.",
 trap="Printing the index 1 instead of the id 2.")

# ---------------- C15
C[("C15", 0)] = w(
 ["push puts the new node at the front.",
  "The values pushed are 1, 4, 9, 16, in that order.",
  "Which one ends up at the front?"],
 [("Pushes", "1, then 4 in front, then 9, then 16."),
  ("List", "16 → 9 → 4 → 1."),
  ("Output", OUT("16 9 4 1 "))],
 check="Push-front reverses the order.",
 trap="Printing 1 4 9 16.")

C[("C15", 1)] = w(
 ["Draw the list: a(1) → b(2) → c(3).",
  "`h->next->next` is c.",
  "After the change, follow the arrows from h."],
 [("Before", "1 → 2 → 3."),
  ("Change", "a.next = c: the 2 is skipped."),
  ("After", "1 → 3: n = 2, s = 4."),
  ("Output", OUT("2 4"))],
 check="Node b still exists, but nothing points to it.",
 trap="Counting 3 nodes.")

C[("C15", 2)] = w(
 ["push receives &h, so it can change main's head.",
  "Each push puts the new node in front.",
  "Push 5, then 7."],
 [("push 5", "List: 5."),
  ("push 7", "List: 7 → 5."),
  ("Print", "`h->data` = 7, `h->next->data` = 5."),
  ("Output", OUT("7 5"))],
 check="With a plain pointer parameter, main's h would stay NULL.",
 trap="Printing 5 7.")

# ---------------- C16
C[("C16", 0)] = w(
 ["A macro is text substitution, done before compiling.",
  "Write out SQ(1 + 2) exactly as text, then apply precedence.",
  "SQ2 has brackets everywhere."],
 [("SQ(1 + 2)", "1 + 2 * 1 + 2 = 1 + 2 + 2 = 5."),
  ("SQ2(1 + 2)", "((1 + 2) * (1 + 2)) = 9."),
  ("18 / SQ2(3)", "18 / ((3) * (3)) = 2."),
  ("Output", OUT("5 9 2"))],
 check="Without brackets, the multiplication grabs the nearest operands.",
 trap="Answering 9 for SQ(1 + 2).")

C[("C16", 1)] = w(
 ["#ifdef DEBUG keeps the code between it and #endif only if DEBUG is defined.",
  "Is DEBUG defined here?",
  "LIMIT is replaced by 3 before compiling."],
 [("DEBUG", "Defined → the printf is compiled in."),
  ("Loop", "i = 0, 1, 2: prints i=0 i=1 i=2; total = 0 + 1 + 2 = 3."),
  ("Output", OUT("i=0 i=1 i=2 total=3"))],
 check="Remove #define DEBUG and only \"total=3\" prints.",
 trap="Treating #ifdef as a runtime if.")

C[("C16", 2)] = w(
 ["Write the macro out: ((i++) > (j) ? (i++) : (j)).",
  "How many times can i++ run?",
  "Post-increment gives the old value, then adds 1."],
 [("Condition", "i++ gives 5 (i becomes 6); 5 > 3 is true."),
  ("Chosen branch", "The second i++ gives 6 (i becomes 7)."),
  ("Values", "m = 6, i = 7."),
  ("Output", OUT("6 7"))],
 check="A function max(i++, j) would increment i only once.",
 trap="Answering 5 6.")

# ---------------- E1
C[("E1", 0)] = w(
 ["Before computing anything, read every line looking for a trap.",
  "Look at the if condition: = or ==?",
  "Can you assign to `a[i] % 2`?"],
 [("Trap 1", "`for (…);` with a semicolon: harmless here, an empty loop."),
  ("Trap 2", "`a[i] % 2 = 0` tries to assign to an expression."),
  ("Result", "gcc refuses to compile: \"lvalue required as left operand of assignment\"."),
  ("Exam tip", "\"Compile error\" is often one of the options.")],
 terms=[("lvalue", "something that can be assigned to, like a variable")],
 check="With `==` it would print 6 (2 + 4).",
 trap="Computing 6 without noticing the compile error.")

# ---------------- E2 write from memory
C[("E2", 0)] = w(
 ["To change the caller's variables, the function needs their addresses.",
  "Use a temporary variable for the exchange.",
  "Call it as swap(&a, &b)."],
 [("Signature", code("void swap(int *x, int *y)")),
  ("Exchange", code("int t = *x; *x = *y; *y = t;")),
  ("main", code("int a = 1, b = 2; swap(&a, &b); printf(\"a=%d b=%d\\n\", a, b);")),
  ("Output", OUT("a=2 b=1"))],
 check="Without pointers, swap would exchange copies only.",
 trap="Writing *x = *y; *y = *x; (loses the old *x).")

C[("E2", 1)] = w(
 ["main can take (int argc, char *argv[]).",
  "argv[0] is the program name.",
  "So the real arguments start at index 1."],
 [("Signature", code("int main(int argc, char *argv[])")),
  ("Count", code("printf(\"%d\\n\", argc - 1);")),
  ("Each argument", code("for (int i = 1; i < argc; i++) printf(\"%s\\n\", argv[i]);")),
  ("Run", "`./prog red blue` prints 2, red, blue.")],
 check="argc is 3 for two arguments.",
 trap="Starting the loop at 0 and printing the program name.")

C[("E2", 2)] = w(
 ["Two parts: a base case that stops, and a call on a smaller input.",
  "n % 10 is the last digit; n / 10 is the rest.",
  "Stop when only one digit is left."],
 [("Base case", code("if (n < 10) return n;")),
  ("Recursive case", code("return n % 10 + sum_digits(n / 10);")),
  ("Test", "sum_digits(4096) = 6 + 9 + 0 + 4 = 19.")],
 check="Each call removes one digit, so it must reach the base case.",
 trap="Forgetting the base case (infinite recursion).")

C[("E2", 3)] = w(
 ["To change the caller's pointer, you need the pointer's address: int **.",
  "Inside, *p is the caller's pointer.",
  "Watch the brackets: (*p)[i], not *p[i]."],
 [("Allocate", code("*p = malloc(n * sizeof(int));")),
  ("Fill", code("for (int i = 0; i < n; i++) (*p)[i] = i;")),
  ("Call", code("int *a = NULL; make(&a, 5); printf(\"%d\\n\", a[2]); free(a);")),
  ("Output", OUT("2"))],
 check="*p[i] would mean *(p[i]), a different thing.",
 trap="Passing a instead of &a.")

C[("E2", 4)] = w(
 ["Read int (*f)(int) as: f is a pointer to a function taking int and returning int.",
  "apply just calls f(x).",
  "A function's name is already its address."],
 [("twice", code("int twice(int x){ return 2 * x; }")),
  ("apply", code("int apply(int (*f)(int), int x){ return f(x); }")),
  ("Call", code("printf(\"%d\\n\", apply(twice, 21));")),
  ("Output", OUT("42"))],
 check="Writing &twice also works.",
 trap="Writing int *f(int), which declares a function returning a pointer.")

C[("E2", 5)] = w(
 ["typedef gives the struct a short name.",
  "Through a pointer, use `->` for members.",
  "An array member is filled with strcpy, not =."],
 [("Type", code("typedef struct { char name[20]; int score; } Student;")),
  ("Allocate", code("Student *s = malloc(sizeof(Student));")),
  ("Fill", code("strcpy(s->name, \"An\"); s->score = 9;")),
  ("Print and free", code("printf(\"%s %d\\n\", s->name, s->score); free(s);"))],
 check="`s->score` is the same as `(*s).score`.",
 trap="Writing `s->name = \"An\"`, which doesn't compile.")

C[("E2", 6)] = w(
 ["Node = a value + a pointer to the next node.",
  "push_front needs Node ** to change the caller's head.",
  "When freeing, save the next pointer before freeing the node."],
 [("Type", code("typedef struct Node { int val; struct Node *next; } Node;")),
  ("push_front", code("Node *n = malloc(sizeof(Node));\nn->val = v; n->next = *head; *head = n;")),
  ("Build", "Push 3, 2, 1 → list 1 → 2 → 3."),
  ("Print", code("for (Node *p = head; p != NULL; p = p->next) printf(\"%d \", p->val);")),
  ("Free", code("while (head) { Node *t = head; head = head->next; free(t); }"))],
 check="Output: 1 2 3 (with a trailing space).",
 trap="`free(head)` then reading `head->next`.")

C[("E2", 7)] = w(
 ["Macro safety: brackets around each parameter and around the whole body.",
  "#ifdef DEBUG … #endif keeps the code only if DEBUG is defined.",
  "Test with 2 * MAX(3, 7)."],
 [("Macro", code("#define MAX(a, b) ((a) > (b) ? (a) : (b))")),
  ("Debug block", code("#ifdef DEBUG\n    printf(\"debug on\\n\");\n#endif")),
  ("Test", "2 * MAX(3, 7) = 14."),
  ("Switch off", "Remove #define DEBUG (or compile without -DDEBUG): the line disappears before compiling.")],
 check="Without the outer brackets, 2 * MAX(3,7) could expand wrongly.",
 trap="Leaving out the brackets around the body.")
