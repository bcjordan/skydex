#!/usr/bin/env python3
"""Stdlib-only deterministic verifier for the Multi-Probe Horizon & Wormhole Census.

Recomputes all headline statistics, control calibrations, Poisson limits, and
Takahashi & Asada (2013) flat-LCDM Ellis strong-lensing ratios directly from
the bundled CSV tables and summary JSON.
"""
from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M_SUN_G = 1.98847e33
YR_S = 3.15576e7
C_CGS = 2.99792458e10


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check_close(label: str, got: float, expected: float, rtol: float = 2e-3) -> None:
    if expected == 0.0:
        ok = abs(got) <= rtol
    else:
        ok = abs(got - expected) / abs(expected) <= rtol
    if not ok:
        raise AssertionError(f"{label}: got {got:.6g}, expected {expected:.6g} (rtol={rtol})")


def verify_horizon_xray(summary: dict) -> None:
    bhs = read_csv("gaia_26bh_horizon_xray_ir.csv")
    ctrls = read_csv("gaia_260ctrl_xray.csv")
    assert len(bhs) == 26, f"Expected 26 BHs, got {len(bhs)}"
    assert len(ctrls) == 260, f"Expected 260 controls, got {len(ctrls)}"

    undet = [r for r in bhs if r["detected"].strip().lower() != "true"]
    det = [r for r in bhs if r["detected"].strip().lower() == "true"]
    assert len(undet) == 25 and len(det) == 1
    assert det[0]["name"] == "Gaia-BH10"
    assert det[0]["xray_src"] == "2SXPS"
    check_close("Gaia-BH10 sep_arcsec", float(det[0]["xray_sep"]), 0.35, rtol=1e-3)

    # Recompute stacked 95% CL surface radiative efficiency across all 25 undetected BHs
    inv_eta_sum = sum(
        ((float(r["mdot_bhl_msun_yr"]) * M_SUN_G / YR_S) * (C_CGS ** 2)) / float(r["L_x_erg_s"])
        for r in undet
    )
    inv_eta_peri = sum(
        ((float(r["mdot_bhl_peri_msun_yr"]) * M_SUN_G / YR_S) * (C_CGS ** 2)) / float(r["L_x_erg_s"])
        for r in undet
    )
    eta_stack = 1.0 / inv_eta_sum
    eta_peri = 1.0 / inv_eta_peri
    check_close("eta_95_stack_all_undet", eta_stack, summary["eta_95_stack_all_undet_bhl"], rtol=1e-4)
    check_close("eta_95_stack_peri", eta_peri, summary["eta_95_stack_peri_bhl"], rtol=1e-4)

    mdots = [float(r["mdot_bhl_msun_yr"]) for r in bhs]
    dex_span = math.log10(max(mdots) / min(mdots))
    check_close("mdot_bhl_dex_span", dex_span, summary["mdot_bhl_dex_span"], rtol=2e-3)

    by_eta = sorted(bhs, key=lambda r: float(r["eta_surf_limit"]))
    assert by_eta[0]["name"] == "Gaia-BH15"
    check_close("Gaia-BH15 eta_surf_limit", float(by_eta[0]["eta_surf_limit"]), 1.73814e-6, rtol=1e-3)

    # Recompute matched coronal binary control rates
    tight_c = [c for c in ctrls if float(c["P_d"]) < 10.0]
    wide_c = [c for c in ctrls if float(c["P_d"]) >= 10.0]
    tight_det = [c for c in tight_c if int(c["detected"]) == 1]
    wide_det = [c for c in wide_c if int(c["detected"]) == 1]
    assert len(tight_c) == 10 and len(tight_det) == 8
    assert len(wide_c) == 250 and len(wide_det) == 0
    med_log_ratio = statistics.median(float(c["log_Lx_Lbol"]) for c in tight_det)
    check_close("tight control median log10(Lx/Lbol)", med_log_ratio, -3.099, rtol=2e-3)

    print(
        f"[OK] Pillar 1 (Horizon X-Ray Stack): 26 BHs vs 260 controls | "
        f"eta_surf <= {eta_stack:.2e} (peri {eta_peri:.2e}) across {dex_span:.2f} dex | "
        f"tight controls {len(tight_det)}/{len(tight_c)} at log(Lx/Lbol)={med_log_ratio:.2f} | "
        f"Gaia-BH10 2SXPS sep={float(det[0]['xray_sep']):.2f}\""
    )


def verify_dai_stojkovic(summary: dict) -> None:
    bhs = read_csv("gaia_26bh_dai_stojkovic_orbits.csv")
    ctrls = read_csv("gaia_45ctrl_orbits.csv")
    assert len(bhs) == 26 and len(ctrls) == 45

    bh_sec = [max(float(r["dchi2_sec_astro"]), float(r["dchi2_sec_rv"])) for r in bhs]
    ct_sec = [max(float(r["dchi2_sec_astro"]), float(r["dchi2_sec_rv"])) for r in ctrls]
    bh_per = [float(r["max_dchi2_periodic"]) for r in bhs]
    ct_per = [float(r["max_dchi2_periodic"]) for r in ctrls]
    bh_pa = [float(r["peri_apa_var_ratio"]) for r in bhs if r["peri_apa_var_ratio"]]
    ct_pa = [float(r["peri_apa_var_ratio"]) for r in ctrls if r["peri_apa_var_ratio"]]

    stats = summary["bh_vs_control_stats"]
    check_close("bh_med_dchi2_sec", statistics.median(bh_sec), stats["bh_med_dchi2_sec"], rtol=1e-2)
    check_close("ctrl_med_dchi2_sec", statistics.median(ct_sec), stats["ctrl_med_dchi2_sec"], rtol=1e-2)
    check_close("bh_med_dchi2_per", statistics.median(bh_per), stats["bh_med_dchi2_per"], rtol=1e-2)
    check_close("ctrl_med_dchi2_per", statistics.median(ct_per), stats["ctrl_med_dchi2_per"], rtol=1e-2)
    check_close("bh_med_peri_apa", statistics.median(bh_pa), stats["bh_med_peri_apa_ratio"], rtol=1e-2)
    check_close("ctrl_med_peri_apa", statistics.median(ct_pa), stats["ctrl_med_peri_apa_ratio"], rtol=1e-2)

    # Recompute inverse-variance combined 95% CL bounds across all 26 BHs
    iv_ext = sum(1.0 / (float(r["da_akep_sec_err"]) ** 2) for r in bhs if float(r["da_akep_sec_err"]) > 0)
    iv_rad = sum(1.0 / (float(r["da_rad_monopole_err"]) ** 2) for r in bhs if float(r["da_rad_monopole_err"]) > 0)
    pop_ext_95 = 1.96 / math.sqrt(iv_ext)
    pop_rad_95 = 1.96 / math.sqrt(iv_rad)

    b_ext = summary["bounds_external_dipole_da_over_akep"]
    b_rad = summary["bounds_radial_monopole_da_over_akep"]
    check_close("pop_ext_95ul", pop_ext_95, b_ext["population_combined_95ul"], rtol=1e-4)
    check_close("pop_rad_95ul", pop_rad_95, b_rad["population_combined_95ul"], rtol=1e-4)
    check_close("med_ext_95ul", statistics.median(float(r["da_akep_sec_95ul"]) for r in bhs), b_ext["median_26bh_95ul"], rtol=1e-4)
    check_close("med_rad_95ul", statistics.median(float(r["da_rad_monopole_95ul"]) for r in bhs), b_rad["median_26bh_95ul"], rtol=1e-4)

    bh4 = next(r for r in bhs if r["name"] == "Gaia-BH4")
    check_close("Gaia-BH4 ext 95ul", float(bh4["da_akep_sec_95ul"]), 2.5926e-7, rtol=1e-3)
    check_close("Gaia-BH4 rad 95ul", float(bh4["da_rad_monopole_95ul"]), 1.6745e-4, rtol=1e-3)

    print(
        f"[OK] Pillar 2 (Dai-Stojkovic 26 BHs): pop |da_r/a_Kep| < {pop_rad_95:.2e}, "
        f"|da_ext/a_Kep| < {pop_ext_95:.2e} | Gaia-BH4 < {float(bh4['da_akep_sec_95ul']):.2e} (ext), "
        f"< {float(bh4['da_rad_monopole_95ul']):.2e} (rad)"
    )


def verify_microlensing(summary: dict) -> None:
    aud = read_csv("ogle_16_triggers_forensic_audit.csv")
    assert len(aud) == 16
    survivors = [r for r in aud if int(r["survives_forensic"]) != 0]
    assert len(survivors) == 0, f"Expected 0 forensic survivors, got {len(survivors)}"

    offsets = [float(r["local_season_offset_pct"]) for r in aud]
    assert all(o < 0.0 for o in offsets), "All 16 initial triggers must have negative seasonal offsets"
    check_close("min seasonal offset pct", min(offsets), -2.99, rtol=1e-2)
    check_close("max seasonal offset pct", max(offsets), -0.51, rtol=1e-2)

    neg_free = sum(1 for r in aud if float(r["dchi2_free_local_base"]) < 0.0)
    neg_slope = sum(1 for r in aud if float(r["dchi2_vs_pspl_slope"]) < 0.0)
    assert neg_free == 11 and neg_slope == 16

    # Recompute exact zero-event Poisson 90% and 95% CL upper limits
    n_dual = int(summary["dual_wing_covered"])
    n_clean = int(summary["analyzed_clean_baseline"])
    eff_ellis = float(summary["free_local_baseline_end_to_end_injections"]["ellis_eff_all"])
    eff_rep = float(summary["stiff_baseline_injections"]["rep_eff"])
    assert n_dual == 1423 and n_clean == 2918

    f_ellis_90 = -math.log(0.10) / (n_dual * eff_ellis)
    f_ellis_95 = -math.log(0.05) / (n_dual * eff_ellis)
    f_rep_90 = -math.log(0.10) / (n_clean * eff_rep)
    f_rep_95 = -math.log(0.05) / (n_clean * eff_rep)

    b = summary["bounds"]
    check_close("f_ellis_90", f_ellis_90, b["f_ellis_90_ul"], rtol=2e-3)
    check_close("f_ellis_95", f_ellis_95, b["f_ellis_95_ul"], rtol=2e-3)
    check_close("f_rep_90", f_rep_90, b["f_repulsive_90_ul"], rtol=2e-3)
    check_close("f_rep_95", f_rep_95, b["f_repulsive_95_ul"], rtol=2e-3)

    print(
        f"[OK] Pillar 3 (OGLE-IV + Gaia DR4 Microlensing): 0/16 triggers survive "
        f"(offsets {max(offsets):+.2f}% to {min(offsets):+.2f}%) | "
        f"f_Ellis < {f_ellis_90*100:.3f}% (90% CL), f_rep < {f_rep_90*100:.4f}% (90% CL)"
    )


def verify_cosmological_lensing(summary: dict) -> None:
    euc_103 = read_csv("euclid_103_dark_deflector_audit.csv")
    qso_41 = read_csv("gaia_dr4_qso_doublets_audit.csv")
    assert len(euc_103) == 103
    assert len(qso_41) == 41

    n_mer = sum(1 for r in euc_103 if int(r["n_euclid_mer_2arcsec"]) > 0)
    n_wise = sum(1 for r in euc_103 if int(r["n_wise_3arcsec"]) > 0)
    n_dark = sum(1 for r in euc_103 if int(r["truly_dark_flag"]) != 0)
    assert n_mer == 101 and n_wise == 83 and n_dark == 0

    in_ls = [r for r in qso_41 if int(r["n_ls"]) > 0]
    ext_ls = [r for r in in_ls if int(r["has_ext_gal"]) == 1]
    assert len(in_ls) == 22 and len(ext_ls) == 16

    # Re-verify Takahashi & Asada (2013) ratios at a = 0.1, 1.0, 10.0 pc from curves
    curves = summary["cosmo_bounds_takahashi_asada_2013"]["curves"]
    by_a = {round(c["a_pc"], 2): c for c in curves}
    r_01 = by_a[0.10]["n95_sqls_2013"] / by_a[0.10]["n95_euclid_dr1"]
    r_10 = by_a[1.00]["n95_sqls_2013"] / by_a[1.00]["n95_euclid_dr1"]
    r_10g = by_a[1.00]["n95_sqls_2013"] / by_a[1.00]["n95_gaia_dr4"]
    r_100 = by_a[10.00]["n95_sqls_2013"] / by_a[10.00]["n95_euclid_dr1"]
    check_close("Euclid/SQLS ratio at 0.1 pc", r_01, 69458.6, rtol=1e-2)
    check_close("Euclid/SQLS ratio at 1.0 pc", r_10, 406.39, rtol=1e-2)
    check_close("Gaia/SQLS ratio at 1.0 pc", r_10g, 72.46, rtol=1e-2)
    check_close("Euclid/SQLS ratio at 10.0 pc", r_100, 102.56, rtol=1e-2)

    # Independent flat-LCDM optical-depth check at a = 1.0 pc (Om=0.3, OL=0.7, h=0.7)
    def chi_hinv(z: float, steps: int = 200) -> float:
        dz = z / steps
        s = 0.0
        for i in range(steps):
            zm = (i + 0.5) * dz
            s += dz / math.sqrt(0.3 * (1.0 + zm) ** 3 + 0.7)
        return 2997.92458 * s

    def d_a(z1: float, z2: float) -> float:
        return (chi_hinv(z2) - chi_hinv(z1)) / (1.0 + z2)

    def solve_ellis_u_max(f_min: float) -> float:
        # Exact Ellis (1/r^2) image equation: r^3 - u r^2 - 1 = 0 (+), r^3 + u r^2 - 1 = 0 (-)
        best_u = 0.0
        for i in range(1, 2000):
            u = 3.0 * i / 2000.0
            # Solve r_p > 0 and r_n > 0 by Newton's method
            rp = max(1.0, u + 0.5)
            rn = 0.7
            for _ in range(25):
                rp -= (rp**3 - u * rp**2 - 1.0) / (3.0 * rp**2 - 2.0 * u * rp)
                rn -= (rn**3 + u * rn**2 - 1.0) / (3.0 * rn**2 + 2.0 * u * rn)
            mup = (rp / u) / (1.0 + 2.0 / (rp**3))
            mun = (rn / u) / (1.0 + 2.0 / (rn**3))
            if mun / mup >= f_min:
                best_u = u
        return best_u

    def tau_unit(a_pc: float, z_s: float, th_min: float, th_max: float, u_max: float) -> float:
        a_h = a_pc * 1e-6 * 0.7
        ds = d_a(0.0, z_s)
        n_steps = 120
        z0, z1 = 0.02, z_s - 0.02
        dz = (z1 - z0) / (n_steps - 1)
        tot = 0.0
        for i in range(n_steps):
            zl = z0 + i * dz
            dl = d_a(0.0, zl)
            dls = d_a(zl, z_s)
            th_e = (0.25 * math.pi * (dls / (dl * ds)) * (a_h**2)) ** (1.0 / 3.0)
            sep = 2.0 * th_e * 206264.806247
            if th_min <= sep <= th_max:
                sigma = math.pi * (dl * th_e * u_max) ** 2
                tot += ((1.0 + zl) ** 2) * sigma * 2997.92458 / math.sqrt(0.3 * (1.0 + zl) ** 3 + 0.7) * dz
        return tot

    n95_sqls_1pc = 2.996 / (50836.0 * tau_unit(1.0, 1.6, 1.0, 20.0, solve_ellis_u_max(10 ** (-0.4 * 1.25))))
    n95_euc_1pc = 2.996 / (5.0e6 * tau_unit(1.0, 1.5, 0.3, 8.0, solve_ellis_u_max(0.10)))
    check_close("recomputed SQLS n95(1 pc)", n95_sqls_1pc, by_a[1.00]["n95_sqls_2013"], rtol=2e-2)
    check_close("recomputed Euclid n95(1 pc)", n95_euc_1pc, by_a[1.00]["n95_euclid_dr1"], rtol=2e-2)

    print(
        f"[OK] Pillar 4 (Cosmological Ellis Lensing): 101/103 MER + 83/103 AllWISE -> 0/15,071 dark | "
        f"n_WH,95(1 pc) < {by_a[1.00]['n95_euclid_dr1']:.2e} h^3 Mpc^-3 ({r_10:.1f}x tighter than SQLS; "
        f"{r_01:,.0f}x at 0.1 pc)"
    )


def main() -> int:
    summary = json.loads((HERE / "census_summary_and_bounds.json").read_text(encoding="utf-8"))
    verify_horizon_xray(summary["horizon_absence_xray_stack"])
    verify_dai_stojkovic(summary["dai_stojkovic_26bh_orbits"])
    verify_microlensing(summary["galactic_ellis_repulsive_microlensing"])
    verify_cosmological_lensing(summary["cosmological_ellis_strong_lensing"])
    print("ALL 4 MULTI-PROBE HORIZON & WORMHOLE CENSUS CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
