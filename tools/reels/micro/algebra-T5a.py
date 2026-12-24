from dsl import *
V = Video("algebra-T5a", topic="T5", title="RSA: how it works", part="Part 1 of 2", next="Next: a full RSA question", poster=11)

# ---- hook
V.line("You want to send a secret to a shop you've never met. Everything you send, a stranger can read.",
       r"Send a *secret* while a stranger reads everything.",
       (.05, add("you", "icon", name="user", x=330, y=520, size=230, color=0, label="you", ls=48)), (.4, add("shop", "icon", name="store", x=1410, y=520, size=230, color=3, label="shop", ls=48)),
       (.5, add("ln", "arrow", **{"from": [490, 520], "to": [1250, 520]}, color="dim", width=7)), (.75, add("spy", "icon", name="eye", x=870, y=370, size=170, color=4, label="stranger", ls=44, over=True)),
       (.1, pip("wave")), (.85, pip("worried")), head=("The question", "A secret, with no shared key?"))
V.line("Agreeing on a key first doesn't work. The stranger would read the key too.",
       r"Sending a key first? The stranger reads *the key* too.",
       (.15, add("ky", "icon", name="key-round", x=870, y=640, size=130, color="yellow")), (.6, hl("spy")), (.75, cross("ky")), gap=.9)

# ---- intuition: open padlock
V.line("Here's the trick. The shop hands out open padlocks, and keeps the only key.",
       r"The shop hands out *open padlocks* and keeps the *only key*.",
       (0, clear()), (.35, add("lo", "icon", name="lock-open", x=520, y=500, size=300, color="cyan", label="public: everyone", ls=52)),
       (.8, add("k", "icon", name="key-round", x=1220, y=500, size=270, color="yellow", label="private: only the shop", ls=52)), head=("The idea", "An open padlock for everyone"))
V.line("Anyone can snap a padlock shut. That's encrypting. Only the key opens it again. That's decrypting.",
       r"Snap shut = *encrypt*. Open with the key = *decrypt*.",
       (.2, set_("lo", name="lock")), (.25, hl("lo", dur=2)), (.6, hl("k", dur=2.5)), (.62, pip("point", look=[1220, 500])), gap=.9)

# ---- the five key steps
V.line("RSA builds that padlock from numbers. Step one: the shop picks two primes. We take three and eleven.",
       r"Step 1: two *primes*, $p=3$ and $q=11$",
       (0, clear()), (.45, add("s", "steps", lines=[r"p&=3,\quad q=11", r"n&=3\cdot 11=33", r"\varphi(n)&=(3-1)(11-1)=20", r"e&=3,\quad \gcd(3,20)=1", r"d&=7,\quad 3\cdot 7=21\equiv 1\ (\mathrm{mod}\ 20)"], n=1, x=100, y=350, size=68)),
       (.45, pip("write")), head=("How it works", "Five steps to make the keys"))
V.line("Step two: multiply them. n is thirty-three.",
       r"Step 2: $n=p\cdot q=33$", (.35, set_("s", n=2)))
V.line("Step three: phi of n. It counts the numbers below n that share no factor with n. For two primes: p minus one, times q minus one. Twenty.",
       r"Step 3: *$\varphi(n)=(p-1)(q-1)$*. How many share no factor with $n$.",
       (.12, set_("s", n=3)), (.6, hl("s", line=2, dur=3)), gap=.8)
V.line("Step four: choose e that shares no factor with phi. Only then can it be undone. Three works: the gcd of three and twenty is one.",
       r"Step 4: choose $e$ with *$\gcd(e,\varphi(n))=1$*",
       (.12, set_("s", n=4)), (.6, hl("s", line=3, dur=3)))
V.line("Step five: d is the inverse of e, mod phi. Three times seven is twenty-one, one more than twenty. So d is seven.",
       r"Step 5: $d=e^{-1} \bmod \varphi(n)$, so *$d=7$*.",
       (.12, set_("s", n=5)), (.4, hl("s", line=4, dur=3)), (.9, pip("nod")), gap=.8)
V.line("Now sort them. n and e are the open padlock: tell everyone. p, q, phi and d stay secret.",
       r"Public: *$n$ and $e$*. Secret: $p,\ q,\ \varphi(n),\ d$.",
       (.2, add("pub", "box", x=1290, y=350, w=500, h=140, label="public: the padlock", value=r"$n=33,\; e=3$", color=0, size=60, ls=40)),
       (.65, add("pri", "box", x=1290, y=580, w=500, h=140, label="private: the key", value=r"$d=7$", color=2, size=60, ls=40)), gap=.9)

# ---- use it
V.line("Lock the message four with the public numbers. Four to the power e: sixty-four. Minus thirty-three, that's thirty-one.",
       r"Encrypt $m=4$: *$c=m^e \bmod n$*",
       (0, clear()), (.1, add("lk", "icon", name="lock", x=250, y=390, size=150, color="cyan")), (.3, add("en", "steps", lines=[r"c&=m^e=4^3=64", r"&\equiv 64-33=31"], n=1, x=430, y=370, size=84)), (.7, set_("en", n=2)),
       head=("Use it", "Lock with e, open with d"))
V.line("The shop opens it with d: thirty-one to the seventh. Thirty-one is just two below thirty-three, so use minus two.",
       r"Decrypt: *$m=c^d \bmod n$*. Trick: $31\equiv -2$.",
       (.1, add("ko", "icon", name="key-round", x=250, y=680, size=150, color="yellow")), (.25, add("de", "steps", lines=[r"m&=c^d=31^7\equiv(-2)^7", r"&=-128\equiv -128+4\cdot 33=4"], n=1, x=430, y=650, size=84)), (.6, hl("de", line=0, dur=2)))
V.line("Minus one hundred twenty-eight. Add four times thirty-three, and there's our four again.",
       r"$-128+132=$ *4*. The message is back!",
       (.1, set_("de", n=2)), (.85, pip("cheer")), gap=1)

# ---- why
V.line("Why does it come back? We raised four to the third, then to the seventh. Together that's four to the twenty-one.",
       r"Why? $(4^3)^7=4^{3\cdot 7}=$ *$4^{21}$*",
       (0, clear()), (.08, add("w", "steps", lines=[r"(4^3)^7&=4^{21}", r"&=4^{20}\cdot 4", r"&\equiv 1\cdot 4=4"], n=1, x=880, y=430, size=100)), (.1, pip("think")), head=("Why it works", "One full lap, plus one"))
V.line("Euler's theorem: if m and n share no factor, m to the power phi is one. So four to the twenty is one.",
       r"*Euler*: $m^{\varphi(n)}\equiv 1$ if $\gcd(m,n)=1$. So $4^{20}\equiv 1$.",
       (0, add("r", "ring", n=20, r=235, size=34, at=0, label="exponent", x=460, y=570)), (.3, set_("r", step=20)), (.65, set_("w", n=2)), (.8, hl("w", line=1, dur=2)))
V.line("So twenty-one steps are one full lap, plus one. One times four is four. That's exactly why e times d must be one, mod phi.",
       r"One lap, plus one: that's why *$e\cdot d\equiv 1 \pmod{\varphi(n)}$*.",
       (.1, set_("r", step=1)), (.25, set_("r", mark={1: 3})), (.42, set_("w", n=3)), (.6, pip("nod")), gap=1)

# ---- safe + takeaway
V.line("And why is it safe? To get d you need phi, and for phi you need p and q. Splitting thirty-three is easy. Splitting a number with six hundred digits is hopeless.",
       r"To find $d$ you need $\varphi(n)$, so you must *split $n$ into $p\cdot q$*.",
       (0, clear()), (.12, add("b3", "box", x=1230, y=480, w=300, h=150, value="$d$", color=2, size=84)), (.27, add("b2", "box", x=750, y=480, w=300, h=150, value=r"$\varphi(n)$", size=84)), (.27, add("a2", "arrow", **{"from": [1065, 555], "to": [1215, 555]}, color="dim", width=8)),
       (.4, add("b1", "box", x=270, y=480, w=300, h=150, value="$p,\\ q$", size=84)), (.4, add("a1", "arrow", **{"from": [585, 555], "to": [735, 555]}, color="dim", width=8)),
       (.8, add("no", "text", text="600 digits: nobody can split it", x=900, y=770, size=60, align="center", color=4)), (.8, set_("b1", color=4)), head=("Why it's safe", "Splitting n is too hard"), gap=.9)
V.line("Remember: encrypt with e, decrypt with d. Both powers are mod n. But d itself is found mod phi.",
       r"Powers are mod *$n$*. But $d$ is found mod *$\varphi(n)$*.",
       (0, clear()), (.1, add("f1", "tex", tex=r"c=m^e \bmod n", x=870, y=400, size=110, align="center")), (.3, add("f2", "tex", tex=r"m=c^d \bmod n", x=870, y=570, size=110, align="center")),
       (.72, add("f3", "tex", tex=r"d=e^{-1}\bmod \varphi(n)", x=870, y=750, size=110, align="center", color="cyan")), (.8, pip("cheer")), head=("Remember", "Lock with e, open with d", 3))

V.notes(understand="The public pair (n, e) is an open padlock that anyone can snap shut. Only the owner has the key d. Going to the power e and then d gives m to the power e·d, which is one more than whole laps of φ(n), so m comes back.",
        remember=["**Keys:** primes p, q → n = p·q → φ(n) = (p − 1)(q − 1) → e with gcd(e, φ(n)) = 1 → d = e⁻¹ mod φ(n).",
                  "**Public:** n and e. **Secret:** p, q, φ(n) and d.",
                  "**Encrypt** c = mᵉ mod n, **decrypt** m = c^d mod n. Safe because nobody can factor a huge n."],
        trap="Computing d mod n. The inverse d belongs to φ(n); only the messages live mod n.",
        check=("RSA with p = 3, q = 11 and e = 7. Find d, then decrypt c = 31.", "φ(33) = 2·10 = 20 and 7·3 = 21 ≡ 1, so d = 3. 31 ≡ −2, so 31³ ≡ −8 ≡ 25 (mod 33). The message is 25."))
V.save()
