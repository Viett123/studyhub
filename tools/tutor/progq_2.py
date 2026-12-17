from h import mq
Q = {}
M = {"prog": Q}

Q["q47"] = mq(["s is an array; \"yes\" is another array somewhere in memory.", "What does == compare for arrays?"],
 [("==", "Compares the two **addresses**, not the characters."), ("Fix", "strcmp(s, \"yes\") == 0.")],
 ["== works on chars.", "It compares addresses.", "It compiles."])
Q["q48"] = mq(["strcmp compares character codes.", "'A' = 65, 'a' = 97."],
 [("First letters", "65 < 97 → a < b."), ("strcmp < 0", "True → **1**.")],
 ["The comparison is true.", "A comparison gives 0 or 1.", "That is the difference, not the comparison."])
Q["q49"] = mq(["inc gets a copy of x.", "Does changing the copy change x?"],
 [("Calls", "Each inc changes its own n."), ("x", "Stays **1**.")],
 ["Would need a pointer.", "Would need a pointer.", "x isn't decreased."])
Q["q50"] = mq(["Now inc gets x's address.", "(*n)++ changes x itself."],
 [("Calls", "1 → 2 → 3."), ("Output", "**3**.")],
 ["The pointer version changes x.", "Two calls.", "Two calls."])
Q["q51"] = mq(["static keeps c between calls.", "c-- returns the old value, then subtracts 1."],
 [("Returns", "10, 9, 8."), ("Printed", "**8**.")],
 ["static keeps counting.", "Too far.", "That is the second call."])
Q["q52"] = mq(["h changes the global g.", "main prints its own local g."],
 [("h()", "Global g = 5."), ("main", "Local g = 2 is printed: **2**.")],
 ["That is the global.", "Not computed.", "That is the old global."])
Q["q53"] = mq(["argv[0] is the program name.", "argc counts it too."],
 [("argv", "{\"./prog\", \"alpha\", \"beta\"}."), ("Answer", "argc = **3**, argv[1] = **\"alpha\"**.")],
 ["argc counts the program name.", "argv[1] is the first argument.", "Both wrong."])
Q["q54"] = mq(["When does x stop existing?", "What does the caller get back?"],
 [("Lifetime", "x disappears when bad returns."), ("Problem", "**It returns the address of a local variable that no longer exists**.")],
 ["It compiles (with a warning).", "Functions can return pointers.", "It is a bug."])
Q["q55"] = mq(["f(n) = n + f(n − 1), and f(0) = 0.", "Add 5 down to 0."],
 [("Expand", "5 + 4 + 3 + 2 + 1 + 0."), ("Sum", "**15**.")],
 ["Only the first term.", "That is 5!.", "Missing 5."])
Q["q56"] = mq(["It prints before and after the recursive call.", "Trace r(3) down to r(0)."],
 [("Going down", "3, 2, 1."), ("Coming back", "1, 2, 3."), ("Output", "**321123**.")],
 ["Misses the second prints.", "Reversed.", "r(0) prints nothing."])
Q["q57"] = mq(["p(b, e) = b × p(b, e − 1); p(b, 0) = 1.", "3 to the power 4."],
 [("Expand", "3 × 3 × 3 × 3 × 1."), ("Value", "**81**.")],
 ["3 × 4.", "4³.", "3³."])
Q["q58"] = mq(["g(0) = g(1) = 1.", "Build up: g(2), g(3), g(4), g(5)."],
 [("Values", "1, 1, 2, 3, 5, 8."), ("g(5)", "**8**.")],
 ["That is g(4).", "That is g(6).", "Not this sequence."])
Q["q59"] = mq(["Each call uses some stack memory.", "What happens when it never stops calling?"],
 [("Growth", "Calls pile up on the stack."), ("Result", "**Stack overflow: the program crashes**.")],
 ["It compiles.", "No automatic return.", "Every call uses memory."])
Q["q60"] = mq(["a + 1 points at a[1].", "p + 2 moves 2 elements further."],
 [("*p", "a[1] = 4."), ("*(p + 2)", "a[3] = 8."), ("Output", "**4 8**.")],
 ["That is a[0], a[2].", "p + 2 is a[3].", "Adds to the value instead of the address."])
Q["q61"] = mq(["*++p: increment p first, then read.", "Where does p point afterwards?"],
 [("++p", "p → a[1]."), ("Read", "v = 2; *p = 2."), ("Output", "**2 2**.")],
 ["That is *p++.", "p moved only once.", "p moved."])
Q["q62"] = mq(["++*p: increment the value p points at.", "p points at a[0]."],
 [("Change", "a[0] = 2."), ("v", "2."), ("Output", "**2 2**.")],
 ["a[0] did change.", "v is the new value.", "p didn't move."])
Q["q63"] = mq(["*p is x.", "So the line is x = x * x."],
 [("Compute", "3 × 3 = 9."), ("x", "**9**.")],
 ["x changed.", "That is x + x.", "*p is a value."])
Q["q64"] = mq(["Subtracting pointers counts elements.", "Indexes 5 and 1."],
 [("Compute", "5 − 1 = **4**.")] + [("Not bytes", "It would be 16 bytes.")],
 ["That is bytes.", "Off by one.", "Wrong."])
Q["q65"] = mq(["p walks forward until *p is '\\0'.", "How far is that from the start?"],
 [("Walk", "p stops at index 3 (the '\\0')."), ("p − s", "**3**: the string length.")],
 ["Includes '\\0'.", "p moved.", "Off by one."])
Q["q66"] = mq(["An array name stands for a fixed address.", "Can you change a fixed address?"],
 [("Rule", "**An array name is a constant address and cannot be changed**."), ("Fix", "int *p = a; p++;")],
 ["Not the reason.", "Not the reason.", "It is illegal."])
Q["q67"] = mq(["q → p → x at first.", "*q = &y changes p."],
 [("*q = &y", "p now points at y."), ("**q = 5", "y = 5."), ("Output", "**1 5**.")],
 ["x was not changed.", "y changed.", "Both wrong."])
Q["q68"] = mq(["f points to add.", "Evaluate the inner call first."],
 [("Inner", "f(3, 4) = 7."), ("Outer", "f(2, 7) = **9**.")],
 ["Only the inner call.", "Multiplied.", "Wrong."])
Q["q69"] = mq(["run applies g twice.", "sq twice, then neg twice."],
 [("sq", "2 → 4 → 16."), ("neg", "2 → −2 → 2."), ("Output", "**16 2**.")],
 ["Applied once.", "sq twice is 16.", "neg twice gives 2."])
Q["q70"] = mq(["Read from the name outward: (*f) means f is a pointer.", "Then (int) and int: to a function taking int, returning int."],
 [("Read it", "f is a pointer → to a function taking int → returning int."), ("Answer", "**Pointer to a function taking an int and returning an int**.")],
 ["That is int *f(int).", "Not an array.", "That is int *f."])
Q["q71"] = mq(["n[i] is a string; n[i][j] is a character.", "*(n[2] + 1) is the second letter of \"blue\"."],
 [("n[0][0]", "'r'."), ("*n[1]", "'g'."), ("*(n[2] + 1)", "'l'."), ("Output", "**rgl**.")],
 ["Third is the second letter of blue.", "Wrong string.", "Wrong string."])
Q["q72"] = mq(["q = p copies the address, not the data.", "So q[1] = 20 changes p[1]."],
 [("Shared block", "p and q point to the same memory."), ("Sum", "1 + 20 + 3 = **24**.")],
 ["p[1] changed.", "Not a single element.", "It is well defined."])
Q["q73"] = mq(["calloc zero-fills.", "Only a[2] is changed."],
 [("a[0]", "0."), ("a[2]", "7."), ("Output", "**0 7**.")],
 ["calloc zeroes.", "a[0] is 0.", "a[2] was set."])
Q["q74"] = mq(["Dangling = hanging onto something that is gone.", "Gone after free."],
 [("Definition", "**A pointer that still holds the address of freed memory**."), ("Fix", "Set it to NULL after free.")],
 ["NULL is safe.", "Static memory is valid.", "Not a definition."])
Q["q75"] = mq(["Leak = memory you can never free again.", "Lost pointer, no free."],
 [("Definition", "**malloc, then lose the pointer without free**.")] + [("Others", "Double free, buffer overflow, use-after-free.")],
 ["Double free.", "Buffer overflow.", "Use-after-free."])
Q["q76"] = mq(["What does malloc return when it fails?", "Check before using."],
 [("Failure", "malloc returns NULL."), ("So", "**Check that p is not NULL**.")],
 ["Not meaningful.", "sizeof(p) is the pointer size.", "It can fail."])
Q["q77"] = mq(["realloc keeps 1, 2, 3.", "Then two zeros are added."],
 [("Values", "1, 2, 3, 0, 0."), ("Sum", "**6**.")],
 ["Old values kept.", "Only 1..5 if filled.", "Not the sum."])
Q["q78"] = mq(["y = x copies the struct.", "Changing y.a doesn't affect x."],
 [("Copy", "y = {1, 2}."), ("Change", "y.a = 9."), ("Output", "**1 9**.")],
 ["x is separate.", "y.a changed.", "Swapped."])
Q["q79"] = mq(["f gets a pointer: changes are real.", "Multiply by 3 twice."],
 [("Calls", "4 → 12 → 36."), ("Output", "**36**.")],
 ["Changes are real.", "Two calls.", "Not ×2."])
Q["q80"] = mq(["p++ moves to the next struct in the array.", "`p->x` and `(*p).y` read fields of ps[1]."],
 [("p", "ps[1] = {3, 4}."), ("Output", "**3 4**.")],
 ["p moved.", "Mixed elements.", "Wrong."])
Q["q81"] = mq(["Through a pointer, use `->`.", ". binds tighter than *."],
 [("Rule", "`p->n` is `(*p).n`."), ("Answer", "`p->n`.")],
 ["p is a pointer, not a struct.", "Means *(p.n).", "Gives an address."])
Q["q82"] = mq(["typedef makes a new name for a type.", "No variable, no memory."],
 [("Effect", "**You can write Node instead of struct node**.")] + [("Nothing else", "No variable, no allocation.")],
 ["No variable.", "No allocation.", "Uses the existing struct."])
Q["q83"] = mq(["Walk the list from a, following nx.", "Add each d."],
 [("Walk", "10 → 20 → 30."), ("Sum", "**60**.")],
 ["Only the first.", "Only the last.", "Missing one."])
Q["q84"] = mq(["push inserts at the front.", "Pushed 1, 2, 3."],
 [("List", "3 → 2 → 1."), ("Read", "`h->d` = 3; `h->nx->nx->d` = 1."), ("Output", "**3 1**.")],
 ["Reversed.", "Second is 1.", "Wrong."])
Q["q85"] = mq(["`h = h->nx` drops the first node.", "Count the rest."],
 [("Remaining", "2 → 3."), ("k", "**2**.")],
 ["First was dropped.", "Two remain.", "Two remain."])
Q["q86"] = mq(["Free a node only after you no longer need its next pointer.", "Save, link around, free."],
 [("Save", "`tmp = prev->next;`"), ("Link around", "`prev->next = tmp->next;`"), ("Free", "`free(tmp);`")],
 ["Reads freed memory.", "Cuts off the rest of the list.", "Frees the wrong node."])
Q["q87"] = mq(["To change the caller's pointer, pass its address.", "head is a pointer, so its address is struct node **."],
 [("Need", "Insert-at-front changes the head."), ("So", "**It can change the caller's head pointer**.")],
 ["Not true.", "Not an array.", "Not related."])
Q["q88"] = mq(["Write the macro out as text.", "2 * 3 + 1 + 3 + 1 with normal precedence."],
 [("Expand", "2 * 3 + 1 + 3 + 1."), ("Compute", "6 + 1 + 3 + 1 = **11**.")],
 ["Would need brackets.", "Wrong.", "Wrong."])
Q["q89"] = mq(["Expand: i + 1 * i + 1.", "* first."],
 [("Expand", "2 + 1 × 2 + 1."), ("Compute", "**5**.")],
 ["Would need brackets.", "Wrong.", "Wrong."])
Q["q90"] = mq(["Expand: (2 + 3 * 4).", "* before +."],
 [("Expand", "(2 + 3 * 4)."), ("Compute", "**14**.")],
 ["Would need brackets around l.", "Wrong.", "Wrong."])
Q["q91"] = mq(["Is FAST defined anywhere?", "#else is used when it isn't."],
 [("FAST", "Not defined."), ("Compiled", "Only the #else part: **slow**.")],
 ["FAST isn't defined.", "Only one branch is compiled.", "One branch is compiled."])
Q["q92"] = mq(["N is replaced by 10 before compiling.", "Elements = bytes / bytes per element."],
 [("Array", "int x[10]."), ("Count", "**10**.")],
 ["That is bytes per element.", "Macros are replaced.", "That is bytes."])
Q["q93"] = mq(["Think of including the same header twice.", "The guard skips it the second time."],
 [("First include", "MY_H not defined → define it, include the content."), ("Second include", "MY_H defined → skip: **stops the header being included twice**.")],
 ["Not always skipped.", "Not a function.", "Not required for .c files."])
