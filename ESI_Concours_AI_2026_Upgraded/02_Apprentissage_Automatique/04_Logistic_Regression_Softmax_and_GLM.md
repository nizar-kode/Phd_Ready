---
title: Logistic Regression, Softmax Regression, and Generalized Linear Models
aliases:
  - Logistic Regression
  - Softmax Regression
  - Log-Loss
  - IRLS
  - Newton-Raphson Logistic
tags:
  - machine-learning
  - logistic-regression
  - softmax
  - mle
  - convex-optimization
  - esi-concours
module: ML / ANAD / MASD
importance: critical
status: complete
---

# Logistic Regression, Softmax Regression, and GLMs

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI 2CS-SID ML / ANAD, 2h00–3h00)**
> Mme Hamdad's ESI ML course emphasizes **Odds & Odds Ratios**, the **Logit link**, **Bernoulli MLE derivation** of Log-Loss, why there is **no closed-form solution** (requiring Gradient Descent or **Newton–Raphson / IRLS**), **convexity via the Hessian $X^T W X \succeq 0$**, and why **regularization ($L_2$)** prevents weight explosion on linearly separable datasets!

## Prerequisites & Connections
- [Newton's Method & Convexity via Hessian](01_Convex_Analysis_and_Optimization_Theory.md)
- [OLS vs. Regularized Linear Models](03_Linear_Models_OLS_Ridge_Lasso_and_Elastic_Net.md)
- [Logistic Log-Loss vs. SVM Hinge Loss](05_Support_Vector_Machines_KKT_Dual_and_Kernels.md)
- [Cross-Entropy, Calibration & ROC/AUC](12_Evaluation_Metrics_Loss_Functions_and_Validation.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> Why not fit binary $0/1$ labels with Linear Regression? A straight line predicts values outside $[0, 1]$ and gets pulled heavily by extreme points. **Logistic Regression** models the **log-odds** linearly ($\ln\frac{p}{1-p} = w^T x + b$) and wraps it in the **Sigmoid** $\sigma(z)$—yielding a strictly convex Cross-Entropy loss bowl with probabilistic predictions!

---

## 1. Odds, Logit, and Sigmoid Foundation

For binary target $Y \in \{0, 1\}$ with conditional probability $\pi(x) = P(Y = 1 \mid x)$:
- **Odds (*Cote*):** $\Omega(x) = \frac{\pi(x)}{1 - \pi(x)} \in (0, \infty)$.
- **Odds Ratio (*Rapport de cote*):** For $2\times 2$ contingency table $(\pi_{11}, \pi_{12}; \pi_{21}, \pi_{22})$, $\theta = \frac{\Omega_1}{\Omega_2} = \frac{\pi_{11}\pi_{22}}{\pi_{12}\pi_{21}}$ ($\theta = 1 \iff$ independence).
- **Logit Function (Canonical Link for Bernoulli):**
  $$\operatorname{logit}(\pi(x)) = \ln\!\left(\frac{\pi(x)}{1 - \pi(x)}\right) = w^T x + b = \theta^T \tilde{x}$$
  Inverting yields the **Sigmoid (Logistic) Function** $\sigma(z)$:
  $$\pi(x) = \sigma(z) = \frac{1}{1 + e^{-z}} = \frac{e^z}{1 + e^z}, \qquad z = \theta^T \tilde{x}$$

### Sigmoid Derivative Proof
$$\sigma'(z) = \frac{d}{dz}(1 + e^{-z})^{-1} = \frac{e^{-z}}{(1 + e^{-z})^2} = \frac{1}{1 + e^{-z}} \cdot \frac{e^{-z}}{1 + e^{-z}} = \sigma(z)\big(1 - \sigma(z)\big)$$
Also note symmetry: $\sigma(-z) = 1 - \sigma(z)$, and $\sigma'(z) \in (0, 1/4]$ (maximum $1/4$ at $z = 0$).

---

## 2. Bernoulli MLE Derivation of Cross-Entropy Loss

Assume $y^{(i)} \mid x^{(i)} \sim \operatorname{Bernoulli}(p_i)$ independently for $i = 1, \dots, m$, where $p_i = h_\theta(x^{(i)}) = \sigma(\theta^T x^{(i)})$:
$$P(y^{(i)} \mid x^{(i)}; \theta) = p_i^{y^{(i)}} (1 - p_i)^{1 - y^{(i)}}$$
1. **Log-Likelihood:**
   $$\ell(\theta) = \ln \prod_{i=1}^m p_i^{y^{(i)}} (1 - p_i)^{1 - y^{(i)}} = \sum_{i=1}^m \Big[y^{(i)} \ln p_i + (1 - y^{(i)}) \ln(1 - p_i)\Big]$$
2. **Negative Log-Likelihood (Binary Cross-Entropy / Log-Loss):**
   $$J(\theta) = -\frac{1}{m}\ell(\theta) = -\frac{1}{m}\sum_{i=1}^m \Big[y^{(i)} \ln h_\theta(x^{(i)}) + (1 - y^{(i)}) \ln\big(1 - h_\theta(x^{(i)})\big)\Big]$$
   *(Alternative label convention $y^{(i)} \in \{-1, +1\}$: $J(\theta) = \frac{1}{m}\sum_{i=1}^m \ln\big(1 + \exp(-y^{(i)} \theta^T x^{(i)})\big)$!)*

---

## 3. Exact Gradient, Hessian Convexity Proof & Newton–Raphson (IRLS)

### Gradient Derivation
Using $\frac{\partial p_i}{\partial \theta} = p_i(1 - p_i) x^{(i)}$:
$$\begin{aligned}
\nabla_\theta J(\theta) &= -\frac{1}{m}\sum_{i=1}^m \left[\frac{y^{(i)}}{p_i} - \frac{1 - y^{(i)}}{1 - p_i}\right] p_i(1 - p_i) x^{(i)} \\
&= -\frac{1}{m}\sum_{i=1}^m \Big[y^{(i)}(1 - p_i) - (1 - y^{(i)})p_i\Big] x^{(i)} \\
&= \frac{1}{m}\sum_{i=1}^m \big(h_\theta(x^{(i)}) - y^{(i)}\big) x^{(i)} = \frac{1}{m} X^T (p - y)
\end{aligned}$$
where $p = (p_1, \dots, p_m)^T$. Notice there is **no closed-form solution** to $\nabla_\theta J(\theta) = 0$ because $\sigma(\theta^T x)$ is transcendental!

### Hessian Derivation & Convexity Proof
Differentiating $\nabla_\theta J(\theta)$ with respect to $\theta^T$:
$$\nabla^2_\theta J(\theta) = \frac{1}{m}\sum_{i=1}^m p_i(1 - p_i) x^{(i)} (x^{(i)})^T = \frac{1}{m} X^T W X$$
where $W = \operatorname{diag}\big(p_1(1-p_1), \dots, p_m(1-p_m)\big)$.
- Since $p_i \in (0, 1)$, every diagonal entry $w_i = p_i(1 - p_i) > 0$.
- For any vector $v \in \mathbb{R}^{d+1}$:
  $$v^T \left(\frac{1}{m} X^T W X\right) v = \frac{1}{m} (Xv)^T W (Xv) = \frac{1}{m} \sum_{i=1}^m w_i (v^T x^{(i)})^2 \ge 0$$
- Therefore $\nabla^2_\theta J(\theta) \succeq 0$ everywhere $\implies$ **$J(\theta)$ is globally convex** (any stationary point is a global minimum)!
- Moreover, since $w_i \le \frac{1}{4}$, $J(\theta)$ is $L$-smooth with $L \le \frac{1}{4m}\lambda_{\max}(X^T X)$.

### Newton–Raphson / IRLS (Iteratively Reweighted Least Squares)
$$\theta^{(t+1)} = \theta^{(t)} - \left[\nabla^2 J(\theta^{(t)})\right]^{-1} \nabla J(\theta^{(t)}) = \theta^{(t)} - (X^T W^{(t)} X)^{-1} X^T (p^{(t)} - y)$$
Rewriting as a weighted least-squares step: $\theta^{(t+1)} = (X^T W^{(t)} X)^{-1} X^T W^{(t)} z^{(t)}$ where $z^{(t)} = X\theta^{(t)} + (W^{(t)})^{-1}(y - p^{(t)})$.

### Exam Trap: Weight Divergence on Linearly Separable Data
If data is **linearly separable** ($y^{(i)} \theta_*^T x^{(i)} > 0\ \forall i$), scaling $\theta = c\,\theta_*$ as $c \to +\infty$ drives $J(\theta) \to 0$ strictly monotonically! Hence **no finite MLE exists** ($\|\hat{\theta}\| \to \infty$). Adding $L_2$ regularization $J(\theta) + \frac{\lambda}{2}\|\theta\|_2^2$ makes the objective $\lambda$-strongly convex, guaranteeing a unique finite optimum!

---

## 4. Multinomial (Softmax) Logistic Regression ($K$ Classes)

For $K$ mutually exclusive classes $y \in \{1, \dots, K\}$ (one-hot encoded as $y_{ik} \in \{0, 1\}$ with $\sum_{k=1}^K y_{ik} = 1$), let logits be $z_k = w_k^T x + b_k$:
$$P(y = k \mid x; W) = \hat{y}_k = \operatorname{Softmax}(z)_k = \frac{\exp(z_k)}{\sum_{j=1}^K \exp(z_j)}$$
*(Numerical stability trick: subtract $z_{\max} = \max_j z_j$ from every $z_j$ before exponentiating — leaves probabilities identical and prevents overflow!)*

### Cross-Entropy Loss & Exact Gradient Derivation
$$J(W) = -\frac{1}{m}\sum_{i=1}^m \sum_{k=1}^K y_{ik} \ln \hat{y}_{ik}$$
Compute Jacobian of Softmax: $\frac{\partial \hat{y}_c}{\partial z_k} = \hat{y}_c (\delta_{ck} - \hat{y}_k)$.
For a single sample $(x, y)$ with loss $\ell = -\sum_{c=1}^K y_c \ln \hat{y}_c$:
$$\begin{aligned}
\frac{\partial \ell}{\partial z_k} &= -\sum_{c=1}^K \frac{y_c}{\hat{y}_c} \frac{\partial \hat{y}_c}{\partial z_k} = -\sum_{c=1}^K \frac{y_c}{\hat{y}_c} \hat{y}_c (\delta_{ck} - \hat{y}_k) \\
&= -\left(y_k - \hat{y}_k \sum_{c=1}^K y_c\right) = \hat{y}_k - y_k \quad \left(\text{since } \sum_{c=1}^K y_c = 1\right)
\end{aligned}$$
By the chain rule, $\nabla_{w_k} J(W) = \frac{1}{m}\sum_{i=1}^m (\hat{y}_{ik} - y_{ik}) x^{(i)}$!

### Multi-Class Strategies Comparison
| Strategy | Classifiers Trained | Cost / Tie-Breaking | Probability Calibration |
| :--- | :--- | :--- | :--- |
| **Softmax (Multinomial)** | $1$ joint model ($K \cdot d$ params) | Single coupled optimization | Normalized joint distribution $\sum_k p_k = 1$ |
| **One-vs-Rest (OvR)** | $K$ binary models | Fast; imbalanced negative class ($K-1$ vs $1$) | Heuristic score comparison $\arg\max_k s_k(x)$ |
| **One-vs-One (OvO)** | $\frac{K(K-1)}{2}$ binary models | Standard for **SVM** ($O(N^2)$ per pair is smaller!) | Majority vote (ties possible) |
