---
title: ESI Concours Practice — Algorithmique et Complexité (Worked Problems)
aliases:
  - Worked Problems Algo
  - ESI Algo Exam Practice
tags:
  - exam-practice
  - algo-complexity
  - esi-concours
  - worked-solutions
module: CRP / RO / THP / ALSDS / SFSD
importance: critical
status: complete
---

# Épreuve Commune Practice: Algorithmique et Complexité (Coeff 1 | 1h30–2h00)

> [!NOTE]
> **How to Use This Drill Sheet (Core CS Foundations — Cycle Ingénieur / Licence–M1)**
> - **Exam Weight & Role:** **Coefficient 1 (25% of total score)**. Your objective is **fast, clean execution** across core foundations without burning excessive time or dropping careless marks.
> - **Time-Window Pacing (`1h30` vs. `2h00`):** Solve all 4 problems below in **90 minutes** (`20–25 min` each) without notes. During timed mock practice for a `2h00` (`120 min`) paper, add the closed-book vault traces below; on exam day, reserve any extra minutes to verify signs, cuts, and invariants via the **Pre-Submission Sanity Checklist**. All numeric traces are verified programmatically.

## Navigation
- [Master Index](../_Master_Index_and_Graph.md) | [Repeated Topics Analysis](Concours_Repeated_Topics_Analysis.md) | [Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

---

## Problem 1: Recurrences, Master Theorem & Amortized Potential (20 min)

1. Solve the following recurrences tightly ($\Theta(\cdot)$), justifying every step:
   - (a) $T(n) = 4\,T(n/2) + n^2 \log n$
   - (b) $T(n) = T(n/3) + T(2n/3) + n$
   - (c) $T(n) = 2\,T(\sqrt{n}) + \log_2 n$
2. Consider a stack supporting `PUSH(x)`, `POP()`, and `MULTIPOP(k)` (which pops $\min(k, |S|)$ elements). Prove using a **potential function $\Phi$** that any sequence of $m$ operations starting from an empty stack runs in $O(m)$ total time ($O(1)$ amortized per operation).

### Solution 1
1. **(a)** $a=4, b=2 \implies n^{\log_2 4} = n^2$. Here $f(n) = n^2 \log^1 n = \Theta(n^{\log_2 4}\log^1 n)$ (Extended Master Theorem Case 2, $p=1$). Therefore **$T(n) = \Theta(n^2 \log^2 n)$**. *(Note: standard 3-case Master Theorem without $\log^p n$ does NOT apply directly!)*
   **(b)** Unequal split $\implies$ use Akra–Bazzi or Recursion Tree: $(1/3)^p + (2/3)^p = 1 \implies p = 1$. Every level sums to $\le n$; depth of longest root-to-leaf path is $\log_{3/2} n$, shortest is $\log_3 n$, yielding **$T(n) = \Theta(n \log n)$**. *(Verify via induction $c_1 n \log n \le T(n) \le c_2 n \log n$.)*
   **(c)** Change variable $n = 2^m \iff m = \log_2 n$, let $S(m) = T(2^m)$: $S(m) = 2S(m/2) + m$. By Master Theorem Case 2 ($a=2, b=2, m^1 = \Theta(m)$), $S(m) = \Theta(m \log m) \implies$ **$T(n) = \Theta(\log n \log\log n)$**.
2. **Potential Proof (`MULTIPOP`):** Let $\Phi(S_i) = |S_i|$ (number of items currently on stack). Since $\Phi(S_0) = 0$ and $\Phi(S_i) \ge 0\ \forall i$, $\sum \hat{c}_i \ge \sum c_i$.
   - `PUSH(x)`: $c_i = 1$, $\Delta\Phi = +1 \implies \hat{c}_i = 1 + 1 = 2$.
   - `POP()`: $c_i = 1$, $\Delta\Phi = -1 \implies \hat{c}_i = 1 - 1 = 0$.
   - `MULTIPOP(k)` popping $k' = \min(k, |S_{i-1}|)$ items: $c_i = k'$, $\Delta\Phi = -k' \implies \hat{c}_i = k' - k' = 0$.
   All amortized costs are $\le 2 = O(1)$, so $m$ operations cost $\le 2m = O(m)$ worst-case! $\blacksquare$ (See [01_Asymptotic_Analysis_Recurrences_and_Amortized](../01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md).)

---

## Problem 2: Polynomial Reduction & NP-Completeness (25 min — ESI CRP Classic)

Define **Half-Clique**: given an undirected graph $G = (V, E)$ with $|V| = 2m$ even, does $G$ contain a clique of size $|V|/2 = m$?
Prove rigorously that **Half-Clique** is **NP-Complete** by reduction from **CLIQUE**.

### Solution 2
1. **$\text{Half-Clique} \in \mathbf{NP}$:**
   - *Certificate:* Subset $S \subseteq V$ of $|V|/2$ vertices.
   - *Verifier:* Check $|S| = |V|/2$ and verify $\forall u \ne v \in S,\ (u, v) \in E$ in $O(|V|^2)$ polynomial time.
2. **Reduction $\text{CLIQUE} \le_p^m \text{Half-Clique}$:**
   Given an arbitrary instance $(G = (V, E), k)$ of `CLIQUE` with $n = |V|$ ($1 \le k \le n$), construct graph $G' = (V', E')$ as follows:
   - **Case 1 ($k = n/2$, $n$ even):** Set $G' = G$.
   - **Case 2 ($k < n/2$):** We must inflate the needed clique size to $|V'|/2$! Add $d = n - 2k$ new vertices $U$ ($|U| = n - 2k > 0$), connect **every** vertex in $U$ to every other vertex in $U$ AND to **every** vertex in $V$ (universal clique vertices!). Now $|V'| = n + (n - 2k) = 2(n - k)$ (even!), and half-size is $n - k = k + d$.
   - **Case 3 ($k > n/2$):** Add $d = 2k - n$ **isolated** dummy vertices $U$ with NO incident edges! Now $|V'| = n + (2k - n) = 2k$ (even!), and half-size is $k$.
   Construction takes $O((n+d)^2) = O(n^2)$ polynomial time.
3. **Bi-directional Proof:**
   - In Case 2: $G$ has a $k$-clique $C$ $\iff C \cup U$ is a $(k + d) = |V'|/2$-clique in $G'$ (since $U$ is universal, removing $U$ from any $(k+d)$-clique leaves at least $k$ vertices in $V$ forming a $k$-clique!).
   - In Case 3: Isolated vertices cannot belong to any clique of size $\ge 2$ (for $k \ge 2$; handle $k=1$ trivially), so $G'$ has a $k$-clique $\iff G$ has a $k$-clique!
   Therefore $(G, k) \in \text{CLIQUE} \iff G' \in \text{Half-Clique}$, proving Half-Clique is **NP-Complete**. $\blacksquare$ (See [07_Complexity_Classes_Reductions_and_NP_Completeness](../01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md).)

---

## Problem 3: 0/1 Knapsack DP vs. Branch & Bound + Max-Flow Min-Cut (25 min)

1. Solve 0/1 Knapsack for capacity $W = 5$ and items $(w_1=2, v_1=12)$, $(w_2=1, v_2=10)$, $(w_3=3, v_3=20)$, $(w_4=2, v_4=15)$ via Dynamic Programming AND compute the root Dantzig fractional upper bound for Branch & Bound.
2. Given directed network $V = \{s, a, b, c, d, t\}$ with capacities:
   $(s,a)=8, (s,b)=6, (a,b)=2, (a,c)=4, (b,d)=5, (c,t)=6, (d,c)=3, (d,t)=3$.
   Run **Edmonds–Karp** step-by-step and exhibit the **minimum $s$-$t$ cut** proving optimality.

### Solution 3
1. **0/1 Knapsack DP Table ($K[i, c]$ for $i=0..4, c=0..5$):**
   - $i=0$: `[0, 0, 0, 0, 0, 0]`
   - $i=1\ (2,12)$: `[0, 0, 12, 12, 12, 12]`
   - $i=2\ (1,10)$: `[0, 10, 12, 22, 22, 22]`
   - $i=3\ (3,20)$: `[0, 10, 12, 22, 30, 32]`
   - $i=4\ (2,15)$: `[0, 10, 15, 25, 30, 37]`
   Optimal value: **$K[4, 5] = 37$**. Backtracking from $K[4,5]$: $37 \ne K[3,5] = 32 \implies$ include item 4 $(w_4=2, v_4=15)$, remaining capacity $3$; $K[3,3]=22 = K[2,3] \implies$ skip item 3; include item 2 $(1,10)$ and item 1 $(2,12)$. Selected items **$\{1, 2, 4\}$** satisfy $2+1+2 = 5$ and $12+10+15 = 37$.
   - **B&B Root Bound:** Sort by ratio $v/w$: item 2 ($10$), item 4 ($7.5$), item 3 ($6.67$), item 1 ($6$). Fill $W=5$: $10 + 15 + \frac{2}{3}(20) = \mathbf{38.33}$ (integer floor $38$).
2. **Edmonds–Karp Trace (BFS shortest augmenting paths):**
   - *Iter 1:* $s \to a \to c \to t$, bottleneck $\min(8, 4, 6) = 4$. Total flow $= 4$.
   - *Iter 2:* $s \to b \to d \to t$, bottleneck $\min(6, 5, 3) = 3$. Total flow $= 7$.
   - *Iter 3:* $s \to b \to d \to c \to t$, bottleneck $\min(3, 2, 3, 2) = 2$. Total flow $= \mathbf{9}$.
   - *Termination:* BFS from $s$ in residual graph $G_f$ reaches $S = \{s, a, b\}$ (`(a,c)` saturated at 4/4, `(b,d)` saturated at 5/5, `(a,b)` has 0 flow / cap 2 so `b` is reachable from `a`). Set $T = \{c, d, t\}$.
   - *Minimum Cut Verification:* Outgoing edges from $S$ to $T$ are $(a, c)$ and $(b, d)$ with capacity $c(S, T) = 4 + 5 = \mathbf{9} = |f^*|$! By Max-Flow Min-Cut Theorem, $f^*$ is maximum! $\blacksquare$ (See [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md).)

---

## Problem 4: Hoare Logic Total Correctness & A* / CSP (20 min — ESI CRP)

1. Prove total correctness using Hoare Logic: $\{n \ge 0\}\;\; s \leftarrow 0;\ i \leftarrow 0;\ \text{TQ } (i < n)\ (i \leftarrow i + 1;\ s \leftarrow s + i)\ \text{FTQ} \;\; \{s = \frac{n(n+1)}{2}\}$.
2. Explain briefly why **Iterative Deepening Search (IDS)** + **Alpha-Beta Pruning** outperforms plain fixed-depth DFS in chess engines.

### Solution 4
1. **Hoare Proof:**
   - *Loop Invariant:* $I \equiv \big(0 \le i \le n \land s = \frac{i(i+1)}{2}\big)$.
   - *Loop Variant:* $V = n - i$.
   - *Initialization:* $(n \ge 0) \implies \big(0 \le 0 \le n \land 0 = \frac{0(1)}{2}\big)$, established via `AFF` + `SEQ` for $s \leftarrow 0; i \leftarrow 0$.
   - *Maintenance:* Assume $I \land i < n$. Working backwards via `AFF` (weakest precondition) from postcondition $I$:
     $$\text{Precondition before } (s \leftarrow s + i) \text{ (`AFF`):}\quad 0 \le i \le n \land s + i = \frac{i(i+1)}{2}$$
     $$\text{Precondition before } (i \leftarrow i + 1) \text{ (`AFF` + `SEQ`):}\quad 0 \le i+1 \le n \land s + (i+1) = \frac{(i+1)(i+2)}{2}$$
     Since $I$ gives $s = \frac{i(i+1)}{2}$, we have $s + (i+1) = \frac{i(i+1) + 2(i+1)}{2} = \frac{(i+1)(i+2)}{2}$, and $0 \le i < n \implies 0 \le i+1 \le n$. Thus $(I \land i < n)$ implies the precondition (`IMP1`)! By `ITE`, $I$ holds after the loop.
   - *Termination:* Inside loop, $i < n \implies V = n - i \ge 1 > 0$, and $i \leftarrow i + 1$ strictly decrements $V$ by $1$ each step, guaranteeing termination.
   - *Exit (`IMP2`):* $(I \land \neg(i < n)) \equiv (0 \le i \le n \land i \ge n \land s = \frac{i(i+1)}{2}) \implies i = n \implies s = \frac{n(n+1)}{2}$. $\blacksquare$
2. **IDS + Alpha-Beta (ESI CRP 2023–2024):** IDS provides anytime best-move estimates if time expires AND uses move evaluations from depth $d-1$ to **order successors** at depth $d$, triggering maximal $\alpha$-$\beta$ cutoffs ($O(b^{d/2})$ vs. $O(b^d)$)! (See [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md) and [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md).)

---

## Closed-Book Core Recall Drills (Already Verified in Vault)
Test yourself closed-book on these existing high-yield vault traces (core for **1h30** and essential extra coverage if your paper runs **2h00**) before checking the source notes:
1. **A\* $p$-Relaxed Bound & Inadmissible Trap:** Re-derive $C \le p\,C_{\text{opt}}$ (`CRP 2024–2025`) and explain the $H(B) = 20 > 10$ failure (`2025–2026`) in [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md).
2. **4-Queens AC-3 Full Lookahead:** Trace $X_1 = 1$ (wipeout) and $X_1 = 2 \to (2,4,1,3)$ in [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md).
3. **Simplex Sensitivity & Dual Shortcut:** Derive added/deleted-constraint updates and dual $y_i^* = -\bar{c}_{s_i}$ in [05_Linear_Programming_Duality_and_Branch_and_Bound](../01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md).
4. **$\text{VERTEX COVER} \le_p \text{DOMINATING SET}$:** Reconstruct the triangle gadget $w_e$ keeping original edges $E$ (`CRP 2024–2025`) in [07_Complexity_Classes_Reductions_and_NP_Completeness](../01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md).
5. **$B^+$-Tree Block Math & Type-0 Erasing Trap:** Re-compute $20k + 10 \le 8192$ (internal & leaf with `nb = 2` B header) / $60\%$ leaf fill (`SFSD 2025–2026`) in [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) and check Chomsky grammar vs. language type + $aF \to \varepsilon$ in [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md).

> [!TIP]
> **Pre-Submission 3-Minute Sanity Checklist (Épreuve Commune)**
> - **Recurrences & Potential:** Did you verify the regularity condition $a f(n/b) \le c f(n)$ in Master Case 3 and show $\Phi(D_0)=0, \Phi(D_i)\ge 0$?
> - **NP Reductions:** Did you prove BOTH $\Pi \in \mathbf{NP}$ (certificate + poly-time verifier) AND BOTH directions ($\Rightarrow$ and $\Leftarrow$) of $\Pi_{\text{known}} \le_p \Pi_{\text{new}}$?
> - **Max-Flow Min-Cut:** Are all forward edges $S \to T$ saturated ($f(u,v) = c(u,v)$), all backward edges $T \to S$ zero-flow ($f(v,u) = 0$), and $c(S, T) = |f^*|$?
> - **DFA / Hoare / Files:** Did you complete the DFA before taking its complement, verify loop variant strict decrease $V_{\text{new}} < V_{\text{old}}$, and count only disk block I/Os (`LireDir`/`EcrireDir`) in `SFSD`?
