---
title: State-Space Search, A*, Adversarial Games, and CSPs
aliases:
  - State-Space Search
  - A* Algorithm
  - Minimax Alpha-Beta
  - Constraint Satisfaction Problems
  - AC-3 Arc Consistency
tags:
  - algo-complexity
  - search-algorithms
  - a-star
  - csp
  - minimax
  - esi-concours
module: CRP / TOAI
importance: critical
status: complete
---

# State-Space Search, A*, Adversarial Games, and CSPs

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 1 (ESI 2CS CRP / TOAI, 1h30–2h00)**
> Look at 2021–2026 ESI CRP exams: **A* admissibility & consistency proofs**, **Best-First vs. A* / UCS maze & graph traces**, **Iterative Deepening + Alpha-Beta**, and **CSP Full Lookahead (AC-3) execution traces** appear on almost every exam! Know both the intuitive trace rules and the exact mathematical proofs.

## Prerequisites & Connections
- [Dijkstra & Graph Traversals](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [Branch & Bound](05_Linear_Programming_Duality_and_Branch_and_Bound.md)
- [Prolog SLD-Resolution & Unification](09_Formal_Verification_Hoare_Logic_and_Computability.md)
- [Complexity & Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **IDS** combines DFS's tiny $O(bd)$ memory with BFS's completeness/optimality by running repeated depth-limited searches—most work happens at the bottom layer anyway!
> - **A* ($f(n) = g(n) + h(n)$)** balances *distance already walked* $g(n)$ plus *optimistic guess left* $h(n)$. If $h$ never exaggerates (*admissible*, $h(n) \le h^*(n)$), A* can never be fooled into popping a suboptimal goal before the true optimal frontier catches up!
> - **Alpha-Beta** skips game branches that are already provably worse than a move the opponent or player already has secured elsewhere.
> - **CSP / AC-3** shrinks variable domains *before* branching: every time an assignment leaves a neighbor variable with no valid value, prune immediately instead of discovering the dead end 5 levels deeper!

---

## 1. Uninformed Search Comparison

Let $b$ = branching factor, $d$ = depth of shallowest goal, $m$ = maximum depth of search tree (possibly $\infty$).

| Algorithm | Complete? | Optimal (unit cost)? | Time | Space | ESI Exam Remark |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BFS** | Yes (finite $b$) | Yes | $O(b^d)$ | $O(b^d)$ | Exponential memory bottleneck! |
| **Uniform Cost (UCS)** | Yes ($\epsilon$-cost $>0$) | Yes (general $\ge 0$ costs) | $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ | $O(b^{1 + \lfloor C^*/\epsilon \rfloor})$ | Equivalent to Dijkstra on implicit graphs |
| **DFS** | No (infinite/cycles) | No | $O(b^m)$ | **$O(bm)$** | Linear space, fails on infinite branches |
| **DLS (Depth-Limited)** | No (if $d > \ell$) | No | $O(b^\ell)$ | $O(b\ell)$ | Cutoff at depth $\ell$ |
| **IDS (Iterative Deepening)** | Yes (finite $b$) | Yes | $O(b^d)$ | **$O(bd)$** | **Best uninformed choice!** Also orders moves in Alpha-Beta! |

*Why IDS time is still $O(b^d)$:* Total expansions $= (d+1)b^0 + d b^1 + \dots + 1\cdot b^d \le b^d \left(\frac{b}{b-1}\right)^2 = O(b^d)$.

---

## 2. Heuristic Search & A* Proofs

Define evaluation function $f(n) = g(n) + h(n)$, where:
- $g(n)$ = actual path cost from start $s$ to $n$.
- $h(n)$ = heuristic estimate of remaining cost $h^*(n) = k(n, \text{goal})$ from $n$ to nearest goal.
- **Greedy Best-First Search:** uses $f(n) = h(n)$ only $\implies$ **not complete** (cycles) and **not optimal**.
- **Beam Search:** keeps only top-$k$ best nodes at each level $\implies$ $O(k)$ memory, **incomplete & non-optimal**.

### Admissibility vs. Consistency (Monotonicity)
1. **Admissible Heuristic:** $\forall n,\ 0 \le h(n) \le h^*(n)$ (never overestimates true optimal remaining cost).
   - *Relaxed-Problem Theorem (ESI CRP 2022/2023):* Removing constraints from a problem adds transitions in the state space; therefore every valid optimal path of the original problem remains valid in the relaxed problem, so $h_{\text{relaxed}}^*(n) \le h^*(n)$ is **automatically admissible** (and consistent!).
2. **Consistent (Monotonic) Heuristic:** $h(\text{goal}) = 0$ and for every edge $(n, n')$ with cost $c(n, n') \ge 0$:
   $$h(n) \le c(n, n') + h(n')$$
   **Theorem:** Every consistent heuristic (with $h(\text{goal}) = 0$) is admissible. *(Proof: induct along optimal path $n \to n_1 \to \dots \to g$.)*
   **Monotonicity of $f$:** If $h$ is consistent, then $f(n') = g(n) + c(n,n') + h(n') \ge g(n) + h(n) = f(n)$ — $f$-values along any path are **non-decreasing**, so the first time $n$ is popped from `OPEN`, $g(n) = g^*(n)$ (closed set needs no re-expansion!).

### A* Graph Search Pseudo-Code & Queue Invariant Proof
```text
AStar(s, is_goal, Succ, c, h):
    OPEN := MinPriorityQueue()       // keyed by f[n] = g[n] + h(n)
    CLOSED := empty set
    g[s] := 0; pred[s] := NIL; f[s] := h(s)
    Insert(OPEN, s, f[s])
    while OPEN != empty:
        u := ExtractMin(OPEN)
        if is_goal(u):
            return ReconstructPath(pred, u), g[u]
        CLOSED := CLOSED U {u}
        for each v in Succ(u):
            g_cand := g[u] + c(u, v)
            if (v not in OPEN and v not in CLOSED) or g_cand < g[v]:
                g[v] := g_cand
                pred[v] := u
                f[v] := g_cand + h(v)
                if v in CLOSED:
                    CLOSED := CLOSED \ {v}   // Re-open only if h is admissible but non-consistent
                InsertOrUpdate(OPEN, v, f[v])
    return FAILURE
```
- **Queue / Frontier Invariant (Admissible $h$, edge costs $c \ge \epsilon > 0$):**
  At the start of each `while` iteration, if a goal is reachable from $s$ along an optimal path $P^* = \langle s = n_0, n_1, \dots, n_k = G^* \rangle$ of cost $C^*$, and no goal has yet been popped from `OPEN`, then **there exists at least one node $n_i \in P^*$ in `OPEN` such that $g[n_i] = g^*(n_i)$ and $f[n_i] \le C^*$**.
- **Initialization:** Initially `OPEN = {s}`, `CLOSED = empty`, $n_0 = s \in P^* \cap \text{OPEN}$ has $g[s] = 0 = g^*(s)$, and by admissibility $f[s] = h(s) \le h^*(s) = C^*$.
- **Maintenance:** Suppose $u = \text{ExtractMin}(\text{OPEN})$ is popped and is not a goal.
  - If $u \ne n_i$ (the current witness on $P^*$), then $n_i$ stays in `OPEN` with $g[n_i] = g^*(n_i)$ and $f[n_i] \le C^*$.
  - If $u = n_i$, then $i < k$ (since $u$ is not a goal). Consider the first index $j \ge i+1$ on $P^*$ whose node $n_j$ is not currently in `CLOSED` with $g[n_j] = g^*(n_j)$ (such $j \le k$ exists because no goal has been popped yet). If $j = i+1$, relaxing $(n_i, n_{i+1})$ sets $g_{\text{cand}} = g^*(n_i) + c(n_i, n_{i+1}) = g^*(n_{i+1})$, inserting or re-opening $n_{i+1}$ in `OPEN` (even if $n_{i+1}$ had previously entered `CLOSED` with a suboptimal $g > g^*(n_{i+1})$). If $j > i+1$, then $n_{j-1}$ is already in `CLOSED` with $g[n_{j-1}] = g^*(n_{j-1})$, so when $n_{j-1}$ was expanded it placed $n_j$ into `OPEN` with $g[n_j] = g^*(n_j)$. In either case, $n_j \in \text{OPEN}$ has $g[n_j] = g^*(n_j)$, and by admissibility $f[n_j] = g^*(n_j) + h(n_j) \le g^*(n_j) + h^*(n_j) = C^*$.
- **Termination & Optimality:** Because $c \ge \epsilon > 0$, only finitely many distinct paths have cost $\le C^*$, so `OPEN` cannot expand paths of unbounded length forever (and with consistent $h$, each node is popped at most once). When A* pops a goal $G_2$, `ExtractMin` guarantees $f[G_2] \le f[n_i] \le C^*$ for the witness $n_i \in \text{OPEN}$; since admissibility gives $0 \le h(G_2) \le h^*(G_2) = 0$ and optimality gives $g[G_2] \ge C^*$, we conclude $g[G_2] = C^*$. If `OPEN` becomes empty, no goal path exists. $\blacksquare$

### Weighted / $p$-Relaxed A* Bound (Actual ESI CRP 2024–2025 Exam Proof!)
Suppose there is a goal state $b$ reachable from $s$ with optimal path $L_{\text{opt}}$ of cost $C_{\text{opt}} = k(s, b)$, $h(b) = 0$, and $\forall (x, y) \in E,\ h(x) \le p\,c(x, y) + h(y)$ for some constant $p > 0$.
- For $0 < p \le 1$: $h(x) \le p\,c(x, y) + h(y) \le c(x, y) + h(y)$, so $h$ is **consistent** (and admissible) and A* returns the exact optimal cost $C = C_{\text{opt}}$. (Note $C \le p\,C_{\text{opt}}$ fails for $p < 1$ because no valid path has cost $< C_{\text{opt}}$.)
- For $p \ge 1$: A* (Tree Search, or Graph Search with re-expansion when a better $g$-value is found) returns a path of cost $C \le p \cdot C_{\text{opt}}$.
  *Proof by contradiction:* Assume A* terminates by popping goal $b$ from `OPEN` with $f(b) = g(b) > p\,C_{\text{opt}}$. Let $d'$ be the shallowest unexpanded node along the optimal path $L_{\text{opt}}$ currently in `OPEN` (so its prefix from $s$ to $d'$ has already been expanded optimally, giving $g(d') = k(s, d')$). Because $b$ was popped before $d'$, $f(d') \ge f(b) > p\,C_{\text{opt}} = p\,[k(s, d') + k(d', b)]$.
  Chaining $h(x) \le p\,c(x,y) + h(y)$ along the subpath $d' \leadsto b$ of $L_{\text{opt}}$ gives $h(d') \le p\,k(d', b)$. Therefore:
  $$p\,k(s, d') + p\,k(d', b) < f(d') = k(s, d') + h(d') \le k(s, d') + p\,k(d', b) \implies p\,k(s, d') < k(s, d') \implies p < 1$$
  Contradiction with $p \ge 1$! (And if $k(s, d') = 0$ with $d' = s$, $h(s) \le p\,C_{\text{opt}}$ contradicts $f(s) > p\,C_{\text{opt}}$ directly.) $\blacksquare$

### Dominance Theorem (ESI CRP 2023–2024 Exam)
If $h_1, h_2$ are admissible and $h_2(n) \ge h_1(n)$ for all $n$, then **$h_2$ dominates $h_1$**: A* with $h_2$ expands **at most** the nodes expanded by A* with $h_1$ (every node with $f(n) < C^*$ under $h_2$ also has $f(n) < C^*$ under $h_1$), except possibly tie-breaking on $f(n) = C^*$.

> [!TIP]
> **Top 2 ESI `CRP` A* Exam Traps (`2022–2026`)**
> 1. **Why Relaxed Problems Produce Admissible Heuristics (`2022–2023`):** Dropping constraints adds legal transitions without removing old ones, so every valid optimal path of cost $C^*$ in the original problem remains valid in the relaxed problem; hence its relaxed optimum satisfies $h_{\text{rel}}(n) \le h^*(n)$.
> 2. **Inadmissible Heuristic Trap (`2025–2026` Final):** If an exam table gives an edge $B \to K$ of cost $10$ with goal $K$ while setting $H(B) = 20 > 10$, then $H$ overestimates the remaining cost! Because $f(B) = g(B)+20$ looks artificially huge, A* can pop a suboptimal path around $B$ first and **return a non-optimal path**.

---

## 3. Adversarial Game Trees: Minimax & Alpha-Beta Pruning

For 2-player zero-sum deterministic games with alternating `MAX` and `MIN` plies:
$$\text{Minimax}(s) = \begin{cases} \text{Utility}(s) & \text{if Terminal}(s) \text{ (or depth cutoff eval)} \\ \max_{a \in \text{Actions}(s)} \text{Minimax}(\text{Result}(s, a)) & \text{if Player}(s) = \text{MAX} \\ \min_{a \in \text{Actions}(s)} \text{Minimax}(\text{Result}(s, a)) & \text{if Player}(s) = \text{MIN} \end{cases}$$

### Alpha-Beta Pruning
- $\alpha$: value of best (highest-value) choice found so far along path to `MAX`.
- $\beta$: value of best (lowest-value) choice found so far along path to `MIN`.
- **Cutoff rules:**
  - At a `MAX` node $n$ with current value $v$: if $v \ge \beta$, **$\beta$-cutoff** (return $v$ immediately — `MIN` ancestor already has $\le \beta$!).
  - At a `MIN` node $n$ with current value $v$: if $v \le \alpha$, **$\alpha$-cutoff** (return $v$ immediately — `MAX` ancestor already has $\ge \alpha$!).
- **Complexity:** Worst-case $O(b^d)$ (same as Minimax); **best-case move ordering** cuts branching factor in half to **$O(b^{d/2})$** (effectively doubling searchable depth in the same time budget!). Combining with **Iterative Deepening** allows previous iteration scores to sort moves for near-optimal move ordering!

---

## 4. Constraint Satisfaction Problems (CSPs)

A CSP is a triple $(X, D, C)$:
- Variables $X = \{X_1, \dots, X_n\}$, Domains $D = \{D_1, \dots, D_n\}$ (max size $d$), Constraints $C$ (here binary constraints $c_{ij}$ over pairs $(X_i, X_j)$, count $e = |C|$).

### Inference & Propagation Algorithms
1. **Backtracking Search (Chronological):** Assign one variable at a time; check consistency with already-assigned variables.
   - *Variable ordering heuristic:* **MRV** (Minimum Remaining Values / fail-first) + **Degree heuristic** tie-breaker.
   - *Value ordering heuristic:* **LCV** (Least Constraining Value).
2. **Forward Checking (FC):** Whenever $X_i = v$ is assigned, delete from $D(X_j)$ (for every unassigned neighbor $X_j$) all values inconsistent with $X_i = v$. Backtrack immediately if any $D(X_j) = \emptyset$.
3. **Arc Consistency (AC-3) & Full Lookahead (MAC):**
   - Arc $(X_i \to X_j)$ is **arc-consistent** iff $\forall x \in D_i,\ \exists y \in D_j$ satisfying $c_{ij}(x, y)$.
   - **AC-3 Pseudo-Code:**
     ```text
     AC3(X, D, C):
         Q := queue of all directed arcs (X_i, X_j) and (X_j, X_i) for each binary constraint in C
         while Q != empty:
             (X_i, X_j) := Pop(Q)
             if REVISE(X_i, X_j):
                 if D[X_i] == empty:
                     return FALSE
                 for each neighbor X_k of X_i with k != j:
                     Push(Q, (X_k, X_i))
         return TRUE

     REVISE(X_i, X_j):
         revised := FALSE
         for each x in D[X_i]:
             if no y in D[X_j] satisfies c_{ij}(x, y):
                 delete x from D[X_i]
                 revised := TRUE
         return revised
     ```
   - **Loop Invariant Proof for AC-3:**
     *Invariant:* At the start of every `while Q != empty` iteration: (1) every directed arc $(X_a, X_b) \notin Q$ is arc-consistent under current domains $D$, and (2) no deleted value can belong to any valid global solution of $(X, D, C)$.
     - **Initialization:** Initially $Q$ contains all directed arcs, so the set of unqueued arcs is empty (1 holds vacuously) and no values have been deleted (2 holds).
     - **Maintenance:** Popping $(X_i, X_j)$ calls `REVISE(X_i, X_j)`, which deletes only values $x \in D[X_i]$ lacking any support in $D[X_j]$ (preserving 2) and leaves $(X_i, X_j)$ arc-consistent. If $D[X_i]$ changes, any arc $(X_k, X_i)$ pointing *into* $X_i$ could lose support, so pushing $(X_k, X_i)$ for $k \ne j$ restores clause 1. *(Why exclude $k = j$? Because any deleted $x \in D[X_i]$ had **no** compatible $y \in D[X_j]$, so $x$ could never have been the sole support for any $y \in D[X_j]$ on $(X_j, X_i)$!)*
     - **Termination:** Each arc $(X_i, X_j)$ enters $Q$ at most $d$ times (once per deletion from $D[X_j]$), and `REVISE` costs $O(d^2)$, bounding runtime by **$O(e\, d^3)$** for $e$ binary constraints of max domain size $d$. When `AC3` returns `FALSE`, some $D[X_i] = \emptyset$, proving inconsistency by (2); when $Q = \emptyset$, every constraint arc is arc-consistent by (1). $\blacksquare$
   - **Full Lookahead (MAC — Maintaining Arc Consistency):** Runs AC-3 after *every* variable assignment over the unassigned variables (used in ESI CRP 2021–2022 4-Queens exam!).

### Worked Exam Trace: 4-Queens with Full Lookahead (ESI CRP 2021–2022)
Variables $X_1, X_2, X_3, X_4 \in \{1, 2, 3, 4\}$ (column of queen in row $i$), binary constraints $X_i \ne X_j$ and $|X_i - X_j| \ne |i - j|$:
1. **Branch $X_1 = 1$:** Initial pruning against $X_1 = 1$ yields $D(X_2) = \{3, 4\}$, $D(X_3) = \{2, 4\}$, $D(X_4) = \{2, 3\}$.
   - Run **AC-3** on unassigned arcs:
     - `REVISE(X_2, X_3)`: $X_2 = 3$ conflicts diagonally with both $X_3 = 2$ ($|3-2|=1$) and $X_3 = 4$ ($|3-4|=1$) $\implies$ delete $3$, leaving $D(X_2) = \{4\}$.
     - `REVISE(X_3, X_2)`: against $D(X_2) = \{4\}$, $X_3 = 4$ conflicts in column $\implies$ delete $4$, leaving $D(X_3) = \{2\}$.
     - `REVISE(X_3, X_4)`: against $D(X_4) = \{2, 3\}$, $X_3 = 2$ conflicts with $X_4 = 2$ (column) and $X_4 = 3$ (diagonal $|2-3|=1=|3-4|$) $\implies$ delete $2$, leaving $D(X_3) = \emptyset$!
   - **Domain wipeout:** AC-3 immediately proves $X_1 = 1$ cannot be extended, backtracking without exploring any subtree!
2. **Branch $X_1 = 2$:** Initial pruning against $X_1 = 2$ yields $D(X_2) = \{4\}$, $D(X_3) = \{1, 3\}$, $D(X_4) = \{1, 3, 4\}$.
   - Run **AC-3** on unassigned arcs:
     - `REVISE(X_3, X_2)`: against $D(X_2) = \{4\}$, $X_3 = 3$ conflicts diagonally ($|3-4|=1$) $\implies D(X_3) = \{1\}$.
     - `REVISE(X_4, X_2)`: $X_4 = 4$ conflicts in column $\implies D(X_4) = \{1, 3\}$.
     - `REVISE(X_4, X_3)`: against $D(X_3) = \{1\}$, $X_4 = 1$ conflicts in column $\implies D(X_4) = \{3\}$.
   - All domains become singletons **solely via AC-3 propagation**, yielding the solution **$(X_1, X_2, X_3, X_4) = (2, 4, 1, 3)$**. $\blacksquare$
