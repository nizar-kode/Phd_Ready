"""Automated mathematical & algorithmic assertions for worked examples in ESI_Concours_AI_2026_Upgraded."""

from __future__ import annotations

import heapq
import math
import unittest
from collections import deque
from itertools import combinations

import numpy as np


class TestWorkedExamSolutions(unittest.TestCase):
    """Verify numerical and algorithmic invariants for ESI Concours worked problems."""

    def test_knapsack_dp_and_bnb_bound(self) -> None:
        """Verify 0/1 Knapsack DP table and Dantzig fractional upper bound."""
        items = [(2, 12), (1, 10), (3, 20), (2, 15)]
        capacity = 5
        dp = [[0] * (capacity + 1) for _ in range(len(items) + 1)]
        for i, (w, v) in enumerate(items, 1):
            for c in range(capacity + 1):
                dp[i][c] = (
                    dp[i - 1][c] if w > c else max(dp[i - 1][c], v + dp[i - 1][c - w])
                )
        self.assertEqual(dp[4], [0, 10, 15, 25, 30, 37])
        self.assertEqual(12 + 10 + 15, 37)
        self.assertAlmostEqual(10 + 15 + (2 / 3) * 20, 38.3333333333, places=6)

    def test_edmonds_karp_max_flow_min_cut(self) -> None:
        """Verify Edmonds-Karp max flow value and min-cut saturation."""
        edges = [
            ("s", "a", 8),
            ("s", "b", 6),
            ("a", "b", 2),
            ("a", "c", 4),
            ("b", "d", 5),
            ("c", "t", 6),
            ("d", "c", 3),
            ("d", "t", 3),
        ]
        cap: dict[tuple[str, str], int] = {}
        adj: dict[str, list[str]] = {}
        for u, v, c in edges:
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
            cap[(u, v)] = c
            cap.setdefault((v, u), 0)
        flow = 0
        settled_s: set[str] = set()
        while True:
            parent: dict[str, str | None] = {"s": None}
            q = deque(["s"])
            while q and "t" not in parent:
                u = q.popleft()
                for v in adj[u]:
                    if v not in parent and cap[(u, v)] > 0:
                        parent[v] = u
                        q.append(v)
            if "t" not in parent:
                settled_s = set(parent.keys())
                break
            b = float("inf")
            v = "t"
            while v != "s":
                p = parent[v]
                assert p is not None
                b = min(b, cap[(p, v)])
                v = p
            v = "t"
            while v != "s":
                u = parent[v]
                assert u is not None
                cap[(u, v)] -= int(b)
                cap[(v, u)] += int(b)
                v = u
            flow += int(b)
        self.assertEqual(flow, 9)
        self.assertEqual(settled_s, {"s", "a", "b"})
        cut_cap = sum(c for u, v, c in edges if u in settled_s and v not in settled_s)
        self.assertEqual(cut_cap, 9)

    def test_masd_quadratic_gd_and_nag(self) -> None:
        """Verify MASD quadratic Hessian eigenvalues, optimal step, and contraction rate."""
        b_mat = np.array([[1.0, 0.0], [0.0, 2.0], [1.0, 2.0]])
        y_vec = np.array([2.0, 2.0, 4.0])
        a_mat = b_mat.T @ b_mat
        np.testing.assert_allclose(a_mat, np.array([[2.0, 2.0], [2.0, 8.0]]))
        eigs = np.linalg.eigvalsh(a_mat)
        self.assertAlmostEqual(eigs[0], 5.0 - math.sqrt(13.0), places=9)
        self.assertAlmostEqual(eigs[1], 5.0 + math.sqrt(13.0), places=9)
        tau_star = 2.0 / (eigs[0] + eigs[1])
        self.assertAlmostEqual(tau_star, 0.2, places=9)
        rho = (eigs[1] - eigs[0]) / (eigs[1] + eigs[0])
        self.assertAlmostEqual(rho, math.sqrt(13.0) / 5.0, places=9)
        x_star = np.linalg.solve(a_mat, b_mat.T @ y_vec)
        np.testing.assert_allclose(x_star, np.array([2.0, 1.0]))

    def test_svm_kkt_worked_examples(self) -> None:
        """Verify Hard-Margin SVM KKT margins across worked note examples."""
        w1 = np.array([0.0, 2.0])
        b1 = -1.0
        pts1 = [((1, 1), 1), ((2, 2), 1), ((0, 0), -1), ((1, 0), -1)]
        for x, y in pts1:
            self.assertGreaterEqual(y * (np.dot(w1, x) + b1), 1.0 - 1e-12)
        w2 = np.array([0.0, 1.0])
        b2 = -1.0
        pts2 = [((0, 0), -1), ((2, 0), -1), ((2, 2), 1)]
        for x, y in pts2:
            self.assertAlmostEqual(y * (np.dot(w2, x) + b2), 1.0)

    def test_adaboost_pca_em_qlearning_auc(self) -> None:
        """Verify AdaBoost, PCA eigenvalues, 1D GMM EM step, Q-learning, and ROC-AUC."""
        eps1 = 0.2
        alpha1 = 0.5 * math.log((1 - eps1) / eps1)
        z1 = 2 * math.sqrt(eps1 * (1 - eps1))
        self.assertAlmostEqual(alpha1, math.log(2), places=9)
        self.assertAlmostEqual(z1, 0.8, places=9)
        w_corr = 0.2 * math.exp(-alpha1) / z1
        w_wrong = 0.2 * math.exp(alpha1) / z1
        self.assertAlmostEqual(w_corr, 0.125, places=9)
        self.assertAlmostEqual(w_wrong, 0.5, places=9)

        x_mat = np.array([[3.0, 1.0], [-3.0, -1.0], [1.0, 3.0], [-1.0, -3.0]])
        cov = (x_mat.T @ x_mat) / 4.0
        evals, _ = np.linalg.eigh(cov)
        np.testing.assert_allclose(evals, np.array([2.0, 8.0]))

        def pdf(x: float, mu: float, var: float = 1.0) -> float:
            return math.exp(-0.5 * (x - mu) ** 2 / var) / math.sqrt(2 * math.pi * var)

        xs = [1.0, 2.0, 5.0, 6.0]
        gammas = [
            0.5 * pdf(x, 1.5) / (0.5 * pdf(x, 1.5) + 0.5 * pdf(x, 5.5)) for x in xs
        ]
        n1 = sum(gammas)
        mu1_new = sum(g * x for g, x in zip(gammas, xs)) / n1
        self.assertAlmostEqual(gammas[1], 0.9975273768, places=6)
        self.assertAlmostEqual(mu1_new, 1.5038224294, places=6)

        q_new = (1 - 0.5) * 3.0 + 0.5 * (-1.0 + 0.9 * 4.0)
        self.assertAlmostEqual(q_new, 2.8, places=9)

        scores = [0.9, 0.8, 0.4, 0.3, 0.1]
        labels = [1, 0, 1, 0, 0]
        pos = [s for s, y in zip(scores, labels) if y == 1]
        neg = [s for s, y in zip(scores, labels) if y == 0]
        wins = sum(
            (1.0 if sp > sn else 0.5 if sp == sn else 0.0) for sp in pos for sn in neg
        )
        auc = wins / (len(pos) * len(neg))
        self.assertAlmostEqual(auc, 5 / 6, places=9)

    def test_soft_margin_svm_primal_dual_c025(self) -> None:
        """Verify Soft-Margin SVM (C=0.25) primal and dual strong duality equality."""
        c_reg = 0.25
        best_dual = -1e9
        best_a = None
        for i in range(251):
            a1 = i * 0.001
            for j in range(251):
                a2 = j * 0.001
                a3 = a1 + a2
                if a3 <= c_reg + 1e-12:
                    ld = 2 * (a1 + a2) - 4 * a1**2 - 4 * a1 * a2 - 2 * a2**2
                    if ld > best_dual:
                        best_dual = ld
                        best_a = (a1, a2, a3)
        self.assertIsNotNone(best_a)
        assert best_a is not None
        self.assertAlmostEqual(best_a[0], 0.0, places=6)
        self.assertAlmostEqual(best_a[1], 0.25, places=6)
        self.assertAlmostEqual(best_a[2], 0.25, places=6)
        self.assertAlmostEqual(best_dual, 0.375, places=6)

        w = np.array([0.0, 0.5])
        b = -1.0
        pts = [((0.0, 0.0), -1.0), ((2.0, 0.0), -1.0), ((2.0, 2.0), 1.0)]
        slacks = [max(0.0, 1.0 - y * (np.dot(w, x) + b)) for x, y in pts]
        self.assertEqual(slacks, [0.0, 0.0, 1.0])
        primal = 0.5 * float(np.dot(w, w)) + c_reg * sum(slacks)
        self.assertAlmostEqual(primal, 0.375, places=9)

    def test_4queens_ac3_and_masd_uzawa(self) -> None:
        """Verify 4-Queens AC-3 propagation trace and MASD Projected GD/Uzawa constants."""

        def ok(r1: int, c1: int, r2: int, c2: int) -> bool:
            return c1 != c2 and abs(c1 - c2) != abs(r1 - r2)

        def ac3(dom: dict[int, list[int]]) -> bool:
            q = deque((i, j) for i in dom for j in dom if i != j)
            while q:
                i, j = q.popleft()
                new_d = [v for v in dom[i] if any(ok(i, v, j, u) for u in dom[j])]
                if len(new_d) < len(dom[i]):
                    dom[i] = new_d
                    if not new_d:
                        return False
                    for k in dom:
                        if k not in (i, j):
                            q.append((k, i))
            return True

        d1 = {
            1: [1],
            2: [c for c in range(1, 5) if ok(1, 1, 2, c)],
            3: [c for c in range(1, 5) if ok(1, 1, 3, c)],
            4: [c for c in range(1, 5) if ok(1, 1, 4, c)],
        }
        self.assertFalse(ac3(d1))

        d2 = {
            1: [2],
            2: [c for c in range(1, 5) if ok(1, 2, 2, c)],
            3: [c for c in range(1, 5) if ok(1, 2, 3, c)],
            4: [c for c in range(1, 5) if ok(1, 2, 4, c)],
        }
        self.assertTrue(ac3(d2))
        self.assertEqual({k: d2[k][0] for k in (1, 2, 3, 4)}, {1: 2, 2: 4, 3: 1, 4: 3})

        m, big_m = 1.0, 3.0
        self.assertAlmostEqual(2 * m / (big_m**2), 2.0 / 9.0, places=9)
        a_mat = np.array([[1.0, -1.0], [-1.0, -1.0]])
        c_lip = float(np.linalg.norm(a_mat, ord=2))
        self.assertAlmostEqual(c_lip, math.sqrt(2.0), places=9)
        self.assertAlmostEqual(2 * m / (c_lip**2), 1.0, places=9)

    def test_vc_to_dominating_set_reduction(self) -> None:
        """Verify Vertex Cover <=p Dominating Set reduction preserves optimal cardinality."""

        def min_vc(vertices: list[int], edges: list[tuple[int, int]]) -> int:
            for k in range(len(vertices) + 1):
                for sub in combinations(vertices, k):
                    s = set(sub)
                    if all(u in s or v in s for u, v in edges):
                        return k
            return len(vertices)

        def min_ds(
            vertices: list[int | str], edges: list[tuple[int | str, int | str]]
        ) -> int:
            adj: dict[int | str, set[int | str]] = {v: {v} for v in vertices}
            for u, v in edges:
                adj[u].add(v)
                adj[v].add(u)
            vset = set(vertices)
            for k in range(len(vertices) + 1):
                for sub in combinations(vertices, k):
                    dom: set[int | str] = set()
                    for u in sub:
                        dom |= adj[u]
                    if dom == vset:
                        return k
            return len(vertices)

        graphs = [
            ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)]),
            ([0, 1, 2], [(0, 1), (1, 2), (0, 2)]),
            ([0, 1, 2, 3, 4], [(0, 1), (0, 2), (0, 3), (0, 4)]),
            ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        ]
        for vertices, edges in graphs:
            vp: list[int | str] = list(vertices) + [f"w_{i}" for i in range(len(edges))]
            ep: list[tuple[int | str, int | str]] = list(edges)
            for i, (u, v) in enumerate(edges):
                w = f"w_{i}"
                ep.extend([(u, w), (v, w)])
            self.assertEqual(min_vc(vertices, edges), min_ds(vp, ep))

    def test_sorting_search_shortest_paths_and_astar_invariants(self) -> None:
        """Verify Binary Search, Insertion Sort, Lomuto Partition, Dijkstra, Bellman-Ford, and A*."""

        def binary_search(arr: list[int], key: int) -> int:
            low, high = 0, len(arr) - 1
            while low <= high:
                mid = (low + high) // 2
                if arr[mid] == key:
                    return mid
                if arr[mid] < key:
                    low = mid + 1
                else:
                    high = mid - 1
            return -1

        self.assertEqual(binary_search([], 5), -1)
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 4), -1)

        def insertion_sort(arr: list[int]) -> list[int]:
            a = list(arr)
            for j in range(1, len(a)):
                key = a[j]
                i = j - 1
                while i >= 0 and a[i] > key:
                    a[i + 1] = a[i]
                    i -= 1
                a[i + 1] = key
            return a

        for sample in ([], [1], [5, 2, 4, 6, 1, 3], [4, 4, 2, 2, 1]):
            self.assertEqual(insertion_sort(sample), sorted(sample))

        def lomuto_partition(arr: list[int], p: int, r: int) -> int:
            x = arr[r]
            i = p - 1
            for j in range(p, r):
                if arr[j] <= x:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1], arr[r] = arr[r], arr[i + 1]
            return i + 1

        arr_p = [2, 8, 7, 1, 3, 5, 6, 4]
        q_idx = lomuto_partition(arr_p, 0, len(arr_p) - 1)
        self.assertTrue(all(v <= arr_p[q_idx] for v in arr_p[:q_idx]))
        self.assertTrue(all(v > arr_p[q_idx] for v in arr_p[q_idx + 1 :]))

        # Dijkstra vs Bellman-Ford on non-negative graph
        adj_pos = {
            "s": [("a", 2), ("b", 5)],
            "a": [("b", 1), ("c", 4)],
            "b": [("c", 2)],
            "c": [],
        }
        d_dij = {v: math.inf for v in adj_pos}
        d_dij["s"] = 0.0
        pq: list[tuple[float, str]] = [(0.0, "s")]
        settled: set[str] = set()
        while pq:
            du, u = heapq.heappop(pq)
            if u in settled:
                continue
            settled.add(u)
            for v, w in adj_pos[u]:
                if du + w < d_dij[v]:
                    d_dij[v] = du + w
                    heapq.heappush(pq, (d_dij[v], v))
        self.assertEqual(d_dij, {"s": 0.0, "a": 2.0, "b": 3.0, "c": 5.0})

        # Bellman-Ford detects negative cycle and resolves valid negative edges
        def bellman_ford(
            nodes: list[str], edges: list[tuple[str, str, float]], s: str
        ) -> tuple[bool, dict[str, float]]:
            dist = {v: math.inf for v in nodes}
            dist[s] = 0.0
            for _ in range(len(nodes) - 1):
                for u, v, w in edges:
                    dist[v] = min(dist[v], dist[u] + w)
            for u, v, w in edges:
                if dist[u] + w < dist[v]:
                    return False, dist
            return True, dist

        ok_bf, d_bf = bellman_ford(
            ["s", "a", "b"], [("s", "a", 4), ("s", "b", 5), ("b", "a", -3)], "s"
        )
        self.assertTrue(ok_bf)
        self.assertEqual(d_bf, {"s": 0.0, "a": 2.0, "b": 5.0})
        has_no_neg, _ = bellman_ford(
            ["s", "a", "b"], [("s", "a", 1), ("a", "b", -2), ("b", "a", -1)], "s"
        )
        self.assertFalse(has_no_neg)

        # A* with strictly positive edge weights and an admissible-but-inconsistent
        # heuristic forcing CLOSED node re-opening
        adj_astar = {
            "s": [("a", 2), ("b", 4)],
            "a": [("b", 1)],
            "b": [("g", 10)],
            "g": [],
        }
        h_star = {"s": 13, "a": 11, "b": 10, "g": 0}
        h_inconsistent = {"s": 3, "a": 11, "b": 1, "g": 0}
        for node, h_val in h_inconsistent.items():
            self.assertGreaterEqual(h_val, 0)
            self.assertLessEqual(h_val, h_star[node])
        self.assertGreater(
            h_inconsistent["a"], 1 + h_inconsistent["b"]
        )  # violates consistency on (a, b)

        g_cost = {"s": 0}
        open_q: list[tuple[int, str]] = [(h_inconsistent["s"], "s")]
        closed: set[str] = set()
        reopened: set[str] = set()
        goal_cost = None
        while open_q:
            _, u = heapq.heappop(open_q)
            if u == "g":
                goal_cost = g_cost[u]
                break
            closed.add(u)
            for v, w in adj_astar[u]:
                gc = g_cost[u] + w
                if v not in g_cost or gc < g_cost[v]:
                    g_cost[v] = gc
                    if v in closed:
                        closed.remove(v)
                        reopened.add(v)
                    heapq.heappush(open_q, (gc + h_inconsistent[v], v))
        self.assertIn("b", reopened)
        self.assertEqual(goal_cost, h_star["s"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
