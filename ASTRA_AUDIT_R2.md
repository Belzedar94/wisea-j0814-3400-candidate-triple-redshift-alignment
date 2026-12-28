A . E2 . [OBJ]

# ASTRA_R2 independent P2 referee report for J0814+3400

**Return Revision 2 for correction. Retain the candidate for targeted follow-up.** Both external seals are intact. Both complete cold audits passed, including the memory limit. I independently recovered the two persistent features. I cannot certify the release because an unsuccessful direct literature query survived the complete verification procedure on a test revision, the scientific decision rules disagree on attainable inputs, and the standalone checks still accept contradictory dates and hidden tables.

**Scope.** WISEA J081452.91+340029.1, DESI DR1 iron SV1 dark TARGETID `39632960101548185`, SDSS DR17 eBOSS `9358-57749-0405`. I audited `bundle_p2_j0814_triple_z_v2/`, revision 2, schema string `"1.0"`, on 2026-12-28 UTC. I read the R1 audit, README, REPORT, Gate V0 report, red-team audit, verdict, generator and verifier. Here R and V followed by line numbers refer to the sealed R2 [generator](bundle_p2_j0814_triple_z_v2/reproduce_all.py) and [verifier](bundle_p2_j0814_triple_z_v2/verify_offline.py). Sections 1 through 9 correspond to the [R1 review](ASTRA_R1_J0814_TRIPLE_Z_AUDIT.md). The [machine verdict](bundle_p2_j0814_triple_z_v2/VERDICT.json) uses the scale's middle-dot separators for the grade on line 1.

**Independent Scale v1.0 decision.** Applying sections 1 and 2 of [the classification scale](../../../DISCOVERY_CLASSIFICATION_SCALE.md), I retain `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. The object of interest is the superposition toward a previously cataloged galaxy. As with the scale's A anchor for the individual episode of J064449, the quantitative result merits its own investigation. It changes what an observer should measure in one field, down to the wavelengths needed to distinguish the two hypotheses. The two repeatedly measured peaks, companion information, control comparisons and alternative fit support E2 for that bounded candidate. The shared photons, selected hypotheses and fixed control sets limit that grade. A unique physical identification of the 8995 Angstrom line remains E1. eBOSS independently supports one wavelength. It does not confirm both background redshifts. There is no independent E3 validation of the whole alignment, decisive E4 evidence, new confirmed multi-plane lens or change to a reference benchmark that would support S or S+.

**Claim that could fail.** At the frozen position a foreground galaxy near z = 0.649 has superposed emission consistent with z = 0.769777 and 0.796082. The 8863.47 and 8995.21 Angstrom peaks recur in all five DESI groups. The latter peak could belong to a different transition. In particular, spatial or velocity disagreement with the proposed [O II] and Hbeta companions, or a resolved alternative doublet, could defeat the second identification. Gravitational lensing remains **E1**, with **zero confirmed lensed planes**. An unlensed projection is sufficient. Both verdicts have `benchmark_beaten = null` and `published_or_pushed = false`. I did not publish, push, submit or refresh priority.

| R1 requirement | R2 determination |
|---|---|
| 1. Seals, provenance, resource budget and reproducibility | Pass for these files and runs. Upstream streams remain external. |
| 2 to 4. Spectroscopy, clock, persistence, controls and rival | Reproduced. The rival's monthly and coadd measurements use different models. |
| 5. Imaging and lens geometry | Arithmetic and registration pass. The SIS prediction is conditional. |
| 6 and 9.2. Novelty receipts and wording | Named VAC regressions fixed. A failed OpenAlex query can still be counted as a clean check. Priority open. |
| 7 and 9.1. Scientific decisions | The four R1 experiments pass. Joint failures expose inconsistent and misleading classifications. |
| 7 and 9.3. Preflight | Named negative cases pass. The actual contract has 45 summary keys. Type, chronology, identity and visibility gaps remain. |
| 8 and 9.4. Presentation | Major R1 defects corrected. Minor labeling and rounding issues remain. |
| 9.5. Physical follow-up | Outstanding observational test, separate from software acceptance. |

## 1. Custody and execution

### 1.1 Independent intake and final check

I inspected both lexical trees and ancestors before executing package code. All execution, edits to copies, temporary files, plots and captures were confined to `D:/tmp_astra_j0814_r2/`. The only delivered file is this report beside the two read-only bundles. I rebuilt each manifest in sorted relative-path order from the file bytes with lowercase SHA-256, two spaces and LF, including the final LF. Both rebuilt manifests equal the originals and both manifest hashes equal the supplied pins.

| Revision | SHA-256 of SHA256SUMS.txt | Payloads + manifest | Total bytes | MiB |
|---|---|---:|---:|---:|
| 1, immutable | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` | 23 + 1 | 8,255,546 | 7.873102 |
| 2, audited | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` | 23 + 1 | 8,510,019 | 8.115787 |

* Each tree has just `data`, `figures` and `outputs` as literal ASCII subdirectories, 24 regular single-link files, no unlisted paths, no caches and no reparse points. Both are below 40,000,000 bytes. File identities, modification times, lengths, names and hashes matched intake on recheck. Six NPZ files, master metadata and CSV are unchanged between revisions. The other 16 files, counting the manifest, differ.
* Independently parsed 6/6 JSON documents in each revision with recursive duplicate detection, rejection of nonstandard constants, finite conversion, the package integer bound and UTF-8 string checks. R2 has zero U+2013 and zero U+2014 in all 14 UTF-8 files, zero in decoded keys and values, including the entire Gate V0 receipt, and zero corresponding byte patterns or metadata strings in all four PNGs. R1 retains zero literal occurrences and one decoded occurrence of each. The two corrected title fields are in Crossref query 0 and OpenAlex vetted item 6, using zero-based indices. The Gate V0 introduction attributes both to OpenAlex.
* The two verdict files within each revision are byte-identical. Static inspection of the R2 Python sources found no direct network or Astropy imports or prohibited warning filters. The runs used invalid loopback proxies. This is an offline reproduction check without an OS network isolation guarantee.

### 1.2 What the provenance proves

All eight `frozen_data_siblings` names, lengths and digests exactly match the other eight data files. The 39 upstream records dated `2026-12-27T16:43:04Z` agree across revisions. I found 39 distinct names, HTTPS URLs and well-formed distinct hashes with positive lengths totaling 2,291,133,405 declared bytes. For every EXPID I found one r1 and one z1 cframe under the matching NIGHT and padded ID. The other 11 records cover coadd, Redrock, FastSpecFit, SPARCL, three SDSS spectra or plate products and four images or models.

The external pin authenticates the receipts as bytes. The upstream FITS and API bytes, extraction pipeline, parent search and selection function are absent. V 530-567 checks the sibling set and hashes, then checks the 39-record count, positive sizes and hash syntax. Replacing upstream record 3 with a duplicate of record 2 passed that function in isolation. My name, URL and camera reconciliation is additional evidence for this release. A future validation should bind the expected observations and sources explicitly.

### 1.3 Two independently measured full outer jobs

I used two new bundle copies in sequence, with individual temporary and Matplotlib directories, file-backed stdout and stderr, user site disabled and OPENBLAS, OMP and MKL threads set to 1. Environment included `OPENBLAS_NUM_THREADS=1`. Each command was

```text
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e
```

Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 and Matplotlib 3.10.8. My outer harness used CreateProcessW with `CREATE_SUSPENDED | CREATE_NO_WINDOW`, extended startup information, a Unicode environment and `PROC_THREAD_ATTRIBUTE_JOB_LIST` to assign each process at creation. I checked IsProcessInJob and active membership before ResumeThread. I polled JobObjectBasicAccountingInformation at about 10 ms until `ActiveProcesses == 0`, waited for process completion, rechecked zero and read `PeakJobMemoryUsed` from JobObjectExtendedLimitInformation. The acceptance limit was **419,430,400 B** for the whole outer job. No parent-only RSS estimate enters this test.

| Full run | PID | Start to end UTC | s | Polls | Total / max observed active / final | rc | stdout / stderr B | Peak B | MiB | Headroom B |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 27932 | 01:37:27.194 to 01:39:47.990 | 140.796 | 13,016 | 58 / 3 / 0 | 0 | 1345 / 0 | 392,302,592 | 374.128906 | 27,127,808 |
| 2 | 43272 | 01:39:48.171 to 01:42:09.256 | 141.084 | 12,988 | 58 / 3 / 0 | 0 | 1345 / 0 | 392,028,160 | 373.867188 | 27,402,240 |

Both printed `ALL_CHECKS_PASSED`. Each passed **T1 through T15, 15/15**, and **C1 through C32, 32/32**, including stage attribution. Each of the four internal builds returned 0 with 0 B stderr and matched 9/9 generated files. The reported inner peaks were 336.059 and 335.984 MiB in run 1, 335.781 and 335.906 MiB in run 2. The two outer results above determine compliance.

### 1.4 Direct byte comparison and the scope of replay

I compared both complete outer trees to the original before and after the runs. I also made two further isolated copies, removed all nine generated files from each and ran `python -B -W error::RuntimeWarning reproduce_all.py` in separate drained jobs. Both returned 0, stderr 0 B, peak 358,903,808 B each, in 10.314 and 9.636 s. File names and direct byte comparisons give **sealed = cold 1 = cold 2 for 24/24**, comprising 15 retained files and 9 recreated outputs. The matching SHA-256 prefixes below identify every recreated product.

| Output | SHA-256 prefix |
|---|---|
| REPORT.md | `62595cc90e3363ad` |
| VERDICT.json and outputs/VERDICT.json | `829c91efa1aa1613` each |
| outputs/verified_metrics.json | `86b7820ed99b282c` |
| outputs/line_measurements.csv | `d3f1b1c6889b653f` |
| Figures 1, 2, 3, 4 | `4ee0d5f998a1b8e1`, `bbafbab6e94535d5`, `e9973e0c5a308f55`, `c71847c329837314` |

V 2141-2188 scans the rebuilt tree for path violations and exact directory names, then hashes the nine products. I wrapped the child return in memory on disposable copies to perturb the rebuild after the real child finished. A post-run hard link to the metrics and a long-s directory each triggered the post-replay violation. A changed README and an extra ordinary `extra.txt` each separately returned `COLD1_PASS`. The function discards the post-scan file list. This limits the built-in postcondition to nine hashes and the specified hygiene checks. The stronger 24-file result above was measured independently. The unmodified input pin still protects the original tree.

## 2. Spectroscopy independent of the generator

I used all six NPZ files with pickling disabled. The measurement program imported neither package module. It used QR factorization of the square-root-weighted design and row norms of the inverse triangular factor for errors. This provides a numerical cross-check on the package's pseudoinverse of the normal matrix. I compared 462 scalar entries covering line fits, controls, exposures and derived quantities. The largest absolute difference was 9.12515e-12. I reconstructed all 104 CSV data cells, including the deliberate blanks, and all 45 summary entries with their types. The largest summary float difference was 2.63e-14 or less. This is a fixed-hypothesis reanalysis of reduced data.

### 2.1 Foreground identification

The position is (123.7204967303, +34.0080351260) deg. The eBOSS `v5_13_2` plug differs by 0.05051 arcsec on the tangent plane. The plate, MJD, fiber 405 and survey identifiers agree. Both warning flags and the DESI coadd fiber status are zero. Redrock delta chi-square is 1607.05.

| Independent check | DESI | eBOSS |
|---|---:|---:|
| Frozen catalog z | 0.6487198702 +/- 0.00006695 | 0.6490297318 +/- 0.00027085 |
| Weighted Dn4000 from pixels | 1.749648 +/- 0.041208 | 1.943091 +/- 0.144701 |
| Ca II K, Ca II H, G-band signed S/N | -4.787, -8.236, -5.645 | -3.075, -1.777, -2.455 |
| Joint local absorption maximum z | 0.64902 | 0.64910 |

The catalog difference is 0.00018794 in absolute dz/(1+z_DESI), 56.34 km/s on a log scale, or 1.11 combined formal errors. I computed the red to blue mean flux-density ratio for 4000 to 4100 and 3850 to 3950 rest Angstrom, multiplying flux by wavelength squared and dividing inverse variance by wavelength to the fourth power. DESI has 206 pixels per band. The unweighted DESI result is 1.73410 and the catalog FastSpecFit result is 1.75942. The break, absorption, log stellar mass 10.699 and SFR 0.491 solar masses per year favor a relatively passive foreground.

I fitted rest 3934.78, 3969.59 and 4305.61 Angstrom with independent nonpositive amplitudes in the joint scan, 260 km/s plus 1 Angstrom in quadrature, linear backgrounds and 60 Angstrom half-windows. Separately, shifting the DESI model against 1,965 eBOSS pixels over 5400 to 9300 Angstrom gave a best z of 0.64878 on a 0.625 to 0.675 grid. I omitted 22 Angstrom around all eight proposed lines and projected out a constant and slope per 300 Angstrom. This supports the association. An independent refit of the catalog pipelines would require more inputs.

### 2.2 Emission at the two proposed redshifts

The initial search metadata supply z_A = 0.7697766241386749 and z_B = 0.7960820680324338, with intrinsic widths 20 and 49 km/s. The separation `c ln[(1+z_B)/(1+z_A)]` is 4423.235706 km/s for c = 299792.458 km/s. This expresses a redshift interval. It does not imply a bound pair or a peculiar velocity.

I used vacuum anchors 3728.48, 4862.683, 4960.295 and 5008.24 Angstrom. I averaged unit-area 3727.092 and 3729.875 profiles for [O II], combined instrumental and intrinsic widths in quadrature and retained finite, positive-weight, unmasked points within 24 Angstrom, minimum nine. Instrumental sigma was 1 Angstrom for DESI and the local median product of dispersion in pixels and wavelength step for eBOSS. Every fit included a constant and slope. RR, FS and direct denote Redrock subtraction, FastSpecFit subtraction and a local fit to original flux. Integrated flux units are 10^-17 erg s^-1 cm^-2. S/N is signed.

| System and line | Observed Angstrom | DESI RR flux +/- error | RR S/N | FS S/N | Direct S/N | eBOSS S/N | RR peak offset in Angstrom |
|---|---:|---:|---:|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.3872 +/- 0.2679 | 8.9095 | 8.8474 | 9.1490 | 1.197 | +0.05 |
| A Hbeta | 8605.863 | 0.5269 +/- 0.1265 | 4.1669 | 4.2800 | 5.0428 | 0.786 | +0.55 |
| A [O III] 4959 | 8778.614 | 1.2130 +/- 0.4366 | 2.7783 | 2.9478 | 2.5999 | 7 pixels, unusable | -1.00 |
| A [O III] 5007 | 8863.466 | 1.2007 +/- 0.1477 | 8.1294 | 8.1814 | 8.0776 | 1.268 | -0.10 |
| B [O II] | 6696.656 | 1.0835 +/- 0.2947 | 3.6769 | 4.1579 | 4.0058 | 2.120 | -0.15 |
| B Hbeta | 8733.778 | 0.5277 +/- 0.1595 | 3.3091 | 2.8503 | 2.2763 | 0.687 | +0.65 |
| B [O III] 4959 | 8909.097 | 0.2634 +/- 0.1792 | 1.4698 | 1.7238 | 0.8874 | 1.640 | +1.30 |
| B [O III] 5007 | 8995.210 | 1.3324 +/- 0.1905 | 6.99496 | 6.9391 | 6.6283 | 3.947 | 0.00 |

The unrounded B 5007 RR result is 6.99495587, correctly 6.99 at two places. Local offsets maximize S/N over +/-4 Angstrom in 0.05 steps with recentered windows. In a separate fixed-window scan I summed the squared positive parts of [O II], Hbeta and 5007 S/N over +/-0.001 in z at step 0.000005. RR maxima were 0.769787 and 0.796037. The ranges within one score unit were 0.769762 to 0.769812 and 0.795982 to 0.796092. FS gave 0.769792 and 0.796022, direct 0.769797 and 0.796007. Both proposals are locally compatible. The displayed six decimals are template coordinates, with no claim of six-decimal accuracy.

### 2.3 Weaker transitions and sensitivity

* Fitting the [O II] components separately gives A 5.93 / 7.17 and B 1.73 / 3.62. A has stronger multiline support. A single influential core sample can bring RR Hbeta down to 2.24 for A or 2.48 for B. These are omission tests only.
* The signed discrepancies of `F5007 - 2.98 F4959`, with independent errors in quadrature, are -1.844 and +0.965 sigma. Neither doublet measures the ratio precisely. For A 4959 the median inverse variance within 3 Angstrom is 20.768 versus 169.553 at 6 to 24 Angstrom. The ratio 0.12248 is below 0.25. R 981-1003 correctly makes this a diagnostic with `veto_applied = false`. B 4959 has ratio 0.9199 and its veto is active.
* Half-windows 16, 20, 24, 30 and 36 Angstrom give RR 5007 S/N ranges 7.64 to 8.13 and 5.99 to 6.99. Instrumental widths 0.8, 1.0, 1.2 and 1.4 Angstrom leave both above 6.96. Removing any one sample within 5 Angstrom leaves minima 6.50 and 5.88. These are conditional formal errors. The reduced arrays lack a full pixel covariance and DESI resolution matrix.

## 3. Persistence, UTC, adjacent fibers and eBOSS

### 3.1 Exposure identity and clock

The r and z cframes, metadata and metrics agree on all 14 exposure IDs, monotonically increasing MJDs, fiber 746, durations and five disjoint groups. Adding each fractional MJD to 1858-11-17 UTC recovers the recorded start times to within 0.000397 s. EXPID 75102 has MJD 59254.20777393 and starts 2021-02-09 04:59:11.667 UTC. Every UTC date is the calendar day after the local DESI NIGHT. Metrics and REPORT Table 2 give the exact pairs below. The README gives the correct two ranges and Figure 2A shows the corresponding UTC dates and counts. The R1 one-day error is closed in the delivered artifacts.

I masked bad pixels, interpolated the fixed foreground template separately to both cameras, stacked inverse-variance weighted residuals and refitted the lines. I also repeated the stacks from the original flux. The last column removes the entire specified group. Each pair is A / B.

| DESI NIGHT | UTC date | EXPIDs | s | RR [O II] | RR 5007 | Direct 5007 | Omit group 5007 |
|---|---|---|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 75102 | 1178.5 | 4.00 / 1.19 | 3.19 / 2.83 | 3.16 / 2.66 | 7.53 / 6.43 |
| 20210212 | 2021-02-13 | 75615 to 75619 | 5047.9 | 4.87 / 3.45 | 4.64 / 3.99 | 4.61 / 3.80 | 6.73 / 5.82 |
| 20210305 | 2021-03-06 | 79430, 79431 | 2215.3 | 2.38 / 0.64 | 3.45 / 2.61 | 3.44 / 2.52 | 7.52 / 6.55 |
| 20210306 | 2021-03-07 | 79545, 79546 | 1791.5 | 4.62 / 1.32 | 3.11 / 3.42 | 3.09 / 3.24 | 7.61 / 6.11 |
| 20210309 | 2021-03-10 | 79859 to 79862 | 3993.7 | 3.56 / 1.06 | 4.27 / 2.90 | 4.25 / 2.74 | 6.99 / 6.38 |

The sum is 14226.9450 s versus 14226.9053 s in the coadd metadata. The 0.0397 s difference does not change the displayed 14226.9 s. The combined cframe RR S/N values are 8.129432 and 6.994957. Direct values are 8.077596 and 6.628301. The cframes and coadd share photons. The nights use separate exposures with common selection, hardware and template.

### 3.2 All single-exposure and omission tests

| EXPID | A 5007 | B 5007 | A without it | B without it |
|---:|---:|---:|---:|---:|
| 75102 | 3.1865 | 2.8345 | 7.5324 | 6.4255 |
| 75615 | 0.3621 | 0.6424 | 8.2284 | 7.0045 |
| 75616 | 2.5199 | 1.3762 | 7.7294 | 6.8747 |
| 75617 | 3.2573 | 1.4943 | 7.5582 | 6.8411 |
| 75618 | 1.5020 | 2.6635 | 8.0076 | 6.5440 |
| 75619 | 2.3840 | 2.4631 | 7.8046 | 6.6006 |
| 79430 | 3.5260 | 0.8640 | 7.5987 | 6.9559 |
| 79431 | 1.0653 | 3.1247 | 8.0595 | 6.5994 |
| 79545 | 2.6764 | 1.8598 | 7.6817 | 6.7792 |
| 79546 | 1.7326 | 2.9815 | 8.0566 | 6.3561 |
| 79859 | 2.1051 | 1.7776 | 7.8871 | 6.7875 |
| 79860 | 2.1092 | 1.8378 | 7.8737 | 6.7639 |
| 79861 | 1.0197 | 1.8357 | 8.1014 | 6.7542 |
| 79862 | 3.2388 | 0.5930 | 7.5694 | 7.0789 |

Both amplitudes are positive in 14/14 RR and 14/14 direct fits. The minima are **7.53236881859** omitting 75102 and **6.35612648746** omitting 79546. Constant-flux chi-square values are 12.225 and 9.776 for 13 degrees of freedom. No one exposure drives either peak. Coadd selection prevents a simple independent binomial interpretation of the signs.

The February split has six exposures, 6226.413 s and A/B 5007 S/N 5.54584 / 4.81341. March has eight, 8000.532 s and 5.97460 / 5.10941. B [O II] / Hbeta drops from 3.31858 / 3.68051 to 1.84921 / 0.83264. The persistence result concerns the principal features.

### 3.3 Neighbors and independent instrument

Both cameras have status zero for 747 on every exposure. Its sky stack gives +0.656 and +0.368 at A and B 5007. It also belongs to the 62 sky controls. The 745 side has status 512 on all exposures with zero usable weights. Taking the maximum within 2 Angstrom above the median at 8 to 24 Angstrom, divided by 1.4826 times the sideband MAD of its unweighted mean spectrum, gives 4.39 at A 4959 and 1.62 / 0.92 at A/B 5007. Bright spillover is disfavored on the healthy side. The dead side cannot support a quantitative exclusion.

At B 5007, 17 eBOSS pixels survive the AND mask and positive-weight cut. Instrumental sigma is 1.47028 Angstrom. Fluxes are **4.750975 +/- 1.203711** in eBOSS and **1.332444 +/- 0.190486** in DESI. The ratio is **3.56561**, with a difference of **+2.80509 sigma** in quadrature. The **3.57x** tension is real in the fits and unresolved. The 2.0 and 1.5 arcsec diameter apertures, offsets, seeing and residual sky provide hypotheses without a measured correction.

The eBOSS score 3.94694 becomes 3.854 with direct continuum, 3.958 integrating over approximate bins and 3.66 to 4.21 across the window choices. Pixels at 8988.766, 8990.834 and 8992.907 Angstrom have mask 8388608 and zero weight. Dropping 8994.976 alone gives 4.953 +/- 1.846 or 2.683 sigma. Dropping 8997.045 instead gives 3.168. Support for 8995 is useful but sensitive to one pixel. eBOSS gives only 1.27 at A 5007 and cannot resolve the B identification.

## 4. Controls, selection and the 8995 Angstrom alternative

### 4.1 Same-location controls

The DESI sky IDs are unique, 503 through 995 in range, excluding 746. All 100 local galaxy IDs are distinct and exclude this target. Their redshifts span 0.50991 to 0.79391 and times span 6300.35 to 20527.25 s. I used the supplied sky windows and masked FS residuals for galaxies. The eBOSS comparison sets are disjoint and exclude 405. I applied each row's mask and dispersion, with galaxy model subtraction. Sky 131 and galaxies 141 and 527 fail for lack of valid pixels at both wavelengths.

| Controls | Usable A / B | Max A 5007 | Max B 5007 | Target A / B in corresponding comparison |
|---|---:|---:|---:|---:|
| DESI sky | 62 / 62 | 2.321 | 2.809 | 8.129 / 6.995 |
| DESI galaxies | 100 / 100 | 2.277 | 3.870 | 8.181 / 6.939 using FS |
| eBOSS sky | 91 / 91 of 92 | 1.597 | 1.656 | 1.268 / 3.947 |
| eBOSS galaxies | 156 / 156 of 158 | 3.328 | 2.837 | 1.268 / 3.947 |

Only B exceeds both eBOSS maxima, attained by fibers 744 and 79. Both peaks exceed the DESI maxima. The transfer from RR target to FS galaxy scatter warrants a matched comparison. I used `max(1, 1.4826 median(abs(S/N - median(S/N))))` as divisor, without subtracting the median from the target.

| Transition | FS scatter before floor | RR/FS | FS/FS | Direct/Direct |
|---|---:|---:|---:|---:|
| A [O II] | 0.916 | 8.909 | 8.847 | 6.393 |
| A Hbeta | 1.467 | 2.840 | 2.917 | 3.507 |
| A 5007 | 0.969 | 8.129 | 8.181 | 8.078 |
| B [O II] | 1.093 | 3.364 | 3.804 | 2.853 |
| B Hbeta | 1.204 | 2.748 | 2.367 | 1.674 |
| B 5007 | 1.036 | 6.753 | 6.699 | 5.321 |

Both principal lines clear five in all three comparisons. Under Direct/Direct even B [O II] falls below three. An FS comparison galaxy reaches 5.357 at B Hbeta. Both prescribed empirical three-line flags and B's conservative flag are false. The formal B companion flag is true. These MAD scales describe typical scatter and cannot calibrate extreme tails.

### 4.2 Common shifts and selection

For integer k with absolute values 5 through 110 I shifted both redshifts by k/1000 and fitted all six RR templates. The 212 valid trials give zero A and one B three-line pass at thresholds 3, 3 and 5 for [O II], Hbeta and 5007, respectively. B at -0.026 nearly lands on A. The pair gives 0/212 and a maximum minimum 5007 score of 2.89016. Removing cross-plane aliases within 0.003 leaves 200 trials, zero hits and maximum minimum 2.42177. Allowing either B companion at three also yields zero joint RR hits on that grid.

The trials overlap and keep the discovered separation and widths fixed. The default shifted three-line statistic also differs from the promotion rule. The package does not measure a survey-wide false-alarm probability, a rarity percentile or posterior odds. That would require replaying the parent cuts, template and continuum search, candidate selection and promotion on appropriate null data.

### 4.3 Rival identification and the monthly inconsistency

The RR residual chi-square is 59.05/57 for A and 87.27/57 for B. Even multiplying the B error by the square root of the reduced chi-square leaves about 5.65 sigma. I searched a fixed +/-24 Angstrom B window with center offsets +/-4 by 0.1 Angstrom, widths 0 to 160 by 10 km/s and red/blue ratios 0.5, 1 and 1.5. The best single Gaussian gives 81.68. The best [O II] doublet gives **73.95 at z = 1.411575**, center 8991.510 Angstrom, width 60 km/s and ratio 1.5. Its components lie at 8988.163 and 8994.874. Selection of the best template in the same data precludes treating this improvement as trial-corrected evidence.

| Blue-component fit | Coadd | February | March |
|---|---:|---:|---:|
| Both amplitudes free in fixed 8995 window, same model throughout | 3.44697 | 0.95051 | 4.02173 |
| Isolated blue Gaussian with recentered local window | 2.24948 | 0.03540 | 3.24310 |

R 1439-1451 fits the two components jointly for the coadd and calls the single-profile fitter for the two months. This explains why the README and REPORT combine 3.45 / 7.46 for blue / red with 0.04 / 3.24 for monthly blue, while R1 found 0.95 / 4.02. The computations are reproducible. **Use one nuisance model throughout or label the change explicitly.** With the joint model the blue nightly S/N values are 0.19, 1.20, 3.06, 1.67 and 2.90. A local FS galaxy reaches 3.847. The masked blue wing in eBOSS limits the independent test. The rival must also account for the features near 6696.66 and 8733.78.

The Hbeta alternative at z = 0.849845 predicts [O II] and 5007 near 6897.11 and 9264.47 with S/N -2.40 and +1.61. It fares poorly. The original z_B remains plausible and nonunique.

## 5. Imaging and physical lens test

I integrated flat LCDM distances by 80-node Gauss-Legendre quadrature with H0 = 70 km/s/Mpc and matter density 0.3. Comoving distances for the foreground, A and B are 2354.4440, 2704.2186 and 2776.9365 Mpc. For a single singular isothermal sphere I used `f_s = 1 - chi_l/chi_s` and `theta_E = 4 pi (sigma_v/c)^2 f_s` radians, assuming the stellar dispersion 257.328735 km/s represents the lens.

| Quantity | Independent result |
|---|---:|
| Efficiency A / B | 0.12934406 / 0.15214337 |
| Radius A / B in arcsec | 0.24701120 / 0.29055155 |
| B minus A | 0.04354035 arcsec, 0.16618 pixel |
| Package beta = f_B/f_A | 1.17626875 |
| Reciprocal | 0.85014585 |

The common 20.33357 km/s dispersion error gives first-order errors of 0.03904, 0.04592 and 0.00688 arcsec on A, B and their difference. The errors are correlated. The eBOSS estimate 189.255 +/- 46.746 km/s instead predicts 0.13361 and 0.15716 arcsec. A stellar dispersion need not equal the SIS dispersion. Mass-profile systematics and possible deflection by A are omitted.

I independently minimized residuals for an axis-aligned Gaussian plus constant in each central 20 by 20 region. I solved flux and sky linearly at each trial center and log widths. The geometric-mean FWHM values agree to within 0.00005 arcsec. Legacy residual statistics use the maximum in a 1.5 arcsec circle about the fit and median and 1.4826 MAD from 4 to 12 arcsec.

| Band | Zero-based center x, y | FWHM arcsec | Peak in scatter units | Inner pixels |
|---|---|---:|---:|---:|
| Legacy g | 63.751, 62.830 | 1.25986 | 2.42 | 103 |
| Legacy r | 63.594, 63.430 | 1.50826 | 3.27 | 105 |
| Legacy z | 63.497, 63.531 | 1.40525 | 2.43 | 109 |
| SDSS i | 63.781, 62.609 | 1.24775 | n/a | n/a |

The SDSS metadata specify gri for three planes despite griz in the acquisition URL. I used stored plane 2 as i. The fitted widths measure the convolved galaxy. A stellar PSF has not been measured here. A selected 3.27 peak among correlated residuals does not identify an arc. Predicted diameters 0.494 and 0.581 arcsec fit inside the fiber and are below these fitted widths. Aperture inclusion supplies no multiple-image positions, magnification, deflection measurement or source reconstruction. No resolved arcs were identified. Lensing remains possible at E1.

I checked the benchmark papers separately from the frozen target receipts. Using the listed redshifts for the first two sources reproduces the package's efficiency ratios. [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790) has three source planes and gives 1.388 for the first pair. [Eye of Horus](https://arxiv.org/abs/1606.09363) has spectroscopically distinct resolved structures and gives 1.528. The two-plane cases [AGEL150745+052256](https://arxiv.org/abs/2504.00656) and [AGEL035346-170639](https://arxiv.org/pdf/2509.15012) give 1.060 and 1.091. These are model calculations in the bundle's convention. A published distance ratio can use the reciprocal convention and a fitted mass model. J0814's delta z = 0.02630544 alone establishes no record against resolved systems. **No benchmark is beaten.**

## 6. Gate V0 receipt audit

### 6.1 What the sealed records support

The target fields and coordinates agree with the object under review. The snapshot time is `2026-12-27T16:42:24Z`. I recover `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS` as a bounded description. Both evaluators return the stored `gate_v0_summary` on the actual inputs. The zero failed checks field refers to the subset treated as mandatory by the code. Two explicitly pending services remain. I did not repeat the live catalog sweeps or assume subsequent archive results.

| Official FITS VAC | Rows | Nearest arcsec | Within 15 arcsec | TARGETID applicable / matches |
|---|---:|---:|---:|---|
| DESI SL VAC v1 | 2176 | 3705.906 | 0 | true / 0 |
| DESI Single Fiber Lens I | 4110 | 4662.146 | 0 | true / 0 |
| SDSS eBOSS SILO | 1551 | 11315.270 | 0 | false / null |
| SDSS eBOSS ELG lens | 144 | 35499.901 | 0 | false / null |

All four records have HTTP 200, no error, positive sizes and hashes. The 7,981 rows are an undeduplicated sum. Both SDSS records explicitly supply `targetid_applicable = false` and `targetid_matches = null`. The R1 distinction between unavailable and measured zero is repaired here.

* Zenodo 20616755 has 4089 rows, zero ID and 15 arcsec matches, nearest 4662.146 arcsec. Its overlap with the single-fiber catalog limits independence. Record 20601415 has 1347 lines with two false substring flags. Those flags cannot establish a full sky or ID match test. Record 14788014 covers two ZIP text files and an empty hit list. The broad results include ECLIPSE DR1, 19654904, outside those three recorded scans.
* The nine distinct paper IDs are 1906.00970, 2005.04730, 2110.00023, 2206.02764, 2508.20087, 2509.16033, 2509.18089, 2512.04275 and 2611.07524. Nine source statuses are 200. The file counts sum to 80, including PDFs of 11 and 25 pages. All hit maps are empty and all ancillary statuses are 404. Limit the negative statement to the recorded scanned material. The two direct arXiv API searches have zero entries. The topic query returned two.
* NED identifies a known galaxy at z = 0.648711, refcode `2024AJ....168...58D`, without a recorded lens designation. OpenAlex has zero for the long name and ID, with 11 short-name items listed as unrelated. Crossref returns some top results. I cannot independently certify the manual exclusions from titles alone. All three direct DataCite and three direct Zenodo queries record zero results. An irrelevant result and an empty return are distinct outcomes.
* SkyDex has five false index token flags, **20 successful URLs = 10 HTML/Markdown pairs** with empty matches, spanning lenses and other subjects. The GitHub tree entry describes a **path-name inventory of 43,476 blobs**. I counted 17 matching paths for two unrelated objects, Roman J222814.2-081432 and UCAC4 237-008148. The new wording is accurate. There is no full content scan of that repository.
* CDS SIMBAD and VizieR are `UNREACHABLE_AT_AUDIT_UTC` with 404s, timeouts and a database error. ADS now has `ads_api_status.status = UNAUTHENTICATED_HTTP_401`, HTTP 401, an endpoint, `counted_as_negative_evidence = false` and `refresh_required = true`. Neither service contributes negative evidence. Require real CDS and authenticated ADS refresh before external priority claims.
* The correct statement is **no high-resolution space image is verified in this bundle**. It appears in the scientific summary, report and machine note. MAST timed out, ESA HST/JWST returned 400/404, and the Euclid Q1 MER cone returned zero rows. The Gate V0 report's Euclid row still says `no Euclid Q1 coverage`. That inference exceeds the cone evidence and contradicts the scope of its own receipt. A footprint and exposure audit is outstanding.

### 6.2 R1 regression cases that now work

I changed one receipt at a time in separate copies, renewed its sibling length and hash and rebuilt the test manifest. With stale outputs the real CLI first rejected a deliberately stale sibling at provenance, then rejected properly rebound VAC mutations at the **sealed policy** comparison of `gate_v0_summary`. I also regenerated the affected metrics, verdicts, claim and REPORT. Their gate maps, issue counts, summary mirrors and status text changed together.

| Synthetic input, zero-based | Clean VAC count | Hits / incomplete | G7 | Regenerated result |
|---|---:|---:|---|---|
| First VAC, ID and cone counts 1, nearest 0.0 | 3/4 | 1 / 0 | false | `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW` |
| First VAC HTTP 503 with error | 3/4 | 0 / 1 | false | `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` |
| First DESI VAC missing `targetid_matches` | 3/4 | 0 / 1 | false | `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` |
| First DataCite query HTTP 503 with error | 4/4 | 0 / 1 | false | `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` |

All four correctly became 6/7 and B . E1 . [OBJ] under the package rules, with `POLICY_OK` on the regenerated evidence. The two positive tests in one VAC count as one source. The hit record is valid evidence of a match. Missing or failed records are invalid. Direct evaluator tests also detected positive NED, Zenodo ZIP, paper and SkyDex page cases. Static README and Gate V0 narratives are outside regeneration and need reconciliation on future refreshes.

With synthetic CDS status `REACHABLE_ZERO_HITS`, G7 stayed true and the CDS refresh flag cleared. Supplying a consistent reachable ADS record too changed the status to `UNREPORTED_IN_ALL_CHECKED_SOURCES` and left G7 true. An outage is no longer required. With only CDS cleared, the generated claim still names both services as pending.

### 6.3 Blocking counterexample that survives full regeneration

The red-team audit claims that any failed reachable query blocks promotion. R 163-509 and V 570-918 both omit direct OpenAlex and Crossref checks. In particular V 813-845 inspects positional subsets of arXiv, DataCite and Zenodo. The two evaluators can agree on the same omission.

**Reproduction on a fresh test copy.** In `data/gate_v0_live_receipts.json` change only `openalex_queries[0]` for `J081452.91+340029.1`. Change `http_status` from 200 to 503, `error` from null to `"HTTP 503"`, and `total_count` from 0 to null. Keep `top_items = []`. Write the JSON with Python `json.dumps(obj, indent=2)` and a final LF. Update the matching length and hash in `data/acquisition_provenance.json` with the same serialization. Rebuild the sorted manifest. Exactly these three files differ. All code, static documents and generated products remain unchanged.

The test-only SHA-256 of that manifest was `2ac647b9afd1ffc7b1f777b9ebde67c46c5d74e933b66ee1ddd24acd39bdea7b`.

* Under the user's R2 pin the real CLI rejected the copy with `external pin mismatch`, rc 2, 0 B stdout. **Custody worked.** No production pin was bypassed.
* Under the test copy's own pin the real `--all` returned **0**, 1345 B stdout, **0 B stderr**, two 9/9 replays, 15/15 T tests, 32/32 C tests and `ALL_CHECKS_PASSED`. The additional outer job, PID 13128, drained 58 processes to zero in 129.056 s at 391,876,608 B, 373.723 MiB. This run is separate from the two required clean runs.
* The unchanged A/E2 verdict still has 7/7, `receipts_valid = true`, `direct_registry_queries_zero_hits = true` and zero failed or incomplete checks. The Gate V0 report still gives OpenAlex HTTP 200. A required direct query that failed must yield unknown and require review. The synthetic failure did not occur in the supplied release. It proves that the decision procedure can falsely clear a future refresh even with correct custody.

### 6.4 Other receipt counterexamples

* Removing the target entirely, changing its DESI ID to `"10"`, duplicating VAC 0 in slot 1, deleting a VAC URL, declaring a DESI ID inapplicable with null matches, or deleting the SDSS explicit null each left both evaluator summaries identical to baseline. A missing DataCite query string also yielded a regenerated 7/7 accepted by V. Correct values at the original pin do not establish these invariants.
* Crossref HTTP 503, a synthetic OpenAlex result requiring review, changing a scanned PDF's 200 to 503, retaining only one of 20 SkyDex URLs or removing the tree inventory likewise left both summaries unchanged. The issue is loss of search scope. A bibliographic match needs review before inferring relevance.
* With synthetic CDS reachable, I changed only the ADS status string to `REACHABLE_ZERO_HITS` while preserving actual **401** and `refresh_required = true`. V 860-869 checks that the HTTP code is an integer without enforcing the pairing. The regenerated result was 7/7, both refresh flags false, `UNREPORTED_IN_ALL_CHECKED_SOURCES` and `POLICY_OK`. The claim said all checked registries returned zero matches. Conversely a 503 with the 401 label left the baseline unchanged. This is a material false clearance.
* V's recursive checks flag a non-string key and `n_rows = 1000000000001` as invalid. The generator's evaluator returned the original clean summary for those two inputs. R 744-745 also uses ordinary `json.load`. The pinned file path through V has the stronger parser. Apply the same ingestion rules at generation.

Require a target-bound inventory of expected sources, queries, roles and applicability. Reconcile status with HTTP, error, count, actual matching evidence and refresh flags. Preserve separate states for checked zero, hit, failed or missing, unavailable and inapplicable. Bind all derived statements to those states, including static narrative checks. Keep priority open until the missing observations genuinely exist.

## 7. Gate logic, tampering, preflight and recovery

### 7.1 Independent gate evaluation of the sealed record

I evaluated the predicates against the measurements above, then compared both gate maps, totals, classification and `falsifiable_claim`. All seven package gates evaluate true. A pass records the scope of each predicate.

| Gate | Decisive conditions | Outcome and limit |
|---|---|---|
| G1 | Zero quality flags, delta chi-square at least 500, normalized dz below 0.001, break at least 1.4 and Ca H at most -3 | Pass. Independent absorption support. |
| G2 | Both RR and direct 5007 at least 5, separation at least 3000 km/s, A [O II] and Hbeta at least 3, at least one RR B companion at 3 and applicable ratio tests within 3 | Pass. B meets the formal companion requirement. A 4959 is exempt. |
| G3 | Both peaks at least 2 on five nights, at least 4 in each month, omission minima at least 5, at least 12 B positives | Pass. Both have 14 positives. |
| G4 | eBOSS B 5007 at least 3 | Pass at a particular wavelength. |
| G5 | Relevant sky maxima exceeded, 747 healthy with absolute scores below 2.5 | Pass. The rejected side remains unconstrained. |
| G6 | Relevant galaxy maxima exceeded, RR/FS scaled principal scores at least 5, zero dual shifted hits | Pass for fixed controls. |
| G7 | E1 lensing, null benchmark, unresolved ground images, no verified high-resolution space image, accepted receipt subset and zero recorded hits | Pass on these bytes. Sections 6.3 and 6.4 limit its use on changed evidence. |

### 7.2 Scientific counterfactuals and five outcomes

Beyond the built-ins I performed 20 separate generator experiments on fresh copies with `-B -W error::RuntimeWarning reproduce_all.py --no-plots`. These partial builds test science and policy only. I verified the generated claim's presence in REPORT, status and count propagation, gate agreement between generated files, E1 lensing, explicit null benchmark and false publication flag. I invoked V's standalone policy with the data directory and `root_dir` so the CSV and REPORT checks ran. All 20 generated successfully. Three generated records were rejected by their own verifier. They are identified below.

| R1 change | Independent result | Status |
|---|---|---|
| Replace B [O II], Hbeta and 4959 within 24 Angstrom by the model in the coadd, cframes and eBOSS, matching the FS baseline | B [O II] and Hbeta 0.00, B 5007 6.99, G2 false. `B . E1 . [OBJ]`, `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE`. A second nonzero weak case at 0.55 and 1.08 also downgraded. | Fixed |
| Add a B Hbeta Gaussian of peak 0.34 and sigma 1.70 Angstrom to the coadd | RR Hbeta 12.52, `system_b_passes_3line_conservative_cut` changed to true. The claim now reports satisfaction of the cut. A/E2 retained. | Fixed for the stated predicate |
| Add peak 0.60 and sigma 1.16 Angstrom at contaminated A 4959 | Discrepancy 1.84 to 5.81, `veto_applied = false`, G2 true and A/E2 retained. | Veto fixed, narrative still wrong |
| Change only `rr_zwarn` from 0 to 1 | G1 alone false, principal peaks preserved. `C . E1 . [OBJ]`, `FOREGROUND_QUALITY_INDETERMINATE`. | Fixed |

All four yielded `POLICY_OK`. The B conservative flag means RR/FS empirical thresholds 3, 3, 5 plus unscaled FS and direct Hbeta at least 3. It does not impose all matched-method cuts on every transition. In the boosted case Direct/Direct B [O II] still falls below 3. Use the exact predicate in prose. In the contaminated case R 1901 still asserts both ratios agree while printing A at 5.81 sigma and storing `consistent_within_3sig = false`. An exempt measurement can disagree. R 1901 also embeds the Hbeta rival scores as literals.

The other branches were exercised. An isolated G7 failure in Section 6 gives `B . E1 . [OBJ]`, `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED`. Removing B 5007 in the coadd gives `C . E1 . [NULL]`, `NO_DUAL_BACKGROUND_EMISSION_DETECTED`. The clean A/E2 result completes the five outcomes. Covering each branch leaves the intersections below untested by the built-ins.

### 7.3 Blocking inconsistencies in scientific decisions

R 1541-1550 defines dual principal peaks separately from the A companion requirement. V 1570-1574 folds the A companions into its dual-peak flag. R 1628-1637 requires passed ratio vetoes for the unidentified branch. V 1634-1648 omits them there. V 1608-1615 also omits R 1591-1598's high-resolution condition. The following mutations produced reachable disagreements.

| New test on a fresh copy | Result generated by R | V result |
|---|---|---|
| Set A Hbeta coadd and FS window to the RR model within 24 Angstrom, then set `rr_zwarn = 1` | Foreground indeterminate with dual 8.13 and 6.99 peaks | Rejects and demands NULL |
| Replace the three B companion windows in the coadd as above, then add a Gaussian peak 0.60, sigma 1.16 Angstrom at B 4959 | Active veto fails at 9.17 sigma. R returns NULL. | Rejects and demands repeated unidentified feature |
| Set `space_imaging_coverage.verified_high_res_space_image = true` in the receipt | G7 false, B/E1, as the E1 narrative needs review | Rejects the generated gate map, deriving G7 true |

Agreement can also give the wrong physical explanation. Removing only A Hbeta leaves both principal S/N values at 8.13 and 6.99 and only G2 false. R and V accept NULL and a sentence denying significant dual 5007 emission while reporting both significant values. Boosting only B 4959 to a 10.55 sigma ratio discrepancy yields the same false negative. Either experiment can weaken the transition assignment without eliminating the detected peaks.

In a deliberate cross-product inconsistency test I kept the coadd B peak, removed the coadd B companions and replaced B 5007 in the cframes and eBOSS with the models. G3 and G4 both failed, the SDSS score was zero and the accepted label still said repeated. This fault injection checks the inference rule. It is not a proposed physical spectrum.

Define a decision table that separates presence of peaks, recurrence, foreground quality, transition consistency, external support and disclosure. Permit NULL only when its measurement statement is true. Check all combinations independently and reconcile the prose as well as the tuple. Avoid describing a prior-art problem as a loss of instrumental evidence.

### 7.4 Built-in test coverage and real CLI staging

Both outer runs passed the following tests. I checked the case definitions and V 2595-2610. Each C case starts a real subprocess and requires rc 2, empty stdout, `VERIFY_FAIL:` and the expected diagnostic substring. This guards against claiming a later generic failure as an early rejection.

| Cases | What was exercised |
|---|---|
| T1 to T4 | Zero background, single-night spike, SDSS removed and sky artifact |
| T5 to T7 | Rollback, recovery and partial marker |
| T8 to T10 | Lensing and benchmark guard, strict types including NumPy, Markdown and HTML |
| T11 to T15 | B single line, stronger Hbeta, A 4959 contamination, failed foreground, synthetic VAC hit |
| C1 to C5 | No arguments, missing pin, conflicting modes, duplicate pin, wrong pin |
| C6 to C9 | Rogue file, cache, extra directory, partial marker |
| C10 to C15 | Raw dash, duplicate key, NaN, forbidden network import, warning suppression, verdict twins disagree |
| C16 to C19 | Gate, lensing, summary deletion and flux identity |
| C20 to C24 | Wrong Table 1 and Table 2 cells, fence, comment and U+2028 |
| C25 to C28 | External hard link, root junction, Unicode long-s directory, forged extra payload |
| C29 to C32 | Overflow, null night record, stale VAC hit, unclosed HTML comment |

All **31 independent targeted CLI tests** below rejected invalid inputs at the expected stage with rc 2, 0 B stdout and no traceback. I used `--check-manifest` for the six filesystem tests and `--all` for the others. Where changed bytes had to reach policy, I used test-only pins and renewed siblings, except for the deliberately stale sibling.

| Intended stage | Actual rejection |
|---|---|
| Lexical path, V 57 and 319-339, 435-436 | Bundle-root junction and a distinct ancestor junction rejected while the lexical path was still available. |
| File and directory custody | External hard link to README and separately to the manifest each gave link count 2. `"output" + chr(0x017F)` beside `outputs` failed literal closure. A newly hashed `extra.txt` under its own pin failed the fixed 23-file set. |
| JSON hygiene | `1e999`, NaN, positive and negative Infinity, integer 1000000000001, duplicate key and both forbidden escaped dash values failed parsing or decoded-string checks. |
| Sealed scientific policy | Repeated EXPID 75102, `per_night[0] = null`, missing verdict `benchmark_beaten` in both copies, `z_bg2_b = 0.796081` and matched SDSS galaxy count -1 failed. The null row now reports `per_night row must be dict` cleanly. |
| CSV | `NaN` in the B 5007 RR flux cell failed the row comparison. |
| Provenance and Gate V0 | Stale sibling failed first. Rebound positive, failed HTTP and incomplete VAC records with stale metrics failed at Gate V0. |
| REPORT grammar | `<!--`, `<!-->`, `text <div hidden>`, `> ~~~`, unordered list plus three backticks, `1. ~~~` and U+202E failed before replay. The malformed five-character opener returned in about 0.3 s. |

The old unclosed comment, hidden-parent and false galaxy-maximum cases no longer need a cold mismatch for rejection. The following standalone findings distinguish the residual gaps from failures of the external pin.

### 7.5 Strict types, summaries and tables

**The promised exact 44-key schema does not exist in this release.** `len(EXPECTED_SUMMARY_KEYS) = len(metrics["summary"]) = 45`, with equal key sets. V 130-176 is authoritative for implementation. README section 3 and V's 44-key comments at 23, 1185 and 1652 disagree with the data and code. Relative to R1's 40 keys the five additions are `system_b_passes_3line_conservative_cut`, `system_b_has_companion_ge_3sig`, `gate_v0_total_prior_art_hits`, `gate_v0_failed_or_incomplete_checks` and `gate_v0_ads_refresh_required`. I recommend documenting the 45 real keys and generating the count from the schema. Deleting any one is rejected today.

Using independent deep copies and clean baseline checks at both ends, I obtained the following results.

* **135/135 rejections** for deleting each summary field, assigning a wrong type and assigning a materially wrong value, plus rejection of an extra key. **21/21** for flipping each gate in the verdict, metrics or both while correcting the pass counts. Displayed `z_bg2_b` rejects 0.796081 and a +2e-12 perturbation, and accepts +5e-13. V uses absolute 1e-12 tolerance for these canonical rounded values. Some raw fields intentionally have other tolerances, e.g. 1e-6 for raw velocity, where +5e-7 passed, and 1e-9 for raw flux ratio.
* All 17 scalar challenges at the night-count field failed. These included `np.timedelta64(5,"ns")` and `np.timedelta64(5,"D")`, `np.datetime64`, zero-dimensional, one-element and multi-element arrays, NumPy integer, float and boolean scalars, native true, numeric string, float 5.0, both signs of 1000000000001, NaN and both infinities. Non-string object keys in metrics and verdict were rejected. A nested duplicate with an escaped equivalent key, a forbidden dash in a decoded key, overflow and out-of-bound integers failed. The boundary -1000000000000 parsed. Integer bounds, duplicate rejection and type constraints are additional package rules on top of JSON syntax.
* **41/41 targeted policy regressions rejected** including the R1 missing schema, identity and null fields, numeric schema, boolean revision, false-as-zero publication or empirical flags, lensing inflation and benchmark changes, falsified claim, noninteger flag, string center, string or boolean control maximum, positive Ca H flux with negative score, usable SDSS with zero pixels, nonboolean usability, 747 status 512, duplicate exposure, boolean or repeated date, null night, negative count, stale radius, wrong z digit, false flux tension and CDS state, stale wavelength, combined, exposure and monthly S/N, and wrong 747 raw flux. Also rejected the paired table variants for a duplicate date, displayed B center 8888.00 and combined B score 66.99. An altered B galaxy maximum with an unchanged display failed at its control check.
* CSV mutations failed **104/104 data cells and 13/13 header cells**, including numeric NaN and corruption of deliberately empty fields. With `root_dir` supplied but the CSV removed, the standalone routine returned `POLICY_OK` because V 1723-1728 conditionally skips an absent file. The pinned manifest requires it. Require it in standalone document mode as well.

### 7.6 Standalone false accepts still material to R1

Each row below passed `validate_verdict_and_metrics_policy` unchanged, with the original data directory or an identical copy and the proposed documents. Each example is an independent change unless paired explicitly. This test asks for consistency among decision inputs. It does not require the policy function to refit a spectrum.

| Invariant | Accepted counterexample | Missing check |
|---|---|---|
| Strict decision types | `fiber_747_status_unique = [false]` or `[0.0]`. Gate V0 summary `total_prior_art_hits = false` or `receipts_valid = 1`. | V 1516 and 1181-1183 compare lists or dictionaries using Python equality, which equates false with 0 and true with 1. Compare exact types recursively. |
| Independent observing clock | Reverse `per_exposure`, give the first row the final row's MJD, or set first duration to 999999 s. | V 1280-1387 orders the five groups and reconciles sets of triples. It never establishes exposure chronology or sums from the independent clock. |
| Actual identity and dates | Replace 75102 with 90000 in both membership lists. Separately change the first UTC date to 2021-02-08 in the night, exposure and Table 2 while leaving MJD fixed. | Join to master exposure records and compute dates from MJD. This recreates the original one-day error under internally agreeing labels. |
| Monthly partition | Replace February/March counts 6 and 8 with 1 and 13. | A total of 14 does not prove split membership. Derive dates, counts and times from the same IDs. |
| Target and line identity | Verdict RA 0 or Dec 120. Separately change metrics TARGETID and its foreground table cell to `39632960101548000`. Replace B [O II] raw and display center, CSV and table with 6888.88 while retaining z_B. | Bind all target records, declination range and the wavelength of every companion to its rest value and shared redshift. V 1555-1557 derives z from 5007 alone. |
| Other mirrors and auxiliary scope | Negative `sdss_err_raw` in the tension block, -1 shifts excluding aliases, 747 displayed A flux 100, rival z 8.5, or missing rival or imaging section. | Validate decision-bearing claims and define what is only byte-bound. The auxiliary examples do not imply that V promises an independent image fit. |

In three live CLI rechecks I set the first MJD to 59283.16082856, substituted `[false]` for the status, or appended a bold E4 assertion. Standalone preflight passed. With their own test pins these failed only at **cold 1** on the metrics, metrics and REPORT respectively, rc 2 and 0 B stdout. The original pin rejected all three before replay. A cold comparison limits distribution of altered generated files. It cannot replace the promised independent preflight.

### 7.7 Rendered visibility and report grammar

I rendered the complete document with Python-Markdown 3.10 tables and separately with Marked 17.0.5 in GFM mode, then parsed each HTML tree with html5lib. I compared visible cell text, dimensions, code containers and hidden ancestors. Both gave **five visible tables, 213 matching cells**, with dimensions including headers 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2. There were no hidden table ancestors or fenced code blocks in the original. V 987-1004 used Python-Markdown here. Its optional cmarkgfm was absent. These local parser results do not assert behavior of a hosted service.

In 56 clean and modified render cases plus focused repeats, the named R1 failures were closed. Standalone checks rejected wrong cells in each of the five tables, CR, tab, C1, U+2028, truncation, ordinary and indented fences, quote and basic list fences, a balanced comment around a table or the claim, malformed and unclosed comment openers before either target section, hidden div parents, U+202E, changing G1 and replacing the mandatory lensing caveat.

**A fresh visibility counterexample remains.** Insert a line containing only the six characters `<style`, with no closing angle bracket, then a blank line immediately before `## 3.`. Repeat separately before `## 4.`. V 74's same-line tag regex misses both. The policy returns `POLICY_OK` and Python-Markdown yields five tables. Marked treats the remaining suffix as a raw block and yields **one or two tables** respectively. The same differential occurred for `<?incomplete` and `<![CDATA[`. For the first style example the test-only manifest pin was `96277b0cf24274a2477186f89ce4e8e694628c46eda5b6d52948c8dc42e85068`. The real CLI under that pin failed only at the cold-1 REPORT byte mismatch, rc 2 and empty stdout.

V 72 also permits `1) ~~~` and `- > ~~~`. Marked produced code blocks in these cases without losing the five tables. Appending a contradictory bold E4 claim or deleting the entire controls section passed too. Membership of selected sentences cannot ensure an exact document. Restrict permitted blocks and text, disallow raw-block starts even when incomplete, require the intended renderer profile, check parsed visibility and test parser disagreement. A render timeout would bound future malformed inputs.

### 7.8 Transaction tests

I placed distinct prior content in all nine output paths, induced a transactional fault after three replacements and recovered 9/9 original byte strings. I then staged an interrupted journal, backups and changed outputs and invalidated a scratch NPZ so new generation could not mask the recovery. Again 9/9 prior files were restored before the expected failure. Both induced generator failures returned 1 and left no journal or transaction directories. The verifier's clean rc 2 interface is a separate matter. These observations establish the tested recovery paths without a guarantee of concurrent atomic visibility or power-loss durability.

## 8. Native visual review of all four sealed figures

I inspected the entire four rasters at 1:1 in 34 overlapping native-pixel views, 12 + 8 + 8 + 6, with 12-pixel overlaps and decoded pixel equality against the originals. I also captured plot artists, data limits, error segments, histogram integrals, circle coordinates and rendered bounds from a separate instrumented render. All four instrumented PNG files were **byte-identical to the sealed images**. Each pHYs record gives 11811 pixels per metre on both axes, 299.9994 dpi. No main title or external axis label was cut at a canvas edge.

### Figure 1. DESI and SDSS overview, 4050 x 2910

The five-entry shared bottom legend is visible below the zooms, roughly x 689 to 3563, y 2799 to 2858 in top-origin pixels. The foreground Ca II K, Ca II H and G-band labels have legible leaders. The eBOSS steps use separate contiguous segments, error bars and shaded gaps. In B the plotted trace breaks from -7.480 to -1.269 and +4.945 to +11.165 Angstrom relative to the center. The R1 false blue plateau is gone.

All 50 DESI sample centers per zoom and their vertical errors fit the y ranges, as do the 13 in-window eBOSS samples in each 5007 comparison. B 4959 now includes the -1.1517 lower excursion with a floor of -1.232. B 5007 reaches -0.8339 with a floor of -0.867. A 4959 reaches -0.673 with a floor of -0.753. A minor overlap remains at A 4959, where the badge covers the upper end of an off-center error at offset -8.214 Angstrom. This is separate from axis clipping and affects an excluded diagnostic. Move the badge clear of that error.

### Figure 2. Persistence and splits, 3960 x 2460

Panel A pairs the correct independent UTC date, NIGHT and count in every group. The panel B title reads “No single exposure drives either peak”. The upper-left legend clears all 14 points and their errors for both systems. Exposure 14 B has 0.450522 +/- 0.759772, extending from -0.309250 to +1.210293, at x about 3800 and y 825 to 990. The legend ends at x 2828 and y 460. Panel D supplies the integrated flux units 10^-17 erg s^-1 cm^-2 and the tension.

R 2241 formats raw leave-one-out minima once at three places, yielding 7.532 and 6.356. Both are slightly below the actual values in Section 3.2 and support the README lower bounds. The literal words “Exact” in Figure 2C and “Unrounded” in REPORT are imprecise. The figures are rounded from raw inputs. R 2225-2233 also uses two-place split values before formatting to one place. March B [O II] becomes 1.849213 to 1.85 to 1.9, where direct one-place rounding gives 1.8. Use raw split values. No threshold decision changes.

### Figure 3. Forensic controls, 3960 x 2400

Panel A integrates to 100 DESI galaxies and 62 sky fibers. Panel B includes all four distributions with totals 100, 62, 156 and **91 SDSS sky fibers**, the last as a dashed step. The corresponding peak markers and legend are readable. Panel C correctly labels three sigma as the companion-line threshold and explicitly gives 5007 at five. The sealed B Hbeta callout agrees with 2.75 MAD and 2.28 direct. Panel D contains all 212 shifts and distinguishes the 6.99 target from the 2.89 maximum control. The R1 omissions are corrected.

I additionally rendered the strengthened Hbeta case from Section 7.2. The synthetic figure exposed a remaining annotation defect at R 2365-2378. Its text object still says `B Hbeta < 3s` with 10.40 MAD / 11.49 direct. In the actual raster that annotation disappears because its anchor is outside the axes. The fixed 11.2 ceiling clips the 12.52 formal and 11.49 direct bars behind the legend. This finding applies to the counterfactual only. Derive the inequality and limits from the same raw measurements.

### Figure 4. Imaging, SIS scales and benchmarks, 4140 x 2430

* All four frozen imaging grids agree on CRVAL, one-based **CRPIX = 64.5** on each axis, zero-based **63.5**, and CD diagonal -0.262 and +0.262 arcsec/pixel. R 2420-2444 now slices `[44:84, 44:84]`. Pixel centers 44 to 83 have edges 43.5 and 83.5, exactly 40 by 40 samples. Rendered extent is [+5.24, -5.24, -5.24, +5.24] arcsec with lower origin. Projected RA increases left and Dec up. The former half-pixel translation, compression and sign error are gone for these grids.
* The DESI nominal offset in east and north is (+0.00000095, -0.00001452) arcsec. The white 1.5 arcsec diameter and colored **schematic** 0.2470 and 0.2906 arcsec radii in A have that center. In B the black dashed **0.75 arcsec radius** aperture has the same center, while the blue dotted **1.5 arcsec radius** search is centered on the r fit at (-0.02467, -0.01832) arcsec. Panel C's cyan eBOSS radius is 1.0 arcsec at the plug offset (-0.04993, -0.00767), west of the reference. These are nominal placements on the supplied WCS.
* The B note says “no resolved arcs identified”. Both B and C show complete `Flux (nmgy/px)` colorbar labels. The rendered text boxes span x 2731.5 to 2762.5 and 3980.7 to 4011.7, both y 551.9 to 791.6, leaving over 128 pixels to the right of the last label.
* Panel D correctly displays **0.0435"** from the unrounded difference. The five labels in E are separable. The candidate star is clearly distinguished from the resolved benchmarks and labeled with zero confirmed lensed planes, E1 and no benchmark beaten. The close spacing of the schematic rings is physically consistent with the assumed model.

## 9. Required changes and disposition

### 9.1 Scientific rules and counterfactuals, partial closure

Keep the four R1 corrections, the formal versus matched-method distinctions, single-window rival, 3.57x flux tension and E1 ceiling. Make R and V implement an explicitly tested decision table, including combinations of foreground, companion, ratio, persistence and imaging failures. Reserve absence-of-emission language for an actual absence of measured peaks. Test regenerated claims, narrative and plots on changed data. Use comparable estimators for the blue rival across coadd and subsets.

### 9.2 Gate V0, partial closure and blocking false clearance

The named VAC regressions, escaped dashes, ADS field, SDSS applicability and SkyDex scope are corrected. Cover every claimed query and inventory, reject contradictory service states and missing target fields, and distinguish failed checks from genuine zero matches. Include the OpenAlex 503 and ADS 401 contradiction in regression tests. Reconcile all summaries and remove the unsupported Euclid footprint inference. Keep CDS and ADS priority open.

### 9.3 Preflight, partial closure

Retain the external pin and separate cold comparisons. State the real summary count. Enforce exact gate operand types, exposure joins and UTC conversion, companion wavelength identity, a mandatory CSV in document mode and a complete visible report grammar. Test each failure at its intended stage. Compare all 24 names and byte streams again after each cold build if that is the intended postcondition. Include a distinct test for changed non-generated files.

### 9.4 Presentation and resealing, major corrections verified

Keep the repaired UTC labels, segmented eBOSS curves, legend locations, units, SDSS sky counts, aligned image coordinates and four-place separation. Resolve the residual badge, rounding and changed-input plot issues. Preserve both existing revisions. Issue any corrections as a new revision with an independent external digest. Repeat the two drained outer jobs, direct byte comparisons, positive and negative receipt tests, combined decision tests and native visual inspection.

### 9.5 Decisive follow-up remains external

Obtain independent spatially resolved spectra covering 6596 to 6601, 6694 to 6699, 8606, 8734, 8779, 8863, 8909 and 8988 to 8997 Angstrom. Require consistent spatial and velocity patterns within each proposed system, resolve the blue wing and measure companion ratios. Forward-model both apertures with seeing, centering and sky residuals. Use space or adaptive-optics imaging, lens-light and PSF modeling, multiple-image correspondence and source reconstruction to compare a lens with a chance projection. Confirmation of two source redshifts alone would not demonstrate strong lensing.

**Final decision.** The sealed candidate merits A . E2 . [OBJ] and continued study. The changes above address reproducible defects in release validation. The measured spectral features survive this audit. Certification is withheld, with gravitational lensing strictly E1, `benchmark_beaten = null` and `published_or_pushed = false`.

VERDICT: ASTRA_NEEDS_FIX
