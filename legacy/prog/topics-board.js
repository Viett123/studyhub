/* board captures: final-exam topic list (3 Dec) and lab slide (29 Oct); every output compiled and run with gcc */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push.apply(window.TOPICS, [
{
"id": "C17",
"part": "Basics",
"title": "gcc, -Wall, the build stages and gdb",
"nutshell": "**gcc -Wall file.c -o prog && ./prog** compiles with all common warnings, then runs only if compiling worked. The build has four stages you can stop at: **-E** preprocess, **-S** assembly (.s), **-c** object file (.o), and no flag = linked program. **gdb** runs the program step by step (compile with **-g** first).",
"explain": [
{
"h": "The four stages (board, 17 Sep)"
},
{
"ol": [
"**Preprocess** `gcc -E t.c`: pastes #include files, replaces #define macros, drops comments. Output is still C.",
"**Compile** `gcc -S t.c` → **t.s**: assembly for your CPU.",
"**Assemble** `gcc -c t.c` → **t.o**: machine code, but calls like printf are not connected yet.",
"**Link** `gcc t.o -o t`: joins your .o with the C library → a program you can run."
]
},
"`&&` in the shell means: run the right side only if the left side succeeded. So a compile error stops `./prog` from running an old version.",
{
"note": "**-Wall** does not stop compiling; it prints warnings. Treat every warning as a bug until you know why it is there: `=` in an if, an unused or uninitialised variable, a wrong printf specifier."
},
{
"h": "gdb in 6 commands"
},
{
"table": {
"head": [
"Command",
"What it does"
],
"rows": [
[
"gcc -g -Wall t.c -o t",
"build with debug info"
],
[
"gdb ./t",
"start gdb"
],
[
"break main  (b 12)",
"stop at main (or at line 12)"
],
[
"run  (r)",
"start the program"
],
[
"next (n) / step (s)",
"next line / go into the function"
],
[
"print x  (p x)",
"show a variable; p *ptr, p arr[2]"
],
[
"backtrace (bt)",
"after a crash: which function, which line"
]
]
}
}
],
"example": [
{
"code": {
"text": "#include <stdio.h>\nint main(void){\n    int x;\n    if (x = 5) printf(\"five\\n\");\n    return 0;\n}",
"cap": "gcc -Wall warns: suggest parentheses around assignment used as truth value [-Wparentheses]. It still compiles and prints five, because x = 5 has value 5 (true)."
}
}
],
"exercises": [
{
"q": "Which command gives you the assembly file t.s, and which gives the object file t.o?",
"a": [
"`gcc -S t.c` makes **t.s**. `gcc -c t.c` makes **t.o**. Order of stages: -E (C after preprocessing) → -S → -c → link."
]
},
{
"q": "You type `gcc -Wall t.c -o t && ./t` and gcc prints an **error**. What happens to ./t?",
"a": [
"It does **not** run, because `&&` only runs the right side when gcc succeeded. (A **warning** alone does not stop it: the program is built and runs.)"
]
},
{
"q": "Your program crashes with \"Segmentation fault\". Which gdb steps find the line?",
"a": [
"1) Rebuild with **-g**. 2) `gdb ./t`, then `run`. 3) After the crash type `bt` (backtrace): it shows the function and line. 4) `print` the pointers on that line, often one is NULL or freed."
]
}
],
"real": "In the lab you SSH to the course server from VS Code and compile there with exactly this command. The lecturer said to type code yourself because you must remember it for the final.",
"visual": [
{
"table": {
"head": [
"Flag",
"Stops after",
"Output file"
],
"rows": [
[
"-E",
"preprocessing",
"printed to screen"
],
[
"-S",
"compiling",
"t.s (assembly)"
],
[
"-c",
"assembling",
"t.o (object)"
],
[
"(none)",
"linking",
"a.out or -o name"
]
]
}
}
]
},
{
"id": "E2",
"part": "Exam prep",
"title": "Final exam topic list (board, 3 Dec) and write-from-memory drill",
"nutshell": "The lecturer's slide \"Final exam topics (cont.)\" lists: **preprocessor** (macros, #ifdef, #define), **functions** (main with/without arguments, call by value, call by reference with pointers), **recursion**, **pointers** (incl. double pointers and function pointers), **struct/typedef**, **malloc/free**, **linked lists**. The lab slide said: type code yourself, you **must remember it for the final exam**. So train two skills: reading code fast, and writing these patterns from memory.",
"explain": [
{
"table": {
"head": [
"Board item",
"Guide topic",
"Must be able to write"
],
"rows": [
[
"Preprocessor: macros, ifdef, define",
"C16",
"MAX macro with brackets, #ifdef DEBUG"
],
[
"main with / without arguments",
"C9",
"argc / argv loop"
],
[
"Call by value / by reference",
"C9",
"swap(int *, int *)"
],
[
"Recursive functions",
"C10",
"base case + smaller call"
],
[
"Double pointers, function pointers",
"C12",
"int **p, int (*f)(int)"
],
[
"struct, typedef",
"C14",
"typedef struct {…} T; and ->"
],
[
"malloc, free",
"C13",
"malloc(n*sizeof), check, free once"
],
[
"Linked lists",
"C15",
"push_front, print loop, free loop"
],
[
"Compile and debug",
"C17",
"gcc -Wall … && ./…, gdb"
]
]
}
},
{
"note": "This slide is \"(cont.)\": the first half of the list (likely the basics: types, operators, I/O, control flow, arrays, strings) was not captured. Those are topics C1–C8 here, so keep them in your review."
},
"How to use the drill below: cover the answer, write the code on paper (or in the editor without autocomplete), then compare. Mark it **Hard** in review if you needed to look."
],
"example": [
"**The whole list in one program:** the linked-list exercise below uses struct, typedef, malloc, free and a double pointer at once. If you can write it cold in 5 minutes, you are ready for most of the list."
],
"exercises": [
{
"q": "From memory (call by reference). Write `swap` so that `swap(&a,&b)` exchanges two ints, and a main that prints `a=2 b=1` for a=1, b=2.",
"a": [
{
"code": {
"text": "void swap(int *x, int *y){ int t = *x; *x = *y; *y = t; }\nint main(void){ int a = 1, b = 2; swap(&a, &b); printf(\"a=%d b=%d\\n\", a, b); return 0; }",
"cap": "One correct version (compiled and run; it prints: a=2 b=1)"
}
},
"The function receives **addresses**; `*x` is the caller's variable. Without pointers it would swap copies only (topic C9)."
]
},
{
"q": "From memory (main with arguments). Write a main that prints how many arguments it got and then each one on its own line, skipping the program name.",
"a": [
{
"code": {
"text": "int main(int argc, char *argv[]){\n    printf(\"%d\\n\", argc - 1);\n    for (int i = 1; i < argc; i++) printf(\"%s\\n\", argv[i]);\n    return 0;\n}",
"cap": "One correct version (compiled and run; it prints: 2 / red / blue)"
}
},
"Run as `./prog red blue`: argc is 3 because **argv[0] is the program name**, so start the loop at 1."
]
},
{
"q": "From memory (recursion). Write a recursive `int sum_digits(int n)` (n ≥ 0) and print sum_digits(4096).",
"a": [
{
"code": {
"text": "int sum_digits(int n){\n    if (n < 10) return n;              /* base case */\n    return n % 10 + sum_digits(n / 10);\n}\nint main(void){ printf(\"%d\\n\", sum_digits(4096)); return 0; }",
"cap": "One correct version (compiled and run; it prints: 19)"
}
},
"Two parts every time: a **base case** that stops, and a call on a **smaller** input (n/10). 4+0+9+6 = 19 (topic C10)."
]
},
{
"q": "From memory (double pointer). Write `void make(int **p, int n)` that mallocs n ints, fills them with 0..n-1, and stores the block in the caller's pointer. Print the 3rd value and free.",
"a": [
{
"code": {
"text": "void make(int **p, int n){\n    *p = malloc(n * sizeof(int));\n    for (int i = 0; i < n; i++) (*p)[i] = i;\n}\nint main(void){\n    int *a = NULL;\n    make(&a, 5);\n    printf(\"%d\\n\", a[2]);\n    free(a);\n    return 0;\n}",
"cap": "One correct version (compiled and run; it prints: 2)"
}
},
"To change the caller's **pointer** you need its address: an `int **`. Note the brackets in `(*p)[i]`: `*p[i]` would mean `*(p[i])` (topic C12)."
]
},
{
"q": "From memory (function pointer). Write `apply(int (*f)(int), int x)` that returns f(x), and call it with a function `twice`.",
"a": [
{
"code": {
"text": "int twice(int x){ return 2 * x; }\nint apply(int (*f)(int), int x){ return f(x); }\nint main(void){ printf(\"%d\\n\", apply(twice, 21)); return 0; }",
"cap": "One correct version (compiled and run; it prints: 42)"
}
},
"Read `int (*f)(int)` as: f is a pointer to a function taking int and returning int. The function name `twice` is already its address."
]
},
{
"q": "From memory (struct + typedef + malloc). Define `typedef struct { char name[20]; int score; } Student;`, malloc one Student, fill it with \"An\" and 9, print it, free it.",
"a": [
{
"code": {
"text": "typedef struct { char name[20]; int score; } Student;\nint main(void){\n    Student *s = malloc(sizeof(Student));\n    strcpy(s->name, \"An\");\n    s->score = 9;\n    printf(\"%s %d\\n\", s->name, s->score);\n    free(s);\n    return 0;\n}",
"cap": "One correct version (compiled and run; it prints: An 9)"
}
},
"Use `->` through a pointer (`s->score` is `(*s).score`). Use **strcpy** for the array member: `s->name = \"An\"` does not compile (topics C13, C14)."
]
},
{
"q": "From memory (linked list). Write a Node struct, `push_front`, a print loop and a free loop. Push 3, 2, 1 so it prints `1 2 3`.",
"a": [
{
"code": {
"text": "typedef struct Node { int val; struct Node *next; } Node;\nvoid push_front(Node **head, int v){\n    Node *n = malloc(sizeof(Node));\n    n->val = v; n->next = *head; *head = n;\n}\nint main(void){\n    Node *head = NULL;\n    push_front(&head, 3); push_front(&head, 2); push_front(&head, 1);\n    for (Node *p = head; p != NULL; p = p->next) printf(\"%d \", p->val);\n    printf(\"\\n\");\n    while (head) { Node *t = head; head = head->next; free(t); }\n    return 0;\n}",
"cap": "One correct version (compiled and run; it prints: 1 2 3 )"
}
},
"Every exam list item meets here: struct, typedef, malloc, free, a **double pointer** (`Node **head`, so push_front can change head). Free with a temp pointer: after `free(head)` you may not read `head->next` (topic C15)."
]
},
{
"q": "From memory (preprocessor). Write a macro MAX(a,b) that is safe inside bigger expressions, and use #ifdef DEBUG to print a message only when DEBUG is defined.",
"a": [
{
"code": {
"text": "#define MAX(a, b) ((a) > (b) ? (a) : (b))\n#define DEBUG\nint main(void){\n#ifdef DEBUG\n    printf(\"debug on\\n\");\n#endif\n    printf(\"%d\\n\", 2 * MAX(3, 7));\n    return 0;\n}",
"cap": "One correct version (compiled and run; it prints: debug on / 14)"
}
},
"Brackets around **each parameter and the whole body**, otherwise `2 * MAX(3,7)` could expand wrongly. Remove `#define DEBUG` (or compile without `-DDEBUG`) and the debug line disappears before compiling (topic C16)."
]
}
],
"real": "Writing from memory (retrieval practice) makes code stick far better than re-reading it, and it is exactly what the lab told you to do.",
"visual": []
}
]);
