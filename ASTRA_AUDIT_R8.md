A . E2 . [OBJ]

# ASTRA_R8 independent P2 referee report for WISEA J081452.91+340029.1

28 December 2026 | Revision 8 | schema_version `1.0` | DESI TARGETID `39632960101548185` | SDSS eBOSS `9358-57749-0405`

## 1. Decision and scope

**I withhold P2 certification and retain the candidate.** The sealed measurements support `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` at RA 123.72049673 deg, Dec +34.00803513 deg. I independently reproduce all seven gates under the bundle's stated rules. My E2 applies to the recurring spectroscopic pattern. The second redshift assignment remains vulnerable to a different line identification. Gravitational lensing stays strictly **E1**, with zero confirmed lensed source planes, `benchmark_beaten = null` and `published_or_pushed = false`. Priority remains open at CDS and authenticated ADS.

**Level 1 passes.** All eight seals matched. Both outer jobs drained below 400 MiB. All cold outputs matched. **Level 2 still permits a material false clearance.** On fully regenerated counterfactuals both programs accepted an explicit final XML overflow or a plain assertion of one prior-art match as zero hits. Either removes the CDS follow-up obligation. The failure survives cold reconstruction. A separate reporting defect permits false comparisons at equality and rounded ties. The supplied external pin rejects the changed trees. I found no evidence of alteration or a hidden positive receipt in the release itself.

| [R7 condition](ASTRA_R7_J0814_TRIPLE_Z_AUDIT.md) | R8 determination | Evidence here |
|---|---|---|
| 4.3 and 7.1, recovery and outage routing | Named regressions and 12-key guard pass. General recovery fails. | 4.1-4.5 |
| 4.4 and identity part of 7.4 | Modern IDs, nonempty OpenAlex samples, joins and Crossref comment pass. Old-style range needs qualification. | 4.6 |
| 5.3 and 7.3, truthful comparisons | Exact A 4959 failure repaired. Universal claim fails. | 5.2-5.3 |
| 6.3 and 7.2, arrays | All 27 members, four lengths and both arms pass. | 6.2 |
| 6.4 and numeric part of 7.4 | Named redundant fields, schemas and documents pass. Isolated control statistics remain custody-only. | 6.3-6.4 |

I read the preceding audit and the R8 [README](bundle_p2_j0814_triple_z_v8/README.md), [science report](bundle_p2_j0814_triple_z_v8/REPORT.md), [Gate V0 report](bundle_p2_j0814_triple_z_v8/GATE_V0_REPORT.md), [red-team audit](bundle_p2_j0814_triple_z_v8/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v8/VERDICT.json), [generator R](bundle_p2_j0814_triple_z_v8/reproduce_all.py) and [verifier V](bundle_p2_j0814_triple_z_v8/verify_offline.py). R and V line references below are to the pinned files. I compared the [metrics](bundle_p2_j0814_triple_z_v8/outputs/verified_metrics.json) with independent array calculations. I used finite enumeration where possible, adversarial changes elsewhere and direct replay for the release. Claims about unbounded input languages remain subject to counterexamples.

## 2. Level 1. Sealed bytes and execution

### 2.1 Independent inventory

I enumerated literal ASCII paths, checked lexical ancestors and NTFS reparse attributes, required regular files with one link, and rebuilt each manifest in sorted order with two spaces and LF. I compared the reconstructed bytes with the file and hashed the file against the supplied external digest. Each tree contained only `data`, `figures` and `outputs` as directories. Each had 23 payloads, one manifest, matching verdict twins and zero caches.

| Release | Files | Total bytes | Matched external SHA-256 of SHA256SUMS.txt |
|---|---:|---:|---|
| 1 | 24 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 24 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 24 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 24 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |
| 5 | 24 | 8,680,512 | `e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc` |
| 6 | 24 | 8,714,010 | `af93faa8dd3b78360f6c5ff85c84929261484a11f0074fedc78bb2a117401344` |
| 7 | 24 | 8,734,980 | `a0522f4cf610e1e65ca9cb9300da905bca3c1f5d54f2f2de87b2e04f2d4584f3` |
| 8 | 24 | 8,760,374 | `ffae44a6e8c916331e0d0925fa56080a04d82f2420a399cf5822aa4d33b065f8` |

R8 is under 40,000,000 B. Independent UTF-8 decoding, duplicate-aware JSON loading, finite-number checks and recursive string inspection gave **6/6 valid JSONs**, zero raw U+2013/U+2014 sequences across 14 text files and four PNGs, and zero such decoded characters in JSON keys, values or PNG metadata. I verified the four PNG containers and decoded the rasters. V 3531-3586 checks text and JSON. My PNG check was separate. The other six files are binary NPZ archives.

Direct comparison with R7 gave **14/14 required matches**. `REPORT.md` also matches, for 15 total. The nine `data/` files, [line table](bundle_p2_j0814_triple_z_v8/outputs/line_measurements.csv) (SHA-256 `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`) and all four figures are identical.

| Figure | Native dimensions | SHA-256 prefix | DPI |
|---|---:|---|---:|
| Spectra | 4050 x 2910 | `f892114e976df9c4` | 299.9994 |
| Persistence | 3960 x 2460 | `d71b9d8da146e211` | 299.9994 |
| Controls | 3960 x 2400 | `b4d9a9c8f4920646` | 299.9994 |
| Imaging and geometry | 4140 x 2430 | `c71847c329837314` | 299.9994 |

### 2.2 Scope of acquisition custody

I recomputed all **8/8** sibling lengths and SHA-256s. I reconstructed 28 iron cframe URLs from the 14 master NIGHT and eight-digit EXPID pairs for r1 and z1. I separately constructed the two iron healpix URLs, FastSpecFit v4.0, SPARCL, three DR17 spectra products and four cutouts. I matched all **39/39** HTTPS strings, including query parameters and order. Filenames, URLs and full lowercase 64-hex digest strings were each unique. Declared upstream sizes total 2,291,133,405 B.

I made 251 independent changes, one at a time, in [the receipt index](bundle_p2_j0814_triple_z_v8/data/acquisition_provenance.json). V 821 ff. rejected 16 wrong sibling lengths or digests, six changes per upstream row (LF on digest, URL suffix, duplicate row, filename, URL or digest) and an exchange of two SDSS URLs. A fresh, unique, syntactically valid 64-hex digest in row 0 passes the receipt checker in isolation. The pinned manifest rejects that edit. This is the expected boundary. The release authenticates the recorded digest. It does not remeasure a remote stream during offline replay.

### 2.3 Filesystem and transactional tests

Before resolving paths, V 502 ff. checks the lexical root and its ancestors. V 618 ff. checks the literal inventory, link counts and raw `\A[0-9a-f]{64}\Z` pin. V 3773 ff. repeats the file checks against the 24 sealed hashes. For **each of 24 paths** including the manifest I appended a byte, deleted the file and added a second hard link outside the test tree, restoring the original between trials. Both preflight and post-replay checks rejected all **72/72** broken states, plus an extra directory, `__pycache__` and `output\u017f` with an actual long s. The last name casefolds to `outputs`. Both accepted the restored control.

Ten malformed pin strings failed the direct check. Real CLI checks with leading and trailing spaces, upper case, terminal NBSP, tab, LF or CR also failed at the format diagnostic, rc 2, empty stdout. The root and ancestor junction tests failed before manifest interpretation. These probes test static NTFS states. I make no claim of safety against an active filesystem race.

I used nine distinguishable old/new products and injected a fault at each `_commit_staged` setting 0 through 8. All nine recoveries restored all nine old values with no staging residue. I separately seeded a transaction journal, old backups, staged replacements and damaged destinations. `_recover_interrupted_tx` restored the old products. These tests complement the built-in replay and rollback controls.

### 2.4 Two independent outer jobs

Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8. I used an external x64 PowerShell and C# harness. Each job had a fresh verified copy, private TEMP, TMP, TMPDIR and Matplotlib directories, user site disabled and OpenBLAS, OMP, MKL and NumExpr at one thread. HTTP, HTTPS and ALL proxies pointed to loopback port 9. AST and import inspection found no network or astropy imports or warning filters. The proxy setting is a precaution. No OS packet isolation was assumed. Standards and comparison papers were checked separately from the offline measurements.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin ffae44a6e8c916331e0d0925fa56080a04d82f2420a399cf5822aa4d33b065f8
```

I verified the Win32 structure sizes and offsets, then tested the capture with an exit-2 probe that wrote different five-byte records to stdout and stderr. I created an unnamed job per run. I launched Python with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004), assigned it to the job, verified membership and one active process, then resumed its thread. I polled basic accounting with 10 ms sleeps until `ActiveProcesses == 0`, waited for the parent handle, checked zero again and read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the extended limit information. I ran one top-level Python workload at a time. The unmodified verifier starts its own required children. The process column gives kernel total, maximum observed active and final active.

| Run | PID | 28 Dec 2026 UTC | Seconds | Polls | Processes | rc | stdout / stderr B | Peak B | MiB | Headroom B |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| Verify 1 | 39928 | 09:00:36.729 to 09:06:12.458 | 335.728 | 21,980 | 145 / 3 / 0 | 0 | 1,594 / 0 | 412,835,840 | 393.710938 | 6,594,560 |
| Verify 2 | 25456 | 09:06:12.740 to 09:13:16.051 | 423.308 | 26,851 | 145 / 3 / 0 | 0 | 1,594 / 0 | 413,929,472 | 394.753906 | 5,500,928 |
| Direct 1 | 22868 | 09:13:16.612 to 09:13:35.632 | 19.019 | 1,134 | 2 / 2 / 0 | 0 | 130 / 0 | 363,270,144 | 346.441406 | 56,160,256 |
| Direct 2 | 41240 | 09:13:36.364 to 09:13:55.252 | 18.889 | 1,009 | 2 / 2 / 0 | 0 | 130 / 0 | 363,683,840 | 346.835938 | 55,746,560 |

**Both required jobs pass** the 419,430,400 B limit. The smaller margin is 5,500,928 B (5.246094 MiB). This is host-specific. The lower child peaks alone would be insufficient evidence for the outer limit.

| Parent | Cold 1 MiB / seconds | Cold 2 MiB / seconds | Counterfactuals | Negative CLI cases | stdout SHA-256 prefix |
|---|---|---|---:|---:|---|
| Verify 1 | 340.035 / 12.38 | 339.953 / 11.90 | 19/19 | 67/67 | `a800ed9f6e3a16c2` |
| Verify 2 | 340.270 / 12.33 | 340.125 / 11.97 | 19/19 | 67/67 | `d7fb8e92bdfd9fe6` |

Both streams end in `ALL_CHECKS_PASSED`. Each names T1 through T19 in order. V 3797-3839 copies the tree, deletes all nine generated files, checks exit, stderr and memory, then verifies the whole 24-path inventory and the documents after each cold build. All four internal checks returned 24/24. The surrounding verifier copies were byte-identical to the release before and after each job. I also made two fresh 15-file inputs and ran `reproduce_all.py` with both warning switches in separate drained jobs. Their stdout SHA-256 prefix was `fbfc7dea102eef0c` in both cases. I read and compared every byte of the two rebuilt trees with the original and each other. **Sealed == Cold 1 == Cold 2 for 24/24 paths**, including all four figures and the manifest.

### 2.5 Control attribution

I inspected the actual list and subprocess checks in V. There are exactly 67 consecutive IDs with nonempty expected diagnostics. V 4813-4828 requires rc 2, empty stdout, the verification failure marker and the expected diagnostic. Several receipt cases use the summary mismatch as their stage. Merely changing the recovery state can trigger that stage even when `issues=[]`. I checked the semantic result separately in section 4.

| Actual ID in R8 | Actual exercise |
|---|---|
| C60 | XML decimal-reference OVERFLOW |
| C61 | Plain incomplete response |
| C62 | Legacy outage with false SIMBAD completeness |
| C63 | arXiv month 13 |
| C64 | Positive OpenAlex topic total with empty sample |
| C65 | A 4959 inverse-variance copy in the doublet object |
| C66 | Empirical formal S/N copy |
| C67 | A 4959 median core weight set to 10000 |

This differs from the requested shorthand for C63-C67. The positive-hit wording occurs in T18. The raw-array cases occur in T19j (V 4695-4715), which samples float DESI b and SDSS sky r masks and one truncated 745 z vector. T19k and T19l cover zero MAD and the 0.2499 case. The **54 dtype and four truncation results** below come from my own enumeration. The aggregate T/C success line alone would not demonstrate that coverage.

## 3. Spectroscopic and gravitational-lensing assessment

### 3.1 Independent measurement

My falsifiable claim is that the aperture spectrum of the passive foreground contains persistent peaks at 8863.47 and 8995.21 Angstrom, with an independent eBOSS signal at the second wavelength and weaker features consistent with the proposed redshifts. A reduction that removes either recurrence, or resolved spectra that separate the companions from their assigned peaks, would weaken or refute that interpretation. Under [Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md), a quantified individual configuration that warrants dedicated spatial follow-up merits A. E2 applies to the internally reproduced pattern at fixed wavelengths. The identity of each emitter and its lensing state require further evidence. A public-data refit within this review cannot confer E3.

I used the six NPZs with pickling disabled in an independent script that imported neither release program. I kept the master line positions and widths. For finite samples with positive masked weights I solved the square-root-weighted design by reduced QR, computing the flux error from the norm of the corresponding row of the linear estimator. I used a unit-area Gaussian plus intercept and slope in a 24 Angstrom half-window, with at least nine samples. The [O II] template has equal areas at 3727.092 and 3729.875 Angstrom. I combined the intrinsic width and instrumental width in quadrature, using 1 Angstrom for DESI and the local median of dispersion times wavelength step for eBOSS. These are conditional formal errors. Selection and template uncertainty are outside that calculation.

The DESI and eBOSS foreground redshifts are 0.6487198702 and 0.6490297318. Their normalized difference is 0.00018794. Both warning fields and the coadd status are zero, with Redrock delta chi-squared 1607.05. Inverse-variance-weighted flux densities per unit frequency in the rest-frame 4000-4100 and 3850-3950 bands give **Dn4000 = 1.749648 +/- 0.041208** for DESI and 1.94309 +/- 0.14470 for eBOSS. DESI Ca II K, Ca II H and G-band fits at 260 km/s with 60 Angstrom half-windows yield S/N -4.787, -8.236 and -5.645. The FastSpecFit catalog value 1.759424 is a separate mirror.

For A and B I used z = 0.7697766241 and 0.7960820680 and intrinsic widths 20 and 49 km/s. The separation is `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. RR and FS denote Redrock and FastSpecFit subtraction. Direct means a local continuum alone. Flux units are 10^-17 erg s^-1 cm^-2. The last four columns give formal S/N.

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

All 93 non-null raw flux, error and S/N entries agree to a maximum absolute difference of 6.45e-13. The remaining three are null for eBOSS A 4959. The signed contrasts `F5007 - 2.98 F4959` are -1.844 and +0.965 combined formal sigma. The median core/ring weight ratios for 4959 are 0.122484 and 0.919924. I agree with excluding A 4959 from both positive confirmation and the decisive veto. Broad errors make these weak tests of the intrinsic ratio.

### 3.2 Persistence and matched controls

All 14 exposure IDs and NIGHTs match the master at fiber 746. Converting the MJDs to UTC gave a largest timestamp difference of 0.397 ms. The exposures total 14226.945007 seconds. The distinct coadd field is 14226.905273. Both round to 14226.9. I inverse-variance-combined unmasked cframes and subtracted the interpolated foreground model. The two right columns refit after deleting the entire indicated group.

| DESI NIGHT | UTC date | Exposures | A 5007 | B 5007 | A without group | B without group |
|---|---|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 3.187 | 2.835 | 7.532 | 6.425 |
| 20210212 | 2021-02-13 | 5 | 4.645 | 3.989 | 6.728 | 5.820 |
| 20210305 | 2021-03-06 | 2 | 3.453 | 2.609 | 7.523 | 6.554 |
| 20210306 | 2021-03-07 | 2 | 3.107 | 3.423 | 7.615 | 6.112 |
| 20210309 | 2021-03-10 | 4 | 4.273 | 2.901 | 6.992 | 6.377 |

Both principal amplitudes are positive in 14/14 exposures. The single-exposure omission minima are 7.532369 for A without 75102 and 6.356126 for B without 79546. February gives 5.546 and 4.813, March 5.975 and 5.109. Common fiber, extraction, template and selection limit independence.

| Matched controls at 5007 | Usable | A maximum | B maximum |
|---|---:|---:|---:|
| DESI sky | 62 | 2.321 | 2.809 |
| DESI galaxies, FS | 100 | 2.277 | 3.870 |
| eBOSS sky | 91 of 92 | 1.597 | 1.656 |
| eBOSS galaxies | 156 of 158 | 3.328 | 2.837 |

I checked ID uniqueness and target exclusions. The eBOSS sets are disjoint. The DESI sky set contains adjacent 747, so it shares evidence with the hardware check. Fiber 747 gives +0.656 and +0.368 at A and B 5007. On dead 745, the unweighted core excess divided by 1.4826 times background MAD gives 1.623 and 0.923, versus 4.390 at A 4959. Leakage on that side cannot be quantitatively excluded. Control superiority holds for the two DESI principal lines and eBOSS B. It does not extend to eBOSS A or DESI B Hbeta, for which a comparison galaxy reaches 5.357.

I divided by the greater of one and the matched robust scatter. For RR/FS, FS/FS and direct/direct the 5007 scores are 8.129, 8.181 and 8.078 for A and 6.753, 6.699 and 5.321 for B. RR/FS uses different subtractions for target and controls. B [O II] gives 3.364, 3.804 and 2.853. B Hbeta gives 2.748, 2.367 and 1.674. A Hbeta drops to 2.840 for RR/FS. Both empirical three-line flags are false. G2 allows one B companion under RR. The weaker of the two FS companions in B scores 2.850 against at most 2.092 among 100 galaxies. With direct subtraction the target scores 2.276 and one control reaches 2.279.

I shifted both redshifts by k/1000 for integer 5 <= abs(k) <= 110 and refit the six transitions. There were zero dual 3/3/5 hits in 212 trials, also zero when allowing either B companion. There was one B-only three-line hit. The maximum weaker principal S/N was 2.89016, falling to 2.42177 over 200 shifts after excluding cross-plane aliases within 0.003. These are correlated fixed-template checks. They omit the discovery search and full promotion procedure. I infer no survey-wide false-alarm rate from 0/212.

### 3.3 Attempts to refute the line interpretation

Companions do not all persist as strongly as their principals. I applied the same profiles to monthly subsets and omitted each good RR coadd pixel in turn. These are exploratory checks outside G3.

| Feature | February S/N | March S/N | Minimum after deleting one pixel | Deletions below three |
|---|---:|---:|---:|---:|
| A [O II] | 6.285 | 6.330 | 7.276 | 0/60 |
| A Hbeta | 2.405 | 3.528 | 2.243 | 1/60 |
| A 5007 | 5.546 | 5.975 | 6.501 | 0/60 |
| B [O II] | 3.319 | 1.849 | 2.99970 | 1/60 |
| B Hbeta | 3.681 | 0.833 | 2.481 | 3/60 |
| B 5007 | 4.813 | 5.109 | 5.879 | 0/60 |

Removing 6699.2 Angstrom alone takes B [O II] just below three. The two B companions are concentrated in February. I also stress-tested the diagonal error assumption by retaining each RR amplitude estimator and replacing the correlation matrix of the whitened noise with `rho^abs(i-j)` on the original pixel indices. For the unit-norm continuum-projected template u the noise multiplier is `sqrt(u^T C u)`. These are hypothetical correlations. At rho = 0.15, B [O II], Hbeta and 5007 score 3.199, 2.879 and 6.088. At rho = 0.30 they score 2.780, 2.509 and 5.305. A still scores 6.974, 3.262 and 6.332 at the latter value. This illustrates how companion identification could fail while the principal peaks survive. No such covariance is measured here.

The eBOSS B flux is 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, ratio **3.56561**, difference **2.80509** combined formal sigma. Aperture size, seeing, centering, calibration and sky subtraction remain confounded. The 8988.8-8992.9 blue wing loses three pixels. Removing 8994.975736 Angstrom alone takes eBOSS below three in 1/17 valid omissions. That sample carries 55.56% of the squared norm of the whitened amplitude estimator. R 2327-2354 uses the local width 1.470285 Angstrom for the fit and its saved 1.470 value for omissions. I obtain minima of 2.682587 and 2.682553 respectively. There is no independent reason to discard the sample. This is fragile corroboration of one wavelength.

**Continuum sensitivity.** I added curvature to the local continuum and varied the symmetric window around 8995.210 Angstrom. This was a post-selection stress test.

| B 5007 RR | 14 Angstrom | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear | 5.774 | 6.256 | 6.995 | 6.928 | 6.694 |
| Quadratic | 3.900 | 4.542 | 4.904 | 6.113 | 6.640 |

At 24 Angstrom, RR chi-squared changes from 87.273/57 to 81.196/56. Quadratic FS and direct scores are 4.974 and 4.904. The five-sigma statement is specific to the released methods.

**Alternative transition.** I held the original 24 Angstrom half-window fixed and scanned centroid offsets from -4 to +4 by 0.1 Angstrom, widths from 0 to 160 by 10 km/s and red/blue [O II] ratios 0.5, 1 and 1.5. The best free single has chi-squared 81.681 at -2.6 Angstrom and 140 km/s. The best pair has 73.948 at -3.7 Angstrom, 60 km/s and the grid-edge ratio 1.5. Its z = 1.411575 predicts 8988.163 and 8994.874 Angstrom. The latter is 0.102 Angstrom from the influential eBOSS pixel. The Hbeta alternative at z = 0.849845 gives -2.40/+1.61 at its predicted [O II]/5007.

| Spectrum | Fixed 5007 chi-squared | Coadd-selected pair chi-squared | Joint free blue/red S/N |
|---|---:|---:|---:|
| DESI | 87.273 | 73.948 | 3.447 / 7.456 |
| February | 59.215 | 59.978 | 0.951 / 5.063 |
| March | 76.566 | 61.160 | 4.022 / 5.521 |
| eBOSS | 7.755 | 11.222 | 0.075 / 3.944 |

The first two fits each refit a single amplitude and linear continuum. The last column frees both amplitudes. Selecting each family on February and predicting March gives single/pair chi-squared 77.21/67.80. Reversing the months gives 65.27/65.10. The putative blue component is stronger in March, when the putative B companions are weaker. Unequal search freedom, selection and correlated trials preclude a discovery significance from the coadd improvement. **The higher-redshift [O II] alternative survives.**

### 3.4 Lensing remains E1

For flat LCDM with matter density 0.3 and H0 = 70 km/s/Mpc I integrated comoving distances by 100,000 midpoint bins per redshift. The efficiencies `1 - chi_l / chi_s` are 0.129344 and 0.152143. Multiplying by `4 pi (sigma_v/c)^2` in radians gives **0.247011 and 0.290552 arcsec** for a singular isothermal sphere at 257.329 +/- 20.334 km/s. The dispersion-only uncertainties 0.039 and 0.046 arcsec are correlated. The predicted difference is 0.043540 arcsec or 0.16618 of a Legacy pixel. Equating stellar and isothermal dispersions is an assumption.

I solved for brightness and background linearly at each trial Gaussian center and width over the central 20 x 20 samples. The fitted FWHM values are 1.260, 1.508 and 1.405 arcsec in Legacy g/r/z and 1.248 arcsec in SDSS plane 3. Galaxy structure contributes to these widths, so I treat them only as angular scales. The SDSS receipt requests griz while the master labels a three-plane gri product. I used plane 3 as supplied and leave the band assignment provisional. Maximum Legacy residuals inside 1.5 arcsec are 2.42, 3.27 and 2.43 in units of robust scatter measured at radii 4 to 12 arcsec. Pixel selection and correlations matter. [Figure 4](bundle_p2_j0814_triple_z_v8/figures/fig4_imaging_lensing_geometry_and_benchmarks.png) shows schematic radii and no compelling repeated images. The code sets the resolved flag to false by construction. An unlensed projection remains viable.

| System | Deflector z | First two source z | Confirmed lensed planes | Far/near efficiency | Evidence |
|---|---:|---|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/abs/2104.12790) | 0.222 | 0.609, 2.035 | 3 | 1.388 | Ring-coincident spectra and a third source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 1.528 | Arcs, counterimage and spectra |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 1.060 | HST images, Keck spectra and mass model |
| [AGEL035346-170639](https://arxiv.org/abs/2509.15012) | 0.617 | 1.460, 1.675 | 2 | 1.091 | Multi-plane lens reconstruction |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 1.176 | Aperture superposition |

I recomputed all ratios from the master redshifts under one cosmology. This convention differs from a fitted multi-plane cosmographic parameter. The small proposed redshift interval 0.026305 conveys no proof of multiple imaging. **No benchmark is beaten.**

## 4. Gate V0. R7 sections 4.3 and 7.1

### 4.1 Sealed state and independent success criteria

The [frozen receipts](bundle_p2_j0814_triple_z_v8/data/gate_v0_live_receipts.json) record the audit at 2026-12-27T16:42:24Z. Both evaluations exactly match the saved summary. The status is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`, with zero recorded hits and zero failed/incomplete checks under the stated outage exception. The two refresh flags are true. Neither the CDS failures nor unauthenticated ADS 401 counts as a negative search.

Four official catalogs contain 7,981 rows before deduplication. The receipts report zero 15 arcsec matches and zero DESI TARGETID matches where applicable. The SDSS ID checks are inapplicable. Three Zenodo archives, nine paper scans, NED, bibliographic samples and the SkyDex path inventory have different coverage. NED already knows the foreground galaxy. A substring search, a path inventory and a saved subset cannot establish exhaustive novelty. A zero-row Euclid Q1 cone does not establish exposure coverage. I did not repeat the live priority search.

I compared complete type-preserving JSON serializations of the R and V return objects, including issues. **3,780 primary and 27 supplementary paired evaluations agreed**, including the counterexamples below. For the first 3,468 checks I assigned expectations independently. These comprised the sealed object, 96 service states, a mixed hit, all 255 missing-field subsets, 12 outage insertions, 24 structured negatives, recovery of both services, 3,000 transport cases and 78 text/XML cases. All matched those expectations. Agreement alone is insufficient because R and V implement the same logic.

For each service I crossed its actual outage label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with 200, 401, 503 or 404 and the four refresh/negative Boolean pairs. Here the two Booleans are **input** flags. Valid hits still trigger review in the return object.

| Input state | Allowed CDS HTTP / refresh / negative | Allowed ADS HTTP / refresh / negative |
|---|---|---|
| Actual outage label | 503 or 404 / true / false | 401 / true / false |
| Recovered zero | 200 / false / true | 200 / false / true |
| Prior-art hit | 200 / false / false | 200 / false / false |

**48/48 CDS and 48/48 ADS** matched the matrix, with four and three valid combinations. A recovered CDS record used both endpoint HTTP codes 200, explicit null errors, status OK, counts 0/0 or 1/0 and compatible texts. Only 200 cleared in each 100-599 sweep for `HTTP`, `HTTP/1.1` and `HTTP/2` in each text field separately. In particular **200/200 HTTP/1.1 statuses 400-599 failed on each endpoint in both programs**.

**All 12/12 mixed legacy-outage insertions failed.** I independently formed the Cartesian product of simbad/vizier with http_status, error, hits, query_status, complete and truncated. Each was inserted alone into the real outage, including false completeness and true truncation. Positive counts were retained for review. The exact R7 mixed case with SIMBAD 200, error null and one hit yields one failure, one hit, invalid receipts and `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW`. Recovery with any nonempty subset of the eight mandatory endpoint keys absent failed in 255/255 cases. The checks are at R 167-175 and 1119-1232, V 230-238 and 1666-1778.

### 4.2 Literal R7 regressions

R 392-453 and V 933-993 bound input to 65,536 characters, reject declarations beginning with `<!`, remove a possible XML declaration, wrap the fragment, call ElementTree and check status attributes and combined text. I tested 12 accepted and 27 rejected examples **per endpoint**, including the R7 payload verbatim. The following table groups the outcomes.

| Receipt content with otherwise consistent structured zero | R and V |
|---|---|
| Literal final OVERFLOW and `name="QUERY_&#83;TATUS" value="OVERFL&#79;W"` after an initial OK and TABLE | Reject |
| Truncated root or closing tag, DOCTYPE, ENTITY, comment, CDATA, orphan `>` alone, plain numeric references, `&lt;` | Reject |
| Empty or missing status value, PARTIAL, ERROR, OK followed by OVERFLOW, failure statuses and truncation | Reject |
| `response incomplete`, `query aborted`, `connection reset by peer`, `1 prior art hit`, `no errors and overflow` | Reject |
| Full result VOTable, literal OK in reversed attribute order, decimal `O&#75;`, hexadecimal `O&#x4b;`, XML declaration | Accept |
| `HTTP 200; no truncation or errors`, `HTTP 200, no errors`, `HTTP 200 VOTable QUERY_STATUS = OK`, `HTTP/1.1 200 OK, 400 rows, no truncation, no errors` | Accept |
| Benign message padded to 65,536 / 65,537 characters | Accept / reject |

I separately tested the five short forms with only HTTP 200 and the named error text, plus four HTTP/overflow controls on both endpoints. All 18 failed as expected. The R7 decimal-reference bug and named plain-text cases are repaired. The general recovery condition remains open.

### 4.3 Blocking false clearance in XML

[IVOA DALI 1.1 sections 4.4-4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) require the final overflow or error to be honored even after an initial OK. [XML 1.0 sections 3.1 and 3.3.3](https://www.w3.org/TR/xml/#sec-starttags) make attribute order immaterial and resolve character references. [Namespaces in XML sections 6.2 and 6.3](https://www.w3.org/TR/xml-names/#uniqAttrs) distinguish the unqualified attribute from an attribute with the same local name in another namespace.

I used the following fixture in either text field, keeping the frozen policy note and ADS receipt. The two assignment strings differ only in attribute order. This example runs in a scratch copy with Python bytecode writes disabled.

```python
import json
from pathlib import Path
import reproduce_all as R
import verify_offline as V

g = json.loads(Path("data/gate_v0_live_receipts.json").read_bytes())
head = (
    'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">'
    '<RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/>'
    '<TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>'
)
tail = '</RESOURCE></VOTABLE>'
post = '<INFO xmlns:x="urn:extra" name="QUERY_STATUS" value="OVERFLOW" x:value="OK"/>'
reverse = post.replace('value="OVERFLOW" x:value="OK"', 'x:value="OK" value="OVERFLOW"')
g["simbad_and_vizier_status"].update(
    status="REACHABLE_ZERO_HITS", http_status=200,
    refresh_required=False, counted_as_negative_evidence=True,
    simbad_cds="HTTP 200, no errors", vizier_cds_and_mirrors=head + post + tail,
    simbad_http_status=200, vizier_http_status=200,
    simbad_error=None, vizier_error=None, simbad_hits=0, vizier_hits=0,
    simbad_query_status="OK", vizier_query_status="OK",
)
for ending in (post, reverse):
    g["simbad_and_vizier_status"]["vizier_cds_and_mirrors"] = head + ending + tail
    for module in (R, V):
        a = module.evaluate_gate_v0_receipts(g)
        print(a["receipts_valid"], a["cds_refresh_required"], a["issues"])
```

ElementTree retains `value = OVERFLOW` and `{urn:extra}value = OK` in both orders. The unqualified final status is OVERFLOW in both. **R and V accept post and reject reverse.** R 439 and V 979 discard each namespace and lowercase the local attribute name in a dictionary comprehension. The last spelling wins. I also reproduced clearance with a trailing `x:name="other"` or `VALUE="OK"`. I make no claim that such extra attributes satisfy a particular VOTable schema. Even if an extension is unsupported, the result must remain open. The unqualified negative status is explicit.

There are separate boundary failures. A lone `>` fails, yet inserting it before the XML or appending it after the root clears. A standalone numeric entity in the R7 status text fails, yet the prefix `HTTP 200 QUERY_&#83;TATUS=OVERFL&#79;W ` followed by the otherwise clean VOTable clears on both sides. The plain-entity check runs only in the no-markup branch. Plain `HTTP 200 &amp;` and `HTTP 200 &unknown;` are accepted. A declaration `<?xml bogus?>` is stripped and a whole VOTable with the initial INFO removed clears. The wrapper accepts more than a complete DALI result. A normal entity or a literal greater-than sign alone does not establish prior art. The defect is treating ambiguous recovery evidence as clean.

### 4.4 Blocking false clearance in plain text

Use the same recovered record and substitute **`HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art match`** for the VizieR text. The singular noun changes the outcome. Both programs reject `1 prior art hit` and `1 prior art matches` yet accept `1 prior art match`, `1 target match`, `1 match found` and even `1 prior art match for WISEA J081452.91+340029.1` with zero structured counts. I repeated each on both sides. R 154-166 and V 215-227 use `matches?`, which recognizes `matche` or `matches` and misses `match`. I also found that `connection reset` fails while the same two words separated by four spaces clear. `response not complete` clears.

These are contradictions. They should trigger an incomplete receipt or review without inventing a confirmed prior-art hit. A short denylist cannot establish that an arbitrary sentence is consistent with the structured evidence.

### 4.5 Propagation to the actual research decision

For each scratch variant I changed only the indicated science input, refreshed the eight sibling records (indented JSON and terminal LF), recomputed the sorted 23-line manifest and checked that the original pin rejected it. With still-stale report products I supplied that variant's digest to V `--all`. In the first four cases below rc was 2 and stdout empty. I then ran full R including figures and verified the new manifest, document policy and hygiene. Every R run below returned 0 with empty stderr. These are **test digests** of the regenerated trees. Only the original was subjected to two full outer certification runs.

| VizieR text | Stale V diagnostics | Full R result | SHA-256 of regenerated test manifest |
|---|---|---|---|
| R7 decimal-reference overflow | Invalid CDS evidence | G7 fails, 6/7, B/E1, CDS unknown | `89e7e2223abf76894156c122da7154b57276e60c9db4147ec07dc158a6cef50d` |
| Final OVERFLOW plus trailing x:value | Empty issues, 0 hits | 7/7, A/E2, CDS cleared | `10b305642154918d7e5ccb1a01ff41a30bbd25e72c7265d05a460ba5f7cf89ec` |
| One prior art match | Empty issues, 0 hits | 7/7, A/E2, CDS cleared | `0bc4b42f3cad5941f5681b4114c955c38e3b7aa836bbca97575d231ff62ab344` |
| Encoded plain prefix plus clean XML | Empty issues, 0 hits | 7/7, A/E2, CDS cleared | `eedf5aa23bc33c68cb3b30ca8910edbe835cfc3bfdf25e35f5527ab0fef12cb2` |

For each erroneous clearance the recorded outcome is valid receipts, `REACHABLE_ZERO_HITS`, zero issues, hits and failures, `cds_refresh_required=false`, and `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH`. The follow-up requests **only ADS** for priority. All pass `POLICY_OK`. For the namespace case and the singular match I independently wiped the nine generated products and ran R again. **24/24 hashes reproduced in each altered tree.** Thus reproducibility can preserve the error.

In separate `--no-plots` trials, reversing the attributes, supplying the original incomplete response, adding legacy VizieR truncation, or giving a mixed positive outage all correctly dropped G7. Decoded OK correctly cleared CDS. The result with reversed attributes is a direct control for section 4.3. In the actual seal the outage is still explicit. None of these synthetic inputs is evidence that SIMBAD or VizieR actually contains a match.

### 4.6 Work identity. R7 sections 4.4 and 7.4

I varied the four official catalogs, three Zenodo archives, nine paper scans and five bibliographic API lists. Removing a slot, appending its duplicate or replacing it with its predecessor failed **102/102** times over 34 slots. I separately tested the 11 OpenAlex vetted items, five short-name and five topic samples, two arXiv entries, five Zenodo topic items and five Crossref query-0 items.

- The six lists rejected **54/54** missing, ill-typed, empty, noncanonical or duplicate ID/DOI changes. These included leading zero, W0, fullwidth digit and terminal LF in each OpenAlex list, and a whitespace plus case DOI duplicate. Empty, whitespace, null or missing titles failed **24/24**. The target name surfaced a hit in **6/6** lists. Distinct IDs may repeat titles except in the arXiv sample. Altering a short-name title so the ID/title pair no longer joins the vetted set separately triggers review.
- R 55-62, 878-894 and V 104 ff., 1429 ff. apply ASCII full-string URL matching and normalize scheme and version for uniqueness. **18/18** invalid or repeated cases failed, including `2613.07524`, `2611.00000`, `2611.7524`, fullwidth dates, sequence or version digits, month 00, version zero, invalid era lengths, trailing LF and work duplicates. **7/7** distinct examples passed in separate runs, namely `0704.0001`, `1412.9999v1`, `1501.00001`, `2612.00999v2`, `astro-ph/0703001`, `hep-th/9901001v3` and `math.GT/0309136`. These are syntax tests. In supplementary paired checks, two empty-title stubs, two identical records, a scheme-only duplicate, a whitespace and case title duplicate, a question-mark suffix and a vetted LF duplicate all failed. An unmatched canonical short-name ID raised a review hit.
- The [arXiv identifier specification](https://info.arxiv.org/help/arxiv_identifier.html) places the old style in 9107 through 0703. R8 still accepts `hep-th/9101001`, `astro-ph/0704001` and the non-archive `---/9901001`. Its old branch enforces year and month separately and permits a string of hyphens. The requested modern regressions close. Limit the old branch to the actual interval and a defensible archive grammar, or explicitly qualify the syntax claim. Even perfect syntax would not prove registration.
- Removing the entire `top_items` sample at positive OpenAlex totals failed separately at indices 1 and 3. R 1008-1012 requires at least one, no more than the total and all items when the total is at most five. With one retained item, both positive totals (11 and 5164) still pass, as specified. With the index-1 change or arXiv `2611.00000`, V `--all` on a stale matching scratch pin failed at the summary join, naming `openalex_fail[1]` or `arxiv_api_entry_malformed`. New partial products instead put only G7 in failure, B/E1, with `POLICY_OK`.
- R 1077 now says **"unique case-normalized DOIs, non-empty titles"**, consistent with the duplicate-title and duplicate-DOI probes.

## 5. Decision logic and printed thresholds

### 5.1 Seven-code decision table

R 2710-2784 and V 3263 ff. derive the operands. I independently checked the seven conditions against the frozen measurements.

| Gate | Decisive tests, all satisfied in the release |
|---|---|
| G1 | Both warnings and coadd status zero, delta chi-squared >= 500, normalized redshift difference < 0.001, measured break >= 1.4 and Ca H <= -3 |
| G2 | Both 5007 lines >= 5 in RR and direct, separation >= 3000 km/s, both A companions >= 3 in RR, at least one B companion >= 3 in RR and no active doublet veto failure |
| G3 | Both lines >= 2 in five groups, >= 4 in each monthly stack, both omission minima >= 5, B positive in at least 12 exposures |
| G4 | eBOSS B >= 3 |
| G5 | DESI A/B and eBOSS B above their matched skies, 747 good with absolute S/N below 2.5 in both lines |
| G6 | Above matched galaxy maxima, RR/FS A and B >= 5, zero joint shifted hits |
| G7 | Lensing E1, unresolved, no verified high-resolution image, benchmark null, receipts valid and zero prior hits under the outage exception |

I enumerated every Boolean input to `derive_scale_v1_decision` at R 1713 and V 1843. R and V agreed on all 8192 tuples. I separately imposed two logical relations. Agreement implies presence, and G2 equals the conjunction of agreement, separation, the A and B companion tests and the veto test. On the resulting 3072 states I checked all four outputs against an independent branch rule. No differences arose. This is exhaustive over those Boolean abstractions. It does not imply physical realizability of every input, and the helper trusts the caller's G2.

| Verdict code | Grade / domain | All | Constrained |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C / E1 / NULL | 4096 | 1024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C / E1 / OBJ | 2048 | 1024 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A / E2 / OBJ | 32 | 1 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B / E1 / OBJ | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B / E1 / OBJ | 1016 | 984 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B / E1 / OBJ | 32 | 1 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B / E1 / OBJ | 960 | 30 |

Absence takes priority, then poor foreground quality. The special repeated-feature branch requires agreement, separation, A support, passing vetoes, recurrence and eBOSS support with missing B companionship. Other G2 failures yield ambiguity. With G2 met, a recurrence or control failure takes priority over disclosure review. Success requires all seven gates.

### 5.2 Explicit regression tests. R7 sections 5.3 and 7.3

I tested the three helpers at R 1746 ff. and V 1988 ff. using `nextafter`. For each (cut, decimals) in (0.25,3), (2.5,2), (3,2), (5,2), (5,3), (3000,1), I took 10,000 consecutive floats on each side. I compared the strings and reparsed the numeric relation. I added both signs to both sides of 2.5. **160,000/160,000** paired results preserved strict order. This tests each helper in its intended branch. I separately rendered both sides on the cut, its immediate neighbors, and offsets of 0.0001, checking the numerical comparisons in context. A correct helper can still be bypassed by its caller.

**A 4959 is repaired.** I set only `sparcl_ivar` at distance d < 3 Angstrom from 4960.295 (1 + z_A) to 0.2499 times the masked ring median for 6 <= d <= 24. The saved raw ratio is **0.24989999421338846**. R 3134-3147 and V 2316 ff. produce **`0.2499 < 0.25`**, never `0.250 < 0.25`. Full generation kept the veto off, rc 0, empty stderr, 7/7, `POLICY_OK`, successful hygiene, test digest `2c5360b0a818289cc0a9c3df8c371308dba9c0103739c3f3ac3ac95d36560c6f`. At raw 0.25010000578661157 the report prints `0.250 >= 0.25` with active veto. This inclusive comparison is true. The nearest float below 0.25 printed as 0.24999999999999997.

The following are regenerated cases. I perturbed the B 4959 template amplitude, coadd flux within 24 Angstrom of the B transitions, exposure residuals relative to the interpolated model, adjacent flux, or eBOSS residuals as appropriate. For separation I changed the proposed B redshift using the inverse log-velocity relation and inserted emission at the new positions. The two renderers agreed line for line and document policy passed.

| Quantity | Recovered raw | Printed result | Consequence |
|---|---:|---|---|
| B doublet deviation | 3.0000998654 | 3.0001 exceeds 3 | Active veto fails G2 |
| B [O II] direct/direct | 2.9999001397 | 2.9999 | Weakening disclosed |
| B 5007 direct/direct | 4.9999000121 | 4.9999 below 5 | RR/FS still passes G6 |
| B exposure omission minimum | 4.9999000099 | 4.9999 below 5 | G3 fails |
| eBOSS B | 2.9998999750 | 2.9999 below 3 | G4 fails, 11/17 omissions below three |
| Separation, km/s | 2999.9999999989695 | 2999.9999999990 < 3000.0 | G2 fails, ambiguity |
| Separation, km/s | 3000.0000000010123 | No false denial | G2 passes |
| 747 B S/N | -2.5001000450 | -2.5001 | G5 fails |
| 747 B S/N | +2.4998997434 | 2.4999 | G5 passes |

The velocity denial occurs in the canonical claim. The eBOSS case still rounds to 3.00 in summary output. The legend distinguishes that display from the denial. I found no failure of the requested strict below-cut examples.

### 5.3 Remaining counterexamples to universal printed truth

README section 3 promises truth for every explicit inequality in the report and verdict. R and V share three edge failures. I distinguish regenerated array cases from consistent serialized policy inputs.

1. **At least five is described as above five.** On a scratch coadd I multiplied `sparcl_flux` for pixels within 24 Angstrom of B 5007 by `5.0001 / 5.320537459531703`. The resulting direct/direct score was **5.000100009665862**. Full R said both lines "remain above `5s` across every method" and printed the B triplet **6.37 / 6.31 / 5.00**. The raw comparison is true. Its printed operands do not show it. This was 7/7 with `POLICY_OK`, test digest `559e0c2b1680cf7945c59fb2cc1a3bb9c6bc3ad4954ccdebdc538af43ce1324c`.
2. **At equality the statement can be false even before rounding.** For a document-only case, set `controls.desi_local_galaxies.B_OIII5007.direct_mad_sigma_raw` to the direct S/N divided by 5 (1.3256600241131795), display 1.326. Set the corresponding empirical `snr_direct_over_direct_mad_raw` and display to 5.0. Rebuild the report, CSV and metrics. The same "above" claim passes `POLICY_OK` for **exactly 5.0**. R 3102-3132 and V 2284-2314 use >= in the branch and only increase precision below five. Similarly, set a 747 principal fit's raw S/N and display to +2.5 or -2.5 and flux to raw error times that S/N. Set both G5 copies false, totals to six, use the control-limited B/E1 decision and rebuild the claim. All four A/B and sign cases correctly fail G5 but pass document policy saying **"exceeding the 2.5s adjacent-sky cleanliness bound"** at equality (R 3270-3276, V 2452-2458). The strict cleanliness test fails at equality. Magnitude does not exceed the limit there.
3. **A strict comparison can print equal operands.** In `sdss_target_and_controls.npz` I transformed the galaxy z fluxes as `model + (flux - model) * (3.946940305378818 - 0.0001) / 2.837215441972307`, retaining the native storage type. Full regeneration gave galaxy maximum **3.9468402420956465** and target **3.946940305378818**. R 3261-3268 and V 2443-2450 endorsed a maximum of **3.95** followed by **"both below SDSS target `3.95`"** in the control prose. This was 7/7, `POLICY_OK` and clean hygiene under test digest `cde405a178e293ca9fc37638a1091fac3265fd5f43a555927474499eadce8052`.

These are concrete limits to the printed-inequality guarantee. The sealed B direct/direct score of 5.321, fiber values and SDSS control maxima are clear of these boundaries. I find no resulting change to the original scientific grade.

## 6. Frozen data, preflight and documents

### 6.1 JSON and master inputs

Both loaders agree with an independent parse of all six files. I injected 12 bad inputs separately into each of the three frozen JSONs, using NaN, both infinities, overflow `1e999`, both signs beyond 10^12, escaped duplicate keys, escaped forbidden dashes in key and value, leading zero, redundant comma and invalid assignment. R rejected **36/36**, as did the whole V hygiene chain. With only document mode invoked, V rejected 12/12 Gate V0 changes and 12/12 master changes. It left the 12 provenance changes to the dedicated custody path. A changed sibling hash can independently cause hygiene failure. I distinguish this result from proving which check runs first in every case. [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259#section-6) supplies the JSON grammar. Unique keys, the magnitude ceiling, finite machine results and punctuation exclusions are additional bundle rules.

For R 1511 ff. and V 710 ff. I replaced **each of 213 numeric leaves** of the loaded master by its numeric string and separately by false. Both functions agreed for 426/426. Of these, 352 failed and 74 passed on the same 37 auxiliary values, namely SDSS `sn_median_all`, `cmodelmag_ugriz`, `objid` and the four cutout shape arrays. The specified numeric quality, exposure and WCS fields are covered. An unqualified claim of rejecting type changes everywhere in the master would be too strong.

Both sides accepted the endpoints 0.5 and 5.0 for the FastSpecFit catalog mirror. Both rejected the first float outside either limit and 30, incorrect target or coordinates, float status zero, wrong exposure date and a warning set to NumPy timedelta, datetime, scalar array, Boolean, float or string zero. The measured break and the catalog check have distinct roles.

### 6.2 Complete integer inventory. R7 sections 6.3 and 7.2

I inspected every member of every frozen NPZ with pickling disabled, selecting by native NumPy integer scalar type independently of R's list. For each member I rewrote only that array, keeping its shape, first filling float64 with 512.75, then Boolean with false. I called `validate_frozen_inputs()` directly and required the offending key and the strict dtype diagnostic. I restored the source bytes between archives. All are int32 except the int64 galaxy target IDs.

| Archive | Native members, with brace expansion | Count | Float failures | Boolean failures |
|---|---|---:|---:|---:|
| desi_14exp_cframes | `nights`, `expids`, `{r,z}_mask`, `adj{745,747}_{r,z}_{mask,fstat}` | 12 | 12 | 12 |
| desi_local_galaxy_controls | `targetids`, `{r,z}_mask` | 3 | 3 | 3 |
| desi_sky_fiber_controls | `sky_fibers` | 1 | 1 | 1 |
| desi_target_coadd | `sparcl_mask`, `b_mask`, `r_mask`, `z_mask` | 4 | 4 | 4 |
| imaging_cutouts | None | 0 | 0 | 0 |
| sdss_target_and_controls | `tgt_and_mask`, `{sky,gal}_fiberids`, `{sky,gal}_{r,z}_mask` | 7 | 7 | 7 |
| **Total** | **All native integer arrays** | **27** | **27** | **27** |

R 1652-1675 checks the integer subtype and kind i/u before reductions and enforces the literal tuple `(14,)`. The five former omissions have shapes 2751, 2326, 2881, 92 x 261 and 158 x 261. All ten former escapes now fail. I separately changed **each** of `adj745_r_fstat`, `adj745_z_fstat`, `adj747_r_fstat` and `adj747_z_fstat` to shapes (1,), (1,14), (14,1), (13,) and (15,), preserving the unique code. All **4/4** singletons and **20/20** total changes failed the shape check.

| Fiber / arm | Status for all 14 | Positive weights / pixels |
|---|---:|---:|
| 745 r | 512 | 0 / 7000 |
| 745 z | 512 | 0 / 12250 |
| 747 r | 0 | 6959 / 7000 |
| 747 z | 0 | 12158 / 12250 |

Changing the last status on each vector, or the last 745 weight on each arm to NaN, infinity or one, failed **10/10** at the hardware checks (R 1695-1700). Counts on 747 are measurements. Its hardware invariant is status. Both serialized arms and the adjacent line fits are separately tested below.

I rebound a float b mask to new sibling metadata and a test manifest. Standalone document policy and hygiene passed, and the original pin rejected it. With test pins for float DESI z mask and singleton 747 z status, the real V `--all` returned **rc 2, empty stdout, cold-1 child rc 1** for each. The errors named `desi_target_coadd[z_mask]` and `desi_14exp_cframes[adj747_z_fstat]` respectively. This locates raw validation in R during replay, as documented.

### 6.3 Additional preflight regression. R7 sections 6.4 and 7.4

I passed isolated changes through V 2571 ff., using the structured mode for the numeric tests and `root_dir` for the file tests. Of **1,338** mutations, **1,306** failed and the **32** accepted changes have a common scope described below. There were no uncaught exceptions. The restored document returned `POLICY_OK`.

| Independent change | Rejections / tests |
|---|---:|
| Delete, mistype or alter each of the exact 45 summary fields, or add one | 136/136 |
| Remove verdict keys, change gates on either side or both with totals, swap nested Gate V0 Boolean and integer types | 18/18, 21/21, 21/21 |
| Five clock fields per exposure, reverse the two lists, alter monthly counts or exposure times | 70/70, 2/2, 4/4 |
| Remove or change rest wavelengths, change raw or displayed DESI or displayed eBOSS wavelengths | 40/40 |
| Geometry, cosmology and benchmark records | 20/20, 3/3, 40/40 |
| Change status/count fields, adjacent schemas, adjacent numbers or add spurious lines | 24/24, 48/48, 40/40, 2/2 |
| Numeric ratios under zero background MAD | 4/4 |
| Remove each jackknife field or add one, then corrupt counts | 12/12, 18/18 |
| Invalid DoF and chi-squared | 14/14, 16/16 |
| Core/ring median weights and their ratio, raw and displayed, eight lines | 144/144 |
| Both complete doublet records, each field changed or removed | 40/40 |
| Six empirical records, each field changed or removed | 144/144 |
| Paired DESI sky, DESI galaxy and SDSS maximum/control fields | 72/72, 144/144, 16/16 |
| Single stored control statistics without raw counterparts | 0/32 |
| Missing CSV, then individual header and cell edits, including empty cells | 1/1, 117/117 |
| Every nonblank report line, added structures or hidden text, missing final LF | 68/68, 6/6, 1/1 |

I separately tested 10000 in each of the 32 core and ring median fields, and -1 in each of the 12 numeric doublet fields and 72 empirical fields. All **116/116** failed. This covers the old A/B 4959 ratio and principal formal-S/N escapes and the raw clipped-standard-deviation copies. The published raw fits remain under replay custody.

The accepted edits were +1 and deletion for six DESI sky and six galaxy `median_snr` fields and each SDSS A/B `sky_mad_sigma` and `gal_mad_sigma`. In separate tests **-123** in the B 5007 member of each of the four families passed document policy and hygiene, even for an impossible negative MAD. Each had a matching scratch manifest and failed the supplied R8 pin. These are isolated statistics without paired raw fields. I assign them to Level 1 and recommend naming them explicitly if they remain outside validation. Paired copies tested above are bound.

### 6.4 Jackknife, zero MAD and rendered evidence

The sealed B eBOSS jackknife has 11 fields, 17 usable samples, 17 valid omissions, one minimum and one omission below three. There are three masked blue-wing pixels. Perturbations included false, floats in integer fields, negative or excessive counts, inconsistent threshold losses, ties and a singleton contradicting distinct wavelength endpoints. Additional partial regenerations gave the following.

| Input | Expected and observed result |
|---|---|
| eBOSS residual identically zero near B | 17-way tie, 17/17 below three, no unique driver attributed |
| Zero supported pixels | Null fit, no valid omissions, no unsupported significance |
| Eight positive samples | Insufficient fit support, no valid omissions |
| Nine positive samples | S/N 3.662, no valid omissions, explicit 0/9 unavailable |
| Flat 745 B background with artificial +20 core | `N/A (zero background MAD)`, 7/7 |

I separately verified that null raw and displayed ratios pass at zero MAD for each of the four 745 diagnostics, where numeric zero fails. All **25/25** additional `--no-plots` cases across sections 4-6 produced the partial marker, matching verdict twins, identical R/V report text, `POLICY_OK` and no stage residue. The single sequential driver returned rc 0 with empty stderr. These trials test decisions and documents. I excluded them from the full cold-build counts.

Both principal coadd fits have 60 samples and positive integer DoF 57. Negative, Boolean and nonfinite chi-squared or wrong DoF failed. I rendered the sealed report using Python-Markdown 3.10 with tables and inspected the DOM with html5lib 1.1. I found one H1, the seven expected H2 titles in order and five visible tables of 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2, headers included. All **213/213** cells matched the ordered source text. A spurious E4 heading inserted via a broken code span produced eight H2s and failed document policy. A string injection in `a5007_dof` separately failed the integer check.

## 7. Conditions for reconsideration

1. **Keep uncertain CDS results open.** Use a single recovery decision for service status, negative evidence, G7 and follow-up. Read the unqualified XML attributes by expanded name. Reject collisions, unsupported envelopes, malformed declarations, missing result status and any final error or overflow. Apply the same restrictions to the HTTP prefix and tail. For free text, accept a small documented grammar of success statements, including the four benign messages in section 4.2. Route other text to review. Never override an explicit positive count. Require both attribute orders and every contradiction in sections 4.3-4.5 to leave CDS pending in freshly generated products.
2. **Make the comparison match the predicate.** Use "at least five" for >= 5 and "absolute S/N reaches or exceeds 2.5" for the failed cleanliness cut. If printing a strict ordering, increase precision on both operands until the printed order matches the raw one. Exercise both signs, equality, adjacent floats and nearly tied control maxima on regenerated reports. Keep the rounded table legend. Check the rendered relationships with a separate numerical predicate.
3. **Describe exactly what is validated.** Close or qualify the historical arXiv bounds and the isolated control statistics. Keep the paired-field checks. Generate the integer test inventory from the actual NPZs and align the T19j comment and control descriptions with their real coverage. A successor needs its own external pin. Preserve all eight existing releases.

**Scientific follow-up.** Obtain spatially resolved spectra spanning 6596-6602, 6694-6700, 8606, 8734, 8779, 8863, 8909 and 8988-8998 Angstrom. Test whether B's proposed companions follow the same spatial and velocity pattern as the 8995 peak, and resolve the alternative blue component near 8988.16. Use independent sky subtraction and aperture-matched flux comparisons. High-resolution imaging with measured PSF and lens-light subtraction should seek repeated images that fit a common deflector, compared with an unlensed projection. Refresh CDS and authenticated ADS before any priority claim. E3 requires independent external recovery or acceptance of the specific result.

## 8. Closing control

After testing, I repeated the eight inventories. **192/192 files** matched their original relative paths, file identities, nanosecond modification times, lengths and SHA-256 values. All eight manifest byte strings and external pins matched again, with zero caches, unexpected entries, extra hard links or reparse entries. The required R7/R8 comparison remained 14/14.

The largest recorded scratch sample was **50,765,188 B**, below 100,000,000 B. The harness sampled logical file lengths every 20 job polls, skipping reparse entries. This disk figure is sampled. The job memory peaks in section 2.4 are Windows kernel counters. I deleted `D:/tmp_astra_j0814_r8/` completely and verified its absence. This report is the only audit deliverable. Nothing was published or pushed.

The sealed spectra warrant targeted follow-up. False clearance of contradictory CDS evidence and inaccurate threshold prose prevent certification of Revision 8.

VERDICT: ASTRA_NEEDS_FIX
