A · E2 · [OBJ]

# ASTRA_R1 independent referee audit of J0814+3400

**Revision 1 | Schema 1.0 | 2026-12-28 UTC | Offline review**

**Object** WISEA J081452.91+340029.1, DESI DR1 iron SV1 dark TARGETID `39632960101548185`, SDSS DR17 eBOSS `9358-57749-0405`. The tested directory is `bundle_p2_j0814_triple_z/`. Source line numbers below refer to that sealed revision. I use `R` for `reproduce_all.py` and `V` for `verify_offline.py`.

## Decision and limits of the claim

**Return Revision 1 for correction. Retain the object for follow-up.** The spectra support `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. The custody and resource tests passed. I reproduced both principal lines and the quoted weaknesses of the secondary lines. I also reproduced a failure of the novelty check with a positive catalog match in a test copy, false passes of the standalone policy, and errors in the UTC and image coordinates. Those are release defects even though every built-in test passes.

**Falsifiable claim for this grade.** At the frozen position and wavelengths, a galaxy near z = 0.649 has two superposed emission patterns consistent with z = 0.769777 and 0.796082. The peaks near 8863.47 and 8995.21 Angstrom recur in all five DESI observing groups, exceed their local controls, and survive each omitted night. eBOSS supports the latter wavelength. Spectra resolving the spatial origin and line ratios could reject either identification, particularly if 8995 is part of a different doublet or the weaker B transitions fail to follow it.

I applied `DISCOVERY_CLASSIFICATION_SCALE.md` v1.0, sections 1 and 2. A quantified individual configuration that changes the case for targeted spectroscopy merits A, comparable in scope to the scale's individual unusual-object studies. The result belongs to one cataloged object and a proposed association, hence [OBJ]. The repeat data, comparable fixed-window controls, rival fits, reproducible products and adversarial checks support E2 for this **conditional candidate**. No frequency, discovery priority, exceptional census rank, or external validation follows. An independent implementation within this audit is still internal evidence. The stronger proposition that both identifications are unique remains open.

**Lensing stays E1. Confirmed lensed source planes = 0. `benchmark_beaten = null`.** An unlensed projection is sufficient. There is no resolved image pair, arc correspondence, source reconstruction or measured magnification in this package. The DSPL impact anchors do not apply. Both copies of `VERDICT.json` say `published_or_pushed = false`. I made no publication or external submission.

| Question | R1 finding |
|---|---|
| Original bytes, strict JSON, file hygiene | Pass under the literal UTF-8 test below |
| Two sequential complete Win32 audits and fresh products | Pass with the specified pin and memory limit |
| Fixed-hypothesis spectral measurements, controls and SIS arithmetic | Reproduced, with limitations on identity and inference |
| Built-in G1 through G7 | All seven evaluate true on these inputs. The predicates are weaker than the verbal conclusions. |
| Gate V0 | No target match recorded in the bounded scans. Priority and space coverage remain open. |
| Preflight and counterfactual behavior | Material false accepts and stale claims. Correct before certification. |
| Figures and tables | Usable for diagnosis. Correct masking, geometry, date labels and clipping. |

## 1. Chain of custody and execution

I read the README, scientific report, Gate V0 report, red-team audit, verdict, generator and verifier. I independently checked the original tree before executing any package code. All package runs, writable clones, temporary caches, captures and artificial changes were confined to `D:/tmp_astra_j0814_r1/`. The source bundle was read only. This is a frozen-record audit. The receipts delimit upstream information, with no live queries or assumed new archive results.

The out-of-band digest and the computed SHA-256 of `SHA256SUMS.txt` were identical.

```text
987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7
```

* I reconstructed the sorted, two-space, LF-terminated manifest from the actual byte streams. All 23 payload entries matched, with no unlisted files. Including the manifest there are 24 regular files totaling **8,255,546 B = 7.873102 MiB**, below even 40,000,000 B. The only directories below the root are `data`, `figures` and `outputs`. No cache directories or reparse points were present. The working snapshot matched the original byte for byte at intake and on final recheck.
* All 14 text files decode as UTF-8. Literal U+2013 and U+2014 counts are both zero. The distinct test of **decoded JSON string values** finds one of each in escaped titles at `data/gate_v0_live_receipts.json` lines 237 and 455. Those are ASCII escape sequences in the files. Preserve that distinction when stating the hygiene result.
* Six JSON files passed an independent duplicate-key hook at every nesting level, rejection of nonstandard constants and a finite-number check including exponent conversion. Both verdict files are byte-identical. The two Python sources contain no direct network or Astropy imports and no warning-filter calls of the prohibited kinds. Static import inspection and poisoned proxies do not constitute a network sandbox.
* I matched the 39 unique acquisition receipt names and well-formed hashes, including one r1 and one z1 filename and night path for each of the 14 exposure IDs. Original FITS payloads, the upstream extraction and the discovery search are outside this seal. I cannot authenticate those 39 original streams or reconstruct the survey selection function from their hashes.

### Outer Win32 jobs

Windows 10.0.19045 x64, CPython 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8 and Python-Markdown 3.10. The optional `cmarkgfm` was absent. The two runs had separate full input copies, empty temporary and Matplotlib directories, file-backed stdout and stderr, and local discard proxies. `OPENBLAS_NUM_THREADS=1`, OMP and MKL also 1. I removed inherited `PYTHONIOENCODING` and `PYTHONUTF8` for the outer launches. V:1186-1199 itself sets UTF-8 for its internal children. I did not edit it.

```text
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7
```

I used an independent Win32 harness. Each fresh job was assigned at process creation via `PROC_THREAD_ATTRIBUTE_JOB_LIST` in `STARTUPINFOEXW` with `CREATE_SUSPENDED | CREATE_NO_WINDOW | EXTENDED_STARTUPINFO_PRESENT`. I verified job membership before resuming the primary thread. I polled basic job accounting at approximately 10 ms and enumerated the job PIDs. **Each job contained 54 python.exe processes and one conhost.exe** over its lifetime, with at most three active simultaneously. I waited for `ActiveProcesses == 0`, checked root exit and rechecked zero active before querying the extended limit information. The limit applies to `PeakJobMemoryUsed` for the whole job, including the console host.

| Outer run | UTC start | Root PID | Seconds | Polls | Total / active at drain | rc | stdout / stderr B | Peak B | Peak MiB |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 00:02:04.527 | 16360 | 92.990 | 8556 | 55 / 0 | 0 | 981 / 0 | 378757120 | 361.211 |
| 2 | 00:03:37.534 | 9052 | 96.407 | 8870 | 55 / 0 | 0 | 980 / 0 | 378417152 | 360.887 |

The larger peak is 40,673,280 B below **419,430,400 B = 400.0 MiB**. Run 2 began after run 1 drained. Both emitted `ALL_OFFLINE_CHECKS_PASSED`. Their inner cold jobs reported 327.547 and 327.641 MiB, then 327.566 and 327.332 MiB. All four reported rc 0, 0 B stderr and 9/9 identical products. I used the outer measurements for the decision.

Each outer invocation passed **T1 through T10** (null coadd, single-night spike, SDSS removal, sky injection, rollback, recovery, partial marker, lens ceiling, strict fields, Markdown) and **C1 through C24** (CLI, custody, hygiene, JSON, AST, verdict, gate, physics and Markdown cases). All 24 expected failures per run returned 2 with empty stdout and the required failure marker. The helper at V:1481-1493 tests failure status and marker, without proving the precise rejection stage.

### Direct comparison of freshly generated bytes

I independently deleted the nine generated files from each of two additional scratch copies, ran `python -B -W error::RuntimeWarning reproduce_all.py` sequentially in fresh jobs and retained the products for direct binary comparison. Peaks were 352894976 and 352452608 B, each with a Python process and console host, rc 0, 0 B stderr, active 0. **Sealed == Cold 1 == Cold 2 for 9/9** by direct byte equality. These additional builds remove reliance on the verifier's own digest comparisons.

| Product | Bytes | SHA-256 prefix common to all three |
|---|---:|---|
| `REPORT.md` | 9196 | `2d48b87db16af816` |
| `VERDICT.json` | 2242 | `96e21681c5baaea9` |
| `outputs/VERDICT.json` | 2242 | `96e21681c5baaea9` |
| `outputs/line_measurements.csv` | 697 | `d3f1b1c6889b653f` |
| `outputs/verified_metrics.json` | 48647 | `0e3034e1b6e45fc0` |
| `figures/fig1_desi_sdss_triple_z_overview.png` | 724633 | `81dfb751c8a66084` |
| `figures/fig2_five_night_persistence_and_splits.png` | 435628 | `6a6ec9d71f61e3ee` |
| `figures/fig3_forensic_controls_and_empirical_snr.png` | 441698 | `f7835345e304afd7` |
| `figures/fig4_imaging_lensing_geometry_and_benchmarks.png` | 493587 | `ce416b32db20efac` |

## 2. Spectroscopy independent of the generator

The numerical analysis read all six NPZ files with pickling disabled, and the frozen master metadata. It imported neither bundle module. The input files were `desi_target_coadd.npz`, `desi_14exp_cframes.npz`, `desi_sky_fiber_controls.npz`, `desi_local_galaxy_controls.npz`, `sdss_target_and_controls.npz` and `imaging_cutouts.npz`. I used the output JSON and CSV for comparison after computing the estimates. Independent checks of 381 raw quantities across the line fits, stacks, exposures, splits, control statistics and MAD estimates gave a largest absolute difference of 1.66e-12 or less. All eight CSV rows agreed at their published precision. I reconstructed the 40 summary items including the stated policy grades, with exact key and type agreement and maximum raw summary difference 1.10e-11 or less. A correct mirror of an input is still conditional on that input.

### Foreground and redshift provenance

`data/j0814_master_meta.json` supplies the Redrock, eBOSS and FastSpecFit catalog fits. The coadd position is (123.7204967303, +34.0080351260) deg. The SDSS plug position differs by about 0.0505 arcsec on the tangent plane. The target identifiers, plate, MJD, fiber 405 and `v5_13_2` agree across the relevant records. The two warning flags and DESI coadd fiber status are zero, with Redrock delta chi-square 1607.05. The foreground redshifts round to 0.648720 and 0.649030.

| Quantity | DESI | SDSS eBOSS |
|---|---:|---:|
| Frozen pipeline z | 0.6487198702 | 0.6490297318 |
| Pipeline uncertainty | 0.00006695 | 0.00027085 |
| Weighted Dn4000 from pixels | 1.749648 +/- 0.041208 | 1.94309 +/- 0.14470 |
| Ca II K, Ca II H, G-band signed S/N | -4.787, -8.236, -5.645 | -3.075, -1.777, -2.455 |
| Local joint absorption best z | 0.64902 | 0.64910 |

The catalog difference is 0.000188 in absolute dz/(1+z_DESI), or 56.34 km/s on a log wavelength scale, 1.11 combined formal errors. For the break I converted flux density with a factor proportional to wavelength squared and inverse variance with wavelength to the power -4. I used red 4000 to 4100 over blue 3850 to 3950 rest Angstrom. DESI has 206 pixels in each band. I propagated the weighted mean errors independently. Ordinary unweighted band means give 1.73410. FastSpecFit gives 1.75942. The high break, absorption, log stellar mass 10.699 and SFR 0.491 solar masses per year support a relatively passive foreground. They cannot exclude all star formation.

I fitted rest 3934.78, 3969.59 and 4305.61 Angstrom with a 260 km/s absorption width in quadrature with 1 Angstrom, local linear backgrounds and 60 Angstrom half-windows. A joint scan with fixed windows around z = 0.649 and three independent nonpositive amplitudes gave the last row. As a different check I shifted the DESI foreground model against the SDSS pixels from 5400 to 9300 Angstrom, omitting 22 Angstrom around each proposed emission line and projecting out a slope and constant per 300 Angstrom. The maximum over z = 0.625 to 0.675 occurred at 0.64878. It supports the association. The exact catalog digits and errors cannot be rederived by rerunning Redrock or the SDSS pipeline from these reduced arrays.

### How I measured the emission lines

R:339-347 reads the two discovery redshifts and widths from the metadata, lines 284-289. They are **test coordinates**. I used z_A = 0.7697766241386749, z_B = 0.7960820680324338, intrinsic widths 20 and 49 km/s, vacuum anchors 3728.48, 4862.683, 4960.295, 5008.24 Angstrom and c = 299792.458 km/s. The separation c ln[(1+z_B)/(1+z_A)] is **4423.235706 km/s**. This measures a redshift interval. It does not establish a bound system or a peculiar velocity.

I kept finite, positive-weight, unmasked samples within 24 Angstrom of each center, requiring at least nine. I combined the intrinsic and instrumental Gaussian sigmas in quadrature. I used the package's 1 Angstrom DESI approximation and the local median of SDSS `wdisp` times the wavelength increment. The [O II] template is the average of unit-area Gaussians at redshifted 3727.092 and 3729.875 Angstrom. All three continuum choices retain an independent constant and slope.

For a separate estimator, I removed the inverse-variance weighted mean and linear trend from the unit-area profile g to obtain t. With W the diagonal weights, I used `P = t'Wt`, `F = t'Wy/P` and `error = 1/sqrt(P)`. This avoids the generator's three-column normal-matrix pseudoinverse. Residual y uses the Redrock model (RR), the FastSpecFit continuum (FS), or the original flux (local). Formal errors condition on the adopted wavelength, width, template and diagonal weights. No full pixel covariance or DESI resolution matrix is supplied.

Fluxes below are in 10^-17 erg s^-1 cm^-2. S/N values are signed. The MAD column is the package's RR statistic divided by the floored FS-control scale. A blank empirical test is denoted by `n/a`.

| Plane and line | Observed Angstrom | RR flux +/- error | RR S/N | FS | Local | MAD | SDSS | RR free offset in Angstrom |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A [O II] | 6598.58 | 2.3872 +/- 0.2679 | 8.91 | 8.85 | 9.15 | 8.91 | 1.20 | +0.05 |
| A Hbeta | 8605.86 | 0.5269 +/- 0.1265 | 4.17 | 4.28 | 5.04 | 2.84 | 0.79 | +0.55 |
| A [O III] 4959 | 8778.61 | 1.2130 +/- 0.4366 | 2.78 | 2.95 | 2.60 | n/a | 7 pixels, unusable | -1.00 |
| A [O III] 5007 | 8863.47 | 1.2007 +/- 0.1477 | 8.13 | 8.18 | 8.08 | 8.13 | 1.27 | -0.10 |
| B [O II] | 6696.66 | 1.0835 +/- 0.2947 | 3.68 | 4.16 | 4.01 | 3.36 | 2.12 | -0.15 |
| B Hbeta | 8733.78 | 0.5277 +/- 0.1595 | 3.31 | 2.85 | 2.28 | 2.75 | 0.69 | +0.65 |
| B [O III] 4959 | 8909.10 | 0.2634 +/- 0.1792 | 1.47 | 1.72 | 0.89 | n/a | 1.64 | +1.30 |
| B [O III] 5007 | 8995.21 | 1.3324 +/- 0.1905 | 6.99 | 6.94 | 6.63 | 6.75 | 3.95 | 0.00 |

The offsets maximize RR S/N over +/-4 Angstrom in steps of 0.05 with recentered windows. I separately fixed each window at its proposed center, allowing only the template to move. I maximized the sum of squared positive S/N for [O II], Hbeta and 5007 over +/-0.001 in z at spacing 0.000005. The RR peaks are **0.769787 and 0.796037**. The local ranges within one unit of the maximum score are 0.769762 to 0.769812 and 0.795982 to 0.796092. Both frozen proposals are compatible. FS gives 0.769792 and 0.796022, local gives 0.769797 and 0.796007. This is a local consistency test with a selected model. Six displayed decimals cannot be read as six-decimal accuracy or as a blind discovery.

### What the weaker lines establish

* **A** is the more convincing multi-line identification. Releasing the equal-flux constraint on [O II] yields RR component S/N 5.93 and 7.17. **B** gives 1.73 and 3.62. Its integrated template fit is stronger than the evidence for two individually resolved components.
* **B Hbeta fails the conservative cut.** RR 3.309 becomes FS 2.850, local 2.276 and RR/MAD 2.748. A Hbeta also falls to 2.840 under the prescribed MAD scale. Both empirical 3/3/5 flags are false. Dropping the most influential core sample in turn can lower RR Hbeta to 2.24 for A and 2.48 for B. These are sensitivity tests, with no case for deleting those pixels in the nominal analysis.
* For `F5007 - 2.98 F4959`, propagating independent errors gives signed deviations -1.844 and +0.965 sigma. These noisy constraints permit the ratio. Neither independently measures it precisely. A 4959 has median core/ring inverse variances 20.77 / 169.55 = 0.12248 using |offset| < 3 and 6 to 24 Angstrom. It should carry no decisive weight. Section 7 documents a remaining veto through this line.
* The principal DESI features survive RR half-windows 16, 20, 24, 30 and 36 Angstrom, spanning 7.64 to 8.13 for A and 5.99 to 6.99 for B. Varying instrumental sigma over 0.8, 1.0, 1.2 and 1.4 Angstrom keeps both above 6.96. Removing any one sample within 5 Angstrom leaves minima 6.50 and 5.88. These tests are perturbations of the same spectra.

## 3. Persistence, sky and independent eBOSS support

I reconstructed each r and z stack from `desi_14exp_cframes.npz`. I set masked weights to zero, accumulated weighted residuals after interpolating the fixed coadd RR template to each camera, and refitted the stack. Camera-only direct fits also agree with the direct coadd values. The cframe sum and the DESI coadd share photons. The nights use disjoint exposures but share the fitted template, hardware and selection. I repeated the night test without the template.

### Clock and group membership

**Correction required in REPORT.md:42-48.** R:521-533 converts the DESI `NIGHT` integer to ISO text. R:1255 and V:920 call that value UTC. Using MJD zero at 1858-11-17 00:00 and the stored fractional days, I recover all 14 `date_obs` timestamps to within 0.0004 s. Every UTC start is on the **following** calendar date. In particular EXPID 75102 has MJD 59254.20777393 and starts 2021-02-09 04:59:11.667 UTC. The five partitions, month assignments and persistence results are unchanged. Relabel as DESI NIGHT or use the UTC dates below.

| DESI NIGHT | UTC date | N | Seconds | A [O II] | A 5007 | B [O II] | B 5007 | Direct 5007 A / B | Omit night 5007 A / B |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 20210208 | 2021-02-09 | 1 | 1178.5 | 4.00 | 3.19 | 1.19 | 2.83 | 3.16 / 2.66 | 7.53 / 6.43 |
| 20210212 | 2021-02-13 | 5 | 5047.9 | 4.87 | 4.64 | 3.45 | 3.99 | 4.61 / 3.80 | 6.73 / 5.82 |
| 20210305 | 2021-03-06 | 2 | 2215.3 | 2.38 | 3.45 | 0.64 | 2.61 | 3.44 / 2.52 | 7.52 / 6.55 |
| 20210306 | 2021-03-07 | 2 | 1791.5 | 4.62 | 3.11 | 1.32 | 3.42 | 3.09 / 3.24 | 7.61 / 6.11 |
| 20210309 | 2021-03-10 | 4 | 3993.7 | 3.56 | 4.27 | 1.06 | 2.90 | 4.25 / 2.74 | 6.99 / 6.38 |
| All | Five groups | 14 | 14226.9 | 8.91 | 8.13 | 3.68 | 6.99 | 8.08 / 6.63 | n/a |

The cframe times sum to 14226.9450 s. The coadd metadata report 14226.9053 s. The 0.0397 s difference is immaterial at the displayed precision. Both 5007 features exceed 2.0 on **5/5** groups in both fits.

### Exposure-level replication

The first pair are RR S/N on each exposure. The second pair use the other 13 exposures. Ordering matches Figure 2B.

| EXPID | NIGHT | A 5007 | B 5007 | Without this exposure A | Without this exposure B |
|---:|---:|---:|---:|---:|---:|
| 75102 | 20210208 | 3.1865 | 2.8345 | 7.5324 | 6.4255 |
| 75615 | 20210212 | 0.3621 | 0.6424 | 8.2284 | 7.0045 |
| 75616 | 20210212 | 2.5199 | 1.3762 | 7.7294 | 6.8747 |
| 75617 | 20210212 | 3.2573 | 1.4943 | 7.5582 | 6.8411 |
| 75618 | 20210212 | 1.5020 | 2.6635 | 8.0076 | 6.5440 |
| 75619 | 20210212 | 2.3840 | 2.4631 | 7.8046 | 6.6006 |
| 79430 | 20210305 | 3.5260 | 0.8640 | 7.5987 | 6.9559 |
| 79431 | 20210305 | 1.0653 | 3.1247 | 8.0595 | 6.5994 |
| 79545 | 20210306 | 2.6764 | 1.8598 | 7.6817 | 6.7792 |
| 79546 | 20210306 | 1.7326 | 2.9815 | 8.0566 | 6.3561 |
| 79859 | 20210309 | 2.1051 | 1.7776 | 7.8871 | 6.7875 |
| 79860 | 20210309 | 2.1092 | 1.8378 | 7.8737 | 6.7639 |
| 79861 | 20210309 | 1.0197 | 1.8357 | 8.1014 | 6.7542 |
| 79862 | 20210309 | 3.2388 | 0.5930 | 7.5694 | 7.0789 |

* Both signs are positive in **14/14** RR and direct fits. The RR minima after omission are **7.532369** without 75102 and **6.356126** without 79546. The published 6.36 is rounded, so a literal lower bound of 6.36 overstates the minimum slightly. For constant flux the individual fits give chi-square 12.23 and 9.78 on 13 degrees of freedom. No one exposure drives the result.
* February (6, 6226.4 s) gives A/B 5007 S/N 5.546 / 4.813. March (8, 8000.5 s) gives 5.974595 / 5.10941. Thus the package's two-place values are 5.55 / 4.81 and 5.97 / 5.11. B [O II] and Hbeta are 3.319 / 3.681 in February and only 1.849 / 0.833 in March. **The persistence claim belongs to the principal features.** Positive signs after selecting on the coadd do not supply a separate binomial discovery probability.

### Adjacent fibers

In both cameras all 14 flags for 747 are zero. My fits to its masked stacks give +0.656 and +0.368 at A/B 5007. Fiber 747 is also in the 62 sky controls. Fiber 745 has status 512 on all 14 exposures in both cameras and zero positive-weight pixels. For its unweighted mean spectrum I took the maximum within 2 Angstrom above the median at 8 to 24 Angstrom and divided by 1.4826 times the sideband MAD. This gives 4.39 at A 4959, 1.62 at A 5007 and 0.92 at B 5007. These are descriptive ratios on a rejected fiber. The evidence disfavors obvious bright spillover at 5007. The words “no crosstalk” are too categorical given the unusable side.

### SDSS DR17 eBOSS 9358-57749-0405

From `sdss_target_and_controls.npz` I applied the target AND mask and positive inverse variance, subtracted the eBOSS model and refitted a local line plus slope and intercept. At B 5007 the instrumental sigma is 1.47028 Angstrom and 17 pixels survive. I obtain **4.750975 +/- 1.203711, S/N 3.94694**. The DESI RR result is **1.332444 +/- 0.190486, S/N 6.99496**. The ratio is **3.56561**, with a signed difference of **+2.80509 sigma** using errors in quadrature. This agrees with the disclosed **3.57x and 2.81 sigma**. Different apertures (2.0 vs 1.5 arcsec diameter), spatial offsets, sky subtraction and noise are open explanations. There is no measured aperture correction here.

The SDSS alternative local continuum gives 3.854. Integrating a Gaussian over approximate pixel boundaries gives 3.958. Half-windows 16 to 36 Angstrom give 3.66 to 4.21. But the blue samples at 8988.766, 8990.834 and 8992.907 Angstrom have zero weight and mask 8388608. Omitting the valid 8994.976 pixel alone gives 4.953 +/- 1.846 or **2.683 sigma**. The flux stays similar while precision deteriorates. Omitting 8997.045 instead gives 3.168. SDSS provides useful independent support at a specified wavelength, with limited independent leverage on the line shape or its identity. It does not confirm the entire system or even detect A 5007 significantly.

## 4. Controls, selection and a competing identification

### What the controls test

The DESI sky IDs are unique, 503 to 995 on the target petal, excluding 746. There are 100 distinct local galaxy TARGETIDs excluding the target. Their redshifts range from 0.50991 to 0.79391 and times from 6300.35 to 20527.25 s. I used the supplied sky windows and positive weights, and masked FS residuals for galaxies. The eBOSS input holds 92 sky and 158 galaxy IDs, distinct and disjoint, excluding 405. Sky 131 and galaxies 141 and 527 have zero usable pixels in both 5007 windows. I used each row's own mask, dispersion and wavelength increment, subtracting its galaxy model where applicable.

| Instrument and control | Usable A / B | Maximum A 5007 | Maximum B 5007 | Target A / B compared in that instrument |
|---|---:|---:|---:|---:|
| DESI sky | 62 / 62 | 2.321 | 2.809 | 8.129 / 6.995 |
| DESI FS galaxies | 100 / 100 | 2.277 | 3.870 | 8.181 / 6.939 using FS |
| eBOSS plate sky | 91 / 91 | 1.597 | 1.656 | 1.268 / 3.947 |
| eBOSS plate galaxies | 156 / 156 | 3.328 | 2.837 | 1.268 / 3.947 |

The appropriate local claims are about A and B in DESI and **B only** in SDSS. The SDSS A score falls below both maxima. The B maxima in SDSS occur at fibers 744 and 79. I found no direct contamination of the comparison sets by the target. The supplied IDs and windows support fixed-location checks. The seal contains no program reconstructing the selection of these particular controls from the parent catalogs.

R:712-759 uses `max(1, 1.4826 median(abs(S/N - median(S/N))))` from FS galaxy residuals to scale the target RR statistic. This transfers a scatter estimate between methods and does not subtract the control median. I also fit target and controls with the same continuum method. All columns below retain the floor of one in the denominator.

| Line | FS control MAD scale before floor | RR / FS scale | FS / FS scale | Local / local scale |
|---|---:|---:|---:|---:|
| A [O II] | 0.916 | 8.91 | 8.85 | 6.39 |
| A Hbeta | 1.467 | 2.84 | 2.92 | 3.51 |
| A 5007 | 0.969 | 8.13 | 8.18 | 8.08 |
| B [O II] | 1.093 | 3.36 | 3.80 | **2.85** |
| B Hbeta | 1.204 | 2.75 | 2.37 | **1.67** |
| B 5007 | 1.036 | 6.75 | 6.70 | **5.32** |

The key result survives the matched alternatives. B 5007 still clears five, while even B [O II] can fall below three. An FS comparison galaxy reaches 5.36 at B Hbeta. A MAD scale controls typical scatter and cannot establish extreme Gaussian tail probabilities.

### Shift grid

I translated both redshifts by k/1000 for integer |k| = 5 through 110. Both signs yield **212 valid shifts**, despite the nearby comment at R:800 saying 211. At each shift I refitted all six RR templates, requiring [O II], Hbeta and 5007 S/N at least 3, 3 and 5, respectively. A passes zero times. B passes once at -0.026, landing on A. The pair passes **0/212**. The highest minimum of the two principal scores is 2.89016, also at -0.026. Removing shifts within 0.003 of a cross-plane coincidence leaves 200, no individual or joint hits and a maximum minimum of 2.42177.

The grid preserves the separation and fixes widths after discovery. It samples overlapping windows on the same target. Even the formal joint test demands more B lines than G2. It therefore supplies neither a survey-wide false-alarm rate nor an end-to-end calibration of promotion. A claim about rarity needs the parent cuts, trial ranges, width and continuum searches, choice of candidate, and the same promotion rule applied to simulated or held-out nulls. The available data support the narrower fixed-position test.

### A rival the original red team should add

**The 8995 window alone does not uniquely identify [O III] 5007.** Its nominal RR single-line residual chi-square is 87.27 for 57 degrees of freedom, compared with 59.05/57 at A. Even inflating the B formal error by the square root of the reduced chi-square gives 5.65, but excess structure deserves investigation.

I explored an [O II] doublet interpretation in the same fixed +/-24 Angstrom B window. I scanned the midpoint +/-4 Angstrom by 0.1, velocity sigma 0 to 160 km/s by 10, and red/blue ratios 0.5, 1 and 1.5, with the same local continuum and 1 Angstrom instrumental term. The best grid doublet has midpoint 8991.510 Angstrom, z = 1.411575, sigma 60 km/s and ratio 1.5. Its components fall at 8988.163 and 8994.874. Its fixed-template residual sum of weighted squares is 73.95 versus 81.68 for the best freely scanned single Gaussian and 87.27 for the frozen line. The doublet and width searches used the observed data. These are exploratory local scores without a trials correction or model odds.

At those doublet coordinates and width, fitting amplitudes separately gives 3.45 and 7.46 sigma. The blue component has only 0.95 in February versus 4.02 in March. Its five nightly scores are 0.19, 1.20, 3.06, 1.67 and 2.90. A local FS galaxy reaches 3.85 there and the eBOSS blue side is masked. The rival also leaves the evidence at 6696.66 and 8733.78 to explain. Interpreting 8995 as Hbeta at z = 0.84985 instead predicts [O II] and 5007 at 6897.11 and 9264.47 with RR scores -2.40 and +1.61. Thus the original multi-line explanation remains viable, with a specific unresolved ambiguity. Spatially resolved red spectroscopy covering the blue wing and the companion wavelengths can distinguish these cases.

## 5. Imaging and physical lens test

I used 64-node Gauss-Legendre quadrature for the radial comoving distance `chi(z) = (c/H0) integral[0,z] du / sqrt(0.3(1+u)^3 + 0.7)` in a flat model with H0 = 70 km/s/Mpc. Distances for foreground, A and B are 2354.4440, 2704.2186 and 2776.9365 Mpc. For one SIS I computed `f_s = 1 - chi_l/chi_s` and `theta_E = 4 pi (sigma_v/c)^2 f_s` radians using FastSpecFit 257.328735 km/s.

| Quantity | Independent value |
|---|---:|
| Efficiency A / B | 0.12934406 / 0.15214337 |
| Radius A / B | 0.2470112 / 0.2905516 arcsec |
| Difference B minus A | 0.04354035 arcsec = 0.16618 Legacy pixel |
| Package beta = f_B / f_A | 1.17626875 |
| Reciprocal convention | 0.85014585 |

The common dispersion uncertainty of 20.33357 km/s gives first-order errors of 0.03904, 0.04592 and 0.00688 arcsec on A, B and their difference, respectively. They are strongly correlated. Using the noisier SDSS stellar dispersion 189.255 +/- 46.746 km/s gives 0.1336 and 0.1572 arcsec. Equating stellar and SIS dispersions is a model assumption. These estimates omit mass-profile uncertainty and any deflection by a first source plane.

I refitted each central 20 by 20 pixel region in `imaging_cutouts.npz` with an axis-aligned Gaussian and constant sky. I solved amplitude and sky linearly and optimized the center and log widths. FWHM uses the geometric mean of the two sigmas and 0.262 arcsec/pixel. In the Legacy residuals I used annular median and 1.4826 MAD from 4 to 12 arcsec and found the maximum within 1.5 arcsec of the fit.

| Band | Center x, y (zero based) | FWHM arcsec | Inner maximum / annular scatter |
|---|---|---:|---:|
| Legacy g | 63.751, 62.830 | 1.25986 | 2.42 |
| Legacy r | 63.594, 63.430 | 1.50826 | 3.27 |
| Legacy z | 63.497, 63.531 | 1.40525 | 2.43 |
| SDSS i, stored plane 2 | 63.781, 62.609 | 1.24775 | n/a |

The SDSS metadata specify `gri` for three planes although the acquisition URL requests `griz`. The band assignment follows the frozen metadata. The FWHMs measure the **convolved central galaxy**, with no independent stellar PSF estimate. The residual maxima are selected from 103 to 109 correlated pixels in each band. A 3.27 peak is insufficient to identify an arc. Even the nominal diameters 0.494 and 0.581 arcsec are below these fitted widths. A fiber radius of 0.75 arcsec accommodates either scale without supplying image positions or proving any particular source offset.

Using only the benchmark metadata and the first two source redshifts, I recover beta 1.388 (Jackpot J0946+1006), 1.528 (Eye of Horus), 1.060 (AGEL150745+052256) and 1.091 (AGEL035346-170639). The listed counts are 3, 2, 2 and 2 confirmed planes. Their literature status is an input to this offline comparison. J0814's small delta z = 0.02630544 supplies no competitive claim in the absence of even one confirmed lensed plane. No inference of strong lensing or its absence follows from these widths alone.

## 6. Gate V0 receipt audit

The receipt timestamp is `2026-12-27T16:42:24Z`. Its target identifiers and coordinates agree. I retain `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_OUTAGE` only as a description of a bounded prior-art check. I could verify the following receipt predicates, counts and correspondence to the text. The underlying catalogs and paper contents are absent, so a replay cannot repeat the original sky searches, tokenization or manual vetting.

| Official FITS receipt | Rows | Nearest arcsec | Matches within 15 arcsec |
|---|---:|---:|---:|
| DESI SL VAC v1 | 2176 | 3705.906 | 0 |
| DESI Single Fiber Lens I | 4110 | 4662.146 | 0 |
| SDSS eBOSS SILO | 1551 | 11315.270 | 0 |
| SDSS eBOSS ELG lens | 144 | 35499.901 | 0 |
| Total rows, without deduplication | 7981 | | 0 |

All four record HTTP 200, no error, positive sizes, 64-hex hashes and zero `targetid_matches`. For SDSS the human table appropriately says N/A for DESI ID. Narrow the preceding sentence at `GATE_V0_REPORT.md:20` that claims both tests for every catalog. A column inapplicable to a catalog should be null or labeled unavailable, distinct from a measured zero.

* **Zenodo.** Record 20616755 has 4089 rows, zero ID and 15 arcsec matches, nearest 4662.146 arcsec. Record 20601415 has 1347 lines with both stored substring flags false. The 14788014 zip has two text files examined and an empty hit list. All three include sizes and hashes. The CSV receipt does not separately prove a TARGETID or spherical match test. The first is closely related to the DESI single-fiber VAC.
* **arXiv.** The nine distinct IDs 1906.00970, 2005.04730, 2110.00023, 2206.02764, 2508.20087, 2509.16033, 2509.18089, 2512.04275 and 2611.07524 match the report. Nine source status codes are 200, the recorded file counts sum to 80, including two PDFs of 11 and 25 pages, and all hit maps are empty. All nine ancillary status codes are 404. Limit the negative claim to material actually scanned. The two identifier API searches have zero entries. The broad topic query returned two.
* **NED and bibliographies.** NED records a known galaxy, z = 0.648711, refcode `2024AJ....168...58D`, without a recorded lens designation. OpenAlex has zero for the long name and ID and 11 short-name results listed as vetted unrelated. The titles and IDs are present, without per-object astrometric proof. Crossref contains unrelated top results, while the three direct DataCite and three direct Zenodo searches have zero totals. A zero relevant match differs from an empty response.
* **SkyDex.** The five `llms.txt` token flags are false. Twenty URLs responded 200 with empty token lists. They comprise **10 paths in HTML and Markdown pairs**, including asteroids and stellar triples. The tree receipt reports **43,476 blobs and 17 paths containing 0814 for two unrelated objects**. It provides no commit-bound search of all blob contents. Correct “20 lens-related findings”, “all 43,476 repository blobs” as a content claim and “two 0814 paths” at `GATE_V0_REPORT.md:68`. The retained evidence supports a path check, 10 paired pages and the index.
* **Missing services.** The CDS receipt at lines 19-24 explicitly says `UNREACHABLE_AT_AUDIT_UTC`, recording Strasbourg SIMBAD 404s, mirror timeouts and the Harvard VizieR database error. `GATE_V0_REPORT.md:14,70-71` explicitly discloses the failure and ADS HTTP 401. **There is no ADS 401 field in the JSON receipt.** The 401 is a written observation only. Neither CDS nor ADS supplies negative evidence. Require a recorded refresh of SIMBAD, VizieR and authorized ADS before any external submission.
* **Coverage.** Lines 685-693 record a zero-row Euclid Q1 MER cone, a MAST timeout, ESA HST/JWST 400/404 and a note referring to an earlier wave. A null catalog cone does not test a sky footprint. A broad Zenodo result even lists ECLIPSE DR1 (19654904), with no corresponding target scan among the three archives. Replace the unqualified absence of all HST, JWST and Euclid coverage in `REPORT.md:65`, README and red team with “no high-resolution space image verified in this bundle”. Obtain footprint and exposure receipts before claiming more. R:895-896 assigns the availability and resolution booleans directly.

### Blocking consistency failure in the novelty check

R:1096-1101 uses **list lengths** for each count of zero-hit VACs, papers and Zenodo archives. R:1302 prints zero hits. R:972-978 and V:752-758 only inspect the CDS sentinel for this aspect of G7.

I changed just the first official VAC receipt in a scratch clone to `targetid_matches = 1`, `n_within_15as = 1` and `min_sep_arcsec = 0.0`. I kept all release outputs and both reports unchanged and derived a **new test-only manifest pin**.

```text
8c8408fe4cc155a05e738c5a7ff2052d9b7f618051da893e2ccc3689f9fe4a8a
```

Under that clone's own pin the actual `--all` CLI returned **0**, 0 B stderr, both 9/9 replays, T1 through T10, C1 through C24 and `ALL_OFFLINE_CHECKS_PASSED`. The job drained at 378347520 B. The reports still said zero. Under the user's original pin the same clone returned **2**, 0 B stdout and `VERIFY_FAIL: external pin mismatch`. The test match is artificial. **Custody worked. The semantic check failed.** This matters when building the next legitimate revision with refreshed receipts.

Derive each outcome from per-source applicability, request status, error, actual search fields, identity, scope and match count. A hit should reopen prior-art review. An outage, missing field or unsuccessful query should produce an explicit unknown. Bind that result to the metrics, documents and clearance status. A prior match would change priority without erasing measured spectral flux.

## 7. Gate logic, tampering and preflight

### Independent evaluation on the actual inputs

I reconstructed the numerical predicates of R:913-987 and V:719-768 before comparing both stored gate maps, totals, classification tuple and claim. The following are package gates. They do not replace the classification scale.

| Gate | Decisive tests | Result and boundary |
|---|---|---|
| G1 | Zero quality flags, delta chi-square >= 500, normalized dz < 0.001, break >= 1.4, Ca H <= -3 | Pass. Catalog inputs independently supported by absorption. |
| G2 | Both RR and local 5007 >= 5, A [O II] and Hbeta >= 3, separation >= 3000, both doublet deviations <= 3 | Pass. No B companion is required. A 4959 can veto. |
| G3 | Both principal lines >= 2 all five nights, both months >= 4, both omission minima >= 5, at least 12 B positives | Pass. All 14 B and 14 A amplitudes positive. |
| G4 | SDSS B 5007 >= 3 | Pass. Single-wavelength support, sensitive to one high-weight pixel. |
| G5 | Relevant sky maxima beaten and absolute 747 scores < 2.5 | Pass. No quantitative test of rejected 745 leakage. |
| G6 | Relevant galaxy maxima beaten, both scaled 5007 >= 5, no dual three-line shift hits | Pass. Fixed-position comparison only. |
| G7 | Lensing E1, null benchmark, `resolved_in_legacy_or_sdss = false`, CDS outage recorded | Pass as coded. Does not check all caveats or receipt outcomes. |

I distinguish three questions. Does the original pin bind these bytes? Does the standalone policy reject an inconsistent scientific record? Can a legitimately resealed changed input generate a false conclusion? The first answer is yes. A failure of either of the latter two cannot be dismissed by pointing to the seal.

### Four generator counterfactuals beyond T1 through T10

Each used a different copy, `-B -W error::RuntimeWarning reproduce_all.py --no-plots` and a direct policy call with the generated report. All four builds returned 0 and `POLICY_OK`. They are partial science tests, deliberately outside certification. I retained the real outputs for the baseline.

| Deliberate change | Observed behavior | Why it matters |
|---|---|---|
| Set B [O II], Hbeta and 4959 windows within 24 Angstrom to the model in the coadd, cframes and eBOSS, matching the FS baseline in those coadd windows | RR B scores 0.00, 0.00, 0.00 and 6.99. All 7 pass and the same A/E2 code remains. | Two observations of a single line do not identify its transition. G2 and G4 cannot by themselves verify z_B. |
| Add a Gaussian of peak 0.34 and sigma 1.7 Angstrom at B Hbeta to the coadd | RR B Hbeta 12.52, empirical flag true. The accepted claim still says B fails the conservative cut. | R:306-319 and V:467-479 repeat the same fixed caveat. The predicate and prose diverge. |
| Add a Gaussian of peak 0.60 and sigma 1.16 Angstrom at excluded A 4959 | Doublet discrepancy goes from 1.84 to 5.81. Only G2 fails. Output becomes `NO_DUAL_BACKGROUND_EMISSION_DETECTED`. | The suspect line is excluded as positive evidence but remains a decisive veto at R:930-931. Isolate that diagnostic or specify a contamination-aware veto. |
| Change only foreground `rr_zwarn` from 0 to 1 | Only G1 fails. The output again denies dual emission although both principal peaks are unchanged. | A quality failure calls for an indeterminate foreground classification. It cannot imply a null emission measurement. |

The B-only experiment tests the logic of promotion. The real B [O II] signal is present. For the next revision either require specified corroboration from another B transition or explicitly return a repeated unidentified feature when companion evidence is inadequate. Condition claims on the actual measured flags and split foreground-quality failure, ambiguous identification and absence of emission. G7 should check truthful disclosure for a reachable or unreachable service, instead of requiring an outage to pass.

### Standalone policy tests

I called `validate_verdict_and_metrics_policy` with independent deep copies of the objects, a scratch data directory and `root_dir` containing the proposed report. Unchanged inputs passed at both ends of the suite. I also ran separate file-based preflight and CLI checks where specified. All artificial pins below were confined to the scratch tree.

**Effective defenses.** Deleting each of the 40 summary keys, substituting a wrong type for each, and changing each materially one at a time gave **120/120 rejections**. An extra key failed. Flipping each gate in the verdict, metrics or both with the corresponding pass counts adjusted gave **21/21 rejections**. The policy also rejected integer-like booleans on foreground flags, 5.0 for an integer summary count, a zero for a false empirical flag, a bad raw B flux, a bad claim, nonboolean SDSS usability, an E2 verdict lens grade, an E3 geometry lens grade, an explicit beaten benchmark and `published_or_pushed = 0`.

**Reproduced false accepts.** Each entry below passed without changing the validator. A value substituted for a raw field is left inconsistent with its other evidence unless explicitly paired.

| Source in V | Accepted example | Failed invariant |
|---|---|---|
| 494-515, 753-756 | Numeric verdict `schema_version = 1.0`, boolean metrics `bundle_revision = true`, deleted verdict schema or candidate ID, or deletion of `benchmark_beaten` in either verdict or geometry | A missing key is accepted like an explicit null. Revision and identity lack a strict enclosing schema. |
| 660-680, 706-708, 744-745 | Decimal string in B 5007 `obs_A_raw`, or string or `false` for `controls.desi_local_galaxies.B_OIII5007.max_snr_raw` | G2 and G6 coerce inputs with `float`. The corresponding DESI sky maximum string is rejected. |
| 528-543, 578-623, 625-650, 689-693 | Positive Ca H `flux_raw = 5` with negative S/N, SDSS B 5007 `n_pix = 0` while usable, or 747 status [512] and unchanged qualifying S/N | Gate operands can disagree with the flux identity, sample support or fiber health. |
| 578-623, 931-950 | Duplicate EXPID 75102 in exposure 2, boolean `night_yyyymmdd`, or a duplicate first `night_iso` of 2021-02-12 paired with the same Table 2 edit | Array sizes do not prove unique exposures, independent nights or a valid partition. |
| 682-687, 828-835 | Set B SDSS galaxy usable count and matching summary count to -1. Separately set geometry and summary A radius displays to 9.99 with raw value 0.247011 unchanged. | Mirrors can share an impossible source or a stale display. |
| 695-708, 803-805 | Change only `summary.z_bg2_b` to 0.796081 | The 1e-6 tolerance can accept a wrong final printed digit. Compare canonical rounded values. |
| 641-650, 790-840 | Set `sdss_vs_desi_b5007_flux.difference_sigma_raw` to 0, or `gate_v0_summary.simbad_vizier_status` to CLEAR | The correct summary can coexist with a contradictory scientific block. |
| 882-951 | Set B 5007 `obs_A` and its table cell to 8888.00, keeping the raw center. Separately set combined cframe RR B 5007 `snr` and Table 2 cell to 66.99, preserving raw 6.995. | Table equality to a display field cannot establish the displayed value's derivation. |

I also obtained `POLICY_OK` for an exposure B score displayed as -50, a March B score displayed as zero with the unchanged raw value, or a 747 A flux changed to 100. Auxiliary fields need a clearly delimited contract. The gate-consuming types, exposure independence, raw-to-table relations and null-key presence are central to the advertised preflight.

The strict parser correctly rejects duplicate keys and literal NaN or Infinity. Its default float parser converts the syntactically valid JSON number `1e999` to infinity. A bounded finite-value requirement needs a conversion hook or a recursive finite check. A scratch file with a null first `per_night` record caused a traceback and rc 1, empty stdout, instead of the advertised rc 2 and `VERIFY_FAIL:`. This is a rejection with the wrong interface. Separately, adding `extra.txt` before resealing produced a valid **24-payload** manifest and passed `check_manifest` and hygiene under its own new pin. V:296-386 verifies closure and the nine required products without fixing the full payload list.

### Rendered Markdown and hiding tests

I compared Python-Markdown tables with local markdown-it 14.1.1 (HTML enabled) and Marked 15.0.12 (GFM enabled), and parsed the results with an HTML5 tree builder. The sealed report agrees across all three renderers. There are five tables with 10, 9, 7, 6 and 8 rows including headers. **Both target tables are visible and intact in the sealed document.** I did not treat either additional renderer as a run of GitHub's hosted service or of the absent cmarkgfm.

* Rejected as intended were an isolated wrong cell in each table, CR, tab, C1 control, U+2028, truncation losing a table, a column-zero backtick fence, a three-space tilde opener, and a balanced standalone comment around either table. The balanced examples leave only four tables. The checks at V:851-961 have real value.
* **Unclosed comment.** Insert a line containing exactly the four ASCII characters U+003C, U+0021, U+002D, U+002D, then a blank line immediately before the Section 3 or Section 4 heading, with no closing delimiter. In each copy file-based preflight passed. Python-Markdown escapes the opener as text and returns five tables. Both additional renderers leave only **one** or **two** tables respectively. The hidden suffix includes Table 1 and Table 2 in the first case, and Table 2 in the second.
* **Hidden parent.** Before either heading insert the line `text <div hidden>` with blank separation and place `</div>` after that table. All three outputs still have five tables. HTML5 parsing puts the selected table under an element with the hidden attribute. V:389-464 counts tables and cells without tracking hidden ancestors. This is a reproducible visibility failure with raw HTML enabled. Sanitizing hosts may differ.
* Blockquote and list fence lines such as `> ~~~` and a list marker followed by three backticks pass the start-of-line regex. Both additional renderers produce code blocks. The tested container fences alone did not swallow the tables. The claim of zero GFM openers is too broad. A bidi override U+202E also passed, outside the C0/C1 checks.
* A balanced comment hiding just the executive claim, a changed G1 result in the final gate table, and replacing the lensing caveat with an E4/benchmark claim all passed. Exact header and claim membership in source lines cannot enforce visible or noncontradictory prose.
* A malformed five-character comment line consisting of the same four opener characters and `>` before either heading exceeded a four-second isolated preflight timeout in repeat bounded tests. The dangling four-character cases completed in about 0.32 s. Reject disallowed raw constructs before rendering and bound the render time.

**Stage attribution.** For the hidden-parent Table 1 copy and the false B galaxy maximum copy, the changed bytes passed both manifest and file-based preflight under their respective new pins. The real `--all` CLI rejected each at **cold-1 byte mismatch**, respectively `REPORT.md` and `outputs/verified_metrics.json`, rc 2, zero stdout. The dangling Table 2 copy also failed on `REPORT.md` at cold 1. The original pin rejected both the hidden-parent and false-maximum reseals before replay. A passing C test alone cannot distinguish these stages. The positive VAC counterexample in section 6 survives regeneration precisely because the generator ignores the changed hit fields.

### Transaction behavior

Beyond T5 and T6 I seeded all nine release paths with distinct prior bytes. A controlled fault after three replacements restored the entire prior file map. I then staged nine changed files with a consistent recovery journal and backups, and deliberately invalidated a scratch NPZ so that new science could not rewrite the restored products. Recovery restored every saved byte before the expected input failure and left no transaction directories or journal. These are positive checks of the tested branches. Multi-file `os.replace` operations do not establish atomic visibility to concurrent readers or durability under power failure.

## 8. Visual inspection of all four PNG files

I inspected the actual rendered rasters, then compared the axes and visible marks with the arrays and plotting code. Each pHYs chunk encodes 11811 pixels/metre in both axes, or 299.9994 dpi. No main title or external axis label was cut off at the canvas edge. There are several problems inside the panels.

| Figure | Pixels | R1 finding and correction |
|---|---|---|
| 1. DESI and SDSS overview | 4050 x 2760 | Badges and the principal-line legend are legible. The Ca H label is displaced over the [O II] guides. Add leaders. The eBOSS trace bridges missing samples. Some residuals and errors are clipped. |
| 2. Persistence and splits | 3960 x 2400 | Panel A is readable as DESI NIGHT. Panel B's lower-right legend covers the negative part of exposure 14's B error bar. Move it outside. Panel D correctly displays the flux tension. |
| 3. Controls | 3960 x 2400 | I see no consequential overlap or cut labels. The plotted histogram bins capture all 62 and 100 DESI values for each line, 156 SDSS B galaxies and 212 shifts. The SDSS sky distribution is absent from panel B. Panel C correctly flags B Hbeta. Label its 3-sigma guide as a companion-line threshold since 5007 requires five. |
| 4. Imaging and benchmarks | 4020 x 2370 | Benchmark labels are separable and the candidate star clearly states zero resolved arcs. The two colored model rings nearly merge. Coordinates, aperture placements and the residual interpretation require correction. |

**Figure 1.** R:1412-1415 filters to positive-weight SDSS pixels before drawing a midpoint step. At B, adjacent retained offsets are -8.517 and -0.234 Angstrom. The step begins a high plateau at about -4.375, through the masked blue wing. Use gaps, actual bin edges and uncertainties. At the -0.55 lower limit, the B 4959 trace reaches -0.637 at +12.503 Angstrom and its lower error reaches -1.152. Two lower errors in A 4959 and two in B 5007 also extend below the frame. The principal peaks remain visible. Show these excursions or mark them explicitly.

**Figure 2.** The last B measurement is 0.451 +/- 0.760, extending to about -0.309 underneath the legend. The panel B title “Zero Single-CR Spike” should state the actual result, “No single exposure drives either peak”. Panel C uses a rounded value as a bound. Panel D should show flux units in its inset.

**Figure 4.** R:1682-1685 displays zero-based indices 44 through 84 about pixel 64 with edge limits +/-5.24 arcsec. The metadata give one-based CRPIX = 64.5, hence zero-based **63.5** on each axis. The plotted origin is half a pixel off in each coordinate, 0.131 arcsec per axis or **0.185 arcsec radially**, more than four times the claimed ring separation. Also, 41 samples are compressed into 40 pixel widths (0.25561 instead of 0.262 arcsec per displayed pixel). CD1_1 is negative, so increasing x is west, yet the Delta RA ticks increase to the right. Transform the pixel edges with the supplied WCS, label the projected RA direction, locate the nominal apertures from their own coordinates and label model radii as schematic. The r-panel dashed circle has radius 0.75 arcsec, while its peak statistic uses 1.5 arcsec about the fitted center. Distinguish those regions. Add units to both color scales and replace “no arcs” with “no resolved arcs identified”. Panel D shows 0.043 arcsec after intermediate rounding. The raw difference rounds to 0.044 at three places, or 0.0435 at four. Prefer the latter.

R:1635, 1652 and 1704 also embed numerical annotations in literals. Their agreement here should be preserved by deriving them from current metrics in future builds.

## 9. Required changes and disposition

1. **Repair the scientific decision rules.** Test the single-line B, strengthened Hbeta, contaminated A 4959 and failed foreground cases. Make the evidence needed for a second redshift explicit, separate vetoes from positive evidence and make each claim reflect the actual failure or success. Preserve the 3.57x flux tension, matched-method sensitivities, rival identification and limits on selection.
2. **Make Gate V0 auditable.** A synthetic hit, failed query and missing applicable field must each produce the appropriate nonzero or unknown outcome in every summary. Correct the SkyDex scope and coverage language. Record ADS provenance and keep priority open pending real refresh.
3. **Strengthen preflight.** Require the schema, types, nulls and IDs at every decision point. Bind independent time and exposure membership, count domains, raw quantities, displays and table cells. Validate an exact report structure with permitted text and no raw HTML, including unclosed comments. Verify rendered visibility and require each negative test to fail at its intended stage. Keep cryptographic comparisons and cold builds as separate defenses.
4. **Correct presentation and reseal.** Fix UTC labels and the plotted masks, legend, limits, coordinates and numerical labels. Regenerate all outputs, issue a new revision and external pin, and repeat both drained jobs and the additional counterfactuals. Preserve Revision 1 for comparison.
5. **Decisive follow-up.** Obtain independent spatially resolved spectra around 6596 to 6601, 6694 to 6699, 8606, 8734, 8779, 8863, 8909 and 8988 to 8997 Angstrom. Require the companion transitions to share each system's spatial and velocity pattern. Model both apertures and the sky residuals. Use higher-resolution imaging and a source-plane reconstruction to test multiple imaging against a simple projection. External validation of the spectral claim and physical confirmation of a lens are distinct milestones.

The object merits continued study at **A · E2 · [OBJ]** for the bounded candidate. The original bytes, numerical reproduction and memory contract pass. The false novelty clearance under a positive receipt, scientific counterfactuals, preflight gaps and presentation errors preclude certification of Revision 1. None of those findings erases the repeated spectral features.

VERDICT: ASTRA_NEEDS_FIX
