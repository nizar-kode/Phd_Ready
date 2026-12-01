---
title: Reinforcement Learning and Combinatorial Metaheuristics
aliases:
  - Reinforcement Learning
  - Q-Learning
  - Bellman Equations
  - Metaheuristics
  - Simulated Annealing
  - Tabu Search
tags:
  - machine-learning
  - reinforcement-learning
  - q-learning
  - bellman-equations
  - metaheuristics
  - esi-concours
module: ML / TOAI
importance: high
status: complete
---

# Reinforcement Learning and Combinatorial Metaheuristics

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 1 (ESI 2CS-SID ML Ch.4 / TOAI, 2h00–3h00)**
> ESI's 2023–2026 **ML** final exams tested **MDPs, Monte Carlo vs. TD, exploration–exploitation ($\varepsilon$-greedy), SARSA vs. Q-Learning, and hand-computed grid-world Q-Learning updates**, while **TOAI** tests **Simulated Annealing, Tabu Search, Genetic Algorithms, Ant Colony Optimization, and Pareto Multi-objective optimization (`NSGA-II`)**.

## Prerequisites & Connections
- [Gradient Descent & Optimization Formulations](01_Convex_Analysis_and_Optimization_Theory.md)
- [Exact Combinatorial Search vs. Metaheuristics](../01_Algorithmique_et_Complexite/05_Linear_Programming_Duality_and_Branch_and_Bound.md)
- [Neural Function Approximation & Policy Gradients](10_Deep_Learning_Backprop_CNN_RNN_and_Transformers.md)
- [Machine Learning Theory Mindmap](../00_Mindmaps/Machine_Learning_Theory_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Reinforcement Learning (`ML`):** Unlike supervised learning (where a teacher labels every example), an agent learns by **trial and error**: try an action, see the reward + new state, and nudge your action score $Q(s, a)$ slightly toward the observed reward plus best future reward!
> - **Metaheuristics (`TOAI`):** When an $\mathbf{NP}$-hard search space (like TSP or scheduling) is too big for exact Branch & Bound, smartly trade off **Intensification** (exploiting promising neighborhoods) against **Diversification** (occasionally accepting worse moves via temperature or forbidding recent moves via a Tabu list to escape local traps).

---

## 1. Reinforcement Learning (MDPs, Bellman & Q-Learning — `ESI ML`)

### Markov Decision Process (MDP) Tuple $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$
- States $s \in \mathcal{S}$, Actions $a \in \mathcal{A}$, Transition dynamics $P(s' \mid s, a)$, Reward $R(s, a, s')$, Discount factor $\gamma \in [0, 1)$ (balances immediate vs. delayed rewards!).
- **Discounted Return:** $G_t = \sum_{k=0}^\infty \gamma^k R_{t+k+1}$.
- **Policy:** $\pi(a \mid s) = P(A_t = a \mid S_t = s)$.
- **Exploration vs. Exploitation (`ML 2024–2026`):** Always picking $\arg\max_a Q(s,a)$ (*greedy exploitation*) gets stuck on suboptimal actions never tried properly; $\varepsilon$-greedy explores a random action with probability $\varepsilon$ and exploits with $1-\varepsilon$.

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
- **Monte Carlo vs. TD (`ESI 2025–2026 ML Final`):** MC requires **complete episodic returns** ($G_t$), is unbiased, and has **high variance**; TD bootstraps from estimates ($r + \gamma V(s')$), learns **online** at every step (handles continuing/non-episodic tasks), has **low variance** but slight initial bias.
- **Policy Gradient (REINFORCE):** Directly optimizes parameterized stochastic policy $\pi_\theta(a \mid s)$ via log-derivative trick:
  $$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}\!\left[\sum_{t=0}^T \nabla_\theta \ln \pi_\theta(a_t \mid s_t)\,(G_t - b(s_t))\right]$$

> [!NOTE]
> **Step-by-Step Numeric Trace (`ML 2024–2025 / 2025–2026` Style)**
> Suppose $\alpha = 0.5$, $\gamma = 0.9$, $Q$ initialized to $0$ everywhere, and the agent steps $(s_0 \xrightarrow{a=\text{right}} s_1)$ with $r = -1$ and then $(s_1 \xrightarrow{a=\text{down}} s_{\text{goal}})$ with $r = +10$ ($Q(s_{\text{goal}}, \cdot)=0$):
> 1. **Transition 1:** $Q(s_0,\text{right}) \leftarrow 0 + 0.5\big[-1 + 0.9 \max Q(s_1,\cdot) - 0\big] = -0.5$.
> 2. **Transition 2:** $Q(s_1,\text{down}) \leftarrow 0 + 0.5\big[10 + 0.9 \cdot 0 - 0\big] = 5.0$.
> 3. **Next Visit to $(s_0, \text{right})$:** Now $\max_{a'} Q(s_1,a') = 5.0$, so $Q(s_0,\text{right}) \leftarrow -0.5 + 0.5\big[-1 + 0.9(5.0) - (-0.5)\big] = -0.5 + 0.5(4.0) = +1.5$ — the goal reward propagates backward step by step!

---

## 2. Combinatorial Metaheuristics & Multi-Objective Optimization (`ESI TOAI`)

For NP-hard combinatorial problems where exact Branch & Bound exceeds time limits, metaheuristics balance **Intensification (Exploitation)** vs. **Diversification (Exploration)**:

| Metaheuristic | Category | Mechanism to Escape Local Optima | Key Hyperparameters (`TOAI` Exam Questions) |
| :--- | :--- | :--- | :--- |
| **Simulated Annealing (*Recuit Simulé*)** | Single-solution trajectory | Accepts worsening move $\Delta E > 0$ with Metropolis probability $p = \exp(-\Delta E / T)$ | Initial $T_0$, cooling schedule $T_{k+1} = \alpha T_k$ (high $T \implies$ explore; $T \to 0 \implies$ greedy hill-climb) |
| **Tabu Search (*Recherche Tabou*)** | Deterministic trajectory | Forbids reversing recent moves in a short-term **Tabu List**, overridden by **Aspiration Criterion** if move beats global best | **Short list:** risk of cycling in same basin; **Long list:** excessive restriction / misses good neighbors |
| **Genetic Algorithms (`AG`)** | Population-based | Maintains diverse pool; combines traits via **Selection** (Roulette, Rank, Tournament) + **Crossover** (1-pt, 2-pt, PMX/OX for TSP) + **Mutation** | Population size, crossover rate $p_c$, mutation rate $p_m$ (restores lost alleles / diversity) |
| **Ant Colony Optimization (`ACO`)** | Constructive swarm | Probabilistic construction using heuristic visibility + pheromone trail evaporation $\tau_{ij} \leftarrow (1-\rho)\tau_{ij} + \Delta\tau_{ij}$ | Evaporation $\rho$, pheromone vs. heuristic weights $(\alpha, \beta)$ |

- **Multi-Objective Optimization (Pareto Dominance & NSGA-II):** Solution $x$ **Pareto-dominates** $y$ ($x \prec y$) iff $\forall k,\ f_k(x) \le f_k(y)$ and $\exists j,\ f_j(x) < f_j(y)$. Non-dominated set forms the **Pareto Front**; **NSGA-II** uses fast non-dominated sorting + crowding distance to preserve both convergence and uniform spread across the Pareto frontier.
