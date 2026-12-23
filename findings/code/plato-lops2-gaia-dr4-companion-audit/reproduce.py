#!/usr/bin/env python3
"""Offline pure-stdlib verification (and optional figure regeneration via --plots)
for the pre-launch ESA PLATO LOPS2 Input Catalog audit with ESA Gaia DR4.

Data provenance:
  - ESA PLATO LOPS2 FGK P1 (V <= 11.0, N = 16,655) & P2 (V <= 8.5, N = 705)
    target catalog: Boettner (2024), Zenodo 10.5281/zenodo.11428968
    (`LOPS2_targets.csv`, built on the Gaia DR3-based PLATO Input Catalog).
  - Eight ESA Gaia DR4 CDN Parquet tables (`https://cdn.gea.esac.esa.int/Gaia/gdr4`):
    1. GaiaSource (161 LOPS2 HEALPix shards, 15.5" cones + 1,000 +30" RA nulls)
    2. Source_environment/GaiaSourceEnvironment (0.03"-4.0" resolved neighbors)
    3. Non-single_stars/NssTwoBodyOrbit
    4. Non-single_stars/NssAccelerationAstro
    5. Non-single_stars/NssResolvedPair
    6. Spectroscopy/RvsEpochParametersDouble (rv_assumed_sb2, >= 2 epochs)
    7. Spectroscopy/RvsTwoBodyOrbit
    8. Cross_match/Dr3Neighbourhood (exact DR3 provenance of 5,554 unique <4" IDs)

Run from the repository root:
    python3 findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py
    python3 findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py --plots
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLUG = "plato-lops2-gaia-dr4-companion-audit"
ASSETS = HERE.parent.parent / "assets" / SLUG


def verify() -> tuple[dict, list[dict], list[dict]]:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    new_rows = list(csv.DictReader((HERE / "plato_lops2_p1_dr4_new_lt4.csv").open(encoding="utf-8")))
    p2_rows = list(csv.DictReader((HERE / "plato_lops2_p2_dr4_flagged.csv").open(encoding="utf-8")))

    p1 = summary["p1_counts"]
    p2 = summary["p2_counts"]
    n1 = p1["matched"]
    n2 = p2["matched"]

    assert summary["n_plato_lops2_p1_input"] == 16655 and n1 == 16650
    assert summary["n_plato_lops2_p2_input"] == 705 and n2 == 704
    assert p1["any_companion_indicator"] == 10573
    assert p2["any_companion_indicator"] == 486
    assert p1["dr4_major_new_or_nss_or_sb2"] == 7407
    assert p2["dr4_major_new_or_nss_or_sb2"] == 376
    assert p1["nss_or_rvsorb_any"] == 5873 and p2["nss_or_rvsorb_any"] == 260
    assert p1["rvs_sb2_ge2"] == 544 and p2["rvs_sb2_ge2"] == 73
    assert p1["res_lt4_any"] == 4074 and p2["res_lt4_any"] == 213
    assert p1["res_lt4_dr4_new"] == 2587 and p2["res_lt4_dr4_new"] == 188

    # Independently verify counts from the bundled CSV tables
    assert len(new_rows) == p1["res_lt4_dr4_new"] == 2587
    assert len(p2_rows) == p2["any_companion_indicator"] == 486
    assert sum(1 for r in new_rows if r["is_p2"] == "1") == p2["res_lt4_dr4_new"] == 188
    assert sum(1 for r in p2_rows if int(r["n_res_lt4_dr4_new"]) > 0) == 188

    # Verify exact dilution relation X = sqrt(D) on every row of the DR4-new CSV
    for r in new_rows:
        d_val = float(r["dil_D_lt4_dr4_new"])
        x_val = float(r["rad_X_lt4_dr4_new"])
        assert abs(math.sqrt(d_val) - x_val) <= 2e-4, f"X != sqrt(D) on {r['dr4_source_id']}"

    ge5_rows = [r for r in new_rows if float(r["dil_D_lt4_dr4_new"]) >= 1.1025]
    ge10_rows = [r for r in new_rows if float(r["dil_D_lt4_dr4_new"]) >= 1.21]
    snr10_rows = [r for r in new_rows if float(r["dil_D_lt4_dr4_new"]) >= 1.10]
    ge5_p2 = [r for r in ge5_rows if r["is_p2"] == "1"]
    ge10_p2 = [r for r in ge10_rows if r["is_p2"] == "1"]
    snr10_p2 = [r for r in snr10_rows if r["is_p2"] == "1"]

    assert len(ge5_rows) == p1["rad_inflate_lt4_new_ge5pct"] == 615
    assert len(ge10_rows) == p1["rad_inflate_lt4_new_ge10pct"] == 415
    assert len(snr10_rows) == p1["snr_loss_lt4_new_ge10pct"] == 620
    assert len(ge5_p2) == p2["rad_inflate_lt4_new_ge5pct"] == 29
    assert len(ge10_p2) == p2["rad_inflate_lt4_new_ge10pct"] == 23
    assert len(snr10_p2) == p2["snr_loss_lt4_new_ge10pct"] == 30

    ge5_clean_dg = [r for r in ge5_rows if r["best_new_dmag_g"] != "" and float(r["best_new_dmag_g"]) >= 0.0]
    ge5_lt15 = sum(1 for r in ge5_rows if r["best_new_sep_as"] != "" and float(r["best_new_sep_as"]) <= 1.5)
    ge5_cpm = sum(1 for r in ge5_rows if r["best_comp_cpm"] == "CPM")
    ge5_with_pm = sum(1 for r in ge5_rows if r["best_comp_cpm"] in ("CPM", "nonCPM"))
    da = summary["dr4_new_ge5pct_dilution_audit"]
    assert len(ge5_clean_dg) == da["dmag_ge0_clean_primary"] == 603
    assert ge5_lt15 == da["sep_le_1p5_arcsec"] == 573
    assert ge5_cpm == da["kinematics_cpm"] == 515

    # Verify RUWE NULL vs finite-low decomposition
    rd = summary["ruwe_decomposition_major_dr4_binaries"]
    assert rd["p1_missed_finite_low_ruwe_0_to_1p4"] + rd["p1_missed_null_ruwe_in_dr4"] == p1["ruwe_clean_but_dr4_binary"] == 6341
    assert rd["p2_missed_finite_low_ruwe_0_to_1p4"] + rd["p2_missed_null_ruwe_in_dr4"] == p2["ruwe_clean_but_dr4_binary"] == 317
    assert rd["p1_missed_finite_low_ruwe_0_to_1p4"] == 2342
    assert rd["p1_missed_null_ruwe_in_dr4"] == 3999
    assert rd["p2_missed_finite_low_ruwe_0_to_1p4"] == 144
    assert rd["p2_missed_null_ruwe_in_dr4"] == 173

    # Verify camera-tier partition sums to total matched P1
    cams = summary["by_n_cameras"]
    assert sum(cams[k]["matched"] for k in ("6", "12", "18", "24")) == n1
    assert sum(cams[k]["res_lt4_dr4_new"] for k in ("6", "12", "18", "24")) == p1["res_lt4_dr4_new"]
    assert sum(cams[k]["any_companion_indicator"] for k in ("6", "12", "18", "24")) == p1["any_companion_indicator"]

    # Verify NSS period habitable-zone disruption fraction
    pers = [x for x in summary["plot_arrays"]["nss_periods_d"] if x > 0]
    pers_sorted = sorted(pers)
    med_p = pers_sorted[len(pers_sorted) // 2]
    n_hz = sum(1 for x in pers if 150.0 <= x <= 1500.0)
    assert len(pers) == 5037 and n_hz == 1960

    # Verify companion provenance & shifted sky null
    prov = summary["companion_provenance_lt4"]
    assert prov["total_unique_lt4_comp_sids"] == 5554
    assert prov["already_in_dr3"] + prov["brand_new_in_dr4"] == 5554
    assert prov["brand_new_in_dr4"] == 3425
    sh = summary["shifted_null_30as"]
    assert sh["n_shifted"] == 1000 and sh["any_lt1p5"] == 22 and sh["any_lt4p0"] == 124 and sh["any_lt15p0"] == 643

    print("=== Pre-Launch ESA PLATO LOPS2 Input Catalog x Gaia DR4 8-Table Audit ===")
    print(f"Matched targets: P1 (V<=11) = {n1:,}/{summary['n_plato_lops2_p1_input']:,} ({100*n1/summary['n_plato_lops2_p1_input']:.2f}%), "
          f"P2 (V<=8.5) = {n2:,}/{summary['n_plato_lops2_p2_input']:,} ({100*n2/summary['n_plato_lops2_p2_input']:.2f}%)")
    print(f"Any DR4 companion/binary indicator: P1 = {p1['any_companion_indicator']:,} ({100*p1['any_companion_indicator']/n1:.2f}%), "
          f"P2 = {p2['any_companion_indicator']:,} ({100*p2['any_companion_indicator']/n2:.2f}%)")
    print(f"Major DR4 binary (DR4-new <4\" / NSS / SB2): P1 = {p1['dr4_major_new_or_nss_or_sb2']:,} ({100*p1['dr4_major_new_or_nss_or_sb2']/n1:.2f}%), "
          f"P2 = {p2['dr4_major_new_or_nss_or_sb2']:,} ({100*p2['dr4_major_new_or_nss_or_sb2']/n2:.2f}%)")
    print(f"Missed by naive RUWE > 1.4 cut: P1 = {rd['p1_missed_by_ruwe_gt1p4_total']:,} ({100*rd['p1_missed_by_ruwe_gt1p4_total']/n1:.2f}% of P1; "
          f"{rd['p1_missed_null_ruwe_in_dr4']:,} NULL RUWE + {rd['p1_missed_finite_low_ruwe_0_to_1p4']:,} finite 0<RUWE<=1.4)")
    print(f"                                P2 = {rd['p2_missed_by_ruwe_gt1p4_total']:,} ({100*rd['p2_missed_by_ruwe_gt1p4_total']/n2:.2f}% of P2; "
          f"{rd['p2_missed_null_ruwe_in_dr4']:,} NULL RUWE + {rd['p2_missed_finite_low_ruwe_0_to_1p4']:,} finite 0<RUWE<=1.4)")
    print(f"Resolved <4\" companions (any DR4): P1 = {p1['res_lt4_any']:,} ({100*p1['res_lt4_any']/n1:.2f}%), P2 = {p2['res_lt4_any']:,} ({100*p2['res_lt4_any']/n2:.2f}%)")
    print(f"Brand-new DR4-only <4\" (absent from DR3): P1 = {p1['res_lt4_dr4_new']:,} ({100*p1['res_lt4_dr4_new']/n1:.2f}%), "
          f"P2 = {p2['res_lt4_dr4_new']:,} ({100*p2['res_lt4_dr4_new']/n2:.2f}%)")
    print(f"  Unique <4\" companion IDs: {prov['brand_new_in_dr4']:,}/{prov['total_unique_lt4_comp_sids']:,} ({prov['pct_brand_new']:.2f}%) brand-new in DR4")
    print(f"  Shifted +30\" RA sky null (N={sh['n_shifted']:,}): <1.5\"={100*sh['frac_lt1p5']:.2f}%, <4.0\"={100*sh['frac_lt4p0']:.2f}%, <15.0\"={100*sh['frac_lt15p0']:.2f}%")
    print(f"Brand-new DR4-only <4\" dilution impact:")
    print(f"  >=5% radius inflation:  P1 = {len(ge5_rows):,} ({100*len(ge5_rows)/n1:.2f}%; {len(ge5_clean_dg)} with dG>=0), P2 = {len(ge5_p2)} ({100*len(ge5_p2)/n2:.2f}%)")
    print(f"  >=10% radius inflation: P1 = {len(ge10_rows):,} ({100*len(ge10_rows)/n1:.2f}%), P2 = {len(ge10_p2)} ({100*len(ge10_p2)/n2:.2f}%)")
    print(f"  >=10% Earth-twin SNR loss: P1 = {len(snr10_rows):,} ({100*len(snr10_rows)/n1:.2f}%), P2 = {len(snr10_p2)} ({100*len(snr10_p2)/n2:.2f}%)")
    print(f"  Physicality of 615 DR4-new >=5% targets: {ge5_lt15}/{len(ge5_rows)} ({100*ge5_lt15/len(ge5_rows):.1f}%) <=1.5\"; "
          f"{ge5_cpm}/{ge5_with_pm} ({100*ge5_cpm/ge5_with_pm:.1f}%) with PMs are common-proper-motion (CPM)")
    print(f"NSS Two-Body Orbits: {len(pers):,} solutions (median P = {med_p:.1f} d; {n_hz:,} = {100*n_hz/len(pers):.1f}% in 150-1500 d HZ disruption zone)")
    print("Camera-tier breakdown:")
    for k in ("24", "18", "12", "6"):
        c = cams[k]
        m = c["matched"]
        print(f"  {int(k):2d} cameras (N={m:,}): Any={100*c['any_companion_indicator']/m:.1f}%, "
              f"NSS/RVS={100*c['nss_or_rvsorb_any']/m:.1f}%, DR4-new <4\"={100*c['res_lt4_dr4_new']/m:.1f}%, "
              f"DR4-new >=5% Rp bias={c['rad_inflate_lt4_new_ge5pct']} ({100*c['rad_inflate_lt4_new_ge5pct']/m:.1f}%)")
    print("\nALL ASSERTIONS PASSED.")
    return summary, new_rows, p2_rows


def make_plots(summary: dict, new_rows: list[dict]) -> None:
    import io
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    import numpy as np
    from PIL import Image

    ASSETS.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "figure.facecolor": "white",
        "axes.facecolor": "#fbfcfd",
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })

    def save_webp(fig, out_path: Path, max_bytes: int = 148 * 1024) -> None:
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=155)
        plt.close(fig)
        buf.seek(0)
        im = Image.open(buf).convert("RGB")
        # Try crisp WebP qualities until comfortably under 150 KB
        for q in (88, 82, 76, 70, 64, 58):
            im.save(out_path, format="WEBP", quality=q, method=6)
            if out_path.stat().st_size <= max_bytes:
                print(f"Saved {out_path.name}: {im.size[0]}x{im.size[1]}, q={q}, {out_path.stat().st_size/1024:.1f} KB")
                return
        # If still over limit, slightly downscale and save at q=80
        w, h = im.size
        im2 = im.resize((int(w * 0.85), int(h * 0.85)), Image.Resampling.LANCZOS)
        im2.save(out_path, format="WEBP", quality=80, method=6)
        print(f"Saved {out_path.name}: {im2.size[0]}x{im2.size[1]}, q=80, {out_path.stat().st_size/1024:.1f} KB")

    p1 = summary["p1_counts"]
    p2 = summary["p2_counts"]
    pa = summary["plot_arrays"]
    n1 = p1["matched"]
    n2 = p2["matched"]

    # --- Figure 1: Contamination Summary & Separation vs Contrast ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.9), gridspec_kw={"width_ratios": [1.18, 1.0]})
    fig.subplots_adjust(wspace=0.25, left=0.21, right=0.97, top=0.87, bottom=0.12)
    fig.suptitle(
        f"Pre-Launch ESA PLATO LOPS2 Input Catalog Audit with Gaia DR4 (N_P1 = {n1:,} V<=11; N_P2 = {n2:,} V<=8.5)",
        fontsize=11.8, fontweight="bold", y=0.96,
    )

    metrics = [
        ("Any DR4 Companion Flag", "any_companion_indicator", False),
        ("DR4-New Res / NSS / SB2", "dr4_major_new_or_nss_or_sb2", False),
        ("RUWE > 1.4 (Single-Star Cut)", "ruwe_gt1p4", False),
        ("IPD Multi-Peak / Harmonic", "ipd_flag", False),
        ("NSS Any (Orbit+Acc+Pair+RVS)", "nss_or_rvsorb_any", False),
        ("NSS Two-Body Orbit", "nss_two_body", False),
        ("NSS Acceleration", "nss_accel", False),
        ("RVS SB2 Double-Lined (>=2)", "rvs_sb2_ge2", False),
        ("Resolved <4\" (Any DR4)", "res_lt4_any", False),
        ("Brand-New DR4-Only <4\"", "res_lt4_dr4_new", True),
        ("Missed by RUWE > 1.4*", "ruwe_clean_but_dr4_binary", True),
    ]
    labels = [m[0] for m in metrics][::-1]
    keys = [m[1] for m in metrics][::-1]
    hi = [m[2] for m in metrics][::-1]
    vals_p1 = [100.0 * p1[k] / n1 for k in keys]
    cnts_p1 = [p1[k] for k in keys]
    vals_p2 = [100.0 * p2[k] / n2 for k in keys]

    y = np.arange(len(labels))
    h = 0.37
    colors_p1 = ["#c53030" if is_hi else "#2b6cb0" for is_hi in hi]
    bars1 = ax1.barh(y + h / 2, vals_p1, height=h, color=colors_p1, alpha=0.90)
    ax1.barh(y - h / 2, vals_p2, height=h, color="#dd6b20", alpha=0.88)
    for b, v, cnt in zip(bars1, vals_p1, cnts_p1):
        ax1.text(v + 0.7, b.get_y() + b.get_height() / 2, f"{v:.1f}% ({cnt:,})", va="center", fontsize=7.6, fontweight="bold")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.3)
    ax1.set_xlabel("Fraction of PLATO LOPS2 Targets Flagged by Gaia DR4  [%]")
    ax1.set_title("A. Multi-Table Gaia DR4 Companion & Binary Rates")
    ax1.set_xlim(0, max(vals_p1 + vals_p2) * 1.35)
    legend_handles = [
        Patch(facecolor="#2b6cb0", alpha=0.90, label=f"PLATO P1 (V<=11, N={n1:,})"),
        Patch(facecolor="#c53030", alpha=0.90, label="PLATO P1 (DR4-New / RUWE-Missed)"),
        Patch(facecolor="#dd6b20", alpha=0.88, label=f"PLATO P2 (V<=8.5, N={n2:,})"),
    ]
    ax1.legend(handles=legend_handles, loc="center right", bbox_to_anchor=(0.99, 0.35), framealpha=0.94, fontsize=7.6)
    ax1.text(
        0.01, -0.14,
        "*Missed by RUWE > 1.4 = 24.0% NULL RUWE (NSS-routed) + 14.1% finite 0 < RUWE <= 1.4.",
        transform=ax1.transAxes, fontsize=7.3, color="#4a5568", style="italic",
    )

    s_dr3 = np.array(pa["sep_dr3_lt4"], dtype=float)
    d_dr3 = np.array(pa["dmag_dr3_lt4"], dtype=float)
    s_new = np.array(pa["sep_new_lt4"], dtype=float)
    d_new = np.array(pa["dmag_new_lt4"], dtype=float)
    ax2.scatter(s_dr3, d_dr3, s=10, alpha=0.42, color="#4a5568", edgecolors="none",
                label=f"Already in Gaia DR3 ({len(s_dr3):,} pairs)")
    ax2.scatter(s_new, d_new, s=16, alpha=0.82, color="#c53030", edgecolor="white", lw=0.22,
                label=f"Brand-New in Gaia DR4 ({len(s_new):,} pairs)")
    ax2.axvline(1.0, color="#2b6cb0", ls="--", lw=1.0, alpha=0.75)
    ax2.axhline(5.0, color="#718096", ls=":", lw=1.0)
    ax2.invert_yaxis()
    ax2.set_xlabel("Angular Separation from PLATO P1 Target  [arcsec]")
    ax2.set_ylabel("Companion Contrast  Delta G  [mag]  (Brighter Up)")
    ax2.set_title("B. Resolved <4\" Companions: Gaia DR3 vs. Brand-New DR4")
    ax2.set_xlim(0.0, 4.05)
    ax2.legend(loc="lower right", framealpha=0.93, fontsize=7.8)
    sh = summary["shifted_null_30as"]
    prov = summary["companion_provenance_lt4"]
    ax2.text(
        0.03, 0.96,
        f"Unique <4\" IDs brand-new in DR4:\n"
        f"  {prov['brand_new_in_dr4']:,} / {prov['total_unique_lt4_comp_sids']:,} ({prov['pct_brand_new']:.1f}%)\n"
        f"Shifted +30\" RA sky null (N=1,000):\n"
        f"  <1.5\": {100*sh['frac_lt1p5']:.2f}%  |  <4.0\": {100*sh['frac_lt4p0']:.2f}%",
        transform=ax2.transAxes, va="top", fontsize=7.7,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#cbd5e0", alpha=0.94),
    )
    save_webp(fig, ASSETS / "plato_lops2_dr4_contamination_summary.webp")

    # --- Figure 2: Dilution CCDF, Camera Tiers, NSS HZ Periods, All 603 Clean DR4-New >=5% Targets ---
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 9.3))
    fig.subplots_adjust(hspace=0.34, wspace=0.25, left=0.07, right=0.97, top=0.90, bottom=0.07)
    fig.suptitle(
        "PLATO LOPS2 Pre-Launch Impact: Transit-Depth Dilution, Camera Tiers & Habitable-Zone Binaries",
        fontsize=12.0, fontweight="bold", y=0.97,
    )

    ax = axes[0, 0]
    thresholds = np.geomspace(0.2, 60.0, 120)
    for arr_k, lbl, col, ls in [
        ("rad_X_lt4_new", "Brand-New DR4-Only (<4\")", "#c53030", "-"),
        ("rad_X_lt4_all", "All Gaia DR4 Resolved (<4\")", "#2b6cb0", "-"),
        ("rad_X_lt15_all", "All Within 1 PLATO Pixel (<15\")", "#2f855a", "--"),
    ]:
        pct_bias = 100.0 * (np.array(pa[arr_k], dtype=float) - 1.0)
        ccdf = [100.0 * np.sum(pct_bias >= thr) / n1 for thr in thresholds]
        ax.plot(thresholds, ccdf, color=col, ls=ls, lw=2.0, label=lbl)
    ax.axvline(3.0, color="#718096", ls=":", lw=1.1, label="PLATO 3% R_p req.")
    ax.axvline(5.0, color="#dd6b20", ls=":", lw=1.2, label="5% R_p bias")
    ax.axvline(10.0, color="#9b2c2c", ls=":", lw=1.2, label="10% R_p bias")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Apparent-to-True Planet Radius Inflation  (sqrt(D) - 1)  [%]")
    ax.set_ylabel("Fraction of All PLATO P1 Stars Affected  [%]")
    ax.set_title("A. Planet-Radius Bias CCDF from Gaia DR4 Neighbors")
    ax.set_xlim(0.25, 60.0)
    ax.set_ylim(0.05, 50.0)
    ax.legend(loc="lower left", fontsize=7.6, framealpha=0.93)

    ax = axes[0, 1]
    cams = sorted(int(k) for k in summary["by_n_cameras"].keys() if int(k) > 0)
    x = np.arange(len(cams))
    w = 0.25
    any_r = [100.0 * summary["by_n_cameras"][str(c)]["any_companion_indicator"] / summary["by_n_cameras"][str(c)]["matched"] for c in cams]
    nss_r = [100.0 * summary["by_n_cameras"][str(c)]["nss_or_rvsorb_any"] / summary["by_n_cameras"][str(c)]["matched"] for c in cams]
    new_r = [100.0 * summary["by_n_cameras"][str(c)]["res_lt4_dr4_new"] / summary["by_n_cameras"][str(c)]["matched"] for c in cams]
    ax.bar(x - w, any_r, width=w, color="#2b6cb0", label="Any DR4 Companion Flag")
    ax.bar(x, nss_r, width=w, color="#dd6b20", label="DR4 NSS / RVS Binary")
    ax.bar(x + w, new_r, width=w, color="#c53030", label="Brand-New DR4-Only <4\"")
    for xi, (va, vn, vnew) in enumerate(zip(any_r, nss_r, new_r)):
        ax.text(xi - w, va + 0.8, f"{va:.1f}%", ha="center", fontsize=7.5, fontweight="bold")
        ax.text(xi, vn + 0.8, f"{vn:.1f}%", ha="center", fontsize=7.5)
        ax.text(xi + w, vnew + 0.8, f"{vnew:.1f}%", ha="center", fontsize=7.5, color="#9b2c2c")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{c} Cameras\n(N={summary['by_n_cameras'][str(c)]['matched']:,})" for c in cams])
    ax.set_ylabel("Contaminated Target Fraction  [%]")
    ax.set_title("B. Uniform Gaia DR4 Contamination Across Camera Tiers")
    ax.set_ylim(0, max(any_r) * 1.25)
    ax.legend(loc="upper right", fontsize=7.8, framealpha=0.93)

    ax = axes[1, 0]
    pers = np.array([v for v in pa["nss_periods_d"] if v > 0], dtype=float)
    ax.hist(np.log10(pers), bins=32, color="#805ad5", alpha=0.82, edgecolor="white", lw=0.6)
    ax.axvspan(math.log10(150), math.log10(1500), color="#dd6b20", alpha=0.14,
               label="HZ Orbital Disruption Zone (0.4-4 yr)")
    ax.axvline(math.log10(365.25), color="#c53030", ls="--", lw=1.3, label="1 yr (Earth-twin period)")
    n_hz = int(np.sum((pers >= 150) & (pers <= 1500)))
    ax.text(
        0.03, 0.85,
        f"Total NSS Orbits in P1: {len(pers):,}\n"
        f"In 150-1500 d HZ-disruption: {n_hz:,} ({100*n_hz/len(pers):.1f}%)\n"
        f"Median P = {np.median(pers):.1f} d",
        transform=ax.transAxes, fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#cbd5e0", alpha=0.93),
    )
    ax.set_xlabel("log10(Gaia DR4 NSS Orbital Period  [days])")
    ax.set_ylabel("PLATO P1 Binary Count")
    ax.set_title("C. Gaia DR4 NSS Binary Periods in PLATO P1 Target List")
    ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.72), fontsize=7.6, framealpha=0.92)

    ax = axes[1, 1]
    clean_ge5 = [
        r for r in new_rows
        if float(r["dil_D_lt4_dr4_new"]) >= 1.1025
        and r["best_new_dmag_g"] != ""
        and float(r["best_new_dmag_g"]) >= 0.0
    ]
    p1_only = [r for r in clean_ge5 if r["is_p2"] != "1"]
    p2_only = [r for r in clean_ge5 if r["is_p2"] == "1"]
    sc = ax.scatter(
        [float(r["gaiaV"]) for r in p1_only],
        [100.0 * (float(r["rad_X_lt4_dr4_new"]) - 1.0) for r in p1_only],
        c=[min(2.5, float(r["best_new_sep_as"])) for r in p1_only],
        cmap="viridis_r", s=22, alpha=0.72, edgecolor="none", vmin=0.0, vmax=2.5,
        label=f"P1 (8.5<V<=11, N={len(p1_only)})",
    )
    ax.scatter(
        [float(r["gaiaV"]) for r in p2_only],
        [100.0 * (float(r["rad_X_lt4_dr4_new"]) - 1.0) for r in p2_only],
        c=[min(2.5, float(r["best_new_sep_as"])) for r in p2_only],
        cmap="viridis_r", s=62, marker="D", edgecolor="black", lw=0.75, vmin=0.0, vmax=2.5, zorder=5,
        label=f"P2 (V<=8.5, N={len(p2_only)})",
    )
    cbar = fig.colorbar(sc, ax=ax, pad=0.02)
    cbar.set_label("DR4-New Companion Sep [arcsec]", fontsize=8.2)
    ax.axvline(8.5, color="#dd6b20", ls="--", lw=1.2, label="P2 Bright Cut (V=8.5)")
    ax.axhline(10.0, color="#c53030", ls=":", lw=1.1, label="10% R_p Inflation")
    ax.set_xlabel("PLATO Target V Magnitude (gaiaV)")
    ax.set_ylabel("Radius Inflation from DR4-New <4\" Companion  [%]")
    ax.set_title(f"D. All {len(clean_ge5)} Clean (Delta G>=0) >=5% DR4-New Diluted Targets")
    ax.set_ylim(3.0, 93.0)
    ax.legend(loc="upper right", fontsize=7.5, framealpha=0.93)
    save_webp(fig, ASSETS / "plato_lops2_dilution_hz_impact.webp")


def main() -> None:
    ap = argparse.ArgumentParser(description="Verify PLATO LOPS2 x Gaia DR4 audit summary and tables.")
    ap.add_argument("--plots", action="store_true", help="Regenerate WebP diagnostic figures under findings/assets/")
    args = ap.parse_args()
    summary, new_rows, _ = verify()
    if args.plots:
        make_plots(summary, new_rows)


if __name__ == "__main__":
    main()
