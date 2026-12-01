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

> [!NOTE]
> **Official Exam Specification (`www.esi.dz` — Arrêté 064 / 20 Oct 2026)**
> - **Institution:** École Nationale Supérieure d'Informatique (ESI), Algiers
> - **Specialty:** **Intelligence Artificielle (IA)** — **46 Open Positions**
> - **Exam Date:** **Tuesday, December 8, 2026 (starting 12:00)**
> - **Written Exam 1:** **Algorithmique et complexité** — **1h30** (`12h00 – 13h30`)
> - **Written Exam 2:** **Apprentissage automatique** — **2h00** (`14h00 – 16h00`)

---

## Master Architecture Graph

```mermaid
graph TD
    CONCOURS["ESI Concours Doctorat IA 2026<br/>46 Postes - 08 Dec 2026"]
    CONCOURS --> E1["Epreuve 1: Algorithmique et Complexite<br/>1h30 / 12h00-13h30"]
    CONCOURS --> E2["Epreuve 2: Apprentissage Automatique<br/>2h00 / 14h00-16h00"]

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
> All notes outside your 9 requested ESI modules (`CRP`, `RO`, `THP`, `ALSDS`, `SFSD` and `ML`, `MASD`, `ANAD`, `TOAI`) have been removed. Start with [Repeated Subjects & Lessons Analysis (2006–2026)](03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md), read each topic's **Big Picture & Intuitive Mental Model** first, then lock in the formal proofs and worked exam drills.

---

## Visual Mindmap Hubs
- [Repeated Concours & Exam Topics Analysis (2006–2026)](03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md) — **Start here for topic frequency & priority!**
- [Visual Mindmap 1: Complexity & Algorithms](00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)
- [Visual Mindmap 2: Machine Learning Theory](00_Mindmaps/Machine_Learning_Theory_Mindmap.md)
- [Build Log, Ingestion Inventory & Upgrade Audit](Build_Log.md)

---

## Track 1: Algorithmique et Complexité (1h30)

| # | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :--- | :--- | :--- |
| 01 | [01_Asymptotic_Analysis_Recurrences_and_Amortized](01_Algorithmique_et_Complexite/01_Asymptotic_Analysis_Recurrences_and_Amortized.md) | ALSDS / CRP | Landau symbols, Master Thm (3 cases + tree proof), Akra–Bazzi, Potential Method ($\Phi$), tricky loop bounds |
| 02 | [02_Data_Structures_Sorting_and_External_Memory](01_Algorithmique_et_Complexite/02_Data_Structures_Sorting_and_External_Memory.md) | ALSDS / SFSD / CRP | $\Omega(n\log n)$ decision tree, QuickSort expected $O(n\log n)$, `build_heap` $\Theta(n)$, B-Tree/$B^+$-Tree I/O, Universal & Dynamic Hashing, Union-Find $O(\alpha(n))$, SFSD `TOF`/`TŌF`/`LOF`/`LOVC` & Indexes |
| 03 | [03_Dynamic_Programming_and_Greedy_Proofs](01_Algorithmique_et_Complexite/03_Dynamic_Programming_and_Greedy_Proofs.md) | CRP / RO | State + Bellman recurrence (0/1 Knapsack, LCS, Matrix Chain, Held-Karp TSP), Greedy Exchange Arguments (Activity, Huffman) |
| 04 | [04_Graph_Algorithms_Shortest_Paths_and_Network_Flows](01_Algorithmique_et_Complexite/04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md) | 1CS RO / CRP | BFS/DFS/SCC, Dijkstra proof, Bellman-Ford, Floyd-Warshall, MST Cut Property, Max-Flow Min-Cut Theorem, Edmonds–Karp |
| 05 | [05_Linear_Programming_Duality_and_Branch_and_Bound](01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md) | 1CS RO / TOAI / CRP | Simplex Tableau, Weak/Strong LP Duality, Complementary Slackness, PLNE Branch & Bound |
| 06 | [06_State_Space_Search_AStar_Games_and_CSP](01_Algorithmique_et_Complexite/06_State_Space_Search_AStar_Games_and_CSP.md) | 2CS CRP / TOAI | IDS vs BFS/DFS, A* Admissibility/Consistency/Optimality/$p$-bound, Minimax $\alpha$-$\beta$, CSP AC-3 Full Lookahead |
| 07 | [07_Complexity_Classes_Reductions_and_NP_Completeness](01_Algorithmique_et_Complexite/07_Complexity_Classes_Reductions_and_NP_Completeness.md) | 2CS CRP / THP | DTM/NDTM, $\{Q_A, F_A\}$, $\le_p^m$ vs $\le_p^T$, 3-SAT $\to$ Clique/IS/VC/3-COL/HAMD/Subset Sum, VC $\to$ Dominating Set |
| 08 | [08_Approximation_Algorithms_and_Hardness_Gaps](01_Algorithmique_et_Complexite/08_Approximation_Algorithms_and_Hardness_Gaps.md) | CRP / TOAI | 2-Approx VC & Metric TSP, Christofides 1.5, Set Cover $H_n$, Load Balancing 2-Approx, Knapsack FPTAS, Gap Inapproximability |
| 09 | [09_Formal_Verification_Hoare_Logic_and_Computability](01_Algorithmique_et_Complexite/09_Formal_Verification_Hoare_Logic_and_Computability.md) | 2CS CRP / 1CS THP | Hoare triples (`AFF/SEQ/CND/ITE/IMP`), Loop invariants, Kleene fixed point, Chomsky/DFA/Halting/Rice/PR functions, Prolog SLD-resolution |
| P1 | [Exam_Patterns_and_Worked_Problems_Algo_Complexity](03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Algo_Complexity.md) | Past ESI CRP/RO/THP/SFSD EMDs | Timed mock problems with full grading-style proofs |

---

## Track 2: Apprentissage Automatique (2h00)

| # | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :--- | :--- | :--- |
| 01 | [01_Convex_Analysis_and_Optimization_Theory](02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) | 2CS-SID MASD | Strong convexity ($mI \preceq \nabla^2 f \preceq LI$), GD/NAG rates, Newton/BFGS, KKT, Uzawa, Proximal ISTA |
| 02 | [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md) | ML / MASD | ERM/SRM, Bias-Variance algebraic proof, Hoeffding, PAC bounds, VC-dim ($d+1$ via Radon), Sauer–Shelah, NFL |
| 03 | [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md) | ML / ANAD / MASD | Normal Eq. & Gauss-Markov, Ridge closed-form & Gaussian MAP, Lasso soft-thresholding & Laplace MAP, Elastic Net FB |
| 04 | [04_Logistic_Regression_Softmax_and_GLM](02_Apprentissage_Automatique/04_Logistic_Regression_Softmax_and_GLM.md) | ML / ANAD | Odds/Logit, Bernoulli MLE, Sigmoid deriv., Hessian $X^T W X \succeq 0$, Newton–Raphson/IRLS, Softmax gradient |
| 05 | [05_Support_Vector_Machines_KKT_Dual_and_Kernels](02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md) | ML / MASD | Hard/Soft Primal $\to$ Dual via KKT, Box constraints $0 \le \alpha_i \le C$, Hinge equivalence, Mercer PSD, RBF $\infty$-dim |
| 06 | [06_Bayesian_Learning_Naive_Bayes_and_kNN](02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md) | ML / ANAD | Bayes Optimal Risk, Gaussian/Multinomial/Bernoulli NB + Laplace smoothing, k-NN Cover-Hart $2R^*$, Mahalanobis, Curse of Dim |
| 07 | [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md) | ML | Entropy/IG/Gain Ratio/Gini, Pruning, Bagging $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$, OOB, AdaBoost $\alpha_t$ proof, GBDT/XGBoost |
| 08 | [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md) | ML / ANAD | K-Means Voronoi & convergence proof, K-Medoids PAM, Ward/Linkages, DBSCAN, Spectral Laplacian, GMM + EM ELBO proof, Apriori/FP-Growth |
| 09 | [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md) | ANAD / ML | PCA Rayleigh & Reconstruction Error proofs, SVD equivalence, Kaiser/$\cos^2$, Fisher LDA ($S_W^{-1}S_B$ & $V^{-1}E$), ANOVA $F$-test, AFC/ACM $\chi^2$, Kernel PCA |
| 10 | [10_Deep_Learning_Backprop_CNN_RNN_and_Transformers](02_Apprentissage_Automatique/10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md) | ML | Matrix Backprop, Xavier/He init, ResNet/BatchNorm/Dropout, CNN receptive field & params, LSTM gates, Attention $1/\sqrt{d_k}$ |
| 11 | [11_Reinforcement_Learning_and_Metaheuristics](02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md) | ML Ch.4 / TOAI | MDPs & Bellman, Q-Learning vs SARSA, MC vs TD, REINFORCE, Simulated Annealing, Tabu Search, GA, ACO, NSGA-II Pareto |
| 12 | [12_Evaluation_Metrics_Loss_Functions_and_Validation](02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md) | ML / ANAD | Precision/Recall/$F_\beta$/MCC, Probabilistic AUC proof, PR-AUC vs ROC, Loss gradients (Huber/Hinge/BCE), Nested CV, SMOTE |
| P2 | [Exam_Patterns_and_Worked_Problems_Machine_Learning](03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Machine_Learning.md) | Past ESI ML/MASD/ANAD/TOAI EMDs | Timed mock problems with exact numerical & symbolic derivations |

---

## High-Yield Exam-Day Strategy
1. **Algorithmique & Complexité (1h30):** Never burn $>25$ min on one exercise. Always write the **3-part NP-completeness template** ($\in\mathbf{NP}$ verifier, polynomial construction $f$, bi-directional proof $\iff$) and the **3-part DP template** (state meaning, Bellman recurrence + base case, time/space complexity).
2. **Apprentissage Automatique (2h00):** Show intermediate derivatives explicitly ($\nabla_w, \nabla^2_w$, KKT stationarity, Hessian eigenvalues for step bounds $\tau < 2/L$). Double-check probability normalization ($\sum p_k = 1$), bias term $b$ signs in SVM ($y_i(w^T x_i + b) \ge 1$), and $n-1$ vs. $n$ conventions in PCA.
