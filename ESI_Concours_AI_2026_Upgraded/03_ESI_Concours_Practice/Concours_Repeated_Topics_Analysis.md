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
> An empirical frequency audit of **official ESI Algiers Doctorat announcements (2015–2027)**, **past written ESI Doctorat concours papers (2006–2017)**, and **2018–2026 ESI module exams** across your 9 target modules (`CRP`, `RO`, `THP`, `ALSDS`, `SFSD` for **Épreuve Commune — Coeff 1, 1h30–2h00**; `ML`, `MASD`, `ANAD`, `TOAI` for **Épreuve de Spécialité — Coeff 3, 2h00–3h00**).

**Navigation:** [_Master_Index_and_Graph](../_Master_Index_and_Graph.md) | [Complexity_and_Algorithms_Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md) | [Machine_Learning_Theory_Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md) | [Exam_Patterns_and_Worked_Problems_Algo_Complexity](Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) | [Exam_Patterns_and_Worked_Problems_Machine_Learning](Exam_Patterns_and_Worked_Problems_Machine_Learning.md)

---

## 1. How the ESI Doctorat Concours Evolved (2006–2027) & Current Exam Weighting

Understanding both the official exam history and the **1:3 coefficient weighting** prevents studying the wrong topics or misallocating revision hours:

| Period | Official Exam Format (`www.esi.dz`) | What Actually Appeared in Written Papers |
| :--- | :--- | :--- |
| **2006–2016** (SIQ Option) | **Exam 1:** `THL – Compilation` (2h) + **Exam 2:** `Systèmes & Réseaux` (2h) + Culture Générale | Finite Automata / Regex (`6/6`), Compiler translation/memory layout (`6/6`), Automaton-to-Language Matching (`4/6`), Chomsky Grammar-vs-Language & Erasing-Rule Trap (`3/6`, or `4/6` incl. `2012`), CFG Ambiguity & Precedence (`3/6`). |
| **2017–2023** (SI & SIQ Options) | **Exam 1 shifted to:** `Algorithmique et complexité` (2h, then 1h30 in 2022–2023) | Compiler mechanics dropped; Exam 1 unified **CRP** (complexity, reductions, A*, CSP), **RO** (Simplex, flows, graphs), **ALSDS/SFSD** (structures & file I/O), and **THP** (automata, grammars, calculability). |
| **2024–2027 Baseline** (Doctorat **IA** — `Arrêté 1548` & `Arrêté 064`) | **Exam 1 (1h30):** `Algorithmique et complexité`<br>**Exam 2 (2h00):** `Apprentissage automatique` | Post-2017 Doctorat PDFs are not published online, so the AI syllabus is anchored directly to ESI's 9 engineering/master modules tested in 2018–2026 CI/CF exams. |
| **Target Format (This Year)** | **Épreuve Commune (Coeff 1, 1h30–2h00):** Core CS Foundations (Cycle Ingénieur / Licence–M1)<br>**Épreuve de Spécialité (Coeff 3, 2h00–3h00):** Advanced Master / Option-Specific (M1–M2) | **Weighted Score:** $\frac{1 \cdot S_{\text{Commune}} + 3 \cdot S_{\text{Spécialité}}}{4}$ (**25% vs. 75%**). Track 1 locks your **25% baseline** cleanly; Track 2 is the **3× ranking multiplier**! |

> [!TIP]
> **Why This Weighting Changes Your Revision Strategy (3:1 ROI Rule)**
> 1. **Épreuve Commune — `Algorithmique et complexité` (Coeff 1 = 25%, `1h30–2h00`, Cycle Ingénieur / L–M1):** Fast foundational paper—expect **complexity recurrences / sorting/tree bounds**, **graph/flow or LP modeling**, **A\* admissibility / CSP or DP**, and **one NP-completeness proof** (plus possibly a `THP` grammar/automaton/decidability sub-question). Lock core speed on Notes `01–07` & `09` without wasting rare hours on Tier-3 breadth (`08`).
> 2. **Épreuve de Spécialité — `Apprentissage automatique` (Coeff 3 = 75%, `2h00–3h00`, Master M1–M2):** **Worth 3× per point!** Blends **pure ESI MASD math** (Hessian convexity, GD/NAG step bounds, Projected GD/Uzawa/KKT, Proximal ISTA), **ESI ANAD multivariate algebra** (ACP/PCA eigenvalues, AFD $V^{-1}E$, ANOVA $F$-test), **ESI ML core** (Bias–Variance, SVM KKT, Naive Bayes, Trees/Boosting, Apriori/FP-Growth, Q-Learning, ROC-AUC/PR-AUC), and **ESI TOAI** (metaheuristics). With `2h00–3h00` and `Coeff 3`, every intermediate derivation earns critical partial credit!

---

## 2. Historical Doctorat Concours Archive Analysis (2006, 2008, 2012, 2014, 2015, 2016)

Across the 6 recovered pre-2017 ESI Doctorat (`THL – Compilation`) + Culture Générale subjects (`2006, 2008, 2012–2013, 2014–2015, 2015–2016, 2016–2017`):

| Repeated Lesson (`1CS THP` Alignment) | Frequency | Exact Past Concours Appearances | Linked Study Note |
| :--- | :---: | :--- | :--- |
| **Finite Automata, Determinization, Minimization & Regex Equivalence** | **6 / 6** | 2006 (regex identities & automaton $\to$ regex), 2008 (DFA minimization $4\to 2$ & capability), 2012 (DFA design + regex $\to$ GFA), 2014 (regex/palindrome equivalence), 2015 (DFA size, NFA simulation & $E_1=(E_2)^R$), 2016 (LEX/minimization MCQs) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Automaton-to-Language Matching (DFA vs. PDA vs. LBA vs. TM)** | **4 / 6** | 2008 (`#digits < #letters` non-regular), 2012 (`a^p b^n c^m` automaton + grammar), 2014 (recognizing automaton $\to$ language + C/Pascal syntax = PDA), 2016 (grammar $S \to SSS \mid a \mid ab$ language class) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Chomsky Hierarchy, Erasing-Rule Trap & Grammar vs. Language Type** | **3 / 6** *(4 / 6 w/ 2012)* | 2014 (Monotone $=$ Context-Sensitive; Type-0 erasing rule $aA_4b \to \varepsilon$), 2015 (unreachable Type-0 rule $aF \to \varepsilon$; $a^{2^i}$ Type-0 grammar), 2016 ($S \to SSS \mid a \mid ab$ is Type 2 grammar generating Type 3 language) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **CFG Ambiguity, Precedence & Inherently Ambiguous Languages** | **3 / 6** | 2008 (`if-else` ambiguity & operator precedence), 2014 (`if-else`, `+, *, ↑` associativity & ambiguity undecidability), 2015 ($\{a^i b^j c^k \mid i\ne j \text{ or } i\ne k\}$ inherently ambiguous + `+, *` precedence) | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **Culture Générale Papers (CS Trivia QCM vs. Essays)** | **2 / 3 essays** *(3 / 3 total)* | **2006** was a **30-QCM CS trivia exam** (OS, C, DB, Networks); **2012** (research/teaching motivation) and **2014** (Big Data impact on society) were **1-page essays** | — |

---

## 3. Épreuve Commune (Coeff 1 | 25% | 1h30–2h00): Track 1 Repeated Subjects (`CRP`, `RO`, `THP`, `ALSDS`, `SFSD`)

### Master Priority Table (Épreuve Commune — Cycle Ingénieur / Licence–M1 Foundations)

| Rank | Module | Repeated Topic / Lesson | Observed Exam Frequency | Recurring ESI Question Archetypes | Study Note |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **1** | **CRP** | **Informed Search & A\* Proofs** | **5 / 5 finals** (2021–2026) | Prove consistency $\implies$ admissibility; prove $p$-relaxed A* bound $C \le p\,C_{\text{opt}}$ (`2024–2025`); prove relaxed-problem admissibility (`2022–2023`); dominance theorem + Best-First vs A* trace (`2023–2024`, `2025–2026`). | [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md) |
| **2** | **RO** | **Linear Programming, Simplex & Duality** | **6 / 6 years** (2018–2026) | Model production/scheduling/cutting-stock PL; solve graphically; run Two-Phase Simplex (infinite optima); deduce new optimal tableau after **adding or deleting** a constraint (`2023–2026`). | [05_Linear_Programming_Duality_and_Branch_and_Bound](../01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md) |
| **3** | **RO** | **Max-Flow Min-Cut (Ford–Fulkerson)** | **5 / 5 CFs** (2021–2026) | Complete/augment flow on residual graph; identify min-cut; analyze broken links (`C-B`/`B-D` failure in `2024–2025`), `+1`/`+k` capacity reinforcement & vertex-disjoint paths (`2025–2026`). | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) |
| **4** | **CRP** | **Complexity Recurrences & Tight Bounds** | **5 / 5 years** (2021–2026) | Solve non-standard loops (`i*i < n; i <- 3*i` giving $O(\log\sqrt{n})$ in `2025–2026 CI`), backtracking recurrences $T(i)=10T(i+1)$, BFS/TSP exponential gap (`2024–2025`). | [01_Asymptotic_Analysis_Recurrences_and_Amortized](../01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md) |
| **5** | **CRP** | **NP Verification & Polynomial Reductions** | **4 / 5 finals** (2021–2026) | `2-SAT` polynomial check (`2021–2022`), $\text{VERTEX COVER} \le_p \text{SUBSET SUM}$ (`2023–2024`), $\text{VERTEX COVER} \le_p \text{DOMINATING SET}$ (`2024–2025`), poly-time verifiers (`Taquin` in `2025–2026`, `N-Queens`). | [07_Complexity_Classes_Reductions_and_NP_Completeness](../01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md) |
| **6** | **THP** | **Chomsky Grammars, Automata & Computability** | **Every year** (2016–2021 + Concours) | Classify grammar vs. language + Type-0 erasing-rule trap ($aF \to \varepsilon$); build CSG/CFG; regex $\leftrightarrow$ minimal DFA (complete before complement); PR functions (`R1, R2`), Ackermann, Decidable vs RE. | [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **7** | **SFSD** | **External Files (`TOF`/`LOF`) & $B$/$B^+$-Trees** | **Every year** (2018–2026) | Compute $B^+$-tree order $m$, leaf blocks at fill $\alpha$, height $h$, split I/O cost (`2025–2026`); merge/range-partition `TOF`/`LOF` using `LireDir`/`EcrireDir` cost bounds; external hashing (`2019–2020`). | [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) |
| **8** | **RO** | **Shortest/Longest Path DAGs, MST & Coloring** | **3+ CIs** (2021–2026) | Model task scheduling as PERT/CPM longest path in DAG (`Bellman`, `2022–2023`); Kruskal/Prim + critical bridges + degree constraints (`2025–2026 CI`); greedy graph coloring (`2025–2026 CI`). | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](../01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) |
| **9** | **CRP** | **CSP Propagation (AC-3 / Lookahead), Games & Prolog/Hoare** | **3+ exams** (2021–2023) | Trace 4-Queens Full Lookahead / AC-3 (`2021–2022`); IDS + Alpha-Beta motivation (`2023–2024`); Hoare partial correctness `{E} P {S}` & Prolog list/successor predicates (`2021–2023`). | [06_State_Space_Search_AStar_Games_and_CSP](../01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md), [09_Formal_Verification_Hoare_Logic_and_Computability](../01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) |
| **10** | **ALSDS** | **Modular Decomposition, Arrays & Sorting Traces** | **Every year** (2018–2026) | Trace loop variables cleanly; design modular Interface/Analysis/Algorithm over 1D/2D arrays & records; binary search & sorting complexity/stability (`2018–2026`). | [02_Data_Structures_Sorting_and_External_Memory](../01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) |

---

## 4. Épreuve de Spécialité (Coeff 3 | 75% | 2h00–3h00): Track 2 Repeated Subjects (`ML`, `MASD`, `ANAD`, `TOAI`)

### Master Priority Table (Épreuve de Spécialité — Master M1–M2 AI/Data Science)

| Rank | Module | Repeated Topic / Lesson | Observed Exam Frequency | Recurring ESI Question Archetypes | Study Note |
| :---: | :---: | :--- | :---: | :--- | :--- |
| **1** | **MASD** | **Hessian $\nabla^2 f$, Principal Minors, $m$-Convexity & $M$-Smoothness** | **5 / 5 years** (CI + CF, 2021–2026) | Prove quadratic/convex $f$ is $m$-strongly convex and $M$-smooth via eigenvalues/principal minors of $\nabla^2 f$; prove coercivity $\implies$ existence & uniqueness of global minimum. | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **2** | **MASD** | **Gradient Descent (Fixed/Optimal Step) & Nesterov NAG** | **5 / 5 years** (CI + CF, 2021–2026) | Derive fixed-step convergence bound $\tau \in (0, 2/M)$ and optimal $\tau^* = 2/(\lambda_1 + \lambda_d)$ + rate $\frac{M-m}{M+m}$; compute NAG $\beta_k$ update (`2025–2026`). | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **3** | **MASD** | **Constrained Convex Opt: Projected GD, Uzawa, KKT & Penalty** | **5 / 5 finals** (2021–2026) | Compute orthogonal projection $\Pi_K$; derive Projected GD step $\tau \in (0, 2m/M^2)$; write Uzawa primal-dual loop ($\tau \in (0, 2m/c^2)$); prove exterior penalty $f_\epsilon \to f^*$. | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) |
| **4** | **ML** | **SVMs: Margin Geometry, Soft Margin & Kernels** | **5 / 5 years** (2021–2026) | Compare separable vs non-separable hyperplanes ($C$, slack $\xi_i$); compute canonical $w, b$ and support vector KKT conditions (`2025–2026 CI`); pick RBF/Poly kernel maps. | [05_Support_Vector_Machines_KKT_Dual_and_Kernels](../02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md) |
| **5** | **ML** | **Evaluation Metrics, Overfitting, Regularization & CV** | **5 / 5 years** (2021–2026) | Diagnose bias vs variance; distinguish Precision, Recall, $F_1$, ROC-AUC, PR-AUC, RMSE; L1 vs L2 regularization effect; $k$-fold cross-validation (`2021–2026`). | [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](../02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md), [12_Evaluation_Metrics_Loss_Functions_and_Validation](../02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md) |
| **6** | **ANAD** | **Normed PCA (`ACP`): Eigenvalues, Inertia, Circle & $\cos^2$** | **4 / 4 years** (2021–2026) | Identify normed ACP (`inertia = p`); apply Kaiser ($\lambda > 1$) + $>80\%$ inertia + Scree; read correlation circle & $\cos^2$; prove duality of $V=\frac{1}{n}X^T X$ and $W=\frac{1}{n}X X^T$. | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) |
| **7** | **ML** | **Reinforcement Learning: MDP, Bellman, Q-Learning vs. SARSA** | **4 / 4 finals** (`2022–2026` blocks; `5/5` w/ `2021–2022`) | Formulate state/action/reward MDP (`2024–2025` inventory, `2025–2026` gridworld); contrast Monte Carlo vs TD, on-policy SARSA vs off-policy Q-Learning, exploration vs exploitation ($\epsilon$-greedy); compute $Q(s,a)$ trace. | [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) |
| **8** | **ML** | **Association Rules (`Apriori` / `FP-Growth`) & Feature Selection** | **5 / 5 finals** (2021–2026) | Build FP-Tree ordered by support (`2023–2024`); critique Apriori candidate explosion; compute Support, Confidence, Lift; compare Filter vs Wrapper vs Embedded selection (`2025–2026`). | [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md), [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) |
| **9** | **ML** | **Decision Trees, Random Forest (OOB), AdaBoost & Naive Bayes** | **4 / 5 years** (2021–2026) | Compute Entropy, Information Gain & Gini split; explain Random Forest OOB error & feature subsampling (`2025–2026 CI`); compute Naive Bayes posterior (`2022–2023 CI`); AdaBoost vs RF comparison. | [06_Bayesian_Learning_Naive_Bayes_and_kNN](../02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md), [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](../02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md) |
| **10** | **ANAD** | **AFD / LDA (`V^{-1}E`), ANOVA $F$-Test, Multiple OLS & AFC/Clustering** | **3+ exams** (2021–2026) | Complete 1-Way ANOVA table ($SS_{\text{inter}}, SS_{\text{intra}}, F$); relate $D^{-1}E$ vs $V^{-1}E$ vs $E V^{-1}$ eigenvectors (`2021–2024`); OLS $t$/$F$-tests (`2021–2022`); AFC $\chi^2$ (`2025–2026`); K-Means vs K-Medoids PAM (`2023–2024`). | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md), [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md), [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md) |
| **11** | **MASD** | **Non-Smooth Subgradient & Proximal ISTA ($L_1$ / Elastic Net)** | **3 recent exams** (2024–2026) | Compute $\partial \lvert x \rvert$ (`2024–2025` CI/CF) and Forward–Backward soft-thresholding proximal step $\operatorname{prox}_{\tau \beta_1 \Vert \cdot \Vert_1}(v)$ (`2025–2026` CF). | [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md), [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md) |
| **12** | **TOAI** | **Combinatorial Metaheuristics (`Tabu`, `SA`, `GA`, `NSGA-II`)** | **2021–2026 Syllabus + 2013–2014 Opt Archive** | *(2021–2026 `TOAI` CFs absent from archive; grounded in official `2021–2026` decks & 2013–2014 exams.)* Intensification vs diversification, Tabu tenure/aspiration, SA Metropolis $e^{-\Delta E/T}$, GA operators & Pareto NSGA-II. | [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) |

---

## 5. Weight-Optimized 10-Day Concours Study Sequence (3:1 ROI Split)

```mermaid
flowchart LR
    D1["Days 1-2 Commune Tier 1 (Coeff 1)<br/>CRP Recurrences, A*, CSP, NP Reductions, RO Simplex & Max-Flow"] --> D2["Day 3 Commune Tier 2 (Coeff 1)<br/>DP/Greedy, SFSD B+Trees/Files, THP Grammars & Hoare"]
    D2 --> D3["Days 4-5 Specialite Opt (Coeff 3)<br/>MASD Hessians, GD/NAG, Projected GD/Uzawa, KKT & Proximal ISTA"]
    D3 --> D4["Days 6-7 Specialite Algebra & SVM (Coeff 3)<br/>ANAD ACP/AFD/ANOVA, OLS/Ridge/Lasso, Logistic, SVM KKT & Metrics/SLT"]
    D4 --> D5["Days 8-9 Specialite ML & TOAI (Coeff 3)<br/>Trees/RF/AdaBoost, NB/kNN, EM/FP-Growth, DL, RL Q-Learning & Metaheuristics"]
    D5 --> D6["Day 10 Weighted Timed Mocks<br/>1h30-2h00 Commune (25%) + 2h00-3h00 Specialite (75%)"]
```

1. **Allocate Effort By Coefficient (`~30% Commune / ~70% Spécialité`):** Because **Épreuve de Spécialité (Coeff 3)** carries **3×** the weight of **Épreuve Commune (Coeff 1)**, dedicate **Days 1–3** to locking reliable foundational speed on Track 1 (`01–07`, `09`, skipping Tier-3 `08` unless spare time remains) and invest **Days 4–9** in full symbolic & numerical mastery of Track 2 (`01–12`).
2. **Lock In Guaranteed Points First (80/20 Rule):** Inside **Coeff 3**, prioritize **MASD Hessians/GD/Uzawa/Proximal**, **ANAD Normed ACP/AFD**, **SVM KKT**, **Bias–Variance & Metrics/AUC**, and **Q-Learning** first. Inside **Coeff 1**, prioritize **A\* proofs**, **Simplex + Max-Flow**, **NP reductions**, and **Complexity loops/recurrences** first.
3. **Finish Under Exam Clock:** Complete [Exam_Patterns_and_Worked_Problems_Algo_Complexity](Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) in **90–120 minutes** and [Exam_Patterns_and_Worked_Problems_Machine_Learning](Exam_Patterns_and_Worked_Problems_Machine_Learning.md) in **120–180 minutes** closed-book, then compute your weighted mock grade $\frac{1 \cdot S_1 + 3 \cdot S_2}{4}$.

> [!TIP]
> **Last 48-Hour Concours Sprint Order (Zero Fluff — Weighted 1:3)**
> - **Épreuve Commune (`Coeff 1 — 25%`, `1h30–2h00` — Speed & Clean Execution):** (1) Prove A* consistency $\implies$ admissibility + trace re-opening; (2) Solve one `VERTEX COVER <=p` reduction + poly-time verifier; (3) Practice Simplex sensitivity (add/delete constraint + Two-Phase) + Max-Flow residual min-cut; (4) Review $B^+$-tree capacity math + Type-0 erasing-rule trap + Hoare loop invariants.
> - **Épreuve de Spécialité (`Coeff 3 — 75%`, `2h00–3h00` — 3× Multiplier & Full Partial Credit):** (1) Memorize the 3 MASD step bounds (`2/M`, `2m/M^2`, `2m/c^2`) and Sylvester principal minors; (2) Drill SVM Dual KKT (`0 <= alpha_i <= C`) + Soft-Thresholding/MAP + Logistic Hessian; (3) Drill Normed ACP (`inertia = p`, Kaiser, $\cos^2$, `V` vs `W`) + AFD `V^{-1}E` + Bias–Variance proof; (4) Trace one Q-Learning tabular update + FP-Growth tree + AdaBoost $\alpha_t$ + ROC-AUC vs PR-AUC.
