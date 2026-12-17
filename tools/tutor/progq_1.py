from h import mq
Q = {}
M = {"prog": Q}

Q["q0"] = mq(["-o names the output file.", "The name of the output comes right after -o."],
 [("Pattern", "gcc <source> -o <output name>."), ("Answer", "**gcc main.c -o prog**.")],
 ["Would try to name the output main.c.", "No -o: prog is treated as an input file.", "> redirects gcc's text output, not the executable."])
Q["q1"] = mq(["Four stages: preprocess, compile, assemble, link.", "Which stage joins your code with printf's code?"],
 [("Stages", "Preprocessor: #define and #include. Compiler: checks syntax, makes object code. Linker: joins pieces."), ("Answer", "The linker **combines object files and library code into one executable**.")],
 ["That is the preprocessor.", "That is the compiler.", "That is an interpreter or debugger."])
Q["q2"] = mq(["main's return value goes to the operating system.", "What does 0 mean by convention?"],
 [("Where it goes", "To the operating system."), ("Meaning", "**The program finished successfully**.")],
 ["printf is not involved.", "main is not called again.", "Non-zero means an error."])
Q["q3"] = mq(["Does printf add spaces or newlines by itself?", "Write what each call prints, one after the other."],
 [("First call", "\"3\"."), ("Second call", "\"4\\n\"."), ("Together", "**34**.")],
 ["No newline between them.", "printf doesn't add.", "No space is printed."])
Q["q4"] = mq(["Both operands are ints: / drops the fraction.", "% gives the remainder."],
 [("17 / 5", "3 (remainder dropped)."), ("17 % 5", "2."), ("Output", "**3 2**.")],
 ["%d with integer division never prints 3.4.", "17 % 5 is 2.", "Integer division doesn't round up."])
Q["q5"] = mq(["When is 7 / 2 computed: before or after it becomes a double?", "Both are int literals."],
 [("Division", "7 / 2 with ints = 3."), ("Store", "3 → 3.0."), ("Output", "**3.0**.")],
 ["That needs 7.0 / 2.", "Not rounded up.", "%.1f prints one decimal."])
Q["q6"] = mq(["'a' is 97 in ASCII.", "%c prints the character, %d the number."],
 [("Value", "97 + 2 = 99."), ("Print", "%c → 'c', %d → 99."), ("Output", "**c 99**.")],
 ["c was changed by + 2.", "99, not 97.", "+2, not +1."])
Q["q7"] = mq(["Casting to int truncates toward zero.", "(int)−3.7 = ?"],
 [("Casts", "(int)3.7 = 3; (int)−3.7 = −3."), ("Sum", "**0**.")],
 ["Rounding up instead of truncating.", "−4 would be rounding down.", "Not a truncation result."])
Q["q8"] = mq(["sizeof(char) is always 1.", "A double is 8 bytes on the lab machines."],
 [("Sizes", "1 + 8."), ("Output", "**9**.")],
 ["Used 4 for double.", "Counted elements, not bytes.", "Not the sum."])
Q["q9"] = mq(["Division rounds toward zero.", "The remainder has the sign of the left operand."],
 [("−7 / 2", "−3.5 → −3."), ("−7 % 2", "−1 (because 2 × (−3) − 1 = −7)."), ("Output", "**-3 -1**.")],
 ["Rounded down instead of toward zero.", "Remainder sign wrong.", "Rounded down."])
Q["q10"] = mq(["i++ gives the old value, then adds 1.", "What value does the multiplication see?"],
 [("Multiply", "i++ gives 3 → a = 6."), ("After", "i = 4."), ("Output", "**6 4**.")],
 ["That is ++i.", "i did change.", "Both wrong."])
Q["q11"] = mq(["&& binds tighter than ||.", "Group it: (x > 3 && x < 4) || x == 5."],
 [("Left group", "1 && 0 = 0."), ("Right", "x == 5 → 1."), ("Total", "0 || 1 = **1**.")],
 ["The || part is true.", "Logical operators give 0 or 1.", "C prints numbers, not true."])
Q["q12"] = mq(["&& stops early if the left side is 0.", "Does (a = 9) ever run?"],
 [("Short-circuit", "b = 0 → result 0 without evaluating the right side."), ("a", "Stays 2."), ("Output", "**0 2**.")],
 ["a = 9 never ran.", "r is 0.", "r is 0 or 1."])
Q["q13"] = mq(["Apply the compound assignments in order.", "Then take the remainder by 4."],
 [("x -= 3", "7."), ("x *= 2", "14."), ("14 % 4", "**2**.")],
 ["That is x itself.", "Not the remainder.", "Not the remainder."])
Q["q14"] = mq(["* and % before + and −.", "Then left to right."],
 [("b * 2", "4."), ("a % b", "1."), ("5 − 4 + 1", "**2**.")],
 ["Left to right without precedence.", "Wrong grouping.", "Wrong grouping."])
Q["q15"] = mq(["How many times is i modified in this one expression?", "C has a rule about that."],
 [("Count", "i++ and ++i both change i, plus the assignment."), ("Rule", "No sequence point → **undefined behaviour**.")],
 ["Any number is a guess.", "Any number is a guess.", "Any number is a guess."])
Q["q16"] = mq(["Width 4 pads with spaces.", "A minus sign moves the padding to the right."],
 [("%4d", "\"  12\"."), ("%-4d", "\"12  \"."), ("Output", "**[  12][12  ]**.")],
 ["Swapped.", "No zero flag.", "Width ignored."])
Q["q17"] = mq(["%.2f rounds to 2 decimals.", "%5.1f: 1 decimal, total width 5, spaces on the left."],
 [("%.2f of 2.346", "2.35."), ("%5.1f of 9.87", "\"9.9\" padded to 5 → \"  9.9\"."), ("Output", "**2.35|  9.9|**.")],
 ["printf rounds; it doesn't truncate.", "Width 5 adds spaces.", "Precision .2 shows two decimals."])
Q["q18"] = mq(["printf returns the number of characters it printed.", "\"abc\" has how many?"],
 [("Count", "3 (no newline here)."), ("Output", "**abc 3**.")],
 ["It returns the count, not 0.", "Count, not a success flag.", "There is no newline in \"abc\"."])
Q["q19"] = mq(["%x = hex, %o = octal, %% = a percent sign.", "26 = 16 + 10, 9 = 8 + 1."],
 [("%x of 26", "1a."), ("%o of 9", "11."), ("%d%%", "50%."), ("Output", "**1a 11 50%**.")],
 ["9 in octal is 11.", "26 in hex is 1a.", "%x doesn't add 0x."])
Q["q20"] = mq(["scanf writes the value somewhere.", "What does it need to know to write into n?"],
 [("Need", "scanf stores into memory, so it needs n's address."), ("Answer", "**scanf needs the address of n**: &n.")],
 ["%d reads integers.", "%d is the integer format.", "int is fine."])
Q["q21"] = mq(["scanf(\"%d %d\", &a, &b) after reading two numbers returns 2.", "It counts something."],
 [("Return", "**The number of items it read successfully**."), ("Use", "Check it to detect bad input.")],
 ["The value goes into the variable.", "That is not scanf's convention.", "Not characters."])
Q["q22"] = mq(["The f in fprintf means file.", "The FILE* comes first."],
 [("Order", "fprintf(file, format, values…)."), ("Answer", "**fprintf(f, \"x = %d\", 5);**")],
 ["printf has no file argument.", "fscanf reads.", "Arguments in the wrong order."])
Q["q23"] = mq(["Where is the first break?", "From case 3, execution falls through."],
 [("Start", "case 3 → prints 3."), ("Fall through", "case 5 → 5; default → d."), ("Output", "**35d**.")],
 ["No break after 3.", "Falls into default too.", "case 5 also runs."])
Q["q24"] = mq(["Look at the end of the if line.", "A lone ; is the whole body of the if."],
 [("Empty if", "The ; is the if's body: it does nothing."), ("Next lines", "printf(\"A\") and printf(\"B\\n\") always run."), ("Output", "**AB**.")],
 ["A is not inside the if.", "Both printf calls run.", "x doesn't matter."])
Q["q25"] = mq(["Each else pairs with the nearest unmatched if.", "Evaluate a > 2, then a > 5."],
 [("Outer", "4 > 2 → true."), ("Inner", "4 > 5 → false → its else → Y."), ("Outer else", "Skipped."), ("Output", "**Y**.")],
 ["Inner condition is false.", "Outer condition is true.", "Only one else runs."])
Q["q26"] = mq(["case 'B': has no code of its own.", "It falls into case 'C'."],
 [("Jump", "case 'B' → falls into case 'C'."), ("Run", "prints \"ok\", then break."), ("Output", "**ok**.")],
 ["That is case 'A'.", "break stops before default.", "break stops before default."])
Q["q27"] = mq(["7 % 2 = ?", "In C, a non-zero value is true."],
 [("Condition", "7 % 2 = 1 → true."), ("Choice", "**odd**.")],
 ["1 is true.", "The ternary gives a string.", "Not printed."])
Q["q28"] = mq(["List the values i takes.", "Stop when i > 10."],
 [("Values", "0, 3, 6, 9 (12 > 10 stops)."), ("Count", "**4**.")],
 ["Forgot i = 0.", "Not the count.", "12 is not ≤ 10."])
Q["q29"] = mq(["i grows by 4 before the check.", "continue skips the printf when i == 8."],
 [("i = 4", "Printed."), ("i = 8", "Skipped."), ("i = 12", "Printed; then 12 < 10 is false."), ("Output", "**4 12**.")],
 ["8 is skipped.", "12 is printed.", "0 is never printed."])
Q["q30"] = mq(["break leaves only the inner loop.", "Count s++ for each i."],
 [("i = 0", "j = 0 equals i → break: adds 0."), ("i = 1", "j = 0 adds 1, j = 1 breaks."), ("i = 2", "Adds 2."), ("Total", "**3**.")],
 ["break would never fire.", "Wrong count.", "s does increase."])
Q["q31"] = mq(["do-while runs before checking.", "Then 1 < 0?"],
 [("Body", "n = 1."), ("Test", "1 < 0 false → stop."), ("Output", "**1**.")],
 ["The body runs once.", "The condition fails at once.", "n only increases."])
Q["q32"] = mq(["The ; after the for line is the whole body.", "Follow i until i > 0 is false."],
 [("Values", "5, 3, 1, −1."), ("Stop", "−1 > 0 is false: i = **-1**.")],
 ["The loop continues past 1.", "i skips 0.", "The loop runs."])
Q["q33"] = mq(["Multiply k by 3 until it reaches 100.", "Count the iterations."],
 [("k", "3, 9, 27, 81, 243."), ("t", "5 iterations."), ("Output", "**243 5**.")],
 ["81 < 100 keeps going.", "5 iterations.", "k is a power of 3."])
Q["q34"] = mq(["Unlisted elements in an initialiser become 0.", "a = {1, 2, 0, 0, 0}."],
 [("a[1]", "2."), ("a[4]", "0."), ("Output", "**2 0**.")],
 ["They are zero, not garbage.", "a[1] is 2.", "a[4] is 0."])
Q["q35"] = mq(["sizeof a is bytes; sizeof a[0] is bytes per element.", "6 values listed."],
 [("Bytes", "6 × 4 = 24."), ("Count", "24 / 4 = **6**.")],
 ["That is bytes.", "That is bytes per element.", "Off by one."])
Q["q36"] = mq(["Row-major: m[0] then m[1].", "Flat index of m[1][1] = 1 × 3 + 1."],
 [("Flat layout", "1 2 3 4 5 6."), ("*(p + 4)", "5 = m[1][1]."), ("Output", "**5 5**.")],
 ["Index 3.", "Index 5.", "Second value wrong."])
Q["q37"] = mq(["Swap a[i] with a[3 − i] for i = 0 and 1.", "What does swapping both ends do?"],
 [("i = 0", "Swap a[0], a[3] → 4 2 3 1."), ("i = 1", "Swap a[1], a[2] → 4 3 2 1."), ("Output", "**4321**.")],
 ["Swaps happened.", "Only one swap.", "Wrong swap."])
Q["q38"] = mq(["Inside a function, int v[] is really a pointer.", "sizeof a pointer on 64-bit is 8."],
 [("sizeof(v)", "8 (a pointer)."), ("Divide", "8 / 4 = **2**.")],
 ["That only works where the array is declared.", "Not the result.", "That is sizeof the whole array."])
Q["q39"] = mq(["Valid indexes are 0 to 4.", "Does C check?"],
 [("Index 5", "Past the end."), ("C", "No bounds check: **undefined behaviour**.")],
 ["It compiles.", "The last element is a[4].", "Arrays can't grow."])
Q["q40"] = mq(["Row-major flat index = row × columns + column.", "6 columns."],
 [("Compute", "2 × 6 + 3 = **15**.")] + [("Check", "Row 2 starts at 12; + 3 = 15.")],
 ["Used 4 as the column count.", "Not the formula.", "Not the formula."])
Q["q41"] = mq(["sizeof counts the hidden '\\0'.", "strlen does not."],
 [("Bytes", "H e l l o \\0 → 6."), ("Length", "5."), ("Output", "**6 5**.")],
 ["sizeof includes '\\0'.", "strlen excludes it.", "Swapped."])
Q["q42"] = mq(["strcat appends to the end.", "Count the characters of the result."],
 [("Result", "\"CodeLab\"."), ("Length", "7."), ("Output", "**CodeLab 7**.")],
 ["strcat changed a.", "strlen excludes '\\0'.", "a keeps \"Code\"."])
Q["q43"] = mq(["strcmp: 0 if equal, negative if first < second, positive if first > second.", "Comparisons print 0 or 1."],
 [("Equal", "0."), ("\"abc\" < \"abd\"", "Negative → < 0 is 1."), ("\"b\" > \"a\"", "Positive → > 0 is 1."), ("Output", "**0 1 1**.")],
 ["Equal strings give 0.", "The comparisons are true.", "Equal strings give 0."])
Q["q44"] = mq(["sprintf writes text, not the sum.", "How many characters in \"4+5\"?"],
 [("Text", "\"4+5\"."), ("Length", "3."), ("Output", "**4+5 3**.")],
 ["It doesn't compute.", "3 characters.", "3 characters."])
Q["q45"] = mq(["A '\\0' ends a string.", "Index 4 of \"program\" is 'r'."],
 [("Change", "p r o g \\0 a m."), ("Output", "**prog**.")],
 ["The string was cut.", "printf stops at '\\0'.", "Not the start."])
Q["q46"] = mq(["The loop compares letters from both ends.", "Is \"level\" the same backwards?"],
 [("Pairs", "l–l, e–e (the middle v is skipped)."), ("ok", "Stays **1**.")],
 ["No mismatch occurs.", "ok is a flag.", "ok is an int."])
