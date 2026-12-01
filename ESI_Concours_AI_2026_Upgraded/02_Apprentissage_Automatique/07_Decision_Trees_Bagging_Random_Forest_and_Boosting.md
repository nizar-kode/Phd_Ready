---
title: Decision Trees, Bagging, Random Forests, and Boosting (AdaBoost & GBDT)
aliases:
  - Decision Trees
  - Information Gain
  - Random Forest
  - AdaBoost
  - Gradient Boosting
tags:
  - machine-learning
  - decision-trees
  - ensemble-learning
  - random-forest
  - adaboost
  - gradient-boosting
  - esi-concours
module: ML
importance: critical
status: complete
---

# Decision Trees, Bagging, Random Forests, and Boosting

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI 2CS ML, 2h00–3h00)**
> ESI ML exams consistently test: (1) manual calculation of **Entropy, Information Gain, Gain Ratio (C4.5), and Gini (CART)**, (2) **why Bagging & Random Forest reduce variance** ($\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$) and how **OOB error** works, and (3) **AdaBoost** weight updates and its exact **exponential loss derivation** of $\alpha_t = \frac{1}{2}\ln\!\left(\frac{1-\epsilon_t}{\epsilon_t}\right)$ + **Gradient Boosting**!

## Prerequisites & Connections
- [Bias-Variance Decomposition](02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [Taylor Expansion & Functional Optimization](01_Convex_Analysis_and_Optimization_Theory.md)
- [Cross-Entropy, Gini & Exponential Loss](12_Evaluation_Metrics_Loss_Functions_and_Validation.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Single Tree:** Cuts feature space into orthogonal boxes (low bias, **high variance**—changing 3 training rows can flip the root split!).
> - **Random Forest (`Bagging + Feature Subsampling`):** Trains $B$ noisy trees in **parallel** on bootstrap samples and averages them. Feature subsampling ($m \approx \sqrt{p}$) stops one strong variable from dominating every tree, shrinking correlation $\rho$ so variance collapses while bias stays low! Every tree ignores ~36.8% of data (**OOB**), giving free built-in validation.
> - **Boosting (`AdaBoost / GBDT`):** Trains weak trees **sequentially**: each new tree zooms in on the exact mistakes/residuals the previous ensemble made, steadily crushing **bias**!

---

## 1. Decision Trees: Splitting Criteria & Pruning

Decision trees recursively partition feature space $\mathcal{X}$ into axis-aligned hyperrectangles $R_1, \dots, R_L$ using greedy top-down splitting (learning an optimal binary decision tree is NP-Complete!).

Let $p_k$ be the proportion of class $k \in \{1, \dots, C\}$ in node $S$.

### A. Impurity Measures
1. **Shannon Entropy (ID3 / C4.5):**
   $$H(S) = -\sum_{k=1}^C p_k \log_2 p_k \quad (\text{convention } 0\log_2 0 = 0)$$
   Range: $[0, \log_2 C]$ ($[0, 1]$ for binary). Strictly concave!
2. **Gini Impurity (CART Classification):** Probability of misclassifying a random sample if labeled randomly according to node class distribution:
   $$G(S) = \sum_{k=1}^C p_k(1 - p_k) = 1 - \sum_{k=1}^C p_k^2$$
   Range: $[0, 1 - 1/C]$ ($[0, 0.5]$ for binary). Note: $G(S)$ is the 2nd-order Taylor approximation of $\frac{\ln 2}{2} H(S)$ around uniform/pure nodes and avoids $\log$ computations.
3. **Regression Variance / MSE Reduction (CART Regression):** Predict leaf mean $\hat{y}_S = \frac{1}{|S|}\sum_{i\in S} y_i$:
   $$\operatorname{Var}(S) = \frac{1}{|S|}\sum_{i \in S} (y_i - \hat{y}_S)^2$$

### B. Information Gain (ID3) vs. Gain Ratio (C4.5)
Splitting $S$ on attribute $A$ into children $\{S_v\}_{v \in \operatorname{Val}(A)}$ yields weighted reduction:
$$IG(S, A) = H(S) - \sum_{v \in \operatorname{Val}(A)} \frac{|S_v|}{|S|} H(S_v)$$
- **Why $IG$ is non-negative:** By **Jensen's inequality** on strictly concave $H(\cdot)$, $IG(S, A) \ge 0$ always (equality iff $A$ and $Y$ are statistically independent)!
- **Bias of ID3:** Information Gain strictly favors attributes with **many distinct values** (e.g., `Patient_ID` gives $H(S_v) = 0 \implies IG = H(S)$, pure memorization!).
- **C4.5 Fix — Gain Ratio:** Normalize by the intrinsic **Split Information** of the partition:
  $$\operatorname{SplitInfo}(S, A) = -\sum_{v \in \operatorname{Val}(A)} \frac{|S_v|}{|S|} \log_2 \frac{|S_v|}{|S|}, \qquad \operatorname{GainRatio}(S, A) = \frac{IG(S, A)}{\operatorname{SplitInfo}(S, A)}$$
- **Continuous Features:** Sort unique values of $X_j$, evaluate candidate midpoints $t = \frac{x_{(i)} + x_{(i+1)}}{2}$ where class label changes (Fayyad–Irani theorem), and pick $t^*$ maximizing $IG$ or Gini reduction.
- **Chi-Square ($\chi^2$ / CHAID):** Statistical independence test $\chi^2 = \sum \frac{(O - E)^2}{E}$ across contingency counts of $(A, Y)$, merging non-significant branches and picking the split with lowest $p$-value (handles multi-way categorical splits natively).

### C. Cost-Complexity Pruning (CART Post-Pruning)
Grow maximal tree $T_0$, then minimize penalized risk over subtrees $T \preceq T_0$:
$$R_\alpha(T) = R(T) + \alpha |T|$$
where $R(T)$ is total training misclassification/MSE cost and $|T|$ is the number of terminal leaves. Increasing $\alpha$ yields a nested sequence of optimal pruned subtrees selected via cross-validation.

---

## 2. Bagging & Random Forests (Variance Reduction Proof)

Single unpruned trees have **low bias, very high variance**.

### Variance Reduction Theorem (Bootstrap Aggregating)
Suppose we generate $B$ identically distributed trees $\hat{f}_1(x), \dots, \hat{f}_B(x)$ via bootstrap sampling, each with variance $\operatorname{Var}(\hat{f}_b(x)) = \sigma^2$ and **pairwise correlation** $\operatorname{Corr}(\hat{f}_b(x), \hat{f}_{b'}(x)) = \rho \in [0, 1]$ ($b \ne b'$).
For the bagged average $\hat{f}_{\text{bag}}(x) = \frac{1}{B}\sum_{b=1}^B \hat{f}_b(x)$:
$$\begin{aligned}
\operatorname{Var}\!\left(\frac{1}{B}\sum_{b=1}^B \hat{f}_b(x)\right) &= \frac{1}{B^2}\left[\sum_{b=1}^B \operatorname{Var}(\hat{f}_b) + \sum_{b \ne b'} \operatorname{Cov}(\hat{f}_b, \hat{f}_{b'})\right] \\
&= \frac{1}{B^2}\left[B\sigma^2 + B(B-1)\rho\sigma^2\right] = \boxed{\rho\,\sigma^2 + \frac{1 - \rho}{B}\,\sigma^2}
\end{aligned}$$
- As $B \to \infty$, the second term vanishes, leaving irreducible floor **$\rho \sigma^2$**.
- **Random Forest Innovation (Breiman, 2001):** At every split, consider only a random subset of **$m$ features** (typically $m = \lfloor \sqrt{d} \rfloor$ for classification, $m = \lfloor d/3 \rfloor$ for regression). This **decorrelates the trees** ($\downarrow \rho$) without substantially increasing individual tree bias!
- **Out-Of-Bag (OOB) Error:** Each bootstrap sample of size $n$ draws with replacement, leaving fraction $(1 - 1/n)^n \approx e^{-1} \approx 36.8\%$ of samples unused ("OOB") per tree. Predicting each sample $x_i$ using *only* the $\approx 0.368 B$ trees that omitted $x_i$ yields an unbiased validation error estimate with zero extra split!

---

## 3. AdaBoost: Exponential Loss Derivation & Training Bound

Given training data $\{(x_i, y_i)\}_{i=1}^n$ with $y_i \in \{-1, +1\}$, AdaBoost builds an additive ensemble $F_T(x) = \sum_{t=1}^T \alpha_t h_t(x)$, predicting $\operatorname{sign}(F_T(x))$, by **forward stagewise additive modeling** minimizing the **Exponential Loss**:
$$L(F) = \sum_{i=1}^n \exp\!\big(-y_i F(x_i)\big)$$

### Exact Derivation at Round $t$
Suppose we already have $F_{t-1}(x)$ and want to add $\alpha_t h_t(x)$ ($h_t(x) \in \{-1, +1\}$, $\alpha_t > 0$):
$$\min_{\alpha_t > 0,\, h_t} \sum_{i=1}^n \underbrace{\exp\!\big(-y_i F_{t-1}(x_i)\big)}_{w_i^{(t)}} \exp\!\big(-\alpha_t y_i h_t(x_i)\big)$$
Split sums over correctly classified ($y_i h_t(x_i) = +1$) and misclassified ($y_i h_t(x_i) = -1$) points:
$$\begin{aligned}
\sum_{i=1}^n w_i^{(t)} e^{-\alpha_t y_i h_t(x_i)} &= e^{-\alpha_t} \sum_{y_i = h_t(x_i)} w_i^{(t)} + e^{\alpha_t} \sum_{y_i \ne h_t(x_i)} w_i^{(t)} \\
&= \left(e^{\alpha_t} - e^{-\alpha_t}\right)\sum_{i=1}^n w_i^{(t)} \mathbb{1}[y_i \ne h_t(x_i)] + e^{-\alpha_t}\sum_{i=1}^n w_i^{(t)}
\end{aligned}$$
1. **Optimal Weak Learner $h_t$:** For any $\alpha_t > 0$, minimizing over $h_t$ selects $h_t$ minimizing weighted classification error:
   $$\epsilon_t = \frac{\sum_{i=1}^n w_i^{(t)} \mathbb{1}[y_i \ne h_t(x_i)]}{\sum_{i=1}^n w_i^{(t)}}$$
2. **Optimal Weight $\alpha_t$:** Differentiate $(e^{\alpha_t} - e^{-\alpha_t})\epsilon_t + e^{-\alpha_t}$ w.r.t. $\alpha_t$ and set to $0$:
   $$(e^{\alpha_t} + e^{-\alpha_t})\epsilon_t - e^{-\alpha_t} = 0 \implies e^{2\alpha_t} \epsilon_t = 1 - \epsilon_t \implies \boxed{\alpha_t = \frac{1}{2}\ln\!\left(\frac{1 - \epsilon_t}{\epsilon_t}\right)}$$
3. **Weight Update Rule:** $w_i^{(t+1)} = w_i^{(t)} \exp\!\big(-\alpha_t y_i h_t(x_i)\big)$ (normalized by $Z_t = \sum_i w_i^{(t+1)}$).
   *(Note: $Z_t = 2\sqrt{\epsilon_t(1-\epsilon_t)}$ when weights are normalized at step $t$!)*

### Exponential Training Error Decay Theorem
Since $\mathbb{1}[y_i \ne \operatorname{sign}(F_T(x_i))] \le \exp(-y_i F_T(x_i))$ and $w_i^{(T+1)} = \frac{1}{n} \prod_{t=1}^T e^{-\alpha_t y_i h_t(x_i)} / Z_t$:
$$\text{Training Error} \le \prod_{t=1}^T Z_t = \prod_{t=1}^T 2\sqrt{\epsilon_t(1 - \epsilon_t)} = \prod_{t=1}^T \sqrt{1 - 4\gamma_t^2} \le \exp\!\left(-2\sum_{t=1}^T \gamma_t^2\right)$$
where $\gamma_t = \frac{1}{2} - \epsilon_t > 0$ is the weak learner's edge over random guessing!

---

## 4. Gradient Boosting (GBDT) & XGBoost

Unlike AdaBoost (locked to exponential loss), **Gradient Boosting** (Friedman, 2001) performs **gradient descent in function space** for any differentiable loss $\ell(y, F(x))$:
1. Initialize $F_0(x) = \arg\min_c \sum_{i=1}^n \ell(y_i, c)$.
2. For $t = 1, \dots, T$:
   - Compute **pseudo-residuals** (negative functional gradient):
     $$r_{it} = -\left[\frac{\partial \ell(y_i, F(x_i))}{\partial F(x_i)}\right]_{F = F_{t-1}}$$
     *(For MSE $\frac{1}{2}(y_i - F)^2$, $r_{it} = y_i - F_{t-1}(x_i)$ — literal residual!)*
   - Fit regression tree $h_t(x)$ to $\{(x_i, r_{it})\}_{i=1}^n$.
   - Line search optimal leaf values / step $\gamma_{jt}$ and update $F_t(x) = F_{t-1}(x) + \nu \cdot h_t(x)$ (learning rate / shrinkage $\nu \in (0, 1]$).

### XGBoost Second-Order Taylor Objective
At step $t$, approximate loss around $F_{t-1}(x_i)$ using gradient $g_i = \partial_{F} \ell(y_i, F_{t-1})$ and Hessian $h_i = \partial^2_F \ell(y_i, F_{t-1})$ plus tree complexity $\Omega(f_t) = \gamma T + \frac{\lambda}{2}\sum_{j=1}^T w_j^2$:
$$\tilde{\mathcal{L}}^{(t)} \approx \sum_{j=1}^T \left[\left(\sum_{i \in I_j} g_i\right) w_j + \frac{1}{2}\left(\sum_{i \in I_j} h_i + \lambda\right) w_j^2\right] + \gamma T$$
Setting $\frac{\partial \tilde{\mathcal{L}}^{(t)}}{\partial w_j} = 0$ gives closed-form leaf weights and split gain:
$$w_j^* = -\frac{G_j}{H_j + \lambda}, \qquad \text{Gain} = \frac{1}{2}\left[\frac{G_L^2}{H_L + \lambda} + \frac{G_R^2}{H_R + \lambda} - \frac{(G_L + G_R)^2}{H_L + H_R + \lambda}\right] - \gamma$$
*(Where $G_j = \sum_{i \in I_j} g_i$ and $H_j = \sum_{i \in I_j} h_i$.)*
