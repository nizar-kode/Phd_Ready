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

> [!info] Official Exam Specification (`www.esi.dz` — Arrêté 064 / 20 Oct 2026)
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

    E1 --> M1["1CP-2CP Foundations<br/>ALSDS / ALSDD / SFSD"]
    E1 --> M2["1CS Core<br/>RO / THP"]
    E1 --> M3["2CS-SID & SIQ Core<br/>CRP / TPGO / OPTM"]

    M1 --> A1["Asymptotic, Master Thm & Amortized"]
    M1 --> A2["Sorting Lower Bounds, B-Trees & Hashing"]
    M2 --> A4["Shortest Paths, MST & Max-Flow Min-Cut"]
    M2 --> A5["LP Duality & Branch-and-Bound"]
    M2 --> A9["Hoare Logic, Computability & Prolog"]
    M3 --> A3["Dynamic Programming & Greedy Proofs"]
    M3 --> A6["A*, Minimax Alpha-Beta & CSP AC-3"]
    M3 --> A7["P/NP, Gadget Reductions & NP-Completeness"]
    M3 --> A8["Approximation Ratios & FPTAS"]

    E2 --> L1["Mathematical & Theoretical Pillars<br/>2CS-SID MASD & SLT"]
    E2 --> L2["Supervised & Unsupervised ML<br/>2CS-SID ML & ANAD"]
    E2 --> L3["Deep, Advanced ML & Evaluation<br/>MLA & TOAI"]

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
    L3 --> B11["Transfer, DANN, FedAvg/Prox, Q-Learning & Metaheuristics"]
    L3 --> B12["ROC/AUC Proof, PR-AUC, Losses & Nested CV"]

    B1 -.->|Duality & KKT bridge| A5
    B11 -.->|Metaheuristics & Combinatorial Opt| A8
```

---

## Visual Mindmap Hubs
- [[Complexity_and_Algorithms_Mindmap|Visual Mindmap 1: Complexity & Algorithms]]
- [[Machine_Learning_Theory_Mindmap|Visual Mindmap 2: Machine Learning Theory]]
- [[Build_Log|Build Log, Tresor CSE Ingestion & Vault Gap Audit]]

---

## Track 1: Algorithmique et Complexité (1h30)

| # | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :--- | :--- | :--- |
| 01 | [[01_Asymptotic_Analysis_Recurrences_and_Amortized]] | ALSDS / ALSDD / TPGO | Landau symbols, Master Thm (3 cases + tree proof), Akra–Bazzi, Potential Method ($\Phi$) |
| 02 | [[02_Data_Structures_Sorting_and_External_Memory]] | ALSDS / ALSDD / SFSD | $\Omega(n\log n)$ decision tree, QuickSort expected $O(n\log n)$, `build_heap` $\Theta(n)$, B-Tree/$B^+$-Tree I/O, Universal & Dynamic Hashing, Union-Find $O(\alpha(n))$, SFSD `TOF`/`TŌF`/`LOF`/`LOVC` & Indexes |
| 03 | [[03_Dynamic_Programming_and_Greedy_Proofs]] | TPGO / CRP / OPTM | State + Bellman recurrence (0/1 Knapsack, LCS, Matrix Chain, Held-Karp TSP), Greedy Exchange Arguments (Activity, Huffman) |
| 04 | [[04_Graph_Algorithms_Shortest_Paths_and_Network_Flows]] | 1CS RO / TPGO | BFS/DFS/SCC, Dijkstra proof, Bellman-Ford, Floyd-Warshall, MST Cut Property, Max-Flow Min-Cut Theorem, Edmonds–Karp |
| 05 | [[05_Linear_Programming_Duality_and_Branch_and_Bound]] | 1CS RO / OPTM / TOAI | Simplex Tableau, Weak/Strong LP Duality, Complementary Slackness, PLNE Branch & Bound |
| 06 | [[06_State_Space_Search_AStar_Games_and_CSP]] | 2CS CRP / TPGO | IDS vs BFS/DFS, A* Admissibility/Consistency/Optimality/$p$-bound, Minimax $\alpha$-$\beta$, CSP AC-3 Full Lookahead |
| 07 | [[07_Complexity_Classes_Reductions_and_NP_Completeness]] | 2CS CRP / TPGO | DTM/NDTM, $\{Q_A, F_A\}$, $\le_p^m$ vs $\le_p^T$, 3-SAT $\to$ Clique/IS/VC/3-COL/HAMD/Subset Sum, VC $\to$ Dominating Set |
| 08 | [[08_Approximation_Algorithms_and_Hardness_Gaps]] | CRP / TOAI | 2-Approx VC & Metric TSP, Christofides 1.5, Set Cover $H_n$, Load Balancing 2-Approx, Knapsack FPTAS, Gap Inapproximability |
| 09 | [[09_Formal_Verification_Hoare_Logic_and_Computability]] | 2CS CRP / TPGO / 1CS THP | Hoare triples (`AFF/SEQ/CND/ITE/IMP`), Loop invariants, Kleene fixed point, Chomsky/Halting/Rice, Prolog SLD-resolution |
| P1 | [[Exam_Patterns_and_Worked_Problems_Algo_Complexity]] | Past ESI CRP/RO/TPGO EMDs | Timed mock problems with full grading-style proofs |

---

## Track 2: Apprentissage Automatique (2h00)

| # | Note | Source ESI Modules | Core Proofs & Exam Skills |
| :---: | :--- | :--- | :--- |
| 01 | [[01_Convex_Analysis_and_Optimization_Theory]] | 2CS-SID MASD | Strong convexity ($mI \preceq \nabla^2 f \preceq LI$), GD/NAG rates, Newton/BFGS, KKT, Uzawa, Proximal ISTA |
| 02 | [[02_Statistical_Learning_Theory_Bias_Variance_PAC_VC]] | ML / 3CS ML | ERM/SRM, Bias-Variance algebraic proof, Hoeffding, PAC bounds, VC-dim ($d+1$ via Radon), Sauer–Shelah, NFL |
| 03 | [[03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net]] | ML / ANAD / MASD | Normal Eq. & Gauss-Markov, Ridge closed-form & Gaussian MAP, Lasso soft-thresholding & Laplace MAP, Elastic Net FB |
| 04 | [[04_Logistic_Regression_Softmax_and_GLM]] | ML / ANAD | Odds/Logit, Bernoulli MLE, Sigmoid deriv., Hessian $X^T W X \succeq 0$, Newton–Raphson/IRLS, Softmax gradient |
| 05 | [[05_Support_Vector_Machines_KKT_Dual_and_Kernels]] | ML / MASD / 3CS ML | Hard/Soft Primal $\to$ Dual via KKT, Box constraints $0 \le \alpha_i \le C$, Hinge equivalence, Mercer PSD, RBF $\infty$-dim |
| 06 | [[06_Bayesian_Learning_Naive_Bayes_and_kNN]] | ML / ANAD | Bayes Optimal Risk, Gaussian/Multinomial/Bernoulli NB + Laplace smoothing, k-NN Cover-Hart $2R^*$, Mahalanobis, Curse of Dim |
| 07 | [[07_Decision_Trees_Bagging_Random_Forest_and_Boosting]] | ML / 3CS ML | Entropy/IG/Gain Ratio/Gini, Pruning, Bagging $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$, OOB, AdaBoost $\alpha_t$ proof, GBDT/XGBoost |
| 08 | [[08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM]] | ML / ANAD | K-Means Voronoi & convergence proof, Ward/Linkages, DBSCAN, Spectral Laplacian, GMM + EM ELBO proof, Apriori/FP-Growth |
| 09 | [[09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD]] | ANAD / ML | PCA Rayleigh & Reconstruction Error proofs, SVD equivalence, Kaiser/$\cos^2$, Fisher LDA ($S_W^{-1}S_B$ & $V^{-1}E$), ANOVA $F$-test, AFC/ACM $\chi^2$, Kernel PCA |
| 10 | [[10_Deep_Learning_Backprop_CNN_RNN_and_Transformers]] | ML / MLA | Matrix Backprop, Xavier/He init, ResNet/BatchNorm/Dropout, CNN receptive field & params, LSTM gates, Attention $1/\sqrt{d_k}$ |
| 11 | [[11_Advanced_ML_Transfer_Federated_RL_and_Metaheuristics]] | MLA / ML Ch.4 / TOAI | MDPs & Bellman, Q-Learning vs SARSA, Ben-David bound & DANN GRL, EWC, FedAvg/Prox, DP-SGD, FGSM, SA/Tabu/GA/NSGA-II |
| 12 | [[12_Evaluation_Metrics_Loss_Functions_and_Validation]] | ML / ANAD / MLA | Precision/Recall/$F_\beta$/MCC, Probabilistic AUC proof, PR-AUC vs ROC, Loss gradients (Huber/Hinge/BCE), Nested CV, SMOTE |
| P2 | [[Exam_Patterns_and_Worked_Problems_Machine_Learning]] | Past ESI ML/MASD/ANAD/MLA EMDs | Timed mock problems with exact numerical & symbolic derivations |

---

## High-Yield Exam-Day Strategy
1. **Algorithmique & Complexité (1h30):** Never burn $>25$ min on one exercise. Always write the **3-part NP-completeness template** ($\in\mathbf{NP}$ verifier, polynomial construction $f$, bi-directional proof $\iff$) and the **3-part DP template** (state meaning, Bellman recurrence + base case, time/space complexity).
2. **Apprentissage Automatique (2h00):** Show intermediate derivatives explicitly ($\nabla_w, \nabla^2_w$, KKT stationarity, Hessian eigenvalues for step bounds $\tau < 2/L$). Double-check probability normalization ($\sum p_k = 1$), bias term $b$ signs in SVM ($y_i(w^T x_i + b) \ge 1$), and $n-1$ vs. $n$ conventions in PCA.
