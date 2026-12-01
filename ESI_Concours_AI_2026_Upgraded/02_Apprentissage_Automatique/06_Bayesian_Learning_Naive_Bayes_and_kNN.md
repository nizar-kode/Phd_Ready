---
title: Bayesian Learning, Naive Bayes, and k-Nearest Neighbors
aliases:
  - Naive Bayes
  - Bayes Optimal Classifier
  - k-NN
  - Cover-Hart Theorem
  - Distance Metrics
tags:
  - machine-learning
  - naive-bayes
  - knn
  - bayesian-learning
  - distance-metrics
  - esi-concours
module: ML / ANAD
importance: high
status: complete
---

# Bayesian Learning, Naive Bayes, and k-Nearest Neighbors

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI 2CS ML, 2h00–3h00)**
> Beyond basic definitions, doctoral exams test: (1) **Bayes Optimal Decision Rule** minimizing expected 0–1 loss, (2) **MLE/MAP derivations** and **Laplace smoothing** in Naive Bayes, (3) **when Gaussian Naive Bayes collapses to a linear vs. quadratic boundary (LDA/QDA)**, and (4) **Cover–Hart asymptotic error bound** for 1-NN ($R^* \le R_{1\text{-NN}} \le 2R^*$), **Mahalanobis distance**, and the **Curse of Dimensionality**.

## Prerequisites & Connections
- [Bayes Error & Bias-Variance](02_Statistical_Learning_Theory_Bias_Variance_PAC_VC.md)
- [Discriminative Logistic Regression vs. Generative Naive Bayes](04_Logistic_Regression_Softmax_and_GLM.md)
- [LDA & Curse of Dimensionality](09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Naive Bayes ("Conditional Independence Bet"):** Estimating a full joint table $P(x_1, \dots, x_d \mid y)$ needs exponentially many samples. Assuming features are independent *given the class $y$* collapses the joint probability into a simple product $\prod_j P(x_j \mid y)$—fast, interpretable, and surprisingly accurate with **Laplace smoothing ($+1$)** to stop any unseen feature from multiplying the whole score to zero!
> - **$k$-NN ("Show Me Your Neighbors"):** Lazy learner (zero training cost, $O(n d)$ query cost). Fails in high dimension $d$ because every point sits on the outer shell and nearest vs. farthest distances become nearly identical (*Curse of Dimensionality*).

---

## 1. Bayes Decision Theory & Generative vs. Discriminative

Under 0–1 loss $L(\hat{y}, y) = \mathbb{1}[\hat{y} \ne y]$, the expected risk at $x$ of predicting class $c$ is $1 - P(Y = c \mid x)$.
Therefore, the **Bayes Optimal Classifier** minimizing true risk $R(h)$ is the **MAP (Maximum A Posteriori)** rule:
$$h^*(x) = \arg\max_{c \in \mathcal{Y}} P(Y = c \mid X = x) = \arg\max_{c \in \mathcal{Y}} P(X = x \mid Y = c) P(Y = c)$$
with irreducible **Bayes Error Rate**:
$$R^* = \mathbb{E}_X\!\left[1 - \max_{c \in \mathcal{Y}} P(Y = c \mid X)\right]$$
- **Generative Models** (Naive Bayes, LDA, QDA, GMM): Model $P(X \mid Y)$ and $P(Y)$, then invert via Bayes' rule. Converge faster ($O(\log d)$ samples in Naive Bayes) when model assumptions hold; higher asymptotic bias if wrong.
- **Discriminative Models** (Logistic Regression, SVM, Neural Nets): Model $P(Y \mid X)$ or boundary directly ($O(d)$ samples). Lower asymptotic error when assumptions fail.

---

## 2. Naive Bayes: Exact MLE/MAP Formulations & Variants

### Conditional Independence Assumption
$$P(X_1, \dots, X_d \mid Y = c) = \prod_{j=1}^d P(X_j \mid Y = c)$$
*(Note: features are assumed **conditionally** independent given $Y$, NOT marginally independent!)*
In log-space (prevents floating-point underflow!):
$$\hat{y} = \arg\max_{c \in \mathcal{Y}} \left[\ln P(Y = c) + \sum_{j=1}^d \ln P(X_j = x_j \mid Y = c)\right]$$

### Three Classical Likelihood Models
1. **Gaussian Naive Bayes** (continuous features):
   $$X_j \mid (Y = c) \sim \mathcal{N}(\mu_{jc}, \sigma_{jc}^2) \implies P(x_j \mid c) = \frac{1}{\sqrt{2\pi\sigma_{jc}^2}}\exp\!\left(-\frac{(x_j - \mu_{jc})^2}{2\sigma_{jc}^2}\right)$$
   - MLE parameters: $\hat{\mu}_{jc} = \frac{1}{N_c}\sum_{i: y_i=c} x_{ij}$, $\hat{\sigma}_{jc}^2 = \frac{1}{N_c}\sum_{i: y_i=c} (x_{ij} - \hat{\mu}_{jc})^2$.
   - *Key Theorem:* If variances are class-independent ($\sigma_{jc}^2 = \sigma_j^2$), the log-posterior ratio $\ln\frac{P(Y=1|x)}{P(Y=0|x)}$ is **linear in $x$**, yielding the exact same parametric family as **Logistic Regression**!
2. **Multinomial Naive Bayes** (discrete counts / NLP BoW):
   Let $c_{jc} = \sum_{i: y_i=c} x_{ij}$ be the count of token $j$ in class $c$, $N_c = \sum_{v=1}^{|V|} c_{vc}$ the total tokens in class $c$, and $x = (x_1, \dots, x_{|V|})$ a document:
   $$P(x \mid c) \propto \prod_{j=1}^{|V|} \theta_{jc}^{x_j}, \qquad \hat{\theta}_{jc}^{(\alpha)} = \frac{c_{jc} + \alpha}{N_c + \alpha |V|}$$
   **Exact Bayesian Distinction (MAP Mode vs. Posterior Predictive Mean):** Under a conjugate Dirichlet prior $\theta_c \sim \operatorname{Dir}(\beta_1, \dots, \beta_{|V|})$ ($\beta_v > 0$, density $\propto \prod_{v=1}^{|V|} \theta_{vc}^{\beta_v - 1}$), conjugacy yields the posterior $\theta_c \mid \mathcal{D}_c \sim \operatorname{Dir}(c_{1c} + \beta_1, \dots, c_{|V|c} + \beta_{|V|})$:
   - **MAP Mode ($\beta_v > 1$):** Maximizing the log-posterior $\sum_{v=1}^{|V|} (c_{vc} + \beta_v - 1)\ln \theta_{vc}$ with Lagrange multiplier $\lambda\left(\sum_{v=1}^{|V|} \theta_{vc} - 1\right)$ sets $\frac{c_{jc} + \beta_j - 1}{\theta_{jc}} = \lambda$; summing over $j$ gives $\lambda = N_c + \sum_{v=1}^{|V|} (\beta_v - 1)$ and:
     $$\hat{\theta}_{jc}^{\text{MAP}} = \frac{c_{jc} + \beta_j - 1}{N_c + \sum_{v=1}^{|V|} (\beta_v - 1)}$$
     For a symmetric prior $\beta_v = \beta$, this simplifies to $\frac{c_{jc} + \beta - 1}{N_c + |V|(\beta - 1)}$. Thus setting $\beta_v = \alpha + 1$ (e.g., $\operatorname{Dir}(2,\dots,2)$ for $\alpha = 1$) yields add-$\alpha$ smoothing as the **MAP point estimate** (whereas uniform $\operatorname{Dir}(1,\dots,1)$ MAP gives unsmoothed MLE $c_{jc}/N_c$).
   - **Posterior Predictive Mean ($\beta_v > 0$):** Integrating out $\theta_c$ over the posterior yields the predictive distribution:
     $$P(w_{\text{new}} = j \mid \mathcal{D}_c) = \mathbb{E}[\theta_{jc} \mid \mathcal{D}_c] = \frac{c_{jc} + \beta_j}{N_c + \sum_{v=1}^{|V|} \beta_v}$$
     For symmetric $\beta_v = \beta$, this is $\frac{c_{jc} + \beta}{N_c + |V|\beta}$. Under a **uniform prior** $\operatorname{Dir}(1, \dots, 1)$ ($\beta_v = 1$), the posterior predictive mean directly gives **$\alpha = 1$ add-one Laplace smoothing** $\frac{c_{jc} + 1}{N_c + |V|}$, preventing zero-frequency collapse ($\prod = 0$)!
3. **Bernoulli Naive Bayes** (binary presence/absence $x_j \in \{0, 1\}$):
   $$P(x \mid c) = \prod_{j=1}^{|V|} \theta_{jc}^{x_j}(1 - \theta_{jc})^{1 - x_j}$$
   *(Unlike Multinomial NB, Bernoulli NB explicitly penalizes the absence of indicative words via $(1-\theta_{jc})$!)*

---

## 3. k-Nearest Neighbors (k-NN) & Cover–Hart Theorem

A non-parametric, instance-based (*lazy*) learner storing training set $S = \{(x_i, y_i)\}_{i=1}^n$:
- **Classification:** $\hat{y}(x) = \arg\max_c \sum_{i \in N_k(x)} w_i \mathbb{1}[y_i = c]$ (uniform $w_i=1$ or distance-weighted $w_i = 1/d(x, x_i)$).
- **Regression:** $\hat{y}(x) = \frac{1}{k}\sum_{i \in N_k(x)} y_i$.
- **Bias–Variance Trade-off:** $k=1$ (Voronoi tessellation!) gives 0 training error, high variance, jagged boundary; larger $k$ smooths decision boundary (lower variance, higher bias).

### Cover–Hart Asymptotic Error Bound (1967)
As $n \to \infty$, the 1-NN asymptotic risk $R_{1\text{-NN}}$ satisfies:
$$R^* \le R_{1\text{-NN}} \le 2R^*\left(1 - R^*\right) \le 2 R^*$$
*(For binary classification; for $M$ classes: $R^* \le R_{1\text{-NN}} \le R^*(2 - \frac{M}{M-1}R^*)$.)*
**Proof Sketch (Binary):** As $n \to \infty$, nearest neighbor $x_{\text{NN}} \to x$ almost surely, so $P(y_{\text{NN}}=1) = p(x)$ independently of $y(x)$ given $x$. The conditional error of 1-NN at $x$ is:
$$r_{1\text{-NN}}(x) = P(y \ne y_{\text{NN}} \mid x) = p(x)(1 - p(x)) + (1 - p(x))p(x) = 2 p(x)(1 - p(x))$$
Since Bayes error at $x$ is $r^*(x) = \min(p(x), 1-p(x))$, we have $1 - r^*(x) = \max(p(x), 1-p(x))$, so $r_{1\text{-NN}}(x) = 2 r^*(x)(1 - r^*(x))$. Taking expectation over $X$ and using Jensen's inequality on concave $u(1-u)$ gives $R_{1\text{-NN}} \le 2 R^*(1 - R^*)$. $\blacksquare$

### Distance Metrics & Curse of Dimensionality
- **Minkowski $L_p$:** $d_p(x, z) = \left(\sum_{j=1}^d |x_j - z_j|^p\right)^{1/p}$ ($p=1$ Manhattan, $p=2$ Euclidean, $p \to \infty$ Chebyshev $\max_j |x_j - z_j|$).
- **Mahalanobis Distance (Scale & Correlation Invariant!):**
  $$d_M(x, z) = \sqrt{(x - z)^T \Sigma^{-1} (x - z)}$$
- **Cosine Similarity (Text/Embeddings):** $\cos(\theta) = \frac{x^T z}{\|x\|_2 \|z\|_2}$; distance $1 - \cos(\theta)$.
- **Jaccard & Hamming:** $J(A,B) = \frac{|A\cap B|}{|A\cup B|}$ (sets); $d_H(x, z) = \sum_{j=1}^d \mathbb{1}[x_j \ne z_j]$ (strings/binary).
- **Curse of Dimensionality:** For uniform points in $[0, 1]^d$, to capture fraction $r$ of the volume around a query, a hypercube needs edge length $l = r^{1/d}$. For $r = 0.1$ and $d = 100$, $l = 0.1^{0.01} \approx 0.977$ (spanning 97.7% of each axis — "nearest" neighbors are no longer local!). Moreover, $\frac{d_{\max} - d_{\min}}{d_{\min}} \to 0$ as $d \to \infty$ for $L_2$ (distances concentrate; $L_1$ or Cosine degrades more gracefully). **Always scale features** before k-NN!
- **Speeding Up Inference ($O(nd)$ brute force):** **KD-Trees** ($O(\log n)$ for $d \lesssim 20$), **Ball Trees**, or **LSH** (Locality-Sensitive Hashing) in high dimensions.
