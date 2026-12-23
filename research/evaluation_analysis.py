#!/usr/bin/env python3
"""Statistical evaluation pipeline for Seongri-Education quasi-experimental research.

Uses Python standard library only so results are 100% reproducible without external packages.
Computes:
- Group pre/post descriptive statistics (mean, SD)
- Within-group paired t-test and Cohen's d
- Difference-in-Differences (DID) net treatment effect & Welch's two-sample t-test on gain scores
- Baseline-adjusted OLS ANCOVA effect (post ~ group + pre)
- Internal consistency reliability (Cronbach's alpha) across the 6 SCCS sub-dimensions
"""

import argparse
import csv
import json
import math
from pathlib import Path
import random
import statistics
import sys
from typing import Dict, List, Tuple

SCCS_DIMS = ("ipji", "geogyeong", "gungri", "yeokhaeng", "seongchal", "susin")
OUTCOMES = ("sccs_total", "moral_judgment", "self_control", "mindfulness")


def _ensure_utf8_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass


def _normal_two_tailed_p(t_stat: float) -> float:
    """Normal approximation two-tailed p-value (accurate for n >= 30)."""
    return math.erfc(abs(t_stat) / math.sqrt(2.0))


def paired_t_and_d(pre: List[float], post: List[float]) -> Dict[str, float]:
    diffs = [y - x for x, y in zip(pre, post)]
    n = len(diffs)
    mean_diff = statistics.mean(diffs)
    sd_diff = statistics.stdev(diffs) if n > 1 else 0.0
    se = sd_diff / math.sqrt(n) if n > 0 else 0.0
    t_stat = mean_diff / se if se > 0 else 0.0
    d = mean_diff / sd_diff if sd_diff > 0 else 0.0
    return {
        "n": n,
        "pre_mean": round(statistics.mean(pre), 3),
        "pre_sd": round(statistics.stdev(pre), 3) if n > 1 else 0.0,
        "post_mean": round(statistics.mean(post), 3),
        "post_sd": round(statistics.stdev(post), 3) if n > 1 else 0.0,
        "mean_gain": round(mean_diff, 3),
        "sd_gain": round(sd_diff, 3),
        "t_stat": round(t_stat, 3),
        "p_approx": round(_normal_two_tailed_p(t_stat), 5),
        "cohens_d": round(d, 3),
    }


def welch_did(
    treat_gains: List[float],
    ctrl_gains: List[float],
) -> Dict[str, float]:
    n1, n2 = len(treat_gains), len(ctrl_gains)
    m1, m2 = statistics.mean(treat_gains), statistics.mean(ctrl_gains)
    v1 = statistics.variance(treat_gains) if n1 > 1 else 0.0
    v2 = statistics.variance(ctrl_gains) if n2 > 1 else 0.0
    did = m1 - m2
    se = math.sqrt(v1 / n1 + v2 / n2) if (n1 > 0 and n2 > 0) else 0.0
    t_stat = did / se if se > 0 else 0.0
    pooled_sd = math.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / max(1, (n1 + n2 - 2)))
    g = did / pooled_sd if pooled_sd > 0 else 0.0
    return {
        "did_effect": round(did, 3),
        "se": round(se, 3),
        "t_stat": round(t_stat, 3),
        "p_approx": round(_normal_two_tailed_p(t_stat), 5),
        "hedges_d": round(g, 3),
    }


def ols_ancova(
    group: List[float],
    pre: List[float],
    post: List[float],
) -> Dict[str, float]:
    """Closed-form 3x3 OLS for post = b0 + b1*group + b2*pre."""
    n = len(post)
    s_g = sum(group)
    s_x = sum(pre)
    s_y = sum(post)
    s_gg = sum(g * g for g in group)
    s_xx = sum(x * x for x in pre)
    s_gx = sum(g * x for g, x in zip(group, pre))
    s_gy = sum(g * y for g, y in zip(group, post))
    s_xy = sum(x * y for x, y in zip(pre, post))

    # Solve A * b = rhs via Gaussian elimination
    mat = [
        [float(n), s_g, s_x, s_y],
        [s_g, s_gg, s_gx, s_gy],
        [s_x, s_gx, s_xx, s_xy],
    ]
    for col in range(3):
        pivot = max(range(col, 3), key=lambda r: abs(mat[r][col]))
        mat[col], mat[pivot] = mat[pivot], mat[col]
        div = mat[col][col]
        for j in range(col, 4):
            mat[col][j] /= div
        for r in range(3):
            if r != col:
                factor = mat[r][col]
                for j in range(col, 4):
                    mat[r][j] -= factor * mat[col][j]

    b0, b1, b2 = mat[0][3], mat[1][3], mat[2][3]
    preds = [b0 + b1 * g + b2 * x for g, x in zip(group, pre)]
    ss_res = sum((y - yh) ** 2 for y, yh in zip(post, preds))
    mean_y = s_y / n
    ss_tot = sum((y - mean_y) ** 2 for y in post)
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    return {
        "intercept": round(b0, 3),
        "treatment_adj_effect": round(b1, 3),
        "pre_slope": round(b2, 3),
        "r_squared": round(r2, 3),
    }


def cronbach_alpha(matrix: List[List[float]]) -> float:
    """Compute Cronbach's alpha for rows=participants, cols=items."""
    k = len(matrix[0])
    if k < 2 or len(matrix) < 2:
        return 0.0
    item_vars = [statistics.variance([row[j] for row in matrix]) for j in range(k)]
    totals = [sum(row) for row in matrix]
    total_var = statistics.variance(totals)
    if total_var == 0:
        return 0.0
    alpha = (k / (k - 1)) * (1.0 - sum(item_vars) / total_var)
    return round(alpha, 3)


def generate_synthetic_pilot(out_path: Path, n_per_group: int = 30, seed: int = 2026) -> Path:
    """Generate deterministic synthetic pre/post quasi-experimental pilot dataset."""
    rng = random.Random(seed)
    fieldnames = (
        ["participant_id", "group"]
        + [f"pre_{d}" for d in SCCS_DIMS]
        + [f"post_{d}" for d in SCCS_DIMS]
        + [
            "pre_sccs_total",
            "post_sccs_total",
            "pre_moral_judgment",
            "post_moral_judgment",
            "pre_self_control",
            "post_self_control",
            "pre_mindfulness",
            "post_mindfulness",
        ]
    )

    rows = []
    for idx in range(1, n_per_group * 2 + 1):
        is_treat = idx <= n_per_group
        group_name = "treatment" if is_treat else "control"
        latent = rng.gauss(3.15, 0.38)
        pre_dims = {}
        post_dims = {}
        for d in SCCS_DIMS:
            pre_val = max(1.0, min(5.0, round(latent + rng.gauss(0.0, 0.28), 2)))
            gain = rng.gauss(0.62, 0.24) if is_treat else rng.gauss(0.08, 0.20)
            post_val = max(1.0, min(5.0, round(pre_val + gain, 2)))
            pre_dims[d] = pre_val
            post_dims[d] = post_val

        pre_sccs = round(sum(pre_dims.values()) / len(SCCS_DIMS), 3)
        post_sccs = round(sum(post_dims.values()) / len(SCCS_DIMS), 3)

        pre_mj = max(25.0, min(95.0, round(rng.gauss(54.0, 8.5), 2)))
        post_mj = max(
            25.0,
            min(
                100.0,
                round(pre_mj + (rng.gauss(10.8, 4.5) if is_treat else rng.gauss(1.2, 3.8)), 2),
            ),
        )
        pre_sc = max(1.0, min(5.0, round(rng.gauss(3.10, 0.45), 2)))
        post_sc = max(
            1.0,
            min(5.0, round(pre_sc + (rng.gauss(0.55, 0.25) if is_treat else rng.gauss(0.05, 0.22)), 2)),
        )
        pre_mf = max(1.0, min(6.0, round(rng.gauss(3.60, 0.52), 2)))
        post_mf = max(
            1.0,
            min(6.0, round(pre_mf + (rng.gauss(0.72, 0.30) if is_treat else rng.gauss(0.09, 0.25)), 2)),
        )

        row = {
            "participant_id": f"P{idx:03d}",
            "group": group_name,
            **{f"pre_{d}": pre_dims[d] for d in SCCS_DIMS},
            **{f"post_{d}": post_dims[d] for d in SCCS_DIMS},
            "pre_sccs_total": pre_sccs,
            "post_sccs_total": post_sccs,
            "pre_moral_judgment": pre_mj,
            "post_moral_judgment": post_mj,
            "pre_self_control": pre_sc,
            "post_self_control": post_sc,
            "pre_mindfulness": pre_mf,
            "post_mindfulness": post_mf,
        }
        rows.append(row)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return out_path


def evaluate_dataset(csv_path: Path) -> Dict[str, object]:
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    treat = [r for r in rows if r["group"] == "treatment"]
    ctrl = [r for r in rows if r["group"] == "control"]
    if not treat or not ctrl:
        raise ValueError("Dataset must contain both 'treatment' and 'control' rows.")

    pre_dim_matrix = [[float(r[f"pre_{d}"]) for d in SCCS_DIMS] for r in rows]
    post_dim_matrix = [[float(r[f"post_{d}"]) for d in SCCS_DIMS] for r in rows]

    outcome_results: Dict[str, Dict[str, object]] = {}
    for outcome in OUTCOMES:
        t_pre = [float(r[f"pre_{outcome}"]) for r in treat]
        t_post = [float(r[f"post_{outcome}"]) for r in treat]
        c_pre = [float(r[f"pre_{outcome}"]) for r in ctrl]
        c_post = [float(r[f"post_{outcome}"]) for r in ctrl]

        t_gains = [b - a for a, b in zip(t_pre, t_post)]
        c_gains = [b - a for a, b in zip(c_pre, c_post)]

        group_vec = [1.0 if r["group"] == "treatment" else 0.0 for r in rows]
        all_pre = [float(r[f"pre_{outcome}"]) for r in rows]
        all_post = [float(r[f"post_{outcome}"]) for r in rows]

        outcome_results[outcome] = {
            "treatment": paired_t_and_d(t_pre, t_post),
            "control": paired_t_and_d(c_pre, c_post),
            "did": welch_did(t_gains, c_gains),
            "ancova": ols_ancova(group_vec, all_pre, all_post),
        }

    return {
        "n_total": len(rows),
        "n_treatment": len(treat),
        "n_control": len(ctrl),
        "reliability": {
            "sccs_pre_cronbach_alpha": cronbach_alpha(pre_dim_matrix),
            "sccs_post_cronbach_alpha": cronbach_alpha(post_dim_matrix),
        },
        "outcomes": outcome_results,
    }


def format_report(summary: Dict[str, object]) -> str:
    rel = summary["reliability"]
    lines = [
        "=== Seongri-Education 교육 효과 검증 통계 분석 리포트 ===",
        f"표본 수: 전체 N={summary['n_total']} (실험 n={summary['n_treatment']}, 통제 n={summary['n_control']})",
        f"SCCS 6요인 내적일관성 신뢰도 (Cronbach's α): 사전={rel['sccs_pre_cronbach_alpha']}, 사후={rel['sccs_post_cronbach_alpha']}",
        "",
        f"{'변인':<16} {'실험 사전->사후 (d)':<26} {'통제 사전->사후 (d)':<26} {'DID 순효과 (p)':<20} {'ANCOVA 보정효과':<14}",
        "-" * 106,
    ]
    for name, res in summary["outcomes"].items():  # type: ignore[union-attr]
        t = res["treatment"]
        c = res["control"]
        did = res["did"]
        anc = res["ancova"]
        t_str = f"{t['pre_mean']:.2f}->{t['post_mean']:.2f} (d={t['cohens_d']:.2f})"
        c_str = f"{c['pre_mean']:.2f}->{c['post_mean']:.2f} (d={c['cohens_d']:.2f})"
        d_str = f"+{did['did_effect']:.2f} (p={did['p_approx']:.4f})"
        a_str = f"+{anc['treatment_adj_effect']:.2f} (R2={anc['r_squared']:.2f})"
        lines.append(f"{name:<16} {t_str:<26} {c_str:<26} {d_str:<20} {a_str:<14}")
    return "\n".join(lines)


def main(argv: List[str] | None = None) -> int:
    _ensure_utf8_stdout()
    parser = argparse.ArgumentParser(description="Seongri-Education 교육 효과 검증 분석 도구")
    parser.add_argument("--generate-pilot", type=Path, default=None, help="합성 파일럿 CSV 생성 경로")
    parser.add_argument("--data", type=Path, default=None, help="분석할 CSV 파일 경로")
    parser.add_argument("--json", action="store_true", help="JSON 형식으로 출력")
    args = parser.parse_args(argv)

    if args.generate_pilot:
        out = generate_synthetic_pilot(args.generate_pilot)
        print(f"합성 파일럿 데이터셋을 생성했습니다: {out}")

    if args.data:
        summary = evaluate_dataset(args.data)
        if args.json:
            print(json.dumps(summary, ensure_ascii=False, indent=2))
        else:
            print(format_report(summary))

    if not args.generate_pilot and not args.data:
        parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
