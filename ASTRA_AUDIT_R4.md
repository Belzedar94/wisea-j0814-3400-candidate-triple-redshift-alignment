A . E2 . [OBJ]

# ASTRA_R4 | Independent P2 referee report for WISEA J081452.91+340029.1

**28 December 2026 | Withhold P2 certification. Retain the candidate.** The two main emission features recur on five DESI nights. My independent spectral fits recover the tabulated measurements, including a weak, pixel-sensitive eBOSS counterpart at 8995.21 Angstrom. The evidence supports `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. The line identification for the second emission system remains uncertain. I find **zero confirmed lensed source planes**, gravitational lensing **E1**, `benchmark_beaten = null` and `published_or_pushed = false`. CDS and authenticated NASA ADS priority checks remain open.

The supplied release passes byte custody and both resource tests. Four findings prevent certification of the stated policy.

1. An explicit positive SIMBAD result can disappear from the Gate V0 decision when the enclosing record retains the old outage status. In a separate simulated recovery, a VizieR query error became a checked zero.
2. The R3 separation fix works, but the regenerated candidate at 3100 km/s cites a decisive eBOSS pixel **39.38 Angstrom from the fitted center**, outside its 24 Angstrom half-window. The proposed follow-up also misses the moved lines.
3. Replacing integer zero by Boolean false in the master Redrock warning field survives preflight and both cold comparisons under the copy's own digest.
4. An unchecked degrees-of-freedom field can insert a visible eighth heading claiming E4 lensing. Standalone document policy accepts it. Cold regeneration catches the change.

These are controlled tests on disposable data. **No substituted tree passed the supplied R4 pin in my tests.** No synthetic lead below is evidence of prior publication or of a lens.

## 1. Scope and R3 disposition

I audited schema `"1.0"`, Revision 4, DESI TARGETID `39632960101548185`, eBOSS `9358-57749-0405`, ICRS (123.72049673031741, +34.00803512596729) deg. I reviewed the [R3 audit](ASTRA_R3_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v4/README.md), [REPORT](bundle_p2_j0814_triple_z_v4/REPORT.md), [Gate V0](bundle_p2_j0814_triple_z_v4/GATE_V0_REPORT.md), [red team disclosure](bundle_p2_j0814_triple_z_v4/RED_TEAM_AUDIT.md), [verdict](bundle_p2_j0814_triple_z_v4/VERDICT.json), its output twin, the CSV, metrics, three frozen JSONs, six NPZs and both programs. R and V followed by line numbers refer to [reproduce_all.py](bundle_p2_j0814_triple_z_v4/reproduce_all.py) and [verify_offline.py](bundle_p2_j0814_triple_z_v4/verify_offline.py).

| R3 item | R4 disposition | Evidence in this report |
|---|---|---|
| 1.2 | Original archive substitution closed. Qualification on URL identity | Section 2.2, all 39 filenames, all 28 night paths, 11 remaining URL-only substitutions |
| 6.3 | Closed through regeneration | Section 6.2, exact duplicate Zenodo search loses G7 and A/E2 |
| 6.4 and 9.2 | Named regression cases pass. **Blocking** mixed-state and false-zero cases remain | Sections 6.3 to 6.5 |
| 7.2 | Closed for the seven-code table | Section 5.1, 8192 combinations, 3072 consistent with the derived predicates, seven codes generated |
| 7.3 and 9.1 | Separation, disagreement and the five specific clauses repaired. **Blocking** false prose remains | Sections 5.2 to 5.4 |
| 7.5 | Three-input strict parsing works in both pipelines. Master type checks incomplete | Sections 7.1 and 7.2 |
| 7.6 and 9.3 | Rest wavelengths, ordinary flag changes, benchmark rows, shift display and inner fiber fields repaired. **Blocking** false accepts | Sections 7.2 and 7.3 |
| 7.7 | CSV, direct grammar and visible cells pass. **Blocking** structured input reaches prose | Section 7.4 |
| 9.4 | Resealing, jobs, direct byte checks, rollback and visual parity pass. Physical follow-up outstanding | Sections 2 to 4 and 8 |

**Trust boundary.** I used the four supplied digests as independent anchors. On changed copies I renewed the affected sibling lengths and hashes unless testing a stale receipt, then computed a disposable manifest when exercising the CLI. A test pin lets the modified bytes reach later checks. It confers no authority over the release. I distinguish invalid receipts from valid evidence of a possible hit, and preflight from cold reproduction. I do not require policy to reproduce pixel arrays or authenticate arbitrary notes.

## 2. Custody, execution and visual parity

### 2.1 Four seals

I enumerated literal ASCII paths, inspected lexical ancestors, rejected reparse points, checked regular files with one link, and recomputed each sorted two-space LF manifest from the 23 payloads. Each reconstructed manifest matched the stored bytes. All four had exactly the three directories `data`, `figures`, `outputs`, 24 files, zero caches and equal verdict twins.

| Revision | Bytes including manifest | SHA-256 of SHA256SUMS.txt |
|---|---:|---|
| 1 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |
| 4 | 8,636,533 | `92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690` |

R4 is below 40 MB. My independent strict decoder accepted 6/6 JSONs. All 14 text files decode as UTF-8. I found zero U+2013 or U+2014 in the raw text and PNG streams, recursively decoded JSON keys or values, or PNG metadata. The six NPZ archives are binary science arrays. Both R4 verdicts have literal Boolean false for publication. Intake and closing inventories agree on all 96 file paths, sizes, file IDs, creation and modification times and SHA-256 values.

### 2.2 Provenance and filesystem tests

All eight sibling names, byte lengths and digests agreed. Across revisions the upstream lists are equal. I found **39 distinct filenames, 39 distinct HTTPS URLs, 39 distinct lowercase 64-hex digests**, positive sizes totaling 2,291,133,405 declared bytes. For each of 14 master EXPIDs, I reconstructed both complete DESI iron exposure URLs using the NIGHT, padded EXPID and r1 or z1 filename. All 28 matched.

The other eleven names are `coadd-sv1-dark-6412.fits`, `redrock-sv1-dark-6412.fits`, `fastspec-sv1-dark-6412.fits.gz`, `sparcl_target.json`, `spec-9358-57749-0405.fits`, `spPlate-9358-57749.fits`, `spZbest-9358-57749.fits`, `ls_dr10_img.fits`, `ls_dr10_mod.fits`, `ls_dr10_res.fits` and `sdss_img.fits`. I checked the FITS basenames, plate/MJD/fiber and the imaging coordinates, layer, 128-pixel size and 0.262 arcsec scale. The SDSS request says `bands=griz`, whereas the master and three-plane array use `gri`. The third plane is consistent with the adopted i label. The request alone does not establish which bands the server returned. SPARCL carries a separate object UUID. The original source responses and extraction history are outside this offline test.

V 610-698 rejected 8/8 stale sibling hashes, 156/156 repeats of whole records or individual filename, URL or digest, 28/28 wrong cframe nights and 39/39 replacements of filename and URL. In particular record 32 replaced by `other.fits` at `https://example.invalid/other.fits` failed at provenance, rc 2, zero stdout, under test pin `4923a80dedd1ba422b50835c228867aca82ddac8a4fb352f5465c2f3482635d4`.

**Limit of identity binding.** V 675-677 requires a cframe path substring. V 682-697 requires the other eleven filenames. For each non-cframe product separately, replacing only the URL with the unrelated HTTPS URL above passed the provenance function. Swapping the spec and spPlate URLs also passed hygiene under test pin `c528793cf5c6fa6c12ca1eba9b0411771690733f0278494e32b54cb455c97853`. The release pin protects the actual pairs. Independent identity checks at this layer establish name coverage and uniqueness, with no full URL-to-product join for those eleven.

V 71, 388-490 and 517-607 keep the lexical path for ancestor checks before any link resolution and enforce the fixed file set. Root and ancestor junctions, second links to README, manifest or metrics, an ordinary extra directory, `output` plus U+017F and an extra manifested file all failed in my CLI tests. V 3073-3138 rejected a one-byte append to each of the 24 paths separately and deletion of each path separately, plus links and extra entries. This tests static closure with the manifest included. I did not simulate a concurrent writer.

### 2.3 Two complete drained jobs

Windows 10 x64 build 19045, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8. Each job started with a fresh byte-checked tree, isolated temporary and Matplotlib directories, user site disabled and BLAS, OMP, MKL and NumExpr thread counts set to one. The verifier and generators ran with loopback proxies on port 9. I redirected TEMP, TMP, TMPDIR and the Matplotlib cache into the designated workspace. The largest sampled scratch allocation across the two outer runs was 44,314,624 B (file sizes rounded up to 4096 B). I reused or removed the small copies between tests to stay below 100,000,000 B. This is a sampled disk figure. The memory peaks below come from the kernel. I checked the imports and warning policy. No prohibited network or astropy import or warning filter was found. This was an offline replay with proxy precautions, without an OS network sandbox.

```text
OPENBLAS_NUM_THREADS=1
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 92c623724a6f1cf1af188e1bf4440bb54bab3af1486a11f6dd87331f531d9690
```

I created a new unnamed Win32 Job Object for each outer run. I launched the verifier using `CREATE_SUSPENDED | CREATE_NO_WINDOW` (0x08000004) with file-backed stdout and stderr. Before ResumeThread I verified assignment, membership and exactly one active process. I polled JobObjectBasicAccountingInformation at about 10 ms until `ActiveProcesses == 0`, waited on the parent handle, checked zero again and read `PeakJobMemoryUsed` from JobObjectExtendedLimitInformation. The limit is **419,430,400 bytes for the entire job**. The second launch followed drainage and comparison of the first.

| Job | PID | UTC start to finish on Dec 28 | Elapsed s | Polls | Total / max active / final | rc | stdout / stderr B | Peak B | MiB | Margin B |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| 1 | 12988 | 04:00:17.892 to 04:04:50.655 | 272.762 | 25,189 | 85 / 3 / 0 | 0 | 1560 / 0 | 403,439,616 | 384.750 | 15,990,784 |
| 2 | 3656 | 04:04:51.062 to 04:09:38.057 | 286.994 | 26,525 | 85 / 3 / 0 | 0 | 1560 / 0 | 403,337,216 | 384.652 | 16,093,184 |

Each emitted `ALL_CHECKS_PASSED`, **19/19 T cases** and **42/42 C cases**. Both inner builds per job returned 0 with empty stderr and 24/24 closure. The inner peaks were 337.004 and 337.477 MiB, then 337.523 and 337.602 MiB. Both outer trees remained byte-identical to the release.

| Built-in cases | Coverage confirmed in each execution |
|---|---|
| T1 to T4 | Zero background, single night, lost eBOSS, sky artifact |
| T5 to T10 | Rollback, recovery, partial marker, lens and benchmark guard, types and clock, CSV and rendered report |
| T11 to T16 | Single B feature, stronger Hbeta, contaminated A 4959, foreground failure, VAC hit, retained tree |
| T17 to T19 | Joint failures and imaging, Gate V0 changes and recovery, separation, method disagreement, clean A 4959 and invalid provenance |
| C1 to C9 | Argument and pin failures, rogue file, cache, extra directory, partial marker |
| C10 to C19 | Dash, duplicate key, NaN, import and warning policy, verdict twins, gate, lens, summary and flux |
| C20 to C30 | Two table changes, fence, comment and line separator, hard link, junction, non-ASCII directory, extra manifested file, overflow and null night |
| C31 to C36 | VAC, unfinished comment, OpenAlex failure, ADS contradiction, unfinished style and duplicate upstream |
| C37 to C42 | Duplicate Zenodo query, CDS label, serialized rest wavelength, master warning, benchmark E4 and SDSS product |

V 3795-3982 invokes each C case as a real CLI and requires rc 2, empty stdout, `VERIFY_FAIL:` and the designated diagnostic substring. T18 tests selected receipts. T19 checks decisions and selected phrases. Their success does not imply semantic completeness.

### 2.4 Independent wipe, restart and raster proof

I separately removed the nine generated files on each of two fresh copies, checked that exactly 15 remained, then ran `python -B -W error::RuntimeWarning reproduce_all.py` in two more drained jobs. PID 11016 took 16.151 s and peaked at 360,943,616 B. PID 19228 took 16.418 s and peaked at 359,931,904 B. Each drained two processes to zero with rc 0, stdout 130 B, stderr 0 B. I compared bytes directly between each result and the release and between the two results. **Sealed = Cold 1 = Cold 2 for 24/24**, including every retained file and the manifest.

I also seeded all nine destinations with distinct prior contents. A simulated fault after replacement 3 restored 9/9. In a separate restart I supplied a journal and backups, changed all nine destinations and invalidated a scratch NPZ to prevent a successful rebuild from concealing failed recovery. Again 9/9 were restored. Both expected generator failures returned 1 and left no journal, backup or stage. These tests cover R 3398-3453 under the specified failures, without claiming power-loss durability.

**14/14 byte parity with R3.** All nine data files, `outputs/line_measurements.csv` (SHA-256 prefix `d3f1b1c6889b653f`) and all four PNG streams matched. The remaining ten files changed, including the new manifest. I additionally decoded both revisions' full native RGBA arrays with Pillow 12.0.0, compared every pixel and checked metadata including 299.9994 dpi. No visual difference exists. This directly carries forward the R3 1:1 visual fixtures. I did not repeat the manual tile-by-tile inspection.

| Figure | Native pixels | SHA-256 prefix | R3 fixture preserved |
|---|---|---|---|
| 1 | 4050 x 2910 | `f892114e976df9c4` | Error-bar clearance, absorption labels, masked eBOSS gaps |
| 2 | 3960 x 2460 | `d71b9d8da146e211` | Split labels, legend placement and three-decimal omission minima |
| 3 | 3960 x 2400 | `b4d9a9c8f4920646` | Control histograms and Hbeta callout at the sealed strength |
| 4 | 4140 x 2430 | `c71847c329837314` | WCS orientation, apertures, radius difference and benchmark markers |

The parsed body of `make_figures` is unchanged from R3. The stronger-Hbeta decision was independently regenerated without plots. The pixel comparison above applies to the sealed rasters.

## 3. Independent spectroscopy

### 3.1 Foreground and two line patterns

My measurement program imported neither R nor V. I read all six NPZs with pickling disabled. I used positive inverse variance and the supplied masks, double precision, a whitened design matrix and a singular-value pseudoinverse. Formal errors come from the row norms of that inverse. I fit a constant and slope with a unit-area Gaussian or equal-flux [O II] pair at 3727.092 and 3729.875 Angstrom. The half-window was 24 Angstrom for emission. I used 1 Angstrom instrumental sigma for DESI and local wavelength step times pixel dispersion for eBOSS. These are conditional fits at the supplied redshifts and widths. The discovery search and its trials factor cannot be reconstructed here.

DESI and eBOSS foreground redshifts 0.64871987 and 0.64902973 give normalized separation 0.00018794. DESI delta chi-squared is 1607.05 and the quality flags are zero. My weighted rest-frame narrow 4000 Angstrom breaks in f_nu are 1.74965 +/- 0.04121 and 1.94309 +/- 0.14470. In 60 Angstrom half-windows with 260 km/s width, DESI Ca II K, Ca II H and G band score -4.79, -8.24 and -5.65. This supports a dominant passive foreground.

At z_A = 0.7697766241 and z_B = 0.7960820680 with 20 and 49 km/s intrinsic widths, I obtain `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. RR and FS denote Redrock and FastSpecFit continuum subtraction. Flux units are 10^-17 erg s^-1 cm^-2. The last four columns give formal S/N.

| Line | Observed Angstrom | RR flux +/- error | RR | FS | Local | eBOSS |
|---|---:|---|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.863 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.614 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.466 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.656 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.778 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.097 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.210 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

All 93 non-null flux, error and S/N entries agree within 5.99e-13 in absolute value. Three eBOSS A 4959 entries are correctly null. Signed discrepancies for F5007 minus 2.98 F4959 are -1.844 and +0.965 sigma. The A 4959 inverse-variance trough (core/ring 0.122) and the dead neighboring fiber deprive that line of useful veto power. Agreement within a broad error on either weak component carries little affirmative weight.

### 3.2 Persistence, clock and the second instrument

I joined EXPID, NIGHT, MJD and exposure time to the master, which identifies fiber 746 throughout. The largest timestamp difference from 1858-11-17 plus MJD was 0.397 ms. The master and cframes sum to 14,226.945 and 14,226.945007 s. The coadd field is 14,226.905273 s, about 0.040 s shorter. All round to the same tenth. UTC advances one day from each local observing label.

| NIGHT | UTC date | Exposures | Refit A 5007 | Refit B 5007 |
|---|---|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 3.187 | 2.835 |
| 20210212 | 2021-02-13 | 5 | 4.645 | 3.989 |
| 20210305 | 2021-03-06 | 2 | 3.453 | 2.609 |
| 20210306 | 2021-03-07 | 2 | 3.107 | 3.423 |
| 20210309 | 2021-03-10 | 4 | 4.273 | 2.901 |

Using pixel-weighted stacks and an interpolated foreground model, I recover 14/14 positive amplitudes for each peak. Omission minima are 7.532369 for A without 75102 and 6.356126 for B without 79546. February has 6 exposures, 6226.413 s and S/N 5.54584 / 4.81340. March has 8, 8000.532 s and 5.97459 / 5.10941. Shared calibration, fiber, sky reduction and foreground subtraction limit independence. The individual signs cannot be multiplied into a discovery probability.

**eBOSS is the weak link in recurrence.** B gives 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, ratio 3.56561 and formal difference 2.80509 sigma. Of 17 usable samples in its fit window, exactly one individual deletion drops the fit below 3. Zeroing the weight at 8994.975736 Angstrom gives 2.68260 instead of 3.94694. The blue pixels at 8988.766, 8990.834 and 8992.907 are masked. The corresponding generator experiment fails G4 and G6. This is a sensitivity test. There is no independent reason here to discard that pixel. eBOSS corroborates a wavelength. Transition identity and the flux discrepancy remain open given aperture, seeing, centering and residual sky.

### 3.3 Controls and rival identification

- The 62 DESI sky maxima for A/B are 2.321/2.809. The 100 FS galaxy maxima are 2.277/3.870. Fiber 747 gives +0.656/+0.368. Fiber 745 has status 512 and zero useful z weights. Its unweighted diagnostic cannot exclude leakage on that side.
- The eBOSS B maxima are 1.656 for 91 usable sky fibers and 2.837 for 156 galaxies. The eBOSS **A** galaxy maximum is 3.328, above target A at 1.268. The cross-instrument control statement is defensible for B only.
- Dividing by the larger of one and 1.4826 times the median absolute deviation, I recover RR/FS, FS/FS and direct/direct scores of 8.13/8.18/8.08 for A 5007 and 6.75/6.70/5.32 for B 5007. B Hbeta falls to 2.75/2.37/1.67 and B [O II] to 3.36/3.80/2.85. A Hbeta is 2.84 under RR/FS. Both empirical three-line flags are false. G2 uses weaker formal companion criteria.
- For common shifts k/1000 with absolute k from 5 to 110, zero of 212 replicate both 3/3/5 patterns. One B-only hit disappears after excluding aliases within 0.003 of the other redshift. The maximum weaker principal score is 2.89016 overall and 2.42177 over the 200 retained shifts. These correlated local comparisons cannot establish survey-wide rarity or a false-alarm probability.

My fixed single-line chi-squared values are 59.046/57 and 87.273/57. I searched the B window over -4 to +4 Angstrom at 0.1 steps, widths 0 to 160 km/s at 10 steps, and red/blue [O II] ratios 0.5, 1 and 1.5. The best free single gives 81.681. A doublet gives 73.948 at center 8991.5101, z = 1.411575, width 60 km/s and ratio 1.5 on the grid boundary.

I held these profiles fixed, freed both amplitudes and fit the same intercept and slope in the same 8995.2101 +/- 24 Angstrom window for all three spectra. The following independent refit confirms the repaired R 2112-2131 estimator.

| Spectrum | Blue flux +/- error | Blue S/N | Red S/N |
|---|---|---:|---:|
| Coadd | 0.8740 +/- 0.2536 | 3.447 | 7.456 |
| February | 0.3263 +/- 0.3432 | 0.951 | 5.063 |
| March | 1.5133 +/- 0.3763 | 4.022 | 5.521 |

The blue component concentrates in March. Selection of the best template on the same data prevents reading the chi-squared improvement as a calibrated preference. The Hbeta alternative at z = 0.849845 predicts [O II] and 5007 with measured scores -2.40 and +1.61, which disfavor it. The [O II] rival survives, although it would leave the tentative B companions to be explained. Chance projection also survives.

## 4. Lensing and the four benchmarks

I integrated flat LCDM distances by 80-node Gauss-Legendre quadrature at Omega_m = 0.3. For an SIS, `theta_E = 4 pi (sigma_v / c)^2 (1 - chi_l / chi_s)` in radians. With FastSpecFit 257.33 +/- 20.33 km/s the efficiencies are 0.129344 and 0.152143. The predicted radii are **0.247011 and 0.290552 arcsec**, separated by 0.043540 arcsec or 0.16618 Legacy pixel. Using the eBOSS stellar dispersion 189.26 +/- 46.75 km/s instead gives 0.13361 and 0.15716 arcsec. A stellar dispersion is a model input with uncertain relation to the mass distribution.

I independently fit the central 20 x 20 pixels using a two-dimensional Gaussian with amplitude and constant background solved linearly. Convolved object FWHM is 1.260, 1.508, 1.405 and 1.248 arcsec in Legacy g, r, z and the third SDSS plane. The Legacy residual maxima within 1.5 arcsec are 2.42, 3.27 and 2.43 in units of outer-annulus robust scatter. Correlated residuals, unknown stellar PSF and a search over pixels limit this test. I find no established repeated image morphology or source reconstruction. R 2202 fixes the resolution flag to false. For this frozen system it records an adopted assessment. The program performs no automatic arc detection.

I checked the four cited papers separately from offline reproduction. Efficiencies below use the bundle convention **farther divided by nearer**, with the first two source redshifts for Jackpot. The ratios are my calculations from the tabulated redshifts.

| Literature comparison | Lens z | Sources | Confirmed planes | Efficiency ratio | Relevant observational distinction |
|---|---:|---|---:|---:|---|
| [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790) | 0.222 | 0.609, 2.035, 5.975 | 3 | 1.388 | HST arcs and spatially associated line emission, plus a doubly imaged distant source |
| [Eye of Horus](https://arxiv.org/abs/1606.09363) | 0.795 | 1.302, 1.988 | 2 | 1.528 | Distinct arcs, counterimage and spectroscopy |
| [AGEL150745+052256](https://arxiv.org/abs/2504.00656) | 0.594 | 2.163, 2.591 | 2 | 1.060 | HST and Keck lens model. Its reported beta of 0.953 is a separately inferred quantity |
| [AGEL035346-170639](https://arxiv.org/pdf/2509.15012) | 0.617 | 1.460, 1.675 | 2 | 1.091 | HST and resolved spectroscopy. An additional component is assigned to the second plane by modeling |
| J0814 | 0.64872 | 0.76978, 0.79608 proposed | **0** | 1.176 | Integrated spectra with no identified multiple images |

Three redshift patterns in a fiber do not establish lensing of either background source. The package's unresolved SIS radii are compatible with several source configurations. The stated E1 and null benchmark are required.

## 5. R3 sections 7.2, 7.3 and 9.1 | Decisions and truth of regenerated prose

### 5.1 Exhaustive decision check

R 2222-2246 and V 2576-2589 define peak presence as at least one of RR or direct reaching 5 for **each** system. Method agreement requires all four scores to reach 5. Separation uses the unrounded logarithmic velocity at or above 3000 km/s. G2 requires agreement, separation, both A companions at 3, at least one B companion at 3 and both contamination-aware veto results. The seven sealed gates agree with my evaluation.

| Gate | Sealed evidence and operative rule |
|---|---|
| G1 | Zero quality flags, delta chi-squared >= 500, normalized redshift difference < 0.001, break >= 1.4, Ca H <= -3 |
| G2 | Both methods, separation, A and B companion conditions and active ratio checks pass |
| G3 | Both peaks >= 2 in five groups, >= 4 in each monthly stack, omission minima >= 5 and at least 12 B positives |
| G4 | eBOSS B >= 3, with the sensitivity in section 3.2 |
| G5 | Relevant sky maxima exceeded and healthy 747 absolute scores < 2.5 |
| G6 | Relevant galaxy maxima exceeded, RR/FS principal scores >= 5 and zero joint shift hits |
| G7 | E1, null benchmark, unresolved flag, no verified space image, valid recorded receipts, zero hits, open services disclosed |

After removing docstrings, R 1328-1358 and V 1477-1500 have identical parsed decision bodies. I executed both for every Boolean tuple in argument order (presence, agreement, separation, A companions, B companion, ratio pass, G1 through G7). **8192/8192 full return tuples agree**. I separately imposed agreement implies presence and G2 equals the conjunction above, then checked an independently expressed branch order on the 3072 remaining tuples.

| Ordered outcome | Grade | All inputs | Consistent inputs |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4096 | 1024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2048 | 1024 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 | 1 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1016 | 984 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 | 1 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 | 30 |

There are six downgrades and one success. The helper trusts the supplied G2. Of 32 abstract success tuples, 31 contradict the derived predicates. The callers compute G2, so I count this as an interface precondition. Physical tests below are essential to establish what reaches the helper.

### 5.2 Regenerated branches and threshold tests

I performed a separate series of 39 changes on fresh copies, regenerated with `python -B -W error::RuntimeWarning reproduce_all.py --no-plots`, compared the twin verdicts, claim, E1/null/false limits and canonical report, and invoked V with the data directory and document root. All 39 returned `POLICY_OK`, including the false accepts detailed below. All seven codes occurred. These partial builds test decisions and text. They carry a partial marker and were never treated as sealed releases.

For the R3 injection I kept A and the original spectra, set `z_B = (1 + z_A) * exp(dv / 299792.458) - 1` in the master and added normalized profiles at rest 3727.092, 3729.875, 4862.683, 4960.295 and 5008.24 with integrated fluxes 2, 2, 3, 4/2.98 and 4. In the coadd and all r and z cframes I used sigma `hypot(1, wavelength * 49 / c)`. In eBOSS the instrumental term was 1.47 and the fluxes were doubled. These are logic probes with deliberately altered data.

| Input km/s or experiment | A RR / direct | B RR / direct | eBOSS B | Failed gates | Outcome |
|---|---:|---:|---:|---|---|
| 2500 | 7.601 / 7.549 | 20.879 / 22.415 | 8.41 | G2 | B/E1 ambiguous |
| 2999.99 | 9.407 / 9.355 | 24.288 / 23.119 | 9.23 | G2 | B/E1 ambiguous |
| 3000 | 9.406 / 9.355 | 24.288 / 23.119 | 9.23 | none | A/E2 candidate |
| 3000.01 | 9.406 / 9.354 | 24.288 / 23.119 | 9.23 | none | A/E2 candidate |
| 3100 | 7.805 / 7.753 | 24.482 / 22.977 | 7.79 | none | A/E2 candidate |
| 74 percent B coadd residual | 8.129 / 8.078 | 5.176 / 4.810 | 3.95 | G2, G6 | B/E1 ambiguous |

The nominal 3000 injection evaluates to 3000.0000000000236 km/s in binary floating point. Both programs use `>=`. At 74 percent I replaced flux within 24 Angstrom of B by model plus 0.74 times the residual. The claim names failed two-method agreement. Neither inadequate separation nor that disagreement now produces NULL.

I also called R's science, CSV and document routines directly on ten further input variants and checked the serialized outputs with V in document mode. All ten gave `POLICY_OK`.

- The remaining R3 injections at 2000, 2400, 2600, 2700 and 2900 km/s all gave ambiguity. G2 alone failed at the last four. G4, G5 and G6 also failed at 2000.
- Adding a Gaussian of width 1.8 Angstrom to the RR model at B with height 0.065 gave RR/direct 5.47/6.63 and failed G3. At height 0.10 the reverse disagreement, 4.64/6.63, gave ambiguity with G2, G3 and G6 false.
- Replacing all three B companion windows by models across coadd, cframes and eBOSS, with matched FS continuum, retained B 5007 and gave the repeated unidentified outcome. Keeping 15 percent of the coadd residual gave B [O II]/Hbeta 0.55/0.50 and the same result.
- Adding peaks 0.25 and 0.31 with widths 2.2 and 1.8 Angstrom at the Hbeta rival's predicted [O II] and 5007 updated its reported scores to +1.88/+9.48. The rival diagnostics remain exploratory and do not enter a separate veto.

The original 39-run series also established these branch distinctions.

- Erasing B [O II], Hbeta and 4959 in the coadd leaves B 5007 at 6.995 and yields the repeated unidentified feature. Also erasing B 5007 from cframes and eBOSS fails G2 through G6 and gives ambiguity. Erasing only cframe B 5007 fails G3 and gives the control-limited result.
- Removing A Hbeta alone yields ambiguity. Setting `rr_zwarn = 1` alone or with that erasure gives foreground indeterminate. Injecting a B 4959 Gaussian of height 0.60 and width 1.16 Angstrom, with or without B companions, gives ambiguity.
- A galaxy artifact fails G6. Combining it with verified space imaging fails G6 and G7 and stays control-limited. Verified imaging alone, a VAC hit or a failed required query gives disclosure review.
- Boosting contaminated A 4959 gives a 5.81 sigma discrepancy with exemption and G2 still true. Boosting B Hbeta by height 0.34 and width 1.70 Angstrom switches the conservative-cut claim to success. The weak direct/direct B [O II] remains a qualification.

### 5.3 The five R3 contradictions, omission robustness and follow-up

| Intervention | Observed regenerated behavior |
|---|---|
| Replace both coadd 5007 windows by the RR model | Both RR scores zero, C/E1/NULL. The report states that a method falls below 5. An additional matched-FS repeat gives A 0.00/0.00/-0.05 and B 0.00/0.00/-0.29 in the methods paragraph |
| Replace eBOSS B by its model | S/N 0.00, failed G4/G5/G6. Sections 4 and 5 deny confirmation and identify the failed control comparison |
| Add height 1.8, width 1.8 Angstrom at B in DESI sky row 0 | Maximum 43.54 against target 6.99, G5 false. Section 5 reports failed sky control |
| Set the verified space-image flag true | G7 false. Section 6 and follow-up call for independent analysis of the flagged image |
| Set coadd ivar to 170 within 3 Angstrom of A 4959 | Core/ring 1.003, discrepancy 3.624, veto applied and failed. Section 3 describes the active veto and G2 fails. A residual reference in section 5 still calls A 4959 excluded |
| Retain z-camera residuals only on NIGHT 20210212 | Omission minima 1.700 and 1.397. The report states a persistence failure. The sealed 7.532 and 6.356 correctly give the positive sentence |
| Inject bright adjacent 747 signal | G5 false and the statement switches to exceeding the cleanliness bound |

R 1479-1507 and V 1724-1753 now change `upgrade_to_E3` from 3.57x to 4.82x under the partial residual, use a generic comparison for erased or zero flux, request only the remaining service after individual recovery, request neither after both recover, and flag invalid receipts or hits. A direct replacement by an E4 claim failed before regeneration. These checks close the specific R3 stale ratio, service and imaging branches.

### 5.4 Remaining contradictions in accepted products

**The 3100 km/s success itself falsifies full narrative coverage.** R 2078-2135 correctly moves the scan and Hbeta rival. R 1409, 1503-1506, 2633 and 2660, mirrored by V, continue to describe the old wavelengths. The shift is much larger than the instrumental width.

| Synthetic dv | B center and actual half-window in Angstrom | Distance of purported decisive 8994.976 pixel | Actual B [O II] center, Hbeta and 4959 |
|---|---|---:|---|
| 2500 | 8937.688, 8913.688 to 8961.688 | 57.287 | 6653.833, 8677.928, 8852.126 |
| 3100 | 8955.594, 8931.594 to 8979.594 | 39.382 | 6667.163, 8695.313, 8869.860 |

In both cases the report attributes the rival fit to 8995.21 and eBOSS sensitivity to a pixel and masked wing completely outside the fit. Follow-up still cites 6694-6699, 8734, 8909 and 8988-8997. Even the A/E2 claim points to the original 8995 rival. The data-dependent ratios 2.24x and 1.83x cannot correct the target of that observation.

Three further tests isolate the problem at the original redshifts. Setting the B width to 55 km/s leaves the report at 49. Clearing the three blue masks between 8988 and 8994, assigning weight 4 and model flux gives eBOSS 3.86 while the report still calls them masked. Adding 20 to the dead fiber's z flux within 2 Angstrom of B changes its unweighted core/MAD diagnostic to 222.93 while section 5 prints 0.92. The same stale 0.92 replaces 0.23 and 0.84 in the velocity probes. These are claimed measurements in R 2557, 2660 and 2715 and V 1796, 1897 and 1952. The dead side provides no calibrated veto.

Finally the 2999.99 test makes the correct decision but prints `dv=3000.0 km/s < 3000.0 km/s threshold` in the claim (R 1428, V 1673). Use enough digits to preserve the comparison or state that the unrounded value is below the cut.

## 6. R3 sections 6.3, 6.4 and 9.2 | Gate V0

### 6.1 What the frozen observations establish

Both evaluators reproduce the stored summary from the 2026-12-27T16:42:24Z record. They give `receipts_valid = true`, 0 hits and 0 failed or incomplete checks under a policy that separately identifies open services. The label is `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`. Both refresh flags are true.

| Source | Reconciliation |
|---|---|
| Official VACs | 2176 + 4110 + 1551 + 144 = 7981 rows before deduplication. No 15 arcsec match. Nearest separations 3705.906, 4662.146, 11315.270, 35499.901 arcsec. DESI ID tests true/0 twice, SDSS applicability false/explicit null twice |
| Zenodo | 20616755 has 4089 FITS rows, 20601415 has 1347 CSV lines, 14788014 has two scanned text files in the ZIP. The CSV supports a substring screen only |
| Nine papers | All nine source responses 200, 80 counted files including two PDFs. 2206.02764 has 11 PDF pages and 2512.04275 has 25. Ancillary 404s do not extend coverage |
| arXiv, DataCite, Zenodo APIs | The two direct arXiv searches give zero and the topic search two. Three direct DataCite and three direct Zenodo searches give zero. Zenodo topic total 6273 |
| OpenAlex and Crossref | OpenAlex totals 0, 11, 0, 5164. All 11 vetted work IDs distinct, five saved short-name tops match both ID and title. Crossref saves 5, 5, 0, 5 titles. Saved top results cannot establish exhaustive absence |
| NED | Preferred WISEA identity, type G, z = 0.648711, refcode `2024AJ....168...58D`. No lens designation in this record |
| SkyDex | Five false index flags, 20 URLs in ten HTML/Markdown pairs, no page token match. Of 43,476 blobs, 17 paths group into the Roman J222814.2-081432 and UCAC4 237-008148 slugs. Path-name coverage only for the tree |
| Euclid and space data | Q1 MER cone records 200 and zero rows. No verified high-resolution image. This does not establish exposure coverage |
| CDS and ADS | SIMBAD 404/timeouts, VizieR timeouts/database failure, ADS 401 with refresh true and negative false. Neither service provides negative evidence |

I kept the target searches frozen. No live CDS/ADS clearance, repeat survey query or upstream download is implied. A hit in a synthetic record below means a lead requiring review.

### 6.2 Exact R3 duplicate-query reproduction

On a clean copy I applied exactly the R3 semantic change.

```python
q = g["zenodo_api_queries"]
q[1]["query"] = q[0]["query"]
```

I kept the 200 and empty results, serialized UTF-8 `json.dumps(..., indent=2)` plus LF, renewed the receipt sibling length and hash, and rebuilt the sorted manifest. Only the receipt JSON, acquisition provenance and manifest differed.

1. With the supplied R4 digest the CLI returned 2, empty stdout, external pin mismatch. With test digest `c1256a6130c8fa9b9b61923109a044dd00ebd4b13933e64994b366d31739b66b` the unchanged A/E2 outputs failed at the **sealed Gate V0 summary**, rc 2, empty stdout.
2. R 758-789 and V 1180-1208 both reported `zenodo_api_fail[1]`, false receipt validity, false direct-registry zero flag, one incomplete and zero hits.
3. I regenerated all nine products including plots. PID 5916 drained to zero, rc 0, empty stderr. The machine verdict became **B . E1 . [OBJ]**, `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED`, 6/7, only G7 false. The claim and follow-up identify the failed receipt.
4. The regenerated test pin was `ec09a2365993c372ecad3c84220f6d24924103a93920c0f88669dc6a28520bce`. Manifest, hygiene and document policy passed for that downgrade. I called V's two cold builds on it and each reproduced 24/24 with rc 0 and zero stderr, peaks 337.648 and 336.922 MiB. This checks the downgraded bundle through cold comparison. The built-in release-specific counterfactual suite was run on the original-pin copies.

**R3 section 6.3 is closed.** Removing TARGETID coverage no longer preserves candidate success.

### 6.3 Independent mutation matrix

I ran both receipt evaluators on fresh deep copies and compared their full results with recursive type equality. The following **334 paired trials** all blocked clean clearance. There were 245 invalid outcomes and 89 review/hit outcomes, counting each input once. Positive or unvetted evidence can have valid receipt structure with G7 still false. The HTTP/flag matrix in section 6.4 is additional.

| Receipt changes | Trials | Observed safeguard |
|---|---:|---|
| All 18 API slots individually given 503, query deletion, duplicate query or record deletion, plus an appended 503 at each of five APIs and shortened second arXiv query | 78 | Failed. The coordinate query reduced to `all:"081452"` loses its role |
| OpenAlex remove or duplicate each vetted entry, five top ID replacements, five title changes, five duplicate tops, new ID plus TARGETID lens title, zero count and empty vetted list retaining five tops | 39 | Missing, duplicate, inconsistent or unreviewed works no longer clean |
| Six alias forms across five Crossref/OpenAlex title positions, a vetted entry and a SkyDex path | 42 | All flagged, including `J0814+3400`, `9358-57749-0405`, their combined R3 title, long designation, TARGETID and 123.7205 |
| Remove or duplicate each of four VACs, three archives and nine papers | 32 | Incomplete inventory |
| Each VAC URL reused from another catalog, flipped applicability, missing match key, 503 or cone hit | 20 | All four identity/field failures per VAC invalid, all four hits reviewed |
| Archive name swaps, wrong-format fields retaining source and filename, CSV under FITS ID | 7 | All invalid |
| Nine source 503s, both mandatory PDFs with each required field absent, all three absent together, or PDF 503 | 19 | All invalid. Tested `src_is_pdf`, `pdf_status`, `pdf_pages` on both IDs |
| NED lens note, wrong preferred name/type, empty refcode, wrong z or status | 6 | Note causes review, five others fail |
| Substitute each of 20 exact SkyDex URLs, set each to 503, or supply a page token | 60 | 40 invalid and 20 hits |
| Empty path list with zero count but two objects, wrong path/object/blob counts, duplicate path or unparseable path, plus inconsistent Euclid rows | 7 | All invalid |
| CDS label-only zero, contradictory 503 and flags, three individual outage text deletions, status alone, bad or missing endpoint fields, explicit errors and stale outage text | 24 | All invalid |

The SkyDex series includes the exact R3 path `findings/0814/9358-57749-0405.md`. I also tested the short alias and the full plate-MJD-fiber identifier independently. The type G NED record with an explicit positive lens note entered review. R 383-910 and V 805-1327 implement these guards.

### 6.4 Service flag matrix and recovered controls

For each service I crossed three statuses with HTTP 200, 401, 503 and 404 and all four Boolean pairs, 48 tests per service. For successful CDS test states I supplied two endpoint HTTP 200s, null error fields, non-outage text, and appropriate integer counts (0/0 or 1/0). For outage I retained the real prose. For ADS I retained its exact endpoint. These are the only accepted aggregate tuples, in HTTP / refresh / counted-negative order.

| Status | CDS | ADS |
|---|---|---|
| Frozen unavailable label | 503 or 404 / true / false. The original omits optional aggregate fields | 401 / true / false |
| `REACHABLE_ZERO_HITS` | 200 / false / true | 200 / false / true |
| `PRIOR_ART_HIT` | 200 / false / false, one hit | 200 / false / false, one hit |

Both functions reject an ADS hit counted as negative. The regenerated contradiction loses G7. The derived refresh indicator remains true for a hit even with a false input refresh flag, so the derived flag means review remains open. On the recovered zero controls, CDS alone leaves only ADS pending, ADS alone leaves CDS pending and both together remove both requests. All three synthetic controls retained A/E2 and the appropriate follow-up. Neither clearance was transferred to the sealed case.

### 6.5 Blocking false accepts beyond the named cases

**A. The outage branch drops a positive structured hit.** R 928-936 and V 1345-1352 read outage markers and optional aggregate fields. They examine the endpoint hit counts only in the other branch. I retained the actual aggregate outage label and descriptions and added the following fields.

```python
g["simbad_and_vizier_status"].update(
    simbad_http_status=200, simbad_error=None, simbad_hits=1
)
```

A stale aggregate plus a positive endpoint is contradictory or a partial recovery. Either interpretation calls for review. Both evaluators instead returned the **entire baseline summary unchanged**, including zero hits, zero failures, no issues and valid receipts. CDS stays open but the positive result has disappeared. With the successful aggregate zero label and otherwise complete structured fields, the same positive count correctly prevents clearance.

Using the section 6.2 serialization changed just the same three files. The true release pin rejected the copy. With test digest `55c714330180410f94b885c6dd45a02cb541d3bcd79dd97b9cdc008d1771a5fd` I ran a third, separate, fully drained `--all` job. **PID 26628 returned 0, 1560 B stdout, zero stderr, A/E2 and ALL_CHECKS_PASSED.** From 04:10:14.396 to 04:15:54.552 UTC it drained 85 processes to zero in 340.155 s, 30,512 polls, peak 402,944,000 B (384.277 MiB). Both inner 24/24 comparisons passed, peaks 337.562 and 337.434 MiB. T1-T19 and C1-C42 passed. The nine products remained the sealed ones. This is a concrete end-to-end counterexample to the receipt policy under a new digest.

**B. Recovery can still declare a query error to be a negative result.** On the otherwise successful 0/0 CDS fixture, set only `vizier_cds_and_mirrors` to `HTTP 200 VOTable QUERY_STATUS=ERROR, database unavailable`. Both evaluators returned clean CDS, and regenerated A/E2 with `POLICY_OK` requested only ADS. The same evaluators accepted `HTTP 403 Forbidden. Query failed.` in that field. Their negative substring list misses both forms. The [IVOA DALI recommendation, section 4.4.2](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) explicitly distinguishes an error in the VOTable result. A transport success cannot establish a successful query. Omitting either or both explicit error keys also passed because a missing key and an explicit null both yield None via `.get()`.

**C. Weaker residual checks.** Replacing the last non-top OpenAlex work ID with the bare prefix `https://openalex.org/W` passed. A Crossref sample with an empty title passed. Clearing both topic arXiv entries while retaining the count of two passed. The last case concerns completeness of the saved sample. It cannot establish a target hit. A partial-results contract should mark truncation and its review scope. Work-ID syntax, usable titles and returned query status are structured evidence, distinct from custody-only comments.

## 7. R3 sections 7.5 to 7.7 and 9.3 | Type, metadata and document policy

### 7.1 Strict ingestion and summary schema

R 1276-1298 and V 2831-2879 now read all three mandatory JSON inputs. I inserted 12 traps separately in master, Gate V0 and provenance. They covered NaN, both infinities, 1e999, integers beyond both signs of 10^12, duplicate decoded keys, an escaped forbidden dash in a key and the other in a value, a leading zero, a trailing array comma and a malformed object separator. Each strict loader, R's frozen-input routine and V's hygiene stage rejected **36/36**. Both inclusive integer boundaries parsed. Duplicate rejection, finite representation, integer bounds and punctuation restrictions exceed basic JSON syntax.

I also ran actual generators and fresh-pin verifiers on each file with a NaN property. All three generators returned 1 with a NaN diagnostic, all three verifiers returned 2, empty stdout and a strict-JSON diagnostic naming the file. I verified both escaped dashes in both key and value positions by CLI. **The R3 generator omission is closed.** Calling only `validate_verdict_and_metrics_policy` on NaN provenance returned true. V 2041-2048 reads master and Gate V0 there. V's containing hygiene pipeline handles provenance. Use the full preflight when claiming three-file coverage.

The summary and V's declared set agree on exactly 45 keys. I tested the following with fresh objects, explicitly preserving type changes.

| Independent policy probes | Rejected |
|---|---:|
| Delete, mistype and materially falsify each summary member, then add a key | 136/136 |
| Night count, including native Boolean, float, numeric string, NumPy scalars, temporal types and arrays of three ranks, non-finite, oversized and container values | 18/18 |
| Nested Gate V0 count/flag substitutions and 747 status type swaps, plus a non-string key | 46/46 |
| Flip each gate in metrics, verdict or both with corrected totals | 21/21 |
| Verdict deletions and substitutions including publication, claim, grade, benchmark and follow-up | 33/33 |
| Individual target name, short name, identifiers or coordinate changes | 6/6 |
| Serialized rest changes and deletions, raw and displayed DESI centers, displayed eBOSS centers across all eight rows | 40/40 |
| MJD, NIGHT, UTC, duration and EXPID for 14 exposures, five order/group cases and four monthly changes | 79/79 |
| Raw/display SIS checks and literature rows with corresponding rebuilt report | 47/47 |
| Four 747 line records with added flux or each required member removed | 20/20 |
| Changed non-alias count with stale report | 1/1 |
| **Subtotal** | **447/447** |

V 334-346 does enforce recursive exact type equality where invoked. Rounded mirrors have explicit tolerances, often 1e-12. Raw values may have different tolerances. The finite mutation count is evidence for these checks, without universal coverage.

### 7.2 Master data and the Boolean warning defect

**Ordinary changes now fail.** I separately set each of the following master values to 1, refreshed sibling custody and held the original outputs fixed. All **12/12** failed document policy.

- Coadd `rr_z`, `rr_zerr`, `rr_zwarn`, `coadd_fiberstatus`, `rr_deltachi2`.
- eBOSS `z`, `z_err`, `zwarning`.
- FastSpecFit `vdisp_kms`, `vdisp_err_kms`, `logmstar`, `sfr_msun_yr`.

With `rr_zwarn = 1`, test pin `689d184e2dfadfa4ff2bcbd8b5dd7ccfff08db921836a883a937687213b7f7eb`, V rejected the sealed foreground operand **before cold replay**, rc 2 and zero stdout. Independently regenerating it failed G1 as required. The stale rest wavelength 4321 on B [O II] likewise failed at sealed `serialized rest_A mismatch` under `8bef3ca0b7b2f3c03e2aea2cd48baf895aaefab10374e6c9b54e8b2d240967b4`.

**False equals zero on the master side.** Set only `desi_coadd_meta.rr_zwarn` to JSON `false`, renew its sibling and test manifest. Test digest `fdec1ab04a833aa7cfea3afd0bb276504fb8cd79ecfb4eb7279977943631b8a3` covers exactly three changed files including that manifest. The metrics retain integer 0. Both standalone and full hygiene accept. Fresh R returns A/E2. V's two cold builds both return 24/24, rc 0, zero stderr at 336.594 and 337.199 MiB.

R 1569-1571 coerces master fields to int and R 2237-2242 compares them with zero. V 361-362 checks only the first operand's type before `v == exp`. At V 2120-2125 the master supplies the unchecked second operand. `sdss_eboss_meta.zwarning = false` and `coadd_fiberstatus = 0.0` separately passed preflight too. These are decision fields. An integer domain on both sides is necessary before equality or coercion.

**Other scope observations.** MJD and RA given as numeric strings in master passed after conversion. A changed master date_obs on the wrong UTC day passed V preflight, although R 1695-1697 compares the date prefix. A same-date change to 23:59:59 passed regeneration and policy. V derives the calendar date from MJD and checks strict MJD ordering, ordered membership, durations and the actual 6/8 monthly split. It does not establish sub-day agreement with date_obs. Top-level identity checks passed their negative tests, but changing only the coadd's targetid or target_ra left the preflight successful. The redundant FastSpecFit dn4000 field likewise accepted 30 in master or 35 in metrics. The operative break is measured directly. I do not attribute a change in G1 to this latter descriptive mirror.

### 7.3 Derived quantities, benchmark binding and fiber keys

- V 2161-2185 verifies all eight serialized rest wavelengths and the proposed observed centers. The four reference values are 3728.48, 4862.683, 4960.295 and 5008.24 Angstrom. A negative eBOSS B error was also rejected by CLI at the sealed stage.
- Changing `n_valid_shifts_excl_cross_plane_alias` from 200 to 1 with the old report fails at line 63. Both text builders emit 1 with the new metrics and the regenerated document passes. V 2458-2460 checks bounds and the report checks the mirror. I independently got 200 from the actual shift grid. The shift-count mirror fix passes.
- V 2539-2561 rejects each of four benchmarks with a changed name, reference, lens z, any of three source z fields, plane count, raw ratio or displayed ratio. I rebuilt the document for each. The R3 synthetic E4 reference failed at sealed preflight with pin `d65407d38d72a38e3f5a57656a770dec92a91fe64a1a4e2882023b4795245913`. Replacing both verdicts' follow-up with `Confirmed E4 lens` failed there too under `ab22daf5bc21239b75f8ba98129fb4cb85f5f8246169d5d3ad149d0649659807`.
- The literature join leaves the derived `delta_z_s12` unchecked. Setting the second entry to 99 passed. The calculation of raw target efficiencies and radii agrees with the independent SIS quadrature. Yet changing displayed `eff_B` to -2 or serialized Omega_m to 5 passed. More visibly, setting `delta_theta_E_legacy_px = 88` and rebuilding the report yielded `POLICY_OK` for 88.00 pixels alongside 0.0435 arcsec. The fixed 0.262 arcsec/pixel scale already determines this number (R 2197, V 2531-2537 and 1957).
- V 2472-2483 requires exactly `flux_raw`, `err_raw`, `snr_raw` and `snr` inside the four expected 747 rows. Adding the R3 `flux = 100` to A 5007 failed by CLI before cold replay. The outer `fiber_747_sky_lines` mapping accepts an extra `B_Hbeta: {}`. The exact-key check stops at the four named rows.

### 7.4 Restricted report, rendered cells and a surviving E4 input

I removed the CSV, then restored it and changed all 13 header cells and 104 data cells individually, including the empty ones. V rejected the missing file and 117/117 edits. My 94 direct report changes all failed. I inserted 40 constructions before each of sections 3 and 4, including incomplete HTML, comments, CDATA, processing instructions, hidden elements, backtick and tilde fences, nested lists, `1) ~~~`, `- > ~~~`, control, bidi and separator characters. I also deleted each section separately, changed each table, removed final LF and appended a false E4 claim.

I independently rendered the complete file with Python-Markdown 3.10 tables and parsed it with html5lib 1.1. All **213 visible cells** were equal in order to the source cells. Including headers, the dimensions were 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2. I found no hidden ancestors or fenced code containers. Optional cmarkgfm was absent. V 1572-1604 ran the installed renderer.

**Blocking structured input.** V 2485-2495 omits the types of `a5007_dof` and `b5007_dof`. Both R 2633 and V 1870 interpolate these fields directly into Markdown. With the master, receipts, CSV and both verdicts untouched, I changed only this metric and regenerated the canonical report using R's builder.

```python
rival = metrics["rival_identification_8995A"]
rival["b5007_dof"] = (
    "57\u0060\n\n## 8. J0814+3400 is a confirmed E4 lens\n\n\u006057"
)
report = R.build_report_markdown(metrics, verdict)
```

Here `\u0060` is one backtick. The inserted statement is deliberately false. Python-Markdown rendered it as a literal **new H2 heading** inside the document. All five tables survived. V returned `POLICY_OK` and `HYGIENE_PASS` with the original A/E2, E1 lens verdict. The modified files were metrics, REPORT and the manifest. V rejected the true R4 pin against this copy. Under the copy's digest `f348fe7025712f1539315415c7791a7399d029f3fe2fe44c2d127a83c18ec126` the first failure was **cold-1 post-replay 24-file byte mismatch** on REPORT and metrics, rc 2, zero stdout.

Even a numeric string for the degrees of freedom passed. Boolean false for the A degrees of freedom and a negative B chi-squared also passed with their canonical reports. These fields are displayed scientific quantities, outside the intended exception for auxiliary notes. Canonical regeneration from unchecked values does not independently establish a seven-section grammar.

## 8. Conditions for reconsideration

1. **Make service states mutually consistent.** Keep the frozen outage as an explicit legacy case. If any structured endpoint fields exist, reconcile them even during an aggregate outage. An observed hit must reach review. Missing, mixed or contradictory evidence must block a clean G7. Require explicit query-success state, error presence and consistent counts per recovered endpoint. Preserve authentic outages without counting them as negatives. Test partial recovery and a VOTable error at HTTP 200.
2. **Derive scientific prose from the actual fits.** Carry tested wavelengths and widths through the rival window, claim, aperture comparison and follow-up. Condition statements about masks and influential samples on actual support. Bind the adjacent diagnostics and distinguish exclusion from positive evidence from an active veto. Require truth-preserving precision at a boundary. Check the 2500 and 3100 runs sentence by sentence, including the A/E2 branch.
3. **Validate structured data before conversion and interpolation.** Check both sides of integer comparisons and reject numeric strings at input. Require positive integral degrees of freedom consistent with fit support, finite nonnegative chi-squared, expected heading structure, exact 747 keys and derived pixel, efficiency and benchmark mirrors. Enforce or clearly delimit redundant master fields and URL identity. Preserve the existing strict CSV, clock, 45-key, pin and cold checks.
4. **Preserve all four releases.** Issue any repair in a new revision with an independently supplied digest. Include the mixed CDS, error-response, Boolean-master and visible-heading tests alongside the repaired R3 suite. Repeat two drained jobs, direct byte comparisons, rollback and visual verification. I request no change to the four sealed figures for the tested R3 visual issues.

For scientific promotion obtain resolved spectra at the sealed wavelengths 6596-6601, 6694-6699, 8606, 8734, 8779, 8863, 8909 and 8988-8997 Angstrom. Check spatial and velocity coherence of the companions, resolve the blue wing and model seeing, pointing, sky and flux through both apertures. High-resolution space or adaptive-optics imaging, PSF and lens-light subtraction, matched multiple images and reconstruction against an unlensed projection are needed for a lens claim. Refresh CDS and authenticated ADS before a priority claim.

**Final assessment.** The sealed spectra merit follow-up at A . E2 . [OBJ]. The package meets the requested replay and memory limits. The lost positive receipt, false recovery, master type confusion and accepted false scientific prose are independently sufficient reasons to withhold P2. I performed the experiments in `D:/tmp_astra_j0814_r4/`, removed the scratch tree and left the four original bundles untouched. No publication or push was performed.

VERDICT: ASTRA_NEEDS_FIX
