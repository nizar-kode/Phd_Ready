---
title: ESI Concours Practice — Apprentissage Automatique (Worked Problems)
aliases:
  - Worked Problems ML
  - ESI ML Exam Practice
tags:
  - exam-practice
  - machine-learning
  - masd
  - anad
  - svm
  - esi-concours
module: ML / MASD / ANAD / TOAI
importance: critical
status: complete
---

# Épreuve de Spécialité Practice: Apprentissage Automatique (Coeff 3 | 2h00–3h00)

> [!NOTE]
> **How to Use This Drill Sheet (Advanced Master / Option-Specific M1–M2)**
> - **Exam Weight & Role:** **Coefficient 3 (75% of total score — 3× multiplier)**. Every extra point gained here moves your final ranking three times faster than Épreuve Commune; write every intermediate derivative, eigenvalue, and KKT step explicitly for maximum partial credit!
> - **Time-Window Pacing (`2h00` vs. `3h00`):** Solve all 4 core derivations below in **120 minutes** (`30 min` each) without notes. During timed mock practice for a **2h30–3h00** (`150–180 min`) exam, add the **Closed-Book Specialty Recall Drills** below; on exam day, reserve the final minutes to verify matrix/Hessian algebra and constraints via the **Pre-Submission Sanity Checklist**.

## Navigation
- [Master Index](../_Master_Index_and_Graph.md) | [Repeated Topics Analysis](Concours_Repeated_Topics_Analysis.md) | [ML Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

---

## Problem 1: Convex Quadratic Optimization & Gradient Rates (30 min — ESI MASD Style)

Consider minimizing $f(X) = \frac{1}{2}\|BX - Y\|_2^2$ where:
$$B = \begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 1 & 2 \end{pmatrix}, \qquad Y = \begin{pmatrix} 2 \\ 2 \\ 4 \end{pmatrix}, \qquad X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$$
1. Write $f(X)$ in canonical quadratic form $\frac{1}{2}X^T A X + b^T X + c$, compute $\nabla f(X)$ and $\nabla^2 f(X)$, and find the exact global minimum $X^*$.
2. Compute the eigenvalues $\lambda_1 \le \lambda_2$ of $A = \nabla^2 f(X)$. Prove $f$ is strongly convex and $L$-smooth, state the convergence interval for fixed-step Gradient Descent, and compute the **optimal fixed step $\tau^*$** and contraction rate $\rho(\tau^*)$.
3. How would the convergence iteration complexity to achieve $f(X^{(k)}) - f(X^*) < \epsilon$ change if you switched to **Nesterov Accelerated Gradient (NAG)**?

### Solution 1
1. $A = B^T B = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 2 & 2 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 1 & 2 \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 2 & 8 \end{pmatrix}$, $b = -B^T Y = -\begin{pmatrix} 6 \\ 12 \end{pmatrix}$, $c = \frac{1}{2}\|Y\|_2^2 = \frac{4+4+16}{2} = 12$.
   $$\nabla f(X) = A X + b = \begin{pmatrix} 2x_1 + 2x_2 - 6 \\ 2x_1 + 8x_2 - 12 \end{pmatrix}, \qquad \nabla^2 f(X) = A = \begin{pmatrix} 2 & 2 \\ 2 & 8 \end{pmatrix}$$
   Setting $\nabla f(X^*) = 0$: $2x_1 + 2x_2 = 6$ and $2x_1 + 8x_2 = 12 \implies 6x_2 = 6 \implies x_2^* = 1, x_1^* = 2 \implies \mathbf{X^* = (2, 1)^T}$. *(Note $BX^* = (2, 2, 4)^T = Y$, so $f(X^*) = 0$!)*
2. Characteristic polynomial of $A$: $\det(A - \lambda I) = (2-\lambda)(8-\lambda) - 4 = \lambda^2 - 10\lambda + 12 = 0$:
   $$\lambda_{1,2} = \frac{10 \pm \sqrt{100 - 48}}{2} = 5 \pm \sqrt{13} \implies \lambda_1 = 5 - \sqrt{13} \approx 1.3944 > 0,\quad \lambda_2 = 5 + \sqrt{13} \approx 8.6056$$
   Since $\lambda_1 I \preceq \nabla^2 f(X) \preceq \lambda_2 I$, $f$ is **$m$-strongly convex** ($m = 5-\sqrt{13}$) and **$L$-smooth** ($L = 5+\sqrt{13}$).
   - Fixed-step GD converges for all $\tau \in \left(0, \frac{2}{\lambda_2}\right) = \left(0, \frac{2}{5 + \sqrt{13}}\right) \approx (0, 0.2324)$.
   - **Optimal fixed step:** $\tau^* = \frac{2}{\lambda_1 + \lambda_2} = \frac{2}{10} = \mathbf{0.2}$.
   - **Optimal contraction factor:** $\rho(\tau^*) = \frac{\lambda_2 - \lambda_1}{\lambda_2 + \lambda_1} = \frac{2\sqrt{13}}{10} = \frac{\sqrt{13}}{5} \approx \mathbf{0.7211}$.
3. With condition number $\kappa = \frac{\lambda_2}{\lambda_1} \approx 6.17$, standard GD requires $O(\kappa \ln(1/\epsilon))$ steps, whereas **Nesterov Accelerated Gradient** with momentum $\beta = \frac{\sqrt{\lambda_2}-\sqrt{\lambda_1}}{\sqrt{\lambda_2}+\sqrt{\lambda_1}}$ reduces dependence on $\kappa$ to **$O(\sqrt{\kappa}\ln(1/\epsilon))$**! (See [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md).)

---

## Problem 2: Support Vector Machine Dual KKT & Regularized Loss (30 min — ESI ML Style)

Consider 3 training points in $\mathbb{R}^2$:
$x_1 = (0, 0)^T,\ y_1 = -1$; \quad $x_2 = (2, 0)^T,\ y_2 = -1$; \quad $x_3 = (2, 2)^T,\ y_3 = +1$.
1. Write the Hard-Margin **Primal** and **Dual** optimization problems, and compute the $3\times 3$ matrix $Q_{ij} = y_i y_j (x_i^T x_j)$.
2. Solve for optimal $\alpha^*$, $w^*$, $b^*$, and margin width $\frac{2}{\|w^*\|_2}$ using KKT conditions. Verify all primal constraints and complementary slackness!
3. Explain what changes in the Dual if we allow soft-margin slack variables $\xi_i \ge 0$ with penalty $C = 0.25$.

### Solution 2
1. **Primal:** $\min_{w,b} \frac{1}{2}\|w\|_2^2$ s.t. $y_i(w^T x_i + b) \ge 1$.
   **Dual:** $\max_{\alpha \ge 0} \sum_{i=1}^3 \alpha_i - \frac{1}{2}\alpha^T Q \alpha$ s.t. $\sum_{i=1}^3 y_i \alpha_i = 0 \iff \alpha_3 = \alpha_1 + \alpha_2$.
   Inner products $G_{ij} = x_i^T x_j$: row/col 1 is all 0; $x_2^T x_2 = 4, x_2^T x_3 = 4, x_3^T x_3 = 8$. With $y = (-1, -1, +1)^T$:
   $$Q = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 4 & -4 \\ 0 & -4 & 8 \end{pmatrix}$$
2. Substitute $\alpha_3 = \alpha_1 + \alpha_2$ into Dual objective:
   $$L_D(\alpha_1, \alpha_2) = 2(\alpha_1 + \alpha_2) - \frac{1}{2}\big[4\alpha_2^2 - 8\alpha_2(\alpha_1+\alpha_2) + 8(\alpha_1+\alpha_2)^2\big] = 2(\alpha_1 + \alpha_2) - 4\alpha_1^2 - 4\alpha_1\alpha_2 - 2\alpha_2^2$$
   Gradient w.r.t. $(\alpha_1, \alpha_2)$:
   - $\frac{\partial L_D}{\partial \alpha_1} = 2 - 8\alpha_1 - 4\alpha_2 = 0 \implies 4\alpha_1 + 2\alpha_2 = 1$
   - $\frac{\partial L_D}{\partial \alpha_2} = 2 - 4\alpha_1 - 4\alpha_2 = 0 \implies 2\alpha_1 + 2\alpha_2 = 1$
   Subtracting gives $2\alpha_1 = 0 \implies \mathbf{\alpha_1^* = 0,\ \alpha_2^* = 0.5,\ \alpha_3^* = 0.5}$!
   - Weight vector: $w^* = \sum_{i=1}^3 \alpha_i^* y_i x_i = 0 - 0.5(2, 0)^T + 0.5(2, 2)^T = \mathbf{(0, 1)^T}$.
   - Bias via active $x_3$: $b^* = y_3 - (w^*)^T x_3 = 1 - (0\cdot 2 + 1\cdot 2) = \mathbf{-1}$.
   - Hyperplane: **$x_2 - 1 = 0$**, Margin $= \frac{2}{\|w^*\|_2} = \mathbf{2}$.
   - Check KKT & constraints: $x_1: -1(0-1)=+1 \ge 1$; $x_2: -1(0-1)=+1 \ge 1$; $x_3: +1(2-1)=+1 \ge 1$. All satisfied! *(Notice $x_1$ also sits on the margin, though $\alpha_1^*=0$ suffices!)*
3. **Soft Margin ($C = 0.25$):** Dual adds the upper box constraint **$0 \le \alpha_i \le C = 0.25$** (with $\alpha_3 = \alpha_1 + \alpha_2 \le 0.25$). Along any fixed $\alpha_3 = s \in [0, 0.25]$, minimizing $4\alpha_1^2 + 4\alpha_1\alpha_2 + 2\alpha_2^2 = 4(s-\alpha_2)^2 + 4(s-\alpha_2)\alpha_2 + 2\alpha_2^2 = 4s^2 - 4s\alpha_2 + 2\alpha_2^2$ over $\alpha_2 \in [0, s]$ sets $\alpha_2 = s, \alpha_1 = 0$, reducing $L_D$ to $2s - 2s^2$, which increases on $[0, 0.25]$ and peaks at $s = 0.25$. Thus **$\alpha_1^* = 0,\ \alpha_2^* = 0.25,\ \alpha_3^* = 0.25$**, giving $w^* = (0, 0.5)^T$ (margin $2/\|w^*\| = 4$, dual value $L_D^* = 0.375$).
   To find $b^*$ and slacks $\xi_i$: since $\alpha_1^* = 0 < C$, KKT complementary slackness requires $\xi_1 = 0$, forcing $y_1(0 + b^*) = -b^* \ge 1 \implies b^* \le -1$. Meanwhile $x_2$ has $-b^* \ge 1 \implies \xi_2 = 0$, and $x_3$ has $+1(1 + b^*) \ge 1 - \xi_3 \implies \xi_3 = \max(0, -b^*)$. Minimizing $C(\xi_1 + \xi_2 + \xi_3) = 0.25(-b^*)$ subject to $b^* \le -1$ gives **$b^* = -1$**, with **$\xi_1 = \xi_2 = 0$** (on the margin) and **$\xi_3 = 1$** (right on the decision boundary $w^{*T} x_3 + b^* = 0$!), achieving exact Primal $=$ Dual $= \frac{1}{2}(0.25) + 0.25(1) = \mathbf{0.375}$! (See [05_Support_Vector_Machines_KKT_Dual_and_Kernels](../02_Apprentissage_Automatique/05_Support_Vector_Machines_KKT_Dual_and_Kernels.md).)

---

## Problem 3: PCA (ANAD), EM Step (GMM), & AdaBoost Calculation (30 min)

1. **(PCA / ANAD):** Given 4 centered 2D points $X = \begin{pmatrix} 3 & 1 \\ -3 & -1 \\ 1 & 3 \\ -1 & -3 \end{pmatrix}$ (using $1/n$ inertia convention):
   Compute covariance matrix $V = \frac{1}{4} X^T X$, its eigenvalues $\lambda_1, \lambda_2$, principal eigenvectors $v_1, v_2$, and the percentage of variance explained by the first principal axis.
2. **(AdaBoost):** At round $t=1$, 5 points have equal weights $w_i^{(1)} = 0.2$. Weak classifier $h_1$ misclassifies 1 point ($\epsilon_1 = 0.2$). Compute $\alpha_1$, normalization $Z_1$, and updated normalized weights $w_i^{(2)}$.
3. **(GMM / EM):** Given 1D observations $\{1, 2, 5, 6\}$ with $K=2$, $\pi_1=\pi_2=0.5$, $\mu_1=1.5, \mu_2=5.5$, $\sigma_1^2=\sigma_2^2=1$: compute the E-step responsibilities $\gamma_{i1}$ for $x=2$ and M-step mean $\mu_1^{\text{new}}$.

### Solution 3
1. **PCA:** $X^T X = \begin{pmatrix} 20 & 12 \\ 12 & 20 \end{pmatrix} \implies V = \frac{1}{4}X^T X = \begin{pmatrix} 5 & 3 \\ 3 & 5 \end{pmatrix}$.
   $\det(V - \lambda I) = (5-\lambda)^2 - 9 = 0 \implies \mathbf{\lambda_1 = 8,\ \lambda_2 = 2}$.
   - For $\lambda_1 = 8$: $(-3, 3; 3, -3)v_1 = 0 \implies \mathbf{v_1 = \frac{1}{\sqrt{2}}(1, 1)^T}$.
   - For $\lambda_2 = 2$: $(3, 3; 3, 3)v_2 = 0 \implies \mathbf{v_2 = \frac{1}{\sqrt{2}}(-1, 1)^T}$.
   - Variance explained by axis 1: $\frac{8}{8 + 2} = \mathbf{80\%}$.
2. **AdaBoost:** $\alpha_1 = \frac{1}{2}\ln\left(\frac{1 - 0.2}{0.2}\right) = \frac{1}{2}\ln 4 = \mathbf{\ln 2 \approx 0.6931}$.
   Normalization: $Z_1 = 2\sqrt{0.2 \cdot 0.8} = 2\sqrt{0.16} = \mathbf{0.8}$.
   - For the 4 correctly classified points: $w_i^{(2)} = \frac{0.2 \cdot e^{-\ln 2}}{0.8} = \frac{0.2 \cdot 0.5}{0.8} = \mathbf{0.125}$ each ($4 \times 0.125 = 0.5$).
   - For the 1 misclassified point: $w_i^{(2)} = \frac{0.2 \cdot e^{+\ln 2}}{0.8} = \frac{0.2 \cdot 2}{0.8} = \mathbf{0.5}$ (sum $= 1.0$).
3. **GMM / EM:** For $x=2$: likelihood ratio $\frac{\mathcal{N}(2\mid 1.5, 1)}{\mathcal{N}(2\mid 5.5, 1)} = \frac{e^{-0.125}}{e^{-6.125}} = e^{6} \approx 403.43$, so $\gamma_{2,1} = \frac{1}{1 + e^{-6}} \approx \mathbf{0.9975}$ (by symmetry $\gamma_{1,1} \approx 1.0000$, $\gamma_{3,1} \approx 0.0025$, $\gamma_{4,1} \approx 0.0000$).
   Thus $N_1 \approx 2.0000$ and $\mu_1^{\text{new}} \approx \frac{1(1.0) + 2(0.9975) + 5(0.0025) + 6(0)}{2.0} \approx \mathbf{1.5038}$. $\blacksquare$ (See [07_Decision_Trees_Bagging_Random_Forest_and_Boosting](../02_Apprentissage_Automatique/07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md), [08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM](../02_Apprentissage_Automatique/08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md), [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md).)

---

## Problem 4: Bias–Variance Proof, RL Q-Learning & ROC-AUC (30 min — ESI ML)

1. Derive the exact **Bias–Variance–Noise** decomposition for squared loss at a test point $x$ when $y = f(x) + \varepsilon$.
2. **(ESI ML 2025–2026 CF):** Robot at state $(2,2)$ takes `Right`, receives reward $r = -1$, current $Q((2,2), \text{Right}) = 3$, $\max_{a'} Q(s', a') = 4$, $\alpha = 0.5, \gamma = 0.9$. Compute the new Q-value.
3. A binary classifier outputs scores $[0.9, 0.8, 0.4, 0.3, 0.1]$ for true labels $[1, 0, 1, 0, 0]$. Compute exact **ROC-AUC** without sketching!

### Solution 4
1. See full step-by-step algebraic derivation in [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC (2. Exact Proof of Bias–Variance Decomposition (Squared Error))](../02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md#2-exact-proof-of-biasvariance-decomposition-squared-error).
2. $Q_{\text{new}} = (1 - 0.5)\cdot 3 + 0.5\cdot(-1 + 0.9\cdot 4) = 1.5 + 0.5(2.6) = 1.5 + 1.3 = \mathbf{2.8}$. (See [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md).)
3. Using the Wilcoxon–Mann–Whitney formula from [12_Evaluation_Metrics_Loss_Functions_and_Validation](../02_Apprentissage_Automatique/12_Evaluation_Metrics_Loss_Functions_and_Validation.md): $n_+ = 2$ positives (scores $0.9, 0.4$), $n_- = 3$ negatives (scores $0.8, 0.3, 0.1$). Total pairs $= 6$:
   - $0.9$ beats all 3 negatives ($3$ wins).
   - $0.4$ beats $0.3, 0.1$ ($2$ wins, loses to $0.8$).
   - $\widehat{\text{AUC}} = \frac{3 + 2}{6} = \frac{5}{6} \approx \mathbf{0.8333}$. $\blacksquare$

---

## Closed-Book Specialty Recall Drills (Already Verified in Vault)
For a **2h00–3h00** M1–M2 specialty exam, test yourself closed-book on these remaining high-yield proofs already in your notes:
1. **Constrained Optimization & Proximal (`MASD`):** Re-derive Projected GD (`0 < tau < 2m/M^2` vs `0 < tau < 2/M`), Uzawa (`0 < tau < 2m/c^2`), and Elastic Net Forward–Backward soft-thresholding (`2025–2026 CF`) in [01_Convex_Analysis_and_Optimization_Theory](../02_Apprentissage_Automatique/01_Convex_Analysis_and_Optimization_Theory.md) and [03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net](../02_Apprentissage_Automatique/03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md).
2. **GLM & Bayesian Models:** Prove Logistic Hessian $X^T W X \succeq 0$ + Softmax gradient $\hat{y}_k - y_k$ in [04_Logistic_Regression_Softmax_and_GLM](../02_Apprentissage_Automatique/04_Logistic_Regression_Softmax_and_GLM.md); distinguish Dirichlet MAP mode ($\beta_v = \alpha + 1$) vs. posterior predictive mean ($\operatorname{Dir}(1,\dots,1)$ Laplace $+1$) and Cover–Hart $2R^*(1-R^*)$ in [06_Bayesian_Learning_Naive_Bayes_and_kNN](../02_Apprentissage_Automatique/06_Bayesian_Learning_Naive_Bayes_and_kNN.md).
3. **ANAD Multivariate Algebra:** Write Fisher LDA $S_W^{-1}S_B$ vs. $V^{-1}E$ (`Huygens V = E + D`), 1-way ANOVA $F$-test, normed ACP (`inertia = p`, Kaiser $\lambda > 1$, $\cos^2$), and AFC $\chi^2$ metric in [09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD](../02_Apprentissage_Automatique/09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md).
4. **SLT, Deep Learning & Metaheuristics:** Prove $\operatorname{VC}(\text{Hyperplanes in }\mathbb{R}^d) \le d+1$ via Radon in [02_Statistical_Learning_Theory_Bias_Variance_PAC_VC](../02_Apprentissage_Automatique/02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md); derive matrix backprop $\delta^{[\ell]}$, CNN output size/params, and Attention $1/\sqrt{d_k}$ variance in [10_Deep_Learning_Backprop_CNN_RNN_and_Transformers](../02_Apprentissage_Automatique/10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md); contrast SA/Tabu/GA/ACO/NSGA-II in [11_Reinforcement_Learning_and_Metaheuristics](../02_Apprentissage_Automatique/11_Reinforcement_Learning_and_Metaheuristics.md).

> [!TIP]
> **Pre-Submission 3-Minute Sanity Checklist (Épreuve de Spécialité — Coeff 3)**
> - **MASD Optimization:** Did you check Hessian symmetry + Sylvester principal minors ($\Delta_k > 0$), and use the right step bound ($2/M$ unconstrained/convex PGD, $2m/M^2$ strongly convex PGD, $2m/c^2$ Uzawa)?
> - **SVM & KKT:** Did you check $\sum \alpha_i y_i = 0$, $0 \le \alpha_i \le C$, complementary slackness for every point, and sign of $b$ in $y_i(w^T x_i + b) \ge 1 - \xi_i$?
> - **Probabilities & ACP/ANAD:** Do posterior/EM weights sum to $1$, do PCA eigenvalues sum to $\operatorname{tr}(V)$ (or $p$ for normed ACP), and did you avoid train/CV data leakage (fit scaler/PCA/SMOTE inside each training fold only)?
