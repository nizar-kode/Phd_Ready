---
title: Linear Programming, Duality, and Branch and Bound
aliases:
  - Linear Programming
  - Simplex Algorithm
  - LP Duality
  - Branch and Bound
  - PLNE
tags:
  - algo-complexity
  - linear-programming
  - duality
  - branch-and-bound
  - esi-concours
module: RO / TOAI / CRP
importance: high
status: complete
---

# Linear Programming, Duality, and Branch and Bound

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 1 (ESI 1CS RO / 2CS TOAI & CRP, 1h30–2h00)**
> ESI Operations Research and Optimization exams test: (1) formulating real problems as LP/ILP (PL/PLNE), (2) running Simplex tableau iterations (including Two-Phase & deducing optimal tableaus after adding a constraint), (3) constructing the Dual LP and applying **Weak/Strong Duality & Complementary Slackness**, and (4) executing **Branch and Bound** (*Séparation et Évaluation*) on ILP, 0/1 Knapsack, and TSP.

## Prerequisites & Connections
- [Max-Flow Min-Cut as LP Dual Pair](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [Branch & Bound vs A* Search](06_State_Space_Search_AStar_Games_and_CSP.md)
- [ILP is NP-Complete whereas LP is in P](07_Complexity_Classes_Reductions_and_NP_Completeness.md)
- [Lagrangian Duality & KKT Generalization](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Simplex Geometry:** Linear constraints carve out a multi-dimensional diamond (*convex polytope*). Since the objective is flat, the best point always sits at a **corner (Basic Feasible Solution)**. Simplex starts at one corner and walks uphill along edges until no uphill direction exists!
> - **LP Duality:** Think of the Primal as maximizing factory profit from limited resources, and the Dual as pricing each unit of resource as cheaply as possible while still matching every product's revenue. At optimality, both prices equal!
> - **Branch & Bound (ILP):** Continuous LP is fast ($\mathbf{P}$), integer LP is $\mathbf{NP}$-hard. So drop integrality to get a fast fractional **upper bound**, branch on a fractional variable ($x_i \le \lfloor v \rfloor$ vs $x_i \ge \lceil v \rceil$), and prune any branch whose relaxed bound can't beat your best integer solution found so far!

---

## 1. Linear Programming (LP) & Simplex Method

### Standard Form (for Simplex)
$$\max_{x \in \mathbb{R}^n}\ c^T x \qquad \text{subject to}\quad Ax = b,\quad x \ge 0$$
where $A \in \mathbb{R}^{m \times n}$ has full row rank $m \le n$, and $b \ge 0$.
Inequalities $\sum a_{ij} x_j \le b_i$ become equalities via non-negative **slack variables** $s_i \ge 0$; unrestricted variables become $x_j^+ - x_j^-$ with $x_j^+, x_j^- \ge 0$.

### Basic Feasible Solutions (BFS) & Geometry
Partition columns of $A = [B \mid N]$ where $B \in \mathbb{R}^{m \times m}$ is invertible (the **basis**):
- **Basic variables:** $x_B = B^{-1} b - B^{-1} N x_N$. Setting non-basic $x_N = 0$ yields $x_B = B^{-1} b$.
- If $x_B \ge 0$, $(x_B, 0)$ is a **Basic Feasible Solution** (a vertex / extreme point of the convex polytope $\{x \ge 0 : Ax = b\}$).
- **Fundamental Theorem of LP:** If an LP has a finite optimal value, at least one optimal solution is a BFS (vertex).

### Simplex Tableau Mechanics
Substitute $x_B = B^{-1}b - B^{-1}N x_N$ into $z = c_B^T x_B + c_N^T x_N$:
$$z = c_B^T B^{-1} b + \underbrace{(c_N^T - c_B^T B^{-1} N)}_{\bar{c}_N^T \text{ (reduced costs)}} x_N$$
1. **Optimality Test:** For maximization, if all reduced costs $\bar{c}_j \le 0$, current BFS is **optimal**.
2. **Entering Variable:** Pick $j$ with $\bar{c}_j > 0$ (Dantzig rule: largest $\bar{c}_j$; **Bland's rule**: smallest index $j$ prevents cycling!).
3. **Unboundedness Test:** Let column $d = B^{-1} A_j$. If $d_i \le 0$ for all $i = 1 \dots m$, we can increase $x_j \to +\infty$ while keeping $x_B \ge 0$ $\implies$ LP is **unbounded**.
4. **Leaving Variable (Minimum Ratio Test):** Choose row $r \in \arg\min_{i : d_i > 0} \frac{(B^{-1}b)_i}{d_i}$ to preserve feasibility $x_B \ge 0$.
5. **Pivot:** Update tableau via Gauss-Jordan elimination on $(r, j)$.

> [!TIP]
> **`1CS RO` Exam Shortcuts (`2023–2026` Final Blueprint)**
> - **Infinite / Multiple Optimal Solutions:** At optimality ($\bar{c}_j \le 0$ for all non-basic $j$), if some **non-basic variable** has reduced cost $\bar{c}_j = 0$, pivoting it in yields another optimal BFS—and any convex combination $\lambda x^{*(1)} + (1-\lambda) x^{*(2)}$ ($\lambda \in [0,1]$) is optimal!
> - **Adding a Constraint Without Re-Running Simplex (`2023–2026`):** Check if the optimal point $x^*$ of $(P)$ already satisfies the new constraint $a_{m+1}^T x \le b_{m+1}$. If **yes**, $x^*$ remains optimal for $(P')$! Append the slack row and eliminate basic variables from it using pivot rows. If **no**, substitute basic variables to get a negative RHS (`b' < 0`) and apply **Dual Simplex** (or prove infeasibility).
> - **Deleting a Constraint Without Re-Running Simplex (`2024–2025`):** If the deleted constraint $i$ had a **basic slack $s_i^* > 0$** (non-binding!), removing its row and slack column leaves the remaining BFS feasible and optimal ($\bar{c}_j \le 0$ unchanged). If $s_i$ was **non-basic** (binding constraint, $\bar{c}_{s_i} < 0$), removing $s_i \ge 0$ frees the objective to improve further—check unboundedness or pivot from the relaxed tableau!
> - **Reading Dual Optimum Directly (`2022–2023`):** For canonical $\max c^T x \text{ s.t. } Ax \le b, x \ge 0$, the dual optimum $y_i^*$ is simply **$-\bar{c}_{s_i} \ge 0$** (negated reduced cost of slack $s_i$) in the final Primal Simplex objective row!

### Artificial Variables (Two-Phase & Big-M)
When no obvious feasible basis exists (e.g., $\ge$ or $=$ constraints with $b_i > 0$):
- **Two-Phase Simplex:** Add artificial variables $a_i \ge 0$; Phase I minimizes $\sum a_i$ (equivalently maximizes $-\sum a_i$). Original LP is feasible **iff** Phase I optimal objective $= 0$. Drop artificial variables and run Phase II with original $c^T x$.
- **Complexity:** Worst-case exponential (Klee–Minty cube: $2^n - 1$ pivots), smoothed polynomial in practice; Interior-Point / Ellipsoid methods solve LP in **polynomial time** ($LP \in \mathbf{P}$).

---

## 2. LP Duality & Complementary Slackness

### Primal-Dual Pair (Canonical Form)
$$\begin{aligned}
\text{(Primal } P\text{):} \quad & \max_{x \ge 0}\ c^T x \quad \text{s.t.}\quad Ax \le b \\
\text{(Dual } D\text{):} \quad & \min_{y \ge 0}\ b^T y \quad \text{s.t.}\quad A^T y \ge c
\end{aligned}$$
**General Conversion Rules (Primal $\leftrightarrow$ Dual):**
- Primal constraint $\le$ $\iff$ Dual variable $y_i \ge 0$; constraint $=$ $\iff$ $y_i \in \mathbb{R}$ (unrestricted); constraint $\ge$ $\iff$ $y_i \le 0$ (for max-to-min).
- Primal variable $x_j \ge 0$ $\iff$ Dual constraint $(A^T y)_j \ge c_j$; $x_j \in \mathbb{R}$ $\iff$ $(A^T y)_j = c_j$.

### Three Duality Theorems
1. **Weak Duality:** For any primal feasible $x$ and dual feasible $y$:
   $$c^T x \le (A^T y)^T x = y^T (A x) \le y^T b = b^T y$$
   *Consequence:* If $P$ is unbounded, $D$ is infeasible (and vice versa). If $c^T x^* = b^T y^*$, both are optimal!
2. **Strong Duality:** If $P$ has a finite optimal solution $x^*$, then $D$ has a finite optimal solution $y^*$ with **$c^T x^* = b^T y^*$** (zero duality gap). Note: both $P$ and $D$ can simultaneously be infeasible!
   *(Classic application: **Max-Flow Min-Cut** is literally Strong LP Duality!)*
3. **Complementary Slackness (Écarts Complémentaires):**
   Feasible $x^*$ and $y^*$ are optimal **iff**:
   $$y_i^* \,(b_i - (Ax^*)_i) = 0 \quad \forall i \qquad \text{and} \qquad x_j^* \,((A^T y^*)_j - c_j) = 0 \quad \forall j$$
   *Exam Shortcut:* Given a candidate primal solution $x^*$, plug it into complementary slackness to solve a tiny linear system for $y^*$, then verify dual feasibility $A^T y^* \ge c, y^* \ge 0$ to **prove optimality without running Simplex**!

---

## 3. Integer Linear Programming (PLNE) & Branch and Bound

In **Integer Linear Programming (PLNE / ILP)**, we restrict $x \in \mathbb{Z}^n$ (or $x \in \{0, 1\}^n$). Unlike LP, ILP is **NP-Hard** (even 0/1 ILP is NP-Complete).

### Branch and Bound (Séparation et Évaluation) Architecture
For a maximization problem with global incumbent lower bound $LB$ (initially $-\infty$ or heuristic feasible value):
1. **Relaxation & Evaluation (Upper Bound $UB$):** Solve a tractable relaxation (e.g., LP relaxation dropping integrality $x \in \mathbb{Z} \to x \in \mathbb{R}$, or fractional knapsack).
2. **Fathoming / Pruning Rules (Élagage):** Discard node $N$ if any of the three holds:
   - **Infeasibility:** Relaxation has no feasible solution.
   - **Integrality:** Relaxation optimal solution $x^{\text{rel}}$ satisfies all integer constraints $\implies$ update $LB \leftarrow \max(LB, z(x^{\text{rel}}))$ and prune subtree!
   - **Bound Pruning (Dominance):** $UB(N) \le LB$ (for max; or $LB(N) \ge UB_{\text{best}}$ for min). No integer completion inside $N$ can beat the current best!
3. **Branching (Séparation):** Choose a fractional variable $x_k^* \notin \mathbb{Z}$ and partition into two child subproblems:
   $$x_k \le \lfloor x_k^* \rfloor \qquad \text{and} \qquad x_k \ge \lceil x_k^* \rceil$$
4. **Search Strategy:** Best-First Search (priority queue ordered by best $UB$ — minimizes explored nodes) vs. DFS (low memory $O(d)$, finds quick feasible $LB$).

### Classic ESI Exam Applications
- **0/1 Knapsack Upper Bound (Dantzig Bound):** Sort remaining unfixed items by $v_i / w_i$ descending; fill remaining capacity fractionally:
  $$UB = V_{\text{current}} + \sum_{j \text{ full}} v_j + \frac{C_{\text{rem}}}{w_k} v_k$$
  Branch on next item $x_i = 1$ vs. $x_i = 0$.
- **TSP Lower Bounds:**
  - *Assignment Relaxation (Hungarian Algorithm, $O(n^3)$):* Relax subtour constraints, find minimum-weight cycle cover.
  - *Reduced Cost Matrix Bound (Little et al.):* Subtract row minima then column minima from cost matrix; sum of reductions is $LB$. Branch on edge $(i, j)$ with maximum regret penalty (sum of second-min in row $i$ and col $j$) into *include $(i,j)$* vs *forbid $(i,j)$*.
  - *1-Tree Bound (Held–Karp):* Minimum spanning tree on $V \setminus \{1\}$ plus two cheapest edges incident to vertex $1$.
