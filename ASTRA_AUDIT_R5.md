A . E2 . [OBJ]

# ASTRA_R5 | Independent P2 audit of WISEA J081452.91+340029.1

**28 December 2026 | Withhold P2 certification. Retain the spectroscopic candidate.** The two dominant emission features recur on five DESI nights. I independently recover the eight-line table and the weak, pixel-sensitive eBOSS signal. The justified claim is `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. The 8995 Angstrom feature admits a serious alternative identification. **Zero lensed source planes are confirmed.** Lensing remains **E1**, `benchmark_beaten = null` and `published_or_pushed = false`. CDS and authenticated NASA ADS priority checks remain open.

All five external pins pass. Both complete verification jobs pass, including the 400 MiB ceiling. Every changed tree tested against the supplied R5 digest failed authentication. The following findings concern the independent policy and the truth of generated statements.

1. The R4 mixed outage now preserves the positive SIMBAD lead. A different recovery still turns an explicit VizieR HTTP 429 or truncated VOTable into negative evidence. A trailing line feed can also make a duplicate OpenAlex work count as a distinct vetted work.
2. All three requested velocity runs use the moved wavelengths correctly. A closer approach to the boundary still prints an impossible inequality. Even with **exactly zero eBOSS residual everywhere in the fit**, the full generator reports sensitivity to a particular pixel. Two cold builds reproduce that sentence.
3. The Boolean warning and injected E4 heading are closed. The typed master check still misses six numeric fields consumed by the imaging code. A changed numeric FastSpecFit break is detected against stale metrics, but the generator accepts 30 and copies that value to the new metrics. The requirement for rejection by both programs is unmet.
4. Preflight admits a zero count of jackknife scores below three with a minimum of 2.68, and a Fiber 745 ratio of 222.93 with numerator 0.083 and denominator 0.090. Cold comparison catches both. They can be rejected without reading any pixels.

## 1. Scope and disposition of R4

Revision 5, schema `"1.0"`, DESI DR1 iron SV1 dark TARGETID `39632960101548185`, SDSS eBOSS `9358-57749-0405`, ICRS (123.72049673031741, +34.00803512596729) deg. I reviewed the [R4 audit](ASTRA_R4_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v5/README.md), [REPORT](bundle_p2_j0814_triple_z_v5/REPORT.md), [Gate V0](bundle_p2_j0814_triple_z_v5/GATE_V0_REPORT.md), [red team disclosure](bundle_p2_j0814_triple_z_v5/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v5/VERDICT.json), its output twin, metrics, CSV, the frozen inputs and both programs. R and V line numbers below refer to [reproduce_all.py](bundle_p2_j0814_triple_z_v5/reproduce_all.py) and [verify_offline.py](bundle_p2_j0814_triple_z_v5/verify_offline.py).

| R4 section | R5 finding | Evidence below |
|---|---|---|
| 2.2 | All 39 URL joins, including the eleven former exceptions, and the filesystem regressions pass. Digest syntax has a separate edge case | 2.1 to 2.3 |
| 5.4 | Every named wavelength, width, mask, fiber, veto and 2999.99 example passes. General prose claim remains open | 5.2 to 5.4 |
| 6.5 A | Exact mixed outage closed through full regeneration and two cold builds | 4.2 |
| 6.5 B | Named query errors and absent fields rejected. Other explicit contradictions still pass | 4.2 and 4.3 |
| 6.5 C | Three literal mutations closed. Work identity and empty sample content remain vulnerable | 4.4 |
| 7.2 | Flags, strings, UTC day and coadd identity repaired. FastSpecFit check is asymmetric. WCS numeric strings pass | 6.1 and 6.2 |
| 7.3 | Required SIS, benchmark, line and outer fiber checks pass. Internal diagnostic consistency incomplete | 6.3 and 6.4 |
| 7.4 | Exact DoF attack, invalid chi-squared, extra headings, CSV and rendered structure closed | 6.5 |
| 8.1 | **Open** on false recovery and work identity | 4 |
| 8.2 | **Open** on jackknife interpretation and precision | 5 |
| 8.3 | **Partial** on native types, break validation and mathematical consistency | 2 and 6 |
| 8.4 | **Pass** for preservation, independent resealing checks, rollback, cold execution and visual parity | 2 |

**Trust boundary.** I used fresh disposable copies. For downstream tests I renewed changed sibling lengths and SHA-256 values, then wrote the sorted two-space LF manifest and calculated a **test digest**. This lets changed inputs reach later checks. It cannot confer release authority. I distinguish acceptance by a function, complete preflight, generation, V's two cold comparisons and the release-specific `--all` suite. Only the two original-pin runs below count as the requested full verification jobs. The tests cover the specified files and static mutations. They do not prove safety against a concurrent writer or authenticate unobserved remote responses. Auxiliary narrative notes outside the stated schema remain under byte custody.

## 2. Custody and execution

### 2.1 Five seals and visual parity

I checked lexical ancestors before following any links, enumerated literal ASCII names, required regular files with one link, and rebuilt each manifest independently from its payload bytes. Every tree has exactly `data`, `figures` and `outputs`, 23 payloads plus the manifest, **zero caches**, and equal verdict twins. Every rebuilt manifest matched its stored bytes.

| Revision | Bytes including manifest | SHA-256 of SHA256SUMS.txt |
|---|---:|---|
| 1 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |
| 5 | 8,680,512 | `e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc` |

R5 is below 40 MB. My independent decoder accepted 6/6 strict UTF-8 JSON files with unique decoded keys, bounded integers and finite reals. I found zero U+2013/U+2014 in the 14 UTF-8 streams, decoded JSON keys and strings, raw PNG streams or PNG metadata. The other six files are binary NPZ arrays. Both R5 verdicts encode publication as literal Boolean false.

**R4 to R5 parity is exactly 14/14 required files.** All nine data files, the CSV (SHA-256 `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622`) and all four PNG files match directly. The other ten files including the manifest differ. I also compared every decoded RGBA pixel and all image metadata. The parsed `make_figures` function is unchanged. No visual revision was requested or observed on the sealed rasters.

| Figure | Native pixels | SHA-256 prefix | DPI |
|---|---:|---|---:|
| 1. Overview | 4050 x 2910 | `f892114e976df9c4` | 299.9994 |
| 2. Persistence | 3960 x 2460 | `d71b9d8da146e211` | 299.9994 |
| 3. Controls | 3960 x 2400 | `b4d9a9c8f4920646` | 299.9994 |
| 4. Geometry | 4140 x 2430 | `c71847c329837314` | 299.9994 |

### 2.2 Acquisition provenance

All eight sibling names, byte counts and hashes agree. All five revisions carry the same upstream list. I found 39 distinct filenames, full HTTPS URLs and lowercase 64-hex digest strings, totaling 2,291,133,405 declared bytes. I reconstructed both iron exposure paths for every NIGHT and eight-digit EXPID (r1 and z1, 28/28), the coadd, Redrock, FastSpecFit and SPARCL requests, three DR17 spectra paths and four cutout queries (11/11). All full strings agree. V 727-818 now compares complete product-specific URLs.

The SDSS cutout URL requests `griz`. The master and three-plane array use `gri`. I retain the third-plane i convention provisionally. The URL cannot establish the returned band order. The SPARCL request also has a separately recorded UUID. I did not download the 39 streams or independently reconstruct extraction from the original FITS files.

| Independent mutation on copies | Result |
|---|---|
| Stale sibling digest, one per file | 8/8 rejected |
| Repeat a record, filename, URL or digest, one per upstream position | 156/156 rejected |
| Replace filename and URL together | 39/39 rejected |
| Wrong cframe NIGHT | 28/28 rejected |
| URL alone replaced by `https://example.invalid/other.fits` | 39/39 rejected by provenance and fresh-pin CLI, rc 2, empty stdout, URL mismatch |
| Append an extra query suffix to each original URL | 39/39 rejected by provenance and hygiene |
| Exchange only URLs of records 32 and 33, spec and spPlate | rc 2, empty stdout, upstream URL mismatch for the spec file, before cold replay |

The swap used test digest `4ed98e90ae9ac2995017861ef1043e03625f3f340d68215eab38451208403b52`. The original R4 URL gap is closed.

**Digest syntax qualification.** In an independent test I replaced only the last upstream digest by the first digest plus a decoded LF. V 88 and 769-784 use a dollar-terminated regular expression with `match`, then compare the unnormalized strings for uniqueness. The 65-character value passed provenance and hygiene. Both cold builds retained it under test digest `fcf57a536087af5e99dff62fceaa7d91d2e1ea796552c7dc8c2d9755b0056151`. Use an exact full-string match for archive digests. This is a receipt-format failure. The real R5 payload and manifest hashes all match.

### 2.3 Tree closure, rollback and recovery

V 424-516, 540-630 and 3362-3428 check the lexical path, canonical inventory and post-build bytes. I exercised both manifest and post-replay checks on separate one-byte appends, removals and second hard links at **each of 24 paths**, including the manifest. All 72 changes failed at both levels. Root and ancestor directory junctions each failed by CLI at the lexical check, rc 2. An extra ordinary directory, `output` plus U+017F, a cache, a rogue file and an extra file covered by a new manifest all failed. The restored baseline passed both checks.

I seeded all nine destinations with distinct prior contents and induced a full-build transaction failure after replacement 3. R 3607-3661 restored 9/9. In a separate restart I supplied backups, a journal and nine damaged destinations, then made the scratch coadd unreadable to prevent regeneration from hiding a failed restoration. Again 9/9 returned, rc 1 as expected in both tests, with no remaining journal, stage or backup. This tests those failure points. A separate plotting failure before commit is described in 5.4.

### 2.4 Two complete drained outer jobs

Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8. Each job used a fresh byte-compared tree, isolated TEMP/TMP/TMPDIR and Matplotlib directories, user site disabled, BLAS/OMP/MKL/NumExpr set to one and loopback proxies on port 9. AST inspection found no forbidden imports, astropy use or warning filters in the two programs. The replay was offline with proxy precautions, without an OS network sandbox.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin e97e040360c103c63b8a6de52f650f653178694a38566c0f69cafe2d7a152edc
```

I used an independent Win32 parent. For each new unnamed Job Object I created the Python process with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004) and file-backed output. I verified assignment, membership and one active process before ResumeThread. I polled JobObjectBasicAccountingInformation at about 10 ms until `ActiveProcesses == 0`, waited for the parent handle, verified zero again and read `PeakJobMemoryUsed` from JobObjectExtendedLimitInformation. The limit applies to the whole job. I compared the first tree and removed its copy before starting job 2.

| Outer job | PID | UTC on 28 Dec | Seconds | Polls | Total / max active / final | rc | stdout / stderr B | Peak B | MiB | Margin B |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|
| 1 | 11404 | 05:05:17.764 to 05:11:18.306 | 360.547 | 33,366 | 94 / 3 / 0 | 0 | 1574 / 0 | 406,585,344 | 387.750 | 12,845,056 |
| 2 | 19356 | 05:11:18.674 to 05:16:59.843 | 341.172 | 31,808 | 94 / 3 / 0 | 0 | 1574 / 0 | 406,994,944 | 388.141 | 12,435,456 |

**Both are below 419,430,400 B.** Each emitted `ALL_CHECKS_PASSED`, 19/19 counterfactuals and 46/46 stage-attributed CLI cases. Each inner cold build returned 0, reported 0 B stderr and matched 24/24. Inner peaks were 338.203 and 338.477 MiB, then 338.215 and 338.246 MiB. Both outer trees also matched the release directly.

I separately erased all nine generated files on each of two new copies, verified 15 inputs remained and ran `python -B -W error::RuntimeWarning reproduce_all.py` in two more drained jobs. PID 42168 took 17.187 s and peaked at 361,299,968 B. PID 18364 took 16.438 s and peaked at 361,275,392 B. Each drained two processes to zero with rc 0 and 130/0 B stdout/stderr. I compared complete byte strings and paths between builds and against the release. **Sealed == Cold 1 == Cold 2 for 24/24**, including the manifest and retained inputs.

### 2.5 Built-in coverage

| Range | Checks executed in each full run |
|---|---|
| T1 to T4 | Erased peaks, single night, eBOSS loss, sky artifact |
| T5 to T10 | Rollback, restart, partial marker, lens and benchmark guard, types and clock, CSV and rendered text |
| T11 to T16 | Single feature, stronger Hbeta, contaminated A 4959, foreground failure, VAC hit, post-build tree |
| T17 to T19 | Combined failures and imaging, Gate V0 mutations and recovery, separation, agreement, prose, master and provenance |
| C1 to C9 | CLI and pin misuse, rogue path, cache, extra directory, partial build |
| C10 to C19 | Dash, duplicate key, NaN, import and warning policy, verdict twins, gate, lens, summary and flux |
| C20 to C30 | Two table edits, fence, comment, separator, hard link, junction, non-ASCII directory, extra manifested file, overflow and null night |
| C31 to C42 | VAC, open comment/style, OpenAlex failure, ADS contradiction, duplicate upstream, Zenodo role, CDS label, rest wavelength, master warning, benchmark and SDSS product |
| C43 to C46 | Boolean warning, E4 heading through DoF, 88-pixel mirror, spec/spPlate URL exchange |

V 4209-4223 requires rc 2, empty stdout, `VERIFY_FAIL:` and the expected diagnostic substring. T18 and T19 cover selected values and sentences. The following tests went beyond those fixtures.

## 3. Independent science review

### 3.1 What earns A . E2 . [OBJ]

Under [Scale v1.0](../../../DISCOVERY_CLASSIFICATION_SCALE.md), the object-level result worth its own follow-up is the **quantified superposition of two recurring emission patterns in the aperture of a passive foreground galaxy**. Independent reductions of the frozen spectra recover those observables. A testable prediction is that resolved spectra will recover spatially coherent companions for each proposed 5007 line at the listed wavelengths. A different identification of the 8995 Angstrom feature or spatially incompatible companions would defeat the triple-redshift interpretation. This is a more limited claim than identifying a new double-source-plane lens. A applies to the unusual measured alignment. E2 applies to the reproducibility of the candidate evidence under the declared fits. The physical identity of B, multi-plane lensing and priority are unsettled. This audit provides no E3 external validation.

I used a separate program importing neither R nor V. I read all six NPZs with pickling disabled. I selected unmasked finite samples with positive inverse variance and solved the whitened design matrix by QR with triangular inversion for errors. Each emission fit used an intercept, slope and unit-integral Gaussian, or equal components at 3727.092 and 3729.875 Angstrom. My default half-window was 24 Angstrom. I added intrinsic velocity and instrument widths in quadrature, using 1 Angstrom for DESI and the local median dispersion times wavelength step for eBOSS. The fits condition on the candidate positions and widths. The archived arrays do not reconstruct discovery selection, its trials factor or a full pixel covariance matrix.

Foreground redshifts 0.6487198702 and 0.6490297318 give normalized difference 0.00018794, with zero warning fields and DESI delta chi-squared 1607.05. Weighted narrow Dn4000 in flux per unit frequency is 1.74965 +/- 0.04121 for DESI and 1.94309 +/- 0.14470 for eBOSS. With a 60 Angstrom half-window and 260 km/s width the DESI Ca II K, Ca II H and G-band scores are -4.79, -8.24 and -5.65.

At z_A = 0.7697766241 and z_B = 0.7960820680, widths 20 and 49 km/s, I obtain `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. RR and FS denote Redrock and FastSpecFit subtraction. Flux units are 10^-17 erg s^-1 cm^-2. The last four columns give formal S/N.

| Line | Observed Angstrom | RR flux +/- error | RR | FS | Direct | eBOSS |
|---|---:|---|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.863 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.614 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.466 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.656 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.778 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.097 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.210 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

All 93 non-null raw flux, error and S/N values agree to within 6.44e-13 absolute. The other three are correctly null. The signed residuals of F5007 minus 2.98 F4959 are -1.844 and +0.965 sigma. A 4959 falls in a core/ring inverse-variance trough of 0.122. Its exclusion from positive support and the decisive veto is justified. Neither weak component alone demonstrates the assignment.

### 3.2 Persistence, empirical controls and sensitivity

I joined 14 EXPIDs, NIGHT labels, durations, MJDs and UTC days to the master, fiber 746 throughout. The greatest sub-day difference from the MJD epoch calculation was 0.397 ms. Exposure totals are 14,226.945 s in the master and 14,226.945007 s in the cframes. The separate coadd field is 14,226.905273 s, about 0.040 s shorter. All round to the same tenth.

| NIGHT | UTC date | Exposures | A 5007 | B 5007 | A omitting night | B omitting night |
|---|---|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 3.187 | 2.835 | 7.532 | 6.425 |
| 20210212 | 2021-02-13 | 5 | 4.645 | 3.989 | 6.728 | 5.820 |
| 20210305 | 2021-03-06 | 2 | 3.453 | 2.609 | 7.523 | 6.554 |
| 20210306 | 2021-03-07 | 2 | 3.107 | 3.423 | 7.615 | 6.112 |
| 20210309 | 2021-03-10 | 4 | 4.273 | 2.901 | 6.992 | 6.377 |

Pixel-weighted cframe stacks with the interpolated foreground model give February 5.54584 / 4.81340 and March 5.97459 / 5.10941. Each line has 14/14 positive individual amplitudes. The single-exposure omission minima are 7.532369 for A without 75102 and 6.356126 for B without 79546. Shared fiber, foreground, sky subtraction and calibration limit independence.

- DESI maxima for A/B are 2.321/2.809 among 62 sky fibers and 2.277/3.870 among 100 FS-subtracted galaxies. Fiber 747 gives +0.656/+0.368. Fiber 745 has status 512 and zero useful z weights. Its unweighted 1.623/0.923 cannot quantify leakage.
- eBOSS B exceeds the maxima of 1.656 for 91 usable sky fibers and 2.837 for 156 galaxies. eBOSS A at 1.268 is below both its 1.597 sky and 3.328 galaxy maxima. Only B clears both sets of eBOSS comparison maxima.
- Dividing by the larger of one and 1.4826 times the matched median absolute deviation gives RR/FS, FS/FS and direct/direct scores of 8.13/8.18/8.08 for A 5007 and 6.75/6.70/5.32 for B 5007. B Hbeta falls to 2.75/2.37/1.67 and B [O II] to 3.36/3.80/2.85. A Hbeta is 2.84 under RR/FS. Both empirical three-line flags are false. G2 accepts weaker formal companion evidence.
- I repeated the common shift grid k/1000 for absolute k from 5 through 110. Zero of 212 shifts replicate both 3/3/5 patterns. One B-only hit vanishes after excluding cross-plane aliases within 0.003. The maximum weaker principal score is 2.89016 overall and 2.42177 over the 200 retained shifts. This correlated, fixed-position screen uses a stronger companion requirement than G2. It cannot calibrate the survey-wide detection rate or the full selection process.

**Additional exploratory stress tests.** Removing the most influential DESI pixel separately leaves the principal lines at 6.501 and 5.879. The corresponding minima for A Hbeta, B [O II] and B Hbeta are 2.243, 2.9997 and 2.481. Linear-continuum B 5007 S/N at half-windows 14, 18, 24, 30 and 36 Angstrom is 5.77, 6.26, 6.99, 6.93 and 6.69.

Adding a quadratic continuum term in the same 24 Angstrom half-window lowers B 5007 to **4.904 / 4.974 / 4.904** for RR / FS / direct. RR chi-squared moves from 87.27/57 to 81.20/56. February and March score 3.708 and 3.272. Applying the same quadratic fit to the 100 control galaxies gives FS and direct maxima of 3.847 and 3.757, MAD scales 0.929 and 1.100. RR B recovers to 6.11 at 30 Angstrom. The signal persists, but crossing five depends on the local baseline and window. I introduced this stress test after seeing the candidate. It is not a replacement calibration for the frozen decision table.

### 3.3 The 8995 Angstrom feature

eBOSS gives 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, ratio 3.56561 and formal difference 2.80509 sigma. Of 17 usable samples only deletion of 8994.975736 Angstrom takes the S/N below three, from 3.94694 to 2.68259. The masked blue samples are 8988.766, 8990.834 and 8992.907. Setting the weight of the influential pixel to zero and regenerating gives 2.68260 and fails G4 and G6. I have no independent basis to discard it.

That pixel carries about 55.6% of the squared norm of the whitened line template after projecting out the continuum. Its inverse variance 12.31 is below the window median 20.76. Its leverage comes from its position and the missing wing. R 2037-2050 uses a stored instrument width rounded to 1.470 Angstrom for the jackknife, giving 2.68255. My fixed unrounded width of 1.470285 gives the small difference above. The classification is unchanged.

I scanned offsets -4 to +4 Angstrom by 0.1 and widths 0 to 160 km/s by 10, trying [O II] red/blue ratios 0.5, 1 and 1.5 in the fixed B window. The best free single has chi-squared 81.681. The best pair has 73.948 at center 8991.510, z = 1.411575, width 60 and ratio 1.5 on the grid boundary. The components fall at 8988.163 and 8994.874 Angstrom. The second nearly coincides with the influential eBOSS sample.

| Spectrum | Fixed 5007 chi-squared | Fixed rival chi-squared | Free blue / red component S/N |
|---|---:|---:|---:|
| DESI coadd | 87.273 | 73.948 | 3.447 / 7.456 |
| February | 59.215 | 59.978 | 0.951 / 5.063 |
| March | 76.566 | 61.160 | 4.022 / 5.521 |
| eBOSS | 7.755 | 11.222 | 0.075 / 3.944 |

The first two columns fit a single amplitude plus intercept and slope for each frozen template. In the last column I freed both component amplitudes jointly, using the same continuum and local instrument width. The blue evidence concentrates in March. The eBOSS single and pair templates have a continuum-projected weighted cosine of 0.870. eBOSS favors the single in this restricted comparison but scarcely measures the blue component. Template selection on the coadd precludes interpreting the improvement as a calibrated significance. Hbeta at z = 0.849845 predicts [O II] and 5007 at scores -2.40 and +1.61, disfavoring that alternative. The [O II] rival and chance projection remain viable.

### 3.4 Lensing and explicit benchmarks

I integrated flat LCDM distances by 96-node Gauss-Legendre quadrature. With H0 = 70 km/s/Mpc, Omega_m = 0.3 and Omega_L = 0.7, the SIS efficiencies `1 - chi_l/chi_s` are 0.129344 and 0.152143. Multiplying by `4 pi (sigma_v/c)^2` in radians for 257.33 +/- 20.33 km/s gives **0.247011 and 0.290552 arcsec**, separated by 0.043540 arcsec or 0.16618 Legacy pixel. Dispersion uncertainty alone contributes about 0.039 and 0.046 arcsec to the two radii, correlated. The eBOSS dispersion of 189.26 km/s gives 0.13361 and 0.15716 arcsec. Stellar dispersion is a model input. These are predictions, with no measured Einstein ring.

I refit the central 20 x 20 samples with a two-dimensional Gaussian, solving amplitude and background linearly. The convolved galaxy FWHM is 1.260, 1.508, 1.405 and 1.248 arcsec in Legacy g/r/z and SDSS plane 3. The maxima of Legacy residuals inside 1.5 arcsec are 2.42, 3.27 and 2.43 in units of robust scatter at radii 4 to 12 arcsec. These widths include the galaxy. The residuals have correlated errors and a pixel search. R 2391 sets the resolution flag to false by construction. I find no evidence here of spatially associated multiple images for either source.

I checked the published comparisons separately from the offline replay. The efficiency column uses the bundle's farther/nearer convention and the first two source redshifts. It is a calculation from redshifts, distinct from a fitted multi-plane distance ratio.

| System and source | Lens z | Sources | Confirmed planes | Efficiency ratio | Discriminating evidence |
|---|---:|---|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790) | 0.222 | 0.609, 2.035, 5.975 | 3 | 1.388 | Ring-associated emission and a doubly imaged third source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 1.528 | Distinct arcs, counterimage and spectroscopy |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 1.060 | HST imaging, Keck spectroscopy and lens modeling |
| [AGEL035346-170639](https://arxiv.org/pdf/2509.15012) | 0.617 | 1.460, 1.675 | 2 | 1.091 | Resolved spectroscopy and lens reconstruction |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 1.176 | Aperture spectra with unresolved geometry |

Multiple redshift patterns in a fiber do not establish multiple imaging. There is no demonstrated gain over these benchmarks.

## 4. Gate V0 | R4 sections 6.5 and 8.1

### 4.1 Sealed record and independent service matrices

Both evaluators reproduce the complete summary at `2026-12-27T16:42:24Z`. I get `receipts_valid = true`, zero registered hits and zero failed/incomplete checks under the documented legacy-outage exception. Both refresh flags are true. The derived status is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`.

- The four official VAC receipts cover 2176 + 4110 + 1551 + 144 = 7981 rows before deduplication. No 15 arcsec match is recorded. DESI ID counts are zero twice, SDSS applicability false with explicit null twice.
- Three Zenodo archive results and nine paper scans report zero, with 80 scanned files including the two mandatory PDFs. The CSV screen has substring scope. The direct arXiv searches give zero and the topic query two. DataCite gives three zeros. Zenodo gives three zeros and a topic total of 6273.
- OpenAlex counts are 0, 11, 0, 5164. All 11 actual vetted IDs pass an independent full-string check and are distinct. The Crossref sample sizes are 5, 5, 0, 5. Sampled tops do not establish exhaustive absence.
- NED supplies the foreground identity, type G, z = 0.648711 and `2024AJ....168...58D`. The 20 SkyDex URLs are paired pages. The tree inventory reports 43,476 blobs, 17 paths containing 0814 and two unrelated objects. This is path coverage. The Euclid cone result of zero rows does not determine footprint or high-resolution image availability.
- SIMBAD 404/timeouts, VizieR timeouts/database trouble and ADS 401 contribute **no negative evidence**. I did not perform a live target refresh. References to standards and lens papers in this report are separate from Gate V0.

I compared complete, type-preserving serialized results from R 325-1092 and V 867-1622. For each service I crossed the actual unavailable label, `REACHABLE_ZERO_HITS` and `PRIOR_ART_HIT` with HTTP 200, 401, 503 and 404 and all four Boolean pairs for refresh and counted-negative. Recovered CDS carried both endpoint HTTP 200s, explicit null errors, two `OK` statuses, non-outage text and counts 0/0 or 1/0. Outages retained the legacy prose without structured endpoint fields. ADS retained its exact endpoint.

| Status | Accepted CDS tuples, HTTP / refresh / negative | Accepted ADS tuples |
|---|---|---|
| Actual unavailable label | 503 or 404 / true / false | 401 / true / false |
| Recovered zero | 200 / false / true | 200 / false / true |
| Positive | 200 / false / false, one review hit | 200 / false / false, one review hit |

**R == V in 48/48 CDS and 48/48 ADS cases.** Four and three tuples respectively were valid, exactly as independently expected for this grid. A valid hit remains a review case. The real CDS record omits the optional aggregate fields. A full endpoint recovery for CDS alone leaves only ADS pending. ADS alone leaves CDS pending. Recovering both removes both requests. All three synthetic positive controls for recovery regenerated A/E2 with the appropriate follow-up. Separately, removing, replacing by a neighbor or appending each of 34 catalog, archive, paper and API records produced 102/102 invalid results in both evaluators.

### 4.2 Exact R4 attacks

I kept the actual aggregate `UNREACHABLE_AT_AUDIT_UTC` and descriptions and made only this semantic change.

```python
g["simbad_and_vizier_status"].update(
    simbad_http_status=200, simbad_error=None, simbad_hits=1
)
```

1. Both functions now give `total_prior_art_hits = 1`, `receipts_valid = false`, one failed check, CDS `UNKNOWN` and `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW`. They report the mixed state, invalid evidence and `cds_hit_inside_invalid_or_outage_record`. Each of the eight endpoint keys inserted singly into the outage is invalid. Both isolated integer hit counts of one reached review.
2. With JSON serialized using two-space indentation and trailing LF, changed files were the receipt, its sibling inventory and the manifest. The real pin rejected the tree. Test digest `84891576932db93638ddade0fa7c424dc72fa297542124ae79e97c94f9c9fd53` rejected the unchanged A/E2 at the sealed Gate V0 comparison, rc 2, empty stdout, one hit.
3. Full regeneration returned 0 and **B . E1 . [OBJ]**, `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED`, 6/7, only G7 false. The revised test digest was `1cf8733d8a021ffd780cf7ba1a5c85a3b8cc487c519cf22d3dc5eac181a0de7b`. Hygiene and document policy passed for the downgrade. Both cold builds matched 24/24 with empty stderr, peaks 338.215 and 338.570 MiB. The lost-positive defect is closed for the requested case.

| Additional isolated R4 mutation | Result in R and V |
|---|---|
| `HTTP 200 VOTable QUERY_STATUS=ERROR, database unavailable` | Invalid |
| `HTTP 403 Forbidden. Query failed.` | Invalid |
| Omit simbad_error, vizier_error, simbad_query_status or vizier_query_status individually | 4/4 invalid |
| Omit either endpoint HTTP field or either count | 4/4 invalid |
| Set either structured query status to ERROR, OVERFLOW, lowercase ok, null or 1 | 10/10 invalid |
| Last non-top OpenAlex ID reduced to `https://openalex.org/W` | Invalid and unvetted work flagged |
| Empty Crossref title or whitespace alone | Invalid |
| Empty the topic arXiv list while retaining `n_entries = 2` | Invalid |

I also removed every nonempty subset of the eight endpoint fields from the successful CDS record. Both evaluators rejected 255/255 combinations, including omission of both explicit error keys together.

For the two exact error strings, the four named omissions and the three bibliographic regressions I renewed custody and ran nine real CLIs with stale candidate products. All nine rejected them at Gate V0 with rc 2 and empty stdout.

### 4.3 Blocking false recovery

**The endpoint text still contradicts the accepted service state.** Starting with a successful 0/0 fixture as above, I replaced only `vizier_cds_and_mirrors`. The keys `vizier_http_status`, `vizier_query_status`, `vizier_error` and `vizier_hits` remained 200, `"OK"`, null and 0. These are the same evidence fields used to reject the R4 text examples.

| Replacement text | R and V outcome |
|---|---|
| `HTTP 429 Too Many Requests` | Valid, zero hits, zero failures, CDS cleared |
| `HTTP 400 Bad Request` | Same false clearance |
| `HTTP 200 VOTable QUERY_STATUS=OVERFLOW` | Same false clearance |
| `HTTP 200, no errors` | Invalid despite successful structured fields |

The finite substring lists in R 91-95, 311-313, 935-993 and V 152-156, 834-836, 1465-1522 explain the asymmetry. The field is required and actively consulted. It is not a custody-only note. HTTP 429 indicates rate limiting under [RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585#section-4). [IVOA DALI 1.1 sections 4.4.1 and 4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) permit a trailing status after an initial OK. Overflow means truncation. It cannot certify a complete negative result.

For 429 the real pin rejected the changed tree. Under the input copy's own digest the stale outputs failed the summary join. **After full regeneration, G7 passed and follow-up asked for ADS only**, with no CDS refresh. The tree passed hygiene and both cold comparisons at 338.145 and 338.301 MiB under `f55f782490a8b716279b0a5bd8cb84663c0c5e48099b5e091cc3b849770f5507`. The overflow case also regenerated A/E2 with `POLICY_OK` and only ADS outstanding. The explicitly structured `vizier_query_status = "OVERFLOW"` was correctly refused. The failure is reconciliation across fields.

Require a single transport outcome and a final query outcome with explicit completeness. Where endpoint summaries remain evidence, derive them from the same parsed fields or reject a disagreement. Avoid expanding the substring list as the sole repair.

### 4.4 Work identities and saved samples

The requested OpenAlex pattern is present. The callers use `match` in R 812, 859, 883 and V 1343, 1390, 1414. In [Python 3.12 regular expressions](https://docs.python.org/3.12/library/re.html#regular-expression-syntax) the dollar assertion can match just before a final newline. The uniqueness set then compares the raw strings.

```python
works = g["openalex_j0814_3400_all11_vetted_unrelated"]
works[-1]["id"] = works[0]["id"] + "\n"
```

This leaves eleven strings but only ten distinct work numbers. The final value decodes as `https://openalex.org/W2061616354` followed by LF. The two titles differ. Both functions returned the clean baseline. The true pin rejected the copy. Full regeneration retained **all nine original products**, A/E2 and no issues. Only the receipt, acquisition JSON and manifest changed. Hygiene and both cold comparisons passed under test digest `ee8a83a1ddffb29b42b116c25f882daaf65f5b93e71d6ef5bcef181671fb57ae`, peaks 338.336 and 337.777 MiB. Require a full match and join canonical work numbers.

The arXiv count fix rejects an empty list. A list containing two copies of `{"title": ""}` still passed both evaluators and regenerated A/E2 with `POLICY_OK`. Two copies of the first real entry also passed. R 723-743 and V 1257-1278 check list size and title type, with no meaningful content or identity requirement on these two topic records. Distinguish a nonempty container from two reviewable works. This is a sample-quality limitation, with no evidence of an actual prior publication.

## 5. Decision table and generated prose | R4 sections 5.4 and 8.2

### 5.1 Seven reachable codes

R 1455-1485 and V 1624-1648 have identical parsed decision bodies after removing docstrings. I compared their full return tuples over all 8192 Boolean inputs. I independently checked branch order on the 3072 inputs consistent with two constraints. Agreement implies presence. G2 equals the conjunction of agreement, separation, the A and B companion tests and the veto result.

| Verdict code | Grade | All / consistent inputs | Regeneration witness |
|---|---|---:|---|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4096 / 1024 | Replace both coadd principal windows by model |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2048 / 1024 | Integer Redrock warning 1 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 / 1 | Sealed or 3100 km/s |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 / 8 | Erase B [O II], Hbeta and 4959 in coadd |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1016 / 984 | 2500 km/s or continuum disagreement |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 / 1 | Mixed CDS record |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 / 30 | Erase eBOSS B residual |

All seven witnesses regenerated with the expected classification and passed document mode. There are six downgrades and one success. The helper accepts G2 as an argument. Of the 32 abstract success tuples, 31 contradict the derived predicates. The callers compute G2 in R 2411-2435 and V 2865-2878, so the distinction matters when testing this interface.

I independently recover 7/7 for the frozen inputs. G1 uses both instruments' quality flags, delta chi-squared, normalized redshift agreement, the measured break and Ca H. The decision table tests peak presence with at least one principal score of five per system. G2 requires RR and direct scores of at least five per system, unrounded velocity at least 3000 km/s, both A companions and at least one B companion at three, and active doublet vetoes. G3 uses five joint nights at two, both months at four, omission minima at five and at least twelve positive B amplitudes. G4 tests eBOSS B at three. G5 checks sky maxima and clean 747. G6 checks galaxy maxima, empirical principal scores and the joint shift count. G7 checks E1, null benchmark, unresolved and space-imaging flags, receipt validity and absence of review hits. The open services are separately disclosed.

At 74% B coadd residual the RR/direct scores are 5.176/4.810. Adding a 0.10-high, 1.8 Angstrom Gaussian to the RR model gives the reverse disagreement, 4.642/6.628. Both give ambiguity, preserving evidence for the peaks.

### 5.2 Regenerated wavelength tests

I reproduced the R4 injection on fresh copies. I retained the original flux and A, set `z_B = (1 + z_A) * exp(dv / 299792.458) - 1` and added normalized profiles at rest 3727.092, 3729.875, 4862.683, 4960.295 and 5008.24 with integrated fluxes 2, 2, 3, 4/2.98 and 4. The coadd and all r and z cframes used instrumental sigma 1 Angstrom, eBOSS 1.47 and twice the flux, with 49 km/s intrinsic width. These synthetic spectra test decisions and text. They carry no new astronomical evidence. I used `--no-plots` for the velocity series and verified both verdicts, the CSV and the report with V in document mode. I did not treat a partial build as a release.

| Input km/s | A RR / direct | B RR / direct | eBOSS B | Failed gates | Outcome |
|---|---|---|---:|---|---|
| 2500 | 7.601 / 7.549 | 20.879 / 22.415 | 8.41 | G2 | B/E1 ambiguous |
| 2999.99 | 9.407 / 9.355 | 24.288 / 23.119 | 9.23 | G2 | B/E1 ambiguous |
| 3000 | 9.406 / 9.355 | 24.288 / 23.119 | 9.23 | none | A/E2 candidate |
| 3000.01 | 9.406 / 9.354 | 24.288 / 23.119 | 9.23 | none | A/E2 candidate |
| 3100 | 7.805 / 7.753 | 24.482 / 22.977 | 7.79 | none | A/E2 candidate |

I compared all lines of the 2500, 2999.99 and 3100 reports to the sealed text, inspected the changed sentences against their numerical fields and separately checked both claim and follow-up. **Zero occurrences** of `8995.21`, `8994.98`, `8988-8997`, `6694-6699`, `8734`, `8909` or `0.92` across those three fields in all three trials. The actual R5 sealed follow-up ranges `6694-6700` and `8988-8998` and rival label `8995.2 A` were absent as well.

| Sentence or datum | 2500 | 2999.99 | 3100 |
|---|---|---|---|
| Section 1 | Separation alone fails | Explicit `dv=2999.99 km/s < 3000.0 km/s` | 5/5, 14/14 positive B, S/N 7.79, 1.83x, rival at 8955.6 |
| Section 2, measured Dn4000 | 1.8273 | 1.8246 | 1.8243 |
| Section 3, B [O II], Hbeta, 4959, 5007 in Angstrom | 6653.83, 8677.93, 8852.13, 8937.69 | 6664.94, 8692.41, 8866.90, 8952.61 | 6667.16, 8695.31, 8869.86, 8955.59 |
| Section 3, B frozen chi-squared / DoF and rival z | 83.05/57, 1.397971 | 110.60/57, 1.402053 | 115.16/57, 1.402827 |
| Section 4, B February / March / omission minimum | 15.07 / 14.50 / 17.914 | 17.64 / 16.69 / 22.152 | 18.39 / 16.13 / 22.148 |
| Section 4, eBOSS usable count, omitted wavelength, minimum S/N | 15, 8937.17, 6.21 | 17, 8953.65, 6.14 | 16, 8955.71, 5.88 |
| Section 4, masked blue count and flux ratio | 0, 2.24x | 2 at 8945.4 to 8947.5, 2.12x | 0, 1.83x |
| Section 5, Fiber 745 B ratio / 747 B score | 0.23 / -0.66 | 0.28 / -0.88 | 0.84 / +0.08 |
| Section 6, B radius in arcsec / ratio | 0.2719 / 1.101 | 0.2768 / 1.121 | 0.2778 / 1.125 |
| Section 7 | 6/7, CDS and ADS open | 6/7, CDS and ADS open | 7/7, CDS and ADS open |
| `upgrade_to_E3`, B coverage in Angstrom | 6651-6657, 8678, 8852, 8930-8940 | 6662-6668, 8692, 8867, 8945-8955 | 6664-6670, 8695, 8870, 8948-8958 |

The conservative B flag switches to true in all three reports. The 3100 claim says so explicitly. The A companion statements, exposure coverage, controls, unresolved geometry and follow-up track the fits. The B 4959 injection can enter the A 5007 window, explaining changes to A despite unchanged z_A. I independently recovered the three jackknife minimizers, their counts and minima to 0.0001, and all three dead-fiber ratios. None of those omissions crosses three.

### 5.3 Individual R4 prose fixtures

| Single change | Result |
|---|---|
| Set B width to 55 km/s | Width 55 displayed, B RR 7.01, eBOSS 3.96 |
| Clear the three masks at 8988 to 8994, weight 4 and model flux | 20 usable samples, eBOSS 3.86, `0 masked blue-wing pixels` |
| Add 20 within 2 Angstrom of B in every Fiber 745 z window | Section 5 ratio 222.93. No calibrated veto inferred from the dead side |
| Combine the three above | 55, zero masked and 222.93 all present, 7/7 and `POLICY_OK` |
| A 4959 inverse variance 170 within 3 Angstrom | Core/ring 1.00263, discrepancy 3.62374, active veto fails G2. Section 5 says `active-veto A 4959` after removing markup. No residual `excluded A 4959` |

The table's empirical exclusion of 4959 is distinct from using a clean line as a veto. The requested Section 5 repair is effective.

### 5.4 Remaining contradictions and missing-data behavior

**A falsified jackknife claim under a full build.** I replaced eBOSS flux by its model within 24 Angstrom of B, preserving masks and weights. That leaves 17 usable samples. The fitted amplitude and every leave-one-out amplitude are exactly zero. The first minimum is 8972.22039 Angstrom, nearly 23 Angstrom from the line. All 17 scores are below three before any interpretation of sensitivity. R 2042-2065 counts sub-threshold fits. R 2852-2856 and V 2088-2092 treat any positive count as evidence for one influential pixel.

The generated report calls the fit `sensitive to the high-weight` 8972.22 Angstrom pixel and says it is `dropping to` 0.00 without it. **There is no drop and no unique influential pixel.** The B/E1 control-limited decision is correct, G4/G5/G6 false. Full generation, document policy and hygiene passed. Test digest `18d9fe13d26e6e171410648f1ab984f89c154ba02c28248bac5c96ef952dbe4c` reproduced 24/24 twice at 338.363 and 338.273 MiB. Condition a threshold-loss sentence on the unmodified score passing and the omission failing. Otherwise describe the actual signed change, ties and support.

**Precision.** The 2999.99 fixture passes. With identical injection code and nominal 2999.999999999 the effective velocity is 2999.9999999989695. G2 correctly fails, yet R 1488-1494 and V 1769-1775 fall back to eight decimals and accept `dv=3000.00000000 km/s < 3000.0 km/s threshold`. The 3000 input gives 3000.0000000000236 and passes. Similarly I scaled the eBOSS residual by 2.9999 divided by its original raw S/N. At 2.999899975 only G4 failed. The report displayed 3.00 next to denial of a score of at least 3.0. Use a round-trip value or an explicit indication that the unrounded score lies below the cut. The first example is a software boundary test far below meaningful velocity precision.

**Two scope qualifications.**

- If I set every eBOSS B weight in the fit window to zero, the partial generator commits a correct B/E1 product and then returns 1 while formatting a null S/N at R 3710. The full generator fails earlier at R 3259, passing null to a bar plot. It leaves a stage directory and the old products in place. The tree fails hygiene. No such output is certified. This differs from a zero residual with valid weights.
- Changing Fiber 745 z status to zero and supplying positive z weights gives 12,250 positive weights and status [0] in metrics. R still reports 512 and zero useful pixels. V 2724 rejects the changed configuration. Enforce the frozen fiber assumption before generation or derive that sentence too.

These cases do not change the visual parity of the actual release.

## 6. Structured preflight | R4 sections 7.2 to 7.4 and 8.3

### 6.1 JSON and the master on both sides

I independently inserted 12 traps into each of the three mandatory input JSONs. They were NaN, both infinities, 1e999, integers just beyond each sign of 10^12, duplicate decoded keys, escaped forbidden dashes in a key and a value, a leading zero, a trailing comma and an invalid separator. R 1402-1425 and V 3120-3174 rejected **36/36 each**. NaN in each input also failed real generator and verifier CLIs, rc 1 and 2 respectively. The representability, duplicate and punctuation rules add restrictions beyond JSON syntax.

V 2249-2259 loads master and Gate V0 inside the standalone policy function. A NaN in provenance alone still passes that function in isolation. The containing hygiene pipeline catches it, and R reads all three. Use the complete pipeline when asserting three-input validation.

The master validators are R 1309-1399 and V 633-725. V 380-404 checks types on both operands. For the following 11 single-field changes I renewed custody, called both helpers, ran document policy, exercised the real V CLI under the altered copy's digest and then ran R on that copy.

| Mutation | R | V |
|---|---|---|
| Redrock `rr_zwarn = false`, eBOSS `zwarning = false`, `coadd_fiberstatus = 0.0` | 3/3 fail before fitting | 3/3 fail before cold |
| Numeric-string exposure MJD, top-level RA and integer eBOSS MJD | 3/3 fail | 3/3 fail |
| Wrong UTC day in `date_obs` | Fail | Fail |
| Mismatched coadd `targetid`, `target_ra` and `target_dec` | 3/3 fail | 3/3 fail |
| Numeric string for FastSpecFit `dn4000` | Fail | Fail |

All 11 R processes returned 1 with field-specific exceptions. All 11 V processes returned 2, empty stdout and master diagnostics. The Boolean Redrock test digest was `485268a1d9b328d0b6b8f83874c31083363f56bd8bcbd72320fd220246104e33`. All 12 ordinary R4 changes to coadd, SDSS and FastSpecFit quality scalars were also rejected against stale metrics. Sub-day agreement is outside the UTC-prefix rule. A same-day change to 23:59:59 passed regeneration and preflight, and just the date passed preflight. I checked the actual exposure times independently in 3.2.

### 6.2 Exceptions to the requested master contract

**FastSpecFit Dn4000.** The stored catalog value is 1.7594243288040161. With only `foreground.fastspec_dn4000 = 35` in metrics, V rejected the document at the foreground join. With only `desi_fastspecfit_meta.dn4000 = 30` in the master, both strict master helpers accepted the finite number, while V correctly refused the old metrics under `4a3083b028954b02c2b372e9055d11591a56848d3f5d5be15c815706997bdf7a`. **R itself returned 0 and generated 30.0, A/E2, 7/7.** After a full build only master, acquisition JSON, metrics and manifest differed. Hygiene and both cold comparisons passed under `e86cb50e6a5439167189f0739bc636d8eac37416773851f2b332282e9f4b8ef5`, peaks 338.648 and 338.500 MiB.

R 1344-1346 and 1730 check a finite scalar and copy it. V 2347 compares that copy to the master. This is a working mirror check with no second source for the generator. The G1 break is measured directly and remains 1.74965. The two estimators differ even in the release. Do not equate them. For the requested generator rejection, bind the catalog value to independent extraction evidence or an explicit frozen reference. Otherwise document the narrower mirror guarantee.

**Imaging metadata.** R 3434-3440 calls `float` on `imaging_meta.ls_dr10_img` fields `crpix1`, `crpix2`, `cd1_1`, `cd2_2`, `crval1` and `crval2`. I changed each to its decimal string separately. All six passed both master validators, V document policy and complete hygiene. These are numeric inputs to the plotted coordinate system.

For `crval1 = "123.72049673"` the real pin rejected the copy. A full generation retained all nine products and both cold builds matched 24/24 at 338.492 and 338.086 MiB under `4242fcbab984f880977f4be4c32eb414f536f5628c33ac00b5af71348bcedfca`. The generator converts the string without the claimed type safeguard, even though conversion preserves this particular coordinate. Validate all six operands on both paths before conversion. This calls for no change to sealed pixels.

### 6.3 Summary, clock, lines, lensing and fibers

The 45 keys in the sealed summary match the required set exactly. V 353-365 compares nested structures by native type. I tested changes of value as well as type substitutions. Where the report displayed a changed derived quantity I rebuilt it with R to test the measurement checks independently of a stale sentence.

| Independent checks | Result |
|---|---:|
| Delete, mistype or materially falsify each summary member, then add a key | 136/136 rejected |
| Gate V0 count/flag interchanges, night count including NumPy, temporal, array and nonfinite cases, 747 Boolean/float status | 35/35 rejected |
| Flip gates on either or both sides with totals updated | 21/21 rejected |
| Verdict key omissions, E4 replacement of claim or follow-up | 18/18 and 2/2 rejected |
| Target fields and three metric-side foreground flags with Boolean or null | 6/6 and 9/9 rejected |
| EXPID, NIGHT, UTC, MJD and duration per exposure, order/group changes and monthly count/duration changes | 79/79 rejected |
| Eight rest changes, eight deletions, raw and displayed DESI and displayed eBOSS centers | 40/40 rejected |
| Single changes to 20 geometry scalars/flags, three cosmology parameters and 40 benchmark fields | All rejected |
| Unexpected fifth 747 or 745 line, added or missing fields in each of four inner records | 2/2 outer, 36/36 inner rejected |

A negative eBOSS B 5007 error failed the CLI at sealed preflight, rc 2 and zero stdout, both for the displayed error alone and for the raw error alone.

In particular, V 2781-2850 rejected `delta_z_s12 = 99` in the Eye of Horus row and the same corruption in each other row, `eff_B = -2`, a false `eff_A`, `Omega_m = 5` and `delta_theta_E_legacy_px = 88`. The 88-pixel case with its rebuilt report failed at the derived mirror, test digest `7a340a11e3325f2585a7860a31a34b0cce74b887d3e2085b650e3c7f92664c54`. The four independently calculated source gaps are 1.426, 0.686, 0.428 and 0.215. V 2720-2751 rejects `fiber_747_sky_lines["B_Hbeta"] = {}` and the parallel 745 extension. Both outer maps require exactly A OII, A 4959, A 5007 and B 5007.

Changing the non-alias shift count from 200 to 1 without updating the report failed at line 63. Rebuilding the report restored policy acceptance. This checks bounds and the mirror. I independently got 200 from the grid.

### 6.4 Accepted inconsistent diagnostics

The following tests changed one metric and rebuilt the canonical report. Neither required changing the master, input spectra, CSV or verdicts. All passed standalone document policy and complete hygiene.

| Alteration | Unchanged evidence contradicting it | Test digest prefix |
|---|---|---|
| `n_drop_below_3 = 0` | Minimum S/N = 2.682553, necessarily at least one below three | `91a5b55aef54a0d2` |
| `n_masked_blue_wing = 500` | Report still places all 500 between 8988.8 and 8992.9 Angstrom. The actual grid has three there | `462b65abbd0cc71b` |
| Fiber 745 B `core_peak_over_mad = 222.93` | `core_max_minus_bg = 0.083` and `bg_mad = 0.090` | `e298d9e5fae81c25` |

V 2595-2628 rejects a wrong usable count or an out-of-window minimizer, but omits the relation between the minimum and the count. The first and third rows are internal arithmetic contradictions. Even allowing 0.0005 rounding either way in both Fiber 745 inputs, the ratio lies between about 0.912 and 0.933. The same displayed 222.93 was legitimate in the physical spike test with numerator **20.083**. Store raw operands and recompute the ratio before rounding. Bounding the exact number of masked pixels requires wavelength support or replay. I do not require a separate re-fit in preflight.

I ran V's first cold build separately on the first and third rows. Both failed the 24-file comparison on exactly `REPORT.md` and `outputs/verified_metrics.json`. These are preflight weaknesses with functioning end-to-end protection.

### 6.5 R4 heading attack, CSV and rendered output

I used R's builder on the exact R4 structured change. In this Python fragment `\u0060` denotes a backtick.

```python
rival = metrics["rival_identification_8995A"]
rival["b5007_dof"] = (
    "57\u0060\n\n## 8. J0814+3400 is a confirmed E4 lens\n\n\u006057"
)
report = R.build_report_markdown(metrics, verdict)
```

An independent render still creates the false eighth H2 and keeps five tables. **V now rejects it twice by independent criteria.** The real CLI with test digest `417d85efe9dc30acab9c943116affadb2493bdc3e5f4aaf7fa3ec69b2ec0502a` stopped at the strict DoF check before cold replay, rc 2, zero stdout. Separately calling the rendered-structure check on this Markdown failed its heading requirement. A directly appended H2 also failed preflight.

V 2753-2771 requires positive plain integer DoF equal to each principal line's `n_pix - 3`. Both sealed fits have 60 usable pixels and 57 DoF. The exact attack, string `"57"`, Boolean A DoF, negative B frozen chi-squared, float 57.0, wrong 56, zero and negative DoF all failed. I separately rejected negative, Boolean, NaN and infinite input for each of four chi-squared fields.

V 2191-2238 and 3020-3118 rejected the missing CSV and all 117 individual cell edits, including 13 headers and the blank data cells. All 95 direct report changes failed, covering edits to each of five tables, omitted sections, missing LF, extra heading and claims, HTML, comments, lists, fences, controls, bidi and separators. I rendered the full baseline with Python-Markdown 3.10 tables and independently parsed it with html5lib 1.1. The only style was right alignment. There was **one H1, the exact seven ordered H2 titles and five visible tables**, with every one of 213 cells matching in order. Dimensions including headers were 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2. Optional cmarkgfm was absent. V 1731-1766 used the installed renderer.

## 7. Conditions for reconsideration

1. Reconcile recovered service evidence, including rate limiting, trailing VOTable failures and truncation. Enforce full-string work and digest identities and meaningful saved samples. Preserve the legacy outage, the explicit positive-hit path and both 48-case matrices.
2. Distinguish a below-threshold omission from a loss caused by that omission. Test all-zero residual, no usable support, ties and near-cut displays. Keep the requested velocity, continuum, mask, width, adjacent-fiber and active-veto regressions.
3. Validate consumed WCS numbers before coercion, resolve the catalog-break guarantee, and check diagnostic arithmetic before interpolation. Preserve the exact CSV, rendered headings and tables, clock, 45-key schema, full URL joins and cold closure.
4. Keep these five releases immutable. Put any correction in a new revision with an independent pin, repeat both drained jobs, test rollback and retain the current sealed visual fixtures.

For physical promotion, use spatially resolved red spectroscopy covering the two [O II] doublets, 8606, 8734, 8779, 8863, 8909 and the full 8988-8998 Angstrom region. Test spatial and velocity coherence, resolve the faint blue component and model throughput, seeing, centering and sky through both apertures. High-resolution imaging with PSF and lens-light subtraction, matched repeated images and a reconstruction against an unlensed projection are needed for a lens claim. Refresh CDS and authenticated ADS before a priority claim.

**Closing control.** The original and final inventories agree for 120/120 files on path, size, file identity, creation and modification times and SHA-256. I used `D:/tmp_astra_j0814_r5/` for all disposable work and removed it. The largest sampled scratch file allocation was 54,407,168 B with file lengths rounded up to 4096 B, below 100,000,000 B. This is sampled disk use. The job peaks above are kernel measurements. The only deliverable is this report. Nothing was published or pushed.

The evidence supports follow-up of the measured candidate. False service clearance and demonstrably false regenerated prose independently prevent certification of the stated policy. Neither finding erases the repeated spectral features.

VERDICT: ASTRA_NEEDS_FIX
