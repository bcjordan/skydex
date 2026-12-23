#!/usr/bin/env python3
"""Reproduce all population statistics, control recoveries, and figures for the
10-Year ESO VLTI/GRAVITY x Gaia DR4 Calibrator Contamination Audit.

Default execution uses only the Python standard library and verifies all quoted
counts and assertions against the committed catalogs and summary.json.
Pass `--plots` (requires matplotlib, numpy, Pillow) to regenerate the WebP figure.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET_DIR = HERE.parents[1] / "assets" / HERE.name


def fval(row: dict[str, str], key: str, default: float = float("nan")) -> float:
    raw = row.get(key, "")
    if raw is None or raw == "":
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def verify() -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]], dict]:
    full = list(csv.DictReader((HERE / "gravity_calibrators_census_1905.csv").open()))
    hi_tbl = list(csv.DictReader((HERE / "contaminated_calibrators_378.csv").open()))
    oif = list(csv.DictReader((HERE / "oifits_screening_43.csv").open()))
    summary = json.loads((HERE / "summary.json").read_text())

    # 1. Core census totals
    assert len(full) == 1905, f"Expected 1905 calibrators, got {len(full)}"
    assert sum(int(r["n_std_files"]) for r in full) == 5679
    assert sum(int(r["gaia_matched"]) for r in full) == 1863
    assert sum(1 for r in full if int(r["gaia_matched"]) == 0) == 42

    # 2. Tier breakdown
    tiers = Counter(r["contamination_tier"] for r in full)
    expected_tiers = {
        "CONFIRMED_NSS_ORBIT": (203, 531, 1938, 6),
        "HIGH_CONF_ACCEL_OR_RESOLVED": (175, 542, 1971, 4),
        "CANDIDATE_RUWE_IPD": (789, 2148, 8925, 7),
        "CLEAN": (696, 2018, 7259, 3),
        "NO_GAIA_MATCH": (42, 440, 5338, 1),
    }
    for tier, (exp_n, exp_std, exp_sci, exp_bc) in expected_tiers.items():
        sub = [r for r in full if r["contamination_tier"] == tier]
        assert len(sub) == exp_n, f"{tier}: {len(sub)} != {exp_n}"
        assert sum(int(r["n_std_files"]) for r in sub) == exp_std
        assert sum(int(r["n_linked_sci_files"]) for r in sub) == exp_sci
        assert sum(int(r["in_badcal"]) for r in sub) == exp_bc
        assert summary["tier_breakdown"][tier]["n_calibrators"] == exp_n

    # 3. High-confidence contamination & unlisted BadCal impact
    hi = [
        r for r in full
        if r["contamination_tier"] in ("CONFIRMED_NSS_ORBIT", "HIGH_CONF_ACCEL_OR_RESOLVED")
    ]
    unlisted_hi = [r for r in hi if int(r["in_badcal"]) == 0]
    assert len(hi) == len(hi_tbl) == 378
    assert len(unlisted_hi) == 368
    assert sum(int(r["n_std_files"]) for r in hi) == 1073
    assert sum(int(r["n_linked_sci_files"]) for r in hi) == 3909
    assert sum(int(r["n_std_files"]) for r in unlisted_hi) == 1058
    assert sum(int(r["n_linked_sci_files"]) for r in unlisted_hi) == 3733
    assert sum(1 for r in hi if r["mult_flag"] == "1") == 10
    assert sum(1 for r in unlisted_hi if r["mult_flag"] == "1") == 9

    # JSDC v2 overlap among high-confidence table
    n_jsdc_hi = sum(1 for r in hi_tbl if r["jsdc_name"].strip())
    n_jsdc_unlisted = sum(1 for r in hi_tbl if int(r["in_badcal"]) == 0 and r["jsdc_name"].strip())
    assert n_jsdc_hi == 346
    assert n_jsdc_unlisted == 336

    # RUWE > 1.4 blindspot among high-confidence binaries
    n_ruwe_gt = sum(1 for r in hi if r["ruwe"] and float(r["ruwe"]) > 1.4)
    n_ruwe_null = sum(1 for r in hi if not r["ruwe"])
    n_ruwe_le_or_null = sum(1 for r in hi if not r["ruwe"] or float(r["ruwe"]) <= 1.4)
    assert n_ruwe_gt == 37
    assert n_ruwe_null == 288
    assert n_ruwe_le_or_null == 341

    # Astrometric orbits inside GRAVITY resolution window
    orb_a0 = [r for r in hi if r["orb_period_d"] and r["orb_a0_mas"] and float(r["orb_a0_mas"]) > 0]
    orb_ge2 = [r for r in orb_a0 if float(r["orb_a0_mas"]) >= 2.0]
    assert len(orb_a0) == 25
    assert len(orb_ge2) == 7

    # 4. Positive controls: official JMMC BadCal
    bc_all = [r for r in full if int(r["in_badcal"]) == 1]
    bc_dr4 = [r for r in bc_all if int(r["gaia_matched"]) == 1]
    bc_flagged = [r for r in bc_dr4 if r["contamination_tier"] not in ("CLEAN", "NO_GAIA_MATCH")]
    assert len(bc_all) == 21
    assert len(bc_dr4) == 20
    assert len(bc_flagged) == 17

    # 5. Direct OIFITS2 verification (43 calibrated JMMC OiDB files)
    oi_counts = Counter(r["oi_class"] for r in oif)
    assert len(oif) == 43
    assert oi_counts["BINARY_OR_ASYM_DETECTED"] == 22
    assert oi_counts["MARGINAL_ASYM"] == 12
    assert oi_counts["POINT_SOURCE_CLEAN"] == 9

    bh3_clean = [
        float(r["cp_p95_deg"]) for r in oif
        if r["target"] == "LS_II_+14___13" and r["oi_class"] == "POINT_SOURCE_CLEAN"
    ]
    hip80975 = [float(r["cp_p95_deg"]) for r in oif if r["target"] == "HIP_80975"]
    assert len(bh3_clean) == 3 and min(bh3_clean) == 1.15 and max(bh3_clean) == 1.41
    assert len(hip80975) == 3 and min(hip80975) == 2.00 and max(hip80975) == 2.23

    print("PASS: All 10-year ESO VLTI/GRAVITY x Gaia DR4 audit assertions verified.")
    print(f"  Calibrators: {len(full):,} ({sum(int(r['n_std_files']) for r in full):,} STD files; 1,863 DR4-matched)")
    print(f"  High-conf contaminated: {len(hi)} ({100*len(hi)/len(full):.1f}%), {len(unlisted_hi)} unlisted in JMMC BadCal")
    print(f"  Linked same-night science exposures: 3,909 total high-conf (3,733 unlisted)")
    print(f"  JMMC BadCal control recovery: {len(bc_flagged)}/{len(bc_dr4)} DR4-matched ({100*len(bc_flagged)/len(bc_dr4):.1f}%), {len(bc_flagged)}/{len(bc_all)} overall ({100*len(bc_flagged)/len(bc_all):.1f}%)")
    print(f"  DR4 RUWE > 1.4 blindspot: {n_ruwe_le_or_null}/{len(hi)} ({100*n_ruwe_le_or_null/len(hi):.1f}%) have RUWE <= 1.4 or NULL ({n_ruwe_null} NULL)")
    print(f"  JSDC v2 overlap: {n_jsdc_unlisted}/{len(unlisted_hi)} ({100*n_jsdc_unlisted/len(unlisted_hi):.1f}%) unlisted high-conf stars sit in JSDC v2")
    print(f"  OIFITS2 validation (N={len(oif)}): 22 detected, 12 marginal, 9 clean")
    return full, hi_tbl, oif, summary


def make_plots(full: list[dict[str, str]], oif: list[dict[str, str]]) -> None:
    import io
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    import numpy as np
    from PIL import Image

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 7.9,
        "figure.dpi": 150,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })

    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.8))
    fig.suptitle(
        "10-Year ESO VLTI/GRAVITY Calibrator Audit with Gaia DR4 (1,905 Stars, 5,679 STD Files) & OIFITS2 Validation",
        fontsize=12.0, fontweight="bold", y=0.98,
    )

    # Panel A: Tier breakdown
    ax = axes[0, 0]
    tier_order = [
        ("CLEAN", "Clean Single", "#2ca02c"),
        ("CANDIDATE_RUWE_IPD", "Candidate (RUWE/IPD/RV)", "#ffbf00"),
        ("HIGH_CONF_ACCEL_OR_RESOLVED", "High-Conf Accel/Resolved", "#ff7f0e"),
        ("CONFIRMED_NSS_ORBIT", "Confirmed DR4 Orbit", "#d62728"),
        ("NO_GAIA_MATCH", "No DR4 Match (Bright/Ext)", "#7f7f7f"),
    ]
    labels, n_cals, n_stds, n_scis, cols = [], [], [], [], []
    for key, lbl, col in tier_order:
        sub = [c for c in full if c["contamination_tier"] == key]
        labels.append(lbl)
        n_cals.append(len(sub))
        n_stds.append(sum(int(c["n_std_files"]) for c in sub))
        n_scis.append(sum(int(c["n_linked_sci_files"]) for c in sub))
        cols.append(col)

    y = np.arange(len(labels))
    h = 0.26
    ax.barh(y + h, n_cals, height=h, color=cols, alpha=0.95, label="Unique Calibrators")
    ax.barh(y, n_stds, height=h, color=cols, alpha=0.60, hatch="//", edgecolor="k", linewidth=0.4, label="ESO STD Files")
    ax.barh(y - h, n_scis, height=h, color=cols, alpha=0.35, edgecolor="k", linewidth=0.5, label="Linked Science Files")
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.set_xlabel("Count (log scale)")
    ax.set_title("A. 10-Year ESO GRAVITY Calibrator Multiplicity & Science Impact")
    for i in range(len(labels)):
        ax.text(max(n_cals[i], 1) * 1.18, y[i] + h, f"{n_cals[i]:,}", va="center", fontsize=7.8, fontweight="bold")
        ax.text(max(n_stds[i], 1) * 1.18, y[i], f"{n_stds[i]:,}", va="center", fontsize=7.5)
        ax.text(max(n_scis[i], 1) * 1.18, y[i] - h, f"{n_scis[i]:,}", va="center", fontsize=7.5, color="#333")
    ax.set_xlim(1, 1.5e6)
    ax.legend(loc="upper right", frameon=True, framealpha=0.95, fontsize=7.5)
    ax.text(
        0.985, 0.54,
        "JMMC BadCal Controls: 20 DR4-matched (21 tot)\nBlindly Flagged: 17/20 (85.0%)\nUnlisted High-Conf: 368 (3,733 SCI)",
        transform=ax.transAxes, ha="right", va="center", fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#fff8dc", edgecolor="#cc9900", alpha=0.95),
    )

    # Panel B: Gaia DR4 RUWE vs Linked ESO Science Files
    ax = axes[0, 1]
    for key, lbl, col in tier_order[:4]:
        sub = [c for c in full if c["contamination_tier"] == key and math.isfinite(fval(c, "ruwe"))]
        xs = [max(0.7, int(c["n_linked_sci_files"])) for c in sub]
        ys = [min(35.0, max(0.7, fval(c, "ruwe"))) for c in sub]
        sz = [14 + 2.2 * math.sqrt(int(c["n_std_files"])) for c in sub]
        ax.scatter(xs, ys, s=sz, c=col, alpha=0.65, edgecolors="none", label=f"{lbl} ({len(sub)})")
    bc = [c for c in full if int(c["in_badcal"]) and math.isfinite(fval(c, "ruwe"))]
    ax.scatter(
        [max(0.7, int(c["n_linked_sci_files"])) for c in bc],
        [min(35.0, max(0.7, fval(c, "ruwe"))) for c in bc],
        s=90, marker="*", facecolor="cyan", edgecolor="k", linewidth=0.8, zorder=10,
        label=f"JMMC BadCal ({len(bc)} w/ finite RUWE)",
    )
    by_name = {c["star_name"]: c for c in full}
    ann_specs = [
        ("HD 103125", (-80, 32), "HD 103125 (232 SCI,\n0.30\" comp, RUWE=1.01)"),
        ("HD 99015", (-74, -27), "HD 99015 (68 SCI,\nNSS P=1.11 d)"),
        ("HD 42049", (10, 14), "HD 42049 (53 SCI,\nSB1 P=436 d)"),
        ("HD 140483", (10, -10), "HD 140483 (77 STD, 45 SCI,\nOrb P=2,140 d + 1.74\")"),
    ]
    for name, (ox, oy), label in ann_specs:
        c = by_name.get(name)
        if not c or not math.isfinite(fval(c, "ruwe")):
            continue
        x0 = max(0.7, int(c["n_linked_sci_files"]))
        y0 = min(35.0, max(0.7, fval(c, "ruwe")))
        ax.annotate(
            label, (x0, y0), xytext=(ox, oy), textcoords="offset points",
            fontsize=7.0, fontweight="bold", color="#8b0000",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.75),
            arrowprops=dict(arrowstyle="->", color="#8b0000", lw=0.8),
        )
    ax.axhline(1.4, color="k", ls=":", lw=1.0, alpha=0.7)
    ax.text(
        0.58, 1.50, "RUWE = 1.4 (90.2% of high-conf binaries <= 1.4 or NULL)",
        fontsize=6.9, color="#222",
        bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.80),
    )
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.5, 520)
    ax.set_ylim(0.55, 38)
    ax.set_xlabel("Linked Same-Night ESO GRAVITY Science Files (+1)")
    ax.set_ylabel("Gaia DR4 RUWE (finite subset)")
    ax.set_title("B. Calibrator Astrometric Excess vs. Downstream Science Impact")
    leg_b = ax.legend(loc="upper left", fontsize=7.2, frameon=True, framealpha=0.95)
    leg_b.set_zorder(20)

    # Panel C: Real VLTI/GRAVITY OIFITS2 Screening
    ax = axes[1, 0]
    oi_colors = {
        "POINT_SOURCE_CLEAN": ("#2ca02c", "Point Source Clean"),
        "MARGINAL_ASYM": ("#ffbf00", "Marginal Asymmetry"),
        "BINARY_OR_ASYM_DETECTED": ("#d62728", "Binary / Asymmetry Detected"),
    }
    for cls, (col, lbl) in oi_colors.items():
        sub = [r for r in oif if r["oi_class"] == cls and math.isfinite(fval(r, "v2_med"))]
        ax.scatter(
            [fval(r, "v2_med") for r in sub],
            [max(0.3, fval(r, "cp_p95_deg")) for r in sub],
            s=52, c=col, alpha=0.85, edgecolor="k", linewidth=0.45,
            label=f"{lbl} ({len(sub)})",
        )
    ax.add_patch(Rectangle((0.88, 0.25), 0.17, 2.75, facecolor="#2ca02c", alpha=0.10, edgecolor="#2ca02c", ls="--"))
    ax.text(0.965, 0.38, "Clean Single\nCalibrator Box\n(|CP|<3°, V²~1)", ha="center", va="bottom", fontsize=7.2, color="#1a6b1a", fontweight="bold")
    ax.axhline(3.0, color="#cc7a00", ls="--", lw=0.9)
    ax.axhline(5.0, color="#d62728", ls="--", lw=0.9)

    offsets = {
        "HD_36665": (6, 5), "HIP_47479": (-52, 6), "HD 698": (6, 4),
        "HD_44637": (6, 4), "HD100453": (6, 4), "HIP87813": (5, 5),
        "HIP_80975": (-56, 3), "LS_II_+14___13": (-92, -3),
    }
    seen_lbl = set()
    for r in sorted(oif, key=lambda x: fval(x, "cp_p95_deg", 0.0), reverse=True):
        t = r["target"]
        if t in seen_lbl or t not in offsets:
            continue
        v2m, cpp = fval(r, "v2_med"), fval(r, "cp_p95_deg")
        if t == "LS_II_+14___13" and cpp > 10:
            continue
        lbl = "Gaia BH3 (clean)" if t == "LS_II_+14___13" else t.replace("_", " ")
        ax.annotate(lbl, (v2m, max(0.3, cpp)), xytext=offsets[t], textcoords="offset points",
                    fontsize=7.4, fontweight="bold", color="#222")
        seen_lbl.add(t)
    ax.set_yscale("log")
    ax.set_xlim(0.05, 1.12)
    ax.set_ylim(0.3, 250)
    ax.set_xlabel("Measured GRAVITY Median Squared Visibility $V^2$")
    ax.set_ylabel("95th-Percentile Closure Phase $|\\psi_{ijk}|_{95}$ (deg)")
    ax.set_title(f"C. Real VLTI/GRAVITY OIFITS2 Verification (JMMC OiDB, N={len(oif)})")
    ax.legend(loc="lower left", fontsize=7.4, frameon=True)

    # Panel D: Confirmed Binary Calibrators Inside GRAVITY Beam
    ax = axes[1, 1]
    orb_a0 = [c for c in full if c.get("orb_period_d") and math.isfinite(fval(c, "orb_a0_mas")) and fval(c, "orb_a0_mas") > 0]
    ps = [fval(c, "orb_period_d") for c in orb_a0]
    a0s = [fval(c, "orb_a0_mas") for c in orb_a0]
    scis = [int(c["n_linked_sci_files"]) for c in orb_a0]
    is_bc = [int(c["in_badcal"]) for c in orb_a0]
    sc = ax.scatter(ps, a0s, c=np.log10(np.array(scis) + 1), cmap="inferno_r", s=54, edgecolor="k", lw=0.5, zorder=5)
    cb = fig.colorbar(sc, ax=ax, pad=0.02)
    cb.set_label("log10(Linked Science Files + 1)", fontsize=8)
    bc_plotted = False
    for p, a0, b in zip(ps, a0s, is_bc):
        if b:
            ax.scatter([p], [a0], s=120, marker="*", facecolor="cyan", edgecolor="k", lw=0.7, zorder=8,
                       label="JMMC BadCal" if not bc_plotted else None)
            bc_plotted = True
    ax.axhspan(2.0, 60.0, color="#d62728", alpha=0.10, label="VLTI/GRAVITY Resolution Window (2–60 mas)")
    ax.axhline(2.0, color="#d62728", ls="--", lw=1.0)
    ax.axhline(60.0, color="#d62728", ls=":", lw=1.0)
    ax.text(0.82, 3.6, "GRAVITY $\\lambda/2B \\approx 2$ mas\n(direct CP/$V^2$ corruption)", fontsize=7.2, color="#990000", fontweight="bold")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Gaia DR4 NSS Orbital Period (days)")
    ax.set_ylabel("Gaia DR4 Photocenter Semi-Major Axis $a_0$ (mas)")
    ax.set_title(f"D. Astrometric Binary Calibrators vs. GRAVITY Beam (N={len(orb_a0)} Orbits)")
    ax.legend(loc="lower right", fontsize=7.4, frameon=True)

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150)
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    # Resize cleanly so WebP stays <= 150 KB while remaining crisp
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    out = ASSET_DIR / "gravity_calibrator_contamination_audit.webp"
    for width, quality in [(1600, 82), (1500, 78), (1400, 76), (1320, 74)]:
        scale = width / im.width
        im_r = im.resize((width, int(round(im.height * scale))), Image.Resampling.LANCZOS) if scale < 1.0 else im
        im_r.save(out, "WEBP", quality=quality, method=6)
        if out.stat().st_size <= 148_000:
            break
    print(f"Saved {out} ({out.stat().st_size:,} bytes, {im_r.size[0]}x{im_r.size[1]})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify ESO VLTI/GRAVITY x Gaia DR4 calibrator audit.")
    ap.add_argument("--plots", action="store_true", help="Regenerate WebP publication figure.")
    args = ap.parse_args()
    full, _, oif, _ = verify()
    if args.plots:
        make_plots(full, oif)


if __name__ == "__main__":
    main()
