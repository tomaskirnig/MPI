#!/usr/bin/env python3
import math
import random
import sys


def compute_rho(Z):
    n = len(Z)
    d = len(Z[0]) if n else 0
    rho = [[0.0] * n for _ in range(n)]
    for i in range(n):
        zi = Z[i]
        for j in range(i + 1, n):
            zj = Z[j]
            s = 0.0
            for k in range(d):
                diff = zi[k] - zj[k]
                s += diff * diff
            dist = math.sqrt(s)
            rho[i][j] = dist
            rho[j][i] = dist
    return rho


def raw_stress(rho, delta):
    n = len(rho)
    f = 0.0
    for i in range(n):
        ri = rho[i]
        di = delta[i]
        for j in range(i + 1, n):
            diff = di[j] - ri[j]
            f += diff * diff
    return f


def concentration_k(rho):
    n = len(rho)
    min_d = math.inf
    max_d = 0.0
    for i in range(n):
        ri = rho[i]
        for j in range(i + 1, n):
            dist = ri[j]
            if dist < min_d:
                min_d = dist
            if dist > max_d:
                max_d = dist
    if max_d == 0.0:
        return -1.0
    if min_d == 0.0:
        return 0.0
    return min_d / max_d


def jacobi_eigen(G):
    D = len(G)
    H = [row[:] for row in G]
    V = [[1.0 if i == j else 0.0 for j in range(D)] for i in range(D)]
    eta = 1e-12 * max(G[p][p] for p in range(D))

    for _ in range(50):
        rotated = False
        for p in range(D - 1):
            for q_col in range(p + 1, D):
                if abs(H[p][q_col]) <= eta:
                    continue
                rotated = True

                a = H[p][p]
                b = H[p][q_col]
                e = H[q_col][q_col]
                tau = (e - a) / (2.0 * b)
                sgn = 1.0 if tau >= 0.0 else -1.0
                t = sgn / (abs(tau) + math.sqrt(1.0 + tau * tau))
                c = 1.0 / math.sqrt(1.0 + t * t)
                s = t * c

                for k in range(D):
                    if k != p and k != q_col:
                        u = H[k][p]
                        v = H[k][q_col]
                        hp = c * u - s * v
                        hq = s * u + c * v
                        H[k][p] = H[p][k] = hp
                        H[k][q_col] = H[q_col][k] = hq

                H[p][p] = a - t * b
                H[q_col][q_col] = e + t * b
                H[p][q_col] = H[q_col][p] = 0.0

                for k in range(D):
                    u = V[k][p]
                    v = V[k][q_col]
                    V[k][p] = c * u - s * v
                    V[k][q_col] = s * u + c * v

        if not rotated:
            break

    lambdas = [0.0 if H[i][i] <= eta else H[i][i] for i in range(D)]
    order = sorted(range(D), key=lambda i: (-lambdas[i], i))
    sorted_lambdas = [lambdas[i] for i in order]
    sorted_V = [[V[r][i] for i in order] for r in range(D)]
    return sorted_lambdas, sorted_V


def run_smacof(Y_init, rho_init, f_init, delta):
    n = len(Y_init)
    d = len(Y_init[0])
    Y_mds = [row[:] for row in Y_init]
    rho_curr = rho_init
    f_prev = f_init

    for update in range(1, 501):
        U = [[0.0] * d for _ in range(n)]
        for i in range(n):
            yi = Y_mds[i]
            ui = U[i]
            ri = rho_curr[i]
            di = delta[i]
            for j in range(i + 1, n):
                dist = ri[j]
                if dist > 0.0:
                    r = di[j] / dist
                    yj = Y_mds[j]
                    uj = U[j]
                    for k in range(d):
                        diff = r * (yi[k] - yj[k])
                        ui[k] += diff
                        uj[k] -= diff

        Y_next = [[U[i][k] / n for k in range(d)] for i in range(n)]
        rho_next = compute_rho(Y_next)

        Q = 0.0
        for i in range(n):
            rn = rho_next[i]
            for j in range(i + 1, n):
                dist = rn[j]
                Q += dist * dist

        if Q == 0.0:
            rho_curr = rho_next
            break

        f_next = raw_stress(rho_next, delta)
        if update >= 2 and (f_prev - f_next) / Q < 1e-6:
            rho_curr = rho_next
            break

        Y_mds = Y_next
        rho_curr = rho_next
        f_prev = f_next

    return rho_curr


def run_random_projection(X, delta, sum_delta_sq, d, R):
    N = len(X)
    D = len(X[0])
    scale = math.sqrt(3.0 / d)
    choices = (-1.0, 0.0, 0.0, 0.0, 0.0, 1.0)
    sum_s = 0.0
    sum_k = 0.0
    has_minus_one = False

    for _ in range(R):
        A = [[random.choice(choices) for _ in range(d)] for _ in range(D)]
        Z = [[0.0] * d for _ in range(N)]
        for i in range(N):
            xi = X[i]
            zi = Z[i]
            for p in range(D):
                xp = xi[p]
                ap = A[p]
                for c in range(d):
                    apc = ap[c]
                    if apc != 0.0:
                        zi[c] += xp * apc
            for c in range(d):
                zi[c] *= scale

        rho_z = compute_rho(Z)
        s_z = math.sqrt(raw_stress(rho_z, delta) / sum_delta_sq)
        k_z = concentration_k(rho_z)

        sum_s += s_z
        if k_z == -1.0:
            has_minus_one = True
        sum_k += k_z

    mean_s = sum_s / R
    mean_k = -1.0 if has_minus_one else sum_k / R
    return mean_s, mean_k


def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return
    it = iter(tokens)
    T = int(next(it))

    for case_idx in range(1, T + 1):
        N = int(next(it))
        D = int(next(it))
        m = int(next(it))
        R = int(next(it))

        X = [[float(next(it)) for _ in range(D)] for _ in range(N)]
        dims = [int(next(it)) for _ in range(m)]
        q = float(next(it))
        eps_mds = float(next(it))
        eps_rp = float(next(it))

        delta = compute_rho(X)
        sum_delta_sq = 0.0
        for i in range(N):
            di = delta[i]
            for j in range(i + 1, N):
                sum_delta_sq += di[j] * di[j]

        means = [sum(X[i][j] for i in range(N)) / N for j in range(D)]
        Xc = [[X[i][j] - means[j] for j in range(D)] for i in range(N)]

        G = [[0.0] * D for _ in range(D)]
        for p in range(D):
            for q_col in range(p, D):
                s = 0.0
                for i in range(N):
                    s += Xc[i][p] * Xc[i][q_col]
                G[p][q_col] = G[q_col][p] = s

        sorted_lambdas, sorted_V = jacobi_eigen(G)
        total_lambda = sum(sorted_lambdas)

        print(f"Case {case_idx}:")
        min_pca = -1
        min_mds = -1
        min_rp = -1

        for d in dims:
            Y_pca = [[0.0] * d for _ in range(N)]
            for j in range(d):
                if sorted_lambdas[j] == 0.0:
                    continue
                for i in range(N):
                    xi = Xc[i]
                    s = 0.0
                    for k in range(D):
                        s += xi[k] * sorted_V[k][j]
                    Y_pca[i][j] = s

            all_pos = (d >= D) or (sorted_lambdas[d] == 0.0) or (total_lambda == 0.0)
            cevr = 1.0 if all_pos else sum(sorted_lambdas[:d]) / total_lambda

            rho_pca = compute_rho(Y_pca)
            f_pca = raw_stress(rho_pca, delta)
            s_pca = math.sqrt(f_pca / sum_delta_sq)
            k_pca = concentration_k(rho_pca)

            rho_mds = run_smacof(Y_pca, rho_pca, f_pca, delta)
            s_mds = math.sqrt(raw_stress(rho_mds, delta) / sum_delta_sq)
            k_mds = concentration_k(rho_mds)

            mean_s_rp, mean_k_rp = run_random_projection(X, delta, sum_delta_sq, d, R)

            if min_pca == -1 and cevr >= q:
                min_pca = d
            if min_mds == -1 and s_mds <= eps_mds:
                min_mds = d
            if min_rp == -1 and mean_s_rp <= eps_rp:
                min_rp = d

            print(
                f"{d} {cevr:.4f} {s_pca:.4f} {k_pca:.4f} "
                f"{s_mds:.4f} {k_mds:.4f} {mean_s_rp:.4f} {mean_k_rp:.4f}"
            )

        print(f"Minima PCA={min_pca} MDS={min_mds} RP={min_rp}")


if __name__ == "__main__":
    solve()
