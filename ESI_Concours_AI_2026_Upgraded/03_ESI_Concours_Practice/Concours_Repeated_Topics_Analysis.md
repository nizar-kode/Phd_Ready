---
tags:
  - PhD
  - ESI
  - Concours-IA
  - Exam-Analysis
  - High-Yield
aliases:
  - Concours Repeated Topics Analysis
  - Sujets Recurents Concours ESI
module: CRP / RO / THP / ALSDS / SFSD / ML / MASD / ANAD / TOAI
importance: critical
status: complete
---

# Repeated Subjects & Lessons Across Past ESI Concours and Exams (2006–2026)

> [!IMPORTANT]
> **Executive Summary**
> An empirical frequency audit of **official ESI Algiers Doctorat announcements (2015–2027)**, **past written ESI Doctorat concours papers (2006–2017)**, and **2018–2026 ESI module exams** across your 9 target modules (`CRP`, `RO`, `THP`, `ALSDS`, `SFSD` for Exam 1; `ML`, `MASD`, `ANAD`, `TOAI` for Exam 2).

**Navigation:** [_Master_Index_and_Graph](../_Master_Index_and_Graph.md) | [Complexity_and_Algorithms_Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md) | [Machine_Learning_Theory_Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md) | [Exam_Patterns_and_Worked_Problems_Algo_Complexity](Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) | [Exam_Patterns_and_Worked_Problems_Machine_Learning](Exam_Patterns_and_Worked_Problems_Machine_Learning.md)

---

## 1. How the ESI Doctorat Concours Evolved (2006–2027)

Understanding the official exam history prevents studying the wrong syllabus:

| Period | Official Exam Format (`www.esi.dz`) | What Actually Appeared in Written Papers |
| :--- | :--- | :--- |
| **2006–2016** (SIQ Option) | **Exam 1:** `THL – Compilation` (2h) + **Exam 2:** `Systèmes & Réseaux` (2h) + Culture Générale | Chomsky Hierarchy (`5/6`), DFA/NFA & Minimization (`5/6`), CFG Ambiguity (`4/6`), Automaton-to-Language Matching (`4/6`), plus Compiler translation/memory layout (`5/6`). |
| **2017–2023** (SI & SIQ Options) | **Exam 1 shifted to:** `Algorithmique et complexité` (2h, then 1h30 in 2022–2023) | Compiler mechanics dropped; Exam 1 unified **CRP** (complexity, reductions, A*, CSP), **RO** (Simplex, flows, graphs), **ALSDS/SFSD** (structures & file I/O), and **THP** (automata, grammars, calculability). |
| **2024–2025 & 2026–2027** (Doctorat **IA** — `Arrêté 1548` & `Arrêté 064`) | **Exam 1 (1h30):** `Algorithmique et complexité`<br>**Exam 2 (2h00):** `Apprentissage automatique` | Post-2017 Doctorat PDFs are not published online, so the exact 2026 syllabus is anchored directly to ESI's 9 undergraduate/engineering modules tested in 2018–2026 CI/CF exams. |

> [!TIP]
> **Why This Matters for Revision**
> 1. **Track 1 (`Algorithmique et complexité`, 1h30)** is short and fast: expect **complexity recurrences / sorting/tree bounds**, **graph/flow or LP modeling**, **A\* admissibility / CSP or DP**, and **one NP-completeness proof** (plus possibly a `THP` grammar/automaton/decidability sub-question).
> 2. **Track 2 (`Apprentissage automatique`, 2h00)** blends **pure ESI MASD math** (Hessian convexity, GD step bounds, Projected GD/Uzawa/KKT), **ESI ANAD multivariate algebra** (ACP/PCA eigenvalues, AFD $V^{-1}E$, ANOVA $F$-test), **ESI ML core** (SVM KKT, Naive Bayes, Trees/Boosting, Apriori/FP-Growth, Q-Learning, ROC-AUC), and **ESI TOAI** (metaheuristics).

---

## 2. Historical Doctorat Concours Archive Analysis (2006, 2008, 2012, 2014, 2015, 2016)

Across the 6 recovered pre-2017 ESI Doctorat (`THL – Compilation`) + Culture Générale subjects (`2006, 2008, 2012–2013, 2014–2015, 2015–2016, 2016–2017`):

| Repeated Lesson (`1CS THP` Alignment) | Frequency | Exact Past Concours Appearances | Linked Study Note |
| :--- | :---: | :--- | :--- |
| **Chomsky Hierarchy & Grammar Type vs. Language Type** | **5 / 6** | 2006, 2012, 2014, 2015, 2016 (distinguishing Context-Sensitive / Monotone rules vs CFG vs Regular) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Finite Automata Construction, Determinization & DFA Minimization** | **5 / 6** | 2006, 2008, 2012, 2015, 2016 (including regex $\leftrightarrow$ NFA/DFA and language reversal $E^R$) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **CFG Ambiguity, Precedence & Inherently Ambiguous Languages** | **4 / 6** | 2006, 2008, 2014, 2015 (dangling `if-else`, operator associativity, $\{a^i b^j c^k \mid i\ne j \text{ or } i\ne k\}$) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Selecting Minimal Automaton Class (DFA vs. PDA vs. LBA vs. TM)** | **4 / 6** | 2008, 2012, 2014, 2016 (matching counter/palindromes to PDA, $\{a^n b^n c^n\}$ to LBA/TM) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Culture Générale Essays (AI/CS Context)** | **3 / 3** | 2012 (research/teaching motivation), 2014 (Big Data impact on society/computing) | — |

---

## 3. Track 1 Repeated Subjects (`2018–2026` ESI Exams: CRP, RO, THP, ALSDS, SFSD)

### Master Priority Table (Track 1)

| Rank | Module | Repeated Topic / Lesson | Observed Exam Frequency | Recurring ESI Question Archetypes | Study Note |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **1** | **CRP** | **Informed Search & A\* Proofs** | **5 / 5 finals** (2021–2026) | Prove consistency $\implies$ admissibility; prove $p$-relaxed A* bound $C \le p\,C_{\text{opt}}$ (`2024–2025`); prove relaxed-problem admissibility (`2022–2023`); dominance theorem + Best-First vs A* trace (`2023–2024`, `2025–2026`). | [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md) |
| **2** | **RO** | **Linear Programming, Simplex & Duality** | **6 / 6 years** (2018–2026) | Model production/scheduling/cutting-stock PL; solve graphically; run Two-Phase Simplex; test basic feasible solutions; deduce new optimal tableau after adding a constraint (`2023–2026`). | [05_Linear_Programming_Duality_and_Branch_and_Bound](../01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md) |
| **3** | **RO** | **Max-Flow Min-Cut (Ford–Fulkerson)** | **4 / 4 CFs** (2021–2026) | Complete/augment flow on residual graph; identify min-cut; analyze broken links or minimum-cost edge reinforcement (`+k` capacity) + vertex-disjoint paths (`2025–2026`). | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) |
| **4** | **CRP** | **Complexity Recurrences & Tight Bounds** | **5 / 5 years** (2021–2026) | Solve non-standard loops (`i*i < n; i <- 3*i` giving $O(\log\sqrt{n})$ in `2025–2026 CI`), backtracking recurrences $T(i)=10T(i+1)$, BFS/TSP exponential gap (`2024–2025`). | [01_Asymptotic_Analysis_Recurrences_and_Amortized](../01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md) |
| **5** | **CRP** | **NP Verification & Polynomial Reductions** | **3+ exams** (2024–2026) | Build poly-time verifier certificate (Taquin in `2025–2026`, N-Queens in `Test2`); prove $\text{VERTEX COVER} \le_p \text{DOMINATING SET}$ (`2024–2025`). | [07_Complexity_Classes_Reductions_and_NP_Completeness](../01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md) |
| **6** | **THP** | **Chomsky Grammars, Automata & Computability** | **Every year** (2016–2021 + Concours) | Build CSG/CFG for $\{a^n b^m w\}$; regex $\leftrightarrow$ minimal DFA; complement grammar; primitive recursive functions (`R1, R2`), Ackermann, Decidable vs RE (`2020–2021`). | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **7** | **SFSD** | **External Files (`TOF`/`LOF`) & $B$/$B^+$-Trees** | **Every year** (2018–2026) | Compute $B^+$-tree order $m$, leaf blocks at fill $\alpha$, height $h$, split I/O cost (`2025–2026`); merge/range-partition `TOF`/`LOF` using `LireDir`/`EcrireDir` cost bounds; external hashing (`2019–2020`). | [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) |
| **8** | **RO** | **Shortest/Longest Path DAGs, MST & Coloring** | **3+ CIs** (2021–2026) | Model task scheduling as PERT/CPM longest path in DAG (`Bellman`, `2022–2023`); Kruskal/Prim + critical bridges + degree constraints (`2025–2026 CI`); greedy graph coloring (`2025–2026 CI`). | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) |
| **9** | **CRP** | **CSP Propagation (AC-3 / Lookahead), Games & Prolog/Hoare** | **3+ exams** (2021–2023) | Trace 4-Queens Full Lookahead / AC-3 (`2021–2022`); IDS + Alpha-Beta motivation (`2023–2024`); Hoare partial correctness `{E} P {S}` & Prolog list/successor predicates (`2021–2023`). | [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md), [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **10** | **ALSDS** | **Modular Decomposition, Arrays & Sorting Traces** | **Every year** (2018–2026) | Trace loop variables cleanly; design modular Interface/Analysis/Algorithm over 1D/2D arrays & records; binary search & sorting complexity/stability (`2018–2026`). | [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) |

---

## 4. Track 2 Repeated Subjects (`2021–2026` ESI Exams: ML, MASD, ANAD, TOAI)

### Master Priority Table (Track 2)

| Rank | Module | Repeated Topic / Lesson | Observed Exam Frequency | Recurring ESI Question Archetypes | Study Note |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **1** | **MASD** | **Hessian $\nabla^2 f$, Principal Minors, $m$-Convexity & $M$-Smoothness** | **5 / 5 years** (CI + CF, 2021–2026) | Prove quadratic/convex $f$ is $m$-strongly convex and $M$-smooth via eigenvalues/principal minors of $\nabla^2 f$; prove coercivity $\implies$ existence & uniqueness of global minimum. | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **2** | **MASD** | **Gradient Descent (Fixed/Optimal Step) & Nesterov NAG** | **5 / 5 years** (CI + CF, 2021–2026) | Derive fixed-step convergence bound $\tau \in (0, 2/M)$ and optimal $\tau^* = 2/(\lambda_1 + \lambda_d)$ + rate $\frac{M-m}{M+m}$; compute NAG $\beta_k$ update (`2025–2026`). | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **3** | **MASD** | **Constrained Convex Opt: Projected GD, Uzawa, KKT & Penalty** | **5 / 5 finals** (2021–2026) | Compute orthogonal projection $\Pi_K$; derive Projected GD step $\tau \in (0, 2m/M^2)$; write Uzawa primal-dual loop ($\tau \in (0, 2m/c^2)$); prove exterior penalty $f_\epsilon \to f^*$. | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **4** | **ML** | **SVMs: Margin Geometry, Soft Margin & Kernels** | **5 / 5 years** (2021–2026) | Compare separable vs non-separable hyperplanes ($C$, slack $\xi_i$); compute canonical $w, b$ and support vector KKT conditions (`2025–2026 CI`); pick RBF/Poly kernel maps. | [05_Support_Vector_Machines_KKT_Dual_and_Kernels](../02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md) |
| **5** | **ML** | **Evaluation Metrics, Overfitting, Regularization & CV** | **5 / 5 years** (2021–2026) | Diagnose bias vs variance; distinguish Precision, Recall, $F_1$, ROC-AUC, PR-AUC, RMSE; L1 vs L2 regularization effect; $k$-fold cross-validation (`2021–2026`). | [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](../02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md), [12_Evaluation_Metrics_Loss_Functions_and_Validation](../02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md) |
| **6** | **ANAD** | **Normed PCA (`ACP`): Eigenvalues, Inertia, Circle & $\cos^2$** | **4 / 4 years** (2021–2026) | Identify normed ACP (`inertia = p`); apply Kaiser ($\lambda > 1$) + $>80\%$ inertia + Scree; read correlation circle & $\cos^2$; prove duality of $V=\frac{1}{n}X^T X$ and $W=\frac{1}{n}X X^T$. | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) |
| **7** | **ML** | **Reinforcement Learning: MDP, Bellman, Q-Learning vs. SARSA** | **3 consecutive finals** (2023–2026) | Formulate state/action/reward MDP; contrast Monte Carlo vs TD, on-policy SARSA vs off-policy Q-Learning, exploration vs exploitation ($\epsilon$-greedy); compute grid-world $Q(s,a)$ trace. | [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) |
| **8** | **ML** | **Association Rules (`Apriori` / `FP-Growth`) & Feature Selection** | **4 / 5 years** (2021–2025) | Build FP-Tree ordered by support (`2023–2024`); critique Apriori candidate explosion; compute Support, Confidence, Lift; compare Filter vs Wrapper vs Embedded selection. | [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md), [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) |
| **9** | **ML** | **Decision Trees, Random Forest (OOB), AdaBoost & Naive Bayes** | **4 / 5 years** (2021–2025) | Compute Entropy, Information Gain & Gini split; explain Random Forest OOB error & feature subsampling; compute Naive Bayes posterior (`2022–2023 CI`); AdaBoost weight updates. | [06_Bayesian_Learning_Naive_Bayes_and_kNN](../02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md), [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](../02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md) |
| **10** | **ANAD** | **AFD / LDA (`V^{-1}E`), ANOVA $F$-Test, Multiple OLS & AFC/Clustering** | **3+ exams** (2021–2026) | Complete 1-Way ANOVA table ($SS_{\text{inter}}, SS_{\text{intra}}, F$); relate $D^{-1}E$ vs $V^{-1}E$ vs $E V^{-1}$ eigenvectors (`2021–2024`); OLS $t$/$F$-tests (`2021–2022`); AFC $\chi^2$ (`2025–2026`); K-Means vs K-Medoids PAM (`2023–2024`). | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md), [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md), [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md) |
| **11** | **MASD** | **Non-Smooth Subgradient & Proximal ISTA ($L_1$)** | **2 recent exams** (2024–2025) | Compute $\partial \lvert x \rvert$ and soft-thresholding proximal operator $\operatorname{prox}_{\lambda \|\cdot\|_1}(v)$ for Lasso / $L_1$ convex objectives. | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md), [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md) |
| **12** | **TOAI** | **Combinatorial Metaheuristics (`Tabu`, `SA`, `GA`, `NSGA-II`)** | **Course + Past Exams** | Compare intensification vs diversification; Tabu list length & aspiration criteria; Simulated Annealing Metropolis acceptance $e^{-\Delta E/T}$; GA selection, crossover, mutation. | [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) |

---

## 5. Fastest 10-Day Concours Study Sequence

```mermaid
flowchart LR
    D1["Days 1-3 Algo Core<br/>CRP Recurrences, NP Reductions, A* and CSP"] --> D2["Days 4-5 OR and Files<br/>RO Simplex/Duality, Max-Flow, SFSD B+Trees"]
    D2 --> D3["Days 6-7 Math Opt and Stats<br/>MASD Hessian/GD/Uzawa, ANAD ACP/AFD/ANOVA"]
    D3 --> D4["Days 8-9 ML and TOAI<br/>SVM KKT, Trees/Boosting, Q-Learning, Metrics, SA/Tabu/GA"]
    D4 --> D5["Day 10 Timed Mocks<br/>1h30 Algo + 2h00 ML Practice Papers"]
```

1. **First Lock In Guaranteed Points (80/20 Rule):** Master **MASD Hessians/GD/Uzawa**, **ANAD Normed PCA**, **RO Simplex + Max-Flow**, **CRP A* proofs & reductions**, and **ML SVM + Metrics + Q-Learning** — together these account for the majority of points in ESI's 2021–2026 finals.
2. **Next Lock In Secondary Recurring Items:** Practice **THP Chomsky/DFA/decidability**, **SFSD $B^+$-tree I/O math**, **ML FP-Growth/Apriori + Naive Bayes + Trees**, and **TOAI Tabu/SA/GA**.
3. **Finish Under Exam Clock:** Complete [Exam_Patterns_and_Worked_Problems_Algo_Complexity](Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) in 90 minutes and [Exam_Patterns_and_Worked_Problems_Machine_Learning](Exam_Patterns_and_Worked_Problems_Machine_Learning.md) in 120 minutes without notes.
