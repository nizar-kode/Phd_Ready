---
title: Statistical Learning Theory — Bias-Variance, PAC Learning, and VC-Dimension
aliases:
  - Bias-Variance Decomposition
  - VC Dimension
  - PAC Learning
  - Empirical Risk Minimization
  - Statistical Learning Theory
tags:
  - machine-learning
  - statistical-learning-theory
  - bias-variance
  - vc-dimension
  - pac-learning
  - esi-concours
module: ML / MASD
importance: critical
status: complete
---

# Statistical Learning Theory: Bias-Variance, PAC Learning, and VC-Dimension

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI 2CS ML / MASD, 2h00–3h00)**
> Written AI PhD exams love proving *why* models generalize or overfit. You should be able to derive the **Bias–Variance–Noise decomposition** line-by-line from $\mathbb{E}[(y - \hat{f}(x))^2]$, explain **Empirical vs. Structural Risk Minimization (ERM vs. SRM)**, compute the **VC-dimension** of simple hypothesis classes (thresholds, intervals, hyperplanes), and state **Hoeffding / PAC sample complexity bounds**.

## Prerequisites & Connections
- [Convex ERM Optimization](01_Convex_Analysis_and_Optimization_Theory.md)
- [Regularization as Bias-Variance Trade-off](03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md)
- [SVM Margin & Structural Risk Minimization](05_Support_Vector_Machines_KKT_Dual_and_Kernels.md)
- [Bagging Reduces Variance / Boosting Reduces Bias](07_Decision_Trees_Bagging_Random_Forest_and_Boosting.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Bias vs. Variance:** Imagine shooting arrows at a bullseye. **High Bias** = consistently hitting the wrong spot (model too simple / underfitting). **High Variance** = shots scattered wildly around the target whenever the training set changes slightly (model too flexible / overfitting).
> - **ERM vs. SRM:** Just fitting training data well (*ERM*) encourages memorizing noise. *Structural Risk Minimization* adds a simplicity penalty so generalization holds on unseen test points.
> - **VC Dimension:** Measures the largest number of points a model family can separate under *every* possible binary labeling—like a visual gauge of memorization power!

---

## 1. Empirical Risk vs. True Risk (ERM Framework)

Given unknown joint distribution $\mathcal{D}$ over $\mathcal{X} \times \mathcal{Y}$, i.i.d. training sample $S = \{(x_i, y_i)\}_{i=1}^m \sim \mathcal{D}^m$, hypothesis space $\mathcal{H}$, and loss $\ell(\hat{y}, y)$:
- **True (Expected / Generalization) Risk:** $R(h) = \mathbb{E}_{(x, y)\sim \mathcal{D}}[\ell(h(x), y)]$.
- **Empirical Risk:** $\hat{R}_S(h) = \frac{1}{m} \sum_{i=1}^m \ell(h(x_i), y_i)$.
- **Empirical Risk Minimization (ERM):** $\hat{h}_S = \arg\min_{h \in \mathcal{H}} \hat{R}_S(h)$.
- **Structural Risk Minimization (SRM — Vapnik):** Minimize penalized upper bound balancing empirical fit and model capacity:
  $$\min_{h \in \mathcal{H}_k}\; \hat{R}_S(h) + \Omega(\text{complexity}(\mathcal{H}_k))$$
- **Approximation vs. Estimation Error Decomposition:** Let $h^* = \arg\min_{h \text{ measurable}} R(h)$ (Bayes optimal) and $h_{\mathcal{H}} = \arg\min_{h \in \mathcal{H}} R(h)$:
  $$R(\hat{h}_S) - R(h^*) = \underbrace{\big(R(h_{\mathcal{H}}) - R(h^*)\big)}_{\text{Approximation Error (Bias)}} + \underbrace{\big(R(\hat{h}_S) - R(h_{\mathcal{H}})\big)}_{\text{Estimation Error (Variance)}}$$

---

## 2. Exact Proof of Bias–Variance Decomposition (Squared Error)

Assume $y = f(x) + \varepsilon$ where $\mathbb{E}[\varepsilon] = 0$, $\operatorname{Var}(\varepsilon) = \sigma_\varepsilon^2$, and $\varepsilon$ is independent of training set $S$. Let $\hat{f}_S(x)$ be the predictor trained on random $S \sim \mathcal{D}^m$, with mean prediction $\bar{f}(x) = \mathbb{E}_S[\hat{f}_S(x)]$.

**Theorem:** At any fixed test point $x$:
$$\mathbb{E}_{S, \varepsilon}\!\left[\big(y - \hat{f}_S(x)\big)^2\right] = \underbrace{\big(f(x) - \bar{f}(x)\big)^2}_{\text{Bias}^2[\hat{f}(x)]} + \underbrace{\mathbb{E}_S\!\left[\big(\hat{f}_S(x) - \bar{f}(x)\big)^2\right]}_{\operatorname{Var}_S[\hat{f}(x)]} + \underbrace{\sigma_\varepsilon^2}_{\text{Irreducible Noise}}$$

**Algebraic Proof:**
1. First expand $y - \hat{f}_S = (f - \hat{f}_S) + \varepsilon$:
   $$\mathbb{E}_{S,\varepsilon}[(f - \hat{f}_S + \varepsilon)^2] = \mathbb{E}_S[(f - \hat{f}_S)^2] + 2\,\mathbb{E}_{S,\varepsilon}[(f - \hat{f}_S)\varepsilon] + \mathbb{E}_\varepsilon[\varepsilon^2]$$
   Because $\varepsilon$ is independent of $S$ and $\mathbb{E}[\varepsilon] = 0$, the cross term vanishes: $2\,\mathbb{E}_S[f - \hat{f}_S]\,\mathbb{E}[\varepsilon] = 0$, and $\mathbb{E}[\varepsilon^2] = \sigma_\varepsilon^2$.
2. Now add and subtract $\bar{f}(x) = \mathbb{E}_S[\hat{f}_S(x)]$:
   $$\begin{aligned}
   \mathbb{E}_S[(f - \hat{f}_S)^2] &= \mathbb{E}_S\big[((f - \bar{f}) + (\bar{f} - \hat{f}_S))^2\big] \\
   &= (f - \bar{f})^2 + \mathbb{E}_S[(\hat{f}_S - \bar{f})^2] + 2(f - \bar{f})\,\underbrace{\mathbb{E}_S[\bar{f} - \hat{f}_S]}_{=\,\bar{f} - \bar{f} = 0}
   \end{aligned}$$
3. Combining (1) and (2) completes the proof. $\blacksquare$

### Model Complexity Regimes
- **Underfitting (High Bias, Low Variance):** Oversimplified $\mathcal{H}$ (e.g., linear fit on quadratic data, large $\lambda$ in Ridge, large $k$ in $k$-NN).
- **Overfitting (Low Bias, High Variance):** Overly expressive $\mathcal{H}$ memorizing $S$ (e.g., unpruned Decision Tree, small $\lambda$, $1$-NN).

---

## 3. Concentration Inequalities & Finite PAC Learning

### Hoeffding's Inequality
Let $Z_1, \dots, Z_m$ be independent random variables with $Z_i \in [a_i, b_i]$ almost surely. Then for any $\epsilon > 0$:
$$\Pr\!\left[\left|\frac{1}{m}\sum_{i=1}^m Z_i - \mathbb{E}\!\left[\frac{1}{m}\sum_{i=1}^m Z_i\right]\right| \ge \epsilon\right] \le 2 \exp\!\left(\frac{-2 m^2 \epsilon^2}{\sum_{i=1}^m (b_i - a_i)^2}\right)$$
For 0-1 loss $Z_i = \mathbb{1}[h(x_i) \ne y_i] \in [0, 1]$, $\Pr[|R(h) - \hat{R}_S(h)| \ge \epsilon] \le 2 e^{-2m\epsilon^2}$.

### PAC (Probably Approximately Correct) Learning — Finite $\mathcal{H}$
A concept class is $(\epsilon, \delta)$-PAC learnable if with probability $\ge 1 - \delta$ over $S \sim \mathcal{D}^m$, the learner outputs $\hat{h}$ with $R(\hat{h}) - \min_{h\in\mathcal{H}} R(h) \le \epsilon$.
1. **Realizable Case ($\exists h^* \in \mathcal{H}$ with $R(h^*) = 0$, consistent learner $\hat{R}_S(\hat{h}) = 0$):**
   Every bad $h \in \mathcal{H}$ with $R(h) > \epsilon$ has $\Pr[\hat{R}_S(h) = 0] < (1-\epsilon)^m \le e^{-m\epsilon}$.
   By **Union Bound** over $|\mathcal{H}|$ hypotheses:
   $$\Pr[\exists h \in \mathcal{H}: R(h) > \epsilon \land \hat{R}_S(h) = 0] \le |\mathcal{H}| e^{-m\epsilon} \le \delta \implies m \ge \frac{1}{\epsilon}\left(\ln|\mathcal{H}| + \ln\frac{1}{\delta}\right)$$
2. **Agnostic Case (General $\mathcal{H}$, Union Bound + Hoeffding):**
   With probability $\ge 1 - \delta$, simultaneously for **all** $h \in \mathcal{H}$:
   $$|R(h) - \hat{R}_S(h)| \le \sqrt{\frac{\ln|\mathcal{H}| + \ln(2/\delta)}{2m}} \implies m \ge \frac{2}{\epsilon^2}\left(\ln|\mathcal{H}| + \ln\frac{2}{\delta}\right)$$
   *(Note: $R(\hat{h}_S) - R(h_{\mathcal{H}}) \le 2\sup_{h\in\mathcal{H}}|R(h)-\hat{R}_S(h)|$, giving the factor $2/\epsilon^2$.)*

---

## 4. VC-Dimension, Sauer–Shelah Lemma & Infinite $\mathcal{H}$

When $\mathcal{H}$ is infinite (e.g., linear classifiers in $\mathbb{R}^d$), $\ln|\mathcal{H}| = \infty$! We measure effective capacity via **shattering**.

### Growth Function & VC-Dimension
- **Dichotomies:** $\Pi_{\mathcal{H}}(m) = \max_{|S|=m} |\{(h(x_1),\dots,h(x_m)) : h \in \mathcal{H}\}| \le 2^m$.
- **Shattering (Pulvérisation):** Set $S$ of size $m$ is **shattered** by $\mathcal{H}$ if $\mathcal{H}$ realizes **all $2^m$** possible binary labelings of $S$.
- **VC-Dimension $\operatorname{VC}(\mathcal{H})$ (Vapnik–Chervonenkis):** The size of the **largest** finite set $S$ shattered by $\mathcal{H}$ ($\infty$ if arbitrarily large sets can be shattered).
  - *Exam Warning:* To prove $\operatorname{VC}(\mathcal{H}) = k$, you MUST prove BOTH:
    1. $\exists$ **one** configuration of $k$ points shattered by $\mathcal{H}$ ($\operatorname{VC} \ge k$), AND
    2. **no** set of $k+1$ points can be shattered ($\operatorname{VC} < k+1$).

### Classic VC-Dimension Benchmarks
| Hypothesis Class $\mathcal{H}$ | $\operatorname{VC}(\mathcal{H})$ | Proof Intuition |
| :--- | :--- | :--- |
| Thresholds on $\mathbb{R}$ ($x \ge \theta$) | $1$ | Can shatter $1$ point; for any $2$ points $x_1 < x_2$, $(+, -)$ is impossible since $x_1 \ge \theta \implies x_2 \ge \theta$ |
| Closed intervals $[a, b]$ on $\mathbb{R}$ | $2$ | 2 points shattered; 3 points $x_1 < x_2 < x_3$ cannot realize $(+, -, +)$ |
| Axis-aligned rectangles in $\mathbb{R}^2$ | $4$ | 4 extreme diamond points shattered; out of 5 points, interior point forces $+,-,+,-$ contradiction |
| Linear hyperplanes in $\mathbb{R}^d$ ($\operatorname{sign}(w^T x + b)$) | **$d + 1$** | $d+1$ affine-independent points (e.g., $0, e_1, \dots, e_d$) shattered via solving $W \cdot X = y$; any $d+2$ points are affinely dependent (Radon's Theorem!) |

### Radon's Theorem Proof that $\operatorname{VC}(\text{Hyperplanes in }\mathbb{R}^d) \le d + 1$
Given any $d+2$ points $x_1,\dots,x_{d+2} \in \mathbb{R}^d$, form augmented vectors $\tilde{x}_i = (x_i, 1)^T \in \mathbb{R}^{d+1}$. Since $d+2 > d+1$, they are linearly dependent: $\exists \alpha_1, \dots, \alpha_{d+2}$ not all zero with $\sum \alpha_i \tilde{x}_i = 0$.
Partition indices into $I^+ = \{i : \alpha_i > 0\}$ and $I^- = \{i : \alpha_i < 0\}$. Then $\sum_{i \in I^+} \alpha_i = \sum_{j \in I^-} (-\alpha_j) = A > 0$ and:
$$\sum_{i \in I^+} \frac{\alpha_i}{A} x_i = \sum_{j \in I^-} \frac{-\alpha_j}{A} x_j$$
So the **convex hulls** $\operatorname{conv}(I^+)$ and $\operatorname{conv}(I^-)$ intersect! Hence no hyperplane can separate $I^+$ from $I^-$ (label $+1$ on $I^+$, $-1$ on $I^-$ is impossible). $\blacksquare$

### Sauer–Shelah Lemma & VC Generalization Bound
- **Sauer–Shelah Lemma:** If $\operatorname{VC}(\mathcal{H}) = d_{\text{VC}} < \infty$, then for all $m \ge d_{\text{VC}}$:
  $$\Pi_{\mathcal{H}}(m) \le \sum_{i=0}^{d_{\text{VC}}} \binom{m}{i} \le \left(\frac{e m}{d_{\text{VC}}}\right)^{d_{\text{VC}}}$$
  *(Capacity transitions from exponential $2^m$ to **polynomial** $O(m^{d_{\text{VC}}})$!)*
- **Vapnik–Chervonenkis Generalization Bound:** With probability $\ge 1 - \delta$ over $S \sim \mathcal{D}^m$, for all $h \in \mathcal{H}$:
  $$R(h) \le \hat{R}_S(h) + \sqrt{\frac{8\, d_{\text{VC}} \ln\!\left(\frac{2 e m}{d_{\text{VC}}}\right) + 8\ln(4/\delta)}{m}}$$
  Sample complexity for $(\epsilon, \delta)$-PAC agnostic learning: $m = \Theta\!\left(\frac{d_{\text{VC}} + \ln(1/\delta)}{\epsilon^2}\right)$.

### No Free Lunch Theorem (Wolpert — Referenced in ESI ML 2025-2026 Exam!)
Averaged uniformly over all possible target distributions / labeling functions on $\mathcal{X}$, **no universal learning algorithm outperforms random guessing** (every inductive bias helps on some distributions and hurts on others). Thus, domain assumptions / structural priors (smoothness, sparsity, large margin) are strictly necessary for learning!
