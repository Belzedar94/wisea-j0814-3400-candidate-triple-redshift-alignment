A . E2 . [OBJ]

# ASTRA_R6 | Independent P2 audit of WISEA J081452.91+340029.1

**28 December 2026 | Withhold certification. Retain the spectroscopic candidate.**

DESI DR1 iron SV1 dark TARGETID `39632960101548185`, SDSS eBOSS `9358-57749-0405`, ICRS (123.72049673031741, +34.00803512596729) deg. Revision 6, schema `"1.0"`. The defensible result is `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. The recurring lines justify follow-up. The identity of the 8995 Angstrom line remains ambiguous. **Gravitational lensing is E1. There are zero confirmed lensed source planes.** `benchmark_beaten = null` and `published_or_pushed = false`. Priority remains open at CDS and authenticated NASA ADS.

The six external seals and both full Windows runs pass. The specific R5 regressions now pass at the stages listed below. Two additional failures independently preclude signing the broader policy contract.

1. **A versioned HTTP failure is accepted as negative evidence.** With `HTTP/1.1 405 Method Not Allowed` in the VizieR evidence field, both evaluators clear CDS. The generator produces A/E2 with 7/7 gates and requests only ADS. Both cold builds preserve the false clearance.
2. **The two programs assign zero to an undefined ratio.** A synthetic dead-fiber window with a 20-unit peak and zero background MAD gets a reported core/MAD ratio of 0.00. Standalone policy, full generation and two cold builds all agree on that number.

These are defects in the validation and reporting of alternative inputs. The sealed record itself shows a genuine outage, and the sealed B diagnostic divides by a positive 0.09008857. I found no substitution of release bytes that authenticated under the supplied Rev 6 digest. My decision concerns certification of the stated two-level contract. The scientific grade refers to the measured pattern.

## 1. Scope and R5 disposition

I reviewed the [R5 audit](ASTRA_R5_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v6/README.md), [scientific report](bundle_p2_j0814_triple_z_v6/REPORT.md), [Gate V0](bundle_p2_j0814_triple_z_v6/GATE_V0_REPORT.md), [red team disclosure](bundle_p2_j0814_triple_z_v6/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v6/VERDICT.json), its output twin, the CSV, metrics, three input JSONs, six NPZs and both programs. R and V line numbers below refer to [reproduce_all.py](bundle_p2_j0814_triple_z_v6/reproduce_all.py) and [verify_offline.py](bundle_p2_j0814_triple_z_v6/verify_offline.py).

| R5 section | Disposition in R6 | Supporting test |
|---|---|---|
| 2.2 | Closed for sibling and upstream records | 8 sibling joins, 39 URL joins, LF digest and URL mutations, section 2 |
| 4.3 | Named cases closed, recovery rule still open | Two 48-case matrices, trailing DALI status and versioned HTTP, section 4 |
| 4.4 | LF and two arXiv fixtures closed, identity scope incomplete | Vetted versus topic work numbers, sample contents, section 4 |
| 5.4 | Named cases closed | Full all-zero and no-weight builds, threshold sentences, 745 rejection, section 5 |
| 6.2 | Closed for consumed master fields and stated catalog range | Real CLIs on six WCS strings and catalog value 30, section 6 |
| 6.4 | All three named contradictions rejected, arithmetic incomplete | Zero MAD and support bounds, section 6 |
| 7.1 | Partial | False CDS recovery persists despite correct legacy and mixed cases |
| 7.2 | Pass for requested prose and support behavior | Section 5 distinguishes threshold prose from rounded summaries |
| 7.3 | Partial | Native master, clock, CSV, headings, schema and positive-denominator tests pass. Hardware and zero-denominator qualifications remain |
| 7.4 | Pass | Immutable six-tree check, 14/14 byte parity, rollback, two drained outer runs and direct cold builds |

**Test boundaries.** All execution and mutations used disposable copies. For a changed input I refreshed the relevant sibling length and SHA-256, then regenerated a sorted, two-space, LF manifest in scratch. Where needed I first ran the verifier against stale products and then regenerated and resealed the altered copy. A test digest lets the downstream policy see the change. It has no release authority. I distinguish standalone function calls, document mode, complete hygiene, one or two cold comparisons and the two genuine release `--all` runs. The tests cover static trees and the classes of input listed below. They provide no proof against concurrent writers. Notes outside the specified schema remain under byte custody.

## 2. Custody and execution

### 2.1 Six seals and visual parity

Before executing bundle code I checked the lexical ancestors, regular file type and single link, enumerated literal ASCII paths, hashed the payloads and reconstructed each manifest byte for byte. All roots contain exactly `data`, `figures` and `outputs` as directories, 23 payloads plus the manifest, zero caches and byte-identical verdict twins. All six digests below match the external values.

| Rev | Files | Total bytes | SHA-256 of SHA256SUMS.txt |
|---|---:|---:|---|
| 1 | 24 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 24 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 24 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 24 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |
| 5 | 24 | 8,680,512 | `e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc` |
| 6 | 24 | 8,714,010 | `af93faa8dd3b78360f6c5ff85c84929261484a11f0074fedc78bb2a117401344` |

Rev 6 is below 40,000,000 B. My separate decoder accepted all 6/6 UTF-8 JSON files with unique decoded keys, finite reals and integers bounded as specified. The two verdicts agree on revision, grade, code, 7/7, E1 lensing, null benchmark and literal Boolean false publication. There were zero U+2013 or U+2014 in the 14 UTF-8 streams, decoded JSON keys and strings, raw PNG files or decoded PNG metadata. I verified the PNG containers. The six remaining files are binary arrays.

**Exactly 14 of 24 paths are byte-identical to Rev 5** by direct comparison. All 9/9 data files, `outputs/line_measurements.csv` (SHA-256 `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`) and 4/4 PNGs match. There is no change to sealed pixels or metadata. This comparison does not imply that every annotation was scientifically correct in the prior edition.

| Figure | Native pixels | SHA-256 prefix | DPI |
|---|---:|---|---:|
| 1. Overview | 4050 x 2910 | `f892114e976df9c4` | 299.9994 |
| 2. Persistence | 3960 x 2460 | `d71b9d8da146e211` | 299.9994 |
| 3. Controls | 3960 x 2400 | `b4d9a9c8f4920646` | 299.9994 |
| 4. Geometry | 4140 x 2430 | `c71847c329837314` | 299.9994 |

### 2.2 Archive joins and exact digests

I reconstructed the request map independently of V 752 to 844. The 14 NIGHT and eight-digit EXPID pairs give 28 r1/z1 cframe URLs. The other eleven are the iron coadd and Redrock, FastSpecFit v4.0, SPARCL, three DR17 spectra products and four cutout queries including their precise parameters. The 39 filenames, 39 full HTTPS URLs and 39 lowercase 64-hex digest strings are each unique. The complete upstream lists agree across all six versions. Total declared upstream size is 2,291,133,405 B. All eight local sibling lengths and hashes match.

| Scratch mutation | Result |
|---|---|
| Stale sibling digest at each position | 8/8 rejected |
| Duplicate entire upstream record, filename, URL or digest | 156/156 rejected |
| Replace name and URL together, add URL suffix, change cframe NIGHT | 39/39, 39/39 and 28/28 rejected |
| Replace only URL by `https://example.invalid/other.fits` | 39/39 failed independently and 39/39 failed actual test-pin CLIs at URL mismatch |
| Exchange URLs only at indices 32 and 33, spec and spPlate | rc 2, empty stdout, spec URL mismatch |
| Append LF to each upstream digest separately | 39/39 rejected |
| Replace final digest by digest 0 plus decoded LF | rc 2, empty stdout, invalid upstream entry 38, also covered by C47 |

The last test used `3d7d39369e9b4035a0786296b05d94d7767b559d308df1a59e149f18e86442f2`. Both Gate V0 evaluators also rejected LF on a VAC hash and on a Zenodo archive hash. The upstream list itself belongs to V's acquisition check. R 1505 to 1559 parses provenance as JSON and accepts a syntactically valid string containing that LF. Neither Gate V0 evaluator takes the upstream list as input. Thus C47 is an end-to-end rejection. C48 below is also a two-evaluator rejection.

The URL comparison cannot establish receipt contents from the remote servers. No 39-file download or re-extraction was performed. In particular, the SDSS request says `griz` while the three-plane master says `gri`. I refer to the third SDSS plane as provisionally i.

### 2.3 Filesystem and transaction checks

V 432 to 523, 548 to 638 and 3546 to 3609 check the lexical path, canonical inventory and post-replay closure. A root junction and an ancestor junction each failed at the lexical check by CLI. I appended one byte, removed the file, and created a second hard link in turn at every path, including the manifest. All 72 changes failed both the manifest and post-replay checks. An additional directory, `output` plus U+017F and a cache directory failed both. The restored baseline passed both. C7 to C9 and C25 to C28 provide additional path and inventory coverage.

**Pin syntax qualification.** Manifest entries and upstream strings use full matches. The external CLI argument itself is stripped and lowercased before matching, with CR and LF separately forbidden (V 568 to 574). Via `--check-manifest`, LF and CR returned 2, while a trailing space, tab or U+00A0 and uppercase hex returned 0 for the correct digest. A leading space also passed the function. This is a narrower raw-input guarantee than literal `\A[0-9a-f]{64}\Z`. None of these aliases authenticated different bytes. Either document this normalization or validate the unmodified token.

I seeded all nine destinations with distinct prior byte strings and requested a transaction fault after replacement 3. R 3804 to 3905 returned 1 and restored 9/9. Separately I prepared backups, a journal, a stage and nine damaged destinations, then made the scratch coadd unreadable so regeneration could not conceal failed recovery. R restored 9/9 before the intentional load failure. Neither test left a journal, backup or stage.

### 2.4 Two sequential drained Windows jobs

Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8. Each run started with an independently compared fresh tree and private TEMP/TMP/TMPDIR and Matplotlib storage. User site disabled, OpenBLAS, OMP, MKL and NumExpr set to one, HTTP/HTTPS/ALL proxies pointed at loopback port 9. AST inspection of both scripts found no network or astropy imports and no warning filters. The jobs used frozen inputs with proxy precautions. There was no OS network sandbox. External standards and lens references were consulted separately.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin af93faa8dd3b78360f6c5ff85c84929261484a11f0074fedc78bb2a117401344
```

An independent parent created an unnamed Job Object per run. It started Python with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004), used file-backed stdout and stderr, verified assignment, membership and one active process, then resumed the primary thread. It polled `JobObjectBasicAccountingInformation` at approximately 10 ms until `ActiveProcesses == 0`, waited for the parent handle, checked zero again and read `PeakJobMemoryUsed` from `JobObjectExtendedLimitInformation`. This is kernel peak commit for all job members. The second release job began after the first drained and its copy was compared and removed.

| Outer run | PID | UTC on 28 Dec | Seconds | Polls | Total / max active / final | rc | stdout / stderr B | Peak B | MiB | Margin B |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | 47480 | 06:10:26.016 to 06:17:43.126 | 437.085 | 39,278 | 114 / 3 / 0 | 0 | 1,574 / 0 | 407,252,992 | 388.387 | 12,177,408 |
| 2 | 38676 | 06:17:43.589 to 06:25:18.154 | 454.541 | 39,155 | 114 / 3 / 0 | 0 | 1,574 / 0 | 407,715,840 | 388.828 | 11,714,560 |

**Both whole-job peaks pass the 419,430,400 B ceiling.** Elapsed durations use a monotonic timer. Independent source-versus-copy comparisons returned 24/24 before and after each job. Each job passed **19/19 T1 to T19 and 52/52 C1 to C52**. Each inner cold build returned 0 with 0 B stderr and matched 24/24. Inner peaks were 338.203 and 338.590 MiB in run 1, then 338.422 and 338.555 MiB in run 2.

As a separate check, I erased all nine generated products from each of two new copies, verified 15 inputs remained and ran `python -B -W error::RuntimeWarning reproduce_all.py` in two more suspended-start jobs. PID 46652 took 17.783 s at 361,713,664 B peak. PID 45336 took 17.901 s at 360,906,752 B peak. Each drained two processes to zero with rc 0 and 130/0 B stdout/stderr. I compared the paths and byte strings directly across all three trees. **Sealed == Cold 1 == Cold 2 for 24/24**, including the retained manifest and every regenerated product.

Each complete run reported `ALL_CHECKS_PASSED`. T1 to T4 exercise absent peaks, single-night dominance, eBOSS loss and sky contamination. T5 to T10 cover rollback, restart, the partial marker, lens and benchmark limits, strict types, time and documents. T11 to T16 cover the one-line case, stronger Hbeta, A 4959, foreground failure, a VAC hit and post-replay mutation. T17 to T19 exercise the combined decision table, Gate V0 and regeneration. The 52 subprocess cases span CLI and pin usage, tree, syntax and AST checks, science, receipts, Markdown and joins. V 4500 to 4516 requires rc 2, zero stdout, `VERIFY_FAIL:` and the expected diagnostic substring. C47 to C52 respectively target LF digest, LF work, WCS string, break of 30, contradictory jackknife and 745 ratio. A passing fixture demonstrates that specific failure stage.

## 3. Independent science review

### 3.1 The falsifiable measurement

Under [Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md), class A applies to a singular, quantified superposition worth spatial follow-up. E2 applies to the internally reproduced detection of two recurring peaks with weaker companion patterns consistent with two background redshifts in a passive galaxy aperture. The object-level inference is conditional on the fitted line assignments. A resolved spectrum should recover companions with the corresponding velocity and spatial structure for each proposed 5007 line. A different identification of the redmost feature or spatially incompatible companions would defeat the triple-redshift interpretation. No external group replication is established. Counting the object as a new double-source-plane lens would overstate both impact and evidence.

I wrote a separate reduction importing neither R nor V. It read all six NPZs with pickling disabled. I used the proposed positions and widths in the frozen master, retained finite unmasked samples of positive inverse variance and solved the whitened design matrix by QR, with coefficient errors from the inverse triangular factor. Fits used a constant, linear slope and unit-integral Gaussian, or equal components at 3727.092 and 3729.875 Angstrom, within a 24 Angstrom half-window. I combined the intrinsic width and the instrumental width in quadrature, using 1 Angstrom for DESI and local median dispersion times wavelength step for eBOSS. The uncertainties condition on this model and diagonal weights. I did not repeat candidate discovery or infer an unrecorded search trials factor.

DESI and eBOSS give foreground redshifts 0.6487198702 and 0.6490297318, normalized difference 0.00018794, three zero quality flags and DESI delta chi-squared 1607.05. Inverse-variance weighted means in flux per unit frequency across rest 4000 to 4100 and 3850 to 3950 Angstrom give **Dn4000 = 1.749648 +/- 0.041208** for DESI and 1.94309 +/- 0.14470 for eBOSS. With 60 Angstrom half-windows and 260 km/s, the DESI Ca II K, Ca II H and G-band absorption scores are -4.787, -8.236 and -5.645.

For `z_A = 0.7697766241` and `z_B = 0.7960820680` at 20 and 49 km/s, `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. RR and FS denote Redrock and FastSpecFit subtraction. Flux units are 10^-17 erg s^-1 cm^-2. The last four columns give formal S/N.

| Transition | Angstrom | RR flux +/- error | RR | FS | Direct | eBOSS |
|---|---:|---:|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.863 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.614 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.466 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.656 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.778 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.097 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.210 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

All 93 non-null raw flux, error and S/N entries agree within 3.84e-13 absolute. The other three are correctly null. The signed differences `F5007 - 2.98 F4959` are -1.844 and +0.965 combined formal sigma. A 4959 has a core/ring median weight ratio of 0.12248 against B's 0.91992. Excluding A 4959 from positive confirmation and the decisive veto is justified. Compatibility with the doublet ratio does little to identify the weak lines.

### 3.2 Persistence, omissions and matched controls

I matched all 14 exposure IDs, NIGHT, times and durations between the cframes and master. The master has fiber 746 throughout. The largest timestamp difference from an MJD epoch calculation was 0.397 ms. The master and cframe sums are 14,226.945 and 14,226.945007 seconds. The distinct coadd field is 14,226.905273 seconds. All round to the same tenth.

| NIGHT | UTC date | N | A 5007 | B 5007 | A omitting night | B omitting night |
|---|---|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 3.187 | 2.835 | 7.532 | 6.425 |
| 20210212 | 2021-02-13 | 5 | 4.645 | 3.989 | 6.728 | 5.820 |
| 20210305 | 2021-03-06 | 2 | 3.453 | 2.609 | 7.523 | 6.554 |
| 20210306 | 2021-03-07 | 2 | 3.107 | 3.423 | 7.615 | 6.112 |
| 20210309 | 2021-03-10 | 4 | 4.273 | 2.901 | 6.992 | 6.377 |

Weighting each cframe pixel and subtracting the interpolated foreground model gives February A/B 5.54584/4.81340 and March 5.97459/5.10941. Each principal amplitude is positive 14/14 times. Single-exposure omission minima are 7.532369 without 75102 and 6.356126 without 79546. Five groups test persistence. Shared fiber, foreground subtraction, selection and calibration preclude treating these as five blind replications.

- The 62 DESI skies have A/B maxima 2.321/2.809. The 100 local FS-subtracted galaxies give 2.277/3.870. Fiber 747 gives +0.656/+0.368. Both arms of 745 have status 512 and zero positive weights. Its unweighted A/B values 1.623/0.923 cannot bound leakage. The local value near A 4959 is 4.390.
- eBOSS B exceeds maxima of 1.656 for 91 usable skies and 2.837 for 156 galaxies. eBOSS A at 1.268 is below 1.597 and 3.328 respectively. The eBOSS support is for **one wavelength**. Neither its [O II] nor Hbeta measurements independently secure B's redshift.
- Dividing by the larger of unity and 1.4826 times the matched median absolute deviation gives RR/FS, FS/FS and direct/direct scores of 8.13/8.18/8.08 for A 5007 and 6.75/6.70/5.32 for B 5007. B Hbeta drops to 2.75/2.37/1.67 and B [O II] to 3.36/3.80/2.85. A Hbeta is only 2.84 under RR/FS. Both empirical three-line flags are false.
- For common shifts `k/1000` with `5 <= abs(k) <= 110` I recovered zero joint 3/3/5 hits out of 212. One B-only hit vanishes upon excluding cross-plane aliases within 0.003. The largest weaker principal S/N is 2.89016 overall and 2.42177 over 200 retained shifts. Relaxing the B companion requirement to either line still gives zero joint hits. The shifted windows are correlated, the original grid uses a stricter B rule than G2, and the screen omits discovery selection and other gates. A survey-wide probability cannot be estimated from 0/212 here.

**Exploratory stress tests.** Dropping the most influential DESI pixel leaves A/B 5007 at 6.501/5.879. The corresponding minima for A Hbeta, B [O II] and B Hbeta are 2.243, 2.99970 and 2.481. For B 5007 the RR score varies with the continuum model.

| Half-window, Angstrom | 14 | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear | 5.774 | 6.257 | 6.995 | 6.928 | 6.694 |
| Quadratic | 3.900 | 4.542 | 4.904 | 6.113 | 6.640 |

At 24 Angstrom the quadratic RR, FS and direct scores are 4.904, 4.974 and 4.904. RR chi-squared moves from 87.273/57 to 81.196/56. Monthly scores fall to 3.708 and 3.272. The analogous quadratic FS and direct galaxy-control maxima are 3.847 and 3.757, MAD scales 0.929 and 1.100. The repeated signal survives, but its five-sigma label is model-dependent. These tests are post-selection sensitivity checks. I retained the frozen decision rule.

### 3.3 The 8995 Angstrom ambiguity

The eBOSS flux is 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, ratio 3.56561, difference 2.80509 formal sigma. The catalog positions differ by about 0.051 arcsec. The two fiber diameters, throughput, seeing and sky leave the flux tension unresolved. Of 17 usable samples, only removal of 8994.975736 Angstrom takes eBOSS below three. The three masked blue samples are 8988.766, 8990.834 and 8992.907. That one pixel carries **55.56% of the squared norm** of the whitened template after continuum projection. Its inverse variance 12.31 is below the median 20.76. The report's term “high-weight” is defensible only as effective template leverage. My full-precision width 1.470285 Angstrom gives an omission minimum of 2.682587. R 2161 uses the stored 1.470 in the jackknife, giving 2.682553. There is no independent reason to discard the pixel.

I scanned offsets -4 to +4 Angstrom by 0.1 and widths 0 to 160 km/s by 10, with red/blue ratios 0.5, 1 and 1.5 for [O II]. In the fixed B window the best free single has chi-squared 81.681 at -2.6 Angstrom and 140 km/s. The best pair has 73.948 at -3.7 Angstrom, 60 km/s and ratio 1.5 at the grid edge. At z = 1.411575 the pair falls at 8988.163 and 8994.874 Angstrom. The latter is nearly coincident with the influential eBOSS sample.

| Spectrum | Fixed 5007 chi-squared | Coadd-selected pair chi-squared | Free joint blue/red S/N |
|---|---:|---:|---:|
| DESI coadd | 87.273 | 73.948 | 3.447/7.456 |
| February | 59.215 | 59.978 | 0.951/5.063 |
| March | 76.566 | 61.160 | 4.022/5.521 |
| eBOSS | 7.755 | 11.222 | 0.075/3.944 |

The first two fits each use one line amplitude and two continuum coefficients. The last column frees both component amplitudes together. The blue evidence is concentrated in March. **As a further check**, I chose each template family on one month, froze centroid, width and any flux ratio, then refit only amplitude and linear background on the other month. February-selected single/pair predictions score 77.21/67.80 in March. March-selected predictions score 65.27/65.10 in February. This asymmetric result argues against a decisive identification. The common discovery positions and previously seen data make it exploratory. There is no calibrated significance for a grid-selected chi-squared gain. An Hbeta rival at z = 0.849845 gives -2.40/+1.61 at its predicted [O II]/5007. The [O II] rival remains viable.

### 3.4 Lensing and comparison systems

I integrated flat LCDM distances by 128-node Gauss-Legendre quadrature at H0 = 70 km/s/Mpc and Omega_m = 0.3. The efficiencies `1 - chi_l/chi_s` are 0.129344 and 0.152143. For a singular isothermal sphere, multiplying by `4 pi (sigma_v/c)^2` in radians at 257.329 +/- 20.334 km/s gives **0.247011 and 0.290552 arcsec**. Their difference is 0.043540 arcsec or 0.16618 Legacy pixel. Dispersion alone gives correlated radius uncertainties of about 0.039 and 0.046 arcsec. Substituting the eBOSS dispersion of 189.255 km/s gives 0.13361 and 0.15716 arcsec. Stellar dispersion is a proxy for the model. None of these radii is measured from an arc.

I refit the central 20 x 20 samples with a 2D Gaussian, solving amplitude and background linearly. Convolved galaxy FWHM values are 1.260, 1.508, 1.405 and 1.248 arcsec in Legacy g/r/z and SDSS plane 3. These include the galaxy. The largest Legacy residuals inside 1.5 arcsec are 2.42, 3.27 and 2.43 in units of robust scatter at radii 4 to 12 arcsec. Correlation and pixel selection matter. R 2518 sets the resolved flag to false by construction. The cutouts establish no matched multiple images. An unlensed projection remains plausible.

I checked the following primary comparisons separately from Gate V0. Ratios are my far/near efficiencies for the first two source redshifts under the common cosmology. They are distinct from an inferred multi-plane cosmographic parameter.

| System | Lens z | Sources | Confirmed planes | Source gap | Ratio | Evidence |
|---|---:|---|---:|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790) | 0.222 | 0.609, 2.035, 5.975 | 3 | 1.426 | 1.388 | Ring spectroscopy and a doubly imaged third source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 0.686 | 1.528 | Distinct arcs, counterimage and spectroscopy |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 0.428 | 1.060 | HST imaging, Keck spectroscopy and lens modeling |
| [AGEL035346-170639](https://arxiv.org/pdf/2509.15012) | 0.617 | 1.460, 1.675 | 2 | 0.215 | 1.091 | Resolved spectroscopy and a lens reconstruction |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 0.02631 | 1.176 | Unresolved aperture alignment |

There is no demonstrated gain over these benchmarks. In particular a small source gap does not demonstrate multiple imaging.

## 4. Gate V0 | R5 sections 4.3, 4.4 and 7.1

### 4.1 Sealed record and the two matrices

At `2026-12-27T16:42:24Z` both evaluators reproduce the complete frozen summary. The status is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`. The zero hit count and zero failed/incomplete checks reflect the explicit legacy outage policy. Both refresh flags are true.

- The four official VACs total 2,176 + 4,110 + 1,551 + 144 = 7,981 rows before deduplication. No 15 arcsec match is recorded. DESI ID counts are zero twice. SDSS applicability is false with null counts.
- Three Zenodo archive records and nine arXiv scans report zero, with 80 scanned files including the two mandatory PDFs. A substring search in a CSV has limited positional completeness. The saved arXiv API searches have 0, 0 and 2 entries. DataCite supplies three zero results. Zenodo gives three zeros and a topic total of 6,273 with five saved items.
- OpenAlex counts are 0, 11, 0, 5,164. The 11 vetted work numbers are distinct under independent full-string matching and decimal normalization. Crossref sample sizes are 5, 5, 0 and 5. Sampled results cannot establish exhaustive absence.
- NED supplies the cataloged foreground, type G, z = 0.648711 and reference `2024AJ....168...58D`. SkyDex lists 20 paired URLs, 43,476 blobs, 17 paths containing 0814 and two unrelated objects. This is path coverage. The zero-row Euclid Q1 cone does not establish a footprint or the absence of space images.
- The frozen SIMBAD 404/timeouts, VizieR database trouble and ADS 401 contribute **no negative evidence**. I did not refresh the target against remote services.

I compared complete, type-preserving serialized returns of R 357 to 1178 and V 910 to 1718. For each service I crossed the actual outage label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with aggregate HTTP 200, 401, 503 or 404 and the four Boolean pairs for refresh and counted-negative. For recovery I supplied both CDS HTTP 200s, null errors, both statuses `OK`, counts 0/0 or 1/0 and successful text. I retained the real ADS endpoint. These are synthetic inputs.

| Label | Valid CDS tuples, HTTP / refresh / negative | Valid ADS tuples |
|---|---|---|
| Actual unavailable label | 503 or 404 / true / false | 401 / true / false |
| Recovered zero | 200 / false / true | 200 / false / true |
| Positive | 200 / false / false, review | 200 / false / false, review |

**48/48 CDS and 48/48 ADS matched expectations in both programs**, with four and three valid combinations respectively. A valid hit still requires review. The true CDS outage omits optional aggregate fields. Recovery of one service leaves the other open. Recovering both clears both flags. All 255 nonempty subsets of missing required endpoint keys failed. Each of the eight endpoint keys inserted singly into the original outage failed. An isolated positive count at either endpoint reached review. Removing, duplicating in place or appending each of the 34 catalog, paper, archive and API records produced 102/102 invalid results per implementation.

For the exact mixed outage I preserved the original aggregate and added only `simbad_http_status=200`, `simbad_error=null` and `simbad_hits=1`. Both implementations returned one hit, one failure, invalid receipts, unknown CDS and `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW`. Full regeneration correctly yielded B/E1, G7 alone false. Hygiene and two 24/24 cold builds passed with 0 B stderr at 338.180 and 338.340 MiB under test digest `31bdf2e3f45350272687adeee5df2ccaf4abed4bd01531ad20ea89d8eb0cea11`.

### 4.2 Endpoint text against structured status

I changed each required endpoint text in turn while keeping both structured records successful with zero hits. The two programs agreed in every case below.

| Text or field alteration | Outcome |
|---|---|
| `HTTP 429 Too Many Requests`, `HTTP 400 Bad Request` or `HTTP 403 Forbidden. Query failed.` | Invalid, CDS stays open |
| `HTTP 200 VOTable QUERY_STATUS=ERROR, database unavailable` or `HTTP 200 VOTable QUERY_STATUS=OVERFLOW` | Invalid |
| Initial OK then trailing `QUERY_STATUS=OVERFLOW` or `QUERY_STATUS=ERROR` | Invalid |
| Initial OK then literal truncation, or XML INFO OK followed by a table and INFO OVERFLOW | Invalid |
| Structured ERROR, OVERFLOW, lowercase ok, null, integer 1, non-null error, complete false or truncated true | Invalid |
| `HTTP 200, no errors` or `HTTP 200 VOTable QUERY_STATUS=OK` | Valid, CDS cleared |
| `HTTP 200 VOTable QUERY_STATUS = OK` | Invalid, false rejection |
| `HTTP/1.1 405 Method Not Allowed` or `HTTP/1.1 501 Not Implemented` | **Valid, false clearance** |

Actual fresh-pin CLIs on the 429, 400, overflow and trailing overflow fixtures with stale products stopped at the Gate V0 join with rc 2 and empty stdout. Regenerating 429 and trailing overflow gave B/E1 with only G7 false. The benign success regenerated A/E2 with ADS alone pending. These close the literal R5 examples. [IVOA DALI 1.1 sections 4.4.1 and 4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) explain why a final status after the table matters.

**Blocking counterexample.** The following change to a fresh copy of the receipt suffices. The policy note is retained. The inconsistency is in the required endpoint evidence, inside the stated reconciliation scope.

```python
d = g["simbad_and_vizier_status"]
d.update(
    status="REACHABLE_ZERO_HITS", http_status=200,
    refresh_required=False, counted_as_negative_evidence=True,
    simbad_cds="HTTP 200, no errors",
    vizier_cds_and_mirrors="HTTP/1.1 405 Method Not Allowed",
    simbad_http_status=200, vizier_http_status=200,
    simbad_error=None, vizier_error=None,
    simbad_hits=0, vizier_hits=0,
    simbad_query_status="OK", vizier_query_status="OK",
)
```

1. R and V return valid receipts, zero hits, zero failures, no issues and `cds_refresh_required = false`. [RFC 9112 section 4](https://www.rfc-editor.org/rfc/rfc9112.html#name-status-line) uses a version before the code. [RFC 9110 section 15.5.6](https://www.rfc-editor.org/rfc/rfc9110.html#name-405-method-not-allowed) defines 405 as refusal of that method for the resource. It cannot certify a completed query.
2. The release pin rejects the changed copy. With test pin `d0947c902647db0755f1943542e9cf8cd41e71fa8c1538c804889a3590583b94` the stale A/E2 products fail the summary join. The diagnostic reports an empty issue list because the changed status itself is being treated as valid.
3. Full R regeneration returns 0 with empty stderr, A/E2, 7/7 and `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH`. Follow-up requests only ADS. Hygiene and two 24/24 cold builds pass with 0 B stderr at 338.422 and 338.406 MiB under `24b1c83a2168265598052222ad4ec0566174cf83a99b2afcc079a5eee72cccff`. This last result is reproducible semantic failure.

R 91 to 106, 327 to 345 and 1004 to 1084 and V 152 to 164, 864 to 879 and 1544 to 1627 combine a regex for HTTP immediately followed by optional whitespace and digits with a finite list of bare codes and words. In a syntax sweep of 400 through 599, zero of 200 unversioned `HTTP nnn` strings passed, but **190 of 200** `HTTP/1.1 nnn` strings passed. The sweep counts numeric strings, including unassigned codes. The named 405 and 501 suffice. In the opposite direction the non-OK lookahead can backtrack over whitespace after `=`. Even “no truncation” and “400 rows, no errors” tripped substring checks. Derive a single transport outcome and a final complete query outcome, render summaries from them, and reject discordant or unparseable evidence. Adding individual status words will leave the same failure class.

### 4.3 Work identity and meaningful samples

The requested LF mutation sets the last vetted ID to the first, `https://openalex.org/W2061616354`, plus a decoded LF. Both evaluators flag malformed vetting and an unvetted result. The CLI with test pin `7751a0bb1111809032922dcd84beadba9cf4dc73ca7c021f45ed658bb7702442` rejects stale products at the Gate V0 join with rc 2 and empty stdout. C48 passes. A leading-zero duplicate also fails the vetted set. A changed top identifier on the 11-work query that has no vetted match routes to review. The baseline has 11 distinct numeric works.

Both evaluators reject the exact arXiv topic lists `[{"title": ""}, {"title": ""}]` and `[entry0, entry0]`. Their issues distinguish malformed and duplicate entries. Both stale-product CLIs fail at the Gate V0 join. Partial regeneration on these two and on the LF case yields B/E1 with G7 false and `POLICY_OK`. Blank titles, missing identifiers and exact duplicate records fail on arXiv, Zenodo and Crossref. The saved real samples have usable titles and distinct IDs in each tested list. Target-title aliases require review.

**Residual identity gaps.** Vetted numeric uniqueness and topic uniqueness use different operations. In `openalex_queries[3].top_items` I replaced only the last ID by `https://openalex.org/W07252449992`, the first number `7252449992` with one leading zero. The first and last titles differ. R 943 to 955 and V 1483 to 1497 compare raw topic strings. Both return the clean summary for five strings representing four numbers. Full regeneration with test digest `d30b2d917a19d0587ff7f9a1c234bd5dbfe10c3f32de4438dad782016943f306` preserves all nine original products and passes hygiene. This does not invalidate the actual 11-work join. It disproves a blanket canonical uniqueness claim.

Likewise changing only the second arXiv ID to the first with HTTPS replacing HTTP passes, as does `http://arxiv.org/abs/?`. The pattern checks a non-whitespace suffix and the set compares whole URLs (R 46 and 765 to 789, V 90 and 1312 to 1334). Duplicate titles alone with different identifiers pass Zenodo and Crossref. Both require nonempty titles. Zenodo enforces ID uniqueness and Crossref enforces stripped, case-insensitive DOI uniqueness. Identical titles can occur on distinct records. Clarify that scope or enforce the promised title rule. None of these synthetic records establishes actual prior publication.

## 5. Decision table and generated statements | R5 sections 5.4 and 7.2

### 5.1 Seven reachable codes

R 1562 to 1592 and V 1721 to 1745 have identical parsed decision bodies after removing docstrings. I compared the complete returned tuples over all 8,192 Boolean inputs. I also checked an independent ordering of the branches on the 3,072 consistent states. Agreement implies presence, and G2 equals the conjunction of agreement, separation, the two companion predicates and the active veto result.

| Verdict code | Grade | All / consistent states | Regenerated witness |
|---|---|---:|---|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4096 / 1024 | Replace both coadd peak windows by model |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2048 / 1024 | Integer Redrock warning 1 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 / 1 | Sealed or injected 3100 km/s |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 / 8 | Erase B [O II], Hbeta and 4959 in coadd |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1016 / 984 | 2500 km/s or continuum disagreement |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 / 1 | Mixed CDS record |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 / 30 | Zero eBOSS B residual |

All seven witnesses passed document mode at the expected grades. The helper trusts the supplied value of G2. Of 32 abstract success states, 31 contradict the derived predicates. The callers compute G2 (R 2538 to 2562 and V 3040 to 3062). Exhaustive agreement of that helper alone does not establish correctness of the callers.

I recover all 7/7 frozen gates. G1 uses both instruments' flags, DESI delta chi-squared at least 500, normalized redshift difference below 0.001, direct Dn4000 at least 1.4 and Ca H at most -3. G2 requires each principal RR and direct score at least five, separation at least 3000 km/s, both A companions and at least one B companion at three, and passing active ratio vetoes. Peak presence alone uses either principal method per system. G3 requires all five joint groups at two, both months at four, both omission minima at five and at least 12 positive B exposures. G4 tests eBOSS B at three. G5 checks the matched skies and 747. G6 compares galaxies, RR/FS principal scores and the joint shift count. G7 checks lensing and benchmark limits, resolution and space-imaging flags, receipt validity and absence of hits. The open services are separately disclosed.

### 5.2 Regenerated wavelengths and continuum choices

I retained the original flux and A, moved the tested B redshift to `(1 + z_A) * exp(dv / 299792.458) - 1` and added normalized profiles at rest 3727.092, 3729.875, 4862.683, 4960.295 and 5008.24 with integrated fluxes 2, 2, 3, 4/2.98 and 4. The coadd and all r and z cframes use instrumental sigma 1 Angstrom, eBOSS 1.47 and double flux, with 49 km/s intrinsic width. The velocity series used `--no-plots`. Each returned 0, empty stderr, identical verdict twins, a partial marker and `POLICY_OK` in document mode. These synthetic tests carry no discovery weight.

| Input km/s | B RR / direct | eBOSS B | Usable / masked blue | Omission minimum | 745 B | Failed gate / outcome |
|---:|---:|---:|---:|---:|---:|---|
| 2500 | 20.879 / 22.415 | 8.412 | 15 / 0 | 6.215 | 0.23 | G2, ambiguous |
| 2999.99 | 24.288 / 23.119 | 9.234 | 17 / 2 | 6.139 | 0.28 | G2, ambiguous |
| 2999.999999999 | 24.288 / 23.119 | 9.234 | 17 / 2 | 6.139 | 0.28 | G2, ambiguous |
| 3000 | 24.288 / 23.119 | 9.234 | 17 / 2 | 6.139 | 0.28 | none, candidate |
| 3000.01 | 24.288 / 23.119 | 9.234 | 17 / 2 | 6.138 | 0.28 | none, candidate |
| 3100 | 24.482 / 22.977 | 7.786 | 16 / 0 | 5.883 | 0.84 | none, candidate |

At 2999.999999999 the effective value is 2999.9999999989695 and the claim prints `dv=2999.9999999990 km/s < 3000.0 km/s threshold`. Section 3 also prints a strictly sub-threshold value. At 3000 the computed 3000.0000000000236 passes. The formatting helpers R 1595 and V 1866 matched for the first 10,000 representable values below each of 3 and 3000, at both starting precisions of one and two decimals. Every formatted value reparsed below its cut.

I screened report, claim and follow-up for `8995.21`, `8994.98`, `8988-8997`, `6694-6699`, `8734`, `8909`, `0.92`, `6694-6700`, `8988-8998` and `8995.2 A`. None survived in the shifted cases. At 2500, 2999.99 and 3100 the rival centers in follow-up are 8937.7, 8952.6 and 8955.6 Angstrom, with red windows 8930-8940, 8945-8955 and 8948-8958 respectively.

| Additional isolated or combined change | Measured response |
|---|---|
| 74% B coadd residual | RR/direct 5.176/4.810. G2 and G6 fail, ambiguous |
| Add height 0.10, sigma 1.8 Angstrom Gaussian to RR model | RR/direct 4.642/6.628. G2, G3 and G6 fail, ambiguous |
| B width 55 km/s | RR 7.007, eBOSS 3.962 |
| Clear the three eBOSS blue masks with weight 4 and model flux | 20 usable samples, zero masked blue, S/N 3.858 |
| Add 20 inside 2 Angstrom at B on 745 in all 14 exposures | Ratio 222.93, still an uncalibrated diagnostic |
| Combine width, masks and 745 spike | All three changes present, 7/7, `POLICY_OK` |
| Set A 4959 inverse variance to 170 inside 3 Angstrom | Core/ring 1.003, veto active and failed, G2 false, “active-veto” in section 5 |
| Zero weight on the influential eBOSS sample only | 2.68, G4 and G6 false, control-limited |

### 5.3 Ties, threshold loss and missing support

The decisive code is R 2159 to 2192 and 2978 to 3052, mirrored in V 2195 to 2269. I varied only the eBOSS B fit window, within 24 Angstrom of the exact center, on fresh copies. Every successful case below returned rc 0, **0 B stderr, zero leftover `.stage_*` directories and `POLICY_OK`**. Both verdict files agreed.

| Input | Build | Result |
|---|---|---|
| Flux set to model, weights preserved | Full | S/N 0, minimum 0, 17 ties and 17 below three. G4, G5, G6 fail |
| All window weights zero | `--no-plots` | Zero samples, null fit and minimum, B/E1, partial marker only |
| All window weights zero | Full | Same numerical result, B/E1, all plots generated, no marker |
| Scale residual by 2.9999 divided by baseline raw S/N | Full | 2.99989997500624, G4 alone fails. Section 4 prints `S/N = 2.9999` |
| Keep the nearest eight good samples | Partial | Fit unavailable below nine, B/E1 |
| Keep the nearest nine good samples | Partial | S/N 3.662, no valid eight-sample omissions, jackknife explicitly unavailable |

The full all-zero report says `already below 3.0 prior to omission` and “tied across 17 pixels” after rendering. There are zero occurrences of “sensitive to” or “dropping”. The genuine sealed threshold crossing retains the 3.95 to 2.68 statement. With no support the report shows zero usable pixels and the terminal result is `N/A`. The zero-weight full copy passed complete hygiene under `847fe6e87cdd56e06bbefb5a346f48677ebc44a5f39ebc2821bc333d5458cf53`. R 3427 to 3468 and 3877 to 3917 now handle the plotting and terminal paths and protect stage cleanup.

**Precision scope.** The R5 contradiction next to the explicit `>= 3.0s` denial is gone. For the 2.9999 test, the control comparison also uses 2.9999. The table still prints 3.00, the two-decimal summary is 3.0 and stdout ends with `SDSS_B5007=3.00s`. R 2825 and V 2393 also specify two decimals for the CSV. These are rounded displays. The claim that *every* printed value stays strictly below the cut would be too strong. A short rounding legend or consistent boundary formatting would avoid misreading the terminal result.

## 6. Structured preflight | R5 sections 6.2, 6.4 and 7.3

### 6.1 JSON and master inputs

I inserted 12 traps separately in each of the three mandatory input JSONs. These were NaN, both infinities, 1e999, integers just beyond each sign of 10^12, duplicate keys after unescaping, escaped forbidden dashes in a key and a value, a leading zero, a trailing comma and an invalid separator. R input validation and V's complete hygiene rejected **36/36 each**. NaN in each input also failed the actual R and V CLIs with rc 1 and 2, respectively. Finite representability, unique keys, the integer cap and forbidden characters add policy restrictions to [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html).

**Function boundary.** R 1523 to 1529 parses all three, and V 3304 to 3359 checks all six JSON files and calls provenance and policy. V 2411 to 2423 loads only master and Gate V0 inside `validate_verdict_and_metrics_policy`. With NaN solely in provenance, the bare document call returned `POLICY_OK`. Use the complete V preflight to claim three-input coverage. This is the same qualification as in R5.

R 1395 to 1503 and V 641 to 750 validate the native operands. For the following 18 mutations I checked both helpers, document policy, a real fresh-pin V CLI and a real R CLI on copies with renewed sibling custody. All 18 produced field-specific failures in both programs, R rc 1 before product generation and V rc 2 with empty stdout before cold replay.

| Changed input | Cases | Result |
|---|---:|---|
| `imaging_meta.ls_dr10_img`, convert each of `crval1`, `crval2`, `crpix1`, `crpix2`, `cd1_1`, `cd2_2` separately to its decimal string | 6 | Strict finite real failure on each field |
| `desi_fastspecfit_meta.dn4000 = 30` | 1 | Out of catalog bounds in R and V |
| `rr_zwarn=false`, `zwarning=false`, `coadd_fiberstatus=0.0` | 3 | Strict integer failure |
| Numeric strings for exposure MJD, RA, eBOSS MJD and catalog break | 4 | Type failures |
| Wrong UTC day, mismatched coadd target ID, RA and Dec | 4 | Date or identity mismatch |

The catalog value is 1.7594243288040161. Both helpers accept 0.5 and 5.0 and reject the adjacent floating values outside those bounds. A metrics-only change to 35 fails the master mirror. The README and red team disclosure explicitly distinguish the bounded catalog copy from the independently measured **1.74965** used by G1. The range is a schema constraint. It supplies no independent extraction of the catalog entry.

I also tried a decimal string and a Boolean separately at every numeric leaf of the master. Both helpers rejected 352/426 substitutions. The 74 accepted substitutions are the two changes at each of 37 auxiliary positions in `sn_median_all`, `cmodelmag_ugriz`, `objid` and the four image `shape` arrays. The fit, clock and WCS operands at issue passed the strict-type tests. R checks actual image array dimensions separately. The UTC string validator checks a day prefix. I checked the actual sub-day stamps independently in section 3.

### 6.2 Internal arithmetic and restored regression coverage

I altered the metrics and regenerated the canonical Markdown from those metrics before submitting the pair to V. This isolates internal checks from simple mismatches against stale text. The sealed B minimum is 2.6825534822891974 and its count below three is one. The sealed 745 B numerator and background MAD are 0.08314771354863686 and 0.09008856815351172, giving 0.9229552123300752.

| Alteration | Preflight result | Test SHA-256 prefix |
|---|---|---|
| Set `n_drop_below_3 = 0` | Internal contradiction, also C51 | `ebf62484f42f9854` |
| Set `n_masked_blue_wing = 500` | Count out of range | `bc11b8a123f9fdb7` |
| Set only displayed `core_peak_over_mad = 222.93` | Ratio/rounding mismatch | `73232dc8f2ff5f0b` |
| Set raw and displayed ratio to 222.93 | Ratio/rounding mismatch, also C52 | `b97efa4f36ae354d` |

All four also failed complete hygiene and fresh-pin CLIs, rc 2 with zero stdout. V 2757 to 2797 rejects minimum 3.2 with count one, more tied minima below three than omissions below three, and masked counts -1 and 11. V 2908 to 2935 rejects an altered raw numerator and negative background MAD. The positive spike test in section 5 explains why a genuine changed numerator can produce 222.93.

**Blocking arithmetic counterexample.** R 2115 to 2128 substitutes 0.0 for the ratio whenever MAD is zero. V 2917 to 2935 allows zero and applies the same fallback. A quotient with zero denominator has no finite measured value.

- First I left the spectra alone, kept the positive numerator, changed both MAD and both ratio fields to 0.0, then rebuilt the report. Policy and hygiene accepted `641d7019db61760be7b5c07a86865e329895f33998bff0657b1c15f60da81d8c`. The first cold comparison correctly failed on exactly `REPORT.md` and `outputs/verified_metrics.json`.
- I then created the condition in the array itself. For every exposure I set `adj745_z_flux` to zero within 25 Angstrom of 8995.2100564, then to 20 within 2 Angstrom. Status, weights, target spectra and the rest of the window were unchanged. The entire background annulus from 8 to 24 Angstrom is flat. The core excess is 20 and MAD is 0.
- The release pin rejects that copy. Full regeneration returns 0 with empty stderr, A/E2 and 7/7. Both raw and displayed ratios are 0.0. Section 5 reports `0.00` for B. Hygiene and two 24/24 cold builds pass at 337.934 and 338.414 MiB with zero stderr under `d197dcb91adab5120dbf8c45eff468bdd9e69cc2fa7f40412a0d759be691836c`. The diagnostic is uncalibrated even with a nonzero MAD. A degenerate background should produce an explicit unavailable value or a controlled rejection.

**A second internal inconsistency.** With only `n_masked_blue_wing = 1`, the report still locates that single pixel between two different extrema, 8988.8 and 8992.9 Angstrom. Policy and hygiene pass under `793a2c6f8f058c404754d1ce59381aa8490401856bbd846cc9b5aec2a5fbd208`. Cold comparison catches the two edited products. The explicit 0 to 10 rule holds. For one sample the extrema must agree at the displayed precision, independently of any grid. I could also replace all four minimum fields by null and both tie/drop counts by zero with 17 samples. Preflight allows that unavailable state. Without refitting, the verifier cannot infer every fit failure from the count. Recording the number of successful omissions would distinguish missing support from an unreported test.

### 6.3 Frozen fiber assumption

The specified R5 attack is closed. With all 14 `adj745_z_fstat` values set to integer 0 and all 12,250 z weights made positive, R fails at 1546 to 1547 before generation. A separate 747 z status of 512 also fails at 1548 to 1549. Both return 1, no stage, with a specific hardware exception. With renewed test pins and stale products, V's document and hygiene calls accept the still-canonical interpreted metrics. Actual `--all` fails during the first cold rebuild with the corresponding R error. V 2893 checks the metrics-side status lists and count. V has no independent NPZ status reader in standalone mode. This distinction matters for the phrase “both programs”.

The pre-conversion hardware guarantee has a limit. R calls `int(x)` on z statuses before comparing them. Replacing the 14 z statuses of 745 by float64 512.75 while keeping weights zero is accepted and reported as 512. Full generation returns 0 and retains all nine original products under `77ffdd83f1d621827f2102e13e184254a1731ae5708c51c05ad0ad8e9fa163b5`. Separately changing only 745 r status to 0 with positive r weights, or only 747 r status to 512, also retained the nine products. R consumes the r arm for A [O II] but checks frozen status only in z. All these altered arrays fail the real pin. Require integral status arrays before conversion and state the arm scope explicitly, or check both when asserting hardware state across the bundle.

### 6.4 Summary, geometry and documents

The sealed summary and V's expected set both have exactly 45 keys. I tested structured changes separately from the rendered report. The following counts are independent of T and C.

| Test family | Rejections |
|---|---:|
| Delete, mistype or materially change each summary member and add a key | 136/136 |
| Verdict key removals and changed claim or follow-up | 18/18 and 2/2 |
| Flip each gate on either side or both sides, with totals changed | 21/21 |
| Gate V0 Boolean/integer swaps, invalid night types, three foreground flags | 21/21, 9/9 and 9/9 |
| Five clock fields per exposure, reversed orders, monthly counts and durations | 70/70, 2/2 and 4/4 |
| Remove or change rest wavelengths, change raw/display DESI and displayed eBOSS centers | 40/40 |
| Geometry fields, cosmology and four benchmark rows | 20/20, 3/3 and 40/40 |
| Extra outer 745/747 keys, missing or extra inner keys, invalid status lists | 2/2, 48/48 and 6/6 |
| DoF type or value changes for A and B, negative/Boolean/nonfinite chi-squared in four fields | 14/14 and 16/16 |
| Missing CSV, single edits to all cells including headers and blanks | 1/1 and 117/117 |
| Edit each nonblank report line, append structural or hidden content, drop final LF | 68/68, 10/10 and 1/1 |

I separately confirmed recursive type discrimination for nested `False` versus `0`. Invalid counts included NumPy integer, timedelta, datetime and array, Boolean, float, numeric string and nonfinite values. Both principal fits have 60 usable pixels and 57 DoF. V 2937 to 2957 requires strict positive integers equal to `n_pix - 3` and finite nonnegative chi-squared. I rebuilt the R5 `b5007_dof` attack that closes a code span, injects a false eighth H2 claiming E4 and reopens the span. It rendered eight H2s. The policy rejected DoF, and the HTML check independently rejected heading structure.

The clean output rendered with Python-Markdown 3.10 tables and a separate html5lib 1.1 parser. I found exactly one H1, the exact seven H2 titles in order, and five visible tables of 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2 including headers. All **213/213** cells matched the ordered Markdown contents. Only right-alignment styling appeared. No optional cmarkgfm was installed. V 1828 to 1863 and 3204 to 3301 also compare the canonical text and metric-derived table content.

## 7. Conditions for reconsideration

1. Close the versioned HTTP false clearance and derive the evidentiary endpoint summaries from the same parsed transport and complete query results. Preserve both service matrices, mixed-hit review, final DALI status and benign success cases.
2. Apply canonical identity comparisons consistently within each work sample, including OpenAlex topic IDs and alternate arXiv URL schemes. Specify exactly what is promised about titles, external pin spelling and provenance ingestion by individual entry points.
3. Treat zero background MAD as unavailable or fail explicitly. Reject a single masked sample with unequal extrema. Check the hardware array type before conversion and align the arm and preflight documentation with actual coverage.
4. Preserve all six releases. Any revision should have its own external pin, the same visual regression controls, repeated rollback and drained whole-job tests, and explicit regressions for the above inputs.

For physical promotion, use spatially resolved spectroscopy covering both proposed [O II] pairs, 8606, 8734, 8779, 8863, 8909 and the full 8988-8998 Angstrom region. Test velocity and spatial coherence, the blue component, sky subtraction and aperture-dependent flux. Use high-resolution imaging with PSF and lens-light subtraction, matched repeated images and a reconstruction against an unlensed projection. Refresh CDS and authenticated ADS before priority claims. Independent validation remains necessary for E3.

**Closing control.** The original and closing inventories agree on 144/144 files by relative path, byte count, file identity, creation and modification timestamps and SHA-256. All six manifests were reconstructed again. The only deliverable is this report. All temporary work was confined to `D:/tmp_astra_j0814_r6/` and the directory was removed. Nothing was published or pushed.

The largest reparse-excluding sample of scratch file allocation was **60,362,752 B** with sizes rounded up to 4,096 B on NTFS, below 100,000,000 B. An earlier path walker counted the same files repeatedly through the deliberate ancestor junction and reported 227,364,864 B of path lengths during that probe. The junction referenced existing scratch files and allocated no copies. That path sum is invalid as disk use. The corrected monitor skipped reparse points. These are sampled disk figures. Job memory peaks are kernel measurements.

The named R5 fixtures now pass under their stated checks. The versioned HTTP false clearance and the generated zero-denominator ratio are reproducible failures within the declared policy. Neither erases the measured spectroscopic alignment.

VERDICT: ASTRA_NEEDS_FIX
