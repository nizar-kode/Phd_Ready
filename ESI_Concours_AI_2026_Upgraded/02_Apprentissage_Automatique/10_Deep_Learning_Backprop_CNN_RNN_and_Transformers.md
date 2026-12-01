---
title: Deep Learning — Backpropagation, CNNs, RNN/LSTM, and Transformers
aliases:
  - Deep Learning
  - Backpropagation
  - CNN
  - LSTM
  - Transformers
  - Self-Attention
tags:
  - deep-learning
  - neural-networks
  - backpropagation
  - cnn
  - transformers
  - esi-concours
module: ML
importance: critical
status: complete
---

# Deep Learning: Backpropagation, CNNs, RNNs, and Transformers

> [!IMPORTANT]
> **Exam Focus — Épreuve de Spécialité, Coeff 3 | Tier 2 (ESI 2CS ML / `ML_Lect-ANN`, 2h00–3h00)**
> ESI exams test Deep Learning both conceptually and computationally: **manual scalar/matrix Backpropagation traces**, **CNN output shapes, parameter counts, and receptive fields**, **Vanishing Gradient causes & fixes** (ReLU, Xavier/He init, Residual connections, LSTM gates), and **Self-Attention variance scaling** ($\sqrt{d_k}$).

## Prerequisites & Connections
- [SGD, Momentum, Adam & Non-Convex Loss Landscapes](01_Convex_Analysis_and_Optimization_Theory.md)
- [Sigmoid, Softmax & Cross-Entropy Gradient](04_Logistic_Regression_Softmax_and_GLM.md)
- [RL Value Approximation & Metaheuristics](11_Reinforcement_Learning_and_Metaheuristics.md)
- [Loss Functions & Activation Derivatives](12_Evaluation_Metrics_Loss_Functions_and_Validation.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> - **Backpropagation:** Just the **chain rule** stored cleanly backward from the output: each layer computes *"how sensitive is the loss to my pre-activation $Z^{[\ell]}$?"* ($\delta^{[\ell]}$), reuses that vector for weight updates $W^{[\ell]}$, and passes it one layer left!
> - **Vanishing Gradients & Fixes:** Multiplying many derivatives $< 0.25$ (Sigmoid!) shrinks gradients exponentially to zero—solved by **ReLU** (slope $1$ for $z>0$), **Xavier/He initialization** (keeps signal variance $1$), **ResNet skips** ($x + F(x)$ gives an identity gradient highway), and **LSTM additive memory cells**.
> - **Transformers ($QK^T / \sqrt{d_k}$):** Dividing dot products by $\sqrt{d_k}$ keeps pre-softmax variance $= 1$ so softmax doesn't saturate into tiny gradients!

---

## 1. Multi-Layer Perceptrons & Exact Matrix Backpropagation

### Universal Approximation Theorem (Cybenko, 1989; Hornik, 1991)
A feedforward network with a **single hidden layer** of finite width and any non-polynomial continuous activation $\sigma$ can approximate any continuous function on a compact subset of $\mathbb{R}^d$ to arbitrary precision $\epsilon > 0$. *(Does NOT guarantee polynomial width or easy optimization — depth provides exponential parameter efficiency for compositional functions!)*

### Matrix Backpropagation Equations (Layer $\ell = 1, \dots, L$)
For layer $\ell$ with weight matrix $W^{[\ell]} \in \mathbb{R}^{n_\ell \times n_{\ell-1}}$, bias $b^{[\ell]} \in \mathbb{R}^{n_\ell}$, activation $\sigma_\ell$, and mini-batch $A^{[0]} = X^T \in \mathbb{R}^{n_0 \times m}$:
- **Forward Pass:**
  $$Z^{[\ell]} = W^{[\ell]} A^{[\ell-1]} + b^{[\ell]}, \qquad A^{[\ell]} = \sigma_\ell\big(Z^{[\ell]}\big)$$
- **Error Signal (Adjoint) $\delta^{[\ell]} := \frac{\partial \mathcal{L}}{\partial Z^{[\ell]}}$:**
  1. **Output Layer ($\ell = L$):**
     - *Regression (MSE $\frac{1}{2m}\|A^{[L]} - Y\|_F^2$ + Linear $\sigma_L(z)=z$):* $\delta^{[L]} = \frac{1}{m}(A^{[L]} - Y)$.
     - *MSE + Sigmoid:* $\delta^{[L]} = \frac{1}{m}(A^{[L]} - Y) \odot A^{[L]} \odot (1 - A^{[L]})$.
     - *Classification (Softmax + Cross-Entropy or Sigmoid + BCE):* **$\delta^{[L]} = \frac{1}{m}(A^{[L]} - Y)$** (the $\sigma'$ cancels the denominator of $\ln$, eliminating output-layer saturation!).
  2. **Hidden Layer ($\ell = L-1, \dots, 1$) via Chain Rule:**
     $$\delta^{[\ell]} = \Big(\big(W^{[\ell+1]}\big)^T \delta^{[\ell+1]}\Big) \odot \sigma_\ell'\!\big(Z^{[\ell]}\big)$$
  3. **Parameter Gradients:**
     $$\frac{\partial \mathcal{L}}{\partial W^{[\ell]}} = \delta^{[\ell]} \big(A^{[\ell-1]}\big)^T, \qquad \frac{\partial \mathcal{L}}{\partial b^{[\ell]}} = \sum_{i=1}^m \delta^{[\ell]}_{:,i}$$

---

## 2. Vanishing/Exploding Gradients, Normalization & Initialization

Expanding $\delta^{[1]}$ recursively yields a product of $L - 1$ layer Jacobians:
$$\frac{\partial \mathcal{L}}{\partial Z^{[1]}} = \left(\prod_{\ell=2}^L \operatorname{diag}\!\big(\sigma_{\ell-1}'(Z^{[\ell-1]})\big) \big(W^{[\ell]}\big)^T\right) \delta^{[L]}$$
- **Why Sigmoid/Tanh Vanish:** $\max_z \sigma'(z) = \frac{1}{4}$ for Sigmoid! Across 10 layers, $(1/4)^{10} \approx 10^{-6}$ exponentially crushes early-layer gradients.
- **Fixes:**
  1. **ReLU / LeakyReLU / GELU:** Derivative is $1$ on $z > 0$ (no exponential shrinkage; note ReLU risks "dying neurons" if $z \le 0$ everywhere).
  2. **Variance-Preserving Weight Initialization:**
     - *Xavier / Glorot (for Tanh/Linear):* $\operatorname{Var}(W_{ij}) = \frac{2}{n_{\text{in}} + n_{\text{out}}}$ preserves forward & backward activation variances.
     - *He / Kaiming (for ReLU):* Because ReLU zeroes half the pre-activations ($\mathbb{E}[\operatorname{ReLU}(z)^2] = \frac{1}{2}\operatorname{Var}(z)$), set $\operatorname{Var}(W_{ij}) = \frac{2}{n_{\text{in}}}$!
  3. **Residual Skip Connections (ResNet):** $y = F(x) + x \implies \frac{\partial y}{\partial x} = I + \frac{\partial F}{\partial x}$. The identity matrix $I$ provides an unobstructed **gradient highway** directly to early layers!
  4. **Batch Normalization:** Normalizes each mini-batch channel $\hat{x}_i = \frac{x_i - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}$, then applies learnable affine $y_i = \gamma \hat{x}_i + \beta$ (uses running population mean/var at inference!). Smooths the loss landscape, enabling larger learning rates.
  5. **Dropout (Inverted):** During training, zero each activation independently with probability $p$ and scale surviving activations by $\frac{1}{1-p}$ so inference requires no scaling. Acts as implicit ensemble / regularizer.
  6. **Gradient Clipping (for Exploding Gradients):** If $\|g\|_2 > \theta$, rescale $g \leftarrow \frac{\theta}{\|g\|_2} g$.

---

## 3. Convolutional Neural Networks (CNNs)

Exploits **local connectivity**, **spatial weight sharing** (equivariance to translation), and **hierarchical pooling**.

### Essential Exam Formulas
Given input tensor $H_{\text{in}} \times W_{\text{in}} \times C_{\text{in}}$, $K$ kernels of spatial size $F_h \times F_w$, padding $P$, stride $S$, dilation $D$ (default $D=1$):
1. **Output Spatial Dimensions:**
   $$H_{\text{out}} = \left\lfloor \frac{H_{\text{in}} + 2P - D(F_h - 1) - 1}{S} \right\rfloor + 1$$
   *(For standard $D=1, F_h=F$: $\lfloor \frac{H_{\text{in}} - F + 2P}{S} \rfloor + 1$. "Same" padding for $S=1$, odd $F$: $P = \frac{F-1}{2}$.)*
2. **Trainable Parameter Counts:**
   - **Conv2D Layer:** $K \cdot \big(F_h \cdot F_w \cdot C_{\text{in}} + 1\big)$ (omit $+1$ if `bias=False`, e.g., right before BatchNorm!).
   - **BatchNorm Layer:** $2 \cdot C$ learnable parameters ($\gamma, \beta$ per channel) + $2 \cdot C$ non-trainable running stats ($\mu, \sigma^2$).
   - **Pooling Layer (Max / Avg / Global Average Pooling):** **$0$ trainable parameters**!
   - **Dense / FC Layer:** $(N_{\text{in}} + 1) \cdot N_{\text{out}}$.
3. **Receptive Field Recurrence:** Let $r_\ell$ be receptive field at layer $\ell$ and $j_\ell = \prod_{i=1}^\ell S_i$ be cumulative stride ($r_0 = 1, j_0 = 1$):
   $$r_\ell = r_{\ell-1} + (F_\ell - 1)\cdot j_{\ell-1}$$
   *(E.g., two stacked $3\times 3$ stride-1 convs have $r_2 = 1 + 2 + 2 = 5$ — identical receptive field to one $5\times 5$ conv, but with $2(9C^2) = 18C^2 < 25C^2$ parameters and double non-linearity!)*

> [!NOTE]
> **Worked CNN Shape & Parameter Sanity Check**
> Take RGB input $32 \times 32 \times 3$ into $K = 6$ filters of size $5 \times 5$ with $P = 0, S = 1$: output size is $(\lfloor (32 - 5 + 0)/1 \rfloor + 1) = 28 \implies 28 \times 28 \times 6$, with $6 \times (5 \cdot 5 \cdot 3 + 1) = 456$ trainable parameters!

---

## 4. Recurrent Neural Networks (RNN / LSTM / GRU) & Transformers

### A. Vanilla RNN & Backpropagation Through Time (BPTT)
$$h_t = \tanh(W_{hh} h_{t-1} + W_{xh} x_t + b_h), \qquad \hat{y}_t = \operatorname{Softmax}(W_{hy} h_t + b_y)$$
In BPTT (for column vector $h_t$, since $\frac{\partial h_k}{\partial h_{k-1}} = \operatorname{diag}(1 - h_k^2) W_{hh}$):
$$\frac{\partial \mathcal{L}_T}{\partial h_t} = \left(\prod_{k=t+1}^T W_{hh}^T \operatorname{diag}(1 - h_k^2)\right) \frac{\partial \mathcal{L}_T}{\partial h_T}$$
Repeated multiplication causes **vanishing gradients** when the largest singular value satisfies $\sigma_{\max}(W_{hh}) < 1$ (since $|\tanh'(z)| = 1 - h_k^2 \le 1$) and **exploding gradients** when the spectral radius $\rho(W_{hh}) > 1$.

### B. LSTM (Long Short-Term Memory) — Additive Cell Highway
Introduces cell state $c_t$ updated additively via forget $f_t$, input $i_t$, and output $o_t$ gates ($\sigma$: sigmoid):
$$\begin{aligned}
f_t &= \sigma(W_f [h_{t-1}, x_t] + b_f), & i_t &= \sigma(W_i [h_{t-1}, x_t] + b_i), & \tilde{c}_t &= \tanh(W_c [h_{t-1}, x_t] + b_c) \\
c_t &= f_t \odot c_{t-1} + i_t \odot \tilde{c}_t, & o_t &= \sigma(W_o [h_{t-1}, x_t] + b_o), & h_t &= o_t \odot \tanh(c_t)
\end{aligned}$$
When $f_t \approx 1$, $\frac{\partial c_t}{\partial c_{t-1}} \approx f_t \approx 1$, allowing error gradients to flow across hundreds of time steps (constant error carousel!).
- *GRU simplification:* Merges cell & hidden state into $h_t$, using only 2 gates (update $z_t$ and reset $r_t$).

### C. Self-Attention & Transformers (Vaswani et al., 2017)
Given sequence matrix $X \in \mathbb{R}^{T \times d_{\text{model}}}$, project to Queries $Q = X W_Q$, Keys $K = X W_K$ ($\in \mathbb{R}^{T \times d_k}$), and Values $V = X W_V$ ($\in \mathbb{R}^{T \times d_v}$):
$$\operatorname{Attention}(Q, K, V) = \operatorname{Softmax}\!\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$
- **Why Divide by $\sqrt{d_k}$? (Classic Oral/Written Proof):**
  If components of $q, k \in \mathbb{R}^{d_k}$ are independent zero-mean unit-variance random variables, then $\mathbb{E}[q^T k] = 0$ and $\operatorname{Var}(q^T k) = \sum_{i=1}^{d_k} \operatorname{Var}(q_i k_i) = d_k$. Dividing by $\sqrt{d_k}$ restores **unit variance $\operatorname{Var}(q^T k / \sqrt{d_k}) = 1$**, preventing large $d_k$ from pushing Softmax into near-zero gradient saturation!
- **Multi-Head Attention:** $\operatorname{MHA}(X) = \operatorname{Concat}(\text{head}_1, \dots, \text{head}_h) W_O$ attends jointly to multiple representation subspaces.
- **Complexity vs. RNN:** Self-attention takes $O(T^2 d)$ time with **$O(1)$ sequential path length** between any two tokens (parallelizable!), whereas RNN takes $O(T d^2)$ time with $O(T)$ sequential depth.
- **Positional Encoding:** Necessary because self-attention without masking/PE is **permutation-equivariant**!
