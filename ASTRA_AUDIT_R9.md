A . E2 . [OBJ]

# ASTRA_R9 independent P2 referee report for WISEA J081452.91+340029.1

28 December 2026 | Revision 9 | `schema_version = "1.0"` | DESI TARGETID `39632960101548185` | SDSS eBOSS `9358-57749-0405` | RA 123.72049673 deg, Dec +34.00803513 deg

## 1. Decision and scope

**I retain the scientific grade and withhold P2 certification.** All nine seals, both outer jobs and every named R8 regression pass. One substantive condition remains open. A complete VOTable can clear CDS using a status attached only to metadata while its primary result has no query status. Both programs accept it. Section 4.3 gives the reproducer and its effect on the research decision. A separate rounding issue limits the literal display bounds in section 6.4.

The actual sealed data support `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`, **7/7**, on the stated rules. Two recurring features warrant follow-up. The transition at 8995 Angstrom is ambiguous. **Gravitational lensing stays strictly E1**, with zero confirmed lensed planes, `benchmark_beaten = null` and `published_or_pushed = false`. The frozen outage is disclosed correctly. CDS SIMBAD/VizieR and authenticated NASA ADS remain open for priority. My synthetic recovery tests provide no evidence of an actual catalog match.

| R8 condition | R9 assessment | Evidence here |
|---|---|---|
| 4.3 XML collisions, declarations, entities and boundaries | Named examples closed. A misplaced status still clears a result without one. | 4.1-4.3 |
| 4.4 Contradictory free text | Named contradictions rejected, four benign messages retained | 4.2 |
| 4.5 Propagation to G7, class and follow-up | Old failures closed. New XML cases propagate to false clearance. | 4.2-4.3 |
| 4.6 Work identity and historical arXiv bounds | Pass as a syntax and identity check | 4.4 |
| 5.3 Equality and strict ordering | Pass on regenerated and serialized boundary cases | 5.2 |
| 6.3 Preflight and unpaired controls | All isolated changes rejected, raw bounds enforced | 6.3-6.4 |
| 7.1 Leave uncertain results open | **Open** for missing primary status and nonliteral tokens | 4.3, 7 |
| 7.2 Match comparison language to the predicate | Pass on all challenged comparisons | 5.2 |
| 7.3 Describe coverage exactly | Inventory and history pass. Qualify or enforce display bounds. | 2.3, 4.4, 6.2-6.4 |

I evaluated custody against the nine supplied pins and policy against independently specified outcomes on disposable copies. A fixed pin protects a particular release. A recovery rule must also reach the right decision on a changed receipt. Identical implementations can agree on the wrong answer. My exhaustive claims are limited to the enumerated finite domains.

## 2. Level 1. Release custody

### 2.1 Inventory and acquisition

I read the [preceding audit](ASTRA_R8_J0814_TRIPLE_Z_AUDIT.md), the [README](bundle_p2_j0814_triple_z_v9/README.md), [science report](bundle_p2_j0814_triple_z_v9/REPORT.md), [Gate V0 report](bundle_p2_j0814_triple_z_v9/GATE_V0_REPORT.md), [red-team audit](bundle_p2_j0814_triple_z_v9/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v9/VERDICT.json), [generator R](bundle_p2_j0814_triple_z_v9/reproduce_all.py) and [verifier V](bundle_p2_j0814_triple_z_v9/verify_offline.py). All R and V line references below use the pinned Revision 9 files. I compared the changes with Revision 8 and used the [numerical products](bundle_p2_j0814_triple_z_v9/outputs/verified_metrics.json) as test results, never as the input spectra for my independent fits.

I walked each release without following links. I checked the lexical ancestors, regular file type, one link per file, absence of reparse points, the literal ASCII directory list `data`, `figures`, `outputs`, and the same 23 allowed payload names. Recomputing each SHA-256, sorting by path and writing two spaces between digest and path with LF endings in memory reproduced each manifest byte for byte. The two verdicts agree in each tree. No cache directories or other files were present.

| Revision | Files | Total bytes | Verified external SHA-256 of SHA256SUMS.txt |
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

Revision 9 is below 40,000,000 B. I found zero U+2013 or U+2014 in the raw bytes of the 14 UTF-8 files and four PNGs, and zero after decoding text, JSON keys and strings, and PNG text metadata. I verified the containers and decoded the rasters separately from V's text checks. All **6/6 JSONs** passed a duplicate-aware, finite-number parse. [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-4) defines the grammar. Rejecting duplicate names, large integers, nonfinite conversion results and the two dash characters adds project constraints.

Exactly **14/14 required files** are byte-identical across R8 and R9, comprising all nine frozen inputs, [line_measurements.csv](bundle_p2_j0814_triple_z_v9/outputs/line_measurements.csv) (`d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`) and all four PNGs. The four images in order were 4050 x 2910, 3960 x 2460, 3960 x 2400 and 4140 x 2430 pixels at 299.9994 dpi. Their digest prefixes are `f892114e976df9c4`, `d71b9d8da146e211`, `b4d9a9c8f4920646` and `c71847c329837314`. The only changed line of the generated REPORT is line 38.

I checked [acquisition_provenance.json](bundle_p2_j0814_triple_z_v9/data/acquisition_provenance.json) independently. All eight sibling lengths and hashes match. I reconstructed the 28 arm and exposure URLs from the 14 NIGHT and eight-digit EXPID pairs, plus the two iron healpix files, FastSpecFit v4.0, SPARCL, the three DR17 spectra products and four cutouts. **39/39** HTTPS URLs match exactly including the queries, with 39 unique names, URLs and lowercase full-length hexadecimal hashes. The recorded upstream streams total 2,291,133,405 B. This authenticates the receipts and compact files. I did not download those streams or repeat the live priority search. Standards and comparison papers were consulted separately from the offline runs.

### 2.2 Independent Win32 measurements

I used a 64-bit PowerShell and C# harness. A preliminary exit-2 process returned distinct five-byte stdout and stderr records as expected. I created a new unnamed Job Object per run. Each process started with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004). I verified assignment and a single active member before resuming the thread. After polling [basic accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) with 10 ms sleeps until `ActiveProcesses == 0`, I waited on the parent, checked zero again and read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the 144-byte extended structure at offset 136. I recorded raw output file sizes. The cap is 419,430,400 B.

Each run had its own working tree, temporary directory and Matplotlib cache. I disabled user-site packages and bytecode output, set OpenBLAS, OMP, MKL and NumExpr to one thread, and directed HTTP, HTTPS and ALL proxies to loopback port 9. These are offline precautions. They provide no OS-level packet isolation. Only one top-level Python task ran at a time. V itself starts and waits for its required children. Each outer job drained before the next launch.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin 473cf5fd08ef11d3b804ef859687626507bd772082200b9d8695d835ccb62842
```

The host was Windows 10 x64 build 19045 with Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 and Matplotlib 3.10.8. All times are UTC on 28 December 2026. The Processes column gives the kernel total, maximum sampled active count and final active count, including helpers.

| Run | PID | Start to end | Seconds | Polls | Processes | rc | stdout / stderr B | Peak B | MiB | Margin B |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| Verify 1 | 47484 | 10:34:18.607 to 10:47:43.870 | 805.261 | 48,548 | 215 / 4 / 0 | 0 | 1,606 / 0 | 402,001,920 | 383.378906 | 17,428,480 |
| Verify 2 | 25076 | 10:47:45.137 to 10:58:44.789 | 659.650 | 40,159 | 215 / 4 / 0 | 0 | 1,606 / 0 | 401,227,776 | 382.640625 | 18,202,624 |
| Direct 1 | 14280 | 10:58:45.336 to 10:59:01.034 | 15.696 | 993 | 2 / 2 / 0 | 0 | 130 / 0 | 362,917,888 | 346.105469 | 56,512,512 |
| Direct 2 | 45012 | 10:59:01.631 to 10:59:17.057 | 15.421 | 989 | 2 / 2 / 0 | 0 | 130 / 0 | 363,237,376 | 346.410156 | 56,193,024 |

**Both required outer jobs pass.** The smaller measured headroom was 16.621094 MiB. This bound is a host measurement. V 3854-3890 isolates hygiene and document policy, and V 3891-3930 deletes all nine generated products and checks the whole tree after each rebuild. The internal peaks alone would understate job usage.

| Outer run | Internal cold 1 MiB / s | Internal cold 2 MiB / s | T1-T19 | C1-C72 | stdout SHA-256 prefix |
|---|---|---|---|---|---|
| 1 | 340.895 / 20.50 | 340.188 / 18.98 | 19/19 | 72/72 | `a7d8fec32c37209d` |
| 2 | 339.660 / 25.93 | 340.617 / 20.82 | 19/19 | 72/72 | `d3f11d215246004a` |

Both streams ended in `ALL_CHECKS_PASSED`. All four internal builds passed 24/24 closure, rc 0 and zero stderr. I also ran `reproduce_all.py` twice with the same warning switches starting from 15 retained files each time. I compared the actual bytes of both verifier trees and both direct builds to the sealed original, including retained files, manifest, both verdicts and all raster bytes. **Sealed == Cold 1 == Cold 2 on 24/24 paths.** Both direct stdout hashes begin `fbfc7dea102eef0c`.

### 2.3 Adversarial custody controls

On a scratch copy I tested each of the 24 files three ways, appending one byte, removing the file or introducing a second hard link. Both `check_manifest` and `_verify_post_replay_24_closure` rejected **72/72** broken states, plus an extra directory, a cache and a literal `output\u017f` with a long s that folds to `outputs`. Both accepted the restored control. V 502-521 walks lexical parents using `abspath` without resolving the junction. Root and ancestor junctions failed at that check. Twelve malformed pin strings including uppercase, wrong length, non-ASCII, whitespace and terminal LF failed the format test at V 638-642. These are static filesystem tests. They do not prove safety against a concurrent writer.

V 821-912 rejected **251/251** separate receipt mutations. I tested both sibling fields on every row, then a terminal digest LF, changed URL, changed filename, duplicate row, duplicate URL and duplicate digest on every upstream row, plus swapped SDSS URLs. A fresh unique, syntactically valid placeholder digest can pass V's receipt check in isolation. The original pin rejects the changed bytes. This is the intended boundary between syntax and custody.

I checked the pin path from V 5372 and 5382 through `HEX64_RE.fullmatch` at V 639. The expression is `\A[0-9a-f]{64}\Z`. The caller passes the original argument without normalization.

| Required group | What ran successfully in each outer job |
|---|---|
| T1-T4 | Null emission, single night, zero SDSS, sky artifact |
| T5-T8 | Rollback, crash recovery, partial marker, lens benchmark |
| T9-T12 | Types, clocks, CSV, NPZ, rendered Markdown, loss of B companion support, stronger Hbeta |
| T13-T16 | Contaminated A 4959, foreground failure, VAC hit, 24-file closure |
| T17-T19 | Decision branches, Gate V0 allowlist, separation, methods, master, JSON, fibers, integer inventory, comparison prose |
| C1-C15 | CLI, pin, extra entries, partial build, text, JSON, AST and verdict parity |
| C16-C30 | Matched test pins with false gates, lens grade, measurements or documents, filesystem aliases, overflow and null rows |
| C31-C47 | Catalogs, stale claims, role binding, metadata and physical joins, render injection, receipt identity, URL and digest edits |
| C48-C59 | Identity, WCS, Dn4000, jackknife, 745, pin syntax, HTTP 405 and duplicates |

I checked the 72 ordered case identifiers and nonempty diagnostic expectations in the parsed source. V 5094-5109 requires rc 2, empty stdout, `VERIFY_FAIL:` and the expected diagnostic substring. C60-C67 cover decimal XML overflow, incomplete prose, legacy completeness, month 13, an empty OpenAlex topic sample, the 4959 weight copy, formal empirical S/N and a core weight of 10000. C68-C72 cover the first namespace order, singular prior-art match, encoded prefix, `astro-ph/0704001` and a negative B galaxy MAD. The opposite namespace order is in T18. V 4560-4578 uses **`--no-plots`** for its two CDS regenerations. V 4954-5044 uses two array regenerations and in-memory equality checks on B. The red-team description of "full regenerations" should be read as recomputing science and documents there. Those two T18 calls omit the figures.

## 3. Independent scientific assessment

### 3.1 What the spectra establish

The falsifiable claim is that the aperture on a passive foreground contains recurring peaks at 8863.47 and 8995.21 Angstrom, with weaker features at the proposed companion wavelengths and separate eBOSS support at 8995.21. Failure to recover the peaks with independent sky subtraction would undermine the detection. Spatial or velocity separation of a companion from its assigned principal would undermine the proposed redshift association.

I apply [Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md) to that pattern. It merits A as a quantified individual configuration that changes the choice of target and wavelengths for resolved follow-up. Complementary epochs, another instrument, controls, a live alternative explanation and deterministic reproduction support E2 for the limited candidate claim. The B identification is provisional. The more ambitious claim of two lensed source planes remains at E1. Another refit of these same data cannot confer E3.

I used all six NPZ archives with pickling disabled in a separate program importing neither R nor V. I held the [master](bundle_p2_j0814_triple_z_v9/data/j0814_master_meta.json) redshifts and widths fixed. I selected finite positive-weight samples within 24 Angstrom after masking, required nine, and multiplied the data and basis by the square root of the weight. I projected the unit-area profile off an orthonormal continuum basis obtained by QR. The projection of the whitened data on the residualized unit vector gives the signed S/N. The reciprocal residualized template norm gives the flux error. This independently checks R 1310-1349, which solves normal equations. The line widths combine instrumental and velocity widths in quadrature. I used 1 Angstrom for DESI and the local median dispersion times wavelength step for eBOSS. The [O II] template puts half the flux at each of 3727.092 and 3729.875 Angstrom. Errors are conditional on the template, diagonal weights and selected positions.

DESI and SDSS give foreground redshifts 0.6487198702 and 0.6490297318. Their normalized difference is 0.00018794, with zero warning fields, zero DESI coadd status and Redrock delta chi-square 1607.05. Inverse-variance averages of flux per unit frequency in the rest-frame 4000-4100 and 3850-3950 bands give Dn4000 of **1.749648 +/- 0.041208** and 1.943091 +/- 0.144701 respectively. The FastSpecFit catalog mirror is 1.759424. Fitting Ca II K, Ca II H and the G band with 260 km/s and a 60 Angstrom half-window gives DESI S/N -4.787, -8.236 and -5.645.

At A = 0.7697766241 and B = 0.7960820680 with intrinsic dispersions 20 and 49 km/s, `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. Flux units are 10^-17 erg s^-1 cm^-2. RR and FS denote Redrock and FastSpecFit subtraction. Direct uses the local continuum alone. The last four columns give formal S/N.

| Proposed line | Vacuum Angstrom | DESI RR flux +/- error | RR | FS | Direct | eBOSS |
|---|---:|---:|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.863 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.614 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.466 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.656 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.778 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.097 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.210 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

All **93 non-null** flux, error and S/N values agree with the stored raw values within 6.49e-13 in absolute value. The three eBOSS A 4959 entries are null. For `F5007 - 2.98 F4959` I get -1.844 and +0.965 combined formal sigma. Core/ring median inverse variance is 0.122484 and 0.919924 at the respective 4959 positions. The weak A 4959 weight and adjacent hardware problem justify its exclusion from both confirmation and decisive veto. Neither doublet has the precision to identify the source uniquely.

### 3.2 Persistence, method dependence and controls

The 14 NIGHT and EXPID pairs match fiber 746. MJD and the recorded UTC timestamps agree within 0.397 ms. The exposures sum to 14,226.945007 seconds. The distinct coadd metadata report 14,226.905273 seconds. Both display as 14,226.9. I inverse-variance stacked the valid cframe pixels and subtracted the interpolated foreground model. The last two columns refit the spectrum after omitting the entire group.

| DESI NIGHT | N | A 5007 | B 5007 | A without group | B without group |
|---|---:|---:|---:|---:|---:|
| 20210208 | 1 | 3.187 | 2.835 | 7.532 | 6.425 |
| 20210212 | 5 | 4.645 | 3.989 | 6.728 | 5.820 |
| 20210305 | 2 | 3.453 | 2.609 | 7.523 | 6.554 |
| 20210306 | 2 | 3.107 | 3.423 | 7.615 | 6.112 |
| 20210309 | 4 | 4.273 | 2.901 | 6.992 | 6.377 |

Both principal amplitudes are positive in 14/14 exposures. Removing one exposure gives minima 7.532369 for A without EXPID 75102 and 6.356126 for B without 79546. The groups share fiber, templates and selection.

| Control set | Usable | A 5007 maximum | B 5007 maximum |
|---|---:|---:|---:|
| DESI sky | 62 | 2.321 | 2.809 |
| DESI galaxies after FS | 100 | 2.277 | 3.870 |
| eBOSS sky | 91 of 92 | 1.597 | 1.656 |
| eBOSS galaxies | 156 of 158 | 3.328 | 2.837 |

I checked unique identifiers, target exclusions and disjoint eBOSS sets. My **56 raw control statistics** match within 8.30e-13, including all 12 new medians and four new MADs. Fiber 747 belongs to the sky set. Its adjacent-fiber check shares data with that control. I measure +0.656 and +0.368 at A and B. On 745, the unweighted peak above the background median divided by 1.4826 times its MAD gives 1.623 and 0.923, versus 4.390 at A 4959. The dead side cannot exclude leakage quantitatively.

Dividing by the larger of unity and the matched robust scatter gives principal RR/FS, FS/FS and Direct/Direct scores of **8.129 / 8.181 / 8.078** for A and **6.753 / 6.699 / 5.321** for B. RR/FS uses different subtractions on target and controls. The superiority statement is confined to DESI A and B 5007 and eBOSS B 5007 in their own control sets. For example, DESI B Hbeta has a galaxy control at 5.357, and eBOSS A fails to exceed its controls. B [O II] falls to 2.853 Direct/Direct. B Hbeta scores 2.748 / 2.367 / 1.674 after scaling. A Hbeta falls to 2.840 RR/FS. Both empirical three-line flags and B's conservative flag are false.

I shifted both redshifts together by k/1000 for integer 5 <= abs(k) <= 110 and refit the six transitions. I find **0/212** dual 3/3/5 hits and still zero relaxing B to either companion. There is one B-only three-line hit. The strongest weaker principal is 2.89016, or 2.42177 over the 200 shifts outside cross-plane aliases within 0.003. These dependent fixed-position trials omit the discovery search and full selection. They yield no calibrated survey-wide false-alarm probability.

### 3.3 Attempts to falsify the second identification

| RR line | February | March | Minimum S/N after one pixel removed | Removals below 3 |
|---|---:|---:|---:|---:|
| A [O II] | 6.285 | 6.330 | 7.276 | 0 |
| A Hbeta | 2.405 | 3.528 | 2.243 | 1 |
| A 5007 | 5.546 | 5.975 | 6.501 | 0 |
| B [O II] | 3.319 | 1.849 | 2.99970 | 1 |
| B Hbeta | 3.681 | 0.833 | 2.481 | 3 |
| B 5007 | 4.813 | 5.109 | 5.879 | 0 |

B's companions are concentrated in February. Omitting just 6699.2 Angstrom takes B [O II] below three. In a separate sensitivity test I kept each linear estimator and replaced the whitened noise correlation by `rho**abs(i-j)` using the original pixel indices. For unit estimator u the error multiplier is `sqrt(u^T C u)`. At rho 0.15, B [O II], Hbeta and 5007 score 3.199, 2.879 and 6.088. At 0.30 they give 2.780, 2.509 and 5.304. A still gives 6.974, 3.262 and 6.331 at 0.30. These correlations are hypothetical.

The **eBOSS flux is 4.751 +/- 1.204**, 3.56561 times DESI and 2.80509 combined formal sigma higher. The blue wing loses pixels at 8988.766, 8990.834 and 8992.907 Angstrom. A single sample at 8994.975736 carries 55.56 percent of the squared norm of the whitened estimator. Its removal alone takes the line below three in 1/17 omissions. The minimum is 2.682587 with the measured instrumental width 1.470285 Angstrom, and 2.682553 using the stored 1.470 as in R's jackknife. There is no independent basis here for deleting that pixel. Different aperture, centering, seeing, calibration and sky subtraction remain plausible contributors.

I varied the local continuum and half-window after selection.

| B 5007 RR S/N | 14 Angstrom | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear | 5.774 | 6.256 | 6.995 | 6.928 | 6.694 |
| Quadratic | 3.900 | 4.542 | 4.904 | 6.113 | 6.640 |

At 24 Angstrom the extra term changes chi-square from 87.273/57 to 81.196/56. The five-sigma robustness statement is conditional on the reported methods.

I held that window fixed and scanned offsets from -4 to +4 Angstrom by 0.1, velocities from 0 to 160 km/s by 10 and [O II] red/blue ratios 0.5, 1 and 1.5. The best free single has chi-square 81.681 at -2.6 Angstrom and 140 km/s. The best doublet has 73.948 at -3.7 Angstrom, 60 km/s and a grid-edge ratio of 1.5. At z = 1.41157524 it predicts **8988.163 and 8994.874 Angstrom**. The first is on the poorly sampled blue side and the second is only 0.102 Angstrom from the influential eBOSS pixel. An Hbeta assignment predicts [O II] and 5007 with measured S/N -2.40 and +1.61.

| Data | Fixed 5007 chi-square | Coadd-selected pair chi-square | Joint fit blue / red S/N |
|---|---:|---:|---:|
| DESI | 87.273 | 73.948 | 3.447 / 7.456 |
| February | 59.215 | 59.978 | 0.951 / 5.063 |
| March | 76.566 | 61.160 | 4.022 / 5.521 |
| eBOSS | 7.755 | 11.222 | 0.075 / 3.944 |

The first two columns refit one amplitude and linear background. The last frees both amplitudes. The coadd improvement occurs mainly in March, when the putative B companions weaken. Unequal search freedom and reuse of the coadd for selection preclude a significance claim from the difference. **The higher-redshift [O II] rival survives.**

### 3.4 Gravitational lensing stays E1

For flat LCDM with Omega_m 0.3 and H0 70 km/s/Mpc I used 48-point Gauss-Legendre integration. The efficiencies `1 - chi_l / chi_s` are 0.129344 and 0.152143. For a singular isothermal sphere they multiply `4 pi (sigma_v/c)**2` radians. Using the stellar dispersion 257.329 +/- 20.334 km/s as the isothermal value gives **0.247011 and 0.290552 arcsec**. The dispersion-only errors 0.039 and 0.046 arcsec are correlated. The difference is 0.043540 arcsec or 0.16618 Legacy pixels. The foreground mass profile and source positions remain assumptions.

I refit the central 20 x 20 samples of each image, solving brightness and background linearly for each trial Gaussian center and width. FWHM is 1.260, 1.508 and 1.405 arcsec for Legacy g/r/z and 1.248 arcsec for SDSS plane 3. These widths include galaxy structure. The SDSS receipt requests griz while the master labels a three-plane gri array, so the band label is provisional. Peak residuals inside 1.5 arcsec are 2.42, 3.27 and 2.43 in units of robust scatter at radii 4 to 12 arcsec. I see no convincing multiple images in [Figure 4](bundle_p2_j0814_triple_z_v9/figures/fig4_imaging_lensing_geometry_and_benchmarks.png). The rings there are schematic. R 2746 assigns the unresolved flag directly. Unlensed projection remains viable.

The [DESI single-fiber survey](https://arxiv.org/abs/2512.04275) illustrates spectroscopic candidate selection. Confirmed systems supply additional spatial evidence. I recomputed the far/near efficiency ratio for the first two source redshifts of each comparison using the same cosmology.

| System | Lens z | First two source z | Lensed planes | Ratio | Evidence |
|---|---:|---|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/abs/2104.12790) | 0.222 | 0.609, 2.035 | 3 | 1.388 | Ring-coincident emission and a third source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 1.528 | Arcs, counterimage and spectroscopy |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 1.060 | HST imaging, Keck spectra and model |
| [AGEL035346-170639](https://arxiv.org/html/2509.15012v1) | 0.617 | 1.460, 1.675 | 2 | 1.091 | Spectra and multi-plane reconstruction |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 1.176 | Aperture superposition |

Neither the small proposed delta z of 0.026305 nor the computed ratio measures a lensing configuration. No benchmark is beaten.

## 4. Gate V0 and recovered CDS evidence

### 4.1 Sealed state and finite service checks

The [frozen receipts](bundle_p2_j0814_triple_z_v9/data/gate_v0_live_receipts.json) are dated 2026-12-27T16:42:24Z. Both R and V reproduce the type-preserving saved summary including the issue list. The status is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`. There are zero recorded hits and zero failures under the declared exception. Both refresh flags are true. Neither the CDS outage nor the unauthenticated ADS 401 counts as a negative search.

The four official VACs report zero 15 arcsec matches across 7,981 rows before deduplication, and zero DESI TARGETID matches where applicable. Three Zenodo archives, nine paper scans, NED, API samples, the SkyDex index and a path inventory provide different kinds of evidence. A substring scan can miss aliases. A path inventory covers filenames. A zero-row Euclid Q1 cone cannot establish coverage. The foreground is cataloged. Priority stays open.

I compared the complete R/V return objects by sorted JSON serialization, preserving the distinction between false and zero. I assigned expectations independently. For each service I crossed its actual outage label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with HTTP 200, 401, 503 or 404 and all four input pairs of refresh and negative flags.

| Status | Allowed CDS HTTP / refresh / negative | Allowed ADS HTTP / refresh / negative |
|---|---|---|
| Actual outage | 503 or 404 / true / false | 401 / true / false |
| Recovered zero | 200 / false / true | 200 / false / true |
| Prior-art hit | 200 / false / false | 200 / false / false |

**48/48 CDS and 48/48 ADS** matched this matrix, four and three valid combinations. A valid hit still requires review. Both endpoints in a recovered record had explicit 200, null error, native integer counts and `OK`. I separately verified a valid two-service recovery. The following counts are pairs of evaluations, one in each implementation.

| Challenge | Observed |
|---|---|
| Each nonempty subset of eight mandatory endpoint keys absent | 255/255 invalid, refresh true |
| Each of SIMBAD and VizieR times http_status, error, hits, query_status, complete, truncated inserted singly in the real legacy outage | 12/12 invalid, positive counts retained |
| Bad or inconsistent structured HTTP, error, count, status or completeness fields | 24/24 invalid |
| Mixed outage with SIMBAD 200, null error and one hit | Invalid, one hit, CDS review required |
| HTTP codes 100-599 in HTTP, HTTP/1.1 and HTTP/2, in each endpoint separately | 3,000/3,000 as expected, only 200 cleared |
| HTTP/1.1 400-599 subset | 200/200 rejected per endpoint per program |

I also added one structured SIMBAD hit while retaining the zero label for each of the 56 main good and bad texts on both endpoints. All 112 cases surfaced a hit and kept review open. R 1133-1245 and V 1683-1795 distinguish invalid service evidence from positive hits. The allowlisted row count describes a response, so I did not equate 400 rows to 400 target matches.

### 4.2 R8 sections 4.3-4.5 and 7.1. Named regressions

R 120-165 and V 185 onward implement an anchored ASCII success grammar. R 397-466 and V 940-1009 isolate the HTTP prefix, restrict declarations and parse a single XML document. Their attribute loops reject namespaced and case-variant keys independently of order. This accords with [XML Namespaces sections 6.2-6.3](https://www.w3.org/TR/xml-names/#defaulting). An unprefixed attribute has no namespace even under a default element namespace.

I challenged **each endpoint separately** with the same 25 positive and 87 negative strings. Both programs returned the expected result on all **224** cases. The negative set comprises 31 principal regressions and 56 additional tests. For the plain contradictions I tested the text following an otherwise successful HTTP 200 message and also challenged bare phrases. In these zero-count tests every rejection returned `UNKNOWN`, `cds_refresh_required=true`, `direct_registry_queries_zero_hits=false`, the invalid-CDS diagnostic and no invented prior-art hit.

| Principal test family | R and V outcome |
|---|---|
| Initial OK plus table, then literal OVERFLOW, decimal `QUERY_&#83;TATUS` and `OVERFL&#79;W`, or ERROR | Reject |
| `value="OVERFLOW" x:value="OK"` and reverse, `x:name="other"` and `VALUE="OK"` in both orders with the offending attribute | Reject, including C68 |
| `HTTP 200 QUERY_&#83;TATUS=OVERFL&#79;W ` followed by clean XML | Reject, including C70 |
| `<?xml bogus?>`, no INFO, `>` before or after XML | Reject |
| `HTTP 200 &amp;`, `HTTP 200 &unknown;`, `HTTP 200 >` | Reject |
| `1 prior art match`, `1 target match`, `1 match found`, target name appended to the singular match, plural matches and a prior-art hit | Reject, including C69 |
| `response not complete`, `response incomplete`, `connection    reset`, reset by peer, abort, no errors and overflow | Reject |
| `HTTP 200; no truncation or errors`, `HTTP 200, no errors`, `HTTP 200 VOTable QUERY_STATUS = OK`, `HTTP/1.1 200 OK, 400 rows, no truncation, no errors` and `HTTP 200 VOTable QUERY_STATUS=OK` | Accept |
| Decimal `O&#75;`, hexadecimal `O&#x4b;`, reverse attribute order, complete XML with and without HTTP or a proper XML declaration, unqualified and v1.1-v1.5 element namespace variants | Accept |

The other checks include DTD and ENTITY, comments, CDATA, extra processing instructions, mixed and foreign element namespaces, unsupported tags, extra roots, text after the root, truncated XML, missing or empty values, PARTIAL, arbitrary text, unsupported entities, fullwidth digits and a non-ASCII lookalike. An XML control with internal whitespace to 65,536 characters passed. Adding one character failed.

**Fresh propagation.** I used the recovered record in section 4.3, substituting each test text on VizieR. I refreshed all eight sibling lengths and hashes, checked acquisition, deleted the nine generated files, invoked R in process with `--no-plots`, and required the partial marker, successful completion, empty captured stderr, no staging residue, identical verdict twins, agreement of both gate maps, both report builders and the evaluated receipt summary, and `POLICY_OK` including CSV and report. These partial trials test decisions and documents. I excluded them from the cold job counts.

| New products | G7 | CDS state | Class and follow-up |
|---|---|---|---|
| 31/31 principal negatives | False, 6/7 | UNKNOWN, refresh true | B/E1, resolve flagged receipts |
| 12/12 positives including all five quoted messages, both numeric OKs, declaration, complete with and without HTTP, reversed keys and unqualified form | True, 7/7 | REACHABLE_ZERO_HITS, refresh false | A/E2, ADS pending |

Within each group the regenerated REPORT hashes shared prefixes `1e924cebd3dccdcd` and `998246e431f29d63` respectively. I repeated four negative trials with the bare strings `1 prior art match`, `1 target match`, `response not complete` and `connection    reset` (four spaces). I also removed the initial INFO from the complete table form and separately prepended the encoded overflow to that clean form. All six regenerated the same negative outcome. Three further builds with a mixed positive outage, a valid positive recovery and contradictory text with a positive VizieR count all retained the hit and required review. I also ran the four new adverse cases in section 4.3 through this same path. All four wrongly yielded the same positive-group report.

### 4.3 Blocking finding. An OK in another resource clears a result without status

R8 section 7.1 explicitly requires rejection of missing result status. I used [IVOA DALI 1.1 sections 4.4-4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) for a complete query response with a primary table. The status has to appear in the primary results resource before its table. Other resources are allowed. A final overflow or error also has to be honored. This distinction matters even with a perfectly formed XML document, unqualified attributes and no contradictory free text.

Here is the complete counterexample. In a disposable copy import R and V from the pinned files. Leave the policy note, ADS and every other record unchanged. All concatenations below omit inter-tag whitespace.

```python
import json
from pathlib import Path
import reproduce_all as R
import verify_offline as V

g = json.loads(Path("data/gate_v0_live_receipts.json").read_bytes())
start = 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">'
ok = '<INFO name="QUERY_STATUS" value="OK"/>'
results = '<RESOURCE type="results">'
table = '<TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>'
end = '</RESOURCE></VOTABLE>'
text = start + '<RESOURCE type="meta">' + ok + '</RESOURCE>' + results + table + end
g["simbad_and_vizier_status"].update(
    status="REACHABLE_ZERO_HITS", http_status=200,
    refresh_required=False, counted_as_negative_evidence=True,
    simbad_cds="HTTP 200, no errors", vizier_cds_and_mirrors=text,
    simbad_http_status=200, vizier_http_status=200,
    simbad_error=None, vizier_error=None, simbad_hits=0, vizier_hits=0,
    simbad_query_status="OK", vizier_query_status="OK",
)
for module in (R, V):
    a = module.evaluate_gate_v0_receipts(g)
    print(a["receipts_valid"], a["cds_refresh_required"], a["issues"])
```

Both return **`True False []`**. Moving the only OK from the results resource to the metadata resource makes no difference to R or V. A separate DOM traversal selected the unique primary resource and examined its direct children in order, requiring an exact initial status before the table and rejecting negative endings. It distinguished these cases.

| Complete response | Independent status check | R and V |
|---|---|---|
| `start + results + ok + table + end` | Pass | Pass |
| No INFO anywhere | Fail | Fail |
| Initial OK plus final OVERFLOW | Fail | Fail |
| Only metadata carries OK as above | Fail | **Pass** |
| OK only after the primary table | Fail | **Pass** |
| Initial `name="QUERY_&#x17F;TATUS"` | Fail | **Pass** |
| Initial `value="OK&#xA0;"` | Fail | **Pass** |

The last two rows modify just one token in the clean response. XML [attribute normalization](https://www.w3.org/TR/xml/#AVNormalize) decodes numeric references. The long s U+017F is distinct from ASCII S, and U+00A0 is a nonbreaking space. `O&#75;` and `O&#x4b;` correctly decode to the two letters OK. The attribute **keys** are checked correctly. The decoded **contents** undergo `.strip().upper()` at R 448-452 and V 991-995. This can create a recognized token from a different one. The long s example has no literal QUERY_STATUS after XML decoding.

R 429-466 and V 972-1009 count successful INFO elements globally over `root.iter()`. The counter carries neither resource identity nor table order. An INFO nested inside a FIELD, a metadata-only resource and two results resources sharing a single status also passed both evaluators on each endpoint. The plain grammar separately accepts `HTTP 200 0 rows, 1 row`. It permits repeated clauses and gives no interpretation of the two counts. I would route inconsistent row counts to review. I found no override of a positive structured hit.

The README accurately describes a global minimum of one INFO. This weaker guarantee leaves the specific R8 requirement open. A standalone INFO can still be supported as a receipt shorthand. Once a response explicitly identifies its primary results table, a success in a sibling resource cannot certify that table. This finding requires no claim of general XML Schema conformance.

**Propagation through complete builds.** I tested the metadata-only case above and the clean response with `ok.replace("QUERY_STATUS", "QUERY_&#x17F;TATUS")`. I wrote the scratch receipt and the refreshed acquisition index with Python `json.dumps(obj, indent=2)` plus LF, rebuilt the sorted 23-line manifest and checked the stale products. V rejected their summary join while reporting `issues=[], hits=0`. I then removed all nine generated products and ran R including all four figures. R completed with empty captured stderr. I recomputed the test manifests and checked acquisition, V's manifest check, AST and hygiene, verdict twins and full document policy. Both reached `POLICY_OK`.

| Altered receipt | SHA-256 of regenerated **test** manifest |
|---|---|
| OK only in metadata | `1ce623f795026371810038eb8bc2180fa9a21abf6895634c329ebeae7b8eda4f` |
| Long s in initial status | `d9dea66b2aa689a0f7966747280a6f21cbc5750ca93a2fbd8fdf7dddab22cc63` |

Both regenerate the same verdict (`22dfd40099daaabcce56a136aa3f642721a976f8b7cb050de9d52e85c24c9089`) and report (`998246e431f29d638c31b274ca9b88c6aa0cf40d06cbf248837eb4bb2a3eed63`). I repeated the first full build from the retained files. **24/24 hashes repeated.** The supplied R9 pin rejected each altered tree. These test digests identify controlled experiments. I reserved the two `--all` certification runs for the original bytes.

The effect is material. R 1191-1216 and V 1741-1766 promote these receipts to `REACHABLE_ZERO_HITS` with `receipts_valid=true`, no issues, zero failed checks, zero hits and `cds_refresh_required=false`. G7 passes at R 2820-2827 and V 3369-3377. The result is **7/7, A/E2**, `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH`. The priority instruction becomes "refresh authenticated NASA ADS Gate V0" at R 1982-1991. An incomplete primary result should instead put only G7 in failure, 6/7, B/E1, `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` and CDS pending, as in the missing-INFO control.

### 4.4 R8 sections 4.6 and 7.3. Work identity

I independently checked the [arXiv identifier eras](https://info.arxiv.org/help/arxiv_identifier.html) against R 57-64 and V 108-115. I enumerated all 10,000 YYMM strings for each of three forms with nonzero sequence one, deriving valid months arithmetically. Both patterns matched expectations on **30,000/30,000** strings, admitting 189 old-style, 93 four-digit and 1,020 five-digit month codes. The last group runs through YY 99 in this grammar. Syntax cannot prove a particular archive is real, a future number has been assigned or a work is correctly described.

I then changed the second topic entry and evaluated complete receipts in both programs.

| Input after `/abs/` | Result |
|---|---|
| `hep-th/9101001`, `astro-ph/0704001`, `---/9901001` | Reject all, including C71 |
| `hep-th/9107001`, `astro-ph/0703001`, `hep-th/9901001v3`, `math.GT/0309136` | Accept all |
| `0704.0001`, `1412.9999v1`, `1501.00001`, `2612.00999v2` | Accept all |

All **30 invalid or duplicate** examples failed, including the three listed, an old date just outside the lower end, invalid hyphen and class forms, zero sequences, months 00 and 13, wrong-era lengths, fullwidth digits, invalid versions, trailing LF and repeated works. The scheme and version are removed for work comparison. The expressions use ASCII case-insensitive matching. The old branch is a syntax filter with an optional two-letter subject class.

Across the four VACs, three Zenodo archives, nine full-paper scans and five API query sets I removed each slot, appended a duplicate or replaced the slot with a neighbor. All **102/102** failed. Across the vetted OpenAlex list, the two positive OpenAlex samples, arXiv entries, Zenodo topic items and Crossref query 0, I got **54/54** identity rejections, **24/24** missing, null, empty or whitespace title rejections and **6/6** title-alias hits. OpenAlex queries 1 and 3 rejected missing or empty samples at positive totals and accepted one retained valid entry. Altering the short-name ID or its joined title triggered review. Normalized duplicate arXiv titles failed. Distinct Crossref DOIs and Zenodo IDs could retain duplicate titles. Two empty stubs failed in all three. This matches the bounded identity claims.


As additional end-to-end checks on the document path I regenerated products after inserting `vizier_truncated=true` into the legacy outage, deleting OpenAlex query 1's `top_items` and using arXiv `2611.00000`, separately. All three required review and dropped only G7. In total I made **59** fresh `--no-plots` receipt builds, separate from the complete builds in section 4.3.

## 5. Decision logic and threshold language

### 5.1 Gate reconstruction

The four outputs of R 1726-1756 and V 1859-1882 agree on **8,192/8,192** Boolean tuples. The caller derives G2. I independently checked the branch hierarchy on all 3,072 tuples where two-method agreement implies presence and G2 equals the conjunction of agreement, separation, A support, B companionship and veto success. All matched. This exhausts the Boolean abstraction, without claiming physical realizability of every tuple.

| Code | Class / grade / domain | All | Constrained |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C / E1 / NULL | 4096 | 1024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C / E1 / OBJ | 2048 | 1024 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A / E2 / OBJ | 32 | 1 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B / E1 / OBJ | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B / E1 / OBJ | 1016 | 984 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B / E1 / OBJ | 32 | 1 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B / E1 / OBJ | 960 | 30 |

Absence and then foreground failure take precedence. With G2 false, the special unidentified-feature branch requires agreement, separation, A support, both vetoes passed, recurrence and SDSS support with B companionship absent. Other identification failures yield ambiguity. With G2 true, a recurrence or control failure takes priority over a disclosure-only failure. All seven gates are necessary for the candidate.

| Sealed gate | Decisive independent check | Result |
|---|---|---|
| G1 | Warnings and status zero, delta chi-square >= 500, normalized delta z < 0.001, measured break >= 1.4 and Ca H <= -3 | Pass |
| G2 | Both 5007 lines >= 5 in RR and direct, separation >= 3000 km/s, both A and at least one B companion >= 3 in RR, no active doublet failure | Pass |
| G3 | Both peaks >= 2 in five groups, >= 4 in each monthly stack, both single-omission minima >= 5, B positive in at least 12 exposures | Pass |
| G4 | eBOSS at B >= 3 | Pass |
| G5 | Matched sky maxima beaten at DESI A/B and eBOSS B, good 747 status and both absolute S/N < 2.5 | Pass |
| G6 | Corresponding galaxy maxima beaten, A and B RR/FS >= 5, zero dual shifted hits | Pass |
| G7 | E1, unresolved, no verified high-resolution image, benchmark null, receipts valid with zero hits under the explicit outage exception | Pass |

These are the rules at R 2753-2853 and V 3320 onward. G7 on the frozen record is compatible with two searches still open.

### 5.2 R8 sections 5.3 and 7.2

**All named comparisons close.** I reparsed numbers from newly written reports, tested their ordering independently and required R/V text equality and document policy on the serialized results. I distinguished changes to the spectra from consistent changes to saved measurements.

| Test | Recovered value | Printed result and decision |
|---|---|---|
| Rescale DESI flux inside B 5007 by `5.0001 / 5.320537459531703` | Direct/Direct 5.0001000718241055 | "remain at least `5s` across every method", B 6.37 / 6.31 / 5.00 |
| Same rescaling toward 4.9999 | 4.999900012118642 | Below five with 4.9999 visible |
| Serialized B direct MAD = direct S/N divided by five | Exactly 5.0 | "remain at least `5s`", B 6.75 / 6.70 / 5.00 |
| 747, each A and B, both signs | Exactly +2.5 and -2.5 | "reaching or exceeding the 2.5s adjacent-sky cleanliness bound", G5 false, 6/7, B/E1 |
| Rescaled 747 B flux | +2.4998996619 and -2.5001002257 | 2.4999 passes, -2.5001 fails |
| eBOSS galaxy maximum vs target | 3.946840276801534 < 3.946940305378818 | 1.6556 and **3.9468** both below **3.9469** |
| DESI sky A vs target | 8.129330347684926 < 8.129430350564817 | **8.1293 < 8.1294** |
| DESI sky B vs target | 6.994856075858343 < 6.994955867657044 | **6.9949 < 6.9950** |
| A 4959 core/ring weight | 0.24989999421338846 | `0.2499 < 0.25`, veto inactive |

For SDSS I multiplied galaxy z-arm residuals around their models by `(target - 0.0001) / old_max` and restored the native dtype. For DESI I separately scaled the two disjoint sky windows to 0.0001 below their respective RR targets. I also used one-representable-step separations and moved both SDSS maxima simultaneously. The SDSS line then gave 3.946940305378817 below 3.946940305378818. A rounded 3.95 below 3.95 never occurred in that comparison.

For equality on 747 I set raw flux to error times the signed score, updated both gate maps, totals, verdict and claim, and rewrote both verdicts, metrics, CSV and report. On both principal lines the two adjacent floating values on each side of the magnitude cut gave the correct clean or failed branch for both signs. The immediate predecessor of 5 printed as 4.9999999999999991 in the denial. Exact five and its successor permitted 5.00 in the inclusive statement. I found no "remain above" assertion on those paths.

R 1759-1831 and V 2004-2076 passed **160,000 paired tests** around 0.25, 2.5, 3, 5 at two starting precisions, and 3000, including signed checks around 2.5. For `_format_strict_pair` and `_format_strict_two_below` I took 1,000 successive predecessors at each of 15 anchors from negative values through zero, very small values, the observed scores and 1e9. I tested both orders of the two lower operands. All **45,000** agreed between R and V and retained strict order when read as binary floats and as decimals. Where 17 fixed decimals cannot separate values, `repr` preserves round-trip order. The inclusive five branch and the signed bound appear at R 3145-3175, 3317-3323 and 3343-3344. Strict control comparisons are at R 3294-3315 and V 2476-2497. The rounded-table legend remains in section 3 of REPORT. These are bounded tests plus source inspection.

## 6. Frozen inputs and Level 2 policy

### 6.1 JSON and master metadata

For each of three frozen inputs I inserted NaN, both infinities, conversion overflow, integers beyond both signed limits, an escaped duplicate key, escaped forbidden dashes in key and value, a leading zero, redundant comma, bad assignment and each forbidden dash literally. Both loaders, R's frozen-input path and V's hygiene path rejected **42/42**. The baseline verdict twins are identical. V 2618-2640 directly reads the master and Gate V0 JSON in document mode. Acquisition records are handled separately by V 3624 and the raw array preconditions by R 1634-1723 during replay.

R 1524 onward and V 710 onward agreed on 426 string or Boolean substitutions over 213 numeric leaves. They rejected 352. The 74 accepted substitutions are exactly the 37 documented auxiliary values in `sn_median_all`, `cmodelmag_ugriz`, `objid` and the four cutout shape arrays. I verified the WCS and exposure fields within this sweep. Warnings set to Boolean, float or string zero, NumPy timedelta, datetime and zero-dimensional array failed. Both sides accepted 0.5 and 5.0 for the catalog break and rejected the next float outside either limit and 30. Auxiliary fields remain authenticated by the manifest.

### 6.2 R8 section 7.3. Native array inventory

I enumerated every member in `data/*.npz` with pickling disabled, selecting the NumPy signed and unsigned integer scalar classes independently of R's list. For each member I rewrote that array alone to same-shape float64 512.75, then to Boolean false. I required R to name the member and reject the dtype. R 1665-1683 checks integer subtype and kind before conversion. V 4837-4885 really does enumerate the files by glob and members from `.files`, asserts 27 and 54, and tests the four named status vectors. Its count is dynamic over the six archives. Its expected total and the four status names are fixed.

| NPZ stem | Native integer members, using braces for alternatives | Members | Float / Boolean rejected |
|---|---|---:|---:|
| desi_14exp_cframes | `nights`, `expids`, `{r,z}_mask`, `adj{745,747}_{r,z}_{mask,fstat}` | 12 | 12 / 12 |
| desi_target_coadd | `sparcl_mask`, `{b,r,z}_mask` | 4 | 4 / 4 |
| desi_local_galaxy_controls | `targetids`, `{r,z}_mask` | 3 | 3 / 3 |
| desi_sky_fiber_controls | `sky_fibers` | 1 | 1 / 1 |
| sdss_target_and_controls | `tgt_and_mask`, `{sky,gal}_fiberids`, `{sky,gal}_{r,z}_mask` | 7 | 7 / 7 |
| imaging_cutouts | None | 0 | 0 / 0 |
| **Total** | | **27** | **27 / 27** |

All four status vectors really are `(14,)`. Truncating to one failed **4/4**. Adding lengths 13 and 15 and shapes (1,14) and (14,1) gave **20/20** failures at R 1685-1688. Changing the final code on each vector, or a final 745 weight on each arm to NaN, infinity or one, failed **10/10** at R 1700-1713. For 745 all codes are 512, with 0/7000 positive r weights and 0/12250 in z. For 747 all codes are 0, with 6959/7000 and 12158/12250 positive respectively. The 747 positive counts are measurements.

README sections 3-4 and red-team section 3 match the T19j inventory. V 4886-4903 separately runs eight generator CLI negatives covering WCS, Dn4000, 745 z and r, 747 r, truncated 745 z, coadd b mask and SDSS sky r mask. These eight require nonzero exit. The strict stage-specific rc 2 rule applies to C1-C72. The raw-array test is separate from the document-only validator.

### 6.3 R8 section 6.3. Policy mutations

I used one change per negative trial with the original data directory on the test copy, including the document path for report, CSV and the 48 new display tests. Only returned rejections counted. I tracked uncaught exceptions separately. **1,586/1,586 rejected, zero uncaught exceptions** in this negative suite. Restored products returned `POLICY_OK`. The supplementary boundary tests in section 6.4 are separate.

| Mutation group | Rejected / tested |
|---|---:|
| Exact summary schema, 45 keys removed, mistyped or altered, plus a new key | 136/136 |
| Verdict keys, gates one or both sides with totals, Gate V0 Boolean and integer exchanges | 18/18, 21/21, 21/21 |
| Exposure clocks, chronology and monthly partitions | 76/76 |
| Rest and observed wavelength joins | 40/40 |
| Geometry, cosmology, literature records | 20/20, 3/3, 40/40 |
| Hardware status/counts, adjacent line removal or extra field, deleted fields, altered values and extra lines | 24/24, 16/16, 40/40, 40/40, 2/2 |
| Numeric ratios under zero 745 MAD, after paired nulls accepted | 4/4 |
| Jackknife key set and impossible counts | 12/12, 18/18 |
| Degrees of freedom and chi-square | 14/14, 16/16 |
| Core/ring median weights and their ratio | 144/144 |
| Doublet copies and empirical records | 40/40, 144/144 |
| Previous DESI sky, DESI galaxy and SDSS paired controls | 72/72, 144/144, 16/16 |
| Extreme median weights, negative doublet and empirical fields | 32/32, 12/12, 72/72 |
| Newly paired display, raw and jointly out-of-range values | 48/48, 80/80, 28/28 |
| Missing CSV plus every header and data cell, including empty cells | 118/118 |
| All nonblank report lines, additions and missing terminal LF | 68/68, 7/7 |

I rendered REPORT independently with Python-Markdown 3.10 and parsed the HTML with html5lib 1.1. I got one H1, seven H2s and five tables of 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2 including headers. All **213/213** cells matched the ordered source text after removing Markdown code delimiters.

### 6.4 R8 section 7.3. Meaning of the new bounds

V 3084-3104 and 3138-3151 reject each requested display change independently. For `median_snr` the six DESI sky and six galaxy rows each rejected +1, deletion and -123 (18 + 18). The two `sky_mad_sigma` and two `gal_mad_sigma` values on SDSS A/B rejected the same changes (6 + 6), including C72. Every corresponding raw field also rejected +1, deletion, -123, false and a numeric string. V accepted the 24 exact median endpoints and four exact zero MADs as positive controls. I then moved the raw numbers one representable step outside while updating their displays. All 28 failed.

**The raw bounds hold. The literal two-sided display promise is stronger than the implementation.** V compares each display to the three-decimal rounded raw value with absolute tolerance 1e-12. It never directly bounds the display by the unrounded extrema or zero. Setting the DESI sky A 5007 median equal to its valid raw maximum of 2.320938867273128 and displaying 2.321 passes document policy. Ten of my twelve selected endpoint examples similarly displayed outside the raw interval. With SDSS raw MAD zero and display -5e-13, all four records pass. These are coordinated boundary changes. An isolated -123 always fails.

I also produced an example directly from arrays. In the 62 sky rows I replaced z flux within 24 Angstrom of B 5007 by a Gaussian of peak 1e-5 with `sigma = hypot(1, lambda_B * 49 / 299792.458)` in Angstrom. I retained the weights and native storage. R regenerated a minimum, median and maximum of 0.000233350073, 0.000264151024 and 0.000281560888. The displayed median was **0.0**, below the raw minimum. All three rounded numbers were zero. V passed the documents, 7/7. This is ordinary rounding, with no error in the raw statistic.

Separately, zeroing eBOSS `sky_z_flux` produced zero sky MAD. With raw zero, the B display passed at -5e-13 and -1e-12 and failed at -1.01e-12. I changed the display only after generation. Neither edge case changes the scientific interpretation of the original release.

## 7. Conditions for reconsideration

1. **Bind status to the result.** For a complete table response require a unique primary results resource and its own initial successful status. Keep checking later errors and overflows. Treat missing, ambiguous or misplaced status as incomplete. Compare decoded tokens literally. Keep the documented abbreviated success forms separate. Add section 4.3 to tests on both endpoint fields and through freshly generated decisions. An uncertain zero should preserve zero hits, mark a failed check, keep CDS pending and drop G7. Positive counts must continue to trigger review.
2. **State the numerical guarantees precisely.** Retain all newly paired fields. Specify that the raw median lies between the raw extrema and its display is rounded to three decimals, or adapt the display precision if the displayed number must also stay inside. Apply the nonnegative test to displayed MADs independently of tolerance. Distinguish the two T18 document regenerations from builds including plots.
3. **Preserve the evidence.** Keep these nine releases intact. Any corrected release needs a new external pin and a fresh audit. The measured equality, control, dtype and memory results here apply to Revision 9.

**Most discriminating observation.** Obtain independent, spatially resolved spectra with adequate resolution and sky controls at 6596-6602, 6694-6700, 8606, 8734, 8779, 8863, 8909 and 8988-8998 Angstrom. Test the spatial centroid and velocity of B's proposed companions against 8995 and resolve the candidate 8988.16 component. Compare aperture-matched fluxes. Seek repeated images with high-resolution imaging, a measured PSF and deflector light subtraction. Test a common mass model against an unlensed superposition. Refresh CDS and authenticated ADS before a priority claim. E3 would require external recovery or recognition of the specific result.

## 8. Closing control

After testing, I repeated the nine inventories. **216/216** files retained their original relative paths, file identities, nanosecond modification times, lengths and SHA-256 values. The nine canonical manifests matched the external pins again. I found zero caches, unexpected entries, extra hard links or reparse points. The R8/R9 comparison remained 14/14. All four saved cold trees matched Revision 9 on 24/24 paths each.

I confined working files to `D:/tmp_astra_j0814_r9/`, using a single additional test tree for mutations. The largest recorded job-phase disk sample was 35,485,826 B. Later logical-length samples stayed below 46,000,000 B, within the 100,000,000 B budget. Disk sampling every 20 job polls and at later checkpoints differs from the kernel memory peaks in section 2.2. I removed the scratch directory and verified its absence. This report is the only audit deliverable. Nothing was published or pushed.

The observations warrant targeted follow-up. The unsupported clearance of a result with no valid primary status prevents P2 certification of Revision 9.

VERDICT: ASTRA_NEEDS_FIX
