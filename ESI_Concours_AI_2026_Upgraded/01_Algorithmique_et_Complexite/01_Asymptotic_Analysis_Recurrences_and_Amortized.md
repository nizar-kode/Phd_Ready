---
title: Asymptotic Analysis, Recurrences, and Amortized Analysis
aliases:
  - Asymptotic Analysis
  - Master Theorem
  - Amortized Analysis
  - Complexité Asymptotique
tags:
  - algo-complexity
  - asymptotic-analysis
  - master-theorem
  - amortized-analysis
  - esi-concours
module: ALSDS / CRP
importance: critical
status: complete
---

# Asymptotic Analysis, Recurrences, and Amortized Analysis

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 1 (ESI ALSDS / CRP, 1h30–2h00)**
> In the 1h30–2h00 Épreuve Commune (Coeff 1 — 25% weight), asymptotic proofs, tight bounds on tricky loops/recurrences, and amortized cost proofs frequently open Exercise 1. Never just quote $O(\cdot)$ without justifying $\Theta(\cdot)$ bounds, checking regularity conditions in the Master Theorem, or writing an explicit potential function $\Phi$.

## Prerequisites & Connections
- [Data Structures & Sorting Lower Bounds](02_Data_Structures_Sorting_and_External_Memory.md)
- [Dynamic Programming & Greedy Proofs](03_Dynamic_Programming_and_Greedy_Proofs.md)
- [Complexity Classes & Reductions](07_Complexity_Classes_Reductions_and_NP_Completeness.md)
- [Complexity & Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Landau notations ($O, \Omega, \Theta$)** strip away hardware speed and constant factors so we compare how runtime *scales* as input size $n \to \infty$ ($O$ = at most as fast-growing, $\Omega$ = at least, $\Theta$ = exact same growth rate).
> - **Master Theorem & Substitution** answer: *does a recursive algorithm spend most of its work at the leaves (many small subcalls), at the root (combining results), or equally at every level?*
> - **Amortized Analysis** averages rare expensive spikes (like resizing a dynamic array) over a sequence of cheap pushes—just like buying a $1000$ DA card once every $100$ rides costs $10$ DA per ride *with zero probability needed*.

---

## 1. Formal Asymptotic Notations (Landau Symbols)

Let $f, g : \mathbb{N} \to \mathbb{R}_{>0}$ be positive complexity functions (or eventually positive for $n \ge n_0$).

| Notation | Formal Quantifier Definition | Limit Characterization (when limit exists) | Meaning |
| :--- | :--- | :--- | :--- |
| $f(n) \in O(g(n))$ | $\exists c > 0,\ \exists n_0 \in \mathbb{N},\ \forall n \ge n_0:\ 0 \le f(n) \le c\,g(n)$ | $\limsup_{n\to\infty} \frac{f(n)}{g(n)} < \infty$ | Asymptotic upper bound ($\le$) |
| $f(n) \in \Omega(g(n))$ | $\exists c > 0,\ \exists n_0 \in \mathbb{N},\ \forall n \ge n_0:\ 0 \le c\,g(n) \le f(n)$ | $\liminf_{n\to\infty} \frac{f(n)}{g(n)} > 0$ | Asymptotic lower bound ($\ge$) |
| $f(n) \in \Theta(g(n))$ | $O(g(n)) \cap \Omega(g(n)) \iff \exists c_1, c_2 > 0, n_0:\ c_1 g(n) \le f(n) \le c_2 g(n)$ | $0 < \lim_{n\to\infty} \frac{f(n)}{g(n)} < \infty$ | Tight asymptotic bound ($=$) |
| $f(n) \in o(g(n))$ | $\forall c > 0,\ \exists n_0 \in \mathbb{N},\ \forall n \ge n_0:\ 0 \le f(n) < c\,g(n)$ | $\lim_{n\to\infty} \frac{f(n)}{g(n)} = 0$ | Strictly smaller ($<$) |
| $f(n) \in \omega(g(n))$ | $\forall c > 0,\ \exists n_0 \in \mathbb{N},\ \forall n \ge n_0:\ 0 \le c\,g(n) < f(n)$ | $\lim_{n\to\infty} \frac{f(n)}{g(n)} = \infty$ | Strictly larger ($>$) |

### Essential Identities & Pitfalls
1. **Standard Growth-Rate Hierarchy (Slowest $\to$ Fastest):**
   $$1 \prec \log \log n \prec \log n \prec \sqrt{n} \prec n \prec n \log n \prec n^2 \prec n^3 \prec 2^n \prec n! \prec n^n$$
2. **Polynomial vs. Exponential Dominance:** $\forall d > 0,\ \forall a > 1,\ n^d = o(a^n)$ and $\forall \epsilon > 0,\ (\log n)^d = o(n^\epsilon)$.
3. **Stirling's Approximation & Factorial Bound:**
   $$n! = \sqrt{2\pi n}\left(\frac{n}{e}\right)^n \left(1 + \Theta\left(\frac{1}{n}\right)\right) \implies \log_2(n!) = \sum_{k=1}^n \log_2 k = \Theta(n \log n)$$
   *Proof of $\log(n!) = \Theta(n\log n)$ without Stirling:*
   - Upper: $\sum_{k=1}^n \log k \le \sum_{k=1}^n \log n = n \log n$.
   - Lower: $\sum_{k=1}^n \log k \ge \sum_{k=\lceil n/2 \rceil}^n \log k \ge \frac{n}{2} \log\left(\frac{n}{2}\right) = \Omega(n \log n)$.
4. **Harmonic Sum:** $H_n = \sum_{k=1}^n \frac{1}{k} = \ln n + \gamma + O(1/n) = \Theta(\log n)$.
5. **Exponentiating Asymptotics (Common Exam Trap):** $f(n) = \Theta(g(n))$ does **not** imply $2^{f(n)} = \Theta(2^{g(n)})$! Example: $2n = \Theta(n)$, yet $2^{2n} = 4^n \notin O(2^n)$.
6. **Sum & Max Rule:** $f_1 + f_2 = \Theta(\max(f_1, f_2))$ for positive functions (when number of terms is constant; beware $\sum_{i=1}^n i = \Theta(n^2)$, NOT $\Theta(n)$!).

---

## 2. Master Theorem & Proof via Recursion Tree

Consider the Divide-and-Conquer recurrence with $a \ge 1$, $b > 1$, and $f(n) > 0$:
$$T(n) = a\,T\!\left(\frac{n}{b}\right) + f(n), \qquad T(1) = \Theta(1)$$
Let $c_{\text{crit}} = \log_b a$ denote the critical exponent.

### Recursion-Tree Derivation
Assume $n = b^k$ (so $k = \log_b n$):
- At depth $i \in \{0, 1, \dots, k-1\}$, there are $a^i$ subproblems, each of size $n / b^i$.
- Cost at depth $i$: $a^i f(n / b^i)$.
- At depth $k$ (leaves): $a^k = a^{\log_b n} = n^{\log_b a} = n^{c_{\text{crit}}}$ leaves, each costing $\Theta(1)$.
- Total cost:
  $$T(n) = \Theta\!\left(n^{\log_b a}\right) + \sum_{i=0}^{\log_b n - 1} a^i f\!\left(\frac{n}{b^i}\right)$$

### The Three Cases (Extended Form)

1. **Case 1 (Leaf-Heavy):** If $f(n) = O\!\left(n^{\log_b a - \epsilon}\right)$ for some constant $\epsilon > 0$:
   $$\sum_{i=0}^{k-1} a^i \left(\frac{n}{b^i}\right)^{\log_b a - \epsilon} = n^{\log_b a - \epsilon} \sum_{i=0}^{k-1} \left(\frac{a}{b^{\log_b a - \epsilon}}\right)^i = n^{\log_b a - \epsilon} \sum_{i=0}^{k-1} (b^\epsilon)^i = \Theta\!\left(n^{\log_b a - \epsilon} \cdot b^{\epsilon \log_b n}\right) = \Theta\!\left(n^{\log_b a}\right)$$
   Hence $T(n) = \Theta\!\left(n^{\log_b a}\right)$.

2. **Case 2 (Balanced Across All Levels — Generalized with $\log^k n$):** If $f(n) = \Theta\!\left(n^{\log_b a} \log^p n\right)$ for $p \ge 0$ (most exams use $p=0$):
   $$a^i f\!\left(\frac{n}{b^i}\right) = \Theta\!\left(a^i \frac{n^{\log_b a}}{a^i} \log^p\!\left(\frac{n}{b^i}\right)\right) = \Theta\!\left(n^{\log_b a} \log^p(n/b^i)\right)$$
   Summing over $i = 0 \dots \log_b n - 1$:
   $$\sum_{i=0}^{\log_b n - 1} (\log_b n - i)^p = \sum_{j=1}^{\log_b n} j^p = \Theta\!\left(\log^{p+1} n\right)$$
   Hence $T(n) = \Theta\!\left(n^{\log_b a} \log^{p+1} n\right)$. *(For $p=0$: $\Theta(n^{\log_b a} \log n)$).*
   - *(Note on $p = -1$: sum is Harmonic $\Theta(\log\log n)$; for $p < -1$: convergent series $\implies \Theta(n^{\log_b a})$.)*

3. **Case 3 (Root-Heavy):** If $f(n) = \Omega\!\left(n^{\log_b a + \epsilon}\right)$ for some $\epsilon > 0$, **AND** the **regularity condition** holds:
   $$\exists c < 1,\ \exists n_0:\quad a\,f\!\left(\frac{n}{b}\right) \le c\,f(n) \quad \forall n \ge n_0$$
   By induction, $a^i f(n/b^i) \le c^i f(n)$, so the sum is bounded by a convergent geometric series:
   $$f(n) \le \sum_{i=0}^{k-1} a^i f(n/b^i) \le f(n)\sum_{i=0}^{\infty} c^i = \frac{f(n)}{1-c} \implies T(n) = \Theta(f(n))$$

### Classic Master Theorem & Recurrence Benchmarks (`ALSDS` / `CRP`)
| Algorithm / Problem | Recurrence | Method / Case | Tight Bound $\Theta(\cdot)$ |
| :--- | :--- | :--- | :--- |
| **Binary Search** | $T(n) = T(n/2) + \Theta(1)$ | Master Case 2 ($c_{\text{crit}}=0$) | $\Theta(\log n)$ |
| **MergeSort** | $T(n) = 2T(n/2) + \Theta(n)$ | Master Case 2 ($c_{\text{crit}}=1$) | $\Theta(n \log n)$ |
| **Strassen Matrix Mult.** | $T(n) = 7T(n/2) + \Theta(n^2)$ | Master Case 1 ($\log_2 7 \approx 2.807$) | $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.81})$ |
| **Stooge Sort** | $T(n) = 3T(2n/3) + \Theta(1)$ | Master Case 1 ($\log_{3/2} 3 \approx 2.7095$) | $\Theta(n^{\log_{3/2} 3})$ |
| **Towers of Hanoi** | $T(n) = 2T(n-1) + 1$ | Unrolling ($2^n - 1$ moves) | $\Theta(2^n)$ |
| **Arithmetic Loop Sum** | $T(n) = T(n-1) + \Theta(n)$ | Summation $\sum_{i=1}^n i$ | $\Theta(n^2)$ |

> [!NOTE]
> **Recent ESI `CRP 2025–2026 CI` Loop & Backtracking Traps**
> - **Multiplicative Loop (`i*i < n` with `i <- 3*i`):** Loop runs while $3^k < \sqrt{n} \implies k \le \log_3(\sqrt{n})$, so complexity is $\Theta(\log \sqrt{n}) = \Theta(\log n)$.
> - **Backtracking Password Search `Id_pass`:** Branching $10$ choices per position over $n$ digits plus $O(n)$ sum check at base case $i = n+1$ satisfies $T(i) = 10 T(i+1)$ and $T(n+1) = 2n \implies T(1) = O(n \cdot 10^n)$!

### When Master Theorem Fails (Akra–Bazzi Theorem)
For unequal splits $T(n) = \sum_{i=1}^k a_i T(b_i n) + g(n)$ (with $a_i > 0, 0 < b_i < 1$):
Find the unique real $p$ such that $\sum_{i=1}^k a_i b_i^p = 1$. Under mild regularity on $g$:
$$T(n) = \Theta\!\left(n^p \left(1 + \int_1^n \frac{g(u)}{u^{p+1}}\,du\right)\right)$$
*Classic example:* $T(n) = T(n/3) + T(2n/3) + n$. Here $(1/3)^p + (2/3)^p = 1 \implies p = 1$, giving $T(n) = \Theta\!\left(n(1 + \int_1^n \frac{u}{u^2}du)\right) = \Theta(n \log n)$.

---

## 3. Solving Recurrences: Substitution & Iteration Methods

### A. Substitution (Induction) Method
Used when recurrences do not match Master Theorem (e.g., $T(n) = 2T(\lfloor n/2 \rfloor) + n$, or $T(n) = T(n-1) + T(n-2)$).
**Template:**
1. Guess the form $T(n) \le c\,g(n)$ (or subtract a lower-order term if induction fails!).
2. Prove by strong induction for $n \ge n_0$.
3. **Subtracting a lower-order term trick:** For $T(n) = 2T(\lfloor n/2 \rfloor) + 1$, guessing $T(n) \le c n$ gives $2c(n/2) + 1 = cn + 1 \not\le cn$. Strengthen the hypothesis to $T(n) \le cn - d$ ($d \ge 1$):
   $$T(n) \le 2(c\lfloor n/2 \rfloor - d) + 1 \le cn - 2d + 1 \le cn - d \quad \text{whenever } d \ge 1$$

### B. Change of Variables
Example: $T(n) = 2T(\sqrt{n}) + \log_2 n$.
Let $m = \log_2 n \iff n = 2^m$, and define $S(m) = T(2^m)$:
$$S(m) = 2S(m/2) + m \implies S(m) = \Theta(m \log m) \implies T(n) = \Theta(\log n \log\log n)$$

### C. Characteristic Equation for Linear Recurrences
For $T(n) = c_1 T(n-1) + \dots + c_k T(n-k)$: solve $r^k - c_1 r^{k-1} - \dots - c_k = 0$.
- *Fibonacci:* $F(n) = F(n-1) + F(n-2) \implies r^2 - r - 1 = 0 \implies \phi = \frac{1+\sqrt{5}}{2}$, so $F(n) = \Theta(\phi^n)$.
- *Recursive Binary Exponentiation* (classic divide-and-conquer): $T(n) = T(\lfloor n/2 \rfloor) + O(1) \implies \Theta(\log n)$.

---

## 4. Amortized Analysis (Analyse Amortie)

Amortized analysis proves an upper bound on the **average cost per operation over a worst-case sequence** of $m$ operations (no probability involved!).

### Three Equivalent Techniques
1. **Aggregate Method:** Prove $\sum_{i=1}^m c_i \le T(m)$, then amortized cost is $\hat{c}_i = T(m)/m$.
2. **Accounting (Banker's) Method:** Assign amortized cost $\hat{c}_i$ to each operation; surplus $\hat{c}_i - c_i$ is stored as *credit* on specific data-structure elements. Must maintain $\text{Credit} \ge 0$ at all times: $\sum_{i=1}^m \hat{c}_i \ge \sum_{i=1}^m c_i$.
3. **Potential Method (Most Rigorous for Exams):**
   Define a potential function $\Phi : \mathcal{D} \to \mathbb{R}_{\ge 0}$ mapping state $D_i$ to a non-negative real with $\Phi(D_0) = 0$ (or $\Phi(D_i) \ge \Phi(D_0)\ \forall i$).
   The amortized cost of operation $i$ is:
   $$\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$$
   Summing telescopically:
   $$\sum_{i=1}^m \hat{c}_i = \sum_{i=1}^m c_i + \Phi(D_m) - \Phi(D_0) \ge \sum_{i=1}^m c_i$$

### Worked Example 1: Binary Counter Increment
Incrementing a $k$-bit counter starting from $0$: actual cost $c_i$ = number of bit flips.
- Define $\Phi(D_i) = b_i$ = number of `1`-bits in the counter after step $i$.
- Clearly $\Phi(D_0) = 0$ and $\Phi(D_i) \ge 0$.
- Suppose an increment flips $t_i$ trailing `1`s to `0`s and (at most) one `0` to `1`:
  $$c_i \le t_i + 1, \qquad \Delta\Phi = \Phi(D_i) - \Phi(D_{i-1}) \le 1 - t_i$$
  $$\hat{c}_i = c_i + \Delta\Phi \le (t_i + 1) + (1 - t_i) = 2 = O(1)$$
  Thus $m$ increments take at most $2m$ bit flips!

### Worked Example 2: Dynamic Table Doubling (with Shrink-on-Quarter)
Table of capacity $s$ storing $n$ items ($\alpha = n/s$). Expand $s \leftarrow 2s$ when $n = s$ (cost $n+1$).
- Define $\Phi(D) = 2n - s$ (for $\alpha \ge 1/2$, only insertions):
  - Before expansion: $n = s$, so $\Phi = 2s - s = s$.
  - After inserting into doubled table of size $2s$: $n' = s+1$, $s' = 2s \implies \Phi' = 2(s+1) - 2s = 2$.
  - Actual cost $c_i = s + 1$ (copy $s$ items + insert 1).
  - $\hat{c}_i = (s+1) + (2 - s) = 3 = O(1)$.
  - Non-expanding insert: $c_i = 1$, $\Delta\Phi = 2 \implies \hat{c}_i = 3 = O(1)$.
- If deletions also halve $s \leftarrow s/2$ when $n < s/4$ (hysteresis prevents thrashing!), use $\Phi(D) = |2n - s|$ (or piecewise $2n-s$ for $\alpha \ge 1/2$ and $s/2 - n$ for $\alpha < 1/2$) to prove $O(1)$ amortized cost for both insertions and deletions.

---

## 5. Worked Exam Template: Tight Loop Bounds
**Problem:** Find $\Theta(\cdot)$ for:
```
for i := 1 to n do
    j := 1
    while j <= n do
        j := j * 2
        // O(1) work
```
**Proof:** Inner loop executes $k$ times where $2^k > n \implies k = \lfloor \log_2 n \rfloor + 1 = \Theta(\log n)$. Outer loop executes $n$ times independently $\implies \Theta(n \log n)$.
What if inner loop runs `j := i; while j <= n do j := j * 2`? Then $n \le \sum_{i=1}^n (\lfloor \log_2(n/i) \rfloor + 1) \le n + \sum_{i=1}^n \log_2(n/i) = n + n\log_2 n - \log_2(n!) = \Theta(n)$! *(Because $\log_2(n!) = n\log_2 n - n\log_2 e + O(\log n)$, the upper bound is $n(1 + \log_2 e) + O(\log n) = \Theta(n)$).*
