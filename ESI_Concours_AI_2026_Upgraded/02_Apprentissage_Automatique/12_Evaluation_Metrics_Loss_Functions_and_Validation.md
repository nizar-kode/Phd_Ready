---
title: Evaluation Metrics, Loss Functions, ROC/AUC Proof, and Validation
aliases:
  - Evaluation Metrics
  - ROC AUC Proof
  - Loss Functions
  - Cross-Validation
  - Imbalanced Learning
tags:
  - machine-learning
  - evaluation-metrics
  - roc-auc
  - loss-functions
  - cross-validation
  - esi-concours
module: ML / ANAD
importance: critical
status: complete
---

# Evaluation Metrics, Loss Functions, ROC/AUC, and Validation

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI 2CS ML / ANAD, 2h00–3h00)**
> ESI exams consistently test metric selection traps on imbalanced data (Precision vs. Recall vs. $F_1$ vs. PR-AUC vs. ROC-AUC), exact **ROC curve construction & probabilistic AUC theorem**, **loss function gradients & outlier robustness** (MSE vs. MAE vs. Huber, Cross-Entropy vs. Hinge), and **leakage-free validation** (Stratified & Nested Cross-Validation).

## Prerequisites & Connections
- [True Risk, Generalization & CV Error](02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [Log-Loss & Probability Calibration](04_Logistic_Regression_Softmax_and_GLM.md)
- [Hinge Loss & Margin Interpretation](05_Support_Vector_Machines_KKT_Dual_and_Kernels.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Metric Trap on Imbalanced Data:** If $99\%$ of transactions are legitimate, predicting "never fraud" gets $99\%$ Accuracy while catching $0\%$ fraud! Use **Precision/Recall/$F_1$/MCC** and **PR-AUC** (which drops sharply when false positives flood tiny positive classes), and remember **ROC-AUC** = probability a randomly drawn positive outranks a randomly drawn negative!
> - **Data Leakage Trap:** Computing scaler means ($\mu, \sigma$), PCA, or SMOTE *before* splitting train/CV leaks test-fold statistics into training and produces overly optimistic scores—always fit inside each fold!

---

## 1. Classification Metrics & Imbalanced Data Mechanics

From the binary confusion matrix ($TP, FP, FN, TN$, with $P = TP+FN$, $N = TN+FP$):

| Metric | Formula | Focus / When to Choose |
| :--- | :--- | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | Balanced classes only! **Misleading** under severe class skew (e.g., 99% negative $\implies$ trivial 99% accuracy!) |
| **Precision** | $\frac{TP}{TP + FP}$ | Minimize **False Positives** (spam filter, legal guilt, top-$k$ retrieval) |
| **Recall / TPR / Sensitivity** | $\frac{TP}{TP + FN}$ | Minimize **False Negatives** (cancer screening, fraud, intrusion detection) |
| **Specificity / TNR** | $\frac{TN}{TN + FP}$ | True negative preservation ($1 - \text{FPR}$) |
| **$F_\beta$-Score ($F_1$ for $\beta=1$)** | $(1 + \beta^2)\frac{\text{Prec}\cdot\text{Rec}}{\beta^2 \text{Prec} + \text{Rec}} = \frac{(1+\beta^2)TP}{(1+\beta^2)TP + \beta^2 FN + FP}$ | Harmonic mean (penalizes imbalance between Prec & Rec); $\beta > 1$ favors Recall, $\beta < 1$ favors Precision |
| **Matthews Corr. Coef. (MCC)** | $\frac{TP\cdot TN - FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}$ | Single scalar in $[-1, +1]$ invariant/symmetric to positive/negative swaps; gold standard for binary imbalance! |

### Multi-Class Averaging
- **Macro-F1:** Unweighted arithmetic mean of per-class $F_1$ — treats rare classes equally with dominant classes!
- **Micro-F1:** Aggregates global $TP, FP, FN$ across all classes — equals overall Accuracy in single-label multi-class!
- **Weighted-F1:** Weights per-class $F_1$ by class support $n_c / N$.

---

## 2. ROC Curve, PR Curve, and Probabilistic Proof of AUC

Given a scoring classifier $s(x) \in \mathbb{R}$ and sweeping decision threshold $\tau$ ($\hat{y} = \mathbb{1}[s(x) \ge \tau]$):
- **ROC Curve:** Plots $\text{TPR}(\tau) = \frac{TP(\tau)}{P}$ ($y$-axis) vs. $\text{FPR}(\tau) = \frac{FP(\tau)}{N} = 1 - \text{Specificity}(\tau)$ ($x$-axis) as $\tau$ goes from $+\infty$ (point $(0, 0)$) to $-\infty$ (point $(1, 1)$).
  - Random classifier: diagonal $\text{TPR} = \text{FPR}$, $\text{AUC} = 0.5$.
  - Perfect classifier: passes through $(0, 1)$, $\text{AUC} = 1.0$.

### Theorem: Probabilistic Interpretation of ROC-AUC (Wilcoxon–Mann–Whitney)
Let $X^+ \sim P(X \mid Y=1)$ and $X^- \sim P(X \mid Y=0)$ be drawn independently, with continuous score distributions:
$$\text{AUC} = P\!\big(s(X^+) > s(X^-)\big) \qquad \text{(plus }\tfrac{1}{2}P(s(X^+)=s(X^-))\text{ for ties)}$$

**Proof:**
At threshold $t$, $\text{TPR}(t) = P(s(X^+) > t) = 1 - F_+(t)$ and $\text{FPR}(t) = P(s(X^-) > t) = 1 - F_-(t)$, so $d\text{FPR}(t) = -f_-(t)\,dt$. Integrating from $\text{FPR}=0$ ($t=+\infty$) to $\text{FPR}=1$ ($t=-\infty$):
$$\begin{aligned}
\text{AUC} &= \int_0^1 \text{TPR}\; d(\text{FPR}) = \int_{+\infty}^{-\infty} \text{TPR}(t)\,\big(-f_-(t)\,dt\big) \\
&= \int_{-\infty}^{+\infty} P(s(X^+) > t)\,f_-(t)\,dt = \mathbb{E}_{X^-}\!\big[P(s(X^+) > s(X^-) \mid X^-)\big] = P\big(s(X^+) > s(X^-)\big) \quad \blacksquare
\end{aligned}$$
*Practical Formula (Discrete Data with $n_+$ positives, $n_-$ negatives):*
$$\widehat{\text{AUC}} = \frac{1}{n_+ n_-}\sum_{i: y_i=1}\sum_{j: y_j=0} \left(\mathbb{1}[s_i > s_j] + \frac{1}{2}\mathbb{1}[s_i = s_j]\right)$$

### ROC-AUC vs. Precision–Recall (PR-AUC) on Highly Imbalanced Data
Because $\text{FPR} = \frac{FP}{FP + TN}$ has $TN$ in the denominator, when $N \gg P$ (e.g., 1,000,000 negatives vs. 100 positives), even $1000$ false positives give $\text{FPR} = 0.001$ (ROC looks deceptively great!), whereas $\text{Precision} = \frac{100}{100 + 1000} \approx 0.09$ immediately exposes poor precision! **Use PR-AUC under extreme positive-class rarity.**

---

## 3. Comprehensive Loss Function Taxonomy & Derivatives

Let $e = \hat{y} - y$ denote the prediction residual for regression, and $z \in \mathbb{R}$ denote the raw logit/margin score for classification:

| Loss Function | Formula $\ell(y, \hat{y})$ or $\ell(y, z)$ | Gradient $\frac{\partial \ell}{\partial \hat{y}}$ or $\frac{\partial \ell}{\partial z}$ | Properties & Exam Choice |
| :--- | :--- | :--- | :--- |
| **MSE ($L_2$)** | $\frac{1}{2}(y - \hat{y})^2$ | $\hat{y} - y$ | Smooth, $\mathcal{C}^\infty$, MLE under Gaussian noise; **sensitive to outliers** |
| **MAE ($L_1$)** | $\lvert y - \hat{y} \rvert$ | $\operatorname{sign}(\hat{y} - y)$ | Robust to outliers (predicts conditional **median**); non-differentiable at $0$ |
| **Huber ($L_\delta$)** | Quadratic if $\lvert e \rvert \le \delta$, linear tail otherwise (see below) | $\operatorname{clip}(\hat{y} - y, -\delta, +\delta)$ | Quadratic near $0$ (smooth!), linear in tails (outlier-robust!) |
| **Log-Loss / BCE** | $-[y\ln\sigma(z) + (1-y)\ln(1-\sigma(z))]$ | $\sigma(z) - y$ | Convex, probabilistic calibration, smooth surrogate of 0–1 loss |
| **Hinge (SVM)** | $\max(0,\; 1 - y z),\ y \in \{\pm 1\}$ | $-y$ if $yz < 1$, else $0$ ($yz > 1$) | Sparse support vectors ($0$ loss for $yz \ge 1$); non-smooth at $yz=1$ |
| **Exponential (AdaBoost)** | $\exp(-y z),\ y \in \{\pm 1\}$ | $-y\exp(-y z)$ | Very sensitive to mislabeled outliers ($e^{+\lvert z \rvert}$ explosion!) |
| **KL Divergence** | $\sum_k p_k \ln\frac{p_k}{q_k} = H(p, q) - H(p)$ | $\nabla_q: -p_k / q_k$ | Asymmetric ($\text{KL}(P \Vert Q) \ne \text{KL}(Q \Vert P)$), $\ge 0$ by Jensen/Gibbs' inequality |

- **Exact Piecewise Huber Loss ($e = \hat{y} - y$, threshold $\delta > 0$):**
  $$L_\delta(e) = \begin{cases} \frac{1}{2}e^2 & \text{if } |e| \le \delta \\ \delta\left(|e| - \frac{\delta}{2}\right) & \text{if } |e| > \delta \end{cases}, \qquad \frac{\partial L_\delta}{\partial \hat{y}} = \begin{cases} e & \text{if } |e| \le \delta \\ \delta \operatorname{sign}(e) & \text{if } |e| > \delta \end{cases}$$

### Calibration & Brier Score
A classifier predicting probability $\hat{p} = h(x)$ is **calibrated** if $P(Y = 1 \mid h(X) = p) = p$.
- **Brier Score** (proper scoring rule): $\text{BS} = \frac{1}{n}\sum_{i=1}^n (\hat{p}_i - y_i)^2 \in [0, 1]$ (lower is better; decomposes into Calibration + Resolution + Uncertainty!).
- Note: **SVMs and Boosted Trees** are typically uncalibrated (sigmoid/Platt scaling or Isotonic Regression calibrates them on a held-out set).

### Regression Evaluation Metrics (Continuous Targets)
Given true targets $y_i$ and predictions $\hat{y}_i$ over $n$ test samples (mean $\bar{y}$):
- **MAE:** $\frac{1}{n}\sum_{i=1}^n |y_i - \hat{y}_i|$ (same unit as $y$, outlier-robust).
- **MSE & RMSE:** $\text{MSE} = \frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2$, $\text{RMSE} = \sqrt{\text{MSE}}$ (penalizes large errors quadratically; standard for regression and Recommender Systems).
- **Coefficient of Determination ($R^2$):** $R^2 = 1 - \frac{\sum_i (y_i - \hat{y}_i)^2}{\sum_i (y_i - \bar{y})^2}$ ($=1$ perfect fit, $=0$ matches mean baseline, $<0$ worse than mean baseline on test set).

---

## 4. Validation Protocols, Data Preprocessing & Imbalanced Datasets

1. **Stratified $k$-Fold Cross-Validation:** Preserves class proportions across all $k$ folds (essential when $K$ classes are imbalanced).
2. **Nested Cross-Validation (Prevents Hyperparameter Optimism Bias!):**
   - *Outer loop ($k_{\text{out}}$ folds):* Unbiased estimate of generalization performance.
   - *Inner loop ($k_{\text{in}}$ folds):* Tunes hyperparameters ($\lambda, C, \gamma$, tree depth) strictly inside each outer training split!
3. **KDD Preprocessing & Data Leakage Rules (Critical Exam Pitfall):**
   - *Scaling:* **Min–Max** $x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}} \in [0, 1]$ (preserves bounded range, sensitive to outliers) vs. **Z-Score Standardization** $z = \frac{x - \mu}{\sigma}$ (zero mean, unit variance — mandatory before PCA, Ridge/Lasso, SVM, k-NN, and Gradient Descent).
   - *Cleaning & Discretization:* Handle missing values via mean/median/mode or k-NN imputation; discretize continuous features via equal-width vs. equal-frequency binning (within the KDD pipeline: Selection $\to$ Preprocessing $\to$ Transformation $\to$ Mining $\to$ Evaluation; operational **OLTP** vs. analytical **OLAP** / ETL).
   - **Never** run Z-score scaling, Min–Max scaling, PCA, feature selection, or **SMOTE oversampling** on the full dataset *before* splitting train/CV-folds! Fit scalers/PCA/SMOTE **strictly on the training fold** and `.transform()` the validation/test fold.
4. **Imbalanced Learning Solutions (ESI ML Exam):**
   - *Data-level:* Random Undersampling (loses info), Oversampling (overfits duplicates), **SMOTE** (interpolates synthetic minority samples $x_{\text{new}} = x_i + \lambda(x_{\text{nn}} - x_i)$ along line segments to $k$ minority neighbors).
   - *Algorithm-level:* Cost-sensitive weighting (weight loss by $w_c = \frac{n}{K n_c}$), **Focal Loss** $-(1-p_t)^\gamma \ln(p_t)$, and decision threshold tuning via PR-curve / cost matrix!
