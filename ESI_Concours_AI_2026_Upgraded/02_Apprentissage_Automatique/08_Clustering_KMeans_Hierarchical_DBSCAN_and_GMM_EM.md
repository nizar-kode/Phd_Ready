---
title: Clustering (K-Means, Hierarchical, DBSCAN, Spectral) & GMM with EM Proof
aliases:
  - K-Means
  - Expectation-Maximization
  - Gaussian Mixture Models
  - DBSCAN
  - Hierarchical Clustering
  - Association Rules
tags:
  - machine-learning
  - clustering
  - k-means
  - em-algorithm
  - gmm
  - dbscan
  - esi-concours
module: ML / ANAD
importance: critical
status: complete
---

# Clustering & GMM with Expectation–Maximization Proof

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI ML / ANAD, 2h00–3h00)**
> Beyond tracing K-Means, K-Medoids (PAM), Agglomerative Clustering, DBSCAN, and Apriori/FP-Growth, doctoral exams require: (1) **K-Means finite convergence proof** via monotonic WCSS coordinate descent & Voronoi tessellation, (2) **Ward's linkage** inertia formula, and (3) **full EM derivation for Gaussian Mixture Models (GMM)** using Jensen's Inequality (ELBO) and exact closed-form M-step updates!

## Prerequisites & Connections
- [Jensen's Inequality & Coordinate Descent](01_Convex_Analysis_and_Optimization_Theory.md)
- [Distance Metrics & Generative Densities](06_Bayesian_Learning_Naive_Bayes_and_kNN.md)
- [PCA & Spectral Eigenvectors](09_Dimensionality_Reduction_PCA_SVD_LDA_and_ANAD.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **K-Means vs. K-Medoids (PAM):** K-Means averages points (fast $O(nKd)$, forces spherical clusters, sensitive to outliers—use actual data points called **medoids** in `PAM` when outliers exist, tested in `ANAD 2023–2024`!).
> - **DBSCAN vs. K-Means:** DBSCAN discovers arbitrary *crescent/banana* shapes and labels isolated points as noise without specifying $K$.
> - **GMM & EM (Soft K-Means):** Instead of hard cluster labels, assume data comes from $K$ ellipses (Gaussians). **E-step** computes soft responsibility probability $r_{ik}$ ("how likely did ellipse $k$ generate point $i$?"); **M-step** re-fits each ellipse's weight $\pi_k$, mean $\mu_k$, and covariance $\Sigma_k$ weighted by those probabilities!
> - **Apriori vs. FP-Growth (`ML` Core):** Apriori generates exponential candidate itemsets and rescans the DB at every level; **FP-Growth** compresses transactions into a prefix **FP-Tree** sorted by frequent 1-itemsets in just **2 DB scans**!

---

## 1. K-Means: Voronoi Geometry & Monotonic Convergence Proof

Given unlabeled points $\{x_1, \dots, x_n\} \subset \mathbb{R}^d$ and cluster count $K$:
Minimize the **Within-Cluster Sum of Squares (WCSS / Inertia Intra-classe)**:
$$J(C, \mu) = \sum_{k=1}^K \sum_{x_i \in C_k} \|x_i - \mu_k\|_2^2$$
*(NP-Hard in general $\mathbb{R}^d$ for $K \ge 2$! Lloyd's algorithm finds a local optimum via alternating coordinate descent.)*

### Lloyd's Algorithm & Monotonic Convergence Proof
1. **Assignment Step (Fixed $\mu$):** Assign each $x_i$ to nearest centroid: $c_i \leftarrow \arg\min_k \|x_i - \mu_k\|_2^2$.
   - This partitions $\mathbb{R}^d$ into convex **Voronoi cells** with piecewise-linear boundaries.
   - Because each point moves to a centroid with $\le$ distance, $J(C^{(t+1)}, \mu^{(t)}) \le J(C^{(t)}, \mu^{(t)})$.
2. **Update Step (Fixed $C$):** Differentiate $\sum_{x_i \in C_k} \|x_i - \mu_k\|_2^2$ w.r.t. $\mu_k$ and set to $0$:
   $$\sum_{x_i \in C_k} -2(x_i - \mu_k) = 0 \implies \mu_k^{(t+1)} = \frac{1}{|C_k|} \sum_{x_i \in C_k} x_i$$
   Because $\nabla^2_{\mu_k} J = 2|C_k| I_d \succ 0$, the sample mean is the **unique global minimizer** for fixed $C$, so $J(C^{(t+1)}, \mu^{(t+1)}) \le J(C^{(t+1)}, \mu^{(t)})$.
3. **Finite Termination:** Since $J$ is monotonically non-increasing and bounded below by $0$, and there are at most $K^n$ (finite) partitions of $n$ points, Lloyd's algorithm **terminates in finite steps** at a local minimum (cannot cycle if ties break consistently)! $\blacksquare$

### Variants & Validation
- **K-Means++ Initialization:** Choose first center uniformly, then each next center $x$ with probability proportional to $D(x)^2 = \min_{c \in \text{chosen}} \|x - c\|_2^2$. Guarantees $O(\log K)$-competitive expected WCSS!
- **K-Medoids (PAM / CLARA — ESI 2CS ML syllabus):** Restricts cluster centers to actual data points (*medoids*), supports arbitrary dissimilarities (Manhattan, Cosine), and is robust to outliers.
- **Elbow Method & Silhouette Coefficient:**
  $$s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))} \in [-1, 1]$$
  where $a(i)$ = mean distance from $i$ to points in its own cluster, $b(i)$ = minimum mean distance from $i$ to points in any other cluster.
- **Huygens Decomposition (Clustering View):** $I_{\text{total}} = I_{\text{intra}}(WCSS) + I_{\text{inter}}(BCSS) = \text{const} \implies$ minimizing WCSS simultaneously maximizes BCSS!

---

## 2. Hierarchical Clustering, DBSCAN & Spectral Clustering

### A. Agglomerative Hierarchical Clustering (CAH)
Starts with $n$ singleton clusters ($O(n^2)$ memory, $O(n^2 \log n)$–$O(n^3)$ time) and merges closest pair $(A, B)$ using a linkage metric:
- **Single Linkage:** $\min_{x\in A, y\in B} d(x, y)$ — detects non-convex shapes, suffers from **chaining effect**.
- **Complete Linkage:** $\max_{x\in A, y\in B} d(x, y)$ — compact spherical clusters, sensitive to outliers.
- **Average Linkage (UPGMA):** $\frac{1}{|A||B|}\sum_{x\in A}\sum_{y\in B} d(x, y)$.
- **Ward's Method (Minimum Variance):** Merges $(A, B)$ minimizing increase in WCSS:
  $$\Delta(A, B) = \frac{|A||B|}{|A| + |B|} \|\mu_A - \mu_B\|_2^2$$
- *(All 4 satisfy the recursive **Lance–Williams** update formula without keeping raw points.)*

### B. DBSCAN (Density-Based)
Parameters: radius $\varepsilon > 0$ and threshold $\text{MinPts} \in \mathbb{N}$. Let $N_\varepsilon(p) = \{q : d(p, q) \le \varepsilon\}$.
- **Core Point:** $|N_\varepsilon(p)| \ge \text{MinPts}$.
- **Border Point:** $|N_\varepsilon(p)| < \text{MinPts}$, but $p \in N_\varepsilon(q)$ for some core point $q$.
- **Noise / Outlier:** Neither core nor border.
- **Complexity:** $O(n \log n)$ with spatial index (KD-tree/R-tree), $O(n^2)$ naive. Discovers arbitrary shapes, robust to noise, fails on varying-density clusters!

### C. Spectral Clustering (Graph Laplacian)
Given similarity matrix $W_{ij} \ge 0$, degree matrix $D_{ii} = \sum_j W_{ij}$, and **unnormalized Graph Laplacian** $L = D - W$:
- **Identity:** $f^T L f = \frac{1}{2}\sum_{i,j} W_{ij}(f_i - f_j)^2 \ge 0 \implies L \succeq 0$.
- The multiplicity of eigenvalue $0$ of $L$ equals the number of connected components!
- **Algorithm (Ng–Jordan–Weiss):** Compute bottom $K$ eigenvectors of normalized Laplacian $L_{\text{sym}} = I - D^{-1/2} W D^{-1/2}$, row-normalize, and run K-Means. Solves non-convex / manifold clusters (concentric rings, two moons) by relaxing NP-hard **Normalized Cut**.

---

## 3. Gaussian Mixture Models (GMM) & Expectation–Maximization (EM)

**Model:** Latent cluster assignment $z_i \in \{1, \dots, K\}$ with mixing weights $\pi_k = P(z_i = k) \ge 0$ ($\sum_{k=1}^K \pi_k = 1$), and $x_i \mid (z_i = k) \sim \mathcal{N}(\mu_k, \Sigma_k)$:
$$p(x_i \mid \theta) = \sum_{k=1}^K \pi_k\, \mathcal{N}(x_i \mid \mu_k, \Sigma_k), \qquad \theta = \{\pi_k, \mu_k, \Sigma_k\}_{k=1}^K$$
**Why MLE Fails Directly:** Maximizing $\ell(\theta) = \sum_{i=1}^n \ln \sum_{k=1}^K \pi_k \mathcal{N}(x_i \mid \mu_k, \Sigma_k)$ has a **sum inside the logarithm** — setting derivatives to $0$ yields coupled non-linear equations with no closed form (plus likelihood singularities if $\Sigma_k \to 0$ collapses onto a single point!).

### ELBO Derivation via Jensen's Inequality
For any distribution $q(z_i)$ over latent variables $z_i$:
$$\begin{aligned}
\ln p(x_i \mid \theta) &= \ln \sum_{z_i} q(z_i) \frac{p(x_i, z_i \mid \theta)}{q(z_i)} \\
&\ge \sum_{z_i} q(z_i) \ln \frac{p(x_i, z_i \mid \theta)}{q(z_i)} \qquad \text{(Jensen's Inequality on concave }\ln\text{)} \\
&= \underbrace{\mathbb{E}_{q}[\ln p(x_i, z_i \mid \theta)] + H(q)}_{\mathcal{L}(q, \theta) \text{ (ELBO)}}
\end{aligned}$$
Exact identity: $\ln p(x_i \mid \theta) = \mathcal{L}(q, \theta) + \operatorname{KL}\big(q(z_i)\,\|\,p(z_i \mid x_i, \theta)\big)$.

### E-Step & M-Step Closed-Form Derivations
1. **E-Step (Maximize ELBO w.r.t. $q$ with $\theta = \theta^{(t)}$ fixed):**
   Since $\operatorname{KL}(\cdot \| \cdot) \ge 0$ with equality iff $q(z_i) = p(z_i \mid x_i, \theta^{(t)})$, set **responsibilities**:
   $$\gamma_{ik} := q(z_i = k) = P(z_i = k \mid x_i, \theta^{(t)}) = \frac{\pi_k^{(t)}\,\mathcal{N}(x_i \mid \mu_k^{(t)}, \Sigma_k^{(t)})}{\sum_{j=1}^K \pi_j^{(t)}\,\mathcal{N}(x_i \mid \mu_j^{(t)}, \Sigma_j^{(t)})}$$
   *(This makes the ELBO tight at $\theta^{(t)}$: $\mathcal{L}(q, \theta^{(t)}) = \ell(\theta^{(t)})$!)*

2. **M-Step (Maximize Expected Complete Log-Likelihood $Q(\theta \mid \theta^{(t)})$ w.r.t. $\theta$):**
   $$Q(\theta \mid \theta^{(t)}) = \sum_{i=1}^n \sum_{k=1}^K \gamma_{ik}\Big[\ln \pi_k - \frac{1}{2}\ln|\Sigma_k| - \frac{1}{2}(x_i - \mu_k)^T \Sigma_k^{-1}(x_i - \mu_k)\Big] + \text{const}$$
   Let $N_k = \sum_{i=1}^n \gamma_{ik}$ (effective number of points in cluster $k$).
   - **Update $\mu_k$:** $\nabla_{\mu_k} Q = \sum_{i=1}^n \gamma_{ik} \Sigma_k^{-1}(x_i - \mu_k) = 0 \implies \boxed{\mu_k^{(t+1)} = \frac{1}{N_k}\sum_{i=1}^n \gamma_{ik} x_i}$.
   - **Update $\Sigma_k$:** Using matrix derivative $\frac{\partial \ln|\Sigma_k^{-1}|}{\partial \Sigma_k^{-1}} = \Sigma_k$ and $\frac{\partial (v^T \Sigma_k^{-1} v)}{\partial \Sigma_k^{-1}} = v v^T$:
     $$\boxed{\Sigma_k^{(t+1)} = \frac{1}{N_k}\sum_{i=1}^n \gamma_{ik}(x_i - \mu_k^{(t+1)})(x_i - \mu_k^{(t+1)})^T}$$
   - **Update $\pi_k$:** Add Lagrange multiplier $\lambda(\sum_k \pi_k - 1)$: $\frac{N_k}{\pi_k} + \lambda = 0 \implies \lambda = -n \implies \boxed{\pi_k^{(t+1)} = \frac{N_k}{n}}$.

**Monotonic Ascent Guarantee:** $\ell(\theta^{(t+1)}) \ge \mathcal{L}(q^{(t)}, \theta^{(t+1)}) \ge \mathcal{L}(q^{(t)}, \theta^{(t)}) = \ell(\theta^{(t)})$ at every EM iteration!
*(Note: K-Means is the zero-variance hard-assignment limit of GMM as $\Sigma_k = \epsilon I,\ \epsilon \to 0$!)*

---

## 4. Association Rule Mining (ESI 2CS ML Syllabus)

For rule $A \Rightarrow B$ ($A \cap B = \emptyset$) over transaction database $D$:
- $\operatorname{Support}(A) = \frac{|\{t \in D : A \subseteq t\}|}{|D|}$, $\operatorname{Support}(A \Rightarrow B) = P(A \cup B)$.
- $\operatorname{Confidence}(A \Rightarrow B) = P(B \mid A) = \frac{\operatorname{Support}(A \cup B)}{\operatorname{Support}(A)}$.
- $\operatorname{Lift}(A \Rightarrow B) = \frac{P(A \cup B)}{P(A)P(B)} = \frac{\operatorname{Confidence}(A \Rightarrow B)}{\operatorname{Support}(B)}$ ($>1$ positive dependence, $=1$ independent, $<1$ negative).
- **Apriori vs. FP-Growth (`ESI ML 2021–2025`):** Apriori exploits anti-monotonicity (every subset of a frequent itemset is frequent) via candidate generation + repeated DB scans; **FP-Growth** sorts frequent 1-itemsets by descending support, builds a prefix **FP-Tree** in 2 DB scans with node-header links, and mines conditional pattern bases recursively with **zero candidate generation**.
- **K-Medoids (`PAM` — `ANAD 2023–2024`):** Uses real dataset objects $m_k \in D$ instead of means, minimizing sum of pairwise dissimilarities $\sum d(x_i, m_k)$ via Phase 1 (*Build*) and Phase 2 (*Swap* cost $T_{ih} = \sum_j K_{jih}$), making it robust to extreme outliers!
