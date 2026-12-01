---
title: ESI Concours Doctorat IA 2026–2027 — Master Index & Knowledge Graph
aliases:
  - Master Index
  - ESI Concours AI 2026
tags:
  - master-index
  - esi-concours
  - phd-ai
  - map-of-content
module: Concours Doctorat LMD IA (ESI Algiers)
importance: critical
status: complete
---

# ESI Concours Doctorat IA (2026–2027): Master Index & Knowledge Graph

| Exam | Mapped Vault Track & Modules | Scope | Typical Weight | Duration |
| :--- | :--- | :--- | :---: | :---: |
| **Épreuve Commune** *(General / Common Exam)* | **Track 1 — Algorithmique et complexité** (`ALSDS`, `SFSD`, `RO`, `THP`, `CRP`) | Core Computer Science Foundations (Cycle Ingénieur / Licence–M1 level) | **Coefficient 1** *(25%)* | **1h30 to 2h00** |
| **Épreuve de Spécialité** *(Specialty Exam)* | **Track 2 — Apprentissage automatique** (`ML`, `MASD`, `ANAD`, `TOAI`) | Advanced Master / Option-specific topics (M1–M2 level) | **Coefficient 3** *(75%)* | **2h00 to 3h00** |

> [!NOTE]
> **Weighted Scoring Strategy (ESI Algiers — 9 Target Modules Only)**
> - **Weighted Average:** $\text{Score} = \frac{1 \cdot S_{\text{Commune}} + 3 \cdot S_{\text{Spécialité}}}{4} = 0.25\,S_{\text{Commune}} + 0.75\,S_{\text{Spécialité}}$ — every **+1 point** on **Épreuve de Spécialité** equals **+3 points** on **Épreuve Commune**!
> - **Prep Split Rule:** Keep **~25–30%** of your revision focused on fast, error-free execution of core foundations (**Épreuve Commune**, Coeff 1) and invest **~70–75%** on deep derivations and partial-credit mastery (**Épreuve de Spécialité**, Coeff 3).

---

## Master Architecture Graph

```mermaid
graph TD
    CONCOURS["ESI Concours Doctorat IA<br/>Weighted Score = 25% Commune + 75% Specialite"]
    CONCOURS --> E1["Epreuve Commune (Coeff 1 - 25%)<br/>Algorithmique et Complexite (1h30 to 2h00)<br/>Core CS Foundations (Cycle Ing. / L-M1)"]
    CONCOURS --> E2["Epreuve de Specialite (Coeff 3 - 75%)<br/>Apprentissage Automatique (2h00 to 3h00)<br/>Advanced Master / Option-Specific (M1-M2)"]

    E1 --> M1["1CP-2CP Foundations<br/>ALSDS / SFSD"]
    E1 --> M2["1CS Core<br/>RO / THP"]
    E1 --> M3["2CS-SID Core<br/>CRP"]

    M1 --> A1["Asymptotic, Master Thm & Amortized"]
    M1 --> A2["Sorting Lower Bounds, B-Trees, Hashing & Files"]
    M2 --> A4["Shortest Paths, MST & Max-Flow Min-Cut"]
    M2 --> A5["LP Duality & Branch-and-Bound"]
    M2 --> A9["Hoare Logic, Computability & Prolog"]
    M3 --> A3["Dynamic Programming & Greedy Proofs"]
    M3 --> A6["A*, Minimax Alpha-Beta & CSP AC-3"]
    M3 --> A7["P/NP, Gadget Reductions & NP-Completeness"]
    M3 --> A8["Approximation Ratios & FPTAS"]

    E2 --> L1["Mathematical & Theoretical Pillars<br/>2CS-SID MASD & ML Theory"]
    E2 --> L2["Supervised & Unsupervised ML<br/>2CS-SID ML & ANAD"]
    E2 --> L3["Deep Learning, RL, Metaheuristics & Evaluation<br/>ML & TOAI"]

    L1 --> B1["Convexity, Hessians, KKT, Uzawa & Proximal"]
    L1 --> B2["Bias-Variance, Hoeffding, PAC & VC-Dim"]
    L2 --> B3["OLS, Ridge L2, Lasso L1 & Elastic Net"]
    L2 --> B4["Logistic Regression, IRLS & Softmax"]
    L2 --> B5["SVM Primal/Dual, KKT & Mercer Kernels"]
    L2 --> B6["Bayes Optimal, Naive Bayes & k-NN Cover-Hart"]
    L2 --> B7["Trees ID3/C4.5/CART, Bagging, RF, AdaBoost & GBDT"]
    L2 --> B8["K-Means Voronoi, DBSCAN, Spectral & GMM-EM"]
    L2 --> B9["PCA/SVD, Fisher LDA, AFC/ACM & Feature Selection"]
    L3 --> B10["MLP Backprop, CNN, LSTM & Transformers"]
    L3 --> B11["MDP, Bellman, Q-Learning, SA, Tabu, GA & NSGA-II"]
    L3 --> B12["ROC/AUC Proof, PR-AUC, Losses & Nested CV"]

    B1 -.->|Duality & KKT bridge| A5
    B11 -.->|Metaheuristics & Combinatorial Opt| A8
```

> [!NOTE]
> **How to Use This Study Vault (9 Target ESI Modules Only)**
> All content stays strictly scoped to the existing 9 ESI modules (`CRP`, `RO`, `THP`, `ALSDS`, `SFSD` and `ML`, `MASD`, `ANAD`, `TOAI`). Start with [Repeated Subjects & Lessons Analysis (2006–2026)](03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md) for empirical topic frequency and weight-optimized pacing, read each topic's **Big Picture & Intuitive Mental Model** first, then lock in the formal proofs and worked exam drills. Priority tiers reflect empirical frequency in [Concours_Repeated_Topics_Analysis](03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md): **Tier 1** = top recurring core (`4/4` to `6/6`), **Tier 2** = regular secondary core, **Tier 3** = breadth.

---

## Visual Mindmap Hubs
- [Repeated Concours & Exam Topics Analysis (2006–2026)](03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md) — **Start here for topic frequency, 1:3 weighting & study plan!**
- [Visual Mindmap 1: Complexity & Algorithms (Épreuve Commune)](00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)
- [Visual Mindmap 2: Machine Learning Theory (Épreuve de Spécialité)](00_Mindmaps/Machine_Learning_Theory_Mindmap.md)
- [Build Log, Ingestion Inventory & Upgrade Audit](Build_Log.md)

---

## Épreuve Commune — Track 1: Algorithmique et Complexité (Coeff 1 | 25% | 1h30–2h00)
*Scope: Core Computer Science Foundations (Cycle Ingénieur / Licence–M1 level).*

| # | Priority | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :---: | :--- | :--- | :--- |
| 01 | **Tier 1** | [01_Asymptotic_Analysis_Recurrences_and_Amortized](01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md) | ALSDS / CRP | Landau symbols, Master Thm (3 cases + tree proof), Akra–Bazzi, Potential Method ($\Phi$), tricky loop bounds |
| 02 | **Tier 2** | [02_Data_Structures_Sorting_and_External_Memory](01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) | ALSDS / SFSD / CRP | $\Omega(n\log n)$ decision tree, QuickSort expected $O(n\log n)$, `build_heap` $\Theta(n)$, B-Tree/$B^+$-Tree I/O, Universal & Dynamic Hashing, Union-Find $O(\alpha(n))$, SFSD `TOF`/`TŌF`/`LOF`/`LOVC` & Indexes |
| 03 | **Tier 2** | [03_Dynamic_Programming_and_Greedy_Proofs](01_Algorithmique_et_Complexite/03_Dynamic_Programming_and_Greedy_Proofs.md) | CRP / RO | State + Bellman recurrence (0/1 Knapsack, LCS, Matrix Chain, Held-Karp TSP), Greedy Exchange Arguments (Activity, Huffman) |
| 04 | **Tier 1** | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) | 1CS RO / CRP | BFS/DFS/SCC, Dijkstra proof, Bellman-Ford, Floyd-Warshall, MST Cut Property, Max-Flow Min-Cut Theorem, Edmonds–Karp |
| 05 | **Tier 1** | [05_Linear_Programming_Duality_and_Branch_and_Bound](01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md) | 1CS RO / TOAI / CRP | Simplex Tableau, Weak/Strong LP Duality, Complementary Slackness, PLNE Branch & Bound |
| 06 | **Tier 1** | [06_State_Space_Search_AStar_Games_and_CSP](01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md) | 2CS CRP / TOAI | IDS vs BFS/DFS, A* Admissibility/Consistency/Optimality/$p$-bound, Minimax $\alpha$-$\beta$, CSP AC-3 Full Lookahead |
| 07 | **Tier 1** | [07_Complexity_Classes_Reductions_and_NP_Completeness](01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md) | 2CS CRP / THP | DTM/NDTM, $\{Q_A, F_A\}$, $\le_p^m$ vs $\le_p^T$, 3-SAT $\to$ Clique/IS/VC/3-COL/HAMD/Subset Sum, VC $\to$ Dominating Set |
| 08 | **Tier 3** | [08_Approximation_Algorithms_and_Hardness_Gaps](01_Algorithmique_et_Complexite/08_Approximation_Algorithms_and_Hardness_Gaps.md) | CRP / TOAI | 2-Approx VC & Metric TSP, Christofides 1.5, Set Cover $H_n$, Load Balancing 2-Approx, Knapsack FPTAS, Gap Inapproximability *(cover after `01–07` & `09`)* |
| 09 | **Tier 2** | [09_Formal_Verification_Hoare_Logic_and_Computability](01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) | 2CS CRP / 1CS THP | Hoare triples (`AFF/SEQ/CND/ITE/IMP`), Loop invariants, Kleene fixed point, Chomsky/DFA/Halting/Rice/PR functions, Prolog SLD-resolution |
| P1 | **Drill** | [Exam_Patterns_and_Worked_Problems_Algo_Complexity](03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) | Past ESI CRP/RO/THP/SFSD EMDs | Timed mock problems (`1h30–2h00` pacing) with full grading-style proofs |

---

## Épreuve de Spécialité — Track 2: Apprentissage Automatique (Coeff 3 | 75% | 2h00–3h00)
*Scope: Advanced Master / Option-Specific AI & Data Science Topics (M1–M2 level).*

| # | Priority | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :---: | :--- | :--- | :--- |
| 01 | **Tier 1** | [01_Convex_Analysis_and_Optimization_Theory](02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) | 2CS-SID MASD | Strong convexity ($mI \preceq \nabla^2 f \preceq LI$), GD/NAG rates, Newton/BFGS, KKT, Uzawa, Proximal ISTA |
| 02 | **Tier 1** | [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md) | ML / MASD | ERM/SRM, Bias-Variance algebraic proof, Hoeffding, PAC bounds, VC-dim ($d+1$ via Radon), Sauer–Shelah, NFL |
| 03 | **Tier 2** | [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md) | ML / ANAD / MASD | Normal Eq. & Gauss-Markov, Ridge closed-form & Gaussian MAP, Lasso soft-thresholding & Laplace MAP, Elastic Net FB |
| 04 | **Tier 2** | [04_Logistic_Regression_Softmax_and_GLM](02_Apprentissage_Automatique/04_Logistic_Regression_Softmax_and_GLM.md) | ML / ANAD | Odds/Logit, Bernoulli MLE, Sigmoid deriv., Hessian $X^T W X \succeq 0$, Newton–Raphson/IRLS, Softmax gradient |
| 05 | **Tier 1** | [05_Support_Vector_Machines_KKT_Dual_and_Kernels](02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md) | ML / MASD | Hard/Soft Primal $\to$ Dual via KKT, Box constraints $0 \le \alpha_i \le C$, Hinge equivalence, Mercer PSD, RBF $\infty$-dim |
| 06 | **Tier 2** | [06_Bayesian_Learning_Naive_Bayes_and_kNN](02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md) | ML / ANAD | Bayes Optimal Risk, Gaussian/Multinomial/Bernoulli NB + Laplace smoothing, k-NN Cover-Hart $2R^*$, Mahalanobis, Curse of Dim |
| 07 | **Tier 2** | [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md) | ML | Entropy/IG/Gain Ratio/Gini, Pruning, Bagging $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$, OOB, AdaBoost $\alpha_t$ proof, GBDT/XGBoost |
| 08 | **Tier 2** | [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md) | ML / ANAD | K-Means Voronoi & convergence proof, K-Medoids PAM, Ward/Linkages, DBSCAN, Spectral Laplacian, GMM + EM ELBO proof, Apriori/FP-Growth |
| 09 | **Tier 1** | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) | ANAD / ML | PCA Rayleigh & Reconstruction Error proofs, SVD equivalence, Kaiser/$\cos^2$, Fisher LDA ($S_W^{-1}S_B$ & $V^{-1}E$), ANOVA $F$-test, AFC/ACM $\chi^2$, Kernel PCA |
| 10 | **Tier 2** | [10_Deep_Learning_Backprop_CNN_RNN_and_Transformers](02_Apprentissage_Automatique/10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md) | ML | Matrix Backprop, Xavier/He init, ResNet/BatchNorm/Dropout, CNN receptive field & params, LSTM gates, Attention $1/\sqrt{d_k}$ |
| 11 | **Tier 1** | [11_Reinforcement_Learning_and_Metaheuristics](02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) | ML Ch.4 / TOAI | MDPs & Bellman, Q-Learning vs SARSA, MC vs TD, REINFORCE, Simulated Annealing, Tabu Search, GA, ACO, NSGA-II Pareto |
| 12 | **Tier 1** | [12_Evaluation_Metrics_Loss_Functions_and_Validation](02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md) | ML / ANAD | Precision/Recall/$F_\beta$/MCC, Probabilistic AUC proof, PR-AUC vs ROC, Loss gradients (Huber/Hinge/BCE), Nested CV, SMOTE |
| P2 | **Drill** | [Exam_Patterns_and_Worked_Problems_Machine_Learning](03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Machine_Learning.md) | Past ESI ML/MASD/ANAD/TOAI EMDs | Timed mock problems (`2h00–3h00` pacing) with exact numerical & symbolic derivations |

---

## High-Yield Exam-Day Strategy (3:1 Multiplier Optimization)
1. **Épreuve Commune (`Algorithmique & Complexité` — Coeff 1, `1h30–2h00`):** Protect your floor with clean, fast execution—never burn $>25$ min on one exercise. Always write the **3-part NP-completeness template** ($\in\mathbf{NP}$ verifier, polynomial construction $f$, bi-directional proof $\iff$) and the **3-part DP template** (state meaning, Bellman recurrence + base case, time/space complexity). If the paper runs `2h00`, spend the final 20–30 min verifying potential signs ($\Phi \ge 0$), cut saturation ($c(S, T) = |f^*|$), and Hoare loop termination.
2. **Épreuve de Spécialité (`Apprentissage Automatique` — Coeff 3, `2h00–3h00`):** **This exam carries 75% of your total score ($3\times$ multiplier).** Write out intermediate derivatives explicitly ($\nabla_w, \nabla^2_w$, KKT stationarity, Hessian eigenvalues/Sylvester minors for step bounds $\tau < 2/M$, $2m/M^2$, $2m/c^2$) to capture maximum partial credit even on multi-part M1–M2 derivations. Double-check probability normalization ($\sum p_k = 1$), bias term $b$ signs in SVM ($y_i(w^T x_i + b) \ge 1$), and $n-1$ vs. $n$ conventions in PCA.
