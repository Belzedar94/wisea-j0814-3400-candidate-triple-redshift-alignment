# WISEA J081452.91+340029.1 (DESI 39632960101548185): Candidate Triple-Redshift Galaxy Alignment (v1.0.0)

**Author:** David Jimenez Alba (`@noemascope`, ORCID: `0009-0007-2264-3540`)  
**Calibrated Classification (`DISCOVERY_CLASSIFICATION_SCALE.md` v1.0; independently audited across 11 rounds & certified by `GPT-6.3 Astra max` R11, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`):**
- **Certified Grade:** **`A · E2 · [OBJ]`** (`CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`, `7/7` gates)
- **Gravitational Lensing Grade:** **`E1` (UNPROVEN)** (`0` confirmed lensed planes, unresolved ground-based imaging, `benchmark_beaten = null`)

## Prior-Art Scope & Observational Provenance
- **Upstream Archives Reconciled (`39/39` unique receipts, `2.29 GB` upstream streams):** DESI DR1 iron SV1 dark (`HEALPIX 6412`, `TARGETID 39632960101548185`, `28` individual r/z `cframe` exposures across `14` exposures / `5` DESI observing groups `2021-02-09` to `2021-03-10`, FastSpecFit v4.0, SPARCL), SDSS DR17 eBOSS (`9358-57749-0405`, `v5_13_2`), Legacy Survey DR10 `grz` cutouts, and SDSS imaging.
- **Gate V0 Novelty Clearance (`UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`):** Zero prior-art hits across `4/4` official DESI/SDSS strong-lensing FITS VACs (`7,981` rows), `3/3` Zenodo archives, `9/9` full-text scanned arXiv papers, NED, and live SkyDex (`llms.txt` & open PRs rechecked `2026-12-28 14:58 UTC`). **Open Priority Caveat:** CDS SIMBAD/VizieR returned HTTP `404`/`503` (still unreachable at release UTC) and NASA ADS requires authentication (`HTTP 401`); both remain explicitly open pending post-outage refresh.
- **Confirmed DSPL Benchmarks Cited (None Beaten):** Jackpot `J0946+1006` (`arXiv:2104.12790`), Eye of Horus (`arXiv:1606.09363`), `AGEL150745+052256` (`arXiv:2504.00656`), and `AGEL035346-170639` (`arXiv:2509.15012`).

## Key Certified Results (100% Offline-Reproducible)
1. **Passive Foreground Galaxy Confirmed by Two Independent Instruments:**
   - ICRS `(123.72049673, +34.00803513)` deg; DESI `z = 0.648720 +/- 0.000067`, SDSS eBOSS `z = 0.649030 +/- 0.000271` (`dz/(1+z) = 0.000188`), `sigma_v = 257.33 +/- 20.33 km/s`, `log10(M*/Msun) = 10.699`, direct `Dn4000 = 1.7496 +/- 0.0412` (`Ca II H -8.24s`, `Ca II K -4.79s`, `G-band -5.65s`).
2. **Two Persistent Superposed Background Emission Patterns (`dv = 4,423.2 km/s`):**
   - **Plane A (`z_A = 0.769777`):** `[O II]` `6598.58 A` (`S/N = 8.91`), `Hbeta` `8605.86 A` (`4.17`), `[O III] 5007` `8863.47 A` (`8.13` RR / `8.18` FS / `8.08` Direct / `8.13` Emp. MAD). `[O III] 4959` lies in a depressed sky-line trough (`core/ring ivar = 0.122 < 0.25`) and is excluded from both positive confirmation and decisive vetoing.
   - **Plane B (`z_B = 0.796082`):** `[O II]` `6696.66 A` (`3.68`), `Hbeta` `8733.78 A` (`3.31` RR / `2.85` FS / `2.28` Direct / `2.75` Emp. MAD), `[O III] 5007` `8995.21 A` (`6.99` RR / `6.94` FS / `6.63` Direct / `6.75` Emp. MAD; `5.32` Direct/Direct MAD).
   - **Multi-Night Persistence & Independent SDSS eBOSS Support:** Both `5007` peaks appear at `>= 2.0s` in **`5/5` DESI observing groups** and positive in **`14/14` individual exposures**; Feb vs Mar independent splits give `5.55s / 5.97s` (`A`) and `4.81s / 5.11s` (`B`); leave-one-exposure-out minimum S/N is `7.532s` (`A`) and `6.356s` (`B`). Independent SDSS eBOSS `9358-57749-0405` supports the `8995.21 A` wavelength at `S/N = 3.95` (`4.751 +/- 1.204` vs DESI `1.332 +/- 0.190` in `10^-17 erg s^-1 cm^-2`).
3. **Forensic Controls & Adjacent-Fiber Audit:**
   - Target DESI `A/B 5007` (`8.13s / 6.99s`) beat all `62` matched DESI sky fibers (`max 2.32s / 2.81s`) and all `100` matched DESI comparison galaxies (`max 2.28s / 3.87s`).
   - SDSS `B 5007` (`3.95s`) beats all `91` usable Plate 9358 sky fibers (`max 1.66s`) and all `156` Plate 9358 comparison galaxies (`max 2.84s`).
   - Healthy adjacent DESI sky fiber `747` (`FIBERSTATUS = 0`) measures `0.66s` (`A`) and `0.37s` (`B`); dead fiber `745` (`FIBERSTATUS = 512`, `0` usable `ivar` pixels) limits quantitative crosstalk exclusion on the 745 side.
   - Common shifted-redshift null grid (`212` shifts, `200` excl. cross-plane alias): `0/212` reproduce both formal patterns (`max weaker 5007 = 2.89s`).
4. **Honest Physical Bounds & Open Rivals:**
   - **System B 3-Line Cut & Rival `[O II]` at `8995.2 A`:** System B fails a conservative three-transition cut (`B Hbeta` drops to `2.28s` direct / `1.67s` Direct/Direct MAD). On the `8995.21 A` window alone (`chi2 = 87.27/57`), an exploratory `[O II]` doublet at `z = 1.411575` (`8988.16 / 8994.87 A`) yields `chi2 = 73.95` (blue/red `3.45s / 7.46s`, concentrated in March) and remains a viable rival to `[O III] 5007`.
   - **Open `3.57x` SDSS-vs-DESI Flux Tension:** SDSS `8995 A` flux is `3.57x` DESI (`2.81s` tension) and drops from `3.95s` to `2.68s` if the single high-weight `8994.98 A` pixel is omitted (with 3 masked blue-wing pixels).
   - **Gravitational Lensing Strictly `E1`:** Ground-based Legacy DR10 (`FWHM 1.26-1.51"`) and SDSS (`1.25"`) leave predicted SIS Einstein radii (`0.247"` and `0.291"`) completely unresolved with no confirmed arcs or multiple images. Spatially resolved IFU spectroscopy + high-resolution space/AO imaging are required for `E3`.

**Complete Offline Archive (Zenodo Permanent DOI):** [10.5281/zenodo.25720709](https://doi.org/10.5281/zenodo.25720709)  
**Sealed `bundle_p2_j0814_triple_z_v11/SHA256SUMS.txt` SHA-256 (`23` payloads, `24` files, `8,818,130` bytes):** `760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435`

## Verbatim Referee Trail (`GPT-6.3 Astra max`, 11 Rounds)
- `ASTRA_AUDIT_R1.md` .. `ASTRA_AUDIT_R11.md`: Verified all `11/11` immutable release seals (`264/264` files), `15/15` R10->R11 byte parity, `2/2` drained suspended-start outer Win32 Job Object cold replays (`385.70 / 385.76 MiB <= 400.0 MiB`, `24/24` byte-identical, `0 B` stderr), `19/19` counterfactual suites (`T1-T19`), `81/81` CLI negative controls (`C1-C81`), `56/56` VOTable 1.3 effective-type controls, `532/532` 38-field MAD/std controls, `93/93` spectral flux/S/N checks (`<= 3.87e-13`), and `78/78` raw control values -> **`VERDICT: ASTRA_CERTIFIED_P2_EUREKA`**.

## Quick Offline Reproduction
```bash
cd bundle_p2_j0814_triple_z_v11
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin 760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435
```
