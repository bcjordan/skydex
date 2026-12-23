---
id: gw231123-o4-wave-optics-ellis-wormhole-bounds
name: "Three-Waveform Precession Resolution of GW231123 Wave-Optics Lensing & First 0.1–3.5 AU Ellis Wormhole Bounds from 15 O4a/b/c BBHs"
short_description: "Spin precession erases GW231123 wave-optics lensing; 15 O4 BBHs set first 0.1–3.5 AU Ellis wormhole bounds"
subtitle: "GW231123_135430 EW ln B: +24.61 (XAS) → +2.83 (XPHM) → −0.17 (Pv2) · 0/15 O4 BBHs · n_WH(3.5 AU) < 6.19×10⁸ Mpc⁻³ (90% CL)"
claim: "A pre-registered, exact complex-contour float64 wave-optics gravitational-lensing audit (verified to 2.24e-14 against analytic 1F1) of GW231123_135430 and the 14 companion loudest dual-detector (H1+L1) LIGO O4a/O4b/O4c binary black hole mergers (including GW250114_082203 at SNR 78.63) resolves the apparent GW231123 wave-optics lensing / Ellis-wormhole modulation (cf. arXiv:2512.16347) as spin-precession waveform mimicry: across three official LVK waveform families down to 10 Hz, Ellis-wormhole log Bayes factors collapse from +24.61 (aligned IMRPhenomXAS, SNR 18.32) to +2.83 (precessing higher-mode IMRPhenomXPHM, SNR 19.98, flipping preference to Point-Mass +3.13) and vanish completely to -0.17 (precessing IMRPhenomPv2, SNR 21.50 vs. 21.8 catalog; Point-Mass -0.01, Negative-Mass -0.82). With 0/15 mergers passing the empirical <1% false-alarm gate (ln B >= 11.48, calibrated across 285 real-O4-noise unlensed-GR and Ellis-wormhole injection trials), we establish the first calibrated 90% CL cosmological comoving number density upper bounds on mesoscopic 0.1–3.5 AU Ellis traversable wormhole throats, tightening from n_WH < 1.31e12 Mpc^-3 at 0.10 AU to n_WH < 6.19e8 Mpc^-3 at 3.50 AU."
claim_type: null-result
status: candidate
kind: gravitational-wave-lensing-audit
uat:
  - "Gravitational wave astronomy"
  - "Gravitational lensing"
  - "Wormholes"
  - "Black hole physics"
  - "General relativity"
  - "LIGO"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/figure.webp
  figure_caption: "GW231123_135430 wave-optics audit: (a) exact complex-contour diffraction amplification |F(w, y=0.5)| for Ellis wormhole (1/r²), Point-Mass BH (1/r, 2.24×10⁻¹⁴ error vs. analytic ₁F₁), and Negative-Mass (−1/r) lenses; (b) whitened H1+L1 spectrum showing aligned XAS×EW mimicking spin precession across 25–65 Hz; (c) joint Δln L(w_100, y) surface under IMRPhenomXPHM; (d) 3-waveform precession kill-gate showing complete collapse (+24.61 → +2.83 → −0.17)."
  crosshair: false
  scale_label: "LIGO O4a/O4b/O4c H1+L1 wave-optics gravitational lensing audit (15 loudest BBHs)"
  cutout_label: "15-event O4a/b/c BBH census, real-noise injection calibration, and 0.1–3.5 AU Ellis wormhole bounds"
  cutouts:
    - src: findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_mesoscopic_wormhole_bounds.webp
      label: "(a) 15 loudest H1+L1 O4a/b/c BBHs (0/15 pass <1% FAR gate ln B >= 11.48); (b) real-noise Ellis-WH injection efficiency heatmap (225 trials); (c) calibrated 90% CL comoving density bounds on 0.1–3.5 AU Ellis wormhole throats; (d) 60-trial real-O4-noise unlensed-GR false-alarm calibration"
identifiers:
  - "GW231123_135430"
summary_rows:
  - label: GW231123 3-waveform verdict
    value: "ln B_EW: +24.61 → +2.83 → −0.17"
    dim: "XAS (18.3) → XPHM (20.0) → Pv2 (21.5); 100% erased"
  - label: diffraction accuracy
    value: "2.24 × 10⁻¹⁴ max rel. err"
    dim: "Complex-contour float64 vs. analytic ₁F₁ (240w × 48y)"
  - label: O4a/b/c BBH census
    value: "0 / 15 pass <1% FAR gate"
    dim: "ln B >= 11.48 (60 real-noise GR nulls); GW250114 SNR 78.63"
  - label: injection calibration
    value: "285 real-O4-noise trials"
    dim: "60 unlensed GR nulls + 225 Ellis-WH injections (46.7–62.2% eff.)"
  - label: Ellis WH bound (0.10–3.50 AU)
    value: "n_WH < 6.19 × 10⁸ Mpc⁻³"
    dim: "90% CL at 3.50 AU (2.68×10⁹ at 0.59 AU; 1.31×10¹² at 0.10 AU)"
reproduce:
  command: "python3 findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/reproduce.py"
  files:
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/reproduce.py
      label: Zero-network verification of diffraction accuracy, 3-waveform GW231123 collapse, FAR calibration, and 0.1–3.5 AU comoving bounds
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/table_o4_bbh_waveoptics_results.csv
      label: Full 15-event O4a/b/c H1+L1 wave-optics Bayes factor table across XAS, XPHM, and Pv2
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/table_ellis_wormhole_density_bounds.csv
      label: 25-point calibrated 90% CL comoving number density bounds on 0.1–3.5 AU Ellis wormhole throats
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/waveoptics_verification.json
      label: Complex-contour diffraction accuracy checks vs. exact analytic 1F1 and Ellis geometric-optics limit
    - path: findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_waveoptics_summary.json
      label: Complete per-event likelihood scans, 60 real-noise null trials, 75-cell injection efficiency cube, and cosmology bounds
  data_inputs: "GWOSC public 4096 Hz H1+L1 strain for GWTC-4.1 (O4a), GWTC-5.0 (O4b), and GWTC-6.0 (O4c); LALSimulation 8.0.2 (IMRPhenomXAS, IMRPhenomXPHM, IMRPhenomPv2)"
credit:
  observed_by: "LIGO-Virgo-KAGRA Collaboration (GWOSC public O4a/O4b/O4c strain releases)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "LIGO O4a, O4b, and O4c (GWOSC 4096 Hz H1+L1 strain)"
  release: "GWTC-4.1 / GWTC-5.0 / GWTC-6.0 public strain"
  usage_rules: "CC0 / Public Domain (GWOSC open data)"
known_check:
  date: "2026-12-22"
  sources:
    - "GWOSC GWTC-4.1 / GWTC-5.0 / GWTC-6.0"
    - "arXiv:2512.16347 (GW231123 lensing / microlensing discussion)"
    - "OpenAlex / arXiv literature check on GW231123"
    - "Local Skydex catalog cross-check (prior ligo-o4-waveoptics-lensing-smmf-subsolar-survey covered Point-Mass BH microlensing + sub-solar SMMF; 0 prior Ellis 1/r² wormhole wave-optics bounds or 3-waveform Pv2 audits)"
  result: "Extends prior Point-Mass O4 microlensing checks (ligo-o4-waveoptics-lensing-smmf-subsolar-survey) to exact complex-contour Ellis 1/r² traversable wormhole and Negative-Mass (−1/r) wave-optics diffraction, adds a third independent precessing waveform check (IMRPhenomPv2 -> EW ln B = −0.17) on GW231123_135430, and establishes the first calibrated 0.1–3.5 AU Ellis wormhole comoving density bounds."
reported_to: "not yet"
---

## Plain-language summary

Using exact complex-contour wave-optics lensing integrals across three official LIGO waveform models, we show that apparent Ellis-wormhole and point-mass diffraction ripples in the massive merger `GW231123_135430` vanish completely once spin precession is modeled. Extending this calibrated search across the 15 loudest LIGO O4a/b/c mergers yields zero detections and sets the first observational upper limits on the cosmic abundance of `0.1–3.5 AU` traversable Ellis wormhole throats.

## Introduction

When a gravitational wave passes a compact lens whose time delay matches the wave period, wave-optics diffraction imprints frequency-dependent interference ripples onto the chirp. Recent work on the heavy O4a merger `GW231123_135430` ($m_1 \approx 137\,M_\odot$, $m_2 \approx 101\,M_\odot$, $z \approx 0.40$, catalog $\rho = 21.8$; cf. `arXiv:2512.16347`) motivated testing whether its spectral modulation reflects wave-optics lensing by a black hole or traversable wormhole rather than strong spin precession.

## Methods

We evaluate the 1D Hankel diffraction integral $F(w, y)$ in exact `float64` on a `240 w × 48 y` grid ($w \in [0.02, 120]$, $y \in [0.15, 2.50]$) by deforming both $x \to \infty$ and the $x \to 0$ Ellis singularity onto steepest-descent contours for three potentials: Ellis `1/r²` wormholes (`EW`, $\psi = -1/x$), Point-Mass black holes (`PM`, $\psi = +\ln x$), and Negative-Mass repulsive lenses (`NM`, $\psi = -\ln x$). The integrator matches analytic ${}_1F_1$ Point-Mass evaluations to `2.24 × 10⁻¹⁴` max relative error and the Ellis high-$w$ geometric-optics limit to `4.76 × 10⁻⁴` at $(w=40, y=1.5)$.

We analyze public GWOSC `4096 Hz` H1+L1 strain ($f_{\rm low} = 10\,\text{Hz}$) for the 15 verified dual-detector loudest O4a/b/c BBHs using `lalsimulation 8.0.2` (`IMRPhenomXAS`, `IMRPhenomXPHM`, `IMRPhenomPv2`). Pre-registered kill-gates were calibrated with `285` exact `float64` real-O4-noise trials (`60` unlensed GR nulls + `225` Ellis-wormhole injections across $w_{100} \in [0.3, 30]$, $y \in [0.3, 2.0]$, $\rho \in \{22, 35, 60\}$). Scripts and tables are in `findings/code/gw231123-o4-wave-optics-ellis-wormhole-bounds/`.

## Results

On `GW231123_135430`, aligned-spin `IMRPhenomXAS` ($\rho = 18.32$) cannot fit the `28–38 Hz` trough and `50–65 Hz` peak, yielding spurious wave-optics peaks (`EW ln B = +24.61`, `PM = +24.07`, `NM = +14.65`). Turning on precession slashes the signal by `21.8` log-units under `IMRPhenomXPHM` (`EW = +2.83`, flipping preference to `PM = +3.13`, $\rho = 19.98$) and erases it completely under `IMRPhenomPv2` (**`EW = -0.17`**, **`PM = -0.01`**, **`NM = -0.82`**, $\rho = 21.50$ vs. `21.8` catalog).

| Waveform (`GW231123_135430`) | Physics Modeled | H1+L1 $\rho$ | $\ln\mathcal{B}_{\rm EW}$ | $\ln\mathcal{B}_{\rm PM}$ | $\ln\mathcal{B}_{\rm NM}$ | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `IMRPhenomXAS` | Aligned spins, $(2,2)$ | `18.32` | `+24.61` | `+24.07` | `+14.65` | Precession mimicry |
| `IMRPhenomXPHM` | Precessing + higher modes | `19.98` | `+2.83` | `+3.13` | `+0.99` | Slashed by `21.8`; `PM > EW` |
| `IMRPhenomPv2` | Precessing effective spin | **`21.50`** | **`-0.17`** | **`-0.01`** | **`-0.82`** | **100% erased (unlensed GR)** |

![O4a/b/c 15-BBH wave-optics census, real-noise calibration, and 0.1–3.5 AU Ellis wormhole bounds](findings/assets/gw231123-o4-wave-optics-ellis-wormhole-bounds/o4_mesoscopic_wormhole_bounds.webp)

Across all 15 loud O4a/b/c BBHs—led by `GW250114_082203` ($\rho = 78.63$, `EW = -5.55`, `PM = -6.77`)—**`0/15` pass the empirical `<1% FAR` gate** ($\ln\mathcal{B}_{\rm EW} \ge 11.48$; precessing gated null $q_{99} = +10.98$). `GW231028_153006` ($\rho = 21.54$) shows sub-threshold, waveform-stable values (`EW = +2.87`, `PM = +3.03/+3.04`, `PM > EW`). Real-noise Ellis injections recover `46.7%` ($\rho=22$), `53.3%` ($\rho=35$), and `62.2%` ($\rho=60$) for $y \le 1.0$, reaching $y = 1.5\text{–}2.0$ at $\rho = 60$. Integrating the calibrated flat-$\Lambda\text{CDM}$ optical depth sets the first 90% CL comoving bounds on `0.1–3.5 AU` Ellis throats:

| Throat $a$ (AU) | Ref. $R_E$ (pc) | Ref. $w_{100}$ | Calibrated 90% CL $n_{\rm WH}$ ($\text{Mpc}^{-3}$) | Ideal $y \le 1$ ($\text{Mpc}^{-3}$) |
| :---: | :---: | :---: | :---: | :---: |
| `0.100` | `0.0367` | `0.37` | **`1.31 × 10¹²`** | `4.09 × 10¹⁰` |
| `0.243` | `0.0664` | `1.22` | **`2.73 × 10¹⁰`** | `1.25 × 10¹⁰` |
| `0.592` | `0.1201` | `4.00` | **`2.68 × 10⁹`** | `3.82 × 10⁹` |
| `1.439` | `0.2173` | `13.08` | **`9.93 × 10⁸`** | `1.17 × 10⁹` |
| `3.500` | `0.3930` | `42.80` | **`6.19 × 10⁸`** | `3.57 × 10⁸` |

## Discussion

`GW250207_115645` and `GW230814_230901` were excluded due to single-detector NaNs at merger, leaving `15` dual-detector BBHs. Three caveats apply: (1) bounds target zero-ADM-mass Ellis `1/r²` throats (`0.1–3.5 AU`), whereas massive wormholes reduce toward Point-Mass `1/r` lensing (companion 90% CL $f_{\rm DM} < 23.8$ at $379\,M_\odot$, complementing the 353-BBH Point-Mass survey `ligo-o4-waveoptics-lensing-smmf-subsolar-survey`); (2) we maximize intrinsic GR parameters rather than running full joint precessing-plus-lensing nested sampling; and (3) `GW231123` shows residual template sensitivity between `IMRPhenomXPHM` ($\rho = 19.98$) and `IMRPhenomPv2` ($\rho = 21.50$). Joint Bayesian precessing-plus-lensing inference with `NRSur7dq4` and `SEOBNRv5PHM` on `GW231123` and O5 high-SNR mergers provides the decisive follow-up test.
