---
title: Linear Models — OLS, Ridge (L2), Lasso (L1), and Elastic Net
aliases:
  - Linear Regression
  - Ordinary Least Squares
  - Ridge Regression
  - Lasso Regression
  - Elastic Net
tags:
  - machine-learning
  - linear-regression
  - regularization
  - ridge
  - lasso
  - esi-concours
module: ML / ANAD / MASD
importance: critical
status: complete
---

# Linear Models: OLS, Ridge ($L_2$), Lasso ($L_1$), and Elastic Net

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI ML / ANAD / MASD, 2h00–3h00)**
> Linear regression spans three ESI courses simultaneously: scalar/ANOVA derivations in **ANAD**, empirical modeling in **ML**, and closed-form / proximal gradient proofs in **MASD**. Expect exact Normal Equation matrix calculus, scalar OLS hand calculations, Ridge vs. Lasso **Bayesian MAP equivalence**, and Elastic Net optimization via **Forward–Backward proximal splitting**.

## Prerequisites & Connections
- [Hessian Convexity, Subgradients & Proximal ISTA](01_Convex_Analysis_and_Optimization_Theory.md)
- [Bias-Variance Trade-off via Regularization](02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [Generalized Linear Models & Logistic Regression](04_Logistic_Regression_Softmax_and_GLM.md)
- [ANOVA & Multiple Regression in ANAD](09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **OLS** drops a straight hyperplane cleanly through data by orthogonal projection, **but** blows up when features are correlated ($X^T X$ nearly singular!).
> - **Ridge ($L_2$)** shrinks all weights smoothly by adding $+\lambda I$ to the diagonal of $X^T X$, making inversion rock-solid (circular constraint ball $\sum w_j^2 \le t$ rarely hits coordinate axes).
> - **Lasso ($L_1$)** uses a **diamond** ball $\sum |w_j| \le t$: as error contours expand, they strike the sharp corners on the axes first, **setting irrelevant feature weights strictly to $0$** (embedded feature selection!).

---

## 1. Ordinary Least Squares (OLS) — Matrix & Scalar Derivations

Given dataset $\{(x^{(i)}, y^{(i)})\}_{i=1}^m$ with $x^{(i)} \in \mathbb{R}^d$, augmented design matrix $X \in \mathbb{R}^{m \times (d+1)}$ (first column $1$s for intercept), parameter vector $\theta \in \mathbb{R}^{d+1}$, and target $y \in \mathbb{R}^m$:
$$J_{\text{OLS}}(\theta) = \frac{1}{2m}\|X\theta - y\|_2^2 = \frac{1}{2m}\left(\theta^T X^T X \theta - 2 y^T X \theta + y^T y\right)$$

### Matrix Calculus Derivation of Normal Equations
1. **Gradient:** $\nabla_\theta J_{\text{OLS}}(\theta) = \frac{1}{m}\left(X^T X \theta - X^T y\right) = \frac{1}{m} X^T(X\theta - y)$.
2. **Hessian:** $\nabla^2_\theta J_{\text{OLS}}(\theta) = \frac{1}{m} X^T X \succeq 0$ (always PSD $\implies$ globally convex!).
   - Strictly convex ($\succ 0$) **iff** $\operatorname{rank}(X) = d+1$ (no exact multicollinearity).
3. **Normal Equation (Closed Form):** Setting $\nabla_\theta J_{\text{OLS}}(\theta) = 0$:
   $$(X^T X)\hat{\theta}_{\text{OLS}} = X^T y \implies \hat{\theta}_{\text{OLS}} = (X^T X)^{-1} X^T y = X^+ y$$
   where $X^+ = (X^T X)^{-1}X^T$ (or via SVD $X = U \Sigma V^T \implies X^+ = V \Sigma^+ U^T$) is the Moore–Penrose pseudoinverse!
4. **Geometric Projection:** $\hat{y} = X \hat{\theta}_{\text{OLS}} = P_{\operatorname{col}(X)} y$ is the **orthogonal projection** of $y$ onto $\operatorname{col}(X)$, so residual vector $e = y - \hat{y} \perp \operatorname{col}(X)$ ($X^T e = 0$).
5. **Gauss–Markov Theorem:** Under zero-mean, uncorrelated, homoscedastic errors ($\mathbb{E}[\varepsilon]=0, \operatorname{Cov}(\varepsilon) = \sigma^2 I$), $\hat{\theta}_{\text{OLS}}$ is the **BLUE** (Best Linear Unbiased Estimator): minimum variance among all linear unbiased estimators, with $\operatorname{Cov}(\hat{\theta}_{\text{OLS}}) = \sigma^2 (X^T X)^{-1}$.

### Simple Scalar OLS Formulas & ANOVA Decomposition ($d=1$, $\hat{y} = ax + b$)
Setting $\frac{\partial J}{\partial b} = 0$ and $\frac{\partial J}{\partial a} = 0$:
$$a = \frac{S_{xy}}{S_{xx}} = \frac{\sum_{i=1}^m (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^m (x_i - \bar{x})^2}, \qquad b = \bar{y} - a \bar{x}$$
- **Sum of Squares Identity (Orthogonality $e \perp (\hat{y} - \bar{y}\mathbf{1})$):**
  $$\underbrace{\sum_{i=1}^m (y_i - \bar{y})^2}_{SST = S_{yy}} = \underbrace{\sum_{i=1}^m (\hat{y}_i - \bar{y})^2}_{SSR} + \underbrace{\sum_{i=1}^m (y_i - \hat{y}_i)^2}_{SSE}$$
- **Pearson $r$ & Coefficient of Determination $R^2$:**
  $$r = \frac{S_{xy}}{\sqrt{S_{xx} S_{yy}}}, \qquad R^2 = \frac{SSR}{SST} = 1 - \frac{SSE}{SST} \quad (\text{equals } r^2 \text{ in simple OLS})$$
- **Adjusted $R^2$ (for multiple regression):** $R^2_{\text{adj}} = 1 - (1 - R^2)\frac{m-1}{m - d - 1}$ (penalizes adding irrelevant features).
- **Unbiased Residual Variance Estimator:** $\hat{\sigma}^2 = \frac{SSE}{m - d - 1}$ ($m-2$ in simple OLS).

---

## 2. Ridge Regression ($L_2$ Regularization)

*(Note: Never regularize the intercept $\theta_0$! Center $X$ and $y$, or apply penalty matrix $\Lambda = \operatorname{diag}(0, \lambda, \dots, \lambda)$.)*
$$J_{\text{Ridge}}(w) = \frac{1}{2}\|Xw - y\|_2^2 + \frac{\lambda}{2}\|w\|_2^2, \qquad \lambda > 0$$

### Closed-Form Solution & Eigenvalue Conditioning
1. **Gradient & Hessian:**
   $$\nabla J_{\text{Ridge}}(w) = (X^T X + \lambda I_d) w - X^T y, \qquad \nabla^2 J_{\text{Ridge}}(w) = X^T X + \lambda I_d \succeq \lambda I_d \succ 0$$
2. **Closed Form (Always Unique & Invertible!):**
   $$\hat{w}_{\text{Ridge}} = (X^T X + \lambda I_d)^{-1} X^T y$$
   Even when $X^T X$ is singular ($d > m$ or collinear columns), adding $\lambda > 0$ shifts every eigenvalue $\sigma_j^2 \mapsto \sigma_j^2 + \lambda > 0$!
3. **SVD Shrinkage Effect:** With SVD $X = U \Sigma V^T$:
   $$\hat{y}_{\text{Ridge}} = X \hat{w}_{\text{Ridge}} = \sum_{j=1}^r \frac{\sigma_j^2}{\sigma_j^2 + \lambda}\, u_j (u_j^T y)$$
   Directions with small singular values $\sigma_j$ (high variance!) are shrunk strongly toward $0$, trading small bias for large variance reduction.
4. **MASD Convergence Rate:** Largest eigenvalue $L = \lambda_{\max}(X^T X) + \lambda$, smallest $m = \lambda_{\min}(X^T X) + \lambda$. Optimal fixed GD step: $\tau^* = \frac{2}{\lambda_1 + \lambda_d + 2\lambda}$.

### Bayesian MAP Equivalence (Gaussian Prior)
Assume Gaussian likelihood $y \mid X, w \sim \mathcal{N}(Xw, \sigma^2 I_m)$ and zero-mean isotropic **Gaussian prior** $w \sim \mathcal{N}(0, \tau^2 I_d)$:
$$\begin{aligned}
\hat{w}_{\text{MAP}} &= \arg\max_w \big[\ln p(y \mid X, w) + \ln p(w)\big] \\
&= \arg\min_w \left[\frac{1}{2\sigma^2}\|Xw - y\|_2^2 + \frac{1}{2\tau^2}\|w\|_2^2\right]
\end{aligned}$$
Multiplying by $\sigma^2$ recovers **exact Ridge objective** with $\lambda = \frac{\sigma^2}{\tau^2}$!

---

## 3. Lasso Regression ($L_1$ Regularization) & Sparsity

$$J_{\text{Lasso}}(w) = \frac{1}{2}\|Xw - y\|_2^2 + \lambda \|w\|_1, \qquad \|w\|_1 = \sum_{j=1}^d |w_j|$$

### Why $L_1$ Produces Sparse Solutions ($w_j = 0$) whereas $L_2$ Does Not
1. **Geometric Interpretation:** Equivalent constrained form $\min \|Xw - y\|_2^2 \text{ s.t. } \|w\|_p^p \le t$. For $p=1$, the feasible ball is a **cross-polytope (diamond)** with sharp corners on the coordinate axes; elliptical MSE level sets generically strike a corner where $w_j = 0$. For $p=2$, the sphere is smooth everywhere.
2. **Subgradient KKT Proof (Orthonormal Design $X^T X = I$):**
   By Fermat's rule, $0 \in -X^T(y - Xw) + \lambda \partial \|w\|_1 = w - X^T y + \lambda \partial \|w\|_1$. Let $z_j = (X^T y)_j = \hat{w}^{\text{OLS}}_j$:
   - If $w_j > 0$: $w_j - z_j + \lambda = 0 \implies w_j = z_j - \lambda$ (valid iff $z_j > \lambda$).
   - If $w_j < 0$: $w_j - z_j - \lambda = 0 \implies w_j = z_j + \lambda$ (valid iff $z_j < -\lambda$).
   - If $w_j = 0$: $0 - z_j + \lambda s = 0$ for some $s \in [-1, 1] \iff |z_j| \le \lambda$.
   Hence exact **Soft-Thresholding**:
   $$\hat{w}^{\text{Lasso}}_j = S_\lambda(z_j) = \operatorname{sign}(z_j)\max(0,\; |z_j| - \lambda)$$
   *(By contrast, Ridge gives $\frac{z_j}{1+\lambda}$, which is never exactly $0$ unless $z_j = 0$!)*

### Bayesian MAP Equivalence (Laplace Prior)
Assume i.i.d. **Laplace prior** $p(w_j) = \frac{1}{2b}\exp\!\left(-\frac{|w_j|}{b}\right)$:
$$-\ln p(y \mid X, w) - \ln p(w) = \frac{1}{2\sigma^2}\|Xw - y\|_2^2 + \frac{1}{b}\|w\|_1 + \text{const} \implies \lambda = \frac{\sigma^2}{b}$$

---

## 4. Elastic Net & Proximal Optimization (ESI MASD 2025-2026)

$$J_{\text{EN}}(w) = \underbrace{\frac{1}{2}\|Xw - y\|_2^2 + \frac{\beta_2}{2}\|w\|_2^2}_{\phi(w)\text{ — differentiable, } L\text{-smooth, } \beta_2\text{-strongly convex}} + \underbrace{\beta_1 \|w\|_1}_{h(w)\text{ — convex, non-smooth}}$$
- **Why Elastic Net:** Combines Lasso's sparsity with Ridge's **grouping effect** on correlated predictors ($d > m$ where Lasso selects at most $m$ features, whereas $\beta_2 > 0$ guarantees strict convexity and uniqueness!).
- **Optimization via Forward–Backward Proximal Gradient (ISTA):**
  Because $\phi$ is $\mathcal{C}^2$ with $\nabla \phi(w) = (X^T X + \beta_2 I)w - X^T y$ and $L = \lambda_{\max}(X^T X) + \beta_2$, for any step $\tau \in (0, 2/L)$:
  $$\begin{aligned}
  z^{(k)} &= w^{(k)} - \tau\big[(X^T X + \beta_2 I)w^{(k)} - X^T y\big] \\
  w^{(k+1)}_j &= \operatorname{sign}\big(z^{(k)}_j\big)\max\!\big(0,\; |z^{(k)}_j| - \tau \beta_1\big), \quad j = 1,\dots,d
  \end{aligned}$$
  *(Exact solution template from ESI 2CS-SID MASD Final Exam 2025–2026!)*
