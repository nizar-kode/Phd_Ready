---
title: Convex Analysis and Optimization Theory for Machine Learning
aliases:
  - Convex Optimization
  - Gradient Descent Convergence
  - KKT Conditions
  - Lagrangian Duality
  - Proximal Gradient
  - Nesterov Accelerated Gradient
tags:
  - machine-learning
  - optimization
  - convex-analysis
  - kkt
  - masd
  - esi-concours
module: MASD / ML
importance: critical
status: complete
---

# Convex Analysis and Optimization Theory for Machine Learning

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI 2CS-SID MASD / ML, 2h00–3h00)**
> ESI's **MASD** module (Pr. H. Haddadou) directly bridges functional convex optimization with ML algorithms (Ridge, Lasso, Elastic Net, Logistic Regression, SVM). Exams routinely ask you to compute Hessian eigenvalues $(\lambda_{\min}, \lambda_{\max})$, prove $m$-strong convexity and $L$-smoothness, derive exact fixed/optimal learning-rate bounds $\tau \in (0, 2/L)$, apply **KKT / Uzawa**, and write **Forward-Backward Proximal** iterations for non-smooth $L_1$ penalties!

## Prerequisites & Connections
- [Ridge, Lasso & Elastic Net Optimization](03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md)
- [Logistic Regression Hessian & Newton-Raphson](04_Logistic_Regression_Softmax_and_GLM.md)
- [SVM Primal-Dual & KKT Proof](05_Support_Vector_Machines_KKT_Dual_and_Kernels.md)
- [SGD, Momentum & Adam in Deep Learning](10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> Think of convex optimization as walking downhill inside a **single bowl**:
> - **Convexity ($\nabla^2 f \succeq 0$)** guarantees there are *no fake local minima*—any flat spot is globally optimal.
> - **Strong Convexity ($\lambda_{\min}(\nabla^2 f) \ge m > 0$)** guarantees the bowl curves steeply enough everywhere that a **unique** minimum exists and Gradient Descent shrinks error geometrically ($O(\rho^k)$).
> - **$L$-Smoothness ($L \equiv M$ in `MASD`, $\lambda_{\max}(\nabla^2 f) \le L$)** limits how sharply the terrain bends, so step size $\tau < 2/L$ (written $2/M$ in ESI `MASD`) never overshoots the opposite wall of the valley!
> - **Constrained Optimization (Projected GD & Uzawa):** When confined inside a fenced set $K$, either take a step and project straight back onto the fence ($\Pi_K$), or let Lagrange multipliers (*dual prices*) push you back inside (**Uzawa**).

---

## 1. Convex Sets, Functions, and Optimality Conditions

### Convexity & Jensen's Inequality
- **Convex Set:** $C \subseteq \mathbb{R}^d$ is convex iff $\forall x, y \in C,\ \forall \lambda \in [0, 1],\ \lambda x + (1-\lambda)y \in C$.
- **Convex Function:** $f: C \to \mathbb{R}$ (with convex $C$) is convex iff:
  $$f(\lambda x + (1-\lambda)y) \le \lambda f(x) + (1-\lambda)f(y) \quad \forall x, y \in C,\ \forall \lambda \in [0, 1]$$
  **Jensen's Inequality (General):** For any convex $f$ and random variable $X$: $f(\mathbb{E}[X]) \le \mathbb{E}[f(X)]$. *(Concave $\log$: $\log \mathbb{E}[X] \ge \mathbb{E}[\log X]$ — core of the [EM Algorithm ELBO proof](08_Clustering_KMeans_Hierarchical_DBSCAN_and_GMM_EM.md)!)*

### First- and Second-Order Characterizations ($f \in \mathcal{C}^1 / \mathcal{C}^2$)
1. **First-order (Tangent Lower Bound):** $f$ is convex $\iff f(y) \ge f(x) + \nabla f(x)^T (y - x)\ \forall x, y$.
2. **Second-order (Hessian PSD):** $f \in \mathcal{C}^2$ is convex $\iff \nabla^2 f(x) \succeq 0$ (all eigenvalues $\lambda_i \ge 0$) $\forall x$.
3. **$m$-Strong Convexity ($m$-Elliptic, $m > 0$):**
   $$f(y) \ge f(x) + \nabla f(x)^T (y - x) + \frac{m}{2} \|y - x\|_2^2 \iff \nabla^2 f(x) \succeq m I_d$$
   *Guarantee:* A strongly convex function is strictly convex and **coercive** ($\lim_{\|x\|\to\infty} f(x) = +\infty$), ensuring a **unique global minimum** $x^*$!
4. **$L$-Smoothness ($L$-Lipschitz Gradient):** $\|\nabla f(x) - \nabla f(y)\|_2 \le L \|x - y\|_2$:
   $$f(y) \le f(x) + \nabla f(x)^T (y - x) + \frac{L}{2} \|y - x\|_2^2 \iff \nabla^2 f(x) \preceq L I_d$$
   Condition number of an $m$-strongly convex, $L$-smooth problem: $\kappa = \frac{L}{m} \ge 1$.

### Subgradients & Subdifferential ($\partial f$) for Non-Smooth Functions
For convex (possibly non-differentiable) $f$, $g \in \mathbb{R}^d$ is a **subgradient** at $x$ if:
$$f(y) \ge f(x) + g^T (y - x) \quad \forall y \in \mathbb{R}^d$$
The **subdifferential** $\partial f(x)$ is the set of all subgradients at $x$.
- **Fermat's Rule:** $x^*$ is a global minimum of convex $f$ **iff** $0 \in \partial f(x^*)$.
- *Example ($L_1$ norm):* For $f(x) = |x|$, $\partial |x| = \{+1\}$ if $x > 0$, $\{-1\}$ if $x < 0$, and $[-1, +1]$ if $x = 0$.

---

## 2. Deterministic & Stochastic First/Second-Order Algorithms

### A. Gradient Descent: $x^{(k+1)} = x^{(k)} - \tau_k \nabla f(x^{(k)})$
Suppose $f$ is convex and $L$-smooth (so $\lambda_{\max}(\nabla^2 f) \le L$):
1. **Descent Lemma:** $f(x^{(k+1)}) \le f(x^{(k)}) - \tau_k \left(1 - \frac{L \tau_k}{2}\right)\|\nabla f(x^{(k)})\|_2^2$.
   - Requires step size **$\tau_k \in \left(0, \frac{2}{L}\right)$** for strict descent & convergence!
2. **Convergence Rate (Convex, $L$-smooth, $\tau = 1/L$):** Sublinear **$O(1/k)$**:
   $$f(x^{(k)}) - f(x^*) \le \frac{L \|x^{(0)} - x^*\|_2^2}{2k}$$
3. **Linear Convergence ($m$-Strongly Convex & $L$-Smooth):**
   - For quadratic $f(x) = \frac{1}{2} x^T A x - b^T x + c$ with spectrum $0 < m = \lambda_1 \le \dots \le \lambda_d = L$:
     $$\text{Optimal Fixed Step:}\quad \tau^* = \frac{2}{\lambda_1 + \lambda_d} = \frac{2}{m + L}$$
     $$\text{Contraction Factor:}\quad \|x^{(k)} - x^*\|_2 \le \left(\frac{\kappa - 1}{\kappa + 1}\right)^k \|x^{(0)} - x^*\|_2, \qquad \kappa = \frac{L}{m}$$
   - Complexity to reach error $\epsilon$: **$O\!\left(\kappa \ln\frac{1}{\epsilon}\right)$** iterations.

### B. Nesterov Accelerated Gradient (NAG — ESI MASD 2025-2026)
$$\begin{aligned}
x^{(k+1)} &= y^{(k)} - \tau \nabla f(y^{(k)}) \\
y^{(k+1)} &= x^{(k+1)} + \beta_{k+1}\left(x^{(k+1)} - x^{(k)}\right)
\end{aligned}$$
- **General Convex ($L$-smooth):** With $\tau = 1/L$ and $\beta_k = \frac{k-1}{k+2}$, achieves **$O(1/k^2)$** optimal rate!
- **$m$-Strongly Convex & $L$-Smooth:** With $\tau = \frac{1}{L}$ and constant momentum $\beta = \frac{\sqrt{L} - \sqrt{m}}{\sqrt{L} + \sqrt{m}} = \frac{\sqrt{\kappa}-1}{\sqrt{\kappa}+1}$:
  $$f(x^{(k)}) - f(x^*) \le O\!\left(\left(1 - \frac{1}{\sqrt{\kappa}}\right)^k\right) \implies O\!\left(\sqrt{\kappa}\ln\frac{1}{\epsilon}\right) \text{ iterations!}$$

### C. Newton's Method & Quasi-Newton (BFGS)
- **Newton's Method:** $x^{(k+1)} = x^{(k)} - [\nabla^2 f(x^{(k)})]^{-1} \nabla f(x^{(k)})$.
  - Achieves **local quadratic convergence** $\|x^{(k+1)} - x^*\| \le C \|x^{(k)} - x^*\|^2$, invariant to affine rescaling ($\kappa$).
  - Drawback: Computing and inverting $d \times d$ Hessian costs $O(d^3)$ per step.
- **BFGS / L-BFGS (Quasi-Newton):** Maintains positive-definite approximation $H_k \approx [\nabla^2 f(x^{(k)})]^{-1}$ via rank-2 secant updates ($H_k \Delta g_k = \Delta x_k$) in $O(d^2)$ (or $O(md)$ for L-BFGS), achieving **superlinear convergence**.

### D. Stochastic Gradient Descent (SGD) & Adaptive Optimizers
For empirical risk $f(\theta) = \frac{1}{N}\sum_{i=1}^N \ell_i(\theta)$:
- **SGD:** Pick random mini-batch $B_k$, $g_k = \frac{1}{|B_k|}\sum_{i\in B_k} \nabla \ell_i(\theta_k)$ is an unbiased estimator $\mathbb{E}[g_k] = \nabla f(\theta_k)$.
  - Variance prevents convergence at constant step $\tau$ (oscillates in $O(\tau \sigma^2)$ ball); requires Robbins–Monro diminishing schedule $\sum \tau_k = \infty, \sum \tau_k^2 < \infty$ (e.g., $\tau_k \propto 1/\sqrt{k}$ gives $O(1/\sqrt{k})$ convex rate, or $\tau_k \propto 1/k$ gives $O(1/k)$ strongly convex rate).
- **Variance-Reduced Stochastic Methods (SVRG / SAGA):** Periodically anchor full gradient or maintain per-sample gradient table to restore **linear convergence** $O((N + \kappa)\ln(1/\epsilon))$.
- **Adam (Adaptive Moment Estimation):** Exponential moving averages of first moment $m_t = \beta_1 m_{t-1} + (1-\beta_1)g_t$ and second moment $v_t = \beta_2 v_{t-1} + (1-\beta_2)g_t^2$, bias-corrected $\hat{m}_t = m_t / (1-\beta_1^t)$, $\hat{v}_t = v_t / (1-\beta_2^t)$, update $\theta_{t+1} = \theta_t - \eta \frac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon}$.

---

## 3. Constrained Optimization: Lagrangian Duality & KKT Conditions

Consider the primal optimization problem:
$$\min_{x \in \mathbb{R}^d} f(x) \qquad \text{s.t.}\quad g_i(x) \le 0\ (i=1\dots p),\quad h_j(x) = 0\ (j=1\dots q)$$

### Lagrangian & Dual Function
$$\mathcal{L}(x, \alpha, \nu) = f(x) + \sum_{i=1}^p \alpha_i g_i(x) + \sum_{j=1}^q \nu_j h_j(x), \qquad \alpha \ge 0$$
The **Lagrange Dual Function** is $q(\alpha, \nu) = \inf_{x \in \mathbb{R}^d} \mathcal{L}(x, \alpha, \nu)$ (always **concave**, even if $f$ is non-convex!).
- **Weak Duality:** Always $d^* = \sup_{\alpha \ge 0, \nu} q(\alpha, \nu) \le p^* = \inf_{x \text{ feas}} f(x)$.
- **Strong Duality ($d^* = p^*$):** Holds for convex problems ($f, g_i$ convex, $h_j$ affine) under **Slater's Condition**: $\exists x_0$ strictly feasible such that $g_i(x_0) < 0$ for all non-affine $g_i$ and $h_j(x_0) = 0$.

### Karush–Kuhn–Tucker (KKT) Conditions
Under differentiability and regularity (LICQ or Slater's condition), $(x^*, \alpha^*, \nu^*)$ is primal-dual optimal iff all four KKT conditions hold:
1. **Stationarity:** $\nabla_x \mathcal{L}(x^*, \alpha^*, \nu^*) = \nabla f(x^*) + \sum_{i=1}^p \alpha_i^* \nabla g_i(x^*) + \sum_{j=1}^q \nu_j^* \nabla h_j(x^*) = 0$.
2. **Primal Feasibility:** $g_i(x^*) \le 0,\quad h_j(x^*) = 0$.
3. **Dual Feasibility:** $\alpha_i^* \ge 0$.
4. **Complementary Slackness (Écarts complémentaires):** $\alpha_i^* \, g_i(x^*) = 0 \quad \forall i = 1,\dots,p$.
   *(Either constraint $g_i$ is active $g_i(x^*)=0$, or its multiplier $\alpha_i^* = 0$!)*

### Algorithmic Methods for Constrained & Non-Smooth Convex Problems (ESI MASD)
*(Notation bridge: French `MASD` polycopiés denote the Lipschitz gradient smoothness constant by **$M$** instead of **$L$**, i.e., $M \equiv L = \lambda_{\max}(\nabla^2 f)$.)*
1. **Projected Gradient Descent (DGFP)** ($\min_{x \in K} f(x)$ for non-empty closed convex $K$):
   $$x^{(k+1)} = \Pi_K\big(x^{(k)} - \tau \nabla f(x^{(k)})\big)$$
   where $\Pi_K(y) = \arg\min_{z \in K} \|z - y\|_2^2$ is the Euclidean projection ($1$-Lipschitz / non-expansive!).
   - *Under $m$-strong convexity ($m$-ellipticity) and $M$-Lipschitz $\nabla f$:* converges linearly to the unique $x^* \in K$ for **$\tau \in \left(0, \frac{2m}{M^2}\right)$**, with optimal fixed step $\tau^* = \frac{m}{M^2}$ achieving contraction factor $\sqrt{1 - \frac{m^2}{M^2}}$.
   - *Under convexity, lower boundedness, and $M$-Lipschitz $\nabla f$:* converges to a global minimum for the wider step-size range **$\tau \in \left(0, \frac{2}{M}\right)$** (both tested in ESI MASD 2025–2026 CF!).
2. **Uzawa Primal-Dual Algorithm** (for $m$-strongly convex $f$ and convex inequality constraints $G(x) \le 0$):
   $$\begin{aligned}
   x^{(k)} &= \arg\min_{x \in \mathbb{R}^d} \mathcal{L}(x, \lambda^{(k)}) \\
   \lambda^{(k+1)} &= \max\!\big(0,\; \lambda^{(k)} + \tau G(x^{(k)})\big)
   \end{aligned}$$
   When $G$ is $c$-Lipschitz (for affine constraints $Ax \le b$, $c = \|A\|_2 = \sqrt{\rho(A^T A)}$) and active gradients $\{\nabla g_j(x^*)\}$ are linearly independent, dual gradient $\nabla q(\lambda) = G(x_\lambda)$ is $\frac{c^2}{m}$-Lipschitz, so Uzawa converges to the saddle point $(x^*, \lambda^*)$ for **$\tau \in \left(0, \frac{2m}{c^2}\right)$**!
3. **Proximal Gradient (Forward-Backward / ISTA):** For $\min_x \phi(x) + h(x)$ where $\phi$ is convex $L$-smooth ($M$-smooth in `MASD`) and $h$ is proper convex closed (possibly non-smooth, like $h(x) = \lambda \|x\|_1$):
   $$x^{(k+1)} = \text{prox}_{\tau h}\big(x^{(k)} - \tau \nabla \phi(x^{(k)})\big), \qquad \text{prox}_{\tau h}(y) = \arg\min_z \left(h(z) + \frac{1}{2\tau}\|z - y\|_2^2\right)$$
   Converges for $\tau \in (0, 2/L)$! For $h(x) = \lambda \|x\|_1$, $\text{prox}_{\tau h}$ is the closed-form **soft-thresholding operator**:
   $$\big(\text{prox}_{\tau \lambda \|\cdot\|_1}(y)\big)_j = \operatorname{sign}(y_j)\max(0,\; |y_j| - \tau \lambda)$$
   *(Intuition: if the gradient step lands in $[-\tau\lambda, +\tau\lambda]$, the smooth pull is weaker than the $L_1$ kink slope $\lambda$ at $0$, so the coordinate snaps **strictly to $0$**; larger coordinates shrink toward $0$ by $\tau\lambda$!)*

> [!TIP]
> **`ESI MASD` Full-Marks Checklist (2021–2026 Finals)**
> 1. **Prove $m$-Strong Convexity / $M$-Smoothness Cleanly:** Compute $\nabla^2 f(x)$. Find its eigenvalues $\lambda_1 \le \dots \le \lambda_d$ (or Sylvester's principal minors $\Delta_k > 0$ to prove positive definiteness!). Then $\nabla^2 f(x) \succeq m I$ with $m = \lambda_{\min}$ and $\|\nabla^2 f(x)\|_2 \le M = \lambda_{\max}$.
> 2. **Prove Existence & Uniqueness:** $f$ continuous + **coercive** ($\lim_{\|x\|\to\infty} f(x) = +\infty$, implied by $m > 0$!) on non-empty closed convex $K$ guarantees existence; strict convexity ($m > 0$) guarantees **uniqueness**.
> 3. **Do NOT Confuse Step Bounds:** Unconstrained GD / Convex Projected GD uses $\tau \in (0, 2/M)$; Strongly Convex Projected GD uses $\tau \in (0, 2m/M^2)$; Uzawa uses $\tau \in (0, 2m/c^2)$.
