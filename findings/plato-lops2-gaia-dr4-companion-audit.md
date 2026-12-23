---
id: plato-lops2-gaia-dr4-companion-audit
name: "Pre-Launch ESA PLATO LOPS2 Input Catalog Audit with Gaia DR4: Companion Census, RUWE Blindspot & Transit Dilution"
batch_count: 2587
short_description: "Gaia DR4 8-table audit of 16,650 PLATO LOPS2 FGK stars: 63.5% flagged, 2,587 DR4-new <4\" pairs, 615 >=5% radius bias"
claim: "Auditing 16,650/16,655 (99.97%) official ESA PLATO LOPS2 Input Catalog FGK P1 targets (V <= 11.0; including 704/705 ultra-bright P2 V <= 8.5 targets; Boettner 2024, Zenodo 10.5281/zenodo.11428968) across eight ESA Gaia DR4 tables—extending Daniel (2026, Zenodo 10.5281/zenodo.25228568), who audited NSS orbits on a 204,567-star sky proxy when the official PIC was unreachable—reveals that 10,573 P1 stars (63.50%) and 486 P2 stars (69.03%) carry a Gaia DR4 companion or binary indicator, including 7,407 P1 (44.49%) and 376 P2 (53.41%) major DR4 binaries (DR4-new <4\" resolved pairs, NSS/RVS orbits or accelerations, or double-lined RVS SB2 spectra). A naive RUWE > 1.4 cut misses 6,341/7,407 (85.6%; 38.08% of P1; 317/376 = 45.03% of P2), comprising 3,999 P1 stars (24.02%) with RUWE = NULL in DR4 (94.7% astrometric NSS solutions replacing the 5-parameter fit) plus 2,342 (14.07%; 144 P2 = 20.45%) with finite 0 < RUWE <= 1.4. Exact Dr3Neighbourhood provenance shows 3,425/5,554 (61.67%) unique <4\" companion IDs are absent from Gaia DR3, affecting 2,587 P1 (15.54%) and 188 P2 (26.70%) stars; exclusively from these DR4-only <4\" companions (inside PLATO's 15\" pixel), 615 P1 stars (3.69%; 29 P2; 93.2% <=1.5\", 85.1% common-proper-motion) suffer >=5% planet-radius inflation (415 >=10%) and 620 suffer >=10% Earth-twin transit-SNR loss, while 1,960/5,037 (38.9%) DR4 NSS orbits fall in the 150-1,500 d habitable-zone disruption range and contamination remains uniform (61.4%-65.3%) across all 6/12/18/24-camera tiers."
claim_type: archival survey
status: candidate
kind: exoplanet-target-catalog-audit
uat:
  - "Exoplanet systems"
  - "Binary stars"
  - "Space astrometry"
  - "Transit photometry"
  - "Spectroscopic binary stars"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  figure: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dr4_contamination_summary.webp
  figure_caption: "Multi-table Gaia DR4 binary/companion rates across 16,650 PLATO LOPS2 P1 and 704 P2 stars (left) and <4\" separation vs. contrast showing 61.7% of unique neighbors absent from Gaia DR3 (right)."
  crosshair: false
  cutout_label: "ESA PLATO LOPS2 x Gaia DR4 pre-launch companion audit and transit dilution"
  cutouts:
    - src: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dr4_contamination_summary.webp
      label: "Gaia DR4 8-table companion rates for PLATO P1/P2, RUWE blindspot, and <4\" DR3 vs. DR4-new contrast-separation distribution"
    - src: findings/assets/plato-lops2-gaia-dr4-companion-audit/plato_lops2_dilution_hz_impact.webp
      label: "PLATO planet-radius inflation CCDF, uniform 6-24 camera contamination, 5,037 NSS habitable-zone binary periods, and all 603 clean >=5% DR4-new diluted targets"
coords: null
identifiers:
  - "Gaia DR4 5479021820243653376"
  - "Gaia DR4 4722780982535868032"
  - "Gaia DR4 5286634051619528576"
  - "Gaia DR4 4869051595656758400"
  - "Gaia DR4 5545839000135347328"
  - "Gaia DR4 5562435788848849408"
summary_rows:
  - label: official PIC coverage
    value: "16,650 / 16,655 P1 (99.97%)"
    dim: "704 / 705 ultra-bright P2 (V <= 8.5) across 6, 12, 18, and 24 PLATO cameras (LOPS2)"
  - label: DR4 binary / companion rate
    value: "63.50% P1 (69.03% P2)"
    dim: "10,573 P1 & 486 P2 any flag; 7,407 P1 (44.49%) & 376 P2 (53.41%) major DR4-new/NSS/SB2"
  - label: RUWE > 1.4 blindspot
    value: "6,341 P1 (38.08%) missed"
    dim: "3,999 (24.02%) RUWE = NULL in DR4 (94.7% NSS-routed) + 2,342 (14.07%) finite 0 < RUWE <= 1.4"
  - label: DR4-only <4\" companions
    value: "2,587 P1 (15.54%) | 188 P2 (26.70%)"
    dim: "3,425 / 5,554 (61.67%) unique <4\" IDs absent from DR3; +30\" sky null 2.20% <1.5\", 12.40% <4\""
  - label: DR4-only transit dilution
    value: "615 P1 >=5% R_p (415 >=10%)"
    dim: "620 >=10% Earth-twin SNR loss; 93.2% <=1.5\", 85.1% CPM; 1,960/5,037 NSS orbits in 150-1,500 d"
reproduce:
  command: "python3 findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py"
  files:
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/reproduce.py
      label: "Pure-stdlib verification of all P1/P2 counts, RUWE decomposition, camera tiers, and dilution catalog (--plots regenerates WebP figures)"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/summary.json
      label: "Complete 8-table audit counts, shifted +30\" sky null, camera-tier matrix, NSS period array, and RUWE NULL vs. finite breakdown"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/plato_lops2_p1_dr4_new_lt4.csv
      label: "All 2,587 PLATO LOPS2 P1 targets with brand-new Gaia DR4-only <4\" companions absent from Gaia DR3"
    - path: findings/code/plato-lops2-gaia-dr4-companion-audit/plato_lops2_p2_dr4_flagged.csv
      label: "All 486 flagged ultra-bright PLATO LOPS2 P2 (V <= 8.5) RV-follow-up targets with full 8-table DR4 indicators"
  repo: null
  data_inputs: "ESA PLATO LOPS2 Input Catalog FGK target list (Boettner 2024, Zenodo 10.5281/zenodo.11428968, LOPS2_targets.csv, derived from the Gaia DR3-based PIC); public ESA Gaia DR4 CDN Parquet archive (https://cdn.gea.esac.esa.int/Gaia/gdr4: GaiaSource, Source_environment/GaiaSourceEnvironment, Non-single_stars/NssTwoBodyOrbit, Non-single_stars/NssAccelerationAstro, Non-single_stars/NssResolvedPair, Spectroscopy/RvsEpochParametersDouble, Spectroscopy/RvsTwoBodyOrbit, Cross_match/Dr3Neighbourhood)."
credit:
  observed_by: "ESA Gaia Mission (Data Release 4); ESA PLATO Mission Input Catalog Consortium (Montalto et al. 2021; Nascimbeni et al. 2022, 2025; Boettner 2024)"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted catalog querying, dilution modeling, and verification"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "ESA Gaia Data Release 4 x ESA PLATO LOPS2 Input Catalog"
  release: "Gaia DR4 (2026-12) and PLATO LOPS2 PIC (Zenodo 11428968)"
  usage_rules: "Public non-embargoed ESA Gaia DR4 and Zenodo PLATO Input Catalog data; derived tables and compressed WebP figures only."
known_check:
  date: "2026-12-22"
  sources:
    - "Daniel (2026, Zenodo 10.5281/zenodo.25228568): checked DR4 NSS multiplicity on a 204,567-star LOPS2 sky proxy (7.4% -> 15.0%) because the official PIC was unreachable"
    - "All existing Skydex findings (0 prior PLATO LOPS2 Gaia DR4 audits; explicitly cites gaia-dr4-exoplanet-host-companions-ruwe-audit for Roman-calibrated DR4 RUWE drop)"
    - "ESA Gaia DR4 Cross_match/Dr3Neighbourhood (exact DR3 provenance across all 5,554 unique <4\" companion IDs)"
    - "Washington Double Star Catalog (VizieR B/wds/wds), AAVSO VSX, OpenAlex, and arXiv checks on top high-dilution illustrative P2 and 24-camera P1 targets"
  result: "Zero prior Skydex entries or published papers audit the official ESA PLATO LOPS2 P1/P2 Input Catalog across all eight Gaia DR4 tables. Daniel (2026, Zenodo 10.5281/zenodo.25228568) audited NSS orbits on a proxy sample when the official PIC was unavailable and did not compute <4\"/15\" resolved DR4-only dilution, Dr3Neighbourhood provenance, RVS SB2 rates, RUWE NULL vs. finite decomposition, or 6-24 camera breakdowns. Among top bright equal-contrast P2/P1 illustrative systems (absent from Gaia DR3 and the DR3 PIC), WDS independently confirms prior visual-binary detections (e.g., WDS 06425-6145, 03327-6034, 06560-4221) while confirming they remain unscreened in the DR3-based LOPS2 target list."
reported_to: "not yet"
---

## Plain-language summary

ESA's PLATO mission will stare at its first southern field (`LOPS2`) to detect habitable-zone Earth-sized planets around bright Sun-like stars, using `15"` pixels that blend close companions into target light curves. Auditing `16,650` prime `P1` stars (`V <= 11`, including `704` `P2` targets) across eight ESA Gaia Data Release 4 (DR4) tables shows `63.5%` carry a binary or close-companion indicator—including `2,587` stars with `<4"` neighbors absent from Gaia DR3 and `615` facing `>=5%` planet-radius inflation from DR4-only companions alone.

## Introduction

The `LOPS2` PLATO Input Catalog (PIC) used Gaia DR3 to select `16,655` prime FGK `P1` targets (`V <= 11.0`, `705` `P2` `V <= 8.5`) meeting a `3%–5%` Earth-twin radius-accuracy budget. Inside PLATO's `15"` pixel (`~30"–45"` masks), unmodeled `<4"` companions dilute transit depths by $D = 1 + \sum F_c/F_*$, inflating apparent radii by $X = \sqrt{D}$ and reducing transit SNR by $1/D$. Extending Daniel (2026, Zenodo `10.5281/zenodo.25228568`), who checked DR4 NSS orbits on a `204,567`-star sky proxy when the official PIC was unreachable, we audit all eight Gaia DR4 tables directly on the official `LOPS2` `P1`/`P2` catalog.

## Methods

We cross-matched `16,650 / 16,655` (`99.97%`; `704 / 705` `P2`) FGK targets from `LOPS2_targets.csv` (Boettner 2024, Zenodo `10.5281/zenodo.11428968`, preserving `6`/`12`/`18`/`24`-camera tiers) across `161` LOPS2 shards of the ESA Gaia DR4 archive (`GaiaSource`, `GaiaSourceEnvironment`, `NssTwoBodyOrbit`, `NssAccelerationAstro`, `NssResolvedPair`, `RvsEpochParametersDouble`, `RvsTwoBodyOrbit`, and `Cross_match/Dr3Neighbourhood`). We extracted `0.03"–15.0"` neighbors, measured field-star background rates using `1,000` `+30"` RA-shifted controls (`2.20%` `<1.5"`, `12.40%` `<4.0"`, `64.30%` `<15.0"`), and verified exact DR3 provenance for all `5,554` unique `<4"` companion IDs. Twenty-two close PIC pairs resolve to a shared DR4 primary (`10,551` unique primaries across `10,573` flagged rows; `484` across `486` `P2` rows).

## Results

Across all eight tables, **`10,573` (`63.50%`)** of `P1` and **`486` (`69.03%`)** of `P2` targets trigger at least one DR4 flag, and **`7,407` (`44.49%`)** of `P1` (**`376` = `53.41%`** of `P2`) carry a major DR4 binary detection (`<4"` DR4-new pair, NSS/RVS orbit or acceleration, or `RvsEpochParametersDouble` `SB2 >= 2`):

|Gaia DR4 Indicator|PLATO `P1` (`N = 16,650`)|PLATO `P2` (`N = 704`)|Pre-Launch Impact|
|---|---:|---:|---|
|**Any DR4 Flag**|**`10,573` (`63.50%`)**|**`486` (`69.03%`)**|Union of `<4"`, NSS/RVS, SB2, IPD, `RUWE > 1.4`|
|**Major DR4 Binary**|**`7,407` (`44.49%`)**|**`376` (`53.41%`)**|DR4-new `<4"`, NSS/RVS, or `SB2 >= 2`|
|`RUWE > 1.4`|`1,928` (`11.58%`)|`79` (`11.22%`)|Misses `85.6%` of major DR4 binaries|
|**Missed by `RUWE > 1.4`**|**`6,341` (`38.08%`)**|**`317` (`45.03%`)**|`3,999` `RUWE = NULL` + `2,342` finite `<=1.4`|
|Any `NSS` / `RVS` Orbit|`5,873` (`35.27%`)|`260` (`36.93%`)|`3,474` two-body, `1,372` acc., `1,424` pair, `1,555` RVS|
|`RVS SB2 >= 2`|**`544` (`3.27%`)**|**`73` (`10.37%`)**|RV mass-measurement contaminant in `P2`|
|Resolved `<4"` (Any DR4)|`4,074` (`24.47%`)|`213` (`30.26%`)|`2.0x` (`P1`) / `2.4x` (`P2`) above `+30"` null|
|**DR4-Only `<4"` (Not in DR3)**|**`2,587` (`15.54%`)**|**`188` (`26.70%`)**|`3,425/5,554` (`61.67%`) unique IDs new in DR4|
|**DR4-Only `R_p` Bias `>=5%` / `>=10%`**|**`615` (`3.69%`) / `415` (`2.49%`)**|**`29` (`4.12%`) / `23` (`3.27%`)**|`620` `P1` (`30` `P2`) lose `>=10%` transit SNR|

Consistent with Roman-calibrated sub-arcsecond DR4 benchmarks (`gaia-dr4-exoplanet-host-companions-ruwe-audit`), **`6,341 / 7,407` (`85.6%`)** of major DR4 binaries fail to trigger `RUWE > 1.4`: **`3,999` (`24.02%` of `P1`; `173` `P2`) have `RUWE = NULL`** in DR4 `GaiaSource` (`94.7%` of all `4,001` `RUWE = NULL` flagged targets are routed into astrometric NSS fits), and **`2,342` (`14.07%` of `P1`; `144` `P2` = `20.45%`) have finite `0 < RUWE <= 1.4`** (`1,305` DR4-new `<4"` pairs, `1,309` NSS/RVS solutions, `259` SB2s, `106` with `>=5%` DR4-new radius bias).

Among the `615` `P1` stars with `>=5%` DR4-only radius bias (`603` with `ΔG >= 0`, `12` with `ΔG < 0`; `962` all-DR4 `<4"`, `1,417` `<15"`), **`573/615` (`93.2%`) lie within `1.5"`** and **`515/605` (`85.1%`) with PMs are common-proper-motion (`CPM`) binaries**. Contamination is uniform across camera tiers, including the **`24`-camera core (`N = 2,321`)**: `61.4%` any flag, `35.4%` NSS/RVS, `12.7%` DR4-only `<4"`, and `72` (`3.1%`) with `>=5%` DR4-only bias (`61.9%`, `62.6%`, `65.3%` for `18`, `12`, `6` cameras). Of `5,037` `NssTwoBodyOrbit` solutions in `P1` (median `P = 389.3 d`), **`1,960` (`38.9%`)** fall in the `150–1,500 d` habitable-zone disruption zone.

|`Gaia DR4` Target|Tier/Cam|`V`|`RUWE`|Sep (`"`)|`ΔG`|DR4-New `R_p` Bias|SB2 / Kinematics & WDS|
|---|---|---:|---:|---:|---:|---:|---|
|`5479021820243653376`|`P2`/12|7.38|2.97|0.068|+0.004|**+87.1%** (`3` new)|`28`-ep SB2; WDS `06425-6145`|
|`4722780982535868032`|`P2`/6|7.96|1.54|0.736|+0.322|**+56.6%** (`2` new)|`44`-ep SB2, `CPM`; WDS `03327-6034`|
|`5286634051619528576`|`P2`/12|8.34|17.76|0.138|+0.631|**+41.8%** (`2` new)|WDS `06542-6228` (`0.20"`)|
|`4869051595656758400`|`P2`/6|8.19|6.09|0.157|+0.020|**+41.1%** (`2` new)|`CPM`; WDS `04232-3620`|
|`5562435788848849408`|`P1`/24|10.55|`NULL`|0.827|+0.049|**+39.9%** (`1` new)|`CPM`, `NssResolvedPair`; WDS `06560-4221`|
|`5545839000135347328`|`P2`/6|8.32|`NULL`|1.008|+0.116|**+37.8%** (`1` new)|`36`-ep SB2, `CPM`; WDS `08050-3419`|

## Discussion

WDS (`B/wds/wds`) independently validates DR4 separations and contrasts on the brightest equal-flux systems while proving that known visual binaries remained absent from Gaia DR3 and entered the current LOPS2 PIC unscreened. Dilution factors use Gaia `G`-band ratios (close to PLATO's `500–1,000 nm` bandpass; red companions need `BP`/`RP` updates during mask design), and `12` of `615` targets have `ΔG < 0` (brighter neighbor swap). Pre-launch PIC updates should replace `RUWE <= 1.4` single-star filters with explicit checks across `RUWE IS NULL`, `GaiaSourceEnvironment`, `NSS`, and `RvsEpochParametersDouble`.
