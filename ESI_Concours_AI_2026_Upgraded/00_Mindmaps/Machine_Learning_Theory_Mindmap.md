---
title: Machine Learning Theory — Visual Mindmap Architecture
aliases:
  - ML Mindmap
  - Machine Learning Mindmap
tags:
  - mindmap
  - mermaid
  - machine-learning
  - optimization
  - statistical-learning-theory
  - esi-concours
module: ML / MASD / ANAD / TOAI
importance: critical
status: complete
---

# Machine Learning Theory: Visual Mindmap Architecture

> [!TIP]
> **Navigation — Épreuve de Spécialité (Coefficient 3 | 75% | 2h00–3h00 | Master M1–M2)**
> Return to [Master Index](../_Master_Index_and_Graph.md), inspect [Repeated Concours & Exam Topics Analysis](../03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md), or jump directly to [Worked Machine Learning Problems](../03_ESI_Concours_Practice/Exam_Patterns_and_Worked_Problems_Machine_Learning.md). *(Worth 3× per point — master full symbolic derivations and numeric traces!)*

---

## 1. Master Machine Learning Mindmap (Épreuve de Spécialité — Coeff 3, 2h00–3h00)

```mermaid
mindmap
  root((Apprentissage Automatique))
    Optimization & Learning Theory
      Convex Analysis MASD
        m-Strong Convexity & L-Smoothness
        Gradient Descent Rate & Step 2/L
        Nesterov Acceleration sqrt kappa
        Newton Hessian & BFGS
        KKT Conditions & Slater Duality
        Uzawa Primal-Dual Algorithm
        Proximal ISTA Soft-Thresholding
      Statistical Learning Theory
        ERM vs Structural Risk Minimization
        Bias-Variance-Noise Proof
        Hoeffding & Union Bound
        PAC Sample Complexity
        VC-Dimension & Sauer-Shelah
        No Free Lunch Theorem
    Supervised Learning
      Linear & Generalized Linear
        OLS Normal Eq & Gauss-Markov
        Ridge L2 Closed-Form & Gaussian MAP
        Lasso L1 Subgradient & Laplace MAP
        Elastic Net Forward-Backward
        Logistic Regression MLE & IRLS
        Softmax Cross-Entropy Gradient
      Margin & Kernels
        SVM Primal Hard & Soft Slack xi
        SVM Dual 0 ≤ alpha ≤ C & KKT
        Hinge Loss Equivalence
        Mercer PSD Gram Matrix & RBF
      Probabilistic & Lazy
        Bayes Optimal Classifier
        Gaussian Multinomial Bernoulli NB
        Laplace Smoothing
        k-NN Cover-Hart 2R* & Mahalanobis
      Trees & Ensembles
        ID3 Entropy IG & C4.5 Gain Ratio
        CART Gini & Variance Reduction
        Bagging & RF Variance rho sigma2
        AdaBoost Exp Loss alpha_t Proof
        GBDT & XGBoost 2nd-Order Taylor
    Unsupervised & Factorial ANAD
      Clustering
        K-Means Voronoi & Convergence Proof
        Hierarchical Ward & Linkages
        DBSCAN Core Border Noise
        Spectral Clustering Laplacian
        GMM & EM Algorithm ELBO Jensen Proof
      Dimensionality Reduction
        PCA Variance Max Rayleigh Proof
        PCA Reconstruction Error & SVD
        Recommender Matrix Factorization & RMSE
        Fisher LDA Sw-1 Sb Eigenproblem
        Correspondence Analysis AFC & ACM chi2
      Pattern Mining
        Apriori Anti-Monotonicity & FP-Growth
    Deep Learning, RL, Metaheuristics & Evaluation
      Deep Learning ML
        Matrix Backprop & Softmax-CE Delta
        Vanishing Gradients Xavier/He ResNet
        CNN Receptive Field & Params
        LSTM Gates & Self-Attention 1/sqrt dk
      RL & Metaheuristics ML & TOAI
        MDP Bellman Expectation & Optimality
        Model-Free Control Q-Learning vs SARSA
        Monte Carlo vs TD & REINFORCE
        Metaheuristics SA Tabu GA ACO NSGA-II
      Evaluation & Losses ML & ANAD
        ROC Curve & Probabilistic AUC Proof
        PR-AUC Imbalanced vs ROC
        MSE MAE Huber Log-Loss Hinge KL
        Nested CV Leakage Prevention & SMOTE
```

---

## 2. Mathematical Connections Graph (`graph TD`)

```mermaid
graph TD
    subgraph Optimization_Theory["Optimization & SLT Core"]
        CONV["Convexity & Hessians<br/>mI ≤ H ≤ LI"]
        GD["GD O(k log(1/e))<br/>NAG O(sqrt(k) log(1/e))"]
        KKT["Lagrangian, Slater & KKT<br/>Stationarity & Slackness"]
        PROX["Proximal Gradient ISTA<br/>Soft-Thresholding"]
        BV["Bias-Variance Decomposition<br/>E((y-f)^2) = Bias^2 + Var + sigma^2"]
        PAC["PAC & VC-Dimension<br/>Sauer-Shelah & Hoeffding"]

        CONV --> GD
        CONV --> KKT
        CONV --> PROX
        BV --> PAC
    end

    subgraph Supervised_Models["Supervised Derivations"]
        OLS["OLS: (X^T X)^(-1) X^T y"]
        RIDGE["Ridge L2: (X^T X + lI)^(-1) X^T y<br/>(Gaussian Prior MAP)"]
        LASSO["Lasso L1: Subgradient / ISTA<br/>(Laplace Prior MAP)"]
        LOG["Logistic / Softmax<br/>Hessian X^T W X ≥ 0 (IRLS)"]
        SVM["SVM Dual: KKT + 0 ≤ alpha_i ≤ C<br/>Mercer PSD Kernels"]
        ENS["Ensembles: Bagging (Var)<br/>AdaBoost Exp Loss & GBDT"]

        OLS --> RIDGE
        OLS --> LASSO
        PROX --> LASSO
        CONV --> LOG
        KKT --> SVM
        BV --> RIDGE
        BV --> ENS
    end

    subgraph Unsupervised_Spectral["Unsupervised & Spectral Derivations"]
        KM["K-Means Voronoi<br/>Coordinate Descent WCSS"]
        EM["GMM + EM Algorithm<br/>Jensen ELBO & Closed M-Step"]
        PCA["PCA / ACP<br/>Rayleigh Max & SVD X=USV^T"]
        LDA["Fisher LDA<br/>Huygens V=E+D → D^(-1) E u = l u"]
        SPEC["Spectral & AFC/ACM<br/>Laplacian L=D-W & chi^2 Metric"]

        KM -->|Hard sigma to 0 limit| EM
        CONV -->|Jensen Inequality| EM
        PCA --> LDA
        PCA --> SPEC
    end

    subgraph Evaluation_Bridge["Losses & Evaluation"]
        LOSS["Loss Taxonomy<br/>Huber, Log-Loss, Hinge, Exp, KL"]
        ROC["ROC-AUC = P(s(X+) > s(X-))<br/>PR-AUC for Rare Positives"]
        VAL["Nested CV & Calibration<br/>Brier Score & No-Leakage SMOTE"]

        LOG -.-> LOSS
        SVM -.-> LOSS
        ENS -.-> LOSS
        LOSS --> ROC
        ROC --> VAL
    end
```

### Direct Chapter Links
- [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md)
- [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](../02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md)
- [04_Logistic_Regression_Softmax_and_GLM](../02_Apprentissage_Automatique/04_Logistic_Regression_Softmax_and_GLM.md)
- [05_Support_Vector_Machines_KKT_Dual_and_Kernels](../02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md)
- [06_Bayesian_Learning_Naive_Bayes_and_kNN](../02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md)
- [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](../02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md)
- [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md)
- [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md)
- [10_Deep_Learning_Backprop_CNN_RNN_and_Transformers](../02_Apprentissage_Automatique/10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md)
- [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md)
- [12_Evaluation_Metrics_Loss_Functions_and_Validation](../02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md)
