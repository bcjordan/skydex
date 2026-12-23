---
id: vlbi-gaia-dr4-jet-orthogonal-smbhb-survey
name: "25-Year VLBI (rfc_2026d) × Gaia DR4 × DESI DR1 Jet-Orthogonal SMBHB Survey & Optical Jet-Knot Proper Motion"
batch_count: 23
short_description: "4,199 VLBI-jet AGN in Gaia DR4: 3x parallel jet-knot motion and 23 jet-orthogonal SMBHB candidates led by PKS 1020-103"
claim: "Cross-matching the Astrogeo VLBI catalog rfc_2026d (23,864 compact radio sources, 1980-2026), parsec-scale VLBI jet position angles (Plavin et al. 2022), DESI DR1 qmassiron v1.7, and six ESA Gaia DR4 tables across 4,199 isolated extragalactic (|b| >= 20 deg) VLBI-jet AGN recovers the downstream optical-jet parallel offset control at p = 2.45e-78 (+13.1 sigma permutation; 2.65x downstream/upstream ratio) and reveals a 3.0x parallel-over-orthogonal excess in Gaia DR4 66-month proper motions (122 vs. 41 sources at >3 sigma, Wilcoxon p = 0.0134), directly tracking optical synchrotron jet-knot motion. Orthogonal to the jet axis, strict isolation and covariance cuts yield 23 vetted supermassive black hole binary (SMBHB) or dual-AGN candidates (18 positional |Z_perp| >= 5, 5 proper-motion |Z_mu_perp| >= 4), led in multi-messenger evidence by RFC J1022-1037 (PKS 1020-103, z = 0.197; Z_mu_perp = +6.73 sigma and an 8.0 yr NEOWISE-R W1 modulation with p_DRW = 0.003 against 1,000 fitted red-noise nulls) and compact point-like quasar outliers J1601+1357 (Z_perp = -64.4 sigma), J2250+1419 (Z_perp = -27.1 sigma), and J1345+3823 (Z_perp = -13.1 sigma), alongside an honest null Gaia DR4 NSS overlap (0/5,514) and zero astrometric confirmation among 110 SDSS-to-DESI 20-year spectroscopic-shift radio quasars."
claim_type: archival survey
status: candidate
kind: smbhb-astrometric-survey
uat:
  - "Supermassive black holes"
  - "Relativistic jets"
  - "Very long baseline interferometry"
  - "Space astrometry"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: findings/assets/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/hero_pks1020_legacy_vlbi_gaia.webp
  cutout_label: "PKS 1020-103 (RFC J1022-1037, z = 0.197) · Legacy DR10 grz with VLBI jet axis (PA -29 deg) & Gaia DR4 +6.73σ jet-orthogonal PM (27.6\"×27.6\", N up, E left)"
  fov_arcsec: 27.6
  scale_label: "5.0\" scale (27.6\" Legacy DR10 FOV)"
  figure: findings/assets/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/vlbi_gaia_dr4_jet_orthogonal_smbhb.webp
  figure_caption: "VLBI-Gaia DR4 jet-parallel control (4,199 AGN), jet-orthogonal offset & 66-mo PM planes (23 candidates), and 11-yr NEOWISE W1 curves."
  crosshair: false
coords: null
identifiers:
  - "RFC J1022-1037"
  - "PKS 1020-103"
  - "Gaia DR4 3767469724922500352"
  - "RFC J1601+1357"
  - "RFC J2250+1419"
  - "RFC J1345+3823"
  - "RFC J1355-3709"
summary_rows:
  - label: positive control (N=4,199)
    value: "median |d_par| 0.386 vs 0.265 mas"
    dim: "Wilcoxon p = 2.45e-78 (+13.1 sigma perm); Down/Up = 2.65x; signed d_perp = -0.007 mas (p = 0.575)"
  - label: 66-mo optical jet PM
    value: "122 parallel vs 41 orthogonal (>3s)"
    dim: "N = 4,196 clean AGN; 3.0x parallel excess (Wilcoxon p = 0.0134) tracing optical jet-knot motion"
  - label: vetted candidates
    value: "23 isolated jet-orthogonal AGN"
    dim: "18 pos-orth (|Z_perp| >= 5) + 5 PM-orth (|Z_mu_perp| >= 4); zero <3.5\" Gaia DR4 neighbors"
  - label: lead multi-evidence hit
    value: "RFC J1022-1037 (PKS 1020-103)"
    dim: "z = 0.197 double-peaked QSO; Z_mu_perp = +6.73s, P_W1 = 8.0 yr (p_DRW = 0.003); RUWE = 2.04 caveat"
  - label: null NSS & 20-yr spec
    value: "0/5,514 DR4 NSS; 0/110 dual hits"
    dim: "3,524 VariAgn (63.9%), 0 NSS orbits/accels/pairs; SDSS->DESI |dv| > 350 km/s reflect line-estimator offsets"
reproduce:
  command: "python3 findings/code/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/reproduce.py"
  files:
    - path: findings/code/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/reproduce.py
      label: "Pure-stdlib verification of control tests, 66-month PM counts, candidate gates, and spectroscopic overlap"
    - path: findings/code/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/summary.json
      label: "Population decomposition arrays (N = 4,199), auxiliary table counts, vetted candidates, and NEOWISE previews"
    - path: findings/code/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/jet_orthogonal_smbhb_candidates.csv
      label: "Complete 23-object catalog of vetted isolated jet-orthogonal SMBHB / dual-AGN candidates"
    - path: findings/code/vlbi-gaia-dr4-jet-orthogonal-smbhb-survey/sdss_desi_20yr_radio_qso_shifts.csv
      label: "Complete 110-object SDSS DR7Q/DR16Q to DESI DR1 multi-epoch radio-QSO velocity-shift table"
  repo: null
  data_inputs: "Public Astrogeo Radio Fundamental Catalog rfc_2026d (23,864 VLBI sources); Plavin, Kovalev & Pushkarev (2022, ApJS 260:4) Table 2 jet position angles; ESA Gaia DR4 public archive (GaiaSource, VariAgn, GaiaSourceEnvironment, NssTwoBodyOrbit, NssAccelerationAstro, NssResolvedPair); DESI DR1 qmassiron v1.7 VAC; SDSS DR7Q/DR16Q via VizieR; NASA/IPAC NEOWISE-R 11-year single-exposure photometry."
credit:
  observed_by: "Astrogeo VLBI / International VLBI Service; ESA Gaia Mission (Data Release 4); DESI Collaboration (DR1); Sloan Digital Sky Survey (DR7Q/DR16Q); NASA NEOWISE-R Mission"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted cross-matching, covariance projection, and Monte Carlo validation"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted archival analysis (crediting prior double-peaked Balmer-line binary tests on PKS 1020-103 by Lewis et al. 2010, Liu et al. 2016, and Doan et al. 2019/2020, and prior Skydex Gaia DR4 quasar astrometry/periodicity audits)"
data:
  survey: "Astrogeo VLBI (rfc_2026d) × ESA Gaia DR4 × DESI DR1 × SDSS × NEOWISE-R"
  release: "rfc_2026d (2026-12-14), Gaia DR4 (2026-12), DESI DR1 qmassiron v1.7, NEOWISE-R Years 1–11 (2014–2024)"
  usage_rules: "Public non-embargoed archival data; derived catalogs, summary JSON, pure-stdlib verification script, and compressed WebP figure only."
known_check:
  date: "2026-12-23"
  sources:
    - "All 13,342 Skydex repository files searched by RFC name, Gaia DR4 source_id, and coordinates (0/23 candidates listed); explicitly crediting related Skydex Gaia DR4 quasar studies quasar-varstrometry-gaia-dr4 (flux-coupled photocentre offsets & host/scan-angle caveats) and periodic-quasar-black-hole-binary-claims-tested (out-of-sample red-noise audit of 222 periodic-quasar SMBHB claims)"
    - "OpenAlex, arXiv, AAVSO VSX, ATNF Pulsar Catalogue, and NED TAP cross-checks across all 23 candidates"
    - "Prior literature on RFC J1022-1037 (PKS 1020-103, z = 0.1966): Lewis et al. (2010, ApJS 187, 416), Liu et al. (2016, ApJ 817, 42), and Doan et al. (2019/2020, MNRAS, doi:10.1093/mnras/stz2705) double-peaked Balmer-line binary tests; VSX automated YSO misclassification ASASSN-V J102232.82-103744.3"
    - "Prior literature on RFC J1601+1357 (CARLA high-z RLQ study, 2019, doi:10.1093/mnras/stz3333), RFC J2250+1419 (PKS 2247+14 young/CSS radio AGN, 2019, doi:10.1093/mnras/stz2981), and VLBI-Gaia parsec-scale core-shift offsets (Plavin et al. 2022, ApJS 260:4; 2025 MNRAS, doi:10.1093/mnras/staf1480)"
  result: "Zero of 23 vetted candidates appear in any prior Skydex entry. Live NED TAP confirms extragalactic QSO/galaxy counterparts for the sample, identifying RFC J1022-1037 as the known z = 0.197 double-peaked broad-line quasar PKS 1020-103 (previously investigated spectroscopically for binarity, now independently recovered via Gaia DR4 jet-orthogonal proper motion and 11-yr NEOWISE W1 modulation) and revealing low-z extended host galaxies for PM-orthogonal outliers RFC J1058-0615 (IC 0659, z = 0.048) and RFC J1506+1250 (NGC 5852, z = 0.022), which we flag transparently as high-RUWE host-light/scan-angle risks."
reported_to: "not yet"
---

## Plain-language summary

Optical light from active galactic nuclei (AGN) is systematically pulled downstream along their parsec-scale relativistic radio jets, whereas a supermassive black hole binary (SMBHB) or dual nucleus can shift the optical photocenter perpendicular to the jet. Analyzing 4,199 isolated extragalactic VLBI-jet AGN in Gaia Data Release 4, we measure a 3-to-1 excess of 66-month optical proper motion along the radio jet axis—tracking moving optical jet knots—and isolate 23 vetted jet-orthogonal SMBHB candidates led by the double-peaked quasar `RFC J1022-1037` (`PKS 1020-103`).

## Introduction

Milliarcsecond offsets between VLBI radio cores and Gaia optical centroids predominantly align downstream along parsec-scale radio jets (Plavin et al. 2022). Decomposing both VLBI–Gaia DR4 offsets and 66-month proper motions into jet-parallel ($\parallel$) and jet-orthogonal ($\perp$) axes turns this optical-jet alignment into an internal positive control while isolating perpendicular outliers sensitive to sub-kiloparsec binaries, dual AGN, or recoil.

## Methods

We cross-matched Astrogeo `rfc_2026d` (`23,864` VLBI sources, `1980–2026`, scaling raw `eRA` by $\cos\delta$ after verifying $|\delta| > 85^\circ$ sources) with unambiguous parsec-scale VLBI jet position angles (`9,138` sources, $\sigma_{\mathrm{PA}} \le 20^\circ$; Plavin et al. 2022) and `DESI DR1 qmassiron v1.7` (`1,067` `<2"` overlaps). Across `|b| >= 20°` (`7,156` AGN), `5,514` matched Gaia DR4 (`<0.5"`) across six tables (`GaiaSource`, `VariAgn`, `GaiaSourceEnvironment`, `NssTwoBodyOrbit`, `NssAccelerationAstro`, `NssResolvedPair`); we vetoed `6` parallax-detected Galactic radio stars and excluded `<3.5"` Gaia neighbors. Offsets $\Delta\boldsymbol{\theta}$ and proper motions $\boldsymbol{\mu}$ were projected onto $(\hat{e}_\parallel, \hat{e}_\perp)$ with full 2×2 Gaia+VLBI covariance plus jet-PA error propagation, and 11-year (`2014–2024`) `NEOWISE-R` W1 light curves of the 23 isolated ($\sigma_{\mathrm{PA}} \le 12^\circ$) orthogonal candidates were calibrated against 1,000 fitted Ornstein–Uhlenbeck red-noise nulls per object.

## Results

Across `N = 4,199` clean isolated AGN ($\sigma_\parallel, \sigma_\perp < 2$ mas), the parallel control passes overwhelmingly (`median |Δθ_∥| = 0.386` vs. `|Δθ_⊥| = 0.265 mas`, Wilcoxon `p = 2.45e-78`, `+13.09σ` permutation; `P90 = 2.151` vs. `1.230 mas`, KS `p = 1.11e-39`; signed `median Δθ_∥ = +0.081 mas`, `p = 2.02e-31` vs. `Δθ_⊥ = -0.007 mas`, `p = 0.575`; `701/842` or `83.25%` of `>3σ` offsets parallel-dominant with `2.65×` downstream/upstream ratio `430/162`). In 66-month Gaia DR4 proper motions (`N = 4,196`), `122` sources exceed `3σ` parallel to the jet versus `41` orthogonal (`3.0×` excess, Wilcoxon `p = 0.0134`), directly measuring optical synchrotron jet-knot motion. Among `5,514` matched AGN, `3,524` (`63.9%`) appear in `VariAgn` but `0` appear in Gaia DR4 NSS orbit/acceleration/pair tables (honest null). Strict orthogonal cuts isolate **23 vetted candidates** (`18` positional `|Z_⊥| >= 5`, `5` PM `|Z_μ⊥| >= 4`; full table in `jet_orthogonal_smbhb_candidates.csv`):

| RFC Name (NED ID) | `G` | `z` | `Δθ_⊥` (`Z_⊥`) | `Z(μ_⊥)` | `RUWE` | `P_W1` yr (`p_DRW`) | Notes |
|---|---:|---:|---:|---:|---:|---:|---|
| `J1022-1037` (`PKS 1020-103`) | `17.49` | `0.197` | `+0.78 mas` (`+1.6σ`) | **`+6.73σ`** | `2.04` | **`8.00` (`0.003`)** | Known double-peaked QSO; top multi-evidence hit |
| `J1601+1357` (`WISEA J1601+1357`) | `18.36` | `2.234` | **`-25.58 mas` (`-64.4σ`)** | `+0.04σ` | `1.00` | `1.20` (`0.412`) | Point-like QSO; `~215 pc` orthogonal offset |
| `J2250+1419` (`PKS 2247+14`) | `16.79` | `0.235` | **`-26.09 mas` (`-27.1σ`)** | `+2.42σ` | `1.06` | `8.00` (`0.437`) | Bright CSS/young radio QSO; `~98 pc` offset |
| `J1355-3709` (`WISEA J1355-3709`) | `20.02` | — | **`-9.67 mas` (`-21.6σ`)** | `-0.82σ` | `0.97` | `1.48` (`0.995`) | Point-like `VariAgn`; stochastic mid-IR |
| `J1345+3823` (`FBQS J1345+3823`) | `17.87` | `1.852` | **`-3.91 mas` (`-13.1σ`)** | `-2.48σ` | `1.00` | `3.46` (`0.620`) | Compact `~33 pc` offset + concordant `-2.5σ` PM |
| `J1058-0615` (`IC 0659`) | `20.22` | `0.048` | `-66.52 mas` (`-8.4σ`) | `-8.12σ` | `3.15` | `2.66` (`0.701`) | Extended low-`z` galaxy (host/scan-angle caveat) |
| `J1506+1250` (`NGC 5852`) | `20.18` | `0.022` | `-36.16 mas` (`-5.2σ`) | `-6.64σ` | `3.70` | `5.71` (`0.978`) | Extended low-`z` galaxy (host/scan-angle caveat) |

Cross-matching `RFC × DESI DR1` with `SDSS DR7Q/DR16Q` (`110` radio QSOs, `sdss_desi_20yr_radio_qso_shifts.csv`) yields shifts up to `838 km/s` (`J0255-0259`), but `0 / 7` objects with `|Δv| > 350 km/s` show `|Z_⊥| > 3`; these predominantly reflect `Mg II` vs. `C IV` systemic-redshift estimator differences rather than confirmed orbital acceleration.

## Discussion

All five PM-orthogonal outliers exhibit elevated `RUWE` (`1.43–3.70`) and `ipd_gof_harmonic_amplitude` (`0.28–1.06`), including low-`z` host galaxies `IC 0659` (`J1058-0615`) and `NGC 5852` (`J1506+1250`); as shown in `quasar-varstrometry-gaia-dr4`, extended host light coupled to Gaia's scan angle can mimic astrometric motion, and `periodic-quasar-black-hole-binary-claims-tested` highlights red-noise false positives over ~1–2 cycles (while `PKS 1020-103` was previously studied for double-peaked Balmer-line binarity vs. eccentric disks by Lewis et al. 2010, Liu et al. 2016, and Doan et al. 2019/2020). Sharp jet bends or CSS radio structures (e.g., `PKS 2247+14`) also remain viable alternatives, and DPAC NSS excludes faint QSOs (`0/5,514`). Decisive follow-up requires Gaia DR4 per-transit scan-angle modeling of `PKS 1020-103` and multi-frequency VLBI plus HST/JWST/AO imaging of the point-like (`RUWE ~ 1.0`) outliers `J1601+1357`, `J2250+1419`, and `J1345+3823`.
