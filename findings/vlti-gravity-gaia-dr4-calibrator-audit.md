---
id: vlti-gravity-gaia-dr4-calibrator-audit
name: "10-Year ESO VLTI/GRAVITY Calibrator Contamination Audit with Gaia DR4"
batch_count: 368
short_description: "368 unlisted binary/triple ESO VLTI/GRAVITY calibrators in Gaia DR4 affecting 3,909 archive science exposures"
claim: "Cross-matching the complete 10-year ESO VLTI/GRAVITY ObsCore archive (27,955 public files: 5,679 STD calibrator files across 1,905 unique stars paired with 22,276 same-night SCI exposures) against five ESA Gaia DR4 multiplicity tables identifies 378 (19.8%) high-confidence binary, triple, accelerating, or <2.5\" resolved calibrators—203 confirmed NSS orbits (including 10 DR4 NssMultipleOrbits triples) and 175 high-confidence >=5-sigma accelerators or resolved pairs—of which 368 are unlisted in JMMC BadCal (336 listed in JSDC v2), affecting 3,909 linked ESO science exposures (3,733 from unlisted calibrators). The pipeline blindly recovers 17/20 (85.0%; 17/21 = 81.0% overall) DR4-matched official JMMC BadCal controls, reveals that 341/378 (90.2%) high-confidence contaminated calibrators have DR4 RUWE <= 1.4 or NULL, and is validated on 43 calibrated VLTI/GRAVITY OIFITS2 exposures from JMMC OiDB."
claim_type: archival survey
status: candidate
kind: interferometric-calibrator-audit
uat:
  - "Long baseline interferometry"
  - "Binary stars"
  - "Space astrometry"
  - "Calibration"
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: findings/assets/vlti-gravity-gaia-dr4-calibrator-audit/hero_hd103125_gravity_oifits_obsidian.webp
  cutout_label: "HD 103125 (G = 6.20, 0.295\" Gaia DR4 pair, 232 SCI files) · DSS2 starfield & 43-file VLTI/GRAVITY OIFITS2 closure-phase vs. V^2 verification"
  scale_label: "368 unlisted binary/triple GRAVITY calibrators · 43-file OIFITS2 check"
  figure: findings/assets/vlti-gravity-gaia-dr4-calibrator-audit/gravity_calibrator_contamination_audit.webp
  figure_caption: "10-year ESO VLTI/GRAVITY x Gaia DR4 calibrator audit (368 unlisted binaries, 17/20 BadCal controls) and 43-file OIFITS2 check."
  crosshair: false
coords: null
identifiers:
  - "HD 103125"
  - "HD 114461"
  - "HD 101531"
  - "HD 31464"
  - "HD 140483"
  - "HD 141922"
summary_rows:
  - label: ESO GRAVITY census
    value: "1,905 unique calibrators"
    dim: "27,955 ObsCore files (5,679 STD + 22,276 SCI); 1,863 matched to Gaia DR4"
  - label: high-conf contaminated
    value: "378 stars (19.8%)"
    dim: "203 NSS orbits (10 DR4 triples) + 175 >=5-sigma accel / <2.5\" resolved"
  - label: unlisted in JMMC BadCal
    value: "368 calibrators (336 in JSDC)"
    dim: "3,909 linked SCI exposures total high-conf (3,733 from 368 unlisted)"
  - label: BadCal control recovery
    value: "17 / 20 DR4-matched (85.0%)"
    dim: "17 / 21 (81.0%) of all official JMMC BadCal controls in ESO GRAVITY"
  - label: DR4 RUWE blindspot
    value: "341 / 378 (90.2%) missed"
    dim: "288 have RUWE = NULL (NSS routing) + 53 have finite RUWE <= 1.4"
  - label: OIFITS2 verification
    value: "43 JMMC OiDB exposures"
    dim: "Clean singles |CP|_95 = 1.15-2.23 deg vs 4.5-108.9 deg on 2-54 mas binaries"
reproduce:
  command: "python3 findings/code/vlti-gravity-gaia-dr4-calibrator-audit/reproduce.py"
  files:
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/reproduce.py
      label: "Pure-stdlib verification of all counts, control recoveries, and optional --plots WebP generation"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/contaminated_calibrators_378.csv
      label: "Complete 378-star catalog of high-confidence binary/triple/accelerating/resolved GRAVITY calibrators with HD/HIP/JSDC IDs"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/gravity_calibrators_census_1905.csv
      label: "Compact full 1,905-calibrator ESO VLTI/GRAVITY x Gaia DR4 audit ledger"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/oifits_screening_43.csv
      label: "Direct OIFITS2 closure-phase and V^2 screening measurements across 43 calibrated JMMC OiDB GRAVITY files"
    - path: findings/code/vlti-gravity-gaia-dr4-calibrator-audit/summary.json
      label: "Structured summary counts, BadCal control matrix, RUWE blindspot stats, and archive provenance"
  repo: null
  data_inputs: "ESO Archive TAP ObsCore (archive.eso.org/tap_obs, instrument_name='GRAVITY', 27,955 public files spanning 2016-2026); ESA Gaia DR4 HEALPix Parquet archive (cdn.gea.esac.esa.int/Gaia/gdr4: GaiaSource, NssTwoBodyOrbit, NssAccelerationAstro, NssMultipleOrbits, GaiaSourceEnvironment); JMMC BadCal (173 official entries); VizieR JSDC v2 (II/346/jsdc_v2), HD-HIP Cross Index (IV/27A/catalog, I/239/hip_main), and WDS (B/wds/wds); 43 calibrated VLTI/GRAVITY OIFITS2 files from 6 JMMC OiDB collections (oidb.jmmc.fr)."
credit:
  observed_by: "ESO Very Large Telescope Interferometer (VLTI/GRAVITY public archive); ESA Gaia Mission (Data Release 4); JMMC OiDB contributors"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted archive querying, cross-matching, and OIFITS2 verification pipelines"
  found_by: "Brian Jordan (@bcjordan), with AI-assisted analysis"
data:
  survey: "ESO VLTI/GRAVITY ObsCore x ESA Gaia Data Release 4 x JMMC BadCal / OiDB"
  release: "ESO TAP ObsCore (2016-2026, queried 2026-12-22), Gaia DR4 (2026-12), JMMC BadCal & OiDB (2026-12-22)"
  usage_rules: "Public non-embargoed ESO ObsCore metadata, ESA Gaia DR4, JMMC BadCal/OiDB, and VizieR catalogs; derived tables and compressed WebP figure only."
known_check:
  date: "2026-12-22"
  sources:
    - "Official JMMC BadCal database (173 bad interferometric calibrators; 21 matched within 15\" in ESO GRAVITY)"
    - "VizieR JMMC Stellar Diameters Catalog v2 (II/346/jsdc_v2), HD-HIP Cross Index (IV/27A/catalog, I/239/hip_main), and Washington Double Star Catalog (B/wds/wds)"
    - "Local Skydex repository full-text and Gaia DR4 source_id dedup across all existing findings and PRs"
  result: "Zero prior Skydex findings audit ESO VLTI/GRAVITY interferometric calibrators or JMMC BadCal. Ten of the 378 high-confidence stars appear in JMMC BadCal (leaving 368 unlisted, of which 336 remain in JSDC v2) and 24 match WDS entries. Individual Gaia DR4 NSS binaries such as HD 114461 (Gaia DR4 5862235020263899008, listed in ouranos-gaia-dr4-dark-companions) and HD 100689 (Gaia DR4 5382005552774111872, listed in vultur-sb1-eclipsing-candidates) appear in general all-sky Gaia DR4 binary catalogs without VLTI/GRAVITY calibrator attribution."
reported_to: "not yet"
---

## Plain-language summary

Optical interferometers like ESO's VLTI/GRAVITY measure milliarcsecond-scale exoplanets, binary stars, and planet-forming disks by calibrating against nearby reference stars assumed to be featureless single points of light. Auditing all 1,905 calibrator stars from a decade of public VLTI/GRAVITY observations with ESA's new Gaia Data Release 4 uncovers 368 unlisted binary, triple, accelerating, and close-companion stars—linked to nearly 4,000 archival science exposures—whose hidden companions can corrupt interferometric phases and visibilities.

## Introduction

Accurate squared visibilities (`V^2`) and closure phases (`|psi_ijk|`) on VLTI/GRAVITY (`lambda/2B ~ 2 mas` across `2–60 mas` baselines) require point-like single-star calibrators; an unresolved companion introduces periodic visibility drops and non-zero closure phases that transfer directly onto paired science targets. Prior to Gaia DR4, interferometric screening relied primarily on JMMC BadCal (`173` entries), WDS, and Gaia DR3 `RUWE`, leaving sub-arcsecond orbits, multi-year accelerations, and close companions largely invisible.

## Methods

We queried the complete public ESO `VLTI/GRAVITY` ObsCore catalog (`archive.eso.org/tap_obs`, `27,955` files spanning `2016–2026`: `5,679` calibrator `STD` files—`5,037` `STD,SINGLE` and `642` `STD,DUAL` spanning MJD `58029.33–61374.99`—and `22,276` `SCI` files). Clustering `STD` pointings within `15"` yielded `1,905` unique calibrators, each linked to same-proposal science exposures observed within `+-0.5 d` (or within `+-0.08 d` for observatory-shared `60.*` calibrations) and cross-matched against five ESA Gaia DR4 tables (`GaiaSource`, `NssTwoBodyOrbit`, `NssAccelerationAstro`, `NssMultipleOrbits`, and `GaiaSourceEnvironment`, `1,863/1,905` matched within `15"`), official JMMC BadCal (`<15"`), VizieR WDS (`B/wds/wds`), and JSDC v2 (`II/346/jsdc_v2`). Because `dataportal.eso.org` timed out after TLS handshake on every payload request during the audit window, we validated our closure-phase (`|CP|_95`) and `V^2` binary-grid screening directly on `43` complete calibrated VLTI/GRAVITY OIFITS2 files streamed from six JMMC OiDB collections (`oidb.jmmc.fr`).

## Results

Across `1,905` ESO GRAVITY calibrators, **`378` (`19.8%`)** carry high-confidence Gaia DR4 multiplicity: **`203` (`10.7%`)** confirmed `NssTwoBodyOrbit` or `NssMultipleOrbits` solutions (including **`10` DR4 multiple-orbit triples**, `9` unlisted) and **`175` (`9.2%`)** high-confidence `>=5-sigma` astrometric accelerations (`129`) or `<2.5"` resolved companions (`50`). Exactly **`368` of the `378`** are unlisted in JMMC BadCal (**`336/368 = 91.3%`** remain in JSDC v2), linking to **`3,909`** same-night ESO science exposures across all `378` high-confidence stars (**`3,733`** from the `368` unlisted stars). On official JMMC BadCal positive controls present in ESO GRAVITY (`21` total, `20` Gaia DR4-matched), the pipeline blindly flags **`17/20` (`85.0%`; `17/21 = 81.0%` overall)**. Crucially, **`341/378` (`90.2%`)** of high-confidence contaminated calibrators have `RUWE <= 1.4` or `RUWE = NULL` (`288` with `RUWE = NULL` due to DR4 NSS routing, `53` with finite `RUWE <= 1.4`), demonstrating that `RUWE`-only screening misses nine out of ten binary calibrators.

|Contamination Tier|Calibrators|ESO `STD` Files|Linked `SCI` Files|In JMMC BadCal|Unlisted|
|---|---:|---:|---:|---:|---:|
|`CONFIRMED_NSS_ORBIT` (incl. 10 triples)|**203** (`10.7%`)|531|**1,938**|6|**197**|
|`HIGH_CONF_ACCEL_OR_RESOLVED`| **175** (`9.2%`)|542|**1,971**|4|**171**|
|**Subtotal: High-Confidence Contaminated**|**378 (`19.8%`)**|**1,073**|**3,909**|**10**|**368**|
|`CANDIDATE_RUWE_IPD` (`RUWE/IPD/RV`)|789 (`41.4%`)|2,148|8,925|7|782|
|`CLEAN` (single in DR4 + WDS)|696 (`36.5%`)|2,018|7,259|3|—|
|`NO_GAIA_MATCH` (bright `G < 3` / extrag.)|42 (`2.2%`)|440|5,338|1|—|
|**Total ESO GRAVITY Calibrators**|**1,905**|**5,679**|**22,276***|**21**|—|

*Same-night linked `SCI` counts sum per-calibrator pairings and can overlap when a science exposure uses multiple calibrators on the same night.*

Among the `25` astrometric orbits with measured photocenter semi-major axes, `7` already exceed GRAVITY's `a_0 >= 2 mas` direct-resolution threshold. Representative highest-impact unlisted calibrators include:

|Star (`HD` / `HIP`)|`G` (mag)|`STD`|Linked `SCI`|Gaia DR4 Multiplicity Evidence|Sample Linked ESO Science Targets|
|---|---:|---:|---:|---|---|
|**HD 103125** (`HIP 57885`)|6.20|13|**232**|Resolved `0.295"` comp (`ΔG=1.87`), `RUWE=1.01`|`AK Sco; AS 205A; AS 209; FK Ser A/B`|
|**HD 114461** (`HIP 64395`)|6.22|15|**192**|`AstroSpectroSB1` (`P=2,758.7 d`), `RUWE=NULL`|`MWC 297; GU CMa; G308.9176+00.1231A`|
|**HD 101531** (`HIP 56937`)|6.85|18|**172**|`NssAccelerationAstro` (`JerkColour`, `76.3σ`)|`DR Tau; LkHA 215; MWC 297; BD-10 4662`|
|**HD 99015** (`HIP 55497`)|6.42|2|**68**|`OrbitalAlternative` (`P=1.11 d`, `a_0=0.073 mas`)|`DI Cha; HD 87643; HD 144432; HD 259431`|
|**HD 61227** (`HIP 37089`)|6.21|3|**66**|`SB1ScanAngleK1` (`P=52.2 d`), `RUWE=0.98`|`AS 209; HD 37806; HD 139614; HP Cha`|
|**HD 31464** (`HIP 23027`)|8.46|6|**64**|`NssMultipleOrbits` triple (`P=4,990 d`, `RV_GOF=17.8`)|`DG Tau; DR Tau; HD 52721; HD 100546`|
|**HD 87436** (`HIP 49233`)|6.15|3|**60**|`Orbital` (`P=1,869.5 d`), `RUWE=NULL`|`MWC 297; GU CMa; HD 45677; HD 141569`|
|**HD 42049** (`HIP 29196`)|5.31|5|**53**|`SB1` (`P=435.9 d`), `RUWE=2.53`, `IPD_AMP=0.19`|`CE Tau; HD 53917`|
|**HD 141922**|9.75|4|**46**|`GaiaSourceEnvironment` `0.221"` + `0.916"` comp, `IPD_AMP=2.05`|`AS 209; HD 163296; HT Lup; IM Lup; S CrA B`|
|**HD 140483** (`HIP 77390`)|6.18|**77**|**45**|`Orbital` (`P=2,139.6 d`, `e=0.81`) + `1.74"` comp, `RUWE=13.12`|`Alpha Cen A`|

Direct OIFITS2 verification across `43` calibrated JMMC OiDB VLTI/GRAVITY files classifies `22` `BINARY_OR_ASYM_DETECTED`, `12` `MARGINAL_ASYM`, and `9` `POINT_SOURCE_CLEAN`: clean single-star controls `Gaia BH3 / LS II +14 13` (3/4 clean epochs: `|CP|_95 = 1.15°–1.41°`, `V^2 = 1.009–1.020`; 1 noisy epoch flagged cleanly) and `HIP 80975` (`2.00°–2.23°`, `V^2 = 0.992–1.005`) occupy `|CP|_95 < 3°`, `V^2 ~ 1.0`, whereas `2–54 mas` binaries (`HD 36665`, `HIP 47479`, `HD 698`, `HD 44637`, `HIP 87813`, `HR 6819`) span `|CP|_95 = 4.5°–108.9°`.

## Discussion

Three DR4-matched JMMC BadCal controls (`HD 56405`, `HD 112405`, `HD 78502`) appear astrometrically clean in Gaia DR4—consistent with very tight, faint-contrast, or circumstellar asymmetries outside Gaia's astrometric/IPD window—and `42` bright (`G < 3`) or extragalactic calibrators lack DR4 entries, so Gaia DR4 screening complements rather than replaces empirical OIFITS checks. Furthermore, actual transfer-function bias on any individual science exposure depends on companion K-band flux contrast (`ΔK`) and angular separation relative to the `~60–250 mas` GRAVITY single-mode fiber field of view (wider `>0.5"` pairs mainly perturb fringe-tracking/AO locking or inject incoherent flux rather than coherent fringes). The decisive next test—once `dataportal.eso.org` payload downloads recover—is running the exact `|CP|_95` and `V^2` OIFITS2 binary screen directly on the `1,058` archival ESO `STD` files of our `368` unlisted high-confidence calibrators (starting with `HD 103125`, `HD 114461`, `HD 101531`, `HD 31464`, and `HD 140483`) to publish a Gaia DR4 update to JMMC BadCal and SearchCal.
