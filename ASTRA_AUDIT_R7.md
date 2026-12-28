A . E2 . [OBJ]

# ASTRA_R7 | Independent P2 audit of WISEA J081452.91+340029.1

**28 December 2026 | Withhold certification. Retain the spectroscopic candidate.**

DESI DR1 iron SV1 dark TARGETID `39632960101548185`, SDSS eBOSS `9358-57749-0405`, ICRS (123.72049673031741, +34.00803512596729) deg. Revision 7, schema `"1.0"`. My grade applies to `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` at the tested wavelengths. The two principal signals recur, and the weaker companion pattern merits spatial follow-up. The 8995 Angstrom identification remains ambiguous. **Gravitational lensing is E1. There are zero confirmed lensed source planes.** The sealed verdict has `benchmark_beaten = null` and `published_or_pushed = false`. Priority remains open at CDS and authenticated NASA ADS.

The release passes custody and reproduces all seven frozen gates. The named R6 examples now produce the requested outcomes. I found three reproducible exceptions to the broader certification contract.

1. **CDS can still be falsely cleared.** An XML-equivalent post-table `QUERY_STATUS=OVERFLOW` becomes clean negative evidence. R and V agree on the wrong result. Full generation requests only ADS and a fresh cold build reproduces the error. This alone blocks certification.
2. **Five distributed mask arrays escape the promised dtype check.** All twelve cframe integer arrays are protected. Three DESI target masks and two eBOSS control masks accept floats and Booleans. Replacing all five with float64 512.75 preserves all nine generated products.
3. **One threshold statement is false as printed.** With a true ratio just below 0.25, generation and policy agree on `0.250 < 0.25` at the A 4959 veto. The numerical branch itself is correct.

These failures concern controlled alternative inputs or reporting. The sealed receipt records an outage, the sealed mask dtypes are integer and the sealed weight ratio is far from the cut. No altered copy passed the supplied release pin. The defects justify repairing the verifier and generator while retaining the measured candidate.

## 1. Review scope and R6 disposition

I reviewed the [R6 audit](ASTRA_R6_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v7/README.md), [scientific report](bundle_p2_j0814_triple_z_v7/REPORT.md), [Gate V0](bundle_p2_j0814_triple_z_v7/GATE_V0_REPORT.md), [red-team disclosure](bundle_p2_j0814_triple_z_v7/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v7/VERDICT.json), its output twin, the CSV, metrics, three frozen JSON inputs, six NPZs and both programs. Throughout this report R and V line numbers refer to [reproduce_all.py](bundle_p2_j0814_triple_z_v7/reproduce_all.py) and [verify_offline.py](bundle_p2_j0814_triple_z_v7/verify_offline.py).

| R6 item | R7 disposition | Evidence here |
|---|---|---|
| 2.3 | Closed for tested paths, raw tokens, rollback and restart | 2.3 |
| 4.2 | Literal HTTP and DALI regressions closed. Equivalent decoded XML still clears falsely | 4.2-4.3 |
| 4.3 | Requested identity examples closed. Limits remain on arXiv validity and empty samples | 4.4 |
| 5.3 | Ties, loss of support, near-three denial and rounding legend pass. Separate A 4959 inequality fails | 5.2-5.3 |
| 6.1 | Three-input JSON at the stated entry points and master operand types pass | 6.1 |
| 6.2 | Ratio, zero MAD, masked extrema and omission arithmetic pass | 5.2, 6.2 |
| 6.3 | Both hardware arms and cframe types pass. All-mask coverage is incomplete | 6.3 |
| 7.1 | Partial. Transport sweep passes, query completeness still fails | 4.2-4.3 |
| 7.2 | Requested identities, titles, pin spelling and standalone scope pass, with qualifications | 2.3, 4.4, 6.1 |
| 7.3 | Named cases pass. Broader input coverage and precision claims require repair | 5.2-5.3, 6.2-6.3 |
| 7.4 | Seven releases preserved, parity, rollback and measured replays checked | 2, 7 |

**Test boundaries.** All code execution and mutations used disposable copies in `D:/tmp_astra_j0814_r7/`. I ran no release code in the original directories. I separated raw function tests, document mode, hygiene, full regeneration and authenticated `--all`. Where a changed file had to reach a downstream stage, I recomputed its sibling length and digest and constructed a new sorted manifest in scratch. For JSON fixtures I used Python JSON serialization with two-space indentation and a final LF. A matching test digest gives an experiment access to downstream logic. Only the seven supplied external digests carry release authority. I distinguish the programs' common predicates from independent calculations below.

## 2. Level 1 custody and execution

### 2.1 Independent inventory

I checked the lexical ancestors, regular file types, reparse attributes and link counts before executing any release program. I enumerated literal ASCII relative paths, recomputed every SHA-256, reconstructed each sorted manifest with two spaces and LF, compared the bytes, and then compared its digest to the corresponding external pin. All seven trees have exactly `data`, `figures` and `outputs` as directories, 23 payloads plus the manifest, zero caches and byte-identical verdict twins.

| Revision | Files | Total bytes | External SHA-256 of SHA256SUMS.txt matched |
|---|---:|---:|---|
| 1 | 24 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 24 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 24 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 24 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |
| 5 | 24 | 8,680,512 | `e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc` |
| 6 | 24 | 8,714,010 | `af93faa8dd3b78360f6c5ff85c84929261484a11f0074fedc78bb2a117401344` |
| 7 | 24 | 8,734,980 | `a0522f4cf610e1e65ca9cb9300da905bca3c1f5d54f2f2de87b2e04f2d4584f3` |

Revision 7 is below 40,000,000 B. My independent UTF-8/JSON decoder found 6/6 valid JSONs, unique decoded keys and finite numbers. Both release loaders also agreed on all six, with the largest absolute integer below the policy cap. I found zero raw U+2013/U+2014 sequences across the 14 UTF-8 files and four PNGs, and zero such characters in decoded JSON keys, string values or PNG metadata. I verified the PNG containers. The other six files are binary NPZ archives. V 3404-3416 scans text and JSON. I did the additional PNG inspection separately.

Direct byte comparison found exactly **14/14 required matches** and no additional identical paths between 6 and 7. All nine `data/` files, `outputs/line_measurements.csv` (SHA-256 `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`) and all four PNGs match.

| Figure | Native pixels | SHA-256 prefix | DPI |
|---|---:|---|---:|
| 1, spectra | 4050 x 2910 | `f892114e976df9c4` | 299.9994 |
| 2, persistence | 3960 x 2460 | `d71b9d8da146e211` | 299.9994 |
| 3, controls | 3960 x 2400 | `b4d9a9c8f4920646` | 299.9994 |
| 4, geometry | 4140 x 2430 | `c71847c329837314` | 299.9994 |

### 2.2 What the archive checks establish

I rebuilt the expected URL map separately. Fourteen master NIGHT and eight-digit EXPID pairs give 28 r1/z1 cframe paths. Two iron healpix files, FastSpecFit v4.0, SPARCL, three DR17 spectra products and four cutout queries give the other eleven. I compared the complete HTTPS strings, including parameter order and cutout settings. All **39 filenames, 39 URLs and 39 lowercase 64-hex digest strings** are unique and the URLs match their expected names. The declared upstream size totals 2,291,133,405 B. All **8/8** distributed sibling lengths and hashes agree with independently read bytes.

I also called V 787-878 on 250 individual changes. A wrong length and wrong hash failed at each of eight sibling positions. For each of 39 receipts I tried LF on the digest, a URL suffix, an entire duplicate record, and separate duplicate filename, digest and URL. All failed. A further URL-only swap between spec and spPlate failed. C36, C42, C46 and C47 exercise the CLI path.

The external pin authenticates the recorded digest-to-URL associations. V verifies their grammar, uniqueness and the expected URL join. Only the eight local hashes can be recomputed against the distributed inputs here. I did not download or re-extract the upstream streams. The SDSS cutout URL requests `griz` while the three-plane master lists `gri`. I treat the third plane as provisionally i. The request alone does not establish the band mapping.

### 2.3 R6 section 2.3 and condition 7.2, files, raw pins and recovery

V 455-557 and 584-673 use the absolute lexical path and walk its ancestors before any link resolution. I called the actual CLI through a root junction and through a parent junction. Each returned 2, zero stdout and the lexical rejection. For every path including the manifest I separately appended a byte, deleted the file and added a hard link outside the scratch bundle. **72/72** failed both `check_manifest` with the authentic pin and `_verify_post_replay_24_closure` with a precomputed 24-path hash map. Three additional directories tested separately, `extra`, `output` plus U+017F and `__pycache__`, failed both checks. The restored tree passed. V 3624-3645 checks the literal inventory and every supplied hash. V 3648-3689 supplies all 24.

The exact token passed `--check-manifest`. Leading space, trailing space, trailing tab, U+00A0, uppercase, CR and LF failed independently as function arguments and as quoted Windows command-line tokens. **7/7 CLI cases** returned 2 with zero stdout and `invalid --verify-pin format`. V 604-608 applies a full match before equality, with no case or whitespace normalization. C53 and C54 cover trailing space and uppercase. README 40 and RED_TEAM_AUDIT 36-37 describe this accurately.

I placed distinct sentinel strings in the nine destinations, staged different replacements and called R 3924-3951 with a fault before each replacement index 0 through 8 in turn. All nine trials restored 9/9 sentinels, including the R6 fault after three replacements. I separately seeded a journal, stage, backups and nine damaged destinations and invoked R 3897-3921 directly. All nine prior strings returned before any regeneration could mask a failure. No transaction debris remained. These tests cover the simulated failure and the specified restart state. They give no guarantee of arbitrary power-loss durability or exclusion of concurrent writers.

### 2.4 Two complete drained outer jobs

The local system reported Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 and Matplotlib 3.10.8. Each full run used a fresh copy checked byte by byte, private TEMP/TMP/TMPDIR and Matplotlib directories, user site disabled and OpenBLAS, OMP, MKL and NumExpr at one. HTTP, HTTPS and ALL proxies pointed to loopback port 9. I inspected the syntax trees of all 4,014 R and 4,936 V source lines and checked the operative branches. No network or astropy imports or warning filters were found. Proxy settings are a precaution with no OS egress isolation. The cited standards and comparison papers were checked separately from the offline runs.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin a0522f4cf610e1e65ca9cb9300da905bca3c1f5d54f2f2de87b2e04f2d4584f3
```

I used a PowerShell parent with an independent x64 Win32 wrapper. It created a fresh unnamed Job Object, started Python with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004), assigned it, verified membership and one active process, then resumed the primary thread. Standard handles were separate inheritable files. I polled `JobObjectBasicAccountingInformation` with 10 ms sleeps, waited for zero active processes, waited for the parent handle and verified zero again. I read [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the extended limit information after drain. Each independent Python workload ran alone in sequence. The verifier itself launches the children required by `--all`.

**Measurement qualification.** I excluded an initial pair of jobs and two preliminary direct builds from the stream evidence. Both preliminary verifier jobs drained with rc 0 and matching trees, but a misplaced STARTUPINFO field in my first wrapper left the stdout files empty. I corrected the structure, checked its size and offsets and verified separate output and error capture with positive and negative controls. The following measurements come from fresh runs with the corrected wrapper.

Every job started and finished on 2026-12-28 UTC. The process column gives total created, largest active count observed and final active count. The byte limit is 419,430,400 per whole job. I computed headroom from the integer counter before rounding.

| Job | PID | UTC interval | Seconds | Polls | Processes | rc | stdout / stderr B | Peak B | Peak MiB | Headroom B |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| Verifier 1 | 10220 | 08:10:03.710 to 08:15:31.821 | 328.109 | 19,856 | 129 / 3 / 0 | 0 | 1,585 / 0 | 408,305,664 | 389.390625 | 11,124,736 |
| Verifier 2 | 20916 | 08:15:32.261 to 08:23:09.588 | 457.325 | 27,657 | 129 / 3 / 0 | 0 | 1,585 / 0 | 408,829,952 | 389.890625 | 10,600,448 |
| Direct 1 | 6264 | 08:23:10.653 to 08:23:32.141 | 21.488 | 1,314 | 2 / 2 / 0 | 0 | 130 / 0 | 362,266,624 | 345.484375 | 57,163,776 |
| Direct 2 | 26124 | 08:23:33.368 to 08:23:53.918 | 20.549 | 1,257 | 2 / 2 / 0 | 0 | 130 / 0 | 361,721,856 | 344.964844 | 57,708,544 |

**Both outer jobs pass.** The higher verifier peak was **408,829,952 B**, leaving 10,600,448 B (10.109 MiB). This is a measurement on this host. The budget has limited headroom. It cannot be inferred from either child's smaller memory figure.

| Corrected verifier | Cold 1 MiB / seconds | Cold 2 MiB / seconds | T cases | CLI tamper cases | End marker |
|---|---|---|---:|---:|---|
| 1 | 338.816 / 12.81 | 339.094 / 13.39 | 19/19 | 59/59 | `ALL_CHECKS_PASSED` |
| 2 | 338.883 / 11.43 | 338.555 / 11.90 | 19/19 | 59/59 | `ALL_CHECKS_PASSED` |

Both verifier stdout captures have all 19 individually named PASS tokens in order. Their SHA-256 prefixes are `f283b1361d510fd0` and `1e4368362cd30551`. Memory and elapsed time vary between them. The direct-build stdout files have identical SHA-256 prefix `fbfc7dea102eef0c`. The CLI result is aggregated. I independently checked that the parsed test cases contain C1 through C59 without gaps or duplicate labels. At V 4619-4634 a case contributes only after rc 2, empty stdout, `VERIFY_FAIL:` on stderr and the case-specific diagnostic. C53 and C54 test the pin, C55 the versioned 405, C56 the topic ID, C57 the arXiv scheme join, C58 the numeric zero and C59 the inconsistent extrema. I exercised the semantics separately because detecting stale output can mask a defect in the underlying rule.

V 3648-3689 removes the nine generated files, checks each child's accounting and stderr, verifies the entire 24-path inventory against hashes and revalidates the documents. All four internal builds reported 24/24. I compared all 24 files on each verifier copy before and after the invocation. In two further fresh copies I reduced each to 15 files and ran `reproduce_all.py` directly with both warning switches and independent process accounting. Byte comparisons against the original and between the two completed trees gave **Sealed == Cold 1 == Cold 2 for 24/24**, including every PNG, retained input and the manifest. The two direct jobs are additional checks and do not enter the verifier pair's peak calculation.

## 3. Independent spectroscopy and lensing review

### 3.1 What the grade covers

I apply [Discovery Classification Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md) to one quantified aperture superposition. The falsifiable measurement is that both fixed-position peaks recur in the DESI exposures and that eBOSS supports the redder wavelength, with weaker lines consistent with the proposed redshifts. An independent reduction can disprove the persistence or show that the supposed companions belong to different sources. The **candidate alignment** merits A because this singular, measured configuration warrants a dedicated spatial test. E2 describes the internal evidence at fixed positions. The two line identities together remain conditional. Neither a new lens census entry nor an independent team's validation follows from a second reduction here.

My reduction loaded all six NPZs with pickling disabled and imported neither program. I retained the supplied positions and widths. I solved the whitened design matrix by thin SVD, using row norms of its pseudoinverse for conditional errors. A unit-integral Gaussian, intercept and slope were fitted within 24 Angstrom on each side, requiring nine finite positive-weight samples and applying the supplied masks. For [O II] I used equal areas at rest 3727.092 and 3729.875 Angstrom. The width combines intrinsic broadening and a 1 Angstrom DESI instrumental term in quadrature. eBOSS uses the local median of dispersion times wavelength step. These errors assume diagonal weights and a fixed template. I did not repeat candidate discovery or infer an unknown survey trials factor.

The foreground has DESI and eBOSS redshifts 0.6487198702 and 0.6490297318, normalized difference 0.000188, zero warnings and coadd status, and Redrock delta chi-squared 1607.05. Inverse-variance weighted means in flux per unit frequency in the rest-frame 4000-4100 and 3850-3950 Angstrom bands yield **Dn4000 = 1.749648 +/- 0.041208** for DESI and 1.94309 +/- 0.14470 for eBOSS. For 260 km/s absorption templates with 60 Angstrom half-windows I obtain DESI Ca II K, Ca II H and G-band S/N of -4.787, -8.236 and -5.645. The catalog mirror is separately 1.75942433.

At `z_A = 0.7697766241`, `z_B = 0.7960820680` and 20 and 49 km/s, the logarithmic velocity separation is `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. RR and FS denote Redrock and FastSpecFit continuum subtraction. Direct uses only the local continuum. Flux is in 10^-17 erg s^-1 cm^-2. The four right columns are formal S/N.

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

All **93 numeric entries** in the raw flux, error and S/N triplets match to maximum absolute difference 6.413e-13. The other three entries are null for eBOSS A 4959. The signed `F5007 - 2.98 F4959` contrasts are -1.844 and +0.965 combined formal sigma. A 4959 has median core/ring inverse variance 0.122484 compared with 0.919924 for B. Excluding A 4959 from positive confirmation and the decisive veto is sensible. These errors allow broad ratios. Neither comparison establishes a precise intensity ratio.

### 3.2 Persistence and null tests

The 14 cframe exposure IDs and NIGHTs match the master, which assigns fiber 746 to each. The largest sub-day difference from the MJD epoch conversion is 0.397 ms. Exposure-time sums are 14226.945007 seconds from cframes and 14226.945 from the master list. The separate coadd field is 14226.905273. All give 14226.9 at one decimal.

I combined unmasked cframes with their inverse variances and subtracted the interpolated foreground model. The two right columns refit after removing a whole observing group.

| DESI NIGHT | UTC date | Exposures | A 5007 | B 5007 | A without group | B without group |
|---|---|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 3.187 | 2.835 | 7.532 | 6.425 |
| 20210212 | 2021-02-13 | 5 | 4.645 | 3.989 | 6.728 | 5.820 |
| 20210305 | 2021-03-06 | 2 | 3.453 | 2.609 | 7.523 | 6.554 |
| 20210306 | 2021-03-07 | 2 | 3.107 | 3.423 | 7.615 | 6.112 |
| 20210309 | 2021-03-10 | 4 | 4.273 | 2.901 | 6.992 | 6.377 |

Both amplitudes are positive in 14/14 individual exposures. Removing one exposure gives minima of 7.532369 for A without 75102 and 6.356126 for B without 79546. February gives 5.546 and 4.813, March 5.975 and 5.109. The five groups share selection, fiber and model systematics. They test persistence. Treating them as five independent discoveries would overstate the evidence.

| Matched controls | Usable at 5007 | A maximum | B maximum |
|---|---:|---:|---:|
| DESI sky | 62 | 2.321 | 2.809 |
| DESI galaxies, FS | 100 | 2.277 | 3.870 |
| eBOSS sky | 91 of 92 | 1.597 | 1.656 |
| eBOSS galaxies | 156 of 158 | 3.328 | 2.837 |

The identifiers within each set are unique. The SDSS sets are disjoint and exclude 405. The DESI sky set excludes 746 and **includes 747**, so the adjacent check is correlated with the sky control. The local galaxy IDs exclude the target. eBOSS A falls below both maxima. The eBOSS corroboration concerns only one wavelength. The DESI B Hbeta S/N of 3.31 is below the FS galaxy-control maximum of 5.36. The control superiority in the claim is defensible for the designated principal tests.

Fiber 747 gives +0.656 and +0.368. Fiber 745 has no positive weights on either arm. Its unweighted core excess divided by 1.4826 times the background median absolute deviation gives 1.623, 0.923 and 4.390 at A 5007, B 5007 and A 4959. Those are diagnostics, with no calibrated exclusion of leakage on that side.

Dividing by max(1, matched robust scatter) gives A 5007 scores of 8.129, 8.181 and 8.078 and B 5007 scores of 6.753, 6.699 and 5.321 under RR/FS, FS/FS and direct/direct. RR/FS uses a different subtraction for the comparison galaxies. B Hbeta falls to 2.749, 2.367 and 1.674. B [O II] gives 3.364, 3.804 and 2.853. A Hbeta gives only 2.840 under RR/FS. Both empirical three-line flags are false. The frozen G2 criterion permits one B companion, so it can still pass.

**Do the companion lines persist with their principal?** I applied the same fixed templates to each month and independently removed each good pixel in the RR coadd. These are exploratory tests outside G3.

| Companion | February S/N | March S/N | Lowest coadd S/N on single-pixel deletion | Deletions below three |
|---|---:|---:|---:|---:|
| A [O II] | 6.285 | 6.330 | 7.276 | 0 |
| A Hbeta | 2.405 | 3.528 | 2.243 | 1 |
| B [O II] | 3.319 | 1.849 | 2.99970 | 1 |
| B Hbeta | 3.681 | 0.833 | 2.481 | 3 |

Both B companions are concentrated in February. Omitting 6699.2 Angstrom alone takes B [O II] just below three. Fitting offsets on a fixed 0.01 Angstrom grid from -4 to +4 gives B [O II], Hbeta and 5007 offsets of -6.7, +18.2 and -15.3 km/s at maximum S/N. They are small relative to the adopted width, but the amplitude evidence is uneven. The strongest challenge to identification is the contrast between the persistent 8995 peak and the weaker March companions.

I also took the smaller of the [O II] and Hbeta scores within each comparison galaxy. Under FS, the largest such score among 100 controls is 1.374 at A and 2.092 at B versus target 4.280 and 2.850. Under direct subtraction, one galaxy reaches or exceeds the target's B minimum of 2.276. This check supports the greater reliability of A. It is conditional on the adopted wavelengths.

Common redshift shifts `k/1000` for `5 <= abs(k) <= 110` give 0 joint 3/3/5 hits in 212 trials. One B-only hit disappears after excluding aliases within 0.003 of the other redshift. The maximum weaker principal S/N falls from 2.89016 to 2.42177 over the remaining 200 shifts. Allowing either B companion at three still gives zero joint hits. The shared windows are correlated. The grid omits discovery selection and several promotion gates. Neither 0/212 nor the control ranks calibrate survey-wide odds.

### 3.3 Attempts to defeat the 8995 Angstrom identification

The eBOSS B flux is 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, ratio **3.56561**, difference **2.80509** formal sigma. The SDSS plug and nominal target coordinates differ by only 0.051 arcsec in projection. Fiber diameters of 2.0 and 1.5 arcsec, actual centering, seeing, residual sky and calibration remain confounded. The eBOSS samples at 8988.766, 8990.834 and 8992.907 Angstrom are masked. Of 17 usable samples only removing 8994.975736 drops the score below three. Its share of the squared whitened amplitude-estimator norm is **55.56%** despite inverse variance 12.31 against a median of 20.76. The report's "high-weight" means effective line leverage. Its raw inverse variance is modest. R 2231 and 2248 use the full instrumental width for the fit and the stored three-decimal width for omissions. I obtain minima of 2.682587 with 1.470285 Angstrom and 2.682553 with 1.470. There is no independent justification for discarding that sample.

Removing the most influential DESI pixel leaves A/B at 6.501/5.879. The continuum is a larger vulnerability. In a post-selection stress test I varied the half-window and added a quadratic term to the local continuum.

| B 5007 RR | 14 Angstrom | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear | 5.774 | 6.257 | 6.995 | 6.928 | 6.694 |
| Quadratic | 3.900 | 4.542 | 4.904 | 6.113 | 6.640 |

At 24 Angstrom quadratic RR, FS and direct give 4.904, 4.974 and 4.904. RR chi-squared changes from 87.273/57 to 81.196/56. The February and March quadratic scores are 3.708 and 3.272. Five-sigma robustness applies to the reported methods. Broader continuum choices can take B below the cut.

I scanned offsets from -4 to +4 Angstrom by 0.1 and widths 0 to 160 km/s by 10 in the same fixed window, with [O II] red/blue ratios 0.5, 1 and 1.5. The best single scores 81.681 at -2.6 Angstrom and 140 km/s. The best pair scores 73.948 at -3.7 Angstrom, 60 km/s and ratio 1.5 at the grid edge. Its `z = 1.411575` places the lines at 8988.163 and 8994.874 Angstrom. The latter is 0.102 Angstrom from the influential eBOSS sample.

| Spectrum | Fixed 5007 chi-squared | Coadd-selected pair chi-squared | Joint free blue/red S/N |
|---|---:|---:|---:|
| DESI | 87.273 | 73.948 | 3.447 / 7.456 |
| February | 59.215 | 59.978 | 0.951 / 5.063 |
| March | 76.566 | 61.160 | 4.022 / 5.521 |
| eBOSS | 7.755 | 11.222 | 0.075 / 3.944 |

The chi-squared columns refit one amplitude and two continuum terms. The final column frees both amplitudes. The blue evidence is concentrated in March. Selecting each family on February and predicting March gives single/pair chi-squared 77.21/67.80. Reversing the months gives 65.27/65.10. Coadd selection, correlated trials and unequal model freedom prevent translating the gain into discovery significance. An Hbeta rival at `z = 0.849845` gives -2.40/+1.61 at its predicted [O II]/5007. **The [O II] alternative remains viable.**

### 3.4 Gravitational lensing stays E1

For flat LCDM with matter density 0.3 and H0 = 70 km/s/Mpc I integrated comoving distances by 100,000 midpoint bins per redshift. The efficiencies `1 - chi_l/chi_s` are 0.129344 and 0.152143. For a singular isothermal sphere I multiplied by `4 pi (sigma_v/c)^2` in radians. The stellar dispersion 257.329 +/- 20.334 km/s gives **0.247011 and 0.290552 arcsec**, with correlated dispersion-only uncertainties of 0.039 and 0.046 arcsec. The difference between the two predicted radii is 0.043540 arcsec, 0.16618 Legacy pixel. Substituting 189.255 km/s from eBOSS gives 0.13361 and 0.15716 arcsec. Equating stellar and isothermal dispersions is a model assumption.

I refit the central 20 x 20 samples by variable projection, solving brightness and background linearly at each Gaussian center and width. Convolved galaxy FWHM values are 1.260, 1.508 and 1.405 arcsec in Legacy g/r/z and 1.248 in SDSS plane 3. They include the galaxy. The largest inner 1.5 arcsec Legacy residuals are 2.42, 3.27 and 2.43 in units of robust scatter at radii 4 to 12 arcsec. Correlation and pixel selection limit interpretation. R 2606 sets the resolved flag to false by construction. The cutouts provide no compelling matched multiple images. An unlensed projection is viable.

| Comparison | Lens z | Source redshifts | Confirmed lensed planes | Far/near efficiency | Discriminating evidence |
|---|---:|---|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790) | 0.222 | 0.609, 2.035, 5.975 | 3 | 1.388 | Ring-coincident spectra and a doubly imaged third source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 1.528 | Distinct arcs, counterimage and spectroscopy |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 1.060 | HST images, Keck spectra and lens model |
| [AGEL035346-170639](https://arxiv.org/pdf/2509.15012) | 0.617 | 1.460, 1.675 | 2 | 1.091 | Spectroscopically resolved sources and reconstruction |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 1.176 | Aperture superposition |

These are my ratios for the first two source redshifts under one cosmology. They differ in definition from a fitted multi-plane cosmographic parameter. A small putative gap of 0.026305 in redshift does not establish multiple imaging. No benchmark is beaten.

## 4. Gate V0 and canonical identities

### 4.1 Meaning of the sealed record

At `2026-12-27T16:42:24Z` R 406-1233 and V 960-1775 reproduce the stored summary exactly. It reports `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`, zero prior-art hits, zero failed or incomplete checks under the stated outage exception, and both refresh flags true. The flag semantics matter more than the zero count. The SIMBAD 404/timeouts, VizieR database trouble and ADS 401 provide **no negative evidence**. I did not perform a live target refresh.

The receipts cover four official VACs totaling 7,981 rows before deduplication, three Zenodo archives and nine paper scans. The official positional counts are zero inside 15 arcsec. The two DESI ID counts are zero and the SDSS records mark that test inapplicable with null counts. The two required PDF records are present. OpenAlex reports 0, 11, 0 and 5,164 results. I find 11 unique vetted IDs and five short-name top results joined to their exact titles. The topic sample saves five. The arXiv API saves 0, 0 and 2 entries, Zenodo saves five topic items, DataCite returns three zeros and Crossref saves 5, 5, 0 and 5 items.

NED identifies a cataloged foreground G at 0.648711, refcode `2024AJ....168...58D`. The SkyDex check covers 20 paired URLs and a 43,476-blob path inventory with 17 matching paths assigned to two unrelated objects. A path inventory, a coordinate substring search and truncated bibliographic samples have limited completeness. The zero-row Euclid Q1 cone does not establish exposure coverage. The release supplies no verified high-resolution image.

### 4.2 R6 sections 4.2 and 7.1, named regressions

I compared type-preserving serialized returns of both evaluators, including the complete issues list, over **3,624 paired evaluations**. The clean result matched the frozen metrics. Agreement of the two evaluators can reflect shared logic. I also checked against independently assigned outcomes.

For each service I crossed its real outage label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with 200, 401, 503 or 404 and the four refresh/negative Boolean pairs. The recovered CDS fixture had per-endpoint 200, explicit null errors, status OK, counts 0/0 or 1/0 and successful evidence text. ADS retained its endpoint.

| State | Accepted CDS HTTP / refresh / negative | Accepted ADS HTTP / refresh / negative |
|---|---|---|
| Actual outage label | 503 or 404 / true / false | 401 / true / false |
| Recovered zero | 200 / false / true | 200 / false / true |
| Prior-art hit | 200 / false / false, review | 200 / false / false, review |

**48/48 CDS and 48/48 ADS** matched both the independent matrix and each other, with four and three valid combinations. A valid hit routes to review. Recovering both services clears both refresh flags. All 255 nonempty subsets of missing mandatory endpoint fields failed, as did each of the eight mandatory fields added alone to the legacy outage. A lone positive count from either endpoint surfaced a hit. For the exact R6 mixed outage with `simbad_http_status=200`, `simbad_error=null` and `simbad_hits=1`, I recovered one hit, one failure, invalid receipts and prior-art review. Regeneration with `--no-plots` gave `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW`, B/E1 with only G7 false and `POLICY_OK`. Removing, replacing by a neighbor or appending each of the 34 catalog, archive, paper and API records gave 102/102 invalid results per implementation. LF on each of four VAC and three archive digests failed.

In each required CDS text field separately, I swept 100 through 599 in each of `HTTP nnn`, `HTTP/1.1 nnn` and `HTTP/2 nnn`. Only 200 cleared in all six sweeps. Thus **200/200 versioned 400-599 codes were rejected by R and V on each side**. This includes unassigned numbers in the [RFC 9110 status range](https://www.rfc-editor.org/rfc/rfc9110.html#section-15). The [HTTP/1.1 status-line syntax](https://www.rfc-editor.org/rfc/rfc9112.html#name-status-line) is handled for the R6 cases.

| Additional text or structured case, tested separately on both endpoints | Result in R and V |
|---|---|
| `HTTP/1.1 405 Method Not Allowed`, `HTTP/1.1 501 Not Implemented`, `HTTP/2 429` | Reject |
| 429 Too Many Requests, 400 Bad Request, 403 Forbidden with failed query | Reject |
| HTTP 200 followed by KV ERROR or OVERFLOW, OK followed by either, or reported truncation | Reject |
| Literal `<INFO name="QUERY_STATUS" value="OVERFLOW"/>`, initial XML OK then post-table OVERFLOW, reversed-attribute PARTIAL | Reject |
| Empty KV value, unknown value or structured ERROR, OVERFLOW, lowercase ok, null or integer 1 | Reject |
| Non-null error, complete false, truncated true, endpoint 405 or Boolean hit count | Reject |
| `HTTP 200 VOTable QUERY_STATUS = OK`, unspaced OK, quoted OK, literal XML OK in both attribute orders | Accept |
| `HTTP/1.1 200 OK, 400 rows, no truncation, no errors` and `HTTP 200, no errors` | Accept |

There were seven positive and sixteen negative text fixtures per endpoint, plus ten structured negatives. R 110-139, 360-394 and V 171-200, 899-929 first locate the assignment and then match the value at the end of the assignment. That removes the R6 whitespace backtracking failure. The two text predicates have identical parsed executable bodies. The recovered record checks are at R 1058-1168 and V 1600-1712.

For the literal 405, the new scratch pin with stale products stopped at the Gate V0 join with rc 2, empty stdout and `cds_status_or_structured_evidence_invalid`. Full generation produced `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED`, B . E1 . [OBJ], G7 alone false, unknown CDS and incomplete receipts. Hygiene passed with test pin `213addba79d60e550d0e61f4ee6e84b609933b2a73a4e081091c34d5e263fc52`. C55 uses the same class of mutation. A stale summary mismatch alone cannot establish that the revised evidence is being classified correctly.

I repeated the stale-product CLI and full regeneration for the versioned 501 and 429, trailing KV overflow and the 400-row benign response. Each stale copy gave rc 2, empty stdout and a summary mismatch. The three invalid receipts also showed `cds_status_or_structured_evidence_invalid`. Each full regeneration returned 0 with empty stderr, successful document validation and hygiene.

| VizieR text with otherwise clean zero-hit fields | Full decision | Test manifest SHA-256 prefix |
|---|---|---|
| `HTTP/1.1 501 Not Implemented` | G7 alone false, B/E1, incomplete | `363349f278239fd6` |
| `HTTP/2 429` | G7 alone false, B/E1, incomplete | `7a700618f30b1f64` |
| `HTTP 200 VOTable QUERY_STATUS=OK; QUERY_STATUS=OVERFLOW` | G7 alone false, B/E1, incomplete | `9393659f8e3ff3d2` |
| `HTTP/1.1 200 OK, 400 rows, no truncation, no errors` | 7/7, A/E2, ADS alone pending | `313fd0143cd58cce` |

### 4.3 Blocking false clearance on an equivalent XML response

[IVOA DALI 1.1 sections 4.4.1 and 4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) make a final overflow or error material even after an initial OK. [XML 1.0 section 3.3.3](https://www.w3.org/TR/xml/#AVNormalize) specifies character-reference processing in attribute values. My control and test produced **identical parsed trees** with Python ElementTree, with ordered statuses `OK`, `OVERFLOW`. R and V rejected the literal spelling and accepted the equivalent XML below.

To reproduce, clone the frozen Gate V0 object, retain its policy note and apply this update. The two decimal references stand for ASCII S and O. I show the exact test text so the XML can be decoded independently.

```python
text = (
    'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">'
    '<RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/>'
    '<TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>'
    '<INFO name="QUERY_&#83;TATUS" value="OVERFL&#79;W"/></RESOURCE></VOTABLE>'
)
g["simbad_and_vizier_status"].update(
    status="REACHABLE_ZERO_HITS", http_status=200,
    refresh_required=False, counted_as_negative_evidence=True,
    simbad_cds="HTTP 200, no errors", vizier_cds_and_mirrors=text,
    simbad_http_status=200, vizier_http_status=200,
    simbad_error=None, vizier_error=None, simbad_hits=0, vizier_hits=0,
    simbad_query_status="OK", vizier_query_status="OK",
)
```

1. Both implementations report valid receipts, zero hits, zero failures, no issues and `cds_refresh_required=false`. The regular expression sees a different raw attribute name and the fallback word list misses the encoded value. In the converse direction a literal name with `value="O&#75;"` is decoded as OK by XML and rejected by both programs.
2. The release pin rejects the changed tree. With a matching scratch digest and stale products, V rejects the summary at rc 2, with **an empty issue list**. That is a consistency check against the old status.
3. Full R regeneration with the altered receipt gives **7/7, A . E2 . [OBJ]**, `REACHABLE_ZERO_HITS` and `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH`. The follow-up requests only ADS. Document policy and hygiene pass under test digest `10faf403f4ea25ee9ce418f64f753b0f5967090e4575915e964a90779147e0cd`. I deleted all nine outputs and rebuilt again. All **24/24** paths and hashes matched this altered tree with `POLICY_OK`. This is a reproducible false clearance within the stated XML scope.

There is also a plain-text failure. `HTTP 200 VOTable QUERY_STATUS=OK, response incomplete`, `HTTP 200 OK, connection reset by peer before end of table` and `HTTP 200, QUERY_STATUS=OK, query aborted` each clear CDS in both functions. For the first text I ran the same stale check and a full regeneration. The stale diagnostic had no issues. The regenerated copy kept 7/7, A/E2, only ADS pending, `POLICY_OK` and successful hygiene under test pin `758e383be75100e71a135eb5c1a39a448f0997b87170f686e849d08ced0668e0`.

With both hit fields at zero, even `HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art hit` clears as zero with no issues. Conversely, `HTTP 200; no truncation or errors` is rejected. I would restrict recovery to an unambiguous representation and leave unparseable evidence open.

A separate scope discrepancy affects legacy outages. RED_TEAM_AUDIT 35 promises rejection of any structured endpoint field. The eight-field tuple at R 140-143 and V 201-204 omits `simbad_complete`, `vizier_complete`, `simbad_truncated` and `vizier_truncated`. Inserting each alone with false completeness or true truncation passed as an outage, although these keys are recognized on recovery. Refresh remained required. This did not produce the false negative-evidence clearance above.

### 4.4 R6 sections 4.3 and 7.2, work identity

R 49-54, 817-839, 885-905, 917-1014, 1037-1056 and the corresponding V 96-101, 1363-1385, 1432-1450, 1457-1557, 1579-1598 implement the following distinctions.

- **OpenAlex.** The 11 vetted, five short-name and five topic items pass canonical numeric uniqueness within each list. The short-name subset intentionally overlaps the vetted list and joins by ID and exact title. Each list rejected ten individual malformed, duplicate or missing-field probes. These included LF, leading zero, W0, a non-ASCII digit and repeated IDs. The last topic item changed to `https://openalex.org/W07252449992` fails. C56 uses another index. An unmatched canonical short-name ID routes to review.
- **arXiv.** Two blank-title stubs and two identical records both fail. The topic sample rejects `http://arxiv.org/abs/?`, a differing scheme for the first work, the versionless work, a different version of the same work, trailing LF and a normalized duplicate title. C57 covers the scheme duplicate. These are eleven individual topic failures plus the two whole-list failures.
- **Zenodo and Crossref.** The five saved topic records for Zenodo and five Crossref query-0 records respectively rejected five and six malformed, missing-field or duplicate probes. The latter included a case and whitespace DOI variant. Identical titles on distinct IDs or DOIs pass. Blank titles fail, and a target alias in each of all six tested lists surfaces a hit. README 41 and RED_TEAM_AUDIT 35 accurately describe this distinction. R 1016's comment is looser than the implementation.

For an independent CLI check I used the exact vetted LF duplicate, the last-item topic leading zero, the two arXiv stub and duplicate lists, the scheme duplicate and the question-mark suffix. I also ran unversioned HTTP 429 and 400, an unversioned KV overflow and the literal XML control in section 4.3. All ten stale copies had their own matching test pins. All ten V runs failed the Gate V0 summary join with rc 2 and empty stdout. All ten R regenerations with `--no-plots` returned 0 with empty stderr, G7 alone false, B/E1, a partial marker and `POLICY_OK`. The LF case exposed an unvetted hit. The malformed topic ID, scheme duplicate and question-mark cases had test digest prefixes `5517104a015bb14b`, `5ee5dd9f64933616` and `408a07d346e21fb9` before regeneration.

**Limits of "canonical".** The declared arXiv regular expression normalizes scheme and version but accepts `2613.07524`, `2611.00000`, `2611.7524` and a fullwidth-digit year/month in an otherwise valid URL. The [arXiv identifier specification](https://info.arxiv.org/help/arxiv_identifier.html) requires a real month, a sequence starting at one and five digits from January 2015. The tested implementation meets its example regex, which is weaker than canonical work validity. Also, removing all `top_items` at a positive OpenAlex total passes separately on queries 1 and 3. For query 1 the separate vetting remains. For query 3 no topic item then remains to screen. These are coverage qualifications. The sealed samples are populated.

## 5. Level 2 decisions, support and precision

### 5.1 Reachability and gate reconstruction

R 1646-1678 and V 1777-1800 have identical parsed decision bodies apart from their documentation. I compared their complete tuples on **8,192/8,192** Boolean inputs. I separately imposed "agreement implies presence" and G2 equal to agreement AND separation AND A multiline AND B companion AND both applicable doublet tests passing. All **3,072** consistent inputs matched my independent ordering of verdict codes.

| Verdict code | Grade | All states | Consistent states |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4096 | 1024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2048 | 1024 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 | 1 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1016 | 984 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 | 1 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 | 30 |

The decision helper trusts its G2 argument. Of the 32 abstract success states, 31 are inconsistent. R 2613-2687 and V 3134-3171 construct the operative gates. My independent results for the sealed case give **7/7**.

| Gate | Decisive evidence in the frozen calculation |
|---|---|
| G1 | Both instruments' warning/status fields zero, delta chi-squared at least 500, normalized separation below 0.001, direct break at least 1.4 and Ca H at or below -3 |
| G2 | Both RR and direct principal S/N at least five, velocity separation at least 3000 km/s, both A companions and at least one B companion at three or higher under RR, active veto passed |
| G3 | Five joint groups at two or higher, four monthly values at four or higher, both omission minima at least five, 14 positive B amplitudes against 12 required |
| G4 | eBOSS B 3.94694 against three, conditional on the line window |
| G5 | Designated peaks above sky maxima, 747 status zero and both 747 absolute scores below 2.5 |
| G6 | Above matched galaxy maxima, both RR/FS principal scores at least five and zero joint shift hits |
| G7 | E1 lensing, null benchmark, no verified high-resolution or resolved flag, valid frozen outage record and zero recorded hits |

### 5.2 R6 sections 5.3, 6.2 and 7.3, fit support

I changed only the indicated eBOSS B region within 24 Angstrom of the full-precision center. I checked the resulting verdict twins, raw metrics, CSV and generated Markdown. All rows below completed with rc 0, 0 B stderr, `POLICY_OK` in document mode and no leftover stage. Full runs regenerated all plots and passed hygiene. Partial runs used `--no-plots` and had the partial-build marker.

| Scratch input | Build | Usable / valid omissions | Observed behavior |
|---|---|---:|---|
| Target flux equal to model | Full | 17 / 17 | S/N and minimum 0, 17 ties and 17 below three. G4-G6 fail |
| Zero window weights | Partial and full | 0 / 0 | Null fit, null minima, zero ties and drops, blank CSV entries, terminal `N/A`. G4-G6 fail |
| Nearest eight good samples | Partial | 8 / 0 | Below nine-sample fit requirement, B/E1 |
| Nearest nine good samples | Partial | 9 / 0 | S/N 3.661806, unavailable jackknife, explicit 0/9, A/E2 |
| Scale residual by 2.9999 divided by original raw score | Full | 17 / 17 | 2.9998999533, G4 alone fails, B/E1, minimum 2.038894 and 11 drops |
| Restore two of the three masked samples at model flux, weight 4 | Full | 19 / 19 | 3.859940, minimum 2.551529, one drop, one masked sample at 8988.8 |

The near-three and one-mask builds passed under test digests `c9fb5ca3feeaa63d2920e0c656d5f72bb1ad5deacdf3fdfdbed7c75819c42966` and `31fa1e7996a6f7f4da6e3629200fbd020e96cf317b8582a9ffb7326c8274b154`. For zero residual the text says `already below 3.0 prior to omission`, recognizes a 17-way tie and contains neither "sensitive to" nor "dropping". The sealed case retains the 3.95 to 2.68 crossing. The eight-sample case reports the actual count despite lacking fit support. The one-mask result gives exactly `1 masked blue-wing pixel (8988.8 A)` with equal min and max. The release correctly uses plural for three. R 2246-2280 and 3075-3140 generate these fields and statements.

V 2817-2864 checks exactly 11 jackknife fields. I deleted each and added an extra field. All 12 failed. I separately tested negative, excessive, wrong-type and inconsistent counts. The following cases isolate those checks.

- `n_valid_omissions` of -1, 0 with stale minima, 18 for 17 samples, 17.0, false, a numeric string and null all failed. The nine-sample build rejected a synthetic one valid omission. Neither ties nor drops can exceed valid omissions.
- When there are zero valid omissions, four minimum fields must be null and tie/drop counts both zero. Restoring any one of these six fields to its sealed nonzero or non-null value failed. With 17 usable samples, an internally consistent zero-omission record can pass. The count states what was reported. Standalone policy cannot prove which refits succeeded.
- Among positive counts the raw minimum and existence of drops below three must agree. Zero drops with minimum 2.682553, a 3.2 minimum with one drop and two minimum ties with only one sub-three drop all failed. Removing minimum information with 17 valid omissions failed.
- Masked counts -1, 11 and 500 failed. Zero with non-null endpoints failed. One with 8988.8 and 8992.9 failed even with newly rendered Markdown. C51 and C59 test the drop contradiction and single-mask extrema through the CLI.

### 5.3 A remaining precision failure in an explicit inequality

The [report's section 3](bundle_p2_j0814_triple_z_v7/REPORT.md#3-background-emission-line-measurements-table-1) distinguishes rounded tables, CSV and stdout from raw decisions. This is correct for the requested 2.9999 case. The denial and control comparison retain 2.9999, the CSV ends in `3.00` and stdout prints `SDSS_B5007=3.00s`. I compared 10,000 successive representable values below each of 0.25, 3, 5 and 3000 at starting precisions one and two. Both formatting helpers gave identical strings and **80,000/80,000** parsed strictly below the cut. The velocity test in T19g uses a nominal 2999.999999999 km/s.

**The helper is not used at every denial.** I altered only `sparcl_ivar` in `desi_target_coadd.npz`. Let `d = abs(sparcl_wave - 4960.295 * (1 + z_A))`. I set weights at `d < 3` to 0.2499 times the median masked inverse variance at `6 <= d <= 24`. The raw ratio is **0.24989999421338846**. R 1972-1976 and 2014-2015 correctly exclude the contaminated line. V 2649-2667 agrees. R 3028-3033 and V 2213-2218 use the already rounded mirror for the numerical comparison. Both endorse this sentence fragment in the generated report.

> `core/ring ivar = 0.250 < 0.25`

Full regeneration returned A/E2, 7/7 with no stderr, passed document policy and passed hygiene under test digest `3b11592ffbd3339a6b1331192abea6386d56d08a9ef35edb0366850abea8ed5f`. The observed comparison is false as printed. The S/N display legend does not cover an explicit inverse-variance inequality. The sealed ratio of 0.122484 is safely away from this boundary. Use the raw ratio and the existing below-threshold formatter at three starting decimals in both renderers, and compare the reparsed numeric operands in a regression test.

## 6. Input typing, hardware and serialized evidence

### 6.1 R6 section 6.1, JSON, master fields and scope

R 1560-1583 loads all three frozen JSONs before opening the arrays. V 3382-3436 checks all six JSON files, provenance and twins before completing document validation. I injected each of NaN, both infinities, 1e999, integers just beyond each side of 10^12, duplicate keys after unescaping, escaped forbidden dashes in a key and a value, a leading zero, a trailing comma and an invalid separator into each mandatory input. **36/36 failed R input validation and 36/36 failed V hygiene.** The finite representation, integer limit, key uniqueness and typography rules add constraints to [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html).

I separately observed 24 document rejections on master and Gate V0 changes and 12 passes when only provenance was malformed. V 2462-2484 consumes the supplied verdict and metrics objects and reads the master and Gate V0. With `root_dir`, V 3282 onward also reads the CSV and report. It takes the supplied objects as inputs. Comparing the two verdict files, validating provenance, checking the external pin and replaying NPZs require the broader entry points. README 40-42 and RED_TEAM_AUDIT 36 accurately draw that boundary.

R 1450-1557 and V 676-785 agree on the following independent master mutations. I tested both native-field functions, R's frozen-input path, document policy and V hygiene with refreshed sibling metadata.

| Change, one field at a time | Rejected |
|---|---:|
| Decimal strings for `crval1`, `crval2`, `crpix1`, `crpix2`, `cd1_1`, `cd2_2` on the Legacy image | 6/6 |
| FastSpecFit catalog `dn4000` set to 30 | 1/1 |
| `rr_zwarn=false`, `zwarning=false`, `coadd_fiberstatus=0.0` | 3/3 |
| String values for exposure MJD, RA, eBOSS MJD, catalog break | 4/4 |
| Wrong UTC date, different coadd TARGETID, RA or Dec | 4/4 |

For each of those 18 changes I also invoked both programs with independent processes. All 18 R invocations returned 1 and all 18 V `--all` runs with matching test pins returned 2 with zero stdout. The R exception and V `[provenance_meta]` message each identified the field. Three further copies with NaN, one per input, gave the same exit statuses and explicit non-RFC JSON diagnostics. No case reached output generation or cold replay.

Both validators accept 0.5 and 5.0 and reject the neighboring binary64 values just outside. V rejects a metrics-only catalog copy of 35. This is a range and mirror check. G1 uses the separately pixel-measured 1.74965.

I also tried one string and one Boolean at every numeric leaf. Both validators rejected 352/426 mutations. The 74 acceptances were the two substitutions at each of 37 auxiliary values in `sn_median_all`, `cmodelmag_ugriz`, `objid` and the four image `shape` lists. All six WCS fields on all four images rejected both changes. R independently checks the primary Legacy and SDSS image shapes. The timestamp predicate checks the UTC day prefix. I checked the actual sub-day values separately.

### 6.2 R6 sections 6.2 and 7.3, the zero-denominator fix

I set `adj745_z_flux` to zero within 25 Angstrom of 8995.2100564 in all 14 exposures, then set the core within 2 Angstrom to +20. The background annulus from 8 to 24 Angstrom is flat. Status, weights, target flux and other windows are unchanged. R 2202-2216 uses the unrounded denominator. R 3177-3184 renders the exceptional state. V 2982-3013 checks the six keys of each diagnostic.

| B 5007 quantity | Sealed | Full flat-background regeneration |
|---|---:|---:|
| Excess above median | 0.08314771355 | 20.0 |
| Robust background scale | 0.09008856815 | 0.0 |
| `core_peak_over_mad_raw` | 0.92295521233 | `null` |
| `core_peak_over_mad` | 0.92 | `null` |
| Section 5 text for B | `0.92` | `N/A (zero background MAD)` |

The full changed build gave rc 0, 0 B stderr, unchanged A/E2, 7/7, `POLICY_OK` and successful hygiene under test pin `6339d6731294257ab35ad426067686e98acbbc63fbb252fc4bf9af699cea228e`. Neither numeric zero nor a displayed 0.00 replaced the undefined B ratio. The B value here is diagnostic and independent of the target measurement.

I resubmitted metrics with freshly derived Markdown. With zero MAD, numeric 0.0 in both ratio fields failed document policy and hygiene, while null in both passed. V also rejected a display-only ratio of 222.93, raw and displayed 222.93 together with the original numerator and denominator, a changed numerator and a negative MAD. C52 and C58 cover the positive-denominator and zero-denominator contradictions. The jackknife companion checks are in section 5.2.

As a separate CLI check of R6 section 6.2 I used eight changed metrics files with the corresponding newly rendered report and a new test manifest in each case. All eight failed document policy, hygiene and real V `--all` before replay. Every CLI returned 2, empty stdout and the expected diagnostic.

| Isolated alteration | Diagnostic | Test SHA-256 prefix |
|---|---|---|
| Drops below three set to zero with the 2.682553 minimum | Contradiction | `1b1cb81281f0315f` |
| 500 masked samples | Count range | `c0d48b70f12023a6` |
| One masked sample with unequal extrema | Extrema equality | `716f70acae924fe3` |
| Zero valid omissions with old counts | Count range | `9a5187aa566f7c4a` |
| 18 valid omissions for 17 samples | Count range | `d04b605dbd7f30b9` |
| Displayed ratio alone set to 222.93 | Ratio mismatch | `8385358a677f1588` |
| Both ratios set to 222.93 | Ratio mismatch | `2e9b8a03732dfcac` |
| Zero MAD with both ratios set to 0.0 | Null required | `fd683d2caf91ccf0` |

### 6.3 R6 sections 6.3 and 7.3, both arms pass but five other masks escape

The frozen 745 and 747 status arrays are int32 with 14 entries per arm. All four contain the expected value at every index, 512 for 745 and 0 for 747 on both r and z. Fiber 745 has zero positive weights among 7,000 r and 12,250 z pixels. Fiber 747 has 6,959 and 12,158 positive weights respectively. V 2956-2968 binds both status sets and both 745 counts. The 747 guarantee is status, with quantitative tests on the serialized line fits. The two positive-weight counts for 747 are independent observations here.

R 1591-1608 obtains the native array and checks `np.issubdtype(dtype, np.integer)` and kind i/u before the first count conversion at 1610 and the hardware comparisons at 1620-1633. I enumerated all integer-valued NPZ members independently, retaining the original shapes. I replaced one at a time with float64 filled with 512.75, then with Boolean. The following counts are measured rejections at the strict dtype diagnostic.

| Archive | Native integer members | Checked members | Rejected changes | Accepted changes |
|---|---:|---:|---:|---:|
| DESI cframes | 12 | 12 | 24 | 0 |
| DESI local galaxies | 3 | 3 | 6 | 0 |
| DESI skies | 1 | 1 | 2 | 0 |
| DESI target coadd | 4 | 1 | 2 | 6 |
| SDSS target and controls | 7 | 5 | 10 | 4 |
| Cutouts | 0 | 0 | 0 | 0 |
| **Total** | **27** | **22** | **44** | **10** |

**All named cframe regressions pass.** The 12 are `nights`, `expids`, the target r/z masks, and the mask and status for each adjacent fiber on each arm. I additionally tried seven states per arm, comprising active 745 with positive weights, 745 status alone, one nonfinite 745 weight, one positive 745 weight, 747 status 512, 745 float64 512.75 and 747 Boolean false. All 14 failed R before science. On rebound copies, V still accepted the unchanged documents and hygiene as scoped. For 745 z float64, active 745 r and bad 747 z I also ran both real CLIs. R returned 1 and V `--all` with a test pin returned 2, empty stdout, at cold 1 with the corresponding R error. Array enforcement occurs during replay.

**The all-mask assertion fails.** R 1603 checks only `sparcl_mask` in the target coadd. R 1607-1608 checks the two z control masks in the SDSS file and omits the corresponding r masks. These five int32 members passed both invalid replacements.

| File | Missed member | Sealed shape |
|---|---|---|
| `desi_target_coadd.npz` | `b_mask` | 2751 |
| same | `r_mask` | 2326 |
| same | `z_mask` | 2881 |
| `sdss_target_and_controls.npz` | `sky_r_mask` | 92 x 261 |
| same | `gal_r_mask` | 158 x 261 |

As an integrated test I set those five arrays together to `np.full(original.shape, 512.75, dtype=np.float64)`, refreshed the two sibling records and resealed in scratch. Full generation returned rc 0, 0 B stderr, 7/7, `POLICY_OK` and clean hygiene. **All nine generated products were byte-identical to the release.** After removing those products, the next cold rebuild matched all 24 files of the changed tree under test digest `3137fe8d595ecaa5356c0d1cc9fce7b57cc191d27eb7d223e4c35fa7dd40fc97`. The program uses SPARCL and SDSS z controls in the relevant science paths, so the omitted masks have no demonstrated effect on the sealed fits. This is a direct exception to README 41 and RED_TEAM_AUDIT 37, which promise all other NPZ masks and IDs. The authentic release pin rejects the changed files.

A narrower issue is shape. Truncating each adjacent status vector separately to its first element retained the required unique set and passed R input validation in all four cases. A set of statuses cannot establish 14 individual statuses without a length check. The actual released vectors are complete.

### 6.4 Additional preflight regression checks

The summary and V's expected set both contain exactly 45 keys. I tested the structured contract before invoking the rendered-document checks. V 397-410 distinguishes nested false from integer zero. Both principal fits have 60 usable samples and 57 degrees of freedom. V 3015-3033 requires positive integer `n_pix - 3` and finite nonnegative chi-squared.

| Independent test | Rejected |
|---|---:|
| Delete, mistype or change each summary member and add a key | 136/136 |
| Remove verdict keys, flip a gate on either side or both with updated totals | 18/18 and 21/21 |
| Gate V0 Boolean/integer swaps | 21/21 |
| Change five clock fields per exposure, reverse the two lists, alter monthly counts or times | 70/70, 2/2 and 4/4 |
| Remove or alter rest wavelengths and change raw/display DESI or displayed eBOSS centers | 40/40 |
| Geometry, cosmology and benchmark changes | 20/20, 3/3 and 40/40 |
| Serialized r/z status and count values, adjacent inner schema and extra outer keys | 24/24, 48/48 and 2/2 |
| Wrong types or values for both DoF, negative/Boolean/nonfinite values for four chi-squared fields | 14/14 and 16/16 |
| Missing CSV and individual changes to every header and cell, including blanks | 1/1 and 117/117 |
| Edit each nonblank report line, add structure or hidden content, drop final LF | 68/68, 6/6 and 1/1 |

I rendered with Python-Markdown 3.10 and inspected the DOM separately with html5lib 1.1. cmarkgfm was absent. There is one H1, the exact seven ordered H2 titles, and five visible tables of 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2 including headers. All **213/213** cells matched the ordered Markdown. A fabricated DoF closing a code span and inserting a false E4 heading rendered eight H2s. Both the numeric and independent heading checks rejected it. V 1884-1919 checks the rendered tables and headings.

I did find limits to redundant numeric binding. Adding one to `oiii_doublet_checks.{A,B}.oiii4959_ivar_core_over_ring_raw` or to the principal empirical records' `formal_snr_raw` separately passed standalone policy. A median core weight of 10000 in either 4959 record also passed document mode. V derives the operative doublet and matched-MAD results from the main line records. These extra numerical copies do not drive those decisions. Either check the copies against their operands or document them explicitly among fields left to custody.

## 7. Conditions for reconsideration

1. **Use one parsed CDS result for recovery, review and follow-up.** Require the structured transport, completion, truncation, hit counts and final DALI result to agree. Parse the XML attribute values with a bounded XML parser that disallows external resolution, or decline to certify XML that cannot be parsed. Test equivalent literal and character-reference forms and incomplete responses. Include optional completion and truncation keys in the mixed-outage check. Preserve all benign examples, service matrices and the mixed positive-hit route.
2. **Cover the distributed mask inventory.** Enforce integer kind for the five additional masks and verify the four status vectors against the exposure count. Test the invariant by enumerating the frozen members independently of the validation list. Keep the distinction between serialized preflight and replay.
3. **Make every printed inequality true.** Start from the raw operand in both renderers, including the 0.25 veto. Check values on either side of all printed cuts and assert the resulting text numerically. Retain the rounded-table legend and the passing eBOSS and velocity cases.
4. **Tighten or qualify identity and mirror claims.** Separate arXiv URL shape from a valid month and sequence. Define the minimum saved sample for positive topic totals. Bind redundant numerical fields or explicitly place them under byte custody only. Keep the current releases immutable and test a separately pinned successor.

For scientific promotion, obtain spatially resolved spectra covering both proposed [O II] pairs, 8606, 8734, 8779, 8863, 8909 and the full 8988-8998 Angstrom region. Test velocity and spatial coherence, especially the putative blue [O II] component, with independent sky subtraction and aperture-matched flux comparisons. High-resolution imaging with measured PSF and lens-light subtraction should seek repeated images that admit a common mass model. Compare with an unlensed projection. Refresh CDS and authenticated ADS before a priority claim. An independent team or external acceptance of the specific measurement is required for E3.

## 8. Closing control

I repeated the full inventory after the experiments. The initial and final snapshots agree on **168/168 files** by relative path, file identity, nanosecond modification timestamp and SHA-256. The seven reconstructed manifest byte strings again match their respective files and external pins. There are no caches, extra directories, hard-linked files or reparse entries in the releases. The final R6-to-R7 byte comparison again gives 14/14 required matches.

The largest recorded sample of scratch file lengths during a job was **46,844,056 B**, below the 100,000,000 B allowance. The monitor skipped reparse directories and typically sampled every 20 process polls. This is a sampled logical file size. The reported job memory peaks are kernel counters. I removed `D:/tmp_astra_j0814_r7/` in full. This report is the only audit deliverable. Nothing was published or pushed.

The sealed measurements support follow-up. The false CDS clearance, missing dtype checks and false printed inequality prevent me from signing this implementation of the two-level policy.

VERDICT: ASTRA_NEEDS_FIX
