#!/usr/bin/env python3
import math
import random
import sys


def compute_distances(points):
    num_points = len(points)
    num_dims = len(points[0]) if num_points else 0
    distances = [[0.0] * num_points for row_idx in range(num_points)]

    for row_a in range(num_points):
        for row_b in range(row_a + 1, num_points):
            sq_sum = 0.0
            for coord in range(num_dims):
                diff = points[row_a][coord] - points[row_b][coord]
                sq_sum += diff * diff
            dist = math.sqrt(sq_sum)
            distances[row_a][row_b] = dist
            distances[row_b][row_a] = dist

    return distances


def compute_raw_stress(current_distances, target_distances):
    num_points = len(current_distances)
    stress_sum = 0.0

    for row_a in range(num_points):
        for row_b in range(row_a + 1, num_points):
            diff = target_distances[row_a][row_b] - current_distances[row_a][row_b]
            stress_sum += diff * diff

    return stress_sum


def compute_concentration(distances):
    num_points = len(distances)
    min_dist = math.inf
    max_dist = 0.0

    for row_a in range(num_points):
        for row_b in range(row_a + 1, num_points):
            dist = distances[row_a][row_b]
            if dist < min_dist:
                min_dist = dist
            if dist > max_dist:
                max_dist = dist

    if max_dist == 0.0:
        return -1.0
    if min_dist == 0.0:
        return 0.0
    return min_dist / max_dist


def jacobi_eigen(gram_matrix):
    num_attrs = len(gram_matrix)
    work_matrix = [row[:] for row in gram_matrix]
    eigenvectors = [
        [1.0 if row == col else 0.0 for col in range(num_attrs)]
        for row in range(num_attrs)
    ]
    max_diag = max(gram_matrix[idx][idx] for idx in range(num_attrs))
    tolerance = 1e-12 * max_diag

    for sweep in range(50):
        rotated = False
        for pivot_p in range(num_attrs - 1):
            for pivot_q in range(pivot_p + 1, num_attrs):
                off_diag = work_matrix[pivot_p][pivot_q]
                if abs(off_diag) <= tolerance:
                    continue
                rotated = True

                diag_p = work_matrix[pivot_p][pivot_p]
                diag_q = work_matrix[pivot_q][pivot_q]
                tau = (diag_q - diag_p) / (2.0 * off_diag)
                sign = 1.0 if tau >= 0.0 else -1.0
                tangent = sign / (abs(tau) + math.sqrt(1.0 + tau * tau))
                cosine = 1.0 / math.sqrt(1.0 + tangent * tangent)
                sine = tangent * cosine

                for idx in range(num_attrs):
                    if idx != pivot_p and idx != pivot_q:
                        val_p = work_matrix[idx][pivot_p]
                        val_q = work_matrix[idx][pivot_q]
                        new_p = cosine * val_p - sine * val_q
                        new_q = sine * val_p + cosine * val_q
                        work_matrix[idx][pivot_p] = work_matrix[pivot_p][idx] = new_p
                        work_matrix[idx][pivot_q] = work_matrix[pivot_q][idx] = new_q

                work_matrix[pivot_p][pivot_p] = diag_p - tangent * off_diag
                work_matrix[pivot_q][pivot_q] = diag_q + tangent * off_diag
                work_matrix[pivot_p][pivot_q] = 0.0
                work_matrix[pivot_q][pivot_p] = 0.0

                for idx in range(num_attrs):
                    vec_p = eigenvectors[idx][pivot_p]
                    vec_q = eigenvectors[idx][pivot_q]
                    eigenvectors[idx][pivot_p] = cosine * vec_p - sine * vec_q
                    eigenvectors[idx][pivot_q] = sine * vec_p + cosine * vec_q

        if not rotated:
            break

    eigenvalues = [
        0.0 if work_matrix[idx][idx] <= tolerance else work_matrix[idx][idx]
        for idx in range(num_attrs)
    ]
    order = sorted(range(num_attrs), key=lambda idx: (-eigenvalues[idx], idx))
    sorted_eigenvalues = [eigenvalues[idx] for idx in order]
    sorted_eigenvectors = [
        [eigenvectors[row][idx] for idx in order] for row in range(num_attrs)
    ]
    return sorted_eigenvalues, sorted_eigenvectors


def run_mds_smacof(initial_coords, initial_distances, initial_stress, target_distances):
    num_points = len(initial_coords)
    num_dims = len(initial_coords[0])
    coords = [row[:] for row in initial_coords]
    current_distances = initial_distances
    prev_stress = initial_stress

    for step in range(1, 501):
        accum = [[0.0] * num_dims for row in range(num_points)]
        for row_a in range(num_points):
            for row_b in range(row_a + 1, num_points):
                dist = current_distances[row_a][row_b]
                if dist > 0.0:
                    ratio = target_distances[row_a][row_b] / dist
                    for coord in range(num_dims):
                        delta_val = ratio * (coords[row_a][coord] - coords[row_b][coord])
                        accum[row_a][coord] += delta_val
                        accum[row_b][coord] -= delta_val

        next_coords = [
            [accum[row][coord] / num_points for coord in range(num_dims)]
            for row in range(num_points)
        ]
        next_distances = compute_distances(next_coords)

        total_sq_dist = 0.0
        for row_a in range(num_points):
            for row_b in range(row_a + 1, num_points):
                dist = next_distances[row_a][row_b]
                total_sq_dist += dist * dist

        if total_sq_dist == 0.0:
            current_distances = next_distances
            break

        next_stress = compute_raw_stress(next_distances, target_distances)
        if step >= 2 and (prev_stress - next_stress) / total_sq_dist < 1e-6:
            current_distances = next_distances
            break

        coords = next_coords
        current_distances = next_distances
        prev_stress = next_stress

    return current_distances


def run_random_projection(
    data_matrix, target_distances, sum_target_sq, target_dim, num_repeats
):
    num_points = len(data_matrix)
    num_attrs = len(data_matrix[0])
    scale = math.sqrt(3.0 / target_dim)
    choices = (-1.0, 0.0, 0.0, 0.0, 0.0, 1.0)
    total_stress = 0.0
    total_concentration = 0.0
    has_invalid_concentration = False

    for rep in range(num_repeats):
        proj_matrix = [
            [random.choice(choices) for col in range(target_dim)]
            for attr in range(num_attrs)
        ]
        projected = [[0.0] * target_dim for row in range(num_points)]

        for row in range(num_points):
            for attr in range(num_attrs):
                weight = data_matrix[row][attr]
                for col in range(target_dim):
                    if proj_matrix[attr][col] != 0.0:
                        projected[row][col] += weight * proj_matrix[attr][col]
            for col in range(target_dim):
                projected[row][col] *= scale

        proj_distances = compute_distances(projected)
        stress_val = math.sqrt(
            compute_raw_stress(proj_distances, target_distances) / sum_target_sq
        )
        conc_val = compute_concentration(proj_distances)

        total_stress += stress_val
        if conc_val == -1.0:
            has_invalid_concentration = True
        total_concentration += conc_val

    mean_stress = total_stress / num_repeats
    mean_concentration = (
        -1.0 if has_invalid_concentration else total_concentration / num_repeats
    )
    return mean_stress, mean_concentration


def solve():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    if not lines:
        return

    line_idx = 0
    num_cases = int(lines[line_idx])
    line_idx += 1

    for case_idx in range(1, num_cases + 1):
        header = lines[line_idx].split()
        num_points = int(header[0])
        num_attrs = int(header[1])
        num_dims = int(header[2])
        num_repeats = int(header[3])
        line_idx += 1

        data_matrix = []
        for row in range(num_points):
            data_matrix.append([float(val) for val in lines[line_idx].split()])
            line_idx += 1

        requested_dims = [int(val) for val in lines[line_idx].split()]
        line_idx += 1

        thresholds = lines[line_idx].split()
        pca_threshold = float(thresholds[0])
        mds_threshold = float(thresholds[1])
        rp_threshold = float(thresholds[2])
        line_idx += 1

        target_distances = compute_distances(data_matrix)
        sum_target_sq = 0.0
        for row_a in range(num_points):
            for row_b in range(row_a + 1, num_points):
                dist = target_distances[row_a][row_b]
                sum_target_sq += dist * dist

        col_means = [
            sum(data_matrix[row][col] for row in range(num_points)) / num_points
            for col in range(num_attrs)
        ]
        centered_matrix = [
            [data_matrix[row][col] - col_means[col] for col in range(num_attrs)]
            for row in range(num_points)
        ]

        gram_matrix = [[0.0] * num_attrs for row in range(num_attrs)]
        for attr_a in range(num_attrs):
            for attr_b in range(attr_a, num_attrs):
                dot_sum = 0.0
                for row in range(num_points):
                    dot_sum += centered_matrix[row][attr_a] * centered_matrix[row][attr_b]
                gram_matrix[attr_a][attr_b] = dot_sum
                gram_matrix[attr_b][attr_a] = dot_sum

        eigenvalues, eigenvectors = jacobi_eigen(gram_matrix)
        total_variance = sum(eigenvalues)

        print(f"Case {case_idx}:")
        min_pca = -1
        min_mds = -1
        min_rp = -1

        for target_dim in requested_dims:
            pca_coords = [[0.0] * target_dim for row in range(num_points)]
            for col in range(target_dim):
                if eigenvalues[col] == 0.0:
                    continue
                for row in range(num_points):
                    dot_sum = 0.0
                    for attr in range(num_attrs):
                        dot_sum += centered_matrix[row][attr] * eigenvectors[attr][col]
                    pca_coords[row][col] = dot_sum

            includes_all_positive = (
                (target_dim >= num_attrs)
                or (eigenvalues[target_dim] == 0.0)
                or (total_variance == 0.0)
            )
            cevr = (
                1.0
                if includes_all_positive
                else sum(eigenvalues[:target_dim]) / total_variance
            )

            pca_distances = compute_distances(pca_coords)
            pca_raw_stress = compute_raw_stress(pca_distances, target_distances)
            pca_stress = math.sqrt(pca_raw_stress / sum_target_sq)
            pca_concentration = compute_concentration(pca_distances)

            mds_distances = run_mds_smacof(
                pca_coords, pca_distances, pca_raw_stress, target_distances
            )
            mds_stress = math.sqrt(
                compute_raw_stress(mds_distances, target_distances) / sum_target_sq
            )
            mds_concentration = compute_concentration(mds_distances)

            rp_mean_stress, rp_mean_concentration = run_random_projection(
                data_matrix, target_distances, sum_target_sq, target_dim, num_repeats
            )

            if min_pca == -1 and cevr >= pca_threshold:
                min_pca = target_dim
            if min_mds == -1 and mds_stress <= mds_threshold:
                min_mds = target_dim
            if min_rp == -1 and rp_mean_stress <= rp_threshold:
                min_rp = target_dim

            print(
                f"{target_dim} {cevr:.4f} {pca_stress:.4f} {pca_concentration:.4f} "
                f"{mds_stress:.4f} {mds_concentration:.4f} "
                f"{rp_mean_stress:.4f} {rp_mean_concentration:.4f}"
            )

        print(f"Minima PCA={min_pca} MDS={min_mds} RP={min_rp}")


if __name__ == "__main__":
    solve()
