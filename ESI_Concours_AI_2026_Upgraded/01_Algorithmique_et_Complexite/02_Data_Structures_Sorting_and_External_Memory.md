---
title: Data Structures, Sorting Lower Bounds, and External Memory (B-Trees & Hashing)
aliases:
  - Data Structures
  - Sorting Lower Bound
  - B-Trees
  - Hashing
  - Union-Find
tags:
  - algo-complexity
  - data-structures
  - sorting
  - b-trees
  - hashing
  - esi-concours
module: ALSDS / SFSD / CRP
importance: high
status: complete
---

# Data Structures, Sorting Lower Bounds, and External Memory

> [!IMPORTANT]
> **Exam Focus — Épreuve Commune, Coeff 1 | Tier 2 (ESI ALSDS / SFSD / CRP, 1h30–2h00)**
> ESI algorithm exams frequently combine structural invariants with exact complexity proofs: why comparison sorting is $\Omega(n \log n)$, why `build_heap` is $\Theta(n)$ (not $O(n\log n)$), why Union-Find with rank + path compression beats naive trees, and how $B$-Trees / $B^+$-Trees / Dynamic Hashing / `TOF`/`LOF` minimize disk I/O in **SFSD**.

## Prerequisites & Connections
- [Asymptotic Analysis & Amortized Proofs](01_Asymptotic_Analysis_Recurrences_and_Amortized.md)
- [Dynamic Programming & Greedy Algorithms](03_Dynamic_Programming_and_Greedy_Proofs.md)
- [Graph Algorithms (Kruskal / Priority Queues)](04_Graph_Algorithms_Shortest_Paths_and_Network_Flows.md)
- [Complexity & Algorithms Mindmap](../00_Mindmaps/Complexity_and_Algorithms_Mindmap.md)

> [!NOTE]
> **Big Picture & Intuitive Mental Model**
> Every data structure is a trade-off between **where data lives** (contiguous RAM array vs. linked disk blocks) and **which operation you need fast** (random access, min/max extraction, range scan, or $O(1)$ lookup). On disk (`SFSD`), reducing tree height from $20$ to $3$ via a $B^+$-tree saves $100{,}000\times$ more time than micro-optimizing CPU loops!

---

## 1. Comparison Sorting & The $\Omega(n \log n)$ Lower Bound

### Theorem (Decision-Tree Lower Bound)
Any deterministic (or randomized, in expectation) comparison-based sorting algorithm requires $\Omega(n \log n)$ comparisons in the worst case.

**Proof:**
1. Model the algorithm on an input of $n$ distinct elements as a binary **decision tree** where each internal node performs a binary comparison $a_i \le a_j$ and each leaf outputs a permutation $\pi \in S_n$.
2. Because all $n!$ permutations are valid distinct outputs, the tree must contain at least $L \ge n!$ leaves.
3. A binary tree of height $h$ (worst-case number of comparisons) has at most $2^h$ leaves. Thus:
   $$2^h \ge L \ge n! \implies h \ge \log_2(n!)$$
4. By Stirling's approximation (or pairing $k \ge n/2$):
   $$h \ge \log_2(n!) = n \log_2 n - n \log_2 e + \Theta(\log n) = \Omega(n \log n) \quad \blacksquare$$

### Sorting Algorithms Comparison

| Algorithm | Best | Average | Worst | Extra Space | Stable? | Key Exam Remark |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MergeSort** | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(n)$ (arrays), $O(\log n)$ (lists) | Yes | Optimal for external sorting & linked lists |
| **QuickSort** | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $O(\log n)$ avg, $O(n)$ worst | No | Randomized pivot gives $\mathbb{E}[T(n)] = O(n \log n)$ |
| **HeapSort** | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(1)$ | No | In-place worst-case optimal; poor cache locality |
| **Insertion Sort** | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Linear on nearly sorted ($O(n + I)$, $I$ = inversions) |
| **Bubble Sort** | $\Theta(n)$ (early exit) | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | Yes | Educational baseline; dominated by Insertion Sort |
| **Counting Sort** | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | $O(n + k)$ | Yes | Non-comparative; keys in $\{0,\dots,k-1\}$ |
| **Radix Sort** | $\Theta(d(n+b))$ | $\Theta(d(n+b))$ | $\Theta(d(n+b))$ | $O(n + b)$ | Yes | $d = \lceil \log_b U \rceil$; $O(n)$ if $U = n^{O(1)}$ and $b=n$ |

### Proof: Randomized QuickSort Expected Time $O(n \log n)$
Let $z_1 < z_2 < \dots < z_n$ be the sorted elements. Indicator $X_{ij} = \mathbb{1}[z_i \text{ is compared to } z_j]$.
Elements $z_i$ and $z_j$ are compared **iff** the first pivot chosen from $\{z_i, z_{i+1}, \dots, z_j\}$ is either $z_i$ or $z_j$:
$$\Pr[X_{ij} = 1] = \frac{2}{j - i + 1}$$
By linearity of expectation:
$$\mathbb{E}\!\left[\sum_{i=1}^{n-1}\sum_{j=i+1}^n X_{ij}\right] = \sum_{i=1}^{n-1} \sum_{k=1}^{n-i} \frac{2}{k+1} < 2n \sum_{k=1}^n \frac{1}{k} = 2n H_n = \Theta(n \log n)$$

### Canonical Pseudo-Code & Loop Invariant Proofs (CLRS / ESI ALSDS)

#### 1. Binary Search (`BinarySearch(A, n, key)`)
```text
BinarySearch(A[0..n-1], key):
    low := 0; high := n - 1
    while low <= high:
        mid := floor((low + high) / 2)
        if A[mid] == key:
            return mid
        else if A[mid] < key:
            low := mid + 1
        else:
            high := mid - 1
    return -1
```
- **Loop Invariant:** At the start of each `while` iteration, if `key` exists in sorted array $A[0..n-1]$, then `key` lies in the subarray $A[\text{low}..\text{high}]$.
- **Initialization:** Prior to iteration 1, $\text{low}=0, \text{high}=n-1$, so $A[\text{low}..\text{high}] = A[0..n-1]$ trivially preserves the invariant.
- **Maintenance:** Assume the invariant holds before inspecting $\text{mid} = \lfloor(\text{low}+\text{high})/2\rfloor$. If $A[\text{mid}] = \text{key}$, the function immediately returns the exact index. If $A[\text{mid}] < \text{key}$, sortedness guarantees $\forall k \in [\text{low}, \text{mid}],\ A[k] \le A[\text{mid}] < \text{key}$, so setting $\text{low} := \text{mid}+1$ confines any occurrence of $\text{key}$ to $A[\text{mid}+1..\text{high}]$. Symmetrically, if $A[\text{mid}] > \text{key}$, setting $\text{high} := \text{mid}-1$ confines $\text{key}$ to $A[\text{low}..\text{mid}-1]$.
- **Termination:** The search interval length $(\text{high}-\text{low}+1)$ strictly halves on every non-returning step, ensuring termination in $\le \lfloor \log_2 n \rfloor + 1$ iterations. If the loop exits with $\text{low} > \text{high}$, $A[\text{low}..\text{high}]$ is empty, so by the invariant $\text{key}$ is absent and returning $-1$ is correct. $\blacksquare$

#### 2. Insertion Sort (`InsertionSort(A, n)`)
```text
InsertionSort(A[0..n-1]):
    for j := 1 to n - 1:
        key := A[j]
        i := j - 1
        while i >= 0 and A[i] > key:
            A[i + 1] := A[i]
            i := i - 1
        A[i + 1] := key
```
- **Loop Invariant (Outer `for` loop):** At the start of iteration $j$, the prefix $A[0..j-1]$ contains the elements originally in $A[0..j-1]$, arranged in sorted non-decreasing order.
- **Initialization:** For $j = 1$, $A[0..0]$ has a single element, which is trivially sorted and matches the original $A[0]$.
- **Maintenance:** The inner `while` loop shifts elements $A[j-1], A[j-2], \dots$ strictly greater than $\text{key}$ one slot right until $i = -1$ or $A[i] \le \text{key}$, then inserts $\text{key}$ at $A[i+1]$. Thus $A[0..j]$ contains the original $j+1$ elements in non-decreasing order before $j$ increments to $j+1$.
- **Termination:** The loop terminates when $j = n$, proving that $A[0..n-1]$ is a sorted permutation of the original array! $\blacksquare$

#### 3. QuickSort Lomuto Partition (`LomutoPartition(A, p, r)`)
```text
LomutoPartition(A, p, r):
    x := A[r]              // Pivot
    i := p - 1
    for j := p to r - 1:
        if A[j] <= x:
            i := i + 1
            swap(A[i], A[j])
    swap(A[i + 1], A[r])
    return i + 1
```
- **Loop Invariant:** At the start of each iteration $j \in \{p, \dots, r\}$:
  1. $\forall k \in [p, i]:\ A[k] \le x$ (`<= pivot` region).
  2. $\forall k \in [i+1, j-1]:\ A[k] > x$ (`> pivot` region).
  3. $A[r] = x$.
- **Initialization:** Before $j = p$, $i = p-1$, so both $[p..i]$ and $[i+1..j-1]$ are empty (clauses 1–2 hold vacuously) and $A[r] = x$.
- **Maintenance:** If $A[j] > x$, incrementing $j$ appends $A[j]$ to $[i+1..j-1]$, preserving clauses 1–2. If $A[j] \le x$, incrementing $i$ and swapping $A[i]$ (which belonged to $[i+1..j-1]$ and exceeded $x$, or $i=j$) with $A[j]$ places a value $\le x$ at $A[i]$ and a value $> x$ at $A[j]$ (unless $i=j$), preserving all three clauses upon $j \leftarrow j + 1$.
- **Termination:** When $j = r$, every element in $A[p..r-1]$ has been partitioned into $A[p..i] \le x$ and $A[i+1..r-1] > x$. The final `swap(A[i+1], A[r])` places pivot $x$ at index $q = i + 1$ with $\forall k < q,\ A[k] \le A[q]$ and $\forall k > q,\ A[k] > A[q]$. $\blacksquare$
*(Note: **Hoare Partition** moves two pointers $i$ from $p-1$ and $j$ from $r+1$ inward until $i \ge j$, performing $\sim 3\times$ fewer swaps on average and avoiding $O(n^2)$ degradation when all keys are equal!)*

---

## 2. Binary Heaps & Proof of $\Theta(n)$ `Build-Heap`

A binary **Max-Heap** stored in a 1-indexed array $A[1..n]$ satisfies $A[\lfloor i/2 \rfloor] \ge A[i]$ with height $H = \lfloor \log_2 n \rfloor$.
- **`SiftDown` (`Max-Heapify`):** Fixes violation at node $i$ by swapping down with larger child: $O(h_i)$ where $h_i$ is node height, worst-case $O(\log n)$.
- **`Build-Heap` (Floyd's Bottom-Up Algorithm):** Calls `Max-Heapify(A, n, i)` for $i = \lfloor n/2 \rfloor$ down to $1$.

### Proof that `Build-Heap` is $\Theta(n)$
At height $h \in \{0, 1, \dots, \lfloor \log_2 n \rfloor\}$, there are at most $\lceil n / 2^{h+1} \rceil$ nodes, each costing at most $O(h)$ in `SiftDown`:
$$T_{\text{build}}(n) \le \sum_{h=0}^{\lfloor \log_2 n \rfloor} \left\lceil \frac{n}{2^{h+1}} \right\rceil c\,h \le c\,n \sum_{h=0}^{\infty} \frac{h}{2^{h+1}} + O(\log^2 n)$$
Recall $\sum_{h=0}^\infty h x^h = \frac{x}{(1-x)^2}$ for $|x| < 1$. Setting $x = \frac{1}{2}$:
$$\sum_{h=0}^\infty \frac{h}{2^{h+1}} = \frac{1}{2} \sum_{h=0}^\infty \frac{h}{2^h} = \frac{1}{2} \cdot \frac{1/2}{(1 - 1/2)^2} = 1 \implies T_{\text{build}}(n) = \Theta(n) \quad \blacksquare$$

---

## 3. Search Trees & External Memory (SFSD & CRP)

> [!NOTE]
> **Why Search Trees Split Into In-Memory BSTs vs. Disk $B^+$-Trees**
> Reading 1 node from RAM takes nanoseconds, whereas reading 1 disk block takes milliseconds (~$10^5\times$ slower). Therefore, **in-memory BSTs** branch 2 ways per node ($O(\log_2 n)$ steps), while **on-disk B-Trees / $B^+$-Trees** pack $N \approx 100$–$500$ keys into one disk page so height shrinks to $h \le 3$–$4$ disk reads for millions of records!

### A. Balanced Binary Search Trees (Concept for `CRP` Search & Priority Structures)
- **Binary Search Tree (BST) Invariant:** Every key in `u.left` is strictly smaller than `u.key`, and every key in `u.right` is strictly larger; inorder traversal yields sorted order in $O(n)$.
- **Why Height Balance Matters:** Unbalanced insertion of sorted keys degenerates into a chain of height $h = n$ ($O(n)$ search); self-balancing invariants guarantee height $h = O(\log_2 n)$ so search, insert, and delete stay logarithmic in RAM.

### B. B-Trees and $B^+$-Trees (ESI SFSD Core)
> [!NOTE]
> **Intuition: Why $B^+$-Trees Beat B-Trees in Real Databases**
> In a plain **B-Tree**, data records/pointers live inside internal nodes too, taking up precious block space. In a **$B^+$-Tree**, internal nodes store *only lightweight routing keys* (higher branching order $N \implies$ shallower height $h$), while **all data pointers sit in linked leaves**—making both point lookups and `BETWEEN a AND b` range scans ultra-fast!

A **B-Tree of order $N$** (notation Hidouci/ESI: max $N$ children per node, max $N-1$ keys per node; minimal degree $t = \lceil N/2 \rceil$):
1. Every node except the root has at least $\lceil N/2 \rceil$ children (i.e., $\ge \lceil N/2 \rceil - 1$ keys, $\ge 50\%$ fill).
2. Root has at least $2$ children (unless tree is a single node with $\ge 1$ key).
3. All leaves reside at the exact same depth (level $h$, with root at level $1$, so every root-to-leaf search performs $h$ block reads).
4. Internal node with $k$ keys has $k+1$ pointers separating key intervals.

**Height & Disk I/O Bound:**
With minimum branching $d = \lceil N/2 \rceil$, level $\ell \ge 1$ has $\ge 2 d^{\ell-1}$ nodes, each with $\ge d - 1$ keys:
$$n \ge 1 + 2(d-1)\sum_{i=0}^{h-2} d^i = 2 d^{h-1} - 1 \implies h \le 1 + \log_d\!\left(\frac{n+1}{2}\right) = O(\log_N n)$$
- **Search / Insert / Delete:** $O(h) = O(\log_N n)$ disk reads/writes (since block size $B \propto N$, this is $O(\log_B n)$ I/Os).
- **Insertion Overflow:** Split full node of $N$ keys around median key, promoting median upward (cascades at most $h$ times).
- **Deletion Underflow:** Replace internal key by inorder predecessor/successor in a leaf; if leaf drops below $\lceil N/2 \rceil - 1$ keys, **redistribute** (borrow from sibling with $> 50\%$ occupancy) or **merge** (fuse two $\le 50\%$-full siblings + parent separator key, cascading upward).
- **$B^+$-Tree vs. B-Tree:** In a $B^+$-Tree, **all data records / pointers reside exclusively in leaves**, leaves are doubly linked sequentially (making range queries $[a, b]$ cost $O(\log_B n + k/B)$ I/Os), and internal nodes store only routing separator keys (higher fan-out $N_{\text{int}} \implies$ smaller height $h$).
- **$B^*$-Tree:** Maintains $\ge 2/3$ occupancy (redistributes with sibling before splitting 2 full nodes into 3 nodes).

> [!NOTE]
> **Worked ESI Exam Calculation (`SFSD 2025–2026` Final Blueprint)**
> Suppose block size $= 8192$ B, key $= 12$ B, child/record pointer $= 8$ B, header `nb` $= 2$ B, and $800{,}000$ records live in a $B^+$-tree at $60\%$ leaf fill:
> 1. **Internal node max keys $k$:** $k \cdot 12 + (k+1)\cdot 8 + 2 \le 8192 \implies 20k \le 8182 \implies k = 409$ keys, order $m = 410$.
> 2. **Leaf capacity $k'$ & leaves needed at $60\%$ fill:** Each leaf entry stores a `(key, record-ptr)` pair ($12 + 8$ B) plus `nb` ($2$ B) and next-leaf pointer ($8$ B): $20k' + 10 \le 8192 \implies k' = 409$ entries/leaf. At $60\%$ fill: $\lfloor 409 \times 0.6 \rfloor = 245$ entries/leaf $\implies \lceil 800{,}000 / 245 \rceil = 3266$ leaves.
> 3. **Minimum height (full internal nodes):** Each internal node fans out $410$, so $410^2 = 168{,}100 > 3266 \implies$ root + 1 internal level + leaves = **$h = 3$ node levels** (edge depth $H = 2$).

---

## 4. Hashing & Dynamic Hashing (SFSD)

> [!NOTE]
> **Intuition: Mailbox Sorting & Why Dynamic Hashing Avoids Rebuilding Everything**
> A hash function maps a key straight to a bucket index in $O(1)$ like sorting mail into numbered boxes. If a static file gets too full ($\alpha \to 1$), resizing doubles the whole file at once ($O(n)$ freeze). **Dynamic hashing** (`Extendible` / `Linear`) splits **only one overflowing bucket at a time**, keeping disk writes smooth as data grows.

### A. Universal Hashing (Carter & Wegman)
A family $\mathcal{H}$ of hash functions $U \to \{0,\dots,m-1\}$ is **universal** if for any distinct $x \ne y \in U$:
$$\Pr_{h \sim \mathcal{H}}[h(x) = h(y)] \le \frac{1}{m}$$
*Standard construction:* Pick prime $p \ge |U|$, $a \in \{1,\dots,p-1\}$, $b \in \{0,\dots,p-1\}$ uniformly:
$$h_{a,b}(x) = ((ax + b) \bmod p) \bmod m$$
**Expected Lookup Time (Chaining):** For $n$ keys stored in $m$ buckets (load factor $\alpha = n/m$), expected chain length is $\mathbb{E}[n_{h(x)}] \le 1 + \alpha = O(1)$ when $m = \Theta(n)$, even against adversarial key sets!

### B. Collision Resolution & Dynamic Hashing (SFSD)
- **Static Collision Methods:**
  - *Linear Probing (Essai Linéaire):* $h_i(k) = (h(k) + i) \bmod m$. Suffers from *primary clustering*; expected probes $\approx \frac{1}{2}(1 + \frac{1}{1-\alpha})$ (successful) and $\frac{1}{2}(1 + \frac{1}{(1-\alpha)^2})$ (unsuccessful).
  - *Double Hashing:* $h_i(k) = (h_1(k) + i \cdot h_2(k)) \bmod m$ with $\gcd(h_2(k), m) = 1$. Eliminates secondary clustering.
  - *Internal / External Chaining:* Links synonyms inside overflow zones or separate overflow blocks (`SFSD` primary/overflow files).
- **Dynamic Hashing (`SFSD` Ch. 5):** Avoids global rehashing ($O(n)$ spike) as file grows:
  - *Extendible Hashing (Fagin):* Directory of size $2^d$ (global depth $d$), each bucket has local depth $d' \le d$. Bucket overflow splits only that bucket ($d' \leftarrow d'+1$); doubles directory only when $d' > d$. Lookup = 1–2 disk reads.
  - *Linear Hashing (Litwin):* Uses $h_i(k) = k \bmod (2^i M)$ and split pointer $p \in [0, 2^i M - 1]$; splits bucket $p$ sequentially on load threshold (no directory needed!).

---

## 5. Disjoint-Set Union (Union-Find)

> [!NOTE]
> **Intuition: Tracking Connected Components in Kruskal's MST**
> Think of each group as a club led by one captain (`parent[root] = root`). *Union by rank* always hangs the smaller tree under the bigger tree's captain; *path compression* makes every visited member point straight to the captain during `Find`, flattening trees to nearly depth 1!

Maintains a partition of $n$ elements with `MakeSet`, `Find(x)`, `Union(x, y)`.
- **Heuristics:**
  1. *Union by Rank (or Size):* Always attach shorter tree's root under taller tree's root ($\text{rank}(r) \le \lfloor \log_2 n \rfloor$).
  2. *Path Compression:* During `Find(x)`, make every visited node point directly to the root.
- **Theorem (Tarjan, 1975):** A sequence of $m$ `MakeSet`/`Find`/`Union` operations on $n$ elements runs in:
  $$O(m \cdot \alpha(n))$$
  where $\alpha(n) = \min\{k : A_k(1) \ge n\}$ is the inverse Ackermann function ($\alpha(n) \le 4$ for all $n \le 2^{2^{2^{65536}}}$).

### C-Style Pointer / Array Reference (Exam Ready)
```c
int find_set(int parent[], int x) {
    if (parent[x] != x)
        parent[x] = find_set(parent, parent[x]); // Path compression
    return parent[x];
}

void union_sets(int parent[], int rank[], int x, int y) {
    int rx = find_set(parent, x), ry = find_set(parent, y);
    if (rx == ry) return;
    if (rank[rx] < rank[ry]) parent[rx] = ry;
    else if (rank[rx] > rank[ry]) parent[ry] = rx;
    else { parent[ry] = rx; rank[rx]++; }
}
```

---

## 6. Static Array/Record Discipline & SFSD File Organizations (`ALSDS` / `SFSD`)

### A. Static Arrays, Matrices, Records & Modularity (`ESI ALSDS`)
- **Contiguous Array vs. Record (`Enregistrement`):** Static 1D arrays give $O(1)$ indexed access (`base + i * elem_size`), 2D matrices `M[r][c]` lay out elements linearly in row-major order `i * cols + j`, and fixed-capacity record tables track logical count $N \le N_{\max}$ alongside insertion/deletion shifts ($O(N)$ worst-case in sorted arrays, $O(1)$ append in unsorted arrays).
- **ESI `ALSDS` Exam Method (Interface / Analysis / Algorithm Discipline):**
  1. Always declare explicit input/output types and parameter modes (`Donnée`, `Résultat`, `Donnée/Résultat`).
  2. Separate sub-problems cleanly into small single-purpose procedures/functions (unless an exam explicitly forbids modularity!).
  3. Trace loops with an explicit **execution trace table** (*tableau de déroulement*) tracking every variable on each iteration (`ALSDS CI 2025–2026`).

### B. Sequential File Structures & Block I/O Costs (Prof. Hidouci `SFSD`)
Let $N$ be the number of records, $b$ the blocking factor (max records/block), $n_b = \lceil N / b \rceil$ the number of data blocks, and $L / E$ denote disk block Read (`LireDir`) / Write (`EcrireDir`) accesses:

| File Model | Organization (`T`=Contiguous Table, `L`=Linked Blocks, `O`=Ordered, `F`=Fixed, `V`=Variable, `C`=Spanned) | Search Cost | Insertion Cost | Deletion Cost |
| :--- | :--- | :--- | :--- | :--- |
| **`TOF`** | Contiguous blocks, Ordered, Fixed-size records | $O(\log_2 n_b)$ ($L$) via binary search | $O(n_b)$ ($L + E$) due to record shifting | Logical ($1 L + 1 E$); Physical $O(n_b)$ |
| **`TŌF`** | Contiguous blocks, Unordered, Fixed-size records | $O(n_b)$ ($n_b / 2$ avg) | **$O(1)$** ($1 L + 1 E$ at tail!) | Logical $O(n_b)$ search + $1 E$; swap-last $O(1)$ after found |
| **`LOF` / `LOVC`** | Linked blocks, Unordered (`LŌF`) or Ordered (`LOF`), Fixed or Variable (`C` = *Chevauchement* across blocks) | $O(n_b)$ sequential block chain | $O(n_b)$ if ordered (split block on overflow, zero global shift!) | $O(n_b)$ + update block link / logical tombstone |
| **Dense / Non-Dense Index** | Primary index fits in RAM or $k$-level block index; **Non-dense** (1 entry/block) for ordered files vs **Dense** (1 entry/record) for unordered | $O(\log_2 n_{\text{idx}}) + 1 L$ (or $1 L$ if index in RAM!) | Index update + data block write | Index + data update |

- **Load Factor (*Taux de chargement*):** $\alpha = \frac{N}{n_b \cdot b}$ (triggers periodic file reorganization when logical deletions drop active occupancy below threshold).
- **External Sorting (Multi-Way Merge Sort):** Phase 1 creates $\lceil n_b / M \rceil$ sorted runs of size $M$ RAM blocks ($2 n_b$ I/Os); Phase 2 performs $(M-1)$-way merge in $\lceil \log_{M-1}(n_b/M) \rceil$ passes, totaling $2 n_b \left(1 + \lceil \log_{M-1}(n_b / M) \rceil\right)$ I/Os.

> [!TIP]
> **Common SFSD Exam Traps**
> - **Forgetting the header read/write or counting RAM operations as disk I/Os:** In `SFSD`, RAM array comparisons inside a loaded buffer cost $0$ I/Os; only `LireDir`/`EcrireDir` (plus header load/save if asked) count!
> - **Using `TOF` without bulk loading factor $\alpha < 1$:** Bulk loading a sorted `TOF` at $\alpha = 75\%$ leaves free slots in each block so early insertions avoid inter-block shifting.
