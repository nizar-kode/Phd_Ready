---
title: Dimensionality Reduction — PCA, SVD, Fisher LDA, and Factorial Analysis (ANAD)
aliases:
  - PCA
  - ACP
  - SVD
  - Linear Discriminant Analysis
  - Correspondence Analysis AFC
  - Feature Selection
tags:
  - machine-learning
  - dimensionality-reduction
  - pca
  - svd
  - lda
  - anad
  - esi-concours
module: ANAD / ML
importance: critical
status: complete
---

# Dimensionality Reduction: PCA, SVD, LDA, and Factorial Analysis

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI 2CS-SID ANAD / ML, 2h00–3h00)**
> In ESI's **ANAD** and **ML** exams, PCA (ACP) is never just "compute eigenvalues." You must understand the **Rayleigh quotient variance-maximization proof**, **minimum reconstruction error proof**, **SVD equivalence**, **normalized vs. unnormalized ACP** (Kaiser criterion, $\cos^2$, correlation circle), **Fisher's LDA** ($D^{-1} E u = \lambda u$), and **Correspondence Analysis (AFC / ACM)** via $\chi^2$ distance!

## Prerequisites & Connections
- [Lagrange Multipliers & Spectral Theorem](01_Convex_Analysis_and_Optimization_Theory.md)
- [Curse of Dimensionality & Mahalanobis Distance](06_Bayesian_Learning_Naive_Bayes_and_kNN.md)
- [Huygens Inertia Decomposition](08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model (`ANAD` Unifying View)**
> - **PCA (`ACP` — Unsupervised):** Rotates axes to point along directions of **maximum spread (variance)** so projecting onto top $k$ axes keeps the sharpest possible shadow of the point cloud! Always use **normed ACP** (correlation matrix $R$, total inertia $= p$) when features have mixed units; keep axes with $\lambda > 1$ (Kaiser) or cumulative inertia $\ge 80\%$.
> - **Fisher LDA (`AFD` — Supervised):** Finds axes that **push class centers apart** ($u^T E u$) while **squashing within-class scatter** ($u^T V u$), solved by eigenvalues of $V^{-1} E$ (or symmetric $E V^{-1}$ / $D^{-1} E$).
> - **Correspondence Analysis (`AFC` / `AFCM`):** Applies weighted PCA to contingency tables using the $\chi^2$ distance so row and column profiles share one joint factorial map!

---

## 1. Principal Component Analysis (PCA / ACP) — Two Equivalent Proofs

Let centered data matrix be $X \in \mathbb{R}^{n \times d}$ (each column has mean $0$; for **normed ACP**, also divide each column by $\sigma_j$, so $X^T X / (n-1)$ is the **correlation matrix** $R$ instead of covariance $\Sigma$!).
Sample covariance matrix (symmetric PSD):
$$\Sigma = \frac{1}{n - 1} X^T X \in \mathbb{R}^{d \times d}$$
*(In French ANAD tradition with uniform weights $D_p = \frac{1}{n}I_n$, $V = \frac{1}{n}X^T X$; scaling by $\frac{1}{n}$ vs $\frac{1}{n-1}$ gives identical eigenvectors and identical explained variance ratios!)*

### Proof A: Maximum Projected Variance (Rayleigh Quotient)
Find unit vector $v_1 \in \mathbb{R}^d$ ($\|v_1\|_2 = 1$) maximizing variance of projected points $z_i = v_1^T x_i$:
$$\max_{v_1 \in \mathbb{R}^d}\; v_1^T \Sigma v_1 \qquad \text{s.t.}\quad v_1^T v_1 = 1$$
Form Lagrangian $\mathcal{L}(v_1, \lambda) = v_1^T \Sigma v_1 - \lambda(v_1^T v_1 - 1)$:
$$\nabla_{v_1} \mathcal{L} = 2\Sigma v_1 - 2\lambda v_1 = 0 \implies \boxed{\Sigma v_1 = \lambda v_1}$$
Multiplying on the left by $v_1^T$ gives $v_1^T \Sigma v_1 = \lambda v_1^T v_1 = \lambda$. Thus, the maximum variance equals the **largest eigenvalue $\lambda_1$**, achieved by its unit eigenvector $v_1$!
For the $k$-th axis $v_k$ constrained by $v_k^T v_k = 1$ and $v_k \perp v_1,\dots,v_{k-1}$: by the **Spectral Theorem** for real symmetric $\Sigma$, the eigenvectors $\{v_1, \dots, v_d\}$ form an orthonormal basis with $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d \ge 0$. $\blacksquare$

### Proof B: Minimum Reconstruction Error (Eckart–Young View)
Projecting $x_i$ onto an orthonormal $k$-subspace $W_k \in \mathbb{R}^{d \times k}$ ($W_k^T W_k = I_k$) reconstructs $\hat{x}_i = W_k W_k^T x_i$:
$$\sum_{i=1}^n \|x_i - W_k W_k^T x_i\|_2^2 = \operatorname{tr}(X^T X) - \operatorname{tr}(W_k^T X^T X W_k) = (n-1)\!\left(\sum_{j=1}^d \lambda_j - \operatorname{tr}(W_k^T \Sigma W_k)\right)$$
Maximizing $\operatorname{tr}(W_k^T \Sigma W_k)$ selects the top-$k$ eigenvectors $W_k = [v_1 \dots v_k]$, achieving minimum reconstruction error equal to **sum of discarded eigenvalues**:
$$\text{Min Reconstruction MSE} = \frac{n-1}{n}\sum_{j=k+1}^d \lambda_j$$

### SVD Equivalence ($X = U \Sigma_{\text{svd}} V^T$)
Compute Thin SVD of centered $X \in \mathbb{R}^{n \times d}$: $X = U S V^T$ ($U^T U = I_r, V^T V = I_r$, singular values $s_1 \ge \dots \ge s_r > 0$). Then:
$$\frac{1}{n-1} X^T X = V \left(\frac{S^2}{n-1}\right) V^T$$
- Right singular vectors $V$ = principal directions (eigenvectors of $\Sigma$)!
- Eigenvalues $\lambda_j = \frac{s_j^2}{n-1}$!
- Principal component scores: $Z = X V = U S$ (complexity $O(\min(n d^2, d n^2))$, numerically far more stable than explicitly forming $X^T X$!).

### ANAD Interpretation Metrics (ESI Exam Essentials)
- **Explained Variance Ratio (*Taux d'inertie*):** $\frac{\lambda_k}{\sum_{j=1}^d \lambda_j}$.
- **How to Spot Normed ACP Immediately (`ANAD 2021–2026`):** Total inertia equals exact number of variables ($\sum \lambda_j = \operatorname{tr}(R) = d$) and every variable sits *inside or on the unit correlation circle*!
- **Quality of Representation ($\cos^2$):** For individual $i$ on axis $k$, $\cos^2(i, k) = \frac{z_{ik}^2}{\|x_i\|_2^2}$; for variable $j$ in normed ACP, coordinate on correlation circle is $\operatorname{corr}(X_j, Z_k) = \sqrt{\lambda_k} v_{jk}$ (only interpret angles/proximities between variables whose $\cos^2$ sum on plane $(1,2)$ is close to $1$, near the unit circle!).
- **Kaiser Criterion (Normed ACP):** Keep axes with $\lambda_k > 1$ (since average eigenvalue of correlation matrix $R$ is $\frac{\operatorname{tr}(R)}{d} = 1$, $\lambda_k > 1$ explains more variance than a single original variable), alongside elbow/scree plot and $\ge 80\%$ cumulative inertia.
- **Individual vs. Variable Duality (`V` vs. `W`):** $V = \frac{1}{n}X^T X$ ($d\times d$) and $W = \frac{1}{n}X X^T$ ($n\times n$) share the exact same non-zero eigenvalues $\lambda_k$, and eigenvectors transform via $u_k = \frac{1}{\sqrt{n\lambda_k}} X v_k$!

---

## 2. Fisher's Linear Discriminant Analysis (LDA / Analyse Discriminante)

Unlike PCA (unsupervised, maximizes total variance), **LDA** is **supervised** ($y_i \in \{1, \dots, C\}$): find projection directions $w$ maximizing **between-class separation** relative to **within-class scatter**.

### Huygens Decomposition & Rayleigh Quotient
Let overall mean be $g$, class-$c$ mean be $g_c$ with $n_c$ samples ($n = \sum n_c$):
- **Between-Class Scatter ($S_B$ / $E$):** $S_B = \sum_{c=1}^C n_c (g_c - g)(g_c - g)^T$ ($\operatorname{rank}(S_B) \le C - 1$).
- **Within-Class Scatter ($S_W$ / $D$):** $S_W = \sum_{c=1}^C \sum_{x_i \in I_c} (x_i - g_c)(x_i - g_c)^T$.
- **Huygens Theorem:** $S_T = S_B + S_W$ ($V = E + D$).

### Exact Generalized Eigenvalue Derivation
Maximize the **Fisher Criterion**:
$$J(w) = \frac{w^T S_B w}{w^T S_W w}$$
Notice $J(w)$ is scale-invariant ($J(cw) = J(w)$). Fix denominator $w^T S_W w = 1$ and form Lagrangian $\mathcal{L}(w, \lambda) = w^T S_B w - \lambda(w^T S_W w - 1)$:
$$2 S_B w - 2 \lambda S_W w = 0 \implies \boxed{S_W^{-1} S_B\, w = \lambda\, w}$$
- **ANAD / AFD Equivalent Form:** Because $S_T = S_W + S_B$ ($V = D + E$), maximizing the *correlation ratio* $\eta^2(w) = \frac{w^T E w}{w^T V w}$ yields $V^{-1} E w = \mu w$ with identical eigenvectors and $\mu = \frac{\lambda}{1+\lambda} \in [0, 1)$.
- At most $C - 1$ non-zero eigenvalues exist (for binary $C=2$, $w \propto S_W^{-1}(g_1 - g_2)$ directly!).
- **Gaussian Generative Equivalence:** Under equal class covariances $\Sigma_c = \Sigma$ and Gaussian class conditionals $x \mid y=c \sim \mathcal{N}(\mu_c, \Sigma)$, the Bayes log-posterior decision boundary is **linear** and yields the exact same $S_W^{-1}(\mu_1 - \mu_2)$ direction (Quadratic Discriminant Analysis QDA arises when $\Sigma_c$ differs across classes).

### 1-Way ANOVA $F$-Test & OLS Significance Test (ANAD Syllabus)
Under Huygens decomposition $SC_{\text{total}} = SC_{\text{inter}} + SC_{\text{intra}}$ across $K$ groups ($n = \sum_{k=1}^K n_k$):
$$F_{\text{obs}} = \frac{SC_{\text{inter}} / (K - 1)}{SC_{\text{intra}} / (n - K)} \sim F_{K-1,\, n-K} \quad (\text{under } H_0: \mu_1 = \dots = \mu_K)$$
Similarly, for simple linear regression significance ($H_0: \beta_1 = 0$), $F_{\text{obs}} = (n-2)\frac{SSR}{SSE} = (n-2)\frac{R^2}{1 - R^2} \sim F_{1,\, n-2}$.

---

## 3. Correspondence Analysis (AFC & ACM — ESI ANAD Core)

Used for **qualitative / categorical variables** (unlike quantitative ACP!):
- **AFC (Analyse Factorielle des Correspondances):** Analyzes an $I \times J$ **contingency table** $K = [k_{ij}]$ with total $k_{..}$, frequency matrix $F = K / k_{..}$, row weights $f_{i\cdot} = \sum_j f_{ij}$ ($D_n = \operatorname{diag}(f_{i\cdot})$), and column weights $f_{\cdot j} = \sum_i f_{ij}$ ($D_p = \operatorname{diag}(f_{\cdot j})$).
- **Row & Column Profiles:** $X_L = D_n^{-1} F$ and $X_C = D_p^{-1} F^T$.
- **$\chi^2$ Metric (Distributional Equivalence):** Distance between row profiles $i$ and $i'$ is weighted by inverse column marginals:
  $$d_{\chi^2}^2(i, i') = \sum_{j=1}^J \frac{1}{f_{\cdot j}}\left(\frac{f_{ij}}{f_{i\cdot}} - \frac{f_{i'j}}{f_{i'\cdot}}\right)^2$$
  Total inertia equals $\frac{\chi^2}{k_{..}} = \sum_{i,j} \frac{(f_{ij} - f_{i\cdot} f_{\cdot j})^2}{f_{i\cdot} f_{\cdot j}}$ (measures departure from independence!).
- **Dual ACP & Transition (Barycentric) Relations:** Row factors $F_\alpha$ and column factors $G_\alpha$ satisfy $G_\alpha(j) = \frac{1}{\sqrt{\lambda_\alpha}} \sum_i \frac{f_{ij}}{f_{\cdot j}} F_\alpha(i)$.
- **ACM (Multiple Correspondence Analysis):** Applies AFC to the $n \times Q$ **Complete Disjunctive Table** $Z$ (one-hot binary indicators of $p$ categorical variables) or Burt matrix $B = Z^T Z$.

---

## 4. Non-Linear Manifold Methods & Feature Selection

- **Kernel PCA:** Runs PCA in RKHS $\mathcal{H}$ by centering the kernel matrix $\tilde{K} = H K H$ ($H = I - \frac{1}{n}\mathbf{1}\mathbf{1}^T$) and solving $\tilde{K} \alpha_k = \mu_k \alpha_k$ (with $\mu_k = n\lambda_k$, normalized by $\|\alpha_k\|_2 = \frac{1}{\sqrt{\mu_k}}$ so $\|v_k\|_{\mathcal{H}} = 1$) — captures curved manifolds without computing $\phi(x)$.
- **t-SNE:** Models pairwise Gaussian similarities $p_{ij}$ in high-D and heavy-tailed Student-$t$ ($\nu=1$) similarities $q_{ij}$ in 2D/3D, minimizing asymmetric $\operatorname{KL}(P \| Q)$ to preserve local neighborhoods (crowding-problem fix).
- **Feature Selection Taxonomy (ESI ML 2025–2026 Exam!):**
  - *Filter:* Independent of learner (Pearson correlation, Mutual Information, $\chi^2$, Fisher Score) — fast, ignores feature interactions.
  - *Wrapper:* Uses downstream classifier CV score to search subsets (Forward/Backward Selection, RFE) — accurate, expensive & prone to overfitting.
  - *Embedded:* Selection built into training objective (**Lasso $L_1$**, **Decision Tree / RF feature importance**).

---

## 5. Recommender Systems & Regularized Matrix Factorization (SVD View)

Given a sparse user–item rating matrix $R \in \mathbb{R}^{n_u \times n_i}$ with observed entries $(u, i) \in \Omega$:
- **Low-Rank Latent Factor Model:** Factorize $R \approx P Q^T$ where user embedding $p_u \in \mathbb{R}^k$ and item embedding $q_i \in \mathbb{R}^k$ predict $\hat{r}_{ui} = p_u^T q_i$ (or $\mu + b_u + b_i + p_u^T q_i$ with biases).
- **Regularized Objective (Alternating Least Squares / SGD):**
  $$\min_{P, Q} \sum_{(u, i) \in \Omega} \left(r_{ui} - p_u^T q_i\right)^2 + \lambda \left(\sum_{u=1}^{n_u} \|p_u\|_2^2 + \sum_{i=1}^{n_i} \|q_i\|_2^2\right)$$
  *(Classical SVD requires dense matrices; optimizing only over observed $\Omega$ avoids imputing missing ratings as zeros and handles the **cold-start** problem via side features or content-based priors.)*
- **Evaluation:** Measured via [RMSE](12_Evaluation_Metrics_Loss_Functions_and_Validation.md) $\sqrt{\frac{1}{|R_{\text{test}}|} \sum_{(u,i) \in R_{\text{test}}} (r_{ui} - \hat{r}_{ui})^2}$ or ranking metrics ($\text{Precision}@K$, NDCG).
