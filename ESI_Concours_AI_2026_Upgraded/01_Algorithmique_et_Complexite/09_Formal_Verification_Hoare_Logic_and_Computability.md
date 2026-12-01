---
title: Formal Verification (Hoare Logic), Computability, and Prolog Resolution
aliases:
  - Hoare Logic
  - Loop Invariants
  - Computability
  - Halting Problem
  - Prolog Unification
tags:
  - algo-complexity
  - hoare-logic
  - computability
  - thp
  - crp
  - esi-concours
module: CRP / THP
importance: high
status: complete
---

# Formal Verification (Hoare Logic), Computability, and Prolog

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 2 (ESI 2CS CRP / 1CS THP, 1h30–2h00)**
> Unlike generic CS curricula, ESI's **CRP** module tests **Hoare Logic $\{E\}\,P\,\{S\}$ formal proofs**, **Fixed-Point Semantics** of recursion, and **Prolog SLD-resolution**, while **1CS THP** (and past 2006–2016 Doctorat concours) heavily tests **Chomsky Hierarchy, DFA Minimization, CFG Ambiguity, Automata $\leftrightarrow$ Regex, Primitive Recursive functions, and Undecidability**. Do not overlook these—they regularly account for 25–40% of theoretical exam marks!

## Prerequisites & Connections
- [Recursion Complexity & Substitution](01_Asymptotic_Analysis_Recurrences_and_Amortized.md)
- [CSP & Logic Search in Prolog](06_State_Space_Search_AStar_Games_and_CSP.md)
- [Turing Machines & P/NP](07_Complexity_Classes_Reductions_and_NP_Completeness.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Hoare Logic (`{E} P {S}`):** Think of a program as a **contract**: if precondition $E$ holds before running $P$ (and the loop exits), postcondition $S$ MUST hold afterward. The only creative step in every proof is choosing the **loop invariant $I$**—the condition that stays true before, after every iteration, and at exit!

---

## 1. Hoare Logic (Logique de Hoare — Program Verification)

A **Hoare Triple** $E \{ P \} S$ (or $\{E\}\,P\,\{S\}$) expresses a correctness specification:
- **Partial Correctness (*Calcul partiel*):** Whenever precondition $E$ holds before executing $P$, **if $P$ terminates**, then postcondition $S$ holds upon termination. *(Note: an infinite loop `while (1=1) x := x` partially satisfies `E {P} S` for ANY $E, S$! — tested in ESI CRP 2022–2023!)*
- **Total Correctness (*Calcul exact / total*):** Partial correctness **plus** guaranteed termination ($P$ halts on every input satisfying $E$).

### Axioms & Inference Rules (`ESI CRP` Standard Notation)

1. **Assignment Axiom (`AFF`):**
   $$S[x \leftarrow e]\; \{\, x \leftarrow e \,\}\; S$$
   *(Substitute $e$ for every free occurrence of $x$ in $S$.)*
2. **Consequence Rules (`IMP1` / `IMP2`):**
   $$\frac{E \implies E',\quad E' \{P\} S}{E \{P\} S} \;\text{(IMP1)} \qquad \frac{E \{P\} S',\quad S' \implies S}{E \{P\} S} \;\text{(IMP2)}$$
3. **Composition Rule (`SEQ`):**
   $$\frac{E \{P_1\} F,\quad F \{P_2\} S}{E \{\, P_1 ; P_2 \,\} S}$$
4. **Conditional Rules (`CND1` / `CND2`):**
   $$\frac{(E \land B) \{P_1\} S,\quad (E \land \neg B) \{P_2\} S}{E \{\,\text{SI } B \text{ ALORS } P_1 \text{ SINON } P_2 \,\} S} \;\text{(CND2)}$$
   $$\frac{(E \land B) \{P_1\} S,\quad (E \land \neg B) \implies S}{E \{\,\text{SI } B \text{ ALORS } P_1 \,\} S} \;\text{(CND1)}$$
5. **While Loop Rule (`ITE` — Partial Correctness with Loop Invariant $I$):**
   $$\frac{(I \land B)\; \{P\}\; I}{I\; \{\,\text{TQ } B \text{ FAIRE } P \text{ FTQ}\,\}\; (I \land \neg B)}$$
   To prove $E \{\,\text{TQ } B \text{ FAIRE } P \text{ FTQ}\,\} S$, find a **loop invariant** $I$ satisfying:
   - **Initialization (`IMP1`):** $E \implies I$
   - **Maintenance (`ITE`):** $(I \land B) \{P\} I$
   - **Exit (`IMP2`):** $(I \land \neg B) \implies S$
   - **Termination (for Total Correctness):** Define an integer **loop variant** $V \in \mathbb{Z}$ such that $(I \land B) \implies V \ge 0$ and each iteration strictly decreases $V$ ($V_{\text{new}} < V_{\text{old}}$).

### Worked ESI Exam Proof: Integer Division / Exponentiation
Prove $\{n \ge 0\}\;\; p \leftarrow 1;\; k \leftarrow 0;\;\; \text{TQ } (k < n)\; (p \leftarrow p \cdot x;\; k \leftarrow k + 1)\; \text{FTQ} \;\; \{p = x^n\}$:
1. Choose invariant $I \equiv (p = x^k \land 0 \le k \le n)$ and variant $V = n - k$.
2. **Initialization:** $(n \ge 0) \implies (1 = x^0 \land 0 \le 0 \le n)$ via two `AFF` steps.
3. **Maintenance:** $(I \land k < n) \implies (p \cdot x = x^{k+1} \land 0 \le k + 1 \le n)$, which by `AFF` + `SEQ` yields $I$ after $(p \leftarrow p \cdot x;\; k \leftarrow k+1)$.
4. **Termination:** $k < n \implies V = n - k > 0$ and $k \leftarrow k+1$ strictly decreases $V$ by $1$ each step.
5. **Exit:** $(I \land \neg(k < n)) \equiv (p = x^k \land 0 \le k \le n \land k \ge n) \implies (k = n \land p = x^n) \implies (p = x^n)$. $\blacksquare$

> [!TIP]
> **ESI `CRP` Exam Trap: Universal Hoare Theorems (`2022–2023` Final)**
> Can $\{E\}\,P\,\{S\}$ be a valid Hoare theorem for **any** predicates $E, S$? Yes—specifically in partial correctness when $E \equiv \text{False}$ (vacuously true) or $S \equiv \text{True}$ (always satisfied if $P$ halts), OR when $P$ is a non-terminating loop (`TQ True ... FTQ`) since partial correctness only constrains outputs *if* execution terminates!

---

## 2. Fixed-Point Semantics of Recursive Programs (`CRP`)

> [!NOTE]
> **Intuition: How Self-Reference Gets a Non-Circular Meaning**
> How can `fact(n) = n * fact(n-1)` define a function using itself? Start with $\bot$ (a function that crashes on *every* input), plug it into the body once to get $\{0 \mapsto 1\}$, plug that result back in to get $\{0 \mapsto 1, 1 \mapsto 1\}$, and repeat. Each round resolves one more base-case layer until the exact total function emerges in the limit!

A recursive definition $f = \tau(f)$ defines a functional operator $\tau$ on partial functions ordered by domain extension ($g \sqsubseteq h$ iff $\text{dom}(g) \subseteq \text{dom}(h)$ and $g = h$ on $\text{dom}(g)$), with bottom element $\bot$ (the everywhere-undefined function).
By **Kleene's Fixed-Point Theorem**, for any continuous functional $\tau$, the **least fixed point** (exact semantics computed by the program!) is:
$$f^* = \bigsqcup_{k=0}^{\infty} \tau^k(\bot)$$
*Example:* $\tau(g)(n) = \text{if } n=0 \text{ then } 1 \text{ else } n \cdot g(n-1)$.
- $\tau^0(\bot) = \emptyset$; $\tau^1(\bot) = \{0 \mapsto 1\}$; $\tau^2(\bot) = \{0 \mapsto 1, 1 \mapsto 1\}$; limit is $n!$ on all $n \ge 0$.

---

## 3. Computability, Undecidability, and Formal Languages (`1CS THP` & Historical Concours)

> [!NOTE]
> **Intuition: Matching Language Memory Need to the Right Machine**
> Every jump up the Chomsky ladder adds one piece of hardware memory: **DFA/Regular** = fixed finite memory; **PDA/Context-Free** = one LIFO stack (matches nested pairs like $a^n b^n$); **LBA/Context-Sensitive** = bounded tape (matches 3-way counts like $a^n b^n c^n$); **Turing Machine/RE** = unbounded tape.

### A. Chomsky Hierarchy & Automata Equivalence

| Type | Language Class | Grammar Production Form | Recognizing Automaton | Closure Failures / Pumping |
| :--- | :--- | :--- | :--- | :--- |
| **3** | Regular | $A \to aB \mid a$ (right-linear) or $A \to Ba \mid a$ | DFA / NFA ($\epsilon$-NFA) | Closed under all Boolean ops & reversal; Pumping Lemma: $\lvert xy \rvert \le p, \lvert y \rvert \ge 1, xy^i z \in L$ |
| **2** | Context-Free (Algébrique) | $A \to \alpha$ ($\alpha \in (V \cup \Sigma)^*$) | Pushdown Automaton (PDA) | Closed under union, concat, Kleene; **NOT** intersection or complement! |
| **1** | Context-Sensitive | $\alpha A \beta \to \alpha \gamma \beta$ ($\lvert \gamma \rvert \ge 1$, monotone $\lvert u\rvert \le \lvert v\rvert$) | Linear-Bounded Automaton (LBA) | Decidable membership ($\in \mathbf{PSPACE}$) |
| **0** | Recursively Enumerable (RE) | $\alpha \to \beta$ (unrestricted) | Turing Machine (TM) | Closed under union, intersection; **NOT** complement! |

> [!TIP]
> **Top 5 Historical ESI `THP` & Doctorat Concours Traps**
> 1. **Grammar Type $\ne$ Language Type:** A language's *type* is the **highest** Chomsky type of *any* grammar generating it. A Type 2 (CFG) grammar such as $S \to SSS \mid a \mid ab$ (`ESI 2016`) or $S \to aS \mid a$ still generates a Regular (Type 3) language (`(a+ab)+` / `a+`), whereas $L = \{a^n b^n\}$ has no Type 3 grammar at all!
> 2. **Type-0 Erasing-Rule Trap (`ESI 2014/2015`):** A grammar with a non-monotone shrinking rule such as $aA_4b \to \varepsilon$ (`2014`) or even an unreachable rule $aF \to \varepsilon$ (`2015`) violates $|u| \le |v|$, so **the grammar is Type 0**—even if the language it generates turns out to be Type 2 or Type 1! *(Only $S \to \varepsilon$ with $S$ absent from all RHSs is allowed cleanly in Type 1.)*
> 3. **CFG Ambiguity:** A grammar is *ambiguous* if at least one word admits $\ge 2$ distinct parse trees (e.g., dangling `if-else` in `ESI 2008/2014`, or $E \to E+E \mid E*E \mid id$ in `ESI 2015`). Some languages (like $\{a^i b^j c^k \mid i \ne j \text{ or } i \ne k\}$, `ESI 2015 Exo 6`) are *inherently ambiguous* (every CFG for them is ambiguous).
> 4. **DFA Minimization & Complement:** Always **complete** a DFA (add sink state) *before* taking its complement by flipping accepting/non-accepting states! Minimize via partition refinement: start with $\{F, Q \setminus F\}$ and split states whose transitions land in different blocks.
> 5. **Regex $\leftrightarrow$ Automaton & Reversal:** To get $E^R$ (mirror language), reverse all concatenations and arrows inside the regex/NFA and swap start $\leftrightarrow$ final states (`ESI 2015 Exo 15`).

### B. Decidability, Primitive Recursive Functions, and Rice's Theorem
- **Primitive Recursive (PR) Functions (`ESI 1CS THP`):** Built from zero $Z(x)=0$, successor $S(x)=x+1$, and projections $P_i^n$ using *composition* and *primitive recursion* (bounded loops only!). Every PR function is total and decidable, **but not all total computable functions are PR** (e.g., **Ackermann's function** $A(m,n)$ grows faster than any PR function, yet is Turing-computable!).
- **Minimization ($\mu$-operator) & Recursive = Decidable:** Adding unbounded search $\mu y\,[g(x,y)=0]$ yields all partial recursive (Turing-computable) functions.
- **Decidable (Recursive) vs. RE:** TM halts on *all* inputs $\iff$ $L$ is Decidable $\iff$ both $L$ and $\overline{L}$ are RE (*Post's Theorem*).
- **Halting Problem ($H_{\text{TM}} = \{\langle M, w \rangle : M \text{ halts on } w\}$) is Undecidable (Diagonalization Proof):**
  Suppose a decider $D(\langle M, w \rangle)$ decides $H_{\text{TM}}$. Construct machine $P(\langle M \rangle)$: run $D(\langle M, \langle M \rangle \rangle)$; if $D$ says `HALTS`, loop forever; if $D$ says `LOOPS`, halt! Calling $P(\langle P \rangle)$ yields $P$ halts $\iff$ $P$ loops — contradiction! $\blacksquare$
- **Rice's Theorem:** Any **non-trivial semantic property** of the language $L(M)$ recognized by a Turing Machine (e.g., "$L(M) = \emptyset$", "$L(M)$ is regular", "$L(M) = \Sigma^*$") is **undecidable**. *(Does NOT apply to syntactic properties like "does $M$ have $\le 5$ states?")*

---

## 4. Logic Programming: Unification & SLD-Resolution (`CRP`)

> [!NOTE]
> **Intuition: Prolog Works Backward by Pattern Matching & Backtracking**
> Instead of running top-to-bottom instructions, Prolog holds facts/rules and works **backward** from your goal: it tries to match (*unify*) your goal with the head of a rule, replaces the goal with that rule's sub-goals, and backtracks on failure until only facts remain.

Logic programs (Prolog) consist of **Horn clauses**: facts $A.$ and rules $A \leftarrow B_1, \dots, B_k.$
Execution answers a query $\leftarrow G_1, \dots, G_m$ via **refutation by SLD-resolution**:
1. **Unification (Robinson's MGU):** Find Most General Unifier $\sigma$ making two atoms identical ($p(x, f(y), b)$ and $\neg p(a, z, b) \implies \sigma = \{x \leftarrow a,\ z \leftarrow f(y)\}$, subject to *occurs check*: variable $x$ cannot unify with term $f(x)$).
2. **Resolution Step:** From $(A \lor L)$ and $(\neg A' \lor M)$ where $\sigma = \text{mgu}(A, A')$, infer resolvent $(L \lor M)\sigma$ (after standardizing apart variables across clauses!).
3. Goal succeeds iff a sequence of SLD-resolution steps derives the **empty clause $\square$** (contradiction of negated goal). Unifications accumulated along the branch instantiate output bindings!

*Mini-Trace (`CRP` Sorted List Check):* `sorted([_]).` and `sorted([X,Y|T]) :- X =< Y, sorted([Y|T]).` Query `sorted([2,5,8])` unifies $X=2, Y=5, T=[8]$, checks $2 \le 5$, recurses on `[5,8]`, checks $5 \le 8$, reaches base fact `sorted([8])` $\implies$ `true`.
