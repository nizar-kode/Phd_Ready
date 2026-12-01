---
title: Support Vector Machines — Primal, Dual, KKT Conditions, and Kernels
aliases:
  - Support Vector Machines
  - SVM Primal and Dual
  - KKT SVM Proof
  - Kernel Trick
  - Mercer Theorem
tags:
  - machine-learning
  - svm
  - kkt
  - kernels
  - convex-optimization
  - esi-concours
module: ML / MASD
importance: critical
status: complete
---

# Support Vector Machines: Primal, Dual, KKT, and Kernels

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI ML / MASD, 2h00–3h00)**
> SVM is one of the highest-yield topics in ESI AI exams (`2021–2026` ML CI/CF exams every year!). You must know BOTH: (1) how to derive the **Dual QP** from the **Primal QP** using Lagrangian stationarity + **KKT complementary slackness** (including soft-margin $0 \le \alpha_i \le C$ box constraints), and (2) how to solve small 2D/3D SVM instances **by hand** cleanly, plus explain **Mercer's Theorem** and **Hinge Loss equivalence**.

## Prerequisites & Connections
- [Lagrangian Duality, Slater's Condition & KKT](01_Convex_Analysis_and_Optimization_Theory.md)
- [Structural Risk Minimization & Margin Bounds](02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [Log-Loss vs. Hinge Loss](04_Logistic_Regression_Softmax_and_GLM.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Why Maximize the Margin?** Infinitely many lines can separate two linearly separable clusters, but a razor-thin border easily misclassifies slightly noisy test points. Placing the **widest street** ($\text{width} = 2/\|w\|$) between the two classes gives maximum safety buffer!
> - **Support Vectors ($\alpha_i > 0$):** Points sitting well behind the sidewalk have $\alpha_i = 0$ and can be deleted without moving the road! Only points touching the curb or violating the street ($\alpha_i > 0$) determine $w = \sum \alpha_i y_i x_i$.
> - **Kernel Trick:** When points aren't linearly separable in 2D (e.g., nested circles), a valid kernel $K(x,z) = \phi(x)^T \phi(z)$ measures dot products in a higher dimension *without ever paying the cost to compute $\phi(x)$*.

---

## 1. Geometry of Margin Maximization

Given training data $\{(x_i, y_i)\}_{i=1}^n$ with $x_i \in \mathbb{R}^d$ and $y_i \in \{-1, +1\}$, a separating hyperplane is $H = \{x : w^T x + b = 0\}$.
- **Euclidean Distance from $x_i$ to $H$:** $\frac{|w^T x_i + b|}{\|w\|_2}$.
- **Canonical Hyperplane Normalization:** Because $(w, b)$ is scale-invariant, rescale $(w, b)$ so that the closest points to $H$ satisfy $|w^T x_i + b| = 1$, i.e., $y_i(w^T x_i + b) \ge 1\ \forall i$.
- **Geometric Margin:** Total width between positive margin hyperplane $w^T x + b = +1$ and negative margin hyperplane $w^T x + b = -1$ is:
  $$\text{Margin} = \frac{2}{\|w\|_2}$$
  Maximizing $\frac{2}{\|w\|_2}$ is equivalent to minimizing the strictly convex quadratic objective $\frac{1}{2}\|w\|_2^2$.

---

## 2. Hard-Margin & Soft-Margin Primal Formulations

### Hard-Margin Primal (Linearly Separable Case)
$$\min_{w \in \mathbb{R}^d,\, b \in \mathbb{R}} \frac{1}{2}\|w\|_2^2 \qquad \text{s.t.}\quad y_i(w^T x_i + b) \ge 1 \quad \forall i=1,\dots,n$$

### Soft-Margin Primal (Non-Separable / Noisy Case)
Introduce non-negative **slack variables** $\xi_i \ge 0$ measuring margin violation, and regularization penalty $C > 0$:
$$\min_{w,\, b,\, \xi \ge 0} \frac{1}{2}\|w\|_2^2 + C \sum_{i=1}^n \xi_i \qquad \text{s.t.}\quad y_i(w^T x_i + b) \ge 1 - \xi_i,\quad \xi_i \ge 0 \quad \forall i$$
- **Interpretation of $\xi_i$:**
  - $\xi_i = 0$: correctly classified outside or on the margin.
  - $0 < \xi_i < 1$: correctly classified, but inside the margin.
  - $\xi_i = 1$: lies exactly on the decision boundary $w^T x_i + b = 0$.
  - $\xi_i > 1$: **misclassified**!
- **Trade-off of $C$:**
  - Large $C \to \infty$: heavily penalizes errors $\implies$ narrow margin, approaches Hard Margin (low bias, high variance / overfitting).
  - Small $C \to 0$: prioritizes wide margin $\|w\|$ small $\implies$ tolerates violations (higher bias, lower variance).

### Equivalence to Regularized Hinge Loss (Unconstrained ERM View)
From the constraints $\xi_i \ge 1 - y_i(w^T x_i + b)$ and $\xi_i \ge 0$, at the optimum $\xi_i^* = \max\big(0,\, 1 - y_i(w^T x_i + b)\big)$ (the **Hinge Loss**!). Substituting yields:
$$\min_{w,\, b} \frac{1}{2}\|w\|_2^2 + C \sum_{i=1}^n \max\!\big(0,\; 1 - y_i(w^T x_i + b)\big)$$
Dividing by $C n$ gives standard ERM + $L_2$ weight decay with $\lambda = \frac{1}{Cn}$.

---

## 3. Full Lagrangian Derivation of the Dual & KKT Conditions

Write inequality constraints in standard $\le 0$ form: $g_i(w, b, \xi) = 1 - \xi_i - y_i(w^T x_i + b) \le 0$ (multipliers $\alpha_i \ge 0$) and $-\xi_i \le 0$ (multipliers $\mu_i \ge 0$).
$$\mathcal{L}(w, b, \xi, \alpha, \mu) = \frac{1}{2}\|w\|_2^2 + C\sum_{i=1}^n \xi_i + \sum_{i=1}^n \alpha_i \big[1 - \xi_i - y_i(w^T x_i + b)\big] - \sum_{i=1}^n \mu_i \xi_i$$
Because the primal is convex with affine constraints, **Slater's condition holds** whenever feasible $\implies$ **Strong Duality** holds!

### Step 1: KKT Stationarity ($\nabla_{w, b, \xi} \mathcal{L} = 0$)
1. $\nabla_w \mathcal{L} = w - \sum_{i=1}^n \alpha_i y_i x_i = 0 \implies \boxed{w = \sum_{i=1}^n \alpha_i y_i x_i}$
2. $\frac{\partial \mathcal{L}}{\partial b} = -\sum_{i=1}^n \alpha_i y_i = 0 \implies \boxed{\sum_{i=1}^n \alpha_i y_i = 0}$
3. $\frac{\partial \mathcal{L}}{\partial \xi_i} = C - \alpha_i - \mu_i = 0 \implies \alpha_i + \mu_i = C$. Since $\mu_i \ge 0$ and $\alpha_i \ge 0$, this produces the **box constraint** $\boxed{0 \le \alpha_i \le C}$!

### Step 2: Substitute Back to Obtain the Dual Problem
$$\begin{aligned}
\mathcal{L}_D(\alpha) &= \frac{1}{2}\sum_{i,j} \alpha_i \alpha_j y_i y_j (x_i^T x_j) + \sum_{i=1}^n \underbrace{(C - \alpha_i - \mu_i)}_{=\,0}\xi_i + \sum_{i=1}^n \alpha_i - \sum_{i,j} \alpha_i \alpha_j y_i y_j (x_i^T x_j) - b\underbrace{\sum_{i=1}^n \alpha_i y_i}_{=\,0} \\
&= \sum_{i=1}^n \alpha_i - \frac{1}{2}\sum_{i=1}^n \sum_{j=1}^n \alpha_i \alpha_j y_i y_j \,(x_i^T x_j)
\end{aligned}$$
**Soft-Margin Dual Problem** *(Hard-Margin is simply $C = +\infty$, i.e., $\alpha_i \ge 0$)*:
$$\max_{\alpha \in \mathbb{R}^n}\; \sum_{i=1}^n \alpha_i - \frac{1}{2}\sum_{i=1}^n \sum_{j=1}^n \alpha_i \alpha_j y_i y_j (x_i^T x_j) \qquad \text{s.t.}\quad 0 \le \alpha_i \le C\ \forall i,\quad \sum_{i=1}^n \alpha_i y_i = 0$$

### Step 3: KKT Complementary Slackness & Support Vector Classification
At the optimum, complementary slackness requires:
$$\alpha_i \big[y_i(w^T x_i + b) - 1 + \xi_i\big] = 0 \qquad \text{and} \qquad \mu_i \xi_i = (C - \alpha_i)\xi_i = 0$$
This partitions all training points into three exact regimes:
1. **$\alpha_i = 0$ (Non-Support Vectors):** $\mu_i = C > 0 \implies \xi_i = 0 \implies y_i(w^T x_i + b) \ge 1$. Safely outside the margin; zero contribution to $w$.
2. **$0 < \alpha_i < C$ (Free / Margin Support Vectors):** $\mu_i = C - \alpha_i > 0 \implies \xi_i = 0$, and $\alpha_i > 0 \implies y_i(w^T x_i + b) = 1$. These lie **strictly on the margin** and are used to recover $b$:
   $$b = y_i - w^T x_i = y_i - \sum_{j \in SV} \alpha_j y_j K(x_j, x_i)$$
   *(In practice, average $b$ over all $i$ with $0 < \alpha_i < C$ for numerical stability.)*
3. **$\alpha_i = C$ (Bounded Support Vectors):** $\mu_i = 0$, so $\xi_i \ge 0$ and $y_i(w^T x_i + b) = 1 - \xi_i \le 1$ (inside margin or misclassified).

> [!TIP]
> **Geometric Sanity Check for `2CS-SID` SVM Questions**
> Think of $C$ as your budget for slack violations: **non-SVs ($\alpha_i=0$)** stay strictly outside the gutter ($\ge 1$); **free SVs ($0 < \alpha_i < C$)** sit *right on the gutter edge ($=1$)* so they uniquely anchor the hyperplane offset $b$; **bounded SVs ($\alpha_i = C$)** either sit inside the margin ($0 < \xi_i < 1$, correctly classified) or on the wrong side ($\xi_i \ge 1$, misclassified).

---

## 4. The Kernel Trick & Mercer's Theorem

Notice the Dual QP and prediction function $f(x) = \operatorname{sign}\!\big(\sum_{i\in SV} \alpha_i y_i \langle \phi(x_i), \phi(x) \rangle + b\big)$ depend **exclusively on inner products** $\langle \phi(x_i), \phi(x_j) \rangle$!
A **kernel** $K: \mathcal{X} \times \mathcal{X} \to \mathbb{R}$ computes $K(x, z) = \langle \phi(x), \phi(z) \rangle_{\mathcal{H}}$ in an implicit Hilbert space $\mathcal{H}$ without ever forming $\phi(x)$ explicitly.

### Mercer's Theorem (Validity of a Kernel)
A continuous symmetric function $K(x, z)$ is a valid inner-product kernel in some Hilbert space $\mathcal{H}$ **iff** for any finite sample $\{x_1, \dots, x_n\} \subset \mathcal{X}$, the **Gram matrix** $G_{ij} = K(x_i, x_j)$ is **Positive Semi-Definite (PSD)**:
$$\forall c \in \mathbb{R}^n,\quad c^T G c = \sum_{i=1}^n \sum_{j=1}^n c_i c_j K(x_i, x_j) \ge 0$$
*(This also ensures the Dual QP objective $-\frac{1}{2}\alpha^T (y y^T \odot G)\alpha + \mathbf{1}^T \alpha$ is concave $\implies$ global optimum!)*

### Standard Kernels & Explicit Feature Map Proof
| Kernel | Formula $K(x, z)$ | Notes / Feature Map |
| :--- | :--- | :--- |
| **Linear** | $x^T z$ | $\phi(x) = x$ |
| **Polynomial** | $(x^T z + c)^d,\ c \ge 0$ | Dimension $\binom{n + d}{d}$ monomials |
| **RBF / Gaussian** | $\exp(-\gamma \Vert x - z \Vert_2^2),\ \gamma > 0$ | **Infinite-dimensional $\mathcal{H}$!** High $\gamma \implies$ local/overfitting; Low $\gamma \implies$ smooth/underfitting |

*Proof that RBF corresponds to an infinite-dimensional $\phi$ (for 1D, $\gamma=1/2$):*
$$e^{-\frac{1}{2}(x-z)^2} = e^{-x^2/2} e^{-z^2/2} e^{xz} = e^{-x^2/2} e^{-z^2/2} \sum_{k=0}^\infty \frac{x^k z^k}{k!} = \langle \phi(x), \phi(z) \rangle, \quad \phi_k(x) = e^{-x^2/2}\frac{x^k}{\sqrt{k!}}$$

---

## 5. Worked ESI Exam Example (2CS-SID CI 2025–2026 Verified)

**Problem:** Points $A(1,1)\mapsto +1$, $B(2,2)\mapsto +1$, $C(0,0)\mapsto -1$, $D(1,0)\mapsto -1$. Find optimal hard-margin hyperplane $(w, b)$ via Dual KKT.
**Solution:**
1. The closest opposite-class pair is $A(1,1)$ ($+1$) and $D(1,0)$ ($-1$), at Euclidean distance $1$. Solving the KKT system with $A$ and $D$ active ($\alpha_B = \alpha_C = 0$):
   - $\sum_i \alpha_i y_i = \alpha_A - \alpha_D = 0 \implies \alpha_A = \alpha_D = \alpha$.
   - Stationarity: $w = \alpha(1, 1)^T - \alpha(1, 0)^T = (0, \alpha)^T$.
   - Active margin constraints on $A, D$: $y_A(w^T A + b) = \alpha + b = 1$ and $y_D(w^T D + b) = -(0 + b) = 1 \implies b = -1$ and $\alpha = 2$, yielding **$\mathbf{w = (0, 2)^T,\ b = -1}$**.
   - **Verify ALL 4 primal & KKT conditions:**
     - $A(1,1)$: $+1(0\cdot 1 + 2\cdot 1 - 1) = +1 \ge 1$ ($\alpha_A = 2 > 0$, active).
     - $B(2,2)$: $+1(0\cdot 2 + 2\cdot 2 - 1) = +3 \ge 1$ ($\alpha_B = 0$, slackness $0\cdot 2 = 0$).
     - $C(0,0)$: $-1(0 + 0 - 1) = +1 \ge 1$ (also lies on the negative margin with $\alpha_C = 0$; since $\alpha_B = 0$ by complementary slackness on $B$, stationarity gives $w_1 = \alpha_A - \alpha_D$, and $\sum \alpha_i y_i = 0$ gives $\alpha_A - \alpha_D = \alpha_C$; by strict convexity of the primal objective $\frac{1}{2}\|w\|_2^2$, $w^* = (0, 2)^T$ is unique, forcing $\alpha_C = w_1^* = 0$!).
     - $D(1,0)$: $-1(0 + 0 - 1) = +1 \ge 1$ ($\alpha_D = 2 > 0$, active).
   - Optimal hyperplane: **$2x_2 - 1 = 0 \iff x_2 = \frac{1}{2}$**, Margin $= \frac{2}{\|w\|_2} = 1$. All 4 KKT conditions hold! $\blacksquare$
