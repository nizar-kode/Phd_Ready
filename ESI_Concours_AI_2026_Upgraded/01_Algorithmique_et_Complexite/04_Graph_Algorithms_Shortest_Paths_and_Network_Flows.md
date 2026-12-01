---
title: Graph Algorithms, Shortest Paths, MSTs, and Network Flows
aliases:
  - Graph Algorithms
  - Dijkstra
  - Bellman-Ford
  - Max-Flow Min-Cut
  - Ford-Fulkerson
  - Minimum Spanning Tree
tags:
  - algo-complexity
  - graph-theory
  - shortest-paths
  - max-flow
  - mst
  - esi-concours
module: RO / CRP
importance: critical
status: complete
---

# Graph Algorithms, Shortest Paths, MSTs, and Network Flows

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 1 (ESI 1CS RO / 2CS CRP, 1h30–2h00)**
> Graph problems span both **1CS RO** (Dijkstra, Bellman-Ford, Ford-Fulkerson, Kruskal, PERT/CPM longest path in DAG, Graph Coloring) and **2CS CRP** (BFS/DFS complexity & completeness, SCCs, structural invariants). Expect exact correctness proofs (loop invariants, cut property, augmenting paths / bottleneck reinforcement) and step-by-step execution traces.

## Prerequisites & Connections
- [Asymptotic Analysis & Complexity](01_Asymptotic_Analysis_Recurrences_and_Amortized.md)
- [Union-Find & Binary Heaps](02_Data_Structures_Sorting_and_External_Memory.md)
- [LP Duality (Dual of Max-Flow is Min-Cut)](05_Linear_Programming_Duality_and_Branch_and_Bound.md)
- [A* Search as Heuristic Dijkstra](06_State_Space_Search_AStar_Games_and_CSP.md)
- [Hamiltonian Cycle, 3-COL, Clique](07_Complexity_Classes_Reductions_and_NP_Completeness.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **BFS vs. DFS:** BFS ripples outward layer-by-layer (guarantees fewest hops), while DFS dives deep along one path until stuck (ideal for topological sorting and strongly connected components).
> - **Dijkstra vs. Bellman-Ford:** Dijkstra permanently locks the closest unvisited node—safe *only* when edge weights are $\ge 0$ so later detours can never get cheaper! With negative weights, Bellman-Ford relaxes *all* edges $|V|-1$ rounds so negative detours propagate safely.
> - **Max-Flow Min-Cut (`RO` Favorite):** Imagine pushing water from $s$ to $t$: you can keep increasing total flow *if and only if* there is still an unsaturated path (allowing backward cancellation on residual edges!). When no path remains, the saturated edges separating reachable from unreachable vertices form the tight bottleneck **Min-Cut**!

---

## 1. Graph Traversals & Structural Decomposition

For $G = (V, E)$ with $|V|$ vertices and $|E|$ edges represented via adjacency lists:

### A. BFS (Parcours en Largeur)
- Uses a FIFO queue; discovers vertices in non-decreasing order of hop distance $\delta(s, v)$.
- **Time:** $O(|V| + |E|)$; **Space:** $O(|V|)$ (graph traversal) vs. $O(b^d)$ in implicit infinite state spaces!
- **Bipartiteness Test:** $G$ is bipartite $\iff$ $G$ contains no odd-length cycle $\iff$ BFS 2-coloring succeeds without same-color edge conflicts.

### B. DFS (Parcours en Profondeur) & Edge Classification
Maintain discovery/finish timestamps $d[u], f[u]$ ($1 \le d[u] < f[u] \le 2|V|$):
- **Tree edge:** $(u, v)$ discovers white vertex $v$.
- **Back edge:** $v$ is grey (ancestor of $u$). **Cycle Theorem:** Directed graph $G$ has a cycle $\iff$ DFS produces at least one back edge.
- **Forward edge:** $v$ is black and $d[u] < d[v]$ (descendant).
- **Cross edge:** $v$ is black and $d[v] < d[u]$.
- **Parenthesis Theorem:** Intervals $[d[u], f[u]]$ and $[d[v], f[v]]$ are either completely disjoint or one is strictly nested inside the other.

### C. Topological Sort & Strongly Connected Components (SCC)
- **DAG Topological Sort:** Order vertices by decreasing finish time $f[u]$ (or Kahn's in-degree $0$ BFS in $O(|V| + |E|)$).
- **Kosaraju / Tarjan SCCs:** Find maximal subsets $C \subseteq V$ where $\forall u, v \in C,\ u \leadsto v \text{ and } v \leadsto u$, in $O(|V| + |E|)$. Condensing SCCs yields a DAG.

---

## 2. Shortest Paths (Plus Courts Chemins)

### Edge Relaxation Invariant
Maintain upper bound $d[v] \ge \delta(s, v)$ initialized to $d[s] = 0$, $d[v] = +\infty$ for $v \ne s$:
```text
RELAX(u, v, w):
    if d[u] + w(u, v) < d[v]:
        d[v] := d[u] + w(u, v)
        pred[v] := u
```
**Path-Relaxation Property:** If $p = \langle v_0, v_1, \dots, v_k \rangle$ is a shortest path from $s = v_0$ to $v_k$ and edges $(v_0,v_1), \dots, (v_{k-1}, v_k)$ are relaxed in order (even interspersed with other relaxations), then $d[v_k] = \delta(s, v_k)$.

### A. Dijkstra's Algorithm (Non-Negative Weights $w \ge 0$)
```text
Dijkstra(G = (V, E), w, s):
    for each v in V:
        d[v] := +inf; pred[v] := NIL
    d[s] := 0
    S := empty set
    Q := MinPriorityQueue(V, key = d)
    while Q != empty:
        u := ExtractMin(Q)
        S := S U {u}
        for each v in Adj[u]:
            if d[u] + w(u, v) < d[v]:
                d[v] := d[u] + w(u, v)
                pred[v] := u
                DecreaseKey(Q, v, d[v])
    return d, pred
```
- **Loop Invariant (Settled Set & Frontier):** At the start of each `while` iteration:
  1. For every settled vertex $v \in S$, $d[v] = \delta(s, v)$.
  2. For every unsettled vertex $v \in Q = V \setminus S$, $d[v]$ equals the minimum weight of any $s \leadsto v$ path whose internal vertices all lie in $S$ (so $d[v] \ge \delta(s, v)$).
- **Initialization:** Initially $S = \emptyset$ (clause 1 holds vacuously), $d[s] = 0 = \delta(s, s)$, and $d[v] = +\infty$ for $v \ne s$ (no internal vertices in $S = \emptyset$).
- **Maintenance:** Suppose $u = \text{ExtractMin}(Q)$ is chosen and, for contradiction, $d[u] > \delta(s, u)$ (first incorrect settlement). Let $p: s \leadsto u$ be an actual shortest path. Since $s \in S$ (after iter 1; at iter 1 $u=s$ has $d[s]=0=\delta(s,s)$) and $u \notin S$, $p$ must cross the cut $(S, V \setminus S)$ at some first edge $(x, y)$ with $x \in S, y \in Q$.
  By clause 1 on $x \in S$, $d[x] = \delta(s, x)$. When $x$ entered $S$, edge $(x, y)$ was relaxed, giving $d[y] \le d[x] + w(x, y) = \delta(s, y)$. Because all edge weights satisfy **$w \ge 0$**, the subpath $y \leadsto u$ has weight $\ge 0$, so $\delta(s, y) \le \delta(s, u)$, yielding:
  $$d[y] \le \delta(s, y) \le \delta(s, u) < d[u]$$
  Contradiction! `ExtractMin(Q)` guarantees $d[u] \le d[y]$. Thus $d[u] = \delta(s, u)$ upon adding $u$ to $S$, and relaxing every $(u, v)$ updates clause 2 for $S \cup \{u\}$.
- **Termination:** Each iteration removes one vertex from $Q$, so after $|V|$ steps $Q = \emptyset$ and $S = V$; by clause 1, $d[v] = \delta(s, v)$ for all $v \in V$. $\blacksquare$
- **Complexity:** $O((|V| + |E|) \log |V|)$ with Binary Heap; $O(|E| + |V| \log |V|)$ with Fibonacci Heap; $O(|V|^2)$ with array (optimal for dense graphs).
- **Why Dijkstra Fails on Negative Edges:** Once $u$ is added to $S$, Dijkstra never re-relaxes $u$; a negative edge $(v, u)$ found later could reduce $\delta(s, u)$.

### B. Bellman–Ford Algorithm (Arbitrary Weights & Negative Cycle Detection)
```text
BellmanFord(G = (V, E), w, s):
    for each v in V:
        d[v] := +inf; pred[v] := NIL
    d[s] := 0
    for i := 1 to |V| - 1:
        for each (u, v) in E:
            RELAX(u, v, w)
    for each (u, v) in E:
        if d[u] + w(u, v) < d[v]:
            return FALSE   // Negative-weight cycle reachable from s
    return TRUE
```
- **Loop Invariant (Pass $i$):** After $i$ iterations of the outer `for` loop ($0 \le i \le |V|-1$), for every vertex $v \in V$:
  1. $d[v] \ge \delta(s, v)$ (Upper-Bound Property, assuming no negative cycle makes $\delta = -\infty$).
  2. $d[v] \le \delta_i(s, v)$, where $\delta_i(s, v)$ is the minimum weight of any $s \leadsto v$ walk using at most $i$ edges.
- **Initialization ($i = 0$):** $d[s] = 0 = \delta_0(s, s)$ and $d[v] = +\infty = \delta_0(s, v)$ for $v \ne s$.
- **Maintenance ($i-1 \to i$):** Take any vertex $v$ reachable via at most $i$ edges, and let $p = \langle v_0=s, v_1, \dots, v_k=v \rangle$ ($k \le i$) achieve $\delta_i(s, v)$. Its prefix $s \leadsto v_{k-1}$ uses $k-1 \le i-1$ edges and has weight $\delta_{i-1}(s, v_{k-1})$. By the invariant after pass $i-1$, $d[v_{k-1}] \le \delta_{i-1}(s, v_{k-1})$. When pass $i$ relaxes $(v_{k-1}, v_k)$, monotonicity of `RELAX` yields $d[v] \le d[v_{k-1}] + w(v_{k-1}, v_k) \le \delta_{i-1}(s, v_{k-1}) + w(v_{k-1}, v_k) = \delta_i(s, v)$, while $d[v]$ only takes realized walk weights ($\ge \delta(s, v)$).
- **Termination ($i = |V| - 1$):**
  - *No reachable negative cycle:* Every reachable vertex has a simple shortest path of at most $|V|-1$ edges, so $\delta_{|V|-1}(s, v) = \delta(s, v)$ and clauses 1–2 yield $d[v] = \delta(s, v)$ for all $v \in V$. By triangle inequality, every $(u, v) \in E$ satisfies $d[u] + w(u, v) \ge d[v]$, so the algorithm returns `TRUE`.
  - *Reachable negative cycle $c = \langle v_0, \dots, v_m \rangle$ ($v_m = v_0$, $\sum w < 0$):* If the final loop returned `TRUE`, summing $d[v_j] \le d[v_{j-1}] + w(v_{j-1}, v_j)$ around $c$ would give $0 \le \sum_{j=1}^m w(v_{j-1}, v_j) < 0$ — contradiction! Thus the final pass detects $d[u]+w(u,v) < d[v]$ and returns `FALSE`. $\blacksquare$
- **Complexity:** $O(|V| \cdot |E|)$ time, $O(|V|)$ space.

### C. DAG Shortest Paths & Floyd–Warshall (All-Pairs)
- **DAG Shortest Paths:** Topological sort + 1 relaxation pass in topological order $\implies O(|V| + |E|)$ (works with negative weights!). Basis for **PERT / CPM Longest Path** scheduling (Critical Path = zero-slack tasks where earliest start $t_{\min}(i) = t_{\max}(i)$).
- **Floyd–Warshall (Dynamic Programming):**
  Let $D^{(k)}[i, j]$ = shortest path weight from $i$ to $j$ using only intermediate vertices in $\{1,\dots,k\}$:
  $$D^{(k)}[i, j] = \min\!\Big(D^{(k-1)}[i, j],\; D^{(k-1)}[i, k] + D^{(k-1)}[k, j]\Big)$$
  Time: $\Theta(|V|^3)$, Space: $\Theta(|V|^2)$. Negative cycle exists $\iff \exists i:\ D^{(n)}[i, i] < 0$.

---

## 3. Minimum Spanning Trees (MST / ACM)

### Cut Property Theorem
Let $A \subseteq E$ be a subset of some MST of a connected undirected weighted graph $G = (V, E)$, let $(S, V \setminus S)$ be any cut respecting $A$ (no edge of $A$ crosses the cut), and let $e = (u, v)$ be a **light edge** (minimum weight) crossing $(S, V \setminus S)$. Then $A \cup \{e\}$ is also a subset of some MST.

**Proof (Exchange Argument):** Suppose $T$ is an MST containing $A$ but not $e$. Adding $e$ to $T$ creates a unique cycle $C$. Since $u \in S$ and $v \in V \setminus S$, $C$ must cross the cut at least one other edge $e' \in T$ ($e' \notin A$). Because $e$ is light, $w(e) \le w(e')$. Swapping $T' = (T \setminus \{e'\}) \cup \{e\}$ produces another spanning tree with $w(T') = w(T) + w(e) - w(e') \le w(T)$, so $T'$ is an MST containing $A \cup \{e\}$. $\blacksquare$

- **Kruskal's Algorithm:** Sort edges by weight ($O(|E|\log|E|)$) and greedily add lightest edge connecting two distinct components using [Union-Find](02_Data_Structures_Sorting_and_External_Memory.md) ($O(|E|\alpha(|V|))$). Total: $O(|E|\log|V|)$. Best for sparse graphs.
- **Prim's Algorithm:** Grow single tree $S$ from root $r$ by extracting lightest edge crossing $(S, V \setminus S)$ via Min-Heap. Time: $O((|V|+|E|)\log|V|)$ (Binary Heap) or $O(|E| + |V|\log|V|)$ (Fibonacci Heap).

---

## 4. Network Flows & Max-Flow Min-Cut Theorem (1CS RO)

Let $G = (V, E, c)$ be a directed flow network with source $s$, sink $t$, and capacities $c(u, v) \ge 0$.
A **feasible flow** $f: V \times V \to \mathbb{R}$ satisfies:
1. **Capacity constraint:** $0 \le f(u, v) \le c(u, v)$.
2. **Flow conservation (Kirchhoff):** $\forall u \in V \setminus \{s, t\},\ \sum_{v} f(v, u) = \sum_{v} f(u, v)$.
Flow value: $|f| = \sum_{v} f(s, v) - \sum_{v} f(v, s)$.

### Residual Network $G_f$ & Augmenting Paths
For each edge $(u, v)$ with capacity $c(u, v)$ and flow $f(u, v)$:
- **Forward residual capacity:** $c_f(u, v) = c(u, v) - f(u, v)$ (can push more flow).
- **Backward residual capacity:** $c_f(v, u) = f(u, v)$ (can cancel/reroute existing flow!).
An **augmenting path** $p$ is a simple $s \leadsto t$ path in $G_f$ with bottleneck capacity $c_f(p) = \min_{(u,v) \in p} c_f(u, v) > 0$.

### Max-Flow Min-Cut Theorem (Ford & Fulkerson, 1956)
An $s$-$t$ **cut** $(S, T)$ partitions $V$ with $s \in S, t \in T$ and capacity $c(S, T) = \sum_{u \in S, v \in T} c(u, v)$.
**Weak Duality Lemma:** For *any* flow $f$ and *any* cut $(S, T)$, $|f| = f(S, T) - f(T, S) \le c(S, T)$.

**Theorem:** The following three statements are equivalent:
1. $f$ is a **maximum flow** in $G$.
2. The residual network $G_f$ contains **no augmenting path** from $s$ to $t$.
3. $|f| = c(S, T)$ for some cut $(S, T)$ (**minimum cut**).

**Proof ($2 \implies 3 \implies 1$):**
If $G_f$ has no $s \leadsto t$ path, define $S = \{v \in V : \exists \text{ path } s \leadsto v \text{ in } G_f\}$ and $T = V \setminus S$. Clearly $s \in S$ and $t \in T$.
- For every $u \in S, v \in T$: $(u, v)$ cannot be in $G_f$, meaning $c_f(u, v) = 0 \implies f(u, v) = c(u, v)$ (forward edges saturated!).
- For every $v \in T, u \in S$: $(u, v)_{\text{back}}$ cannot be in $G_f$, meaning $f(v, u) = 0$ (backward edges empty!).
Therefore $|f| = \sum_{u \in S, v \in T} f(u, v) - \sum_{v \in T, u \in S} f(v, u) = c(S, T) - 0 = c(S, T)$. By weak duality, no flow can exceed $c(S, T)$, so $f$ is maximum and $(S, T)$ is a minimum cut! $\blacksquare$

### Algorithms & Complexities
- **Ford–Fulkerson (arbitrary path):** $O(|E| \cdot |f^*|)$ for integer capacities (may fail to terminate on irrational capacities!).
- **Edmonds–Karp (shortest augmenting path via BFS):** Each BFS takes $O(|E|)$; shortest-path distance $d_f(s, v)$ is monotonically non-decreasing and each edge can be critical (bottleneck) at most $|V|/2$ times $\implies$ at most $O(|V||E|)$ augmentations $\implies$ **$O(|V|\cdot|E|^2)$** strongly polynomial!
- **Dinic's Algorithm:** Level graph + blocking flows $\implies O(|V|^2 |E|)$ general, **$O(|E|\sqrt{|V|})$** on unit-capacity / **Maximum Bipartite Matching** networks!

---

## 5. Essential Graph Theorems (1CS RO Quick Checklist)
- **Eulerian Circuit** (visits every *edge* once): Connected + every vertex has **even degree** ($\forall v,\ \deg(v) \equiv 0 \pmod 2$; directed: $\deg^+(v) = \deg^-(v)$). Hierholzer's algorithm finds it in $O(|V| + |E|)$.
- **Eulerian Trail:** Connected + exactly $0$ or $2$ vertices of odd degree.
- **Hamiltonian Cycle** (visits every *vertex* once): **NP-Complete** ([3-SAT $\le_p$ HAMD](07_Complexity_Classes_Reductions_and_NP_Completeness.md)). Sufficient condition: **Dirac's Theorem** ($\forall v,\ \deg(v) \ge n/2$ for $n \ge 3$).
- **Planar Graphs:** Euler's formula $|V| - |E| + F = 2 \implies |E| \le 3|V| - 6$ ($|E| \le 2|V|-4$ if triangle-free); **4-Color Theorem** ($\chi(G) \le 4$); $K_5$ and $K_{3,3}$ are non-planar (Kuratowski).
- **Chromatic Number Bounds:** $\omega(G) \le \chi(G) \le \Delta(G) + 1$ (Brooks' theorem: $\chi(G) \le \Delta(G)$ unless complete or odd cycle); $k$-Colorability is NP-Complete for $k \ge 3$, in **P** ($O(V+E)$ BFS) for $k = 2$.
