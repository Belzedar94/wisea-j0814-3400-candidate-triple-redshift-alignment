A . E2 . [OBJ]

# ASTRA_R10 independent P2 referee report for WISEA J081452.91+340029.1

2026-12-28 | Revision 10 | `schema_version = "1.0"` | DESI TARGETID `39632960101548185` | SDSS eBOSS `9358-57749-0405`

## 1. Decision

**I retain the scientific grade and withhold P2 certification.** The object remains a `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` at ICRS (123.72049673, +34.00803513) deg. The sealed data give **7/7**, lensing **E1**, `benchmark_beaten = null`, `published_or_pushed = false`. A foreground galaxy and two persistent emission peaks justify targeted follow-up. Neither a secure second background redshift nor multiple imaging has been demonstrated. I find no basis to kill the candidate.

The blocking result is reproducible with a one-attribute change to C76. Omit the second resource's type and both programs clear CDS even though VOTable 1.3 defaults its type to `results`. In a separate example the only status and only table are in different effective results. The regenerated decision still clears CDS. The supplied R10 pin rejects those changed bytes. The defect affects the interpretation of a future recovery. The genuine outage still leaves both CDS and ADS open.

| Requirement | Finding | Evidence |
|---|---|---|
| R9 section 7.3, evidence preservation | Pass for ten seals, prior 216 files, 14 required equal payloads, offline provenance and two drained outer jobs | Section 3 and closing inventory |
| Scientific classification | Retain A . E2 . [OBJ] for the candidate, E1 for lensing | Section 4 |
| R9 sections 4.3 and 7.1, named examples | Pass on each endpoint through regeneration, including C73-C78, with positive-hit protection | Sections 5.1-5.2 |
| R9 section 7.1, ambiguous result status | **Open** for a defaulted additional results resource | Sections 5.3-5.4 |
| R9 sections 6.4 and 7.2, median bounds and independent sign | Pass, including C79 and all 38 sign controls | Sections 6.1-6.2 |
| R10 zero-pair and document requests | **Partial**. 26/38 zero pairs accepted. One of three documents carries both statements. | Sections 6.2-6.3 |
| Other typed inputs, decisions, predicates and printing | Pass within the declared policy and finite tests | Section 7 |

## 2. Scope and evidence

I read the [R9 referee report](ASTRA_R9_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v10/README.md), [science report](bundle_p2_j0814_triple_z_v10/REPORT.md), [Gate V0](bundle_p2_j0814_triple_z_v10/GATE_V0_REPORT.md), [red-team audit](bundle_p2_j0814_triple_z_v10/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v10/VERDICT.json), [generator R](bundle_p2_j0814_triple_z_v10/reproduce_all.py) and [verifier V](bundle_p2_j0814_triple_z_v10/verify_offline.py). All R and V line numbers below refer to the pinned Revision 10. I used the [master metadata](bundle_p2_j0814_triple_z_v10/data/j0814_master_meta.json) and six NPZ archives for independent fits. The [saved metrics](bundle_p2_j0814_triple_z_v10/outputs/verified_metrics.json) were comparison data.

I applied [Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md) to the specific observable. The reproducible association of two persistent peaks with weaker lines in this aperture is a quantified individual configuration that changes the choice of target, wavelengths and tests for resolved follow-up. This meets A in the individual-object domain. Complementary epochs and instruments, adverse controls, a viable competing model and local reproduction support E2 for the **candidate pattern**. The transition identity at 8995 Angstrom remains provisional. E3 would require an independent analysis by another team or external validation of this same claim. Neither a second program nor the eBOSS spectrum analyzed here provides that validation.

I distinguished the two verification questions throughout.

* **Custody.** Does this exact release match the supplied external pin, including the bytes regenerated from its frozen data?
* **Policy.** With a changed receipt or measured statistic, do the programs make the right decision and describe it faithfully? I used disposable test inputs, with independently chosen expected outcomes. A new local manifest for a controlled experiment cannot replace the supplied release pin.

The [frozen receipts](bundle_p2_j0814_triple_z_v10/data/gate_v0_live_receipts.json) are dated `2026-12-27T16:42:24Z`. The sealed status is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`. Four official VACs report zero 15 arcsec matches among 2,176 + 4,110 + 1,551 + 144 = 7,981 rows before deduplication. DESI ID tests apply to the first two. Three Zenodo searches, nine paper scans, NED, bibliographic samples, the SkyDex index and 43,476 blob paths have different selection functions. A name search may miss an alias. Catalog rows, papers and paths cannot be summed as independent trials. Zero Euclid Q1 cone rows do not establish imaging coverage.

The frozen CDS outage and unauthenticated ADS 401 contribute no negative evidence. Zero failed checks under the documented outage exception is compatible with **both refresh flags true**. Priority remains open. I consulted public standards and comparison papers separately. I made no live target query, archive re-download, submission or push.

## 3. Level 1. Sealed bytes and execution

### 3.1 External pins and parity

I checked the lexical ancestors and walked all ten releases without following reparse points. I required the three literal ASCII directories `data`, `figures`, `outputs`, a fixed independent 23-name inventory, a root manifest, regular files with one link, and no other entries. I reconstructed each manifest in memory in sorted path order with lowercase SHA-256, two spaces and LF and compared both bytes and externally supplied digest.

| Revision | Files | Total bytes | Verified SHA-256 of SHA256SUMS.txt |
|---|---:|---:|---|
| 1 | 24 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 24 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 24 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 24 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |
| 5 | 24 | 8,680,512 | `e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc` |
| 6 | 24 | 8,714,010 | `af93faa8dd3b78360f6c5ff85c84929261484a11f0074fedc78bb2a117401344` |
| 7 | 24 | 8,734,980 | `a0522f4cf610e1e65ca9cb9300da905bca3c1f5d54f2f2de87b2e04f2d4584f3` |
| 8 | 24 | 8,760,374 | `ffae44a6e8c916331e0d0925fa56080a04d82f2420a399cf5822aa4d33b065f8` |
| 9 | 24 | 8,786,181 | `473cf5fd08ef11d3b804ef859687626507bd772082200b9d8695d835ccb62842` |
| 10 | 24 | 8,802,507 | `0c7f56c2ef2efc4642ae274bb90758b580939a4f567381512ca0d46097997fb5` |

The first nine releases account for **216/216** files. Revision 10 has **24/24**, below 40,000,000 B. All ten have zero caches and equal verdict twins. In R10 a duplicate-aware UTF-8 parse accepted **6/6 JSONs**, with finite floats and the project integer cap. Duplicate rejection and the integer bound are additional restrictions on [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-4). The raw UTF-8 byte sequences for U+2013 and U+2014 occur zero times in the 14 text files and four PNGs. Decoded text, JSON keys and strings, and PNG text metadata also contain zero. I checked PNG integrity and decoded all four rasters independently of V's text scan.

Direct byte comparison with R9 found **14/14 required equal** and one more equal file, `REPORT.md`. The nine `data/` files, [CSV](bundle_p2_j0814_triple_z_v10/outputs/line_measurements.csv) and figures 1 to 4 are unchanged. The CSV digest is `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`. In order, the PNGs measure 4050 x 2910, 3960 x 2460, 3960 x 2400 and 4140 x 2430 pixels at 299.9994 dpi.

I recomputed all eight sibling lengths and hashes in [acquisition provenance](bundle_p2_j0814_triple_z_v10/data/acquisition_provenance.json). I constructed the 39 expected filename to HTTPS URL associations independently from the exposure nights, eight-digit exposure IDs, r1/z1 cameras, survey, healpix 6412, plate, MJD, fiber, cutout positions, layers and query parameters. The records cover 28 cframes, coadd, Redrock, FastSpecFit, SPARCL, three SDSS products and four cutouts. **39/39** match exactly including query order, with distinct names, URLs and whole lowercase 64-hex digests. The upstream byte declarations sum to 2,291,133,405 B. V's offline check passed.

V rejected **251/251** targeted changes. I changed size and digest on each sibling, appended a URL character, added a digest newline, changed the filename, duplicated each identity field from another record on every upstream row, and interchanged two SDSS URLs. A fresh syntactically valid placeholder digest alone passed the receipt parser and failed the supplied manifest pin. The external pin authenticates the declarations. Remote file contents cannot be independently rehashed from this compact release.

### 3.2 Independent Win32 measurements

I used a 64-bit PowerShell and C# observer outside the measured jobs. For each fresh copy I created an unnamed job, started Python with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (`0x08000004`), assigned it to the job, verified exactly one active member and resumed its primary thread. I polled [basic accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) with 10 ms sleeps, waited for zero active processes, waited on the parent and checked zero again. I read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the 144-byte extended structure at offset 136. A harness check returned the requested exit 2 with 3 and 4 B on separate streams. I used the job peak, independent of polling frequency, for the 419,430,400 B limit.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin 0c7f56c2ef2efc4642ae274bb90758b580939a4f567381512ca0d46097997fb5
```

Each job used its own bundle, temporary directory and Matplotlib cache. I disabled user-site packages and bytecode generation, restricted OMP, MKL and NumExpr to one thread as well, and pointed proxies at loopback port 9. These precautions do not constitute OS network isolation. I ran one top-level Python task at a time. V itself starts and waits for its required descendants. The second job started after the first drained.

The host was Windows 10 build 19045, CPython 3.12.0 x64, NumPy 2.3.5, Matplotlib 3.10.8 and SciPy 1.18.0 for the independent work. Times are UTC on 2026-12-28.

| Outer job | PID | Start to final check | Seconds | Polls | Processes total / max sampled / final | Exit | stdout / stderr B |
|---|---:|---|---:|---:|---|---:|---|
| 1 | 33212 | 13:10:42.788 to 13:21:38.571 | 655.782 | 40,955 | 231 / 4 / 0 | 0 | 1,613 / 0 |
| 2 | 45096 | 13:21:38.681 to 13:31:06.568 | 567.883 | 34,531 | 231 / 4 / 0 | 0 | 1,613 / 0 |

| Job | PeakJobMemoryUsed B | MiB | Headroom B | V cold 1 and 2 peaks in MiB | File equality, cold 1 and 2 | T1-T19 | C1-C79 |
|---|---:|---:|---:|---|---|---|---|
| 1 | 402,571,264 | 383.921875 | 16,859,136 | 340.449 / 340.320 | 24/24 and 24/24 | 19/19 | 79/79 |
| 2 | 402,325,504 | 383.687500 | 17,104,896 | 340.082 / 340.148 | 24/24 and 24/24 | 19/19 | 79/79 |

All four inner builds also returned 0 with empty stderr. Both outer logs end in `ALL_CHECKS_PASSED`. The outer stdout streams include variable peak and elapsed measurements. Their SHA-256 values are `74664b5447d5fa696ec0c61dada6400b64766bd49ad7fdab7349d96105762f4b` and `84822f2e1eaf5cefbdb895e968d649868c01b14e74f63cb608efc19cf7f73afc`. The 400.0 MiB limit passes twice at the enclosing job level. These are measurements on this host.

V 3932-4008 isolates hygiene and document policy in short-lived children, removes nine generated products and checks the rebuilt tree before cleanup. V 5503-5536 runs this twice per invocation. My observer recorded each tree at 15 files and captured its 24 files after regeneration, without changing the verifier or entering its job. I compared the saved copies with the release independently. These four trees give direct byte evidence beyond the success strings in stdout.

On disposable copies I rejected 14 malformed pins including upper case, wrong lengths, an empty argument, fullwidth digits, and leading or trailing space, LF, tab or U+00A0. The expected format is exactly `\A[0-9a-f]{64}\Z` without trimming. A root junction and a parent junction both failed at the lexical check before resolution. For every file including the manifest I separately appended a byte, removed the file, and added a second hard link. I added three more directory challenges, an unexpected name, a cache and `output` followed by long s U+017F. All **75/75** failed both initial and post-replay checks. The restored tree passed. Literal directory names and cardinality matter even if a Unicode case fold gives an existing name.

I parsed and compiled both complete sources. The top-level function changes relative to R9 cover XML whitespace, literal INFO and text validation in both, R's main, V's metric policy, T tests, CLI suite and entry point. The receipt text parser and helpers, and the two strict pair formatters, have matching function syntax trees in R and V. Agreement is useful for consistency but shared mistakes can agree too.

### 3.3 Test attribution

V 4011-5163 runs 19 groups. T1-T4 test absent emission, one night, zero SDSS and a sky artifact. T5-T7 cover rollback, interrupted recovery and partial builds. T8-T10 cover lensing, types, clocks, CSV, NPZ and Markdown. T11-T15 change B companionship, Hbeta, A 4959, foreground quality and a VAC hit. T16 checks post-replay closure. T17 exercises joint decisions. T18 covers Gate V0. T19 challenges separation, method agreement, quality, near ties, controls and arrays.

V 5209-5224 and 5381-5468 require each real CLI negative to return 2 with empty stdout, `VERIFY_FAIL:` on stderr and its expected diagnostic substring. This is diagnostic attribution by substring. I counted 79 sequential case IDs and 54 different nonempty diagnostic strings in the syntax tree. V reports the aggregate after all pass. C1-C15 exercise arguments, pins and hygiene. C16-C30 cover policy, aliases, overflow and null rows. C31-C47 cover joins, provenance, source identity and rendered documents. C48-C59 cover IDs, WCS, Dn4000, jackknife, fibers, pin syntax and CDS status. C60-C72 cover XML, outage fields, bibliographic identities, duplicated statistics and SDSS MAD. Sections 5 and 6 below identify C73-C79.

## 4. Independent spectroscopy and lensing assessment

### 4.1 Foreground and fixed-template fits

I read the six archives with `allow_pickle=False` in a separate program importing neither R nor V. I used the stored redshifts and widths, fitted the pixels, and only then opened the saved metrics for comparison. Thus this checks the signal conditional on the selected object and templates. I have no independent discovery sample or survey-wide trials factor.

The foreground is convincing. DESI Redrock gives 0.64871987 and eBOSS gives 0.64902973, with normalized absolute difference 0.00018794. Both warnings and DESI coadd fiber status are zero. Redrock delta chi-square is 1607.05. Using inverse-variance weighted means in rest 4000-4100 over 3850-3950 Angstrom after converting to flux per frequency, I get Dn4000 of 1.74965 +/- 0.04121 and 1.94309 +/- 0.14470 respectively. The DESI direct continuum fits at Ca K, Ca H and G band give signed S/N -4.79, -8.24 and -5.65. This independently satisfies G1 and supports a passive foreground.

I fitted an integrated-flux Gaussian plus local line in each window of half-width 24 Angstrom, requiring at least nine good samples. I used the survey masks and finite positive inverse variance. I premultiplied the basis and data by square-root weight and used the SVD pseudoinverse. The norm of its flux row gives the flux error. Width is the quadrature sum of velocity and instrumental sigma, with velocity widths 20 and 49 km/s, instrumental width 1 Angstrom for DESI and local median pixel dispersion times wavelength step for eBOSS. For [O II] I split the flux equally between 3727.092 and 3729.875 Angstrom. The errors assume diagonal noise.

The trial redshifts are 0.7697766241 and 0.7960820680. Their logarithmic spacing `c ln[(1+z_B)/(1+z_A)]` is 4423.236 km/s. This expresses a wavelength separation in velocity units. It is not a measurement of a gravitationally bound pair's relative motion.

| Proposed line | Vacuum center, Angstrom | DESI RR flux +/- error | RR S/N | FastSpecFit S/N | Direct S/N | eBOSS S/N |
|---|---:|---|---:|---:|---:|---:|
| A [O II] | 6598.58 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.86 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.61 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unavailable |
| A [O III] 5007 | 8863.47 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.66 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.78 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.10 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.21 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

RR denotes subtraction of the stored Redrock model, FastSpecFit uses its alternative continuum, and direct uses the local line alone for the continuum. Fluxes are in units of 10^-17 erg s^-1 cm^-2. I matched **93/93** finite raw fluxes, errors and S/N to within `3.94e-13`, plus the three unavailable A 4959 eBOSS fields. The different reductions share DESI photons.

For the 2.98 ratio test, the signed 5007 minus 2.98 times 4959 residuals are -1.84 and +0.97 standard errors. At A 4959 the core to annulus inverse-variance ratio is only 0.12248, below 0.25, so the veto is skipped. At B it is 0.91992 and the veto passes. Neither weak member independently establishes the doublet. G2 passes its stated cuts on the two strong peaks, separation, the two A companions, at least one B companion, and applicable vetoes. Two simultaneous secure three-line identifications would be a stronger claim.

### 4.2 Recurrence and controls

The 14 exposure IDs on fiber 746 agree with the dates and metadata within 0.397 ms for the MJD conversion. Exposure times sum to 14,226.945 s versus 14,226.905 s in the coadd record. The difference is 0.040 s. I summed unmasked inverse weights per wavelength and subtracted the interpolated foreground model on the target stacks.

| DESI NIGHT | Exposures | A 5007 S/N | B 5007 S/N | A / B S/N omitting entire group |
|---|---:|---:|---:|---|
| 20210208 | 1 | 3.19 | 2.83 | 7.53 / 6.43 |
| 20210212 | 5 | 4.64 | 3.99 | 6.73 / 5.82 |
| 20210305 | 2 | 3.45 | 2.61 | 7.52 / 6.55 |
| 20210306 | 2 | 3.11 | 3.42 | 7.61 / 6.11 |
| 20210309 | 4 | 4.27 | 2.90 | 6.99 / 6.38 |

G3 passes. Each main peak has 14/14 positive amplitudes. Minimum leave-one-exposure-out S/N is 7.53237 for A and 6.35613 for B. February and March give 5.546 and 5.975 for A, 4.813 and 5.109 for B. B Hbeta weakens from 3.68 to 0.83, and B [O II] from 3.32 to 1.85. The coadd, epochs and omission tests are correlated.

G4 passes specifically for the B wavelength. The eBOSS flux is 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, a ratio of 3.566 and a 2.805 standard-error difference if random errors are independent. Of 17 eBOSS pixel omissions, dropping 8994.976 Angstrom alone takes S/N from 3.947 to 2.683. That pixel contributes 55.6% of the squared normalized estimator weights. The masked blue samples are 8988.766, 8990.834 and 8992.907 Angstrom. Aperture, centering, seeing, calibration and subtraction can affect this comparison. eBOSS contributes little evidence for A's emission or for the identity of B's blue wing.

I independently matched **74/74** raw control summaries within `3.84e-13`, including medians, extrema, MAD estimates and sample standard deviations. I used 1.4826 times median absolute deviation and clipped at 3.5 times the larger of that scale and 0.5. IDs were distinct within each sample, the target was absent, and the two plate control groups were disjoint.

| Peak | Target S/N | Sky maximum | Galaxy maximum | Usable sky / galaxies |
|---|---:|---:|---:|---|
| DESI A 5007 | 8.129 | 2.321 | 2.277 | 62 / 100 |
| DESI B 5007 | 6.995 | 2.809 | 3.870 | 62 / 100 |
| eBOSS B 5007 | 3.947 | 1.656 | 2.837 | 91 of 92 / 156 of 158 |

G5 passes. Sky fiber 747 has zero status throughout and S/N 0.656 and 0.368. It already belongs to the sky sample. Fiber 745 has status 512 in both arms and no positive weights among 7,000 r and 12,250 z pixels. Its unweighted core differences divided by background MAD are 1.62 and 0.92 at the peaks and 4.39 at the excluded A 4959 position. That side cannot quantitatively exclude crosstalk.

G6 passes. After dividing by the larger of one and the appropriate galaxy MAD scale, the RR, FastSpecFit and direct scores are 8.13, 8.18, 8.08 for A 5007 and 6.75, 6.70, 5.32 for B 5007. B Hbeta falls to 2.75, 2.37, 1.67 and B [O II] to 3.36, 3.80, 2.85. Even A Hbeta gives 2.84 under RR scaling. The strongest comparison galaxy at B Hbeta reaches 5.36. The strong-peak controls cannot be generalized to all companions.

I offset both redshifts together by integer thousandths from -110 to +110 excluding absolute offsets below 5. Of 212 usable shifts, zero passed both three-line tests, one passed B alone, and zero passed A plus the looser B rule. The largest weaker-peak S/N was 2.890, or 2.422 over 200 shifts kept at least 0.003 from the opposite redshift. This local control samples correlated positions after target selection. It supplies no survey false discovery rate.

### 4.3 How secure is the identification of the 8995 Angstrom feature?

**The peak is more secure than its identification.** Removing one pixel at a time leaves DESI RR minimum S/N 6.50 and 5.88 at A and B 5007, 3.00 (2.99970 before rounding) at B [O II], and 2.48 at B Hbeta. A sensitivity model with standardized-noise correlation `0.3^|i-j|` lowers the fixed-weight S/N of B 5007 to 5.30 and those of B [O II] and Hbeta to 2.78 and 2.51. This was an imposed covariance experiment. The covariance was not measured.

The frozen B fit has chi-square 87.27 for 57 degrees of freedom versus 59.05 for A. Varying the continuum and half-width gives the following B scores.

| Half-width, Angstrom | 14 | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear | 5.77 | 6.26 | 6.99 | 6.93 | 6.69 |
| Quadratic | 3.90 | 4.54 | 4.90 | 6.11 | 6.64 |

A quadratic over the 24 Angstrom half-window gives 81.20 for 56 degrees of freedom. This limits the scope of the five-sigma statement to the tested continuum prescriptions. A rival Hbeta at z = 0.84985 predicts [O II] and 5007 where S/N is -2.40 and 1.61, respectively.

For an independent shape test I kept the original 60 DESI pixels and projected out a linear continuum. I varied the center by +/-4 Angstrom in steps of 0.1, velocity sigma from 0 to 160 km/s in steps of 10, and red to blue [O II] flux ratio over 0.5, 1 and 1.5. The best single Gaussian gives chi-square 81.68 at 8992.61 Angstrom and 140 km/s. The best [O II] profile gives 73.95 at z = 1.411575, 60 km/s and ratio 1.5 at the grid boundary. Its components land at **8988.16 and 8994.87 Angstrom**. At that geometry fitting two amplitudes gives blue S/N 3.45 overall, 0.95 in February and 4.02 in March. In eBOSS the same blue amplitude gives 0.08. The frozen [O III] shape has eBOSS chi-square 7.75 versus 11.22 for the DESI-selected [O II] shape.

I also selected the shapes on one month and transferred them to the other, refitting only the amplitude and continuum on the second month. The initial candidate location still comes from the full coadd.

| Month used for selection | Month scored | Single chi-square | Doublet chi-square | Single minus doublet |
|---|---|---:|---:|---:|
| February | March | 77.21 | 67.80 | 9.41 |
| March | February | 65.27 | 65.10 | 0.17 |

The gain is concentrated in March. The grid search, unequal shape flexibility, sky structure and shared selection preclude interpreting these differences as calibrated odds. Neither a secure second 5007 identification nor a secure [O II] reclassification follows.

### 4.4 Lensing remains E1

The [DESI single-fiber technique](https://arxiv.org/abs/2512.04275) motivates spectroscopic follow-up. Redshift order alone gives no image multiplicity, source position, deflection or mass reconstruction. I integrated comoving distance by 64-point Gauss-Legendre quadrature in flat LCDM with matter fraction 0.3. For a single singular isothermal sphere I used `f_s = 1 - chi_l / chi_s` and `theta_E = 4 pi (sigma / c)^2 f_s` in radians. The distance ratio cancels H0. Substituting 257.33 +/- 20.33 km/s for the mass dispersion gives the following conditional predictions.

| Source hypothesis | Efficiency | Radius, arcsec | Error from dispersion alone, arcsec |
|---|---:|---:|---:|
| A | 0.129344 | 0.24701 | 0.03904 |
| B | 0.152143 | 0.29055 | 0.04592 |

The two errors share the dispersion. Stellar dispersion as a mass proxy, the isothermal model, external structure and possible deflection by A introduce additional uncertainties. The radius difference is 0.04354 arcsec or 0.166 pixel at 0.262 arcsec per pixel. The quoted ratio 1.17627 is far over near. It is the reciprocal of the near-over-far convention in [AGEL150745+052256, equation 7](https://arxiv.org/html/2504.00656v1).

I fitted elliptical Gaussian widths plus a constant in the central 20 x 20 pixels. Legacy g/r/z geometric-mean FWHM values are 1.260, 1.508 and 1.405 arcsec. The third stored SDSS plane gives 1.248 arcsec. The SDSS request specifies `griz` and the metadata label three planes `gri`. I cannot verify the band of the third plane from the original FITS header offline. The fit measures convolved galaxy widths. It supplies no independent PSF. In the Legacy residuals inside 1.5 arcsec, the highest pixels stand 2.42, 3.27 and 2.43 robust scales above the median in a 4 to 12 arcsec annulus. These pixel maxima include selection and subtraction effects. I see no secure resolved multiple images. Ground-based non-resolution also cannot exclude them.

At the frozen comparison redshifts I recover the same far-over-near ratios of 1.388 for [J0946+1006](https://arxiv.org/abs/2104.12790) using its first two sources, 1.528 for the [Eye of Horus](https://arxiv.org/abs/1606.09363), 1.060 for [AGEL150745+052256](https://arxiv.org/abs/2504.00656) and 1.091 for [AGEL035346-170639](https://arxiv.org/html/2509.15012v1). The comparison systems have spatial evidence unavailable for J0814. A smaller source redshift gap in an unresolved candidate cannot establish a record among confirmed lenses. I retain `benchmark_beaten = null`.

## 5. R9 sections 4.3 and 7.1. Interpreting a recovered CDS result

### 5.1 Structured status and positive counts

I compared the complete return objects from `evaluate_gate_v0_receipts` by sorted JSON serialization to keep false, zero and null distinct. Both match the frozen `gate_v0_summary`. G7 in R 2898-2905 requires the unresolved E1 geometry, no claimed benchmark or verified high-resolution image, valid receipts and zero hits. The frozen outage is an explicitly permitted pending state. A malformed claim of recovery has different consequences.

I crossed each service's actual outage label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with 200, 401, 503 and 404 and the four combinations of input refresh and negative-evidence booleans. In recovered CDS records both endpoints supplied HTTP 200, explicit null errors, native integer counts and literal OK.

| Status | CDS combinations accepted in this grid | ADS combinations accepted in this grid |
|---|---|---|
| Actual outage | 503 or 404, refresh true, negative false | 401, refresh true, negative false |
| Recovered zero | 200, refresh false, negative true | 200, refresh false, negative true |
| Prior-art hit | 200, refresh false, negative false | 200, refresh false, negative false |

**48/48 CDS and 48/48 ADS** matched the independent table in both programs, four and three valid combinations respectively. Review remains required for a valid hit. Simultaneous zero recovery gave `UNREPORTED_IN_ALL_CHECKED_SOURCES` on the synthetic inputs only.

| Further challenge | Result in R and V |
|---|---|
| Insert one of six structured fields on each endpoint into a legacy outage | 12/12 invalid, including the two with retained hits |
| Remove any nonempty subset of eight mandatory endpoint keys | 255/255 invalid |
| Wrong HTTP, error, count, status, complete or truncated value | 24/24 invalid |
| Plain HTTP, HTTP/1.1 and HTTP/2 with codes 100-599 on each endpoint | 3,000/3,000 expected. Only 200 cleared. All 200/200 codes 400-599 failed on each endpoint for each prefix. |
| One structured hit under a zero label, allowing either endpoint to hold the text and either to hold the hit | 368/368 retained one hit, rejected the zero and required review |
| Two valid hit records, two incomplete hit records and two outages with structured hits | 6/6 preserved the hit and required review |

A row count in the allowed plain summary describes the response. A target match is a separate structured field. I did not equate 400 rows to an HTTP failure or to 400 target matches.

### 5.2 Exact regressions through rebuilt decisions

I used R9's complete VOTable 1.3 example, the same table with one double field and empty TABLEDATA, and a benign HTTP 200 on the other endpoint. I changed one text at a time, swapping SIMBAD and VizieR in every row. The count is endpoint trials, each evaluated by **both** implementations and run through R to newly written products and through V in document mode.

| Zero-hit evidence substituted | Trials | Observed outcome |
|---|---:|---|
| C73 only metadata has OK, C74 OK only after the table, C75 INFO under FIELD, C76 two explicitly typed results with only one OK | 8 | All pending |
| Two primary tables, metadata alone, no INFO, sole untyped resource | 8 | All pending |
| C77 `QUERY_&#x17F;TATUS`, `query_status`, `ok`, `OK&#xA0;`, literal space after or before OK | 12 | All pending |
| U+00A0 between tags or a child element in the standalone INFO | 4 | All pending |
| C78 `HTTP 200 0 rows, 1 row`, repeated QUERY_STATUS or non-ASCII fullwidth digit | 6 | All pending |
| Trailing OVERFLOW, ERROR or encoded OVERFLOW, namespaced shadow attribute, foreign TABLE namespace, DATA under RESOURCE, explicit prior-art match | 14 | All pending |
| Canonical result, unqualified canonical form, trailing OK, metadata sibling, both trailing OK and metadata | 10 | All clear for CDS |
| `O&#75;`, `O&#x4b;`, standalone literal INFO, XML declaration | 8 | All clear for CDS |
| Plain no errors, HTTP/1.1 200 OK with 400 rows and benign clauses, spaced or compact OK assignment, no truncation or errors | 10 | All clear for CDS |

All **52/52** intended negative cases had identical R/V evaluations with `cds_status_or_structured_evidence_invalid`, `receipts_valid=false`, one failed check, zero hits, CDS unknown and refresh required. Each build lost only G7, giving **6/7**, `B . E1 . [OBJ]`, `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED`. All **28/28** positive controls cleared CDS only, with ADS still pending, **7/7**, `A . E2 . [OBJ]`. A regenerated, accurate downgrade correctly passes document policy. A stale record asserting the old decision must fail it.

[XML 1.0 attribute normalization](https://www.w3.org/TR/xml/#AVNormalize) accounts for the two encodings of K. R 395-417 and V 938-960 then compare literal decoded keys and values. The XML path does not case-convert or trim the status. The ASCII plain-text grammar has its own case policy.

I also evaluated 64 further negative and 32 further positive endpoint trials, including literal and encoded whitespace, standalone variants, markup fragments, unknown entities, declaration and namespace cases and the 65,536-character limit. All matched the stipulated grammar. Of 2,730 endpoint trials built from every length 0 through 5 sequence of OK, ERROR, OVERFLOW and TABLE inside one primary, exactly 30 passed, as predicted by an initial OK, no negative INFO and at most one table. All 84 forbidden parent-child trials and 42 mixed-namespace trials failed. A crossed set of six possible plain clauses with three separators gave 216/216 expected results. A row clause plus a status clause passed in either order. Two of either kind failed even if identical.

This is a restricted grammar for receipt summaries. For instance R and V admit a status-only primary, an unqualified example and a v1.1 namespace under this policy. DALI 1.1 specifies VOTable 1.2 or later for actual DAL results. These tests measure the supplied grammar. General DAL conformance would require further checks.

### 5.3 A remaining ambiguity under VOTable 1.3

**An omitted sibling type can restore the C76 ambiguity.** I tested a one-attribute change to C76. The following XML is the complete body of one synthetic endpoint. The only table in this particular version is in the second resource. It has no local status.

```xml
<VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">
  <RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE>
  <RESOURCE>
    <TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>
  </RESOURCE>
</VOTABLE>
```

There are two distinct tests here. For the one-attribute change to C76, also put the same table immediately after the first OK. For the single-table example shown, leave it out. In each case use `HTTP 200 ` before the XML and remove indentation and line breaks. Compare the output before and after restoring `type="results"` on the second resource. The other endpoint is `HTTP 200, no errors`. In a disposable copy import the generator as `R` and the verifier as `V`. Load the frozen Gate V0 JSON into `g` and assign the endpoint string described above to `text`.

```python
d = g["simbad_and_vizier_status"]
d.update(status="REACHABLE_ZERO_HITS", http_status=200,
         refresh_required=False, counted_as_negative_evidence=True,
         simbad_cds="HTTP 200, no errors", vizier_cds_and_mirrors=text,
         simbad_http_status=200, vizier_http_status=200,
         simbad_error=None, vizier_error=None, simbad_hits=0, vizier_hits=0,
         simbad_query_status="OK", vizier_query_status="OK")
for program in (R, V):
    a = program.evaluate_gate_v0_receipts(g)
    print(a["receipts_valid"], a["cds_refresh_required"], a["issues"])
```

I retained the frozen policy note and every other record. Exchanging the endpoint texts tests SIMBAD.

[IVOA DALI 1.1 section 4.4](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) assigns the initial status to the primary result and allows additional resources. The [VOTable 1.3 Recommendation, Resource schema declaration](https://www.ivoa.net/documents/VOTable/20130920/REC-VOTable-1.3-20130920.html) defines the default of `RESOURCE/@type` as `results`. A [schema processor supplies an absent defaulted attribute](https://www.w3.org/TR/xmlschema-0/#OccurrenceConstraints). Thus deleting the attribute does not turn a second result into metadata.

For an independent check I used the [VOTable 1.3 schema distributed by Astropy](https://raw.githubusercontent.com/astropy/astropy/main/astropy/io/votable/data/VOTable.v1.3.xsd) as data, outside both replays. I checked the declaration against the Recommendation and compiled the schema locally in .NET with DTD processing prohibited and external resolution off. The schema reader reported `results` twice. [IsDefault](https://learn.microsoft.com/en-us/dotnet/api/system.xml.xmlreader.isdefault) was false for the first and true for the second in the example. Both the explicit and omitted forms validate as VOTable. DALI primary uniqueness is an additional application rule. Schema validity alone does not determine it.

I crossed four sibling contents (empty, OK, table, OK plus table) with both orders and explicit or omitted result type. I added explicit metadata controls with empty content or OK in both orders. All 20 XML documents validated against the independent schema. The primary in this grid always had OK plus table.

| Sibling | XML documents | Effective results per document | Both evaluators, two endpoints per document |
|---|---:|---:|---|
| Explicit `type="results"` | 8 | 2 | 16/16 rejected |
| Omitted type | 8 | 2 | **16/16 accepted** |
| Explicit `type="meta"` | 4 | 1 | 8/8 accepted |

A separate malformed sibling `type="Results"` is outside the schema enumeration. It passed R and V beside an explicit primary. The valid omitted-type examples alone establish the ambiguity.

R 517-544 and V 1060-1087 count only direct children whose explicit `attrib.get("type")` is exactly `"results"`. They check table placement only inside that selected resource. An absent attribute produces `None`. The first resource can then supply the sole OK, even when the only table occurs elsewhere. The literal explicit-attribute regression passes. The broader R9 section 7.1 instruction to send ambiguous evidence to review remains open. This narrow issue needs neither general schema support nor a ban on legitimate metadata. I do not make a table mandatory for a status-only primary under the stipulated at-most-one rule.

**Propagation into the verdict.** I regenerated both endpoint placements of the omitted-type pair, its reversed order, the single-table split and the invalid mixed-case sibling. All **8/8** cleared CDS with `receipts_valid=true`, no issues, zero failures, zero hits, `cds_refresh_required=false`, G7 true, 7/7 and `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH`. The upgrade instruction asks only for an authenticated ADS refresh on priority. With the second type restored to literal results, C76 correctly requires review. This difference is material to the claimed negative search. The actual sealed receipt records an outage and remains pending.

### 5.4 Evidence from the mutation runs

For each altered case I used a scratch copy, serialized the changed receipt and updated sibling lengths and hashes in the acquisition index with Python `json.dumps(obj, indent=2)` plus LF. I checked acquisition and rejection by the original pin. I removed the nine generated products and any prior partial marker, checked the 15 retained files and ran `R.main()` with fresh arguments. I checked captured stderr, product counts, twin verdict bytes, metrics, the complete report against both builders, and V with real CSV and report paths. Full builds also passed V's manifest check against a newly computed local test digest, AST and hygiene. The real release pin refused each such alteration.

The first 92 receipt regenerations covered the 52 negative and 28 positive endpoint trials, eight additional sibling trials and four structured-hit trials. **88** used `--no-plots`, producing five documents plus the partial marker and zero PNGs. **Four** rebuilt the complete tree including figures. Every test gave the same R and V summary and passed document policy for the decision actually produced. The two mixed-hit cases and an outage with a hit gave six gates, one failed check and one hit. A consistent positive receipt gave six gates, no failed checks and one hit. None cleared priority. For a separate stale-products check I changed the receipt and sibling index alone on the original documents in each of the 88 zero-hit trials. V refused **88/88** stale decisions.

I then ran six further full builds starting each from a restored copy. C73 and C77 on each endpoint gave 6/7, `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` and the same downgraded documents as in the partial runs. Both omitted-type VizieR witnesses reproduced their respective complete 24-file manifests exactly. This gives ten full builds on altered receipts in total, separately from the four sealed cold builds.

| Full experiment (VizieR unless indicated) | G7 | SHA-256 of local test manifest |
|---|---|---|
| Canonical OK and table | true | `b557d5c6968bdd1406d897f5f05565e088e196229858d1d8f51a128cb75dbafe` |
| C76, two explicit results | false | `a9a008f27e194dfd3ae7ca3e06a6fdae4370e219eacb19f4d5187062b8ff40be` |
| Remove only the second type in C76 | true | `bed9e9eaae0051dfc1efb7eb2eee3ff7c010cf257e63aa796184e35652c74b48` |
| Initial OK and only table in different resources | true | `b9b7464d34d479face140ed879d61a61d71a11b6cdc84416eb0927a29d87efa8` |
| C73 on VizieR | false | `dfcaf510ab1a281bdaeb10acacddb8ad16becbfe963804b56d87ca5955821f39` |
| C73 on SIMBAD | false | `a18bc95892df9877aaffa4226d5d2033dbbb1451581bf95ff8cf6ed6c291fe42` |
| C77 on VizieR | false | `06a7bf74c47d638d954c8bd7569d5024184d4eee4efb4ee38d03be9d1eecad55` |
| C77 on SIMBAD | false | `65ae8d2f6e9efb005495ed0e73f4a01c634bdeb69493bd10e715ec7728568fd5` |

The two omitted-type full experiments and the canonical control have identical regenerated verdict SHA-256 `fe61ba0a4802b451271f14068597bdd82339ac14f1c17e334da57e10954f0f97` and report SHA-256 `998246e431f29d638c31b274ca9b88c6aa0cf40d06cbf248837eb4bb2a3eed63`. The intended invalid zero cases share verdict `4ff3d2d2e49309edbf6dacdfa780a5924e25937ade703c2da6811fb9c5c3ee03` and report `1e924cebd3dccdcdaefb13e61281e080d8fb55b538cdb6374bbd15c4b5876504`. These digests identify experiments only. None is a replacement release.

## 6. R9 sections 6.4 and 7.2. Control statistics and documentation

### 6.1 Raw median and its displayed value

**Pass.** On each of six DESI sky and six galaxy rows V 3163-3183 requires `min_snr_raw <= median_snr_raw <= max_snr_raw`. The separate display check is `abs(median_snr - round(median_snr_raw, 3)) <= 1e-12`. It applies to the actual numeric values, with no relative tolerance. All 12 frozen pairs matched. Each field separately rejected deletion, -123, false, a number as a string and a unit increment, 120/120 rejections. Adding or subtracting `5e-13` passed and `1.05e-12` failed, 48/48 expected.

All 24 exact raw endpoints passed with their recomputed displays. All 24 next representable values outward failed. On 13 of the 24 valid endpoints the display fell outside the unrounded interval. For example, the A 5007 sky maximum 2.320938867273128 rounds to 2.321. I repeated R9's Gaussian control in all 62 sky z spectra within 24 Angstrom of B 5007, retaining native storage and weights. At peak `1e-5` and width `hypot(1, lambda_B * 49 / 299792.458)`, R returned raw minimum, median and maximum 0.000233350073, 0.000264151024 and 0.000281560888. The displayed median 0.000 passed V even though it is below the raw minimum. This is correct for the clarified contract.

### 6.2 Absolute tolerance, sign and zero

**The R9 negative-display defect is closed across all 38 fields. The requested all-zero positive control has 12 exceptions.** V 479-487 checks the lower bound on the display before the tolerance test. V 3163-3194, 3224-3228 and 3280-3297 apply the bounds. All 38 frozen raw and displayed statistics are positive and agree exactly at three decimals. In isolation, five adverse display variations and four raw variations per field failed, **342/342**.

I needed to distinguish a display sign failure from a different failure caused by the raw value. In a copy I multiplied the r and z sky flux, local galaxy flux and FastSpecFit continua, plate sky and galaxy flux and galaxy model, and fiber 745 flux by `1e-5`. I refreshed sibling hashes and generated new documents. All 38 raw values lay strictly between 0 and 0.0005, all displayed as zero and the baseline passed. For each field I then varied the pair, kept the empirical divisor at its floor of one, recomputed the fiber ratios where applicable and regenerated the CSV and both document templates. I tested V with the written records. This isolates Level 2.

| Display field | Rows | Frozen pass | Zero raw, -5e-13 rejected | Small positive raw, -5e-13 rejected | Zero raw, 0.0 accepted |
|---|---:|---:|---:|---:|---:|
| `desi_sky_fibers.mad_sigma` | 6 | 6 | 6 | 6 | 6 |
| `desi_local_galaxies.mad_sigma` | 6 | 6 | 6 | 6 | **0** |
| `desi_local_galaxies.direct_mad_sigma` | 6 | 6 | 6 | 6 | **0** |
| `desi_local_galaxies.clipped_std` | 6 | 6 | 6 | 6 | 6 |
| `desi_local_galaxies.unclipped_std` | 6 | 6 | 6 | 6 | 6 |
| `sdss_plate_9358.sky_mad_sigma` | 2 | 2 | 2 | 2 | 2 |
| `sdss_plate_9358.gal_mad_sigma` | 2 | 2 | 2 | 2 | 2 |
| `fiber_745_unweighted_core_diagnostic.bg_mad` | 4 | 4 | 4 | 4 | 4 |
| Total | 38 | 38 | 38 | 38 | **26** |

The full grid comprised 38 fields x 2 raw values x 7 displays = **532** document evaluations. At either raw value all 38 rejected each of `-5e-13`, `-1e-12`, the negative subnormal immediately below zero, and the next float above `+1e-12`. For the small strictly positive raw input all 38 accepted each of 0, `+5e-13` and `+1e-12`. With raw zero each of those three displays passed 26 times. C79 sets the plate B 5007 sky raw MAD to zero and the display to -5e-13. V requires the diagnostic to identify that specific statistic.

**Why 26/38.** On V 3186 and 3188, `mad_sigma_raw` and `direct_mad_sigma_raw` for DESI galaxies must be strictly positive. Short circuiting rejects a zero pair before reaching the display check. This stricter predicate predates R10. A small positive raw control was essential to test the sign rule for those rows. This finding concerns the valid domain of the raw input. I found no residual negative-display acceptance.

I also tested whether zero values can be generated without editing a statistic. With sky, plate and fiber 745 arrays zeroed as above, all 14 corresponding zero pairs passed together, including all four SDSS cases from R9. Fiber 745's four undefined ratios were null, and replacing each ratio pair with numeric zero failed. I also repeated the R9 plate-only experiment with just `sky_z_flux` zeroed. For B 5007, 0 and `+1e-12` passed. The values `-5e-13`, `-1e-12`, `-1.01e-12` and `+1.01e-12` all failed. For the following separate experiments I restored the original data first, then changed only `desi_local_galaxy_controls.npz` for both arms. Weights and masks stayed fixed. I regenerated documents from the arrays.

| Mutation on r and z | Exact zero raw and display pairs | R | V first refusal |
|---|---|---|---|
| Set `flux[:] = fscont` | 6 subtracted MADs and 12 standard deviations | 7/7 | `invalid DESI galaxy mad_sigma on A_OII` |
| Set `flux[:] = 0` | 6 direct MADs | 7/7 | `invalid DESI galaxy direct_mad_sigma on A_OII` |
| Set both arrays to zero | All 24 galaxy pairs | 7/7 | `invalid DESI galaxy mad_sigma on A_OII` |

R 2566-2590 can compute these statistics and floors the empirical divisors at one. Thus division by zero does not explain the difference. Collapsed comparison samples are deliberately artificial and provide little scientific control. If they are to be disallowed, apply that decision explicitly in both programs and specify the exception to the zero test. A degenerate control set should never earn extra scientific credit. The frozen sample has no such degeneracy.

### 6.3 Documentation check

I checked each named file for both statements. Only the red-team audit contains both.

| Document | Raw bounds, three decimals and absolute `1e-12` tolerance | Explicit T18 partial versus full cold distinction |
|---|---|---|
| [README](bundle_p2_j0814_triple_z_v10/README.md) | Yes, line 41 includes the median endpoint qualification and separate display floor | **Absent**. Lines 31, 41-42 and 47 describe verification, full builds and T1-T19. Neither `T18` nor `--no-plots` occurs. |
| [RED_TEAM_AUDIT](bundle_p2_j0814_triple_z_v10/RED_TEAM_AUDIT.md) | Yes, line 37 | Yes, line 38 names four document runs and distinguishes the two full builds per verification |
| [GATE_V0_REPORT](bundle_p2_j0814_triple_z_v10/GATE_V0_REPORT.md) | **Absent** | **Absent**. The report covers the frozen searches and outages. Its only changes from R9 are the revision label and receipt history on lines 1 and 5. |

V 4641-4658 checks eight R9 examples on both fields. V 4665-4694 writes four changed VizieR records, invokes R with `--no-plots` and checks documents and decision state. They cover a namespace conflict, a singular prior-art match, C73 and C77. R 4205-4227 writes five products and a partial marker on that path. T18 never rebuilds the four PNGs there. The separate full cold builds regenerate nine products. I give direct evidence for both paths above.

`GATE_V0_REPORT.md` accurately reports the frozen outages. The missing software statements are a documentation gap under the explicit R10 remit. They do not change a measured flux or erase the tests in V.

## 7. Other Level 2 checks

### 7.1 Strict inputs and scope of validation

R 330 and V 424 implement the strict JSON loaders. On each of the three required frozen JSON objects I inserted each of 16 defects while retaining the other fields. These included NaN, both infinities, conversion overflow, integers beyond both limits, leading zero, surplus comma, unquoted key, duplicate after decoding, and the two forbidden dashes as raw text or escapes in strings and as escaped keys. Both loaders, R's frozen-input path and V's hygiene check rejected **48/48**. The project limit is `abs(integer) <= 10^12`. Large TARGETID values are represented as strings.

I challenged R 1602 and V 715 by replacing all 213 numeric leaves in the master individually with false and with their textual value. Both agreed on **426/426**, rejecting 352. The 74 allowed changes were 38 under `objid`, 10 under `cmodelmag_ugriz`, two under `sn_median_all` and 24 at image shape coordinates. These are the declared custody-only fields. They remain protected by the external pin. Quality, exposure and WCS numeric types were checked before coercion. Each of three integer status or warning fields rejected false, a string, float zero, NumPy time delta, date and scalar array. The FastSpecFit catalog Dn4000 accepted 0.5 and 5, rejected the neighboring exterior values and 30. The direct pixel break determines G1.

I enumerated every native integer array in the six archives and changed one member per trial. R 1712 checks the native representation before conversion. V runs this path during both replays. Counts are by member, including mask and ID fields.

| NPZ archive | Integer members | Rejected substitutions |
|---|---:|---:|
| `desi_14exp_cframes` | 12 | 36 |
| `desi_target_coadd` | 4 | 12 |
| `desi_local_galaxy_controls` | 3 | 9 |
| `desi_sky_fiber_controls` | 1 | 3 |
| `sdss_target_and_controls` | 7 | 21 |
| `imaging_cutouts` | 0 | 0 |
| Total | **27** | **81** |

Each rejected float64 filled with 512.75, Boolean false and NumPy time deltas at the dtype check. All four 745/747 arm status vectors have exact shape `(14,)`. Replacing it by `(1,)`, `(13,)`, `(15,)`, `(14,1)` and `(1,14)` failed 20/20 times. Changing a last status entry to one and injecting a positive weight, infinity or NaN in the two 745 weight arrays failed all ten hardware checks.

V 2696 with `root_dir` binds the serialized metrics and verdict to the master, Gate V0, CSV and report. V 826 separately checks acquisition. An isolated document check does not refit the spectra. The data pin and cold rebuilds supply that assurance for the release.

### 7.2 Work identities and syntax

I exercised both arXiv regexes over all 10,000 YYMM strings in each of the three identifier shapes, with positive sequence one. The independent calendar oracle and both programs agreed on all 30,000 cases. The legacy archive form accepted 189 months from 9107 through 0703 across the century boundary, the four-digit form 93 months from 0704 through 1412 and the five-digit form 1,020 months from 1501 through 9912. Seven allowed IDs and 12 invalid ones also went through both full receipt evaluators. The latter included bad months, zero sequence, zero version, wrong width, Unicode digits and a trailing LF. This tests the chosen [arXiv identifier conventions](https://info.arxiv.org/help/arxiv_identifier.html) syntactically. Neither archive assignment nor publication of a particular ID follows from a regex match.

I removed, appended or substituted one same-group record at a time across the four VAC roles, three Zenodo archives, nine paper scans and five query families. All 102 changes prevented a clean zero. The same held for four missing or empty OpenAlex topic samples and a duplicate arXiv work with a changed scheme or version.

### 7.3 Decision order, report and thresholds

I wrote an independent priority rule for the 13 Boolean arguments and exhausted **8,192** tuples against R 1804 and V 1937, comparing the class, evidence, domain and verdict code together. I also selected the 3,072 tuples satisfying two logical constraints. Method agreement implies the two peaks, and identification equals the conjunction of method agreement, separation, A companions, a B companion and the doublet veto. This subset imposes those identities only. It is not a population model.

| Verdict code | Grade | All tuples | Constrained |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4,096 | 1,024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2,048 | 1,024 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1,016 | 984 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 | 30 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 | 1 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 | 1 |

A repeated unidentified feature requires the specific isolated B-companion failure with method, separation, A, veto, recurrence and SDSS support. The remaining failed identification cases take the ambiguous branch. With identification intact, failed recurrence, SDSS or controls take precedence over G7. This is a complete truth table for the Boolean function. Its upstream predicates still need independent validation, as section 5 demonstrates.

* I rejected 136 changes to the exact 45-key summary, 18 single verdict-key deletions and 21 gate alterations across the verdict, metrics and both together, including adjusted counts.
* V rejected a missing CSV and each of 117 individual cell edits. It rejected 74 report changes including line removals, appended content, markup, a bidirectional override and missing final newline. The rendering check at V 2044-2065 used Python-Markdown on this host. The optional cmarkgfm renderer was unavailable.
* For 15 upper values and 1,000 successive lower float neighbors each I checked a pair and both orders of two controls below one target. On all **45,000** calls R and V printed the same values. Parsing as decimals and binary floats preserved the claimed strict inequalities. One document retained 6.994955867657043 below 6.994955867657044 and both 3.946940305378817 controls below 3.946940305378818.
* I checked **160,000** threshold formatting results near 0.25, 2.5, 3, 5 and 3000, including both signs around the absolute 2.5 limit and two precisions at 5. All preserved the tested sides. Twelve rerendered 747 cases over both lines and signs switched G5 and its prose at absolute value 2.5, with equality failing. Three B direct/MAD cases switched the at-least-five claim precisely at 5, with equality passing. The helper tests and document checks are finite floating-point tests.

## 8. Required corrections and closing control

### 8.1 Conditions for reconsideration

1. **Make result selection unambiguous in both implementations.** Keep exactly one explicitly typed direct results resource with its own initial literal OK. Within this deliberately small grammar require each additional resource to declare `type="meta"` explicitly. Treat missing or unknown sibling types as incomplete. This keeps both metadata orders, a valid trailing OK and the separate shorthand. Do not have a general XML normalizer promote a malformed status token. Preserve review of every later ERROR or OVERFLOW and every structured hit.
2. **Add effective-type controls.** Run the 20-document grid above on both fields. Add the one-attribute and single-table examples to CLI and actual regenerated decisions. For an ambiguous zero require one failed check, no invented hit, CDS pending, G7 false, 6/7 and the disclosure review code. With a positive count require prior-art review. With explicit metadata and an unambiguous primary require a successful CDS control.
3. **Agree on the zero domain.** To meet the requested all-field zero-pair criterion, allow a finite zero in the two raw galaxy MAD comparisons while retaining the strictly independent display floor, rounding tolerance, empirical scale floor and derived-field consistency. If degenerate samples must disqualify the controls, make that a separate, explicit quality decision in both programs. Test zero, the smallest representable negative display, a small positive raw statistic rounding to zero, and both tolerance boundaries for each field.
4. **Align all three documents.** State that the median interval is raw, the display is rounded to three decimals with absolute tolerance `1e-12`, and every displayed MAD or standard deviation must independently be nonnegative. Spell out the raw galaxy MAD policy. State that T18 performs four `--no-plots` document regenerations in R10, separate from the two cold builds with figures per `--all`. Adjust the counts to the next release where needed.
5. **Leave R1-R10 sealed.** Place any changes in a new revision with an external pin. Repeat the inventories, both drained outer jobs, resource and numerical controls and scientific comparison. The memory figures and file equality here attach to this release and host.

### 8.2 Most discriminating follow-up

Obtain independent spatially resolved spectra with sky controls and common apertures at 6596-6602, 6694-6700, 8606, 8734, 8779, 8863, 8909 and 8988-8998 Angstrom. Resolve the 8988.16 and 8994.87 Angstrom possibility. Compare the spatial and velocity centroids of the proposed B companions with 8995 and test the aperture dependence of the 3.57 eBOSS to DESI flux ratio. Seek corresponding multiple images with high-resolution imaging, a measured PSF and deflector subtraction. Compare a common lens model including a possible second deflector against an unlensed superposition. Refresh CDS and authenticated ADS before any priority claim. External recovery of the specific result would be needed for E3.

### 8.3 Closing control

I compared the final inventory to the opening snapshot. **240/240** original files retained their paths, file identities, modification times at nanosecond representation, sizes and SHA-256 values. All ten pinned canonical manifests passed again. No caches, unexpected entries, additional links or reparses were present. Required parity remained 14/14. My first post-job copy selector also matched the empty process-harness directory and stopped on its missing inventory. I narrowed the selector to the two actual jobs and the four saved trees without altering any evidence, then repeated the entire inventory. For each of the two outer working copies and each of the four observed cold trees, direct byte comparison against the sealed release gave **24/24**.

All scratch work was confined to `D:/tmp_astra_j0814_r10/`. The largest sampled scratch inventory was 79,379,135 B including temporary junction views, under 100,000,000 B. The two job observers sampled 41,192,787 and 67,647,446 B respectively. Disk values are sampled file lengths. The memory limits in section 3 use Windows job accounting. The only durable output from this review is this report.

VERDICT: ASTRA_NEEDS_FIX
