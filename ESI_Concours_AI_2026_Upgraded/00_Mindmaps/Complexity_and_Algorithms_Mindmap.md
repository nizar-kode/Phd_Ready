---
title: Complexity and Algorithms — Visual Mindmap Architecture
aliases:
  - Complexity Mindmap
  - Algorithms Mindmap
tags:
  - mindmap
  - mermaid
  - algo-complexity
  - np-completeness
  - graph-algorithms
  - esi-concours
module: CRP / RO / THP / ALSDS / SFSD
importance: critical
status: complete
---

# Complexity and Algorithms: Visual Mindmap Architecture

> [!TIP]
> **Navigation — Épreuve Commune (Coefficient 1 | 25% | 1h30–2h00 | Core CS Foundations)**
> Return to [Master Index](../_Master_Index_and_Graph.md), inspect [Repeated Concours & Exam Topics Analysis](../03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md), or jump directly to [Worked Algo & Complexity Problems](../03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Algo_Complexity.md). *(Prioritize `01–07` & `09` before Tier-3 Approximation `08`.)*

---

## 1. Master Taxonomy Mindmap (Épreuve Commune — Coeff 1, 1h30–2h00)

```mermaid
mindmap
  root((Algorithmique et Complexite))
    Asymptotics & Data Structures
      Landau O Omega Theta o w
      Master Theorem 3 Cases + Tree Proof
      Akra-Bazzi & Substitution
      Amortized Potential Method Phi
      Comparison Sort Lower Bound n log n
      B-Trees B+ Trees Disk I/O
      Universal & Dynamic Hashing
      Union-Find Rank + Compression alpha n
    Complexity Hierarchy & Computability
      Decision vs Search vs Opt vs Count
      P Deterministic Polytime
      NP Nondeterministic / Verifier QA FA
      co-NP Complement Verifiable
      NP-Complete = NP and NP-Hard
      NP-Hard Optimization & Undecidable
      Weak vs Strong NP-Complete
      Chomsky, Halting Problem & Rice Thm
    NP-Complete Reduction Chain
      Cook-Levin Circuit-SAT to SAT
      SAT to 3-SAT Clause Split
      3-SAT to Clique Clusters
      Clique to Independent Set Complement
      Independent Set to Vertex Cover V-S
      3-SAT to 3-Coloring Palette + OR Gadget
      3-SAT to Directed HamCycle Diamond
      HAMD to Metric/Decision TSP
      3-SAT to Subset Sum to Partition
    Algorithm Design & Search
      Dynamic Programming
        0/1 Knapsack O nW Pseudo-Poly
        LCS & Edit Distance O mn
        Matrix Chain O n3
        Held-Karp TSP O n2 2n
      Greedy Exchange Arguments
        Activity Selection
        Fractional Knapsack
        Huffman Optimal Prefix Tree
      State-Space Search & CSP
        IDS Linear Space O bd
        A* Admissible & Consistent
        Minimax & Alpha-Beta O bd/2
        CSP Forward Checking & AC-3
      Formal Proofs Hoare
        Partial vs Total Correctness
        Loop Invariant & Variant
        Prolog Unification & SLD
    Graphs, LP & Approximation
      Dijkstra Greedy Non-Negative
      Bellman-Ford Negative Cycles
      Floyd-Warshall All-Pairs O V3
      Kruskal & Prim Cut Property
      Ford-Fulkerson & Edmonds-Karp
      Max-Flow Min-Cut Theorem
      Simplex, LP Duality & Branch-Bound
      Approximation Ratios
        2-Approx Vertex Cover
        2-Approx & Christofides 1.5 Metric TSP
        Greedy Set Cover Hn
        Knapsack FPTAS O n3/eps
```

---

## 2. Complexity Classes & Reduction Chains (`graph TD`)

```mermaid
graph TD
    subgraph Complexity_Hierarchy["Complexity Hierarchy (Assuming P ≠ NP)"]
        P["P: Deterministic Polytime<br/>(Sorting, MST, Dijkstra, Max-Flow, LP, 2-SAT, 2-COL)"]
        NPC["NP-Complete: Hardest in NP<br/>(3-SAT, Clique, VC, 3-COL, HAMD, Subset Sum)"]
        CONP["co-NP: TAUTOLOGY, UNSAT"]
        NP["NP: Poly-Time Verifiable"]
        NPH["NP-Hard: At least as hard as NP<br/>(TSP Optimization, ILP, Halting Problem)"]

        P --> NP
        P --> CONP
        NPC --> NP
        NPC --> NPH
    end

    subgraph Reduction_Chain["Canonical Polynomial Reductions (Poly-Time)"]
        CSAT["Circuit-SAT<br/>(Cook-Levin)"]
        SAT["SAT<br/>(Tseitin Transform)"]
        SAT3["3-SAT<br/>(Clause Splitting)"]
        CLQ["CLIQUE<br/>(k-Cluster Consistent Literals)"]
        IS["INDEPENDENT SET<br/>(Complement Graph G_bar)"]
        VC["VERTEX COVER<br/>(Complement Set V minus S)"]
        COL3["3-COLORING<br/>(T/F/B Palette + 6-Node OR Gadget)"]
        DHAM["DIRECTED HAM-CYCLE<br/>(2k Double-Path Variable Gadgets)"]
        UHAM["UNDIRECTED HAM-CYCLE<br/>(3-Vertex Split Gadget)"]
        TSP["DECISION TSP / PVCD<br/>(Complete Graph Weights 1 and 2)"]
        SS["SUBSET SUM<br/>(Base-10 Digit Packing + Slack)"]
        PART["PARTITION & 0/1 KNAPSACK<br/>(Padding Elements)"]

        CSAT -->|Tseitin| SAT
        SAT -->|Split k ≥ 4| SAT3
        SAT3 -->|Clusters| CLQ
        CLQ -->|G_bar| IS
        IS -->|V minus S| VC
        SAT3 -->|OR Gadget| COL3
        SAT3 -->|Double Path| DHAM
        DHAM -->|3-Split| UHAM
        UHAM -->|weights 1 or 2| TSP
        SAT3 -->|Base-10| SS
        SS -->|Padding| PART
    end
```

---

## 3. Graph Optimization, DP & Approximation Paradigms

```mermaid
graph TD
    subgraph Graph_Optimization["Graph Optimization Paradigms"]
        SP["Shortest Paths"]
        SP --> BFS["Unweighted: BFS O(V+E)"]
        SP --> DAG["DAG: Topo-Sort O(V+E)"]
        SP --> DIJ["w ≥ 0: Dijkstra O((V+E) log V)"]
        SP --> BF["Negative Weights: Bellman-Ford O(VE)"]
        SP --> FW["All-Pairs: Floyd-Warshall O(V^3)"]

        FLOW["Network Flows"]
        FLOW --> FF["Ford-Fulkerson Augmenting Paths"]
        FLOW --> EK["Edmonds-Karp BFS O(V E^2)"]
        FLOW --> MFMC["Max-Flow Min-Cut Theorem (LP Strong Duality)"]
        FLOW --> BM["Bipartite Matching (Unit Capacity)"]

        TREE["Spanning Trees"]
        TREE --> CUT["Cut Property Light Edge Proof"]
        CUT --> KRU["Kruskal O(E log V) + Union-Find"]
        CUT --> PRI["Prim O((V+E) log V) + Heap"]
    end

    subgraph DP_Patterns["Dynamic Programming State Patterns"]
        DP1["Linear/Prefix: Weighted Interval Scheduling<br/>OPT(i) = max(OPT(i-1), vi + OPT(p(i)))"]
        DP2["Capacity/Resource: 0/1 Knapsack<br/>K(i,c) = max(K(i-1,c), vi + K(i-1,c-wi))"]
        DP3["2-Sequence Alignment: LCS / Edit Dist<br/>L(i,j) from (i-1,j-1), (i-1,j), (i,j-1)"]
        DP4["Interval DP: Matrix Chain Multiplication<br/>M(i,j) = min_k (M(i,k) + M(k+1,j) + p_{i-1} p_k p_j)"]
        DP5["Bitmask Subset DP: Held-Karp TSP<br/>dp(S,v) = min_u (dp(S - v, u) + d(u,v)) O(n^2 2^n)"]
    end

    subgraph Approx_Guarantees["Approximation Paradigms"]
        AP1["Vertex Cover: Maximal Matching → 2-Approx"]
        AP2["Metric TSP: MST Double → 2-Approx; Christofides → 1.5-Approx"]
        AP3["Set Cover: Greedy Max-Uncovered → H_n Approx"]
        AP4["0/1 Knapsack: Value-Scaling DP → FPTAS O(n^3 / eps)"]
        AP5["General TSP: Gap Reduction from UHAM → Inapproximable"]
    end
```

### Direct Chapter Links
- [01_Asymptotic_Analysis_Recurrences_and_Amortized](../01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md)
- [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md)
- [03_Dynamic_Programming_and_Greedy_Proofs](../01_Algorithmique_et_Complexite/03_Dynamic_Programming_and_Greedy_Proofs.md)
- [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [05_Linear_Programming_Duality_and_Branch_and_Bound](../01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md)
- [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md)
- [07_Complexity_Classes_Reductions_and_NP_Completeness](../01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md)
- [08_Approximation_Algorithms_and_Hardness_Gaps](../01_Algorithmique_et_Complexite/08_Approximation_Algorithms_and_Hardness_Gaps.md)
- [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md)
