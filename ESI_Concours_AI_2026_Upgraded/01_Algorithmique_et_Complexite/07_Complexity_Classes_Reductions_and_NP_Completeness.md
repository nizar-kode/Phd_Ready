---
title: Complexity Classes, Polynomial Reductions, and NP-Completeness Proofs
aliases:
  - NP-Completeness
  - Polynomial Reductions
  - P vs NP
  - 3-SAT Reductions
  - Gadget Constructions
tags:
  - algo-complexity
  - np-completeness
  - reductions
  - complexity-theory
  - esi-concours
module: CRP / THP
importance: critical
status: complete
---

# Complexity Classes, Polynomial Reductions, and NP-Completeness Proofs

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 1 (ESI 2CS CRP / Concours, 1h30–2h00)**
> NP-completeness proofs are the centerpiece of theoretical computer science exams at ESI (`2024–2025` $\text{VERTEX COVER} \le_p \text{DOMINATING SET}$, `2025–2026` Taquin $\in \mathbf{NP}$). To prove a decision problem $\Pi$ is **NP-Complete**, you MUST write BOTH steps rigorously: (1) **$\Pi \in \mathbf{NP}$** via a polynomial-length certificate + polynomial-time verifier, and (2) **$\Pi' \le_p^m \Pi$** from a known NP-Complete problem $\Pi'$ with explicit polynomial construction $f(x)$, runtime proof, and **bi-directional equivalence** ($x \in \Pi' \iff f(x) \in \Pi$)!

## Prerequisites & Connections
- [Graph Decision Problems (HAMD, 3-COL, Clique)](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [LP (in P) vs ILP (NP-Complete)](05_Linear_Programming_Duality_and_Branch_and_Bound.md)
- [Approximation & Inapproximability Gaps](08_Approximation_Algorithms_and_Hardness_Gaps.md)
- [Turing Machines, Computability & Undecidability](09_Formal_Verification_Hoare_Logic_and_Computability.md)
- [Complexity & Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **$\mathbf{P}$ vs. $\mathbf{NP}$:** Finding a jigsaw solution might take exponential brute force, whereas **checking** a completed puzzle someone hands you takes polynomial time ($\mathbf{NP}$).
> - **Reduction Direction Trap ($\Pi_{\text{known}} \le_p \Pi_{\text{new}}$):** Think of $A \le_p B$ as *"Problem $A$ is at most as hard as $B$"*. To prove your *new* problem $B$ is hard, translate a **known hard problem $A$ into $B$**—never the reverse! If $B$ were easy, your translator would automatically solve $A$ fast too.
> - **Gadget Intuition:** Build small local components in $B$ (triangles, 2-node choice gadgets) that behave like truth assignments and clause checks from 3-SAT, or split edges into triangles to force Dominant sets to touch Vertex Covers!

---

## 1. Decision Problems, Turing Machines, and Complexity Classes

Any decision problem is formalized as a language $L \subseteq \{0, 1\}^*$ (positive binary-encoded instances):
- **$\mathbf{P}$ (Polynomial Time):** Languages decidable by a Deterministic Turing Machine (DTM) in time $O(n^k)$ for some constant $k$, where $n = |x|$ is input bit-length.
- **$\mathbf{NP}$ (Nondeterministic Polynomial Time):** Equivalent definitions (both used in Prof. Hidouci's ESI CRP course!):
  1. *Machine model:* Decidable by a Nondeterministic Turing Machine (NDTM) in polynomial time (2 phases: nondeterministic `guess` + deterministic `verify`).
  2. *Verifier / Proof-system $\{Q_A, F_A\}$ model:* There exists a polynomial $p(\cdot)$ and a deterministic polynomial-time **verifier** $V(x, q)$ such that:
     $$x \in L \iff \exists q \in \{0, 1\}^{\le p(|x|)} \text{ such that } V(x, q) = \text{ACCEPT}$$
- **$\mathbf{co\text{-}NP}$:** Languages whose complement $\overline{L} = \{0,1\}^* \setminus L \in \mathbf{NP}$ (e.g., $\text{TAUTOLOGY} \in \mathbf{co\text{-}NP}$; short certificate for "NO" instances).
  Clearly $\mathbf{P} \subseteq \mathbf{NP} \cap \mathbf{co\text{-}NP}$. It is conjectured that $\mathbf{P} \ne \mathbf{NP}$ and $\mathbf{NP} \ne \mathbf{co\text{-}NP}$.
- **$\mathbf{NP\text{-Hard}}$:** Problem $H$ such that $\forall L \in \mathbf{NP},\ L \le_p H$ (not necessarily in $\mathbf{NP}$ — e.g., optimization TSP, or even undecidable Halting Problem!).
- **$\mathbf{NP\text{-Complete}}$:** $L \in \mathbf{NP}$ **AND** $L \in \mathbf{NP\text{-Hard}}$.

---

## 2. Turing Reduction vs. Karp (Many-One) Reduction

1. **Karp / Many-One Reduction ($A \le_p^m B$, *"Réduction par association"*):**
   There exists a polynomial-time computable function $f: \Sigma^* \to \Sigma^*$ such that:
   $$\forall x \in \Sigma^*:\quad x \in A \iff f(x) \in B$$
   - *Key property:* Preserves $\mathbf{P}$, $\mathbf{NP}$, and $\mathbf{co\text{-}NP}$ ($A \le_p^m B \land B \in \mathbf{NP} \implies A \in \mathbf{NP}$, and symmetrically for $\mathbf{co\text{-}NP}$).
2. **Cook / Turing Reduction ($A \le_p^T B$, *"Réduction de Turing"*):**
   $A$ can be decided in polynomial time using an **oracle** for $B$ (e.g., solving optimization `HAM` via polynomially many queries to decision `HAMD`, or `SAT` $\le_p^T$ `TAUTOLOGY`).
   - Note: $A \le_p^m B \implies A \le_p^T B$. Both preserve $\mathbf{P}$, whereas Turing reductions do **not** preserve $\mathbf{NP}$ vs. $\mathbf{co\text{-}NP}$ (unless $\mathbf{NP} = \mathbf{co\text{-}NP}$).

---

## 3. Master Reduction Chain & Complete Gadget Proofs

```text
Circuit-SAT <=_p SAT <=_p 3-SAT
                            ├──>_p CLIQUE <=_p INDEPENDENT SET <=_p VERTEX COVER
                            ├──>_p 3-COLORING (3-COL)
                            ├──>_p DIRECTED HAM-CYCLE <=_p UNDIRECTED HAM-CYCLE <=_p TSP (Decision)
                            └──>_p SUBSET SUM <=_p PARTITION <=_p 0/1 KNAPSACK
```

### Cook–Levin Theorem & Circuit-SAT $\to$ SAT $\to$ 3-SAT
- **Cook–Levin Theorem:** $\text{SAT}$ (and $\text{Circuit-SAT}$) is $\mathbf{NP}$-Complete. Idea: Encode the $T(n) \times T(n)$ computation tableau of an arbitrary NDTM $M$ on input $x$ as Boolean variables $X_{i,j,\sigma}$ ("cell $j$ at step $i$ holds symbol $\sigma$"), enforcing valid initial config, transition $2\times 3$ local window consistency, single symbol per cell, and accepting state.
- **Tseitin Transformation ($\text{Circuit-SAT} \le_p \text{SAT}$):** Introduce one variable $g_k$ per gate output and convert each gate locally to CNF (e.g., $c = a \land b \iff (\neg a \lor \neg b \lor c) \land (a \lor \neg c) \land (b \lor \neg c)$), plus unit clause $(g_{\text{out}})$.
- **$\text{SAT} \le_p \text{3-SAT}$ (Clause Splitting):**
  - 1-literal $(a) \to (a \lor y_1 \lor y_2)(a \lor \neg y_1 \lor y_2)(a \lor y_1 \lor \neg y_2)(a \lor \neg y_1 \lor \neg y_2)$ (or pad with dummy variables).
  - $k$-literal ($k \ge 4$) clause $(l_1 \lor l_2 \lor \dots \lor l_k)$ becomes:
    $$(l_1 \lor l_2 \lor z_1) \land (\neg z_1 \lor l_3 \lor z_2) \land \dots \land (\neg z_{k-3} \lor l_{k-1} \lor l_k)$$
  *Correctness:* If all $l_j = \text{False}$, $z_1$ must be True, forcing $z_2 = \text{True}, \dots, z_{k-3} = \text{True}$, making last clause False! If any $l_r = \text{True}$, set $z_1=\dots=z_{r-2}=\text{True}$ and $z_{r-1}=\dots=z_{k-3}=\text{False}$ to satisfy all new clauses.

---

### Reduction 1: $\text{3-SAT} \le_p \text{CLIQUE}$ (and $\text{STABLE}$, $\text{VERTEX COVER}$)
**Problem $\text{CLIQUE}$:** Given $(G=(V, E), k)$, does $G$ have a complete subgraph of size $k$?
1. **$\text{CLIQUE} \in \mathbf{NP}$:** Certificate $S \subseteq V$ of size $k$. Verifier checks $|S|=k$ and $\forall u \ne v \in S,\ (u, v) \in E$ in $O(k^2) = O(|V|^2)$ time.
2. **Construction from 3-SAT formula $F = C_1 \land C_2 \land \dots \land C_k$ (with $k$ clauses, $C_r = l_{r,1} \lor l_{r,2} \lor l_{r,3}$):**
   - Create $k$ triples (clusters) of vertices: $v_{r, 1}, v_{r, 2}, v_{r, 3}$ for each clause $C_r$ ($|V| = 3k$).
   - Add undirected edge $(v_{r, a}, v_{s, b})$ **iff** $r \ne s$ (different clauses) **AND** $l_{r, a} \ne \neg l_{s, b}$ (the two literals are logically consistent, i.e., not complements of each other!).
   - Construction takes $O(k^2)$ polynomial time.
3. **Bi-directional Proof:**
   - ($\Rightarrow$) Suppose $F$ is satisfiable under truth assignment $\tau$. In each clause $C_r$, at least one literal $l_{r, a_r}$ evaluates to $\text{True}$ under $\tau$. Since all chosen literals are $\text{True}$, no two can be negations of each other; hence every pair $(v_{r, a_r}, v_{s, a_s})$ ($r \ne s$) has an edge in $G$, forming a $k$-clique.
   - ($\Leftarrow$) Suppose $G$ has a $k$-clique $S$. Since there are no edges within the same cluster, $S$ must contain **exactly one** vertex $v_{r, a_r}$ from each clause $C_r$. Because edges exist between all pairs in $S$, no two selected literals are complements ($x_i$ and $\neg x_i$). Setting all selected literals in $S$ to $\text{True}$ (and unassigned variables arbitrarily) yields a well-defined truth assignment satisfying every clause $C_r$. $\blacksquare$

#### Chaining to $\text{INDEPENDENT SET}$ ($\text{STABLE}$) and $\text{VERTEX COVER}$
- **Complement Graph Identity:** $S \subseteq V$ is a $k$-clique in $G=(V, E)$ $\iff$ $S$ is an **independent set** of size $k$ in the complement graph $\overline{G} = (V, \overline{E})$. Thus $\text{CLIQUE} \equiv_p \text{INDEPENDENT SET}$ in $O(|V|^2)$.
- **Complement Set Identity:** $S \subseteq V$ is an independent set in $G = (V, E)$ $\iff$ $V \setminus S$ is a **vertex cover** in $G$ (every edge has at least one endpoint outside $S$, i.e., in $V \setminus S$). Therefore:
  $$(G, k) \in \text{INDEPENDENT SET} \iff (G, |V| - k) \in \text{VERTEX COVER} \quad \blacksquare$$

---

### Reduction 2: $\text{3-SAT} \le_p \text{3-COLORING}$ (ESI CRP Chapter 2!)
Given 3-SAT formula $F$ with variables $x_1, \dots, x_n$ and clauses $C_1, \dots, C_m$:
1. **$\text{3-COL} \in \mathbf{NP}$:** Certificate $c: V \to \{1, 2, 3\}$; verifier checks $c(u) \ne c(v)$ for all $(u, v) \in E$ in $O(|E|)$ time.
2. **Palette Triangle Gadget:** Create 3 mutually connected vertices **T** (True), **F** (False), and **B** (Base/Neutral). In any valid 3-coloring, they receive 3 distinct colors; call their colors $T, F, B$.
3. **Variable Gadgets:** For each variable $x_i$, create two adjacent vertices $v_i$ and $\overline{v}_i$ (so they have opposite colors), and connect **both** to **B**. Thus one gets color $T$ and the other gets color $F$!
4. **Clause OR-Gadget (6 vertices per clause):** First define a 2-input **OR-gadget** $\text{OR}(p, q) \to w$ using three internal nodes $(u_1, u_2, w)$ with edges $(p, u_1), (q, u_2), (u_1, u_2), (u_1, w), (u_2, w)$:
   - If $p = q = F$: $(u_1, u_2)$ must take distinct colors in $\{T, B\}$, forcing their common neighbor $w = F$.
   - If at least one of $p, q$ is $T$: assign $(u_1, u_2) = (F, B)$ when $p=T, q=F$; $(B, F)$ when $p=F, q=T$; or $(F, B)$ when $p=q=T$ — in all three cases $w$ can validly take color $T$!
   For clause $C_j = (a \lor b \lor c)$, chain two OR-gadgets $\text{OR}(a, b) \to w_j$ and $\text{OR}(w_j, c) \to \text{out}_j$, and connect $\text{out}_j$ to both **B** and **F** (forcing $\text{out}_j = T$). Thus $G$ has $3 + 2n + 6m$ vertices and is 3-colorable **iff** $F$ is satisfiable! $\blacksquare$

---

### Reduction 3: $\text{3-SAT} \le_p \text{Directed HAM-CYCLE}$ (and $\text{HAMD} \le_p \text{PVCD}$)
**Construction (ESI CRP Chapter 2, Double-Path Diamond Gadget):**
Given $n$ variables $x_1,\dots,x_n$ and $k$ clauses $C_1,\dots,C_k$:
1. For each variable $x_i$, build a doubly-linked path $P_i$ of $3k + 3$ vertices (or $2k$ vertices in simplified notation, where placing a buffer vertex between consecutive clause-literal pairs prevents illegal cross-row shortcuts via clause nodes):
   $$v_{i,1} \leftrightarrow v_{i,2} \leftrightarrow \dots \leftrightarrow v_{i,m}$$
   (Traversing left-to-right encodes $x_i = \text{True}$; right-to-left encodes $x_i = \text{False}$.)
2. Add `src` and `dst` nodes, connect `src` $\to \{v_{1,1}, v_{1,m}\}$, connect $\{v_{n,1}, v_{n,m}\} \to$ `dst` $\to$ `src`, and between consecutive rows $P_i$ and $P_{i+1}$ connect both ends $\{v_{i,1}, v_{i,m}\} \to \{v_{i+1,1}, v_{i+1,m}\}$.
   *(Without clauses, this skeleton has exactly $2^n$ Hamiltonian cycles — one per truth assignment!)*
3. Add $k$ clause vertices $C_1, \dots, C_k$. At the $j$-th clause slot $(a, b)$ of row $P_i$ (using $3j-1, 3j$ with buffers so adjacent slots never overlap):
   - If $x_i$ appears **positively** in $C_j$: detour $v_{i, a} \to C_j \to v_{i, b}$.
   - If $\neg x_i$ appears in $C_j$: detour $v_{i, b} \to C_j \to v_{i, a}$.
   Because of the buffer vertices, any tour attempting to jump from row $P_i$ through $C_j$ into another row $P_r$ would leave $v_{i, b}$ (or $v_{i, a}$) stranded with no valid way to cover its buffer neighbor without revisiting a vertex. Hence a Hamiltonian cycle exists **iff** $F$ is satisfiable.
4. **$\text{HAMD} \le_p \text{PVCD}$ (Decision TSP):**
   Given unweighted $G = (V, E)$ with $|V| = n$, build complete weighted graph $G'$ on $V$ with edge weights $w(u, v) = 1$ if $(u, v) \in E$ and $w(u, v) = 2$ if $(u, v) \notin E$, and budget $B = n$.
   Then $G$ has a Hamiltonian cycle $\iff$ $G'$ has a tour of weight $\le n$ (since every tour has $n$ edges of weight $\ge 1$, weight $\le n$ forces all $n$ edges to have weight $1$, hence belong to $E$). $\blacksquare$

---

### Reduction 4: $\text{3-SAT} \le_p \text{SUBSET SUM} \le_p \text{PARTITION}$
1. **$\text{3-SAT} \le_p \text{SUBSET SUM}$ (Base-10 Digit Packing Gadget):**
   With $n$ variables and $k$ clauses, construct $(2n + 2k)$ positive integers each having $(n + k)$ digits in base 10 (no carries possible because column sums never exceed $5 < 10$!):
   - For each variable $x_i$: create $t_i, f_i$ with digit $1$ in column $i$, and digit $1$ in clause column $n+j$ iff $x_i \in C_j$ (for $t_i$) or $\neg x_i \in C_j$ (for $f_i$).
   - Target $T$: digits $1,\dots,n$ are `1` (forces picking exactly one of $t_i$ or $f_i$); clause digits $n+1,\dots,n+k$ are `3`!
   - For each clause $C_j$: add two **slack numbers** $s_{j,1}, s_{j,2}$ with digit `1` only in column $n+j$ (allows topping up 1 or 2 satisfied literals to `3`, while 0 satisfied literals can at most reach $0+1+1 = 2 < 3$!).
   - Clearly polynomial in bit-length $(n+k)\log_2 10$.
2. **$\text{SUBSET SUM} \le_p \text{PARTITION}$:**
   Given positive-integer instance $(S, T)$ with total sum $\Sigma = \sum_{x \in S} x$:
   - If $T > \Sigma$ (or $T < 0$), output trivial NO-instance $\{1, 2\}$.
   - Otherwise ($0 \le T \le \Sigma$), add two positive padding elements $a = 2\Sigma - T > 0$ and $b = \Sigma + T > 0$, forming $S' = S \cup \{a, b\}$ of total sum $4\Sigma$ (half-sum $2\Sigma$).
   - Since $a + b = 3\Sigma > 2\Sigma$, $a$ and $b$ must lie in **opposite** halves of any equal partition; the elements of $S$ paired with $a$ must sum to $2\Sigma - (2\Sigma - T) = T$! $\blacksquare$

---

### Reduction 5: $\text{VERTEX COVER} \le_p \text{DOMINATING SET}$ (ESI CRP 2024–2025 Final Exam!)
**Problem $\text{DOMINATING SET}$ (`ED`):** Given undirected graph $G' = (V', E')$ and integer $k$, does there exist $D \subseteq V'$ with $|D| \le k$ such that every vertex $v \in V'$ satisfies $v \in D$ or $\exists u \in D$ with $(u, v) \in E'$?
1. **$\text{ED} \in \mathbf{NP}$:** Certificate $D \subseteq V'$ of size $\le k$; verifier checks $|D| \le k$ and verifies every vertex in $V' \setminus D$ is adjacent to at least one vertex in $D$ in $O(|V'| + |E'|)$ time.
2. **Construction from $\text{VERTEX COVER}$ (`CA`) instance $(G = (V, E), k)$:**
   - First discard isolated vertices from $G$ (they cover $0$ edges and never belong to a minimal vertex cover; if $E = \emptyset$, return trivial YES-instance).
   - For each edge $e = (u, v) \in E$, introduce a new triangle vertex $w_e$ connected to both endpoints $u$ and $v$:
     $$V' = V \cup \{w_e : e \in E\}, \qquad E' = E \cup \{(u, w_e), (v, w_e) : e = (u, v) \in E\}, \qquad k' = k$$
     *(Keeping original edges $E$ inside $E'$ is crucial!)* Construction runs in $O(|V| + |E|)$ time.
3. **Bi-directional Proof:**
   - ($\Rightarrow$) Let $C \subseteq V$ ($|C| \le k$) be a vertex cover of $G$. Every $w_e$ has neighbor $u \in C$ or $v \in C$, so all $w_e$ are dominated. Every $x \in V \setminus C$ is non-isolated in $G$, hence has an incident edge $(x, y) \in E$; since $C$ covers $(x, y)$ and $x \notin C$, we have $y \in C$, so $x$ is dominated by $y$. Thus $C$ is a dominating set of $G'$ of size $\le k$.
   - ($\Leftarrow$) Let $D' \subseteq V'$ ($|D'| \le k$) be a dominating set of $G'$. Whenever $w_e \in D'$ for $e=(u,v)$, note that $N_{G'}[w_e] = \{w_e, u, v\} \subseteq N_{G'}[u]$ (because $(u, v) \in E'$!). Replacing each $w_e \in D'$ by $u$ produces a dominating set $D \subseteq V$ with $|D| \le |D'| \le k$. Because $D \subseteq V$ dominates every $w_e$ and $w_e$'s only neighbors in $V$ are $u$ and $v$, we must have $u \in D$ or $v \in D$ for every $e \in E$ — so $D$ is a vertex cover of $G$ of size $\le k$! $\blacksquare$

---

## 4. Weak vs. Strong NP-Completeness

- **Weakly NP-Complete:** Solvable in **pseudo-polynomial time** (polynomial in unary encoding / numerical magnitude of inputs, exponential in binary bit length $\log W$): e.g., **0/1 Knapsack**, **Subset Sum**, **Partition**. Admits an [FPTAS](08_Approximation_Algorithms_and_Hardness_Gaps.md)!
- **Strongly NP-Complete:** Remains NP-Complete even when all numerical parameters are bounded by a polynomial in $n$ (unary encoding): e.g., **3-Partition**, **TSP**, **Vertex Cover**, **Clique**, **Graph Coloring**. Unless $\mathbf{P}=\mathbf{NP}$, strongly NP-hard optimization problems with integer objectives **cannot admit an FPTAS**.
