---
title: Approximation Algorithms and Inapproximability Gaps
aliases:
  - Approximation Algorithms
  - Vertex Cover Approximation
  - Metric TSP
  - Christofides Algorithm
  - FPTAS Knapsack
tags:
  - algo-complexity
  - approximation-algorithms
  - fptas
  - inapproximability
  - esi-concours
module: CRP / TOAI
importance: high
status: complete
---

# Approximation Algorithms and Inapproximability Gaps

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 3 Breadth (Beyond Core `CRP` / `TOAI`, 1h30–2h00)**
> When NP-hard problems lack polynomial exact algorithms (assuming $\mathbf{P} \ne \mathbf{NP}$), `CRP`/`TOAI` introduce approximate/heuristic solvers. While specific named proofs like **Christofides** and **Knapsack FPTAS** were *not* found in recent 2021–2026 `CRP`/`RO` CFs (prioritize Notes `01–07` and `09` first!), they represent standard Doctorat *Algorithmique et complexité* breadth for **provable multiplicative approximation ratios $\alpha$**, greedy-trap counterexamples, PTAS/FPTAS, and **gap reductions**.

## Prerequisites & Connections
- [Dynamic Programming & 0/1 Knapsack](03_Dynamic_Programming_and_Greedy_Proofs.md)
- [MST & Eulerian Tours](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [Strong NP-Completeness & Reductions](07_Complexity_Classes_Reductions_and_NP_Completeness.md)
- [Complexity & Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Why Approximation Beats Pure Heuristics:** When exact optimal takes exponential time, a heuristic might do great *today* and fail catastrophically *tomorrow*, whereas an $\alpha$-approximation algorithm carries a mathematical warranty: $\text{ALG} \le \alpha \cdot \text{OPT}$ on **every** input!
> - **How Vertex Cover 2-Approx Works:** Pick *both* endpoints of any uncovered edge $\{u,v\}$: every real optimal cover MUST pay at least $1$ vertex for that edge while you pay $2$, so you are guaranteed $\le 2\times$ optimal!
> - **Why General TSP Cannot Be Approximated:** If you could $\alpha$-approximate general TSP, you could distinguish $n$ cheap weight-$1$ edges (Hamiltonian Cycle exists, tour $= n$) from hitting a weight-$(\alpha n)$ trap edge—which would instantly solve $\mathbf{NP}$-complete Hamiltonian Cycle in $\mathbf{P}$!

---

## 1. Formal Approximation Guarantees

An algorithm $\mathcal{A}$ is an **$\alpha$-approximation algorithm** ($\alpha \ge 1$ convention, or $c \le 1$ for maximization) for an optimization problem if it runs in polynomial time and for every instance $I$:
- **Minimization:** $\text{ALG}(I) \le \alpha \cdot \text{OPT}(I)$ ($\alpha \ge 1$).
- **Maximization:** $\text{ALG}(I) \ge \frac{1}{\alpha} \cdot \text{OPT}(I)$ (equivalently $\text{OPT}(I) \le \alpha \cdot \text{ALG}(I)$).

### Hierarchy of Approximation Schemes
- **PTAS (Polynomial-Time Approximation Scheme):** For every fixed $\epsilon > 0$, finds a $(1+\epsilon)$-approximation in time $O(n^{f(1/\epsilon)})$ (polynomial in $n$, possibly exponential in $1/\epsilon$, e.g., Euclidean TSP).
- **FPTAS (Fully Polynomial-Time Approximation Scheme):** Runs in time **polynomial in both $n$ and $1/\epsilon$**, e.g., $O(n^3 / \epsilon)$ for 0/1 Knapsack.

---

## 2. Classic Approximation Algorithms & Proofs

### A. 2-Approximation for Minimum Vertex Cover (via Maximal Matching)
**Algorithm (`Approx-Vertex-Cover`):**
```text
C := empty set
E' := E
while E' is non-empty:
    pick any edge (u, v) in E'
    C := C union {u, v}
    remove from E' every edge incident to u or v
return C
```
**Proof of 2-Approximation:**
1. **Feasibility:** Every edge of $E$ is removed only when at least one of its endpoints enters $C$, so $C$ is a valid vertex cover.
2. **Matching Lower Bound:** Let $M \subseteq E$ be the set of edges picked in the loop. No two edges in $M$ share an endpoint, so $M$ is a **matching**.
3. Any valid vertex cover — in particular $C^*$ — must contain at least one endpoint from every edge in $M$. Since edges in $M$ are vertex-disjoint:
   $$\text{OPT} = |C^*| \ge |M|$$
4. Our algorithm adds both endpoints of each edge in $M$:
   $$|C| = 2|M| \le 2\,|C^*| = 2\,\text{OPT} \quad \blacksquare$$
*Exam Trap (Why Greedy Max-Degree Fails!):* Greedily picking the highest-degree vertex achieves only $\Theta(\log n)$ approximation (can be forced into picking $\Omega(\log n)$ times more vertices via bipartite star-set constructions!). Also, under the Unique Games Conjecture, Vertex Cover has no $(2-\epsilon)$-approximation!

### B. 2-Approximation & 1.5-Approximation (Christofides) for Metric TSP
Assume edge costs satisfy the **triangle inequality**: $\forall u, v, w,\ c(u, w) \le c(u, v) + c(v, w)$.

#### 1. Double-Tree 2-Approximation
1. Compute an MST $T$ of $G$ ($O(E \log V)$).
2. Double every edge of $T$ to get an Eulerian multigraph $H$ of total cost $2\,c(T)$.
3. Compute an Eulerian tour of $H$ and **shortcut** repeated vertices (preorder traversal of $T$).
**Proof:**
- Deleting any single edge from an optimal TSP tour $T^*$ leaves a spanning tree $\implies c(T) \le c(T^*) = \text{OPT}$.
- By the triangle inequality, shortcutting repeated vertices never increases tour cost:
  $$c(\text{Tour}) \le c(H) = 2\,c(T) \le 2\,\text{OPT} \quad \blacksquare$$

#### 2. Christofides–Serdyukov 1.5-Approximation
1. Compute an MST $T$ ($c(T) \le \text{OPT}$).
2. Let $O \subseteq V$ be the set of odd-degree vertices in $T$ ($|O|$ is always even by the Handshaking Lemma!).
3. Compute a **minimum-weight perfect matching** $M^*$ on $O$ ($O(n^3)$ via Edmonds' Blossom algorithm).
4. Combine $T \cup M^*$ (now all vertices have even degree $\implies$ Eulerian!), find Eulerian circuit, and shortcut repeated vertices.
**Proof that $c(M^*) \le \frac{1}{2}\text{OPT}$:**
Restrict the optimal TSP tour $T^*$ to vertices in $O$ via shortcutting; by triangle inequality, $c(T^*_O) \le c(T^*) = \text{OPT}$.
Since $|O|$ is even, $T^*_O$ alternates into two disjoint perfect matchings $M_1, M_2$ on $O$ ($c(M_1) + c(M_2) = c(T^*_O) \le \text{OPT}$).
The cheaper of the two has cost $\le \frac{1}{2}\text{OPT}$, so the minimum-weight matching satisfies $c(M^*) \le \min(c(M_1), c(M_2)) \le \frac{1}{2}\text{OPT}$. Thus:
$$c(\text{Tour}) \le c(T) + c(M^*) \le \text{OPT} + \frac{1}{2}\text{OPT} = \frac{3}{2}\,\text{OPT} \quad \blacksquare$$

### C. Greedy Set Cover ($H_n$-Approximation)
Given universe $U$ ($|U|=n$) and collection $\mathcal{S} = \{S_1, \dots, S_m\}$ of subsets:
At each step, pick $S_i$ maximizing $|S_i \cap R|$ (number of newly covered uncovered elements in $R$).
**Charging Proof:** Assign each element $e \in S_i \cap R$ a price $p(e) = \frac{1}{|S_i \cap R|}$ when first covered, so $\text{ALG} = \sum_{e \in U} p(e)$.
Order $U = \{e_1, \dots, e_n\}$ by time of coverage. Just before $e_k$ is covered, at least $n - k + 1$ elements remain uncovered; since $\text{OPT}$ sets cover all of $U$ (hence all remaining $n - k + 1$ elements), by pigeonhole principle at least one optimal set covers $\ge \frac{n - k + 1}{\text{OPT}}$ remaining elements. Greedy picks a set covering at least as many, so:
$$p(e_k) \le \frac{\text{OPT}}{n - k + 1} \implies \text{ALG} = \sum_{k=1}^n p(e_k) \le \text{OPT} \sum_{k=1}^n \frac{1}{n - k + 1} = H_n \cdot \text{OPT} \le (\ln n + 1)\,\text{OPT} \quad \blacksquare$$

### D. 2-Approximation for Load Balancing (List Scheduling / Graham)
Assign $n$ jobs with processing times $t_1, \dots, t_n$ to $m$ identical machines to minimize makespan $T = \max_i L_i$.
**Greedy List Scheduling:** Assign each job to the currently least-loaded machine.
**Proof:** Let $j^*$ be the last job finishing at makespan $T$, assigned to machine $i^*$ when its load was $L_{i^*} - t_{j^*}$. Since $i^*$ was least-loaded at that moment, every machine had load $\ge L_{i^*} - t_{j^*}$:
$$L_{i^*} - t_{j^*} \le \frac{1}{m}\sum_{k \ne j^*} t_k \le \frac{1}{m}\sum_{k=1}^n t_k \le \text{OPT}$$
Also $\text{OPT} \ge t_{j^*}$ (every job must run on one machine). Adding both bounds gives:
$$T = (L_{i^*} - t_{j^*}) + t_{j^*} \le \text{OPT} + \text{OPT} = 2\,\text{OPT} \quad \blacksquare$$
*(Sorting jobs decreasingly first — LPT rule — tightens ratio to $\frac{4}{3} - \frac{1}{3m}$.)*

---

## 3. FPTAS for 0/1 Knapsack

Standard DP by capacity takes $O(nW)$ (pseudo-polynomial). Re-index DP **by total value**:
- Let $V_{\max} = \max_i v_i$, so $\text{OPT} \le n V_{\max}$.
- State $W[i, v]$ = **minimum weight** needed from items $\{1,\dots,i\}$ to achieve total value $\ge v$:
  $$W[i, v] = \min\!\big(W[i-1, v],\; w_i + W[i-1, \max(0, v - v_i)]\big)$$
  Runs in $O(n^2 V_{\max})$ time.
- **Scaling Trick (FPTAS):** Given $\epsilon \in (0, 1)$, let scaling factor $K = \frac{\epsilon V_{\max}}{n}$ and define rounded integer values:
  $$v'_i = \left\lfloor \frac{v_i}{K} \right\rfloor$$
  Run value-indexed DP on $(w_i, v'_i)$ and return optimal subset $S'$.
- **Runtime:** $\max_i v'_i \le \frac{V_{\max}}{K} = \frac{n}{\epsilon} \implies$ time $O\!\left(n^2 \cdot \frac{n}{\epsilon}\right) = O\!\left(\frac{n^3}{\epsilon}\right)$ (polynomial in $n$ and $1/\epsilon$!).
- **Approximation Proof:** First discard any infeasible item with $w_i > W$ so that $\text{OPT} \ge V_{\max}$ holds trivially. Since $K v'_i \le v_i < K(v'_i + 1)$ and $|S^*| \le n$, for optimal original set $S^*$:
  $$\sum_{i \in S'} v_i \ge K \sum_{i \in S'} v'_i \ge K \sum_{i \in S^*} v'_i > \sum_{i \in S^*} (v_i - K) = \text{OPT} - |S^*| K \ge \text{OPT} - n \cdot \frac{\epsilon V_{\max}}{n} \ge (1 - \epsilon)\,\text{OPT} \quad \blacksquare$$

---

## 4. Hardness of Approximation (General TSP Inapproximability)

**Theorem:** Unless $\mathbf{P} = \mathbf{NP}$, **General TSP** (without triangle inequality) has **no polynomial-time $\alpha$-approximation algorithm** for *any* polynomial-time computable $\alpha \ge 1$ (not even $2^n$-approximation!).

**Gap-Reduction Proof ($\text{UHAM} \le_p \text{TSP}$):**
Given unweighted undirected graph $G = (V, E)$ with $|V| = n$, construct complete symmetric weighted graph $G'$ on $V$ with edge weights:
$$w(u, v) = \begin{cases} 1 & \text{if } (u, v) \in E \\ \alpha \cdot n + 1 & \text{if } (u, v) \notin E \end{cases}$$
- **If $G$ has a Hamiltonian cycle:** $G'$ has a tour of total weight $\text{OPT}(G') = n$.
- **If $G$ has NO Hamiltonian cycle:** Every tour in $G'$ must use at least one non-edge of weight $\alpha n + 1$, so $\text{OPT}(G') \ge (n - 1) + (\alpha n + 1) > \alpha n$.
Therefore, any $\alpha$-approximation algorithm on $G'$ returns a tour of cost $\le \alpha n$ **iff** $G$ is Hamiltonian — solving NP-Complete $\text{UHAM}$ in polynomial time! $\blacksquare$
