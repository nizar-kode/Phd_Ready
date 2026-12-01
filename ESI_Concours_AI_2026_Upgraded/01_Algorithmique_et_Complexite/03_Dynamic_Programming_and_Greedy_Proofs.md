---
title: Dynamic Programming and Greedy Algorithm Proofs
aliases:
  - Dynamic Programming
  - Greedy Algorithms
  - Exchange Argument
  - Bellman Principle of Optimality
  - Programmation Dynamique
tags:
  - algo-complexity
  - dynamic-programming
  - greedy
  - optimization
  - esi-concours
module: CRP / RO
importance: critical
status: complete
---

# Dynamic Programming and Greedy Algorithm Proofs

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 2 (ESI CRP / RO, 1h30–2h00)**
> ESI exams never award full points for just writing a DP table or greedy rule. You must explicitly state: (1) the **DP state definition**, (2) the **Bellman recurrence** with base cases and evaluation order, (3) **time/space complexity** (noting pseudo-polynomiality when applicable), and for greedy algorithms, either prove correctness via an **exchange argument** or give an explicit **counterexample** (like 0/1 Knapsack!).

## Prerequisites & Connections
- [Asymptotic Analysis & Recurrences](01_Asymptotic_Analysis_Recurrences_and_Amortized.md)
- [Shortest Paths & MST Greedy Proofs](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [Pseudo-Polynomial Complexity & Knapsack](07_Complexity_Classes_Reductions_and_NP_Completeness.md)
- [FPTAS for 0/1 Knapsack](08_Approximation_Algorithms_and_Hardness_Gaps.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Greedy:** *"Make the best-looking choice right now and never look back."* Fast, but ONLY works when an *exchange argument* proves you can safely replace any other choice with your greedy choice without worsening the outcome (fails on 0/1 Knapsack!).
> - **Dynamic Programming (DP):** *"Smart exhaustive search that remembers answers in a table."* Whenever brute-force recursion keeps re-solving the exact same smaller states (e.g., capacity $w$ left at item $i$), cache those states once and fill them bottom-up!

---

## 1. Dynamic Programming Foundations

### Necessary Conditions for DP
1. **Optimal Substructure (Bellman Principle of Optimality):** An optimal solution to the problem contains optimal solutions to its subproblems.
   *(Counterexample where optimal substructure fails: **Longest Simple Path** in a graph with cycles — subpaths share vertices and cannot be composed independently!)*
2. **Overlapping Subproblems:** The recursion tree visits the same subproblem states exponentially many times, whereas the total number of distinct states is polynomial (or pseudo-polynomial).

### Top-Down (Memoization) vs. Bottom-Up (Tabulation)
- **Memoization:** Recursive, computes only reachable states, preserves natural recurrence structure, incurs recursion stack overhead.
- **Tabulation:** Iterative in topological order of state dependencies, enables space optimization (e.g., rolling 1D array in 0/1 Knapsack).

---

## 2. Canonical Dynamic Programming Models

### A. 0/1 Knapsack Problem (Sac à Dos 0/1)
Given $n$ items with weights $w_i \in \mathbb{Z}_{>0}$, values $v_i \ge 0$, and capacity $W \in \mathbb{Z}_{>0}$:
- **State:** $K[i, c]$ = maximum value achievable using a subset of items $\{1,\dots,i\}$ with total weight $\le c$.
- **Base Cases:** $K[0, c] = 0\ (\forall c \ge 0)$, $K[i, 0] = 0\ (\forall i \ge 0)$.
- **Recurrence:**
  $$K[i, c] = \begin{cases} K[i-1, c] & \text{if } w_i > c \\ \max\!\big(K[i-1, c],\; v_i + K[i-1, c - w_i]\big) & \text{if } w_i \le c \end{cases}$$
- **Complexity:** Time $O(nW)$, Space $O(nW)$ (or $O(W)$ with backward loop `for c := W downto w[i]`).
- **Critical Complexity Distinction:** $O(nW)$ is **pseudo-polynomial** (polynomial in the *numerical value* $W$, exponential in the *input bit-length* $\log_2 W$!). Decision version is **weakly NP-Complete**.

### B. Longest Common Subsequence (LCS) & Edit Distance
Given $X = x_1 \dots x_m$ and $Y = y_1 \dots y_n$:
- **LCS State:** $L[i, j]$ = length of LCS of prefixes $X[1..i]$ and $Y[1..j]$.
  $$L[i, j] = \begin{cases} 0 & \text{if } i=0 \text{ or } j=0 \\ 1 + L[i-1, j-1] & \text{if } x_i = y_j \\ \max(L[i-1, j], L[i, j-1]) & \text{if } x_i \ne y_j \end{cases}$$
  Time: $O(mn)$, Space: $O(\min(m, n))$ (length only) or $O(mn)$ (with backtracking pointers).
- **Levenshtein Edit Distance:** $E[i, 0] = i,\ E[0, j] = j$, and:
  $$E[i, j] = \min\!\big(E[i-1, j] + 1,\; E[i, j-1] + 1,\; E[i-1, j-1] + \mathbb{1}[x_i \ne y_j]\big)$$

### C. Matrix Chain Multiplication (Interval DP)
Given dimensions $p_0, p_1, \dots, p_n$ where $A_i$ is $p_{i-1} \times p_i$:
- **State:** $M[i, j]$ = minimum scalar multiplications to compute $A_i \cdots A_j$ ($1 \le i \le j \le n$).
- **Recurrence:** $M[i, i] = 0$, and for $i < j$:
  $$M[i, j] = \min_{i \le k < j} \Big(M[i, k] + M[k+1, j] + p_{i-1} p_k p_j\Big)$$
- **Evaluation Order:** Increasing chain length $\ell = j - i + 1 = 2, \dots, n$.
- **Complexity:** $\Theta(n^2)$ states $\times O(n)$ split choices $= \Theta(n^3)$ time, $\Theta(n^2)$ space.

### D. Bitmask DP: Held–Karp Algorithm for Exact TSP
Given a complete weighted graph on $n$ vertices $\{0, 1, \dots, n-1\}$ with costs $d(u, v)$:
- **State:** $dp[S][v]$ = minimum cost path starting at $0$, visiting every vertex in subset $S \subseteq \{0,\dots,n-1\}$ ($0, v \in S$), and ending at $v$.
- **Base Case:** $dp[\{0\}][0] = 0$; $dp[S][0] = +\infty$ for $S \ne \{0\}$.
- **Recurrence:**
  $$dp[S][v] = \min_{u \in S \setminus \{v\}} \Big(dp[S \setminus \{v\}][u] + d(u, v)\Big)$$
- **Final Answer:** $\min_{v \ne 0} \big(dp[\{0,\dots,n-1\}][v] + d(v, 0)\big)$.
- **Complexity:** $O(n^2 2^n)$ time, $O(n 2^n)$ space — exponentially faster than brute-force $O(n!)$, though still exponential.

### E. Weighted Interval Scheduling
Sort jobs by finish time $f_1 \le f_2 \le \dots \le f_n$. Let $p(i) = \max\{j < i : f_j \le s_i\}$ (computed via binary search in $O(\log n)$):
$$OPT[i] = \max\big(OPT[i-1],\; v_i + OPT[p(i)]\big) \implies O(n \log n)$$

---

## 3. Greedy Algorithms & Exchange Argument Proofs

A greedy algorithm constructs a solution step by step by choosing the locally optimal choice without backtracking. To **prove** greedy optimality, use one of two formal strategies:
1. **Greedy Stays Ahead:** By induction on step $k$, greedy's partial solution is at least as good as any optimal solution's $k$-th step.
2. **Exchange Argument:** Take an arbitrary optimal solution $O \ne G$. Find the first discrepancy between $G$ and $O$, modify $O$ to match $G$ without worsening objective value (nor breaking feasibility), and repeat to transform $O$ into $G$.

### Proof 1: Activity Selection (Unweighted Interval Scheduling)
**Problem:** Given intervals $[s_i, f_i)$, select a maximum-size mutually disjoint subset.
**Greedy Rule:** Sort by earliest finish time $f_1 \le f_2 \le \dots \le f_n$ and greedily pick compatible intervals.
**Exchange Proof:** Let $G = \{g_1, g_2, \dots, g_k\}$ be greedy's selection and $O = \{o_1, o_2, \dots, o_m\}$ be an optimal selection (both sorted by finish time) sharing the longest prefix $g_1=o_1, \dots, g_{r-1}=o_{r-1}$.
- Since $g_r$ was chosen by greedy among intervals starting $\ge f_{g_{r-1}} = f_{o_{r-1}}$, and $o_r$ is also compatible with $o_{r-1}$, we must have $f_{g_r} \le f_{o_r}$.
- Replace $o_r$ with $g_r$ in $O$: $O' = (O \setminus \{o_r\}) \cup \{g_r\}$. Because $s_{o_{r+1}} \ge f_{o_r} \ge f_{g_r}$, $O'$ remains mutually disjoint and has $|O'| = |O| = m$.
- Repeating this swap yields $G \subseteq O^*$ with $|G| = |O^*|$. $\blacksquare$

### Proof 2: Fractional Knapsack vs. 0/1 Knapsack Counterexample
- **Fractional Knapsack** (items divisible): Sort by $v_i / w_i$ descending and fill greedily $\implies$ optimal in $O(n \log n)$ (exchange argument: any $1$-unit swap from lower ratio to higher ratio strictly increases value).
- **0/1 Knapsack Counterexample (Why Greedy Fails):** Capacity $W = 50$, items: $(w_1=10, v_1=60, \text{ratio}=6)$, $(w_2=20, v_2=100, \text{ratio}=5)$, $(w_3=30, v_3=120, \text{ratio}=4)$.
  Greedy picks $\{1, 2\} \implies$ weight $30$, value $160$. Optimal picks $\{2, 3\} \implies$ weight $50$, value $220 > 160$.

### Proof 3: Huffman Coding Optimality
Given alphabet $\Sigma$ with frequencies $f(c)$, minimize average code length $B(T) = \sum_{c \in \Sigma} f(c) \, d_T(c)$.
- **Lemma 1 (Greedy Choice):** Let $x, y \in \Sigma$ have the two smallest frequencies. There exists an optimal prefix tree where $x$ and $y$ are sibling leaves at maximum depth.
  *Proof (Exchange):* Take an optimal tree $T^*$ and pick two sibling leaves $a, b$ at maximum depth $d_{\max}$, ordered so $f(a) \le f(b)$ and $f(x) \le f(y)$ (hence $f(x) \le f(a)$ and $f(y) \le f(b)$). Swapping $x \leftrightarrow a$ produces tree $T'$, and then swapping $y \leftrightarrow b$ produces tree $T''$ where $x$ and $y$ are deepest siblings. The first swap changes cost by:
  $$B(T') - B(T^*) = \big(f(x)d(a) + f(a)d(x)\big) - \big(f(x)d(x) + f(a)d(a)\big) = -\big(f(a) - f(x)\big)\big(d(a) - d(x)\big) \le 0$$
  since $f(a) \ge f(x)$ and $d(a) = d_{\max} \ge d(x)$. Similarly, swapping $y \leftrightarrow b$ in $T'$ yields $B(T'') - B(T') = -(f(b) - f(y))(d(b) - d(y)) \le 0$ (even in the edge case $y = a$, $x$ now occupies $a$'s old leaf at depth $d_{\max}$ while $b$ remains its sibling at depth $d_{\max}$, so the second swap still places $x$ and $y$ as siblings at $d_{\max}$ without increasing cost). Hence $T''$ is also optimal! $\blacksquare$
- **Lemma 2 (Optimal Substructure):** Merging $x, y$ into meta-symbol $z$ with $f(z) = f(x) + f(y)$ yields $B(T) = B(T') + f(x) + f(y)$. Induction on $|\Sigma|$ finishes the proof. Complexity with Min-Heap: $O(n \log n)$.
