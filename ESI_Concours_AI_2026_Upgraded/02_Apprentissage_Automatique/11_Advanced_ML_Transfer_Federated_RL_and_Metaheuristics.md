---
title: Advanced ML — Transfer Learning, Federated Learning, RL, and Metaheuristics
aliases:
  - Transfer Learning
  - Federated Learning
  - Reinforcement Learning
  - Q-Learning
  - Bellman Equations
  - Metaheuristics
tags:
  - machine-learning
  - reinforcement-learning
  - transfer-learning
  - federated-learning
  - metaheuristics
  - esi-concours
module: MLA / ML / TOAI
importance: high
status: complete
---

# Advanced ML: Transfer, Federated, Reinforcement Learning & Metaheuristics

> [!abstract] Exam Focus (ESI 2CS-SID ML Ch.4 / MLA / TOAI)
> ESI's 2025–2026 **ML** final exam heavily tested **MDPs & Q-Learning numeric updates**, while **MLA** tested **Ben-David domain adaptation bounds, DANN Gradient Reversal Layers, FedAvg vs. FedProx, DP-SGD, FGSM evasion, and Continual Learning (EWC)**, and **TOAI** covered **Simulated Annealing, Tabu Search, Genetic Algorithms, and Pareto Multi-objective optimization**.

## Prerequisites & Connections
- [[01_Convex_Analysis_and_Optimization_Theory|Gradient Descent & Proximal Terms (FedProx)]]
- [[02_Statistical_Learning_Theory_Bias_Variance_PAC_VC|Generalization Bounds (Ben-David & PAC)]]
- [[05_Linear_Programming_Duality_and_Branch_and_Bound|Exact Combinatorial vs. Metaheuristics]]
- [[10_Deep_Learning_Backprop_CNN_RNN_and_Transformers|Deep Backbones & Gradients for FGSM/EWC]]

---

## 1. Reinforcement Learning (MDPs, Bellman & Q-Learning)

### Markov Decision Process (MDP) Tuple $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$
- States $s \in \mathcal{S}$, Actions $a \in \mathcal{A}$, Transition dynamics $P(s' \mid s, a)$, Reward $R(s, a, s')$, Discount $\gamma \in [0, 1)$.
- **Return:** $G_t = \sum_{k=0}^\infty \gamma^k R_{t+k+1}$.
- **Policy:** $\pi(a \mid s) = P(A_t = a \mid S_t = s)$.

### Bellman Expectation & Optimality Equations
- **State-Value $V^\pi(s)$ & Action-Value $Q^\pi(s, a)$:**
  $$V^\pi(s) = \sum_{a \in \mathcal{A}} \pi(a \mid s) Q^\pi(s, a), \qquad Q^\pi(s, a) = \sum_{s', r} p(s', r \mid s, a)\big[r + \gamma V^\pi(s')\big]$$
- **Bellman Optimality Equations (Non-linear, solved via Value/Policy Iteration):**
  $$\begin{aligned}
  V^*(s) &= \max_{a \in \mathcal{A}} \sum_{s', r} p(s', r \mid s, a)\big[r + \gamma V^*(s')\big] \\
  Q^*(s, a) &= \sum_{s', r} p(s', r \mid s, a)\Big[r + \gamma \max_{a' \in \mathcal{A}} Q^*(s', a')\Big]
  \end{aligned}$$
  Optimal deterministic policy: $\pi^*(s) = \arg\max_a Q^*(s, a)$.
  *(Note: Bellman optimality operator $\mathcal{T}^*$ is a $\gamma$-contraction in $\|\cdot\|_\infty$ norm, guaranteeing unique fixed point $V^*$ by Banach's Fixed-Point Theorem!)*

### Model-Free Control: Q-Learning (Off-Policy) vs. SARSA (On-Policy)
When $P$ and $R$ are unknown, update from sampled transition $(s, a, r, s')$:
- **Q-Learning (Watkins, Off-Policy TD(0)):** Learns optimal $Q^*$ directly regardless of exploratory behavior policy ($\varepsilon$-greedy):
  $$Q(s, a) \leftarrow (1 - \alpha)\,Q(s, a) + \alpha \Big[r + \gamma \max_{a'} Q(s', a')\Big]$$
- **SARSA (On-Policy TD(0)):** Evaluates and improves the actual behavior policy ($a' \sim \pi(\cdot \mid s')$):
  $$Q(s, a) \leftarrow Q(s, a) + \alpha \Big[r + \gamma\, Q(s', a') - Q(s, a)\Big]$$
- **Monte Carlo vs. TD (ESI 2025–2026 ML Final Exam):** MC requires complete episodic returns ($G_t$), is unbiased, and has **high variance**; TD bootstraps from estimates ($r + \gamma V(s')$), learns **online** at every step (even non-episodic tasks), has **low variance** but slight initial bias.
- **Policy Gradient (REINFORCE):** Directly optimizes parameterized stochastic policy $\pi_\theta(a \mid s)$ via log-derivative trick:
  $$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}\!\left[\sum_{t=0}^T \nabla_\theta \ln \pi_\theta(a_t \mid s_t)\,(G_t - b(s_t))\right]$$

---

## 2. Transfer Learning, Distribution Shifts & Continual Learning (ESI MLA)

### A. Pan & Yang (2010) Formalism & Distribution Shifts
Given Domain $\mathcal{D} = \{\mathcal{X}, P(X)\}$ and Task $\mathcal{T} = \{\mathcal{Y}, P(Y \mid X)\}$, Transfer Learning applies whenever $\mathcal{D}_S \ne \mathcal{D}_T$ or $\mathcal{T}_S \ne \mathcal{T}_T$:
1. **Covariate Shift:** $P_S(X) \ne P_T(X)$, while $P_S(Y \mid X) = P_T(Y \mid X)$ (e.g., ImageNet photos $\to$ medical scans with same classes; monitored via **PSI** — Population Stability Index!).
2. **Label (Prior) Shift:** $P_S(Y) \ne P_T(Y)$, while $P_S(X \mid Y) = P_T(X \mid Y)$.
3. **Concept Drift / Shift:** $P_S(Y \mid X) \ne P_T(Y \mid X)$ (meaning of labels changes!).

### B. Ben-David Domain Adaptation Bound
For target hypothesis error $\varepsilon_T(h)$ when training on source domain $\mathcal{D}_S$:
$$\varepsilon_T(h) \le \varepsilon_S(h) + \frac{1}{2} d_{\mathcal{H}\Delta\mathcal{H}}(\mathcal{D}_S, \mathcal{D}_T) + \lambda^*$$
where $d_{\mathcal{H}\Delta\mathcal{H}}$ is domain divergence measurable by a domain discriminator and $\lambda^* = \min_{h\in\mathcal{H}}(\varepsilon_S(h) + \varepsilon_T(h))$ is ideal joint error. Large $\lambda^*$ causes **negative transfer**!
- **DANN (Domain-Adversarial Neural Network):** Inserts a **Gradient Reversal Layer (GRL)** between feature extractor $G_f(\cdot; \theta_f)$ and domain classifier $G_d(\cdot; \theta_d)$: acts as **identity** in forward pass, multiplies gradient by **$-\lambda$** in backward pass — implementing minimax domain confusion!

### C. Continual Learning — Elastic Weight Consolidation (EWC)
Prevents **catastrophic forgetting** when learning Task B after Task A by adding a quadratic penalty anchored to Task A parameters $\theta_A^*$ weighted by the diagonal **Fisher Information Matrix** $F_i = \mathbb{E}\big[(\partial_{\theta_i} \ln p(y \mid x, \theta_A^*))^2\big]$:
$$\mathcal{L}_{\text{EWC}}(\theta) = \mathcal{L}_B(\theta) + \frac{\lambda}{2} \sum_i F_i \big(\theta_i - \theta_{A,i}^*\big)^2$$

---

## 3. Federated Learning, Privacy, and Adversarial Robustness

- **FedAvg (McMahan et al.):** Weighted average across participating clients $k \in S_t$ with dataset sizes $n_k$ ($n = \sum n_k$):
  $$w^{(t+1)} = \sum_{k \in S_t} \frac{n_k}{n} w_k^{(t+1)}$$
- **Non-IID Client Drift & FedProx:** Under heterogeneous client distributions, local SGD drifts toward local optima. **FedProx** adds proximal penalty $\frac{\mu}{2}\|w - w^{(t)}\|_2^2$ to each client's local objective.
- **Differential Privacy (DP-SGD):** Per-sample gradient clipping $\bar{g}_i = g_i / \max(1, \|g_i\|_2 / C_{\text{clip}})$ followed by Gaussian noise addition $\mathcal{N}(0, \sigma_z^2 C_{\text{clip}}^2 I)$ to guarantee $(\varepsilon_{\text{dp}}, \delta)$-DP.
- **Adversarial Evasion (FGSM, $\ell_\infty$ untargeted attack):**
  $$x_{\text{adv}} = \operatorname{clip}_{[0, 1]}\!\Big(x + \varepsilon \cdot \operatorname{sign}\big(\nabla_x \mathcal{L}(\theta, x, y)\big)\Big)$$

---

## 4. Combinatorial Metaheuristics & Multi-Objective Optimization (TOAI / OPTM)

For NP-hard problems where exact Branch & Bound exceeds time limits, metaheuristics balance **Intensification (Exploitation)** vs. **Diversification (Exploration)**:
1. **Simulated Annealing (Recuit Simulé):** Accepts improving neighbors ($\Delta E \le 0$ for min) deterministically, and worsening neighbors with **Metropolis probability** $p = \exp(-\Delta E / T)$ as temperature $T$ cools ($T_{k+1} = \alpha T_k$). High $T \implies$ diversification; $T \to 0 \implies$ local hill-climbing.
2. **Tabu Search (Recherche Tabou):** Deterministic neighborhood search maintaining a short-term **tabu list** of recent moves/attributes to escape local optima & prevent cycling, overridden by **aspiration criteria** if a move beats the global best!
3. **Genetic Algorithms (AG):** Population-based search using representation encoding, **Selection** (Roulette Wheel, Rank, Tournament), **Crossover** (1-point, 2-point, PMX/OX for TSP), and **Mutation**.
4. **Ant Colony Optimization (ACO) & PSO:** Constructive pheromone trails $\tau_{ij} \leftarrow (1-\rho)\tau_{ij} + \Delta\tau_{ij}$ vs. continuous swarm velocity/position updates $v_i \leftarrow \omega v_i + c_1 r_1(p_{\text{best}} - x_i) + c_2 r_2(g_{\text{best}} - x_i)$.
5. **Multi-Objective Optimization (Pareto Dominance & NSGA-II):** Solution $x$ **Pareto-dominates** $y$ ($x \prec y$) iff $\forall k,\ f_k(x) \le f_k(y)$ and $\exists j,\ f_j(x) < f_j(y)$. Non-dominated set forms the **Pareto Front**; **NSGA-II** uses fast non-dominated sorting + crowding distance to maintain both convergence and front spread.
