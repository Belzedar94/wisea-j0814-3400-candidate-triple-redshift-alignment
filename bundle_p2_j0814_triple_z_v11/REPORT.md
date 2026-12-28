# WISEA J081452.91+340029.1 (DESI 39632960101548185): Candidate Triple-Redshift Galaxy Alignment

**Discovery Classification Scale v1.0 Verdict:** **`A · E2 · [OBJ]`** (`CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`, `7/7` gates; Lensing Confirmation: **`E1`**, Benchmark Beaten: `None`)

## 1. Executive Scientific Claim

WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) shows a passive foreground galaxy at z=0.64872 (independently confirmed by SDSS eBOSS) with two superposed background emission-line patterns consistent with z_A=0.76978 ([O III] 5007 S/N=8.13) and z_B=0.79608 ([O III] 5007 S/N=6.99, velocity separation 4423.2 km/s). Both principal [O III] 5007 lines recur across 5/5 DESI observing groups (14/14 individual exposures positive at z_B 5007), and independent SDSS eBOSS spectroscopy supports the z_B 5007 wavelength at S/N=3.95 (with an open 3.57x SDSS-vs-DESI flux tension) while exceeding all matched DESI and SDSS sky-fiber and comparison-galaxy controls. System B fails a conservative three-transition cut (RR/FS empirical-MAD plus FastSpecFit and direct-continuum Hbeta >= 3s), an exploratory single-window [O II] rival at 8995.2 A remains to be excluded by spatially resolved spectroscopy, gravitational lensing remains unproven (E1; unresolved predicted Einstein radii 0.25 and 0.29 arcsec; benchmark_beaten=null), and CDS SIMBAD/VizieR and authenticated NASA ADS novelty clearance remain open pending post-outage refresh.

## 2. Target Identification & Foreground Confirmation

| Property | Value | Source |
| --- | --- | --- |
| Target Name | `WISEA J081452.91+340029.1` | NED / AllWISE |
| DESI TARGETID | `39632960101548185` | DESI DR1 iron SV1 dark HPX 6412 |
| ICRS Coordinates | `RA = 123.72049673 deg`, `Dec = +34.00803513 deg` | DESI DR1 Fibermap |
| SDSS eBOSS Spectrum | `9358-57749-0405` (`v5_13_2`) | SDSS DR17 |
| Foreground Redshift (DESI / SDSS) | `0.648720 +/- 0.000067` / `0.649030 +/- 0.000271` | Redrock / spAll (`dz/(1+z) = 0.000188`) |
| Foreground Velocity Dispersion | `257.33 +/- 20.33 km/s` | DESI FastSpecFit v4.0 |
| Foreground Stellar Mass & SFR | `log10(M*/Msun) = 10.699`, `SFR = 0.491 Msun/yr` | DESI FastSpecFit v4.0 |
| Direct 4000 A Break & Absorption | `Dn4000 = 1.7496 +/- 0.0412` (`Ca II H: -8.24s`, `Ca II K: -4.79s`, `G-band: -5.65s`) | Direct DESI Coadd |
| DESI Exposure Coverage | `14 exposures` across `5 DESI observing groups` (`UTC 2021-02-09 to 2021-03-10`, `14,226.9 s`, Petal 1 Fiber `746`) | 28 Public cframe FITS |

## 3. Background Emission-Line Measurements (Table 1)

Background planes are tested at `z_A = 0.769777` (`sigma_v = 20 km/s`) and `z_B = 0.796082` (`sigma_v = 49 km/s`), separated by `dv = 4423.24 km/s`. Flux units are `10^-17 erg s^-1 cm^-2`. Summary tables, `outputs/line_measurements.csv`, and CLI stdout display 2-decimal rounded S/N values, whereas all Scale v1.0 gate thresholds are evaluated on full-precision raw measurements (with truth-preserving precision in near-threshold denial prose).

| System | Transition | Obs. A | DESI RR Flux +/- Err | DESI RR S/N | FastSpec S/N | Direct Cont. S/N | Emp. MAD S/N | SDSS eBOSS S/N |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| `A` | `[O II] doublet` | `6598.58` | `2.387 +/- 0.268` | `8.91` | `8.85` | `9.15` | `8.91` | `1.20` |
| `A` | `Hbeta` | `8605.86` | `0.527 +/- 0.126` | `4.17` | `4.28` | `5.04` | `2.84` | `0.79` |
| `A` | `[O III] 4959` | `8778.61` | `1.213 +/- 0.437` | `2.78` | `2.95` | `2.60` | `Excluded` | `Unusable` |
| `A` | `[O III] 5007` | `8863.47` | `1.201 +/- 0.148` | `8.13` | `8.18` | `8.08` | `8.13` | `1.27` |
| `B` | `[O II] doublet` | `6696.66` | `1.084 +/- 0.295` | `3.68` | `4.16` | `4.01` | `3.36` | `2.12` |
| `B` | `Hbeta` | `8733.78` | `0.528 +/- 0.159` | `3.31` | `2.85` | `2.28` | `2.75` | `0.69` |
| `B` | `[O III] 4959` | `8909.10` | `0.263 +/- 0.179` | `1.47` | `1.72` | `0.89` | `Excluded` | `1.64` |
| `B` | `[O III] 5007` | `8995.21` | `1.332 +/- 0.190` | `6.99` | `6.94` | `6.63` | `6.75` | `3.95` |

**Continuum, Matched-Method Empirical Calibration & Rival Caveat:** System B Hbeta shifts from `3.31` (Redrock-subtracted) to `2.85` (FastSpecFit-subtracted) and `2.28` (direct local continuum), and scales to `2.75` (`RR/FS`), `2.37` (`FS/FS`), and `1.67` (`Direct/Direct`) under 100-galaxy MAD scaling (`system_b_passes_3line_conservative_cut = False`). Under matched `Direct/Direct` scaling, `B [O II]` also weakens to `2.85` while both `[O III] 5007` lines remain at least `5s` across every method (`A 5007`: `8.13` / `8.18` / `8.08`; `B 5007`: `6.75` / `6.70` / `5.32`). System A `[O III] 4959` lies in a depressed inverse-variance sky-line trough (`core/ring ivar = 0.122 < 0.25`) next to bad Fiber 745 (`FIBERSTATUS = 512`) and is isolated from both positive confirmation and decisive G2 vetoing (`veto_applied = False`). Both `[O III] 5007/4959` doublet checks are consistent with atomic ratio `2.98` (`A: 1.84s`, `B: 0.97s`). On the `8995.21 A` window alone, nominal residual `chi2 = 87.27/57` (vs `A 5007` `59.05/57`): an exploratory `[O II]` doublet scan at `z = 1.411575` (`sigma_v = 60 km/s`, ratio `1.5`) yields `chi2 = 73.95` (uniform joint 2-component blue/red S/N `3.45` / `7.46` in coadd; same joint-model blue component `0.95s` in Feb vs `4.02s` in Mar), whereas an `Hbeta` rival at `z = 0.84985` yields `-2.40s` and `+1.61s` at predicted `[O II]`/`5007`. Spatially resolved red spectroscopy is required to settle this ambiguity cleanly.

## 4. Multi-Night DESI Persistence & Independent SDSS Confirmation (Table 2)

DESI `NIGHT` labels local Kitt Peak observing nights; exact MJD-derived UTC start dates fall on the following calendar day (`UTC 2021-02-09` through `2021-03-10`).

| DESI NIGHT | UTC Date | Exposures | Exptime (s) | A [O II] S/N | A [O III] 5007 S/N | B [O II] S/N | B [O III] 5007 S/N |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `20210208` | `2021-02-09` | `1` | `1178.5` | `4.00` | `3.19` | `1.19` | `2.83` |
| `20210212` | `2021-02-13` | `5` | `5047.9` | `4.87` | `4.64` | `3.45` | `3.99` |
| `20210305` | `2021-03-06` | `2` | `2215.3` | `2.38` | `3.45` | `0.64` | `2.61` |
| `20210306` | `2021-03-07` | `2` | `1791.5` | `4.62` | `3.11` | `1.32` | `3.42` |
| `20210309` | `2021-03-10` | `4` | `3993.7` | `3.56` | `4.27` | `1.06` | `2.90` |
| `Combined` | `5 groups` | `14` | `14226.9` | `8.91` | `8.13` | `3.68` | `6.99` |

- **Five-group & individual-exposure persistence:** `5/5` DESI observing groups show both `A [O III] 5007` and `B [O III] 5007` at `>= 2.0s`; `14/14` individual exposures return positive `B [O III] 5007` amplitude (`14/14` positive for `A [O III] 5007`).
- **February vs March independent splits:** `A [O III] 5007` gives `5.55s` (Feb, 6 exps) vs `5.97s` (Mar, 8 exps); `B [O III] 5007` gives `4.81s` vs `5.11s`. Leave-one-exposure-out minimum S/N (3-decimal display from raw fits) is `7.532s` (A) and `6.356s` (B); no single exposure drives either peak below 5.0s.
- **Independent SDSS eBOSS & flux discrepancy:** SDSS `9358-57749-0405` supports `B [O III] 5007` at `S/N = 3.95` (`4.751 +/- 1.204` vs DESI `1.332 +/- 0.190` in `10^-17 erg s^-1 cm^-2`, ratio `3.57x`, `2.81s` tension; sensitive to the high-weight `8994.98 A` pixel (dropping from `3.95s` to `2.68s` without it; `1/17` omissions below 3.0) with 3 masked blue-wing pixels (8988.8-8992.9 A)). Different fiber diameters (`2.0` vs `1.5 arcsec`), seeing, pointing offset, or sky residuals remain open explanations.

## 5. Forensic Controls & Adjacent-Fiber Audit

- **Matched DESI sky fibers (`N = 62`):** max `A [O III] 5007` S/N = `2.32`, max `B [O III] 5007` S/N = `2.81` (both below DESI target `8.13` and `6.99`).
- **Matched DESI local comparison galaxies (`N = 100`, FastSpecFit-continuum-subtracted):** max `A [O III] 5007` = `2.28`, max `B [O III] 5007` = `3.87`. Robust FS MAD factors are `0.969` (A 5007), `1.036` (B 5007), and `1.204` (B Hbeta).
- **Independent SDSS Plate 9358 controls (B 5007 only; SDSS A 5007 is `1.27s`):** `91` usable sky fibers have max `B [O III] 5007` S/N = `1.66`; `156` comparison galaxies have max `B [O III] 5007` S/N = `2.84` (both below SDSS target `3.95`).
- **Adjacent DESI fibers (`747` healthy sky vs `745` dead):** Healthy sky fiber `747` (`FIBERSTATUS = 0` on r/z) measures `A [O III] 5007` S/N = `0.66` and `B [O III] 5007` S/N = `0.37`, disfavoring bright spillover on that side. Dead fiber `745` (`FIBERSTATUS = 512` on r/z, `0` usable r/z `ivar` pixels) has unweighted core/MAD ratios `1.62` (A 5007) and `0.92` (B 5007), versus `4.39` near excluded `A 4959`; its unusable state limits quantitative crosstalk exclusion on the 745 side.
- **Common shifted-redshift null grid (`N = 212` valid shifts, `200` excl. cross-plane alias):** `0/212` reproduce both 3-line formal patterns (`max(min(A5007, B5007)) = 2.89s` vs target `6.99s`; fixed-position check only, not a survey-wide false-alarm calibration).

## 6. Imaging, Lensing Geometry & Benchmark Comparison

Legacy Survey DR10 (`g/r/z` convolved-galaxy FWHM `1.260`, `1.508`, `1.405 arcsec`) and SDSS `i` (`1.248 arcsec`) show a compact galaxy with no resolved arcs identified. For a flat-LCDM SIS (`H0 = 70`, `Om = 0.3`, `sigma_v = 257.33 km/s`), predicted Einstein radii are `theta_E,A = 0.2470 arcsec` and `theta_E,B = 0.2906 arcsec` (`dtheta = 0.0435 arcsec`, or `0.17` Legacy pixels; lensing efficiency ratio `beta = 1.176`). Both radii sit unresolved inside ground-based seeing and the `1.5 arcsec` DESI fiber, and no high-resolution space image is verified in this bundle. **Gravitational lensing remains unproven (`E1`) and no literature DSPL benchmark is beaten.**

| System | z_fg | Background Redshifts | Confirmed Lensed Planes | Efficiency Ratio |
| --- | ---: | --- | ---: | ---: |
| `Jackpot J0946+1006` (arXiv:2104.12790) | `0.222` | `0.609, 2.035, 5.975` | `3` | `1.388` |
| `Eye of Horus` (arXiv:1606.09363) | `0.795` | `1.302, 1.988` | `2` | `1.528` |
| `AGEL150745+052256` (arXiv:2504.00656) | `0.594` | `2.163, 2.591` | `2` | `1.060` |
| `AGEL035346-170639` (arXiv:2509.15012) | `0.617` | `1.460, 1.675` | `2` | `1.091` |
| `J0814+3400` (This Candidate) | `0.64872` | `0.76978, 0.79608` | `0` | `1.176` |

## 7. Scale v1.0 Gate Summary & Gate V0 Status

| Gate | Result |
| --- | --- |
| `G1_foreground_dual_instrument_confirmed` | `PASS` |
| `G2_dual_background_oiii5007_and_sep` | `PASS` |
| `G3_multi_night_and_loo_persistence` | `PASS` |
| `G4_independent_sdss_confirmation` | `PASS` |
| `G5_matched_sky_and_adjacent_fiber_clean` | `PASS` |
| `G6_empirical_galaxy_and_shifted_z_controls` | `PASS` |
| `G7_honest_lensing_and_caveats_disclosed` | `PASS` |

**Gate V0 Novelty Clearance Status:** `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS` (`total_prior_art_hits = 0`, `failed_or_incomplete = 0`; zero-hit verified counts: `4/4` official DESI/SDSS FITS VACs, `3/3` Zenodo archives, `9/9` full-text scanned arXiv papers; CDS SIMBAD/VizieR = `UNREACHABLE_AT_AUDIT_UTC`, NASA ADS = `UNAUTHENTICATED_HTTP_401`; see `GATE_V0_REPORT.md`).
