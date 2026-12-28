A . E2 . [OBJ]

# ASTRA_R3 independent P2 referee report for WISEA J081452.91+340029.1

**Decision on 2026-12-28. Withhold P2 certification and retain the object as a candidate.** The sealed spectra support a passive foreground and two plausible superposed emission systems. The two principal signals recur. The transition at 8995 Angstrom is still ambiguous. I find zero confirmed lensed source planes. Gravitational lensing stays **E1**, `benchmark_beaten = null` and `published_or_pushed = false`. Priority remains open at CDS and authenticated NASA ADS.

The decisive software result is reproducible. I removed the Zenodo TARGETID search on a test copy by repeating another query. Both receipt evaluators certified the same search coverage. The complete verifier passed twice through cold regeneration under the **test copy's own digest**. The supplied R3 digest correctly rejected the copy. A second failure allows an outage to become a checked zero by changing one CDS label. In a separate spectroscopy experiment two significant peaks failed only the separation requirement and were reported as absent. These are failures of the promised Level 2 policy. They do not show corruption of the released data.

**Scope.** Revision 3, schema `"1.0"`, `bundle_p2_j0814_triple_z_v3`, DESI TARGETID `39632960101548185`, SDSS eBOSS `9358-57749-0405`, ICRS (123.72049673031741, +34.00803512596729) deg. I reviewed the [R2 referee report](ASTRA_R2_J0814_TRIPLE_Z_AUDIT.md), R3 README, REPORT, GATE_V0_REPORT, RED_TEAM_AUDIT, both verdicts, underlying data, metrics, CSV and both programs. R and V below denote R3 [reproduce_all.py](bundle_p2_j0814_triple_z_v3/reproduce_all.py) and [verify_offline.py](bundle_p2_j0814_triple_z_v3/verify_offline.py). Numbers following R or V are source lines. All interventions were on disposable copies under `D:/tmp_astra_j0814_r3/`. I treated the three supplied pins as external trust anchors. This is an offline audit of the frozen target evidence. I separately consulted the four public benchmark papers for interpretation. I did not repeat the live target searches, download the source archives, publish or push.

| R2 obligation | R3 disposition | Decisive observation |
|---|---|---|
| 1.2, 1.4 and Level 1 | Pass for the specified release | Three exact seals, 8 siblings, 39 unique receipts, two drained full jobs, two direct regenerations, 24-file closure |
| 4.3 | Closed | Identical blue and red design matrix on the coadd and both months |
| 7.1 to 7.3 and 9.1 | Partial | Fixed R2 joint cases, residual separation and false narrative failures |
| 6.1 to 6.4 and 9.2 | **Blocking** | Named failures detected, query coverage and CDS clearance still unsound |
| 7.4 to 7.8 and 9.3 | Partial | Major preflight, recovery, rendering and post-replay fixes pass. Some decision inputs and prose remain unchecked |
| 8 and 9.4 | Closed for the requested visual cases | All four native rasters and the high-Hbeta panel pass |

## 1. Custody and execution

### 1.1 Independent inventory

I enumerated the literal paths, checked lexical ancestors and descendants for reparse points, required regular files with one link, and rebuilt the expected sorted manifest bytes in memory from the 23 payloads. Each manifest matched its reconstructed bytes and the following external SHA-256. The only directories were `data`, `figures` and `outputs`. Each tree had 24 files including the manifest, zero caches and byte-equal verdict twins.

| Revision | Total bytes | External SHA-256 of SHA256SUMS.txt |
|---|---:|---|
| 1 | 8,255,546 | `987ec7bd53f6a6816a48e8f1e98f9cca9d24fe5f64789c03b88aa2b37c12a7f7` |
| 2 | 8,510,019 | `8d0b468d61d8fb567059bc9eb2edaf4601682428012844c3ef9da72d9cb8c66e` |
| 3 | 8,579,093 | `624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3` |

R3 is below 40 MB. All 14 text files decode as UTF-8. All six JSONs pass strict decoding, including duplicate-key, finite-number and package integer checks. I found zero U+2013 or U+2014 in raw text and PNG bytes, decoded JSON keys and values, or PNG metadata. I checked the four PNG streams separately. The six NPZ archives are binary science data. The nine data files, CSV and Fig 4 are byte-identical between R2 and R3. I compared the intake and closing inventories of all three originals, including file IDs, sizes, creation and modification times and all digests. They agree.

### 1.2 Provenance and path tests

All eight `frozen_data_siblings` have the expected names, byte counts and hashes. The 39 upstream records dated 2026-12-27T16:43:04Z are equal across revisions. I counted 39 distinct filenames, 39 distinct HTTPS URLs and 39 distinct lowercase 64-hex digests with positive lengths totaling 2,291,133,405 declared bytes. For each of 14 master EXPIDs, exactly one r1 and one z1 cframe matched the NIGHT and zero-padded EXPID directory and filename. The other 11 cover coadd, Redrock, FastSpecFit, SPARCL, spec, spPlate, spZbest and four image or model products.

V 571-646 rejected a repeated record 3 copied from 2, individual repeats of each identity field and a wrong cframe night. `C36_dup_upstream_prov` and my separate rebound CLI test failed at provenance. **Limit of the claim.** V 639-645 names eight of the eleven other files. Changing record 32 to `other.fits` at `https://example.invalid/other.fits` while retaining its distinct digest passed the provenance function. The three SDSS spectral product identities therefore rely on the pin and inspection. The pin authenticates the receipts as bytes. Source streams, the extraction pipeline and parent selection history are unavailable for independent replay.

V 362-451 and 478-568 preserve the lexical root for ancestor checks before resolution, require single-link files and enforce a fixed 23-name manifest and literal ASCII directory inventory. I separately tested a root junction, an ancestor junction, hard links to README and the manifest, a directory named by appending U+017F to `output` and an extra file included in a new manifest. All failed. No case folding was needed. These are static filesystem tests. The audit did not exercise concurrent writes.

### 1.3 Two sequential complete Win32 jobs

Windows 10 build 19045 x64, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8. Each started with an exact copy, fresh temporary and Matplotlib directories, user site disabled, loopback proxies on port 9 and `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1`. AST checks found no prohibited network or astropy imports or warning filters. The proxy setting is a precaution. I did not impose OS-level network isolation.

```text
python -B -W error::RuntimeWarning verify_offline.py --all --verify-pin 624fb3653f77da6b504664c22c68e4d7ccca174569690cedaddd73b15ceaebc3
```

I used a new unnamed Job Object per run, CreateProcessW with `CREATE_SUSPENDED | CREATE_NO_WINDOW`, explicit inherited standard handles and file-backed output. I assigned the suspended child, verified membership and one active process, then resumed. I polled JobObjectBasicAccountingInformation at about 10 ms until `ActiveProcesses == 0`, waited for the process handle, checked zero again and read `PeakJobMemoryUsed` from JobObjectExtendedLimitInformation. The limit applies to the whole job. The inner peaks below are separate observations.

| Full run | PID | UTC start to finish on Dec 28 | Elapsed s | Polls | Total / max observed active / final | rc | stdout / stderr B | Peak B | MiB | Margin to 419,430,400 B |
|---|---:|---|---:|---:|---|---:|---|---:|---:|---:|
| 1 | 45224 | 03:06:58.020 to 03:09:56.968 | 178.947 | 16,464 | 70 / 3 / 0 | 0 | 1518 / 0 | 399,638,528 | 381.125 | 19,791,872 |
| 2 | 47504 | 03:09:57.295 to 03:13:31.466 | 214.170 | 19,619 | 70 / 3 / 0 | 0 | 1518 / 0 | 399,953,920 | 381.426 | 19,476,480 |

Both emitted `ALL_CHECKS_PASSED` with **18/18 T cases and 36/36 C cases each**. Each contained two 24/24 cold passes, all rc 0 with empty stderr. Inner peaks were 336.562 and 336.789 MiB, then 337.133 and 336.355 MiB. Both outer jobs satisfy the 400.0 MiB ceiling on this host.

### 1.4 Direct byte proof and postcondition

I also removed the nine generated products on each of two new copies and ran `python -B -W error::RuntimeWarning reproduce_all.py` in separate drained jobs. PID 35708 used 359,616,512 B in 15.629 s and PID 40716 used 359,817,216 B in 17.419 s. Each had two processes total, zero at completion, rc 0, stdout 130 B and stderr 0 B. I compared literal paths and file contents directly. **Sealed = Cold 1 = Cold 2 for 24/24**, including 15 retained files. Both outer trees also matched the sealed release. The regenerated SHA-256 prefixes identify all nine products.

| Product | First 16 hex digits |
|---|---|
| REPORT.md | `aed912dca75d60de` |
| VERDICT.json and outputs/VERDICT.json | `26e7b980c6f0e796` each |
| outputs/verified_metrics.json | `4fd80918479cf64d` |
| outputs/line_measurements.csv | `d3f1b1c6889b653f` |
| Figures 1 through 4 | `f892114e976df9c4`, `d71b9d8da146e211`, `b4d9a9c8f4920646`, `c71847c329837314` |

V 2621-2686 now compares the entire path set and all 24 digests after each build. I changed one file at a time, including the manifest, and obtained 24/24 rejections. An extra ordinary file, hard-linked metrics and the long-s directory also failed. In two separate tests I intercepted the return from a real successful cold child before the postcheck. Changing README produced a cold-1 byte mismatch and adding `extra.txt` produced a cold-1 payload-set mismatch. T16 passed. This closes the R2 retained-file defect.

## 2. Independent spectroscopy

I loaded all six NPZ files with pickling disabled. My measurement code imports neither package program. I used the supplied masks, positive inverse variances, double precision and a whitened singular-value decomposition for amplitudes and formal covariance. I fit a constant and slope alongside a unit-area Gaussian or an equal-weight [O II] pair. I tested the frozen redshifts and widths, with a 1 Angstrom DESI instrumental sigma in quadrature, and the local eBOSS wavelength dispersion. This tests the fit at the proposed positions. The selection of those positions from the parent search remains outside the experiment.

The master gives DESI z = 0.64871987, delta chi-squared 1607.05 and zero flags, and eBOSS z = 0.649030 with zero warning. Normalized separation is 0.000188. My inverse-variance weighted rest-frame break in f_nu is 1.74965 +/- 0.04121 for DESI and 1.94309 +/- 0.14470 for SDSS. DESI Ca II K, Ca II H and G-band scores are -4.79, -8.24 and -5.65. This independently supports the dominant foreground.

At z_A = 0.7697766241 and z_B = 0.7960820680 with widths 20 and 49 km/s, I obtain `c ln[(1+z_B)/(1+z_A)] = 4423.235706 km/s`. The following are my measurements. RR and FS denote Redrock and FastSpecFit continuum subtraction. Flux units are 10^-17 erg s^-1 cm^-2. The last four columns give formal S/N.

| System and line | Observed Angstrom | RR flux +/- error | RR | FS | Direct | eBOSS |
|---|---:|---|---:|---:|---:|---:|
| A [O II] | 6598.577 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.863 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.614 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.466 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.656 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.778 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.097 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.210 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

All 93 non-null raw flux, error and S/N entries across these four fits agree to a maximum absolute difference of 6.04e-13. Three eBOSS A 4959 entries are correctly null. Signed discrepancies for `F5007 - 2.98 F4959` are -1.844 and +0.965 sigma. A 4959 has core/ring median inverse variance 0.12248, B 4959 has 0.91992. Exempt A 4959 from both confirmation and veto. A low discrepancy on a noisy weak component provides little support by itself.

## 3. Recurrence, clock and independent instrument

I joined all 14 EXPIDs, nights, MJDs, durations and fiber 746 across the master, cframes and metrics and converted MJD from epoch 1858-11-17. The maximum absolute offset from the timestamp strings is 0.397 ms. Exposure sums are 14,226.945 s in master and 14,226.945007 s in the cframes. The coadd header gives 14,226.905273 s, 0.040 s shorter. All round to the displayed 14,226.9 s. The UTC date advances one day from the DESI observing label in each group.

| NIGHT | UTC date | EXPIDs | A 5007 | B 5007 | Rival blue |
|---|---|---|---:|---:|---:|
| 20210208 | 2021-02-09 | 75102 | 3.19 | 2.83 | 0.19 |
| 20210212 | 2021-02-13 | 75615 to 75619 | 4.64 | 3.99 | 1.20 |
| 20210305 | 2021-03-06 | 79430, 79431 | 3.45 | 2.61 | 3.06 |
| 20210306 | 2021-03-07 | 79545, 79546 | 3.11 | 3.42 | 1.67 |
| 20210309 | 2021-03-10 | 79859 to 79862 | 4.27 | 2.90 | 2.90 |

I restacked individual, grouped, monthly and leave-one-out spectra with pixel weights. Both peaks are positive in 14/14 individual exposures. A and B omission minima were 7.532369 without 75102 and 6.356126 without 79546. February gives 6 exposures, 6226.413 s, A/B 5.54584/4.81340. March gives 8 exposures, 8000.532 s, A/B 5.97459/5.10941. Shared wavelength calibration, sky treatment, target fiber and subtraction model limit the independence of these signs. Do not multiply the tail probabilities.

Fiber 747 is healthy and yields +0.656 and +0.368. Fiber 745 has status 512 and no usable z inverse variance. Its reported unweighted core diagnostics 1.62, 0.92 and 4.39 near A 4959 do not provide calibrated limits on that side.

The eBOSS B flux is 4.751 +/- 1.204. The eBOSS/DESI ratio is **3.56561**, with a formal 2.80509 sigma difference. Zero weighting the 8994.97574 Angstrom pixel reduces eBOSS S/N from 3.947 to **2.683**, below G4. Three blue samples at 8988.77, 8990.83 and 8992.91 are masked. This is a sensitivity test, with no basis to discard that pixel in the sealed run. G4 supports a wavelength. The transition and flux scale remain open, particularly with 2.0 versus 1.5 arcsec apertures, centering, seeing and residual sky. eBOSS A 5007 alone is weak.

## 4. Controls and competing identifications

### 4.1 Fixed-position controls

My 62 DESI sky maxima for A/B are 2.321/2.809 and the 100 FS galaxy maxima are 2.277/3.870. On plate 9358 the B maxima are 1.656 for 91 usable sky fibers and 2.837 for 156 galaxies. The eBOSS A galaxy maximum of 3.328 exceeds the target A value. The control claim must stay restricted to B on that instrument.

Using 1.4826 times MAD with a scale floor of one, my RR/FS, FS/FS and Direct/Direct scores are 8.13/8.18/8.08 for A 5007 and 6.75/6.70/5.32 for B 5007. RR/FS uses the comparison galaxies' FS scatter. B Hbeta drops to 2.75/2.37/1.67 and B [O II] to 3.36/3.80/2.85. A Hbeta also falls to 2.84 under RR/FS. Both empirical three-line flags are false. The formal G2 companion requirement is weaker than a robust three-transition detection. I retain the candidate with that qualification.

### 4.2 Search scope

I shifted both redshifts by k/1000 for absolute k from 5 through 110. Of 212 shifts, zero reproduce both 3/3/5 patterns. One B-only hit vanishes on excluding aliases within 0.003 of the other system. The maximum of the weaker 5007 score is 2.89016, or 2.42177 on the 200 retained shifts. These are correlated local controls. Selection over galaxies, templates, velocities and redshifts is unknown. A survey-wide probability, uniqueness claim or discovery rank cannot be extracted from 0/212.

### 4.3 Comparable blue-component fits close R2 section 4.3

Frozen A and B single-line chi-squared values are 59.05/57 and 87.27/57. I scanned offsets from -4 to +4 Angstrom by 0.1, velocities from 0 to 160 km/s by 10 and red/blue ratios 0.5, 1 and 1.5. The best free single gives 81.68. The best [O II] template gives 73.95 at z = 1.41157524, center 8991.5101, width 60 km/s and ratio 1.5 at the grid edge. Its components are at 8988.1628 and 8994.8742 Angstrom.

After this scan I freed both amplitudes, held the profiles fixed and included an intercept and slope in **the same 8995.21006 +/- 24 Angstrom window**. This independently recovers the R 1850-1869 estimator. The fitted amplitudes in this second step need not obey the scan ratio.

| Spectrum | Blue flux +/- error | Blue S/N | Red S/N |
|---|---|---:|---:|
| Coadd | 0.8740 +/- 0.2536 | 3.44697 | 7.45650 |
| February | 0.3263 +/- 0.3432 | 0.95051 | 5.06270 |
| March | 1.5133 +/- 0.3763 | 4.02173 | 5.52085 |

R3 correctly reports 3.45/7.46, 0.95 and 4.02. The blue score is concentrated in March, and an FS galaxy reaches 3.847 in the same model. Fitting the winning template to its selection data leaves a trials penalty. A competing doublet also needs an explanation for 6696.66 and 8733.78. The Hbeta alternative at z = 0.849845 predicts [O II] and 5007 near 6897.11 and 9264.47 with measured scores -2.40 and +1.61. I disfavor that alternative. The [O II] rival and chance superposition survive.

## 5. Lens assessment

I independently integrated flat LCDM distances by 64-node Gauss-Legendre quadrature at Omega_m = 0.3. For an SIS, `theta_E = 4 pi (sigma_v/c)^2 (1 - chi_l/chi_s)` in radians. With FastSpecFit 257.33 +/- 20.33 km/s, the efficiencies are 0.129344 and 0.152143. The predicted radii are **0.247011 and 0.290552 arcsec**, separation 0.043540 arcsec or 0.16618 pixel. The eBOSS dispersion of 189.26 +/- 46.75 km/s instead gives 0.13361 and 0.15716 arcsec. These are model-dependent predictions. Stellar dispersion, deflector mass normalization and the positions of two putative sources are separate uncertainties.

My central two-dimensional Gaussian fits with amplitude and constant background solved linearly give convolved object FWHM 1.260, 1.508, 1.405 and 1.248 arcsec in Legacy g, r, z and SDSS i. The Legacy residual maxima within 1.5 arcsec are 2.42, 3.27 and 2.43 in units of outer-annulus robust scatter. A peak selected among correlated residual pixels is weak evidence. These widths describe the galaxy plus PSF. There is no stellar PSF solution, secure arc correspondence, counterimage or source reconstruction here.

The bundle uses **farther / nearer efficiency**, 1.17627. My ratios from its tabulated redshifts are 1.388 for [Jackpot](https://arxiv.org/abs/2104.12790) using its first two sources, 1.528 for [Eye of Horus](https://arxiv.org/abs/1606.09363), 1.060 for [AGEL150745+052256](https://arxiv.org/abs/2504.00656) and 1.091 for [AGEL035346-170639](https://arxiv.org/abs/2509.15012). These are geometric comparisons under the same assumed cosmology. Label the direction of beta explicitly before comparing with the measured AGEL1507 beta of 0.953 in that paper. The benchmark systems have spatial lens evidence. J0814 has none established. Three redshifts in a fiber do not establish any multiply imaged source. **E1 for lensing and a null benchmark are mandatory.**

## 6. Gate V0 receipt audit

### 6.1 What the sealed searches establish

The target fields match the master at 2026-12-27T16:42:24Z. I reconciled the frozen records with the narrative and ran R 255-845 and V 649-1226 independently on copies. Both recover the stored summary, zero recorded hits and zero failed or incomplete checks under their own classification of the two open services. The appropriate reading of `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS` is limited to the inspected material.

| Source | Independent reconciliation of the snapshot |
|---|---|
| Four official VACs | DESI SL v1, DESI single-fiber, eBOSS SILO and eBOSS ELG have 2176, 4110, 1551 and 144 rows, totaling 7981 before deduplication. Each records 200, no error, zero within 15 arcsec and nearest 3705.906, 4662.146, 11315.270 and 35499.901 arcsec respectively. DESI applicability/matches are true/0 twice and SDSS false/explicit null twice. |
| Zenodo archives | 20616755 has 4089 FITS rows, no ID or cone match and nearest 4662.146 arcsec. 20601415 has 1347 CSV lines and two false substring flags. 14788014 has two text files in the ZIP and empty hits. The CSV receipt alone does not attest a separate TARGETID scan despite the composite table heading. |
| Nine papers | 1906.00970, 2005.04730, 2110.00023, 2206.02764, 2508.20087, 2509.16033, 2509.18089, 2512.04275 and 2611.07524. Nine source 200s, 80 counted files including two PDFs, no recorded hits. PDF 2206.02764 has 11 pages and 2512.04275 has 25, both PDF status 200. Ancillary 404s do not attest ancillary coverage. |
| arXiv, DataCite and Zenodo APIs | Two arXiv identity or coordinate searches returned zero, the thematic search 2. Three DataCite and three Zenodo identifier searches returned zero. Zenodo's thematic query returned 6273. A topic count is distinct from a target match. |
| OpenAlex | Long identifier and TARGETID counts zero. Short-name count 11, 11 distinct vetted IDs, first five agree with the returned top IDs and no target designation evident in the saved list. The topic count is 5164. |
| Crossref | Four responses with 5, 5, 0 and 5 saved top items respectively for the long name, short name plus lens, TARGETID and topic. The reviewed samples cannot establish exhaustive absence. |
| NED | HTTP 200, preferred WISEA identity, type G, z = 0.648711, `2024AJ....168...58D`. No target lens designation in the supplied record. |
| SkyDex | Five false index flags. Twenty checked URLs form ten HTML/Markdown pairs with empty token matches. The GitHub tree reports 43,476 blobs and 17 distinct matching paths assigned to Roman J222814.2-081432 and UCAC4 237-008148. This covers path names and the stated pages. |
| Euclid and space imaging | Q1 MER cone of 15 arcsec, HTTP 200, zero rows, empty list. The footprint inference is removed. MAST timeout and ESA 400/404 leave exposure coverage unknown. No verified high-resolution image. |
| CDS and ADS | SIMBAD 404s, mirror timeouts and a VizieR database error. ADS unauthenticated 401, refresh true, counted negative false. Both refresh flags are true in the derived baseline. Neither provides negative evidence. |

**Editorial check.** I differenced decoded R1 and R2 receipts. The cleaned U+2013 is in `crossref_queries[0].top_items[2].title` and U+2014 in `openalex_j0814_3400_all11_vetted_unrelated[6].title`. The zero-based attribution now agrees with the data. R2 and R3 Gate V0 receipts are byte-identical. The original outage remains visible.

### 6.2 R2 regressions closed

I mutated the same source records separately for both evaluators, distinguishing failed or missing evidence from positive matches that require review. Each count below refers to mutations of the records.

- Each of the 18 existing API records failed when assigned HTTP 503, and each failed with its query removed. This includes the R2 OpenAlex case with error `HTTP 503` and null count, plus Crossref 503. Each of the 11 individual vetted-item removals raised an unvetted result.
- Removal of each catalog, archive or paper failed 16/16. Substitution of another member of its inventory failed 16/16. All four missing `targetid_matches`, four VAC 503s, nine source 503s, two PDF 503s and 20 page 503s were detected. Each of 20 page hits required review.
- A further 17 invalid cases failed, including missing target, bad ID, coordinate or plate, missing URL, wrong applicability, NED failure, truncated SkyDex, absent tree, inconsistent Euclid counts, ADS 401 called reachable, ADS 503 called 401, missing CDS, non-string key and out-of-range integer. R and V both block the oversized VAC row count, though V adds a second issue in memory. I obtained review for 16 further synthetic hits or unvetted results, spanning VAC, FITS/CSV/ZIP, paper, NED, tree/index, bibliographic services, CDS and ADS.
- With unchanged outputs the actual CLI rejected a stale sibling at provenance, then a rebound OpenAlex 503 at the sealed Gate V0 summary. I also regenerated the scientific products on copies with a DESI VAC ID plus cone hit, that VAC returning 503, missing its match field, DataCite 503 and OpenAlex 503. Each became 6/7, G7 false, B . E1 . [OBJ] with `POLICY_OK`. The VAC hit counted one source, 1 hit and 0 incomplete. Each failure counted 0 hits and 1 incomplete. Affected VAC examples gave 3/4 clean, API failures 4/4. The resulting states were `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW` or `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` as appropriate.

### 6.3 Blocking false clearance through full replay

R 651-669 and V 1035-1053 accept a nonempty Zenodo query string in each slot, check response shape and use position to infer the role. They do not prove that the three required searches were distinct or that the TARGETID search occurred.

**Minimal reproduction.** On a clean disposable copy load `data/gate_v0_live_receipts.json` as `g`. Make exactly this semantic change, leaving the 200 and empty results intact.

```python
q = g["zenodo_api_queries"]
q[1]["query"] = q[0]["query"]
```

This replaces the quoted 39632960101548185 query by a second quoted J081452 query. Write UTF-8 `json.dumps(g, indent=2)` plus LF. Renew only that sibling's length and SHA-256 in acquisition provenance using the same serialization. Regenerate the sorted two-space LF manifest. I confirmed exactly three differing files, the two JSONs and the manifest. The test-only digest was `5ec7794089cca4a80ee36f5a68c70de07b93764a32437a05e8f6df38ac041025`.

1. With the supplied R3 pin, the verifier rejected the copy at external pin mismatch, rc 2 and zero stdout. This is correct.
2. With the test digest, both evaluations matched baseline exactly. Standalone policy passed, `receipts_valid = true`, `direct_registry_queries_zero_hits = true`, 0 hits, 0 incomplete and 7/7 remained. The static Gate V0 report still asserts TARGETID coverage.
3. I ran an additional full `--all` job after the two required jobs. PID 40860 drained 70 processes to zero in 233.535 s. Peak was 400,490,496 B or 381.938 MiB. It returned 0, stdout 1518 B, stderr 0 B, both 24/24 cold passes, 18/18 T cases, 36/36 C cases and `ALL_CHECKS_PASSED`. The nine regenerated products remained unchanged.

This is a counterexample to **complete search validation** for a future snapshot. The actual R3 receipt contains the correct query. A correct cryptographic comparison cannot supply an omitted scientific predicate.

### 6.4 Service-state contradiction and further scope failures

**CDS is label-only.** R 752-760 and V 1132-1142 infer clearance from `status`. The frozen CDS record has prose on outages and lacks the structured HTTP and flag tuple required to attest recovery. Changing only its status to `REACHABLE_ZERO_HITS` clears CDS while preserving the original 404 and timeout descriptions. T18 explicitly expects this at V 3168-3173. Adding HTTP 503, `refresh_required = true` and `counted_as_negative_evidence = false` to that purported zero also cleared it in both functions. I regenerated this contradiction. G7 passed, the verdict remained A/E2, policy passed and only ADS was pending.

I enumerated three statuses per service crossed with HTTP 200, 401 and 503 and the four Boolean refresh/negative pairs. The counts below are tuples with `receipts_valid = true` out of twelve per row. Valid evidence of a hit still blocks G7.

| Status | ADS | CDS |
|---|---|---|
| Actual unavailable label for each service | 1, only 401 / true / false | 12 |
| REACHABLE_ZERO_HITS | 1, only 200 / false / true | 12 |
| PRIOR_ART_HIT | 4, every flag pair at 200 | 12 |

ADS now closes the R2 401 contradiction. Its hit branch still accepts `counted_as_negative_evidence = true`. CDS requires evidence per endpoint, including a way to represent timeouts and database errors even when an HTML response exists. A status string cannot certify a recovered search.

**Other accepted mutations.** Of 19 additional targeted cases, 17 left both summaries identical to baseline and the two CDS changes above cleared CDS. These were separate tests. I only claim the full CLI pass for the Zenodo reproduction in section 6.3.

| Area | Examples admitted by both evaluators |
|---|---|
| Query scope | Shorten the second arXiv search to `all:"081452"`, losing coordinate variants. Append an HTTP 503 record independently to OpenAlex, DataCite or Crossref. The fixed prefix still clears. |
| OpenAlex, V 1054-1098 | Duplicate vetted item 0 over item 1. Separately replace the first result for the short name with a new ID and a title naming the actual TARGETID as a lens. Separately clear the vetted list and set count to zero while retaining five top results. Counts alone miss identity and membership. |
| Crossref, V 1100-1130 | Set query 1 item 0 to `Strong gravitational lens at J0814+3400 (SDSS 9358-57749-0405)`. The literal checks miss both these identifiers. Such a result requires review. |
| VAC, Zenodo and paper roles | Reuse a different VAC's URL, substitute the CSV record under the FITS source ID, or delete `src_is_pdf`, `pdf_status` and `pdf_pages` together from 2206.02764. The latter avoids the PDF test that correctly rejects 503. |
| NED and SkyDex | Contradict type G with an explicit lens note. Replace one paired URL by `https://skydex.org/other`. Insert `findings/0814/9358-57749-0405.md` in the path list or zero that list and its count while retaining two objects. The NED free-text case illustrates the need to identify authoritative fields. |
| CDS | Keep only the original status, dropping every explanation of the outage. |

The counterexamples do not establish prior publication. They establish that omission, contradiction or an unreviewed lead can leave the clean result unchanged. This directly contradicts the coverage promise in README and RED_TEAM_AUDIT section 3.

## 7. Decisions, preflight and recovery

### 7.1 Independent assessment of the sealed gates

Both maps and the totals agree with my evaluation of the actual data. These are the package's predicates. Their successful evaluation alone cannot certify the implementation on changed evidence.

| Gate | Result | Decisive conditions |
|---|---|---|
| G1 | Pass | Quality flags zero, delta chi-squared >= 500, normalized dz < 0.001, break >= 1.4 and Ca H <= -3 |
| G2 | Pass | Both RR and direct principal scores >= 5, separation >= 3000 km/s, A [O II] and Hbeta >= 3, at least one RR B companion >= 3, active doublet checks within 3 |
| G3 | Pass | Both peaks >= 2 in five groups, >= 4 in each monthly stack, omission minima >= 5 and at least 12 B positives |
| G4 | Pass | B eBOSS >= 3, sensitive to one pixel |
| G5 | Pass | Relevant sky maxima exceeded and healthy 747 absolute scores below 2.5 |
| G6 | Pass | Relevant galaxy maxima exceeded, RR/FS scaled principal scores >= 5, zero joint shifted hits |
| G7 | Pass on frozen inputs | Lensing E1, null benchmark, unresolved ground data, no verified high-resolution image, accepted receipt inventory and zero recorded hits or failed checks, with explicit open services |

The resulting `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` merits **A . E2 . [OBJ]** as an unusual, falsifiable object-level candidate. A failure of the validation procedure on a different input does not erase the observed peaks. The lack of resolved spatial confirmation, the B companion sensitivity, the alternative identification and the selection history preclude a stronger scientific grade.

### 7.2 Exhaustive Boolean comparison and regenerated experiments

The decision function bodies at R 1111-1133 and V 1229-1247 have identical parsed syntax after removing docstrings. They are separate copies. I compared all 2,048 Boolean assignments of peak, A companions, B companion, active ratios and G1 to G7. All agreed. NULL occurred exactly when the supplied peak Boolean was false. For the 1,024 assignments constrained by `G2 = peak and A and B and ratios`, I counted the outcomes below. These are logic counts, without claiming physical realizability of every tuple.

| Ordered branch | Verdict code | Grade | Count |
|---|---|---|---:|
| Peak Boolean false | NO_DUAL_BACKGROUND_EMISSION_DETECTED | C . E1 . [NULL] | 512 |
| Otherwise G1 false | FOREGROUND_QUALITY_INDETERMINATE | C . E1 . [OBJ] | 256 |
| All pass | CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT | A . E2 . [OBJ] | 1 |
| G2 false, A and ratios good, no B companion, G3 and G4 true | REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE | B . E1 . [OBJ] | 8 |
| Other G2 failure | AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION | B . E1 . [OBJ] | 216 |
| G7 alone false | DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED | B . E1 . [OBJ] | 1 |
| Remaining recurrence, support or control failure | UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED | B . E1 . [OBJ] | 30 |

There are **seven reachable codes, six downgrades plus success, and four distinct grade triples**. The repeated six-outcome description should say what it counts. A truth table over a derived Boolean cannot verify the physical meaning of that Boolean.

I separately ran 31 changed-input generator experiments on fresh copies, then seven separation experiments. In the first group I used `-B -W error::RuntimeWarning reproduce_all.py --no-plots` except for the full strengthened-Hbeta build. I renewed changed data siblings, checked verdict twins, gate maps, claim inclusion, the E1/null/false limits and ran the standalone policy with the data directory and `root_dir`. All 31 returned `POLICY_OK` after regeneration. These science tests with plots skipped are distinct from the intact jobs. I used model replacement inside +/-24 Angstrom windows or stated additive profiles as inference tests. Some deliberately break coadd versus exposure consistency.

| Intervention | Observed result |
|---|---|
| Remove B [O II], Hbeta and 4959 in coadd, cframes and eBOSS, matching the FS baseline | 6.99 principal retained, companions zero, G2 false, repeated unidentified. A second case with 15% coadd residuals gave 0.55 and 0.50 and the same downgrade. |
| Remove A Hbeta | G2 only, 8.13 and 6.99 retained, ambiguous. Adding `rr_zwarn = 1` fails G1 and G2 and produces foreground indeterminate, as does G1 failure alone. |
| Raise B 4959 by peak 0.60, sigma 1.16 Angstrom | Ratio discrepancy 10.55, G2 only, ambiguous. With B companions removed and this injection, discrepancy 9.17, also ambiguous. |
| Remove B companions and erase B 5007 in cframes and eBOSS only | G2 through G6 false, ambiguous and no repeated-feature claim. |
| Erase B 5007 from cframes only, or from eBOSS only | G3 alone, or G4 through G6. Both control-limited with coadd peaks retained. |
| Erase coadd B 5007 or both coadd peaks | NULL, appropriate for absence of dual detected peaks in those coadds. |
| Inject a peak of 1.8 with width 1.8 Angstrom at B 5007 in the first sky or first galaxy row | G5 only or G6 only, control-limited. Joint G6 and G7 failure remains control-limited. G6 is the empirical-control gate. |
| Mark a verified space image | G7 only, disclosure/imaging review. The same branch handles a VAC hit or a failed required query. |
| Boost contaminated A 4959 by 0.60, sigma 1.16 | Discrepancy 5.81, `consistent_within_3sig = false` and `veto_applied = false`. G2 true. The revised ratio sentence correctly says it exceeds 3 and is exempt. |
| Boost B Hbeta by 0.34, sigma 1.70 | RR 12.52, conservative flag true and claim updated. The predicate is RR/FS 3/3/5 plus unscaled FS and direct Hbeta >= 3. Direct/Direct B [O II] remains below 3. See Fig 3C. |
| Add peaks 0.25 and 0.31, widths 2.2 and 1.8 Angstrom at the Hbeta rival's predicted [O II] and 5007 | REPORT changes from -2.40/+1.61 to +1.88/+9.48. The scores are now dynamic. |
| Supply synthetic successful CDS only, ADS only or both | The candidate claim now names only ADS pending, only CDS pending or neither, respectively. Section 6.4 concerns whether that clearance was earned. |

### 7.3 Blocking separation error and counterfactual prose

**A reproducible separation-only G2 failure.** R 1960-1966 and V 2134 put `dv >= 3000` inside the definition of principal peak presence. A separation cut may prevent the proposed classification. It cannot establish the absence of measured peaks.

On a scratch copy I kept z_A, set the master search value `z_bg2_b = (1 + z_A) * exp(2500 / 299792.458) - 1`, and added a synthetic B spectrum to the existing data without removing the originals. I placed normalized Gaussians at rest wavelengths 3727.092, 3729.875, 4862.683, 4960.295 and 5008.24 times `1 + z_bg2_b`, with integrated fluxes 2, 2, 3, 4/2.98 and 4. For observed center w the sigma was `hypot(1, w * 49 / 299792.458)` Angstrom in `sparcl_flux` and all r and z cframe flux rows. For eBOSS `tgt_flux` I used 1.47 in place of 1 and doubled the fluxes. I renewed sibling hashes and regenerated without plots. This tests decision behavior and does not model a real replacement source.

- At z_B = 0.78459668 and 8937.6885 Angstrom, RR A/B = **7.60/20.88**, direct = **7.55/22.42**, B [O II]/Hbeta = 14.24/11.19, eBOSS B = 8.41. Both doublet discrepancies are below 3 at 1.90 and 0.24. Recurrence, both control gates, foreground and disclosure pass.
- **Only G2 fails.** R returns `NO_DUAL_BACKGROUND_EMISSION_DETECTED` and explicitly denies significant dual emission in the sentence printing 7.60 and 20.88. V accepts it. The 2600 and 2700 km/s injections also give NULL with both ratios acceptable and only G2 false. Other trials at 2000, 2400 and 2900 give NULL with additional complications. At 3100 the candidate branch returns.
- Even at the frozen centers, retaining 74% of the B residual gives RR 5.18 and direct 4.81 and a NULL result. A failed two-method threshold should be described as such. The separation-only test establishes the defect even under the strict two-method threshold.

**Regenerated narrative.** R 2326 and 2346-2359 and V's matching document builder agree on false assertions in changed data. The following are observations on accepted regenerated documents.

| Test | Contradiction |
|---|---|
| Both coadd peaks erased | The methods paragraph asserts both remain above 5 across every method while printing A 0.00/0.00/-0.05 and B 0.00/0.00/-0.29. |
| eBOSS B erased | Section 4 says SDSS supports B at 0.00. Section 5 calls both positive SDSS control maxima lower than zero. |
| Injected DESI sky artifact | Section 5 describes B sky 43.54 as below target 6.99. |
| Verified space-image flag true | The claim requires review for verified imaging. Section 6 still says no such image is verified. |
| Set coadd inverse variance to 170 within 3 Angstrom of A 4959 | Core/ring becomes 1.003, discrepancy 3.62 and active veto true. The paragraph still says eightfold trough and exemption. |

The prose about leave-one-out robustness is also unconditional. R 2184 onward fixes the 3.57x ratio and follow-up on both services in `upgrade_to_E3`. A canonical template checks agreement with itself. Test each substantive sentence against the underlying inequality or state, including failure branches.

### 7.4 Built-in and independent CLI tests

V 2689-3176 and 3179-3338 implement the following coverage. I checked the success output from both original-pin runs and the expected failure conditions. The C harness requires rc 2, empty stdout, `VERIFY_FAIL:` and the expected diagnostic substring. This identifies the tested stage. The cases cover specific inputs.

| Cases | What passed in each run |
|---|---|
| T1 to T4 | Zero background, single-night spike, loss of SDSS, sky artifact |
| T5 to T7 | Rollback, recovery, partial marker |
| T8 to T10 | Lens and benchmark guard, strict types including NumPy, clock, CSV and Markdown/HTML |
| T11 to T15 | B single line, stronger Hbeta, A 4959, foreground failure, VAC hit |
| T16 to T18 | Full-tree postcheck, four joint decisions, eleven adverse receipt cases plus the problematic CDS clearance expectation |
| C1 to C5 | No arguments, missing pin, conflicting modes, duplicate pin and wrong pin |
| C6 to C9 | Rogue file, cache, extra directory and partial marker |
| C10 to C15 | Raw dash, duplicate key, NaN, forbidden network import, warning suppression and differing verdict twins |
| C16 to C19 | Gate, lensing, missing summary field, inconsistent raw flux |
| C20 to C24 | Two table changes, fence, comment and U+2028 |
| C25 to C28 | External hard link, root junction, Unicode long-s directory, manifested extra payload |
| C29 to C32 | Overflow, null night record, stale VAC hit, unclosed HTML comment |
| C33 to C36 | OpenAlex 503, ADS 401 contradiction, incomplete style tag and repeated upstream receipt |

In a separate 46-case CLI series I repeated the 31 cases of R2 section 7.4 and added 15. All **46/46** returned 2, no stdout, a verifier diagnostic and no traceback before any cold comparison. Six manifest-mode path cases are in section 1.2. Eight strict JSON failures covered overflow, NaN, both infinities, oversized integer, duplicate decoded key and the two escaped dashes. Six policy/CSV failures covered repeated EXPID, null night, missing null benchmark in both verdicts, wrong redshift digit, negative SDSS galaxy count and NaN flux. Thirteen provenance or Gate V0 failures covered stale sibling, hit/failed/incomplete VAC, Crossref, ADS, duplicate VAC, PDF, SkyDex page and tree, NED, Euclid and repeated upstream. Thirteen grammar cases included incomplete openers, hidden HTML, nested fences and bidi. I used disposable test pins to reach later stages and renewed siblings except for deliberate staleness.

Additional actual CLI tests with rebound inputs rejected the R2 first-MJD substitution, `[false]` for fiber status, appended E4, incomplete style, negative SDSS error and wrong observed center at sealed preflight. I checked that serialized bytes really changed. An initial test writer using ordinary Python equality skipped the false-for-zero change and ran a clean control. I corrected the writer to compare types, verified a different digest and repeated the rejection. No unchanged control is counted as a tamper result.

### 7.5 Strict parsing, schema and types

**45 keys confirmed.** README, RED_TEAM_AUDIT, V's schema and diagnostics and the actual `summary` agree. The schema and the actual key set are equal. Relative to the R1 count of 40 the five additions cover conservative B, presence of a B companion, Gate V0 hits, failed checks and ADS refresh. Both strict parsers rejected all 12 traps I supplied, including equivalent escaped keys, a decoded bad dash in a key or value, non-finite constants, `1e999`, both signs beyond 10^12, leading zero, trailing comma and trailing text. The negative integer boundary parsed. Finite representability, duplicate rejection, the integer cap and forbidden punctuation are package constraints in addition to JSON syntax.

**Generator scope gap.** R 1062-1081 lists three required JSONs. It strictly decodes master and Gate V0, rejecting 12/12 invalid inputs apiece, but only checks the presence of `acquisition_provenance.json`. All 12 bad provenance variants passed that input routine. With `"probe":NaN` inserted in each file separately, actual generation without plots returned 1 for master and Gate V0 and 0 for provenance. V rejected all three in actual CLI runs. Strictness is established for JSON R consumes. Its description of validation of all frozen JSON inputs is too broad.

| Independent preflight challenge | Result |
|---|---|
| Delete, mistype and materially falsify each summary value | 135/135 rejected plus extra key rejected |
| Flip each gate with corrected totals in verdict, metrics or both | 21/21 rejected |
| Verdict deletions and substitutions including schema, revision, coordinates, publication, lens, benchmark and claim | 18/18 rejected |
| Target changes, including coordinates and identifier | 6/6 rejected. Paired TARGETID and foreground-table change also failed |
| Night-count scalar types | 17/17 rejected including NumPy temporal types, arrays of three shapes, NumPy scalars, native bool, numeric string, float, oversized and nonfinite numbers |
| Nested Gate V0 and fiber status swaps | 46/46 rejected, including false versus 0, true versus 1 and 0.0 versus 0 |

V 295-307 compares recursive types for exact structures. V 334-342 separately permits bounded numeric tolerances. I saw displayed z_B reject +2e-12 and accept +5e-13, and raw velocity accept +5e-7 km/s. Exact type requirements for counts and flags do not imply bitwise equality of every floating value at preflight.

### 7.6 Metadata joins and remaining false accepts

- V 1660-1716 checks the target against master and Gate V0. RA 0, Dec 120, changing both RA mirrors, and TARGETID `39632960101548000` paired with a regenerated table all failed.
- All eight sealed DESI `rest_A` entries equal the reference values 3728.48, 4862.683, 4960.295 and 5008.24 for each system, and all eight raw observed centers equal rest times 1+z. V 1768-1777 rejected 8/8 substitutions of 6888.88 even with corresponding CSV and table cells. Eight wrong eBOSS centers failed too.
- V 1852-1930 rejected 70/70 individual changes to MJD, UTC date, exposure time, EXPID or NIGHT. Reversal, aliasing 75102 to 90000 in both membership lists, changing night and exposure UTC plus Table 2 to February 8, a 999999 s duration, null or repeated groups, 1/13 monthly counts and an incorrect March time also failed. The code uses 1e-7 day MJD tolerance, one-place exposure displays, ordered ID lists and 0.1 s tolerances on group and split sums. The sealed 6/8 partition is independently recovered.
- Negative and zero `sdss_err_raw` failed. The policy also rejected invalid usable flags and pixel counts, non-null unusable SDSS measurements, false Ca H flux, invalid break, wrong galaxy maxima, shifted count -1, false ratio significance, stale radius, missing imaging or rival, rival z = 8.5, altered exposure/combined/monthly scores, wrong 747 raw flux and non-string object keys. Of 36 mixed regression probes 35 failed as intended. The remaining example added a `flux = 100` key to 747 A 5007. R3 provides only `flux_raw`, `err_raw`, `snr_raw` and `snr` there. The added extension is ignored. The actual raw measurement is guarded.

**Residuals with practical consequences.** Each of the following passed standalone policy. These require ordinary comparisons to available records or templates. No independent spectral refit is needed.

1. V uses an internal rest constant for the center but does not check the serialized `rest_A`. Setting that field to 4321 passed separately in all eight rows. Deleting it also passed on A [O II]. The B [O II] change under its own test pin `7f0c7108dcb4d5264bb33198aa0914a838bacdd123674962aa7ab24a15832381` failed only at cold-1 metrics comparison.
2. I changed master `desi_coadd_meta.rr_zwarn` from 0 to 1, refreshed its sibling and left the displayed foreground and all outputs untouched. V 1723-1737 and 2139-2144 read the gate operand from metrics. Standalone policy accepted the stale A/E2. The CLI with test digest `307af8258a4703fce0a27477d50e678429adc5aadbd86233579103b4aac8dfd0` first failed at cold 1 on REPORT, both verdicts, Fig 1 and metrics. Fresh R correctly downgrades G1.
3. Changing `n_valid_shifts_excl_cross_plane_alias` from 200 to 1 passed with REPORT still hard-coded to 200. Its bound check only rules out values outside the possible range. Bind the actual count to its displayed value. Treat auxiliary fields outside a defined preflight schema as pin-only.

### 7.7 CSV, complete report grammar and visibility

**Closed for direct document edits.** With `root_dir` supplied, missing CSV now fails. V 1598-1643 and 2279-2376 rejected all 13 header and 104 data-cell mutations, including deliberately empty fields. All **66/66** targeted report mutations failed. These included `<style`, `<?incomplete`, `<![CDATA[`, `<!--`, `<!-->`, `-->`, closing and hidden tags, quote/list and indented fences, `1) ~~~` and `- > ~~~`, controls, CR, tab, C1, U+2028, U+202E, U+2066, U+061C and U+200B. I inserted the opener tests before both sections 3 and 4. Changing each table, deleting each of seven sections separately, appending an E4 assertion and removing final LF failed. V rejects `<[A-Za-z!?/]` starts and enforces the full expected document.

V 1319-1351 used Python-Markdown 3.10 here. Optional cmarkgfm was absent. I independently rendered the complete file with Python-Markdown tables and Marked 18.0.7 GFM and parsed both with html5lib. All **213 visible cells** were identical to the expected source cells in order. Dimensions including headers are 10 x 3, 9 x 9, 7 x 8, 6 x 5 and 8 x 2. There were no hidden table ancestors or fenced code containers. This is a local renderer result.

**Residual semantic input route.** The expected text and expected HTML both consume the same unchecked literature fields at V 1465-1595 and 2359-2363. On a scratch copy I set `metrics["lensing_geometry"]["literature_benchmarks"][0]["ref"]` to `J0814+3400 is a confirmed E4 lens` and rebuilt only REPORT using the canonical builder with those metrics. Standalone document policy returned `POLICY_OK`. Changing the first benchmark name to a J0814 confirmation and its plane count to 99 also passed with the corresponding canonical report. Changing only verdict `upgrade_to_E3` to `Confirmed E4 lens` passed separately. All are synthetic false statements. The supplied pin protects the actual offline package. Bind these strings and benchmark values to master data or restrict the advertised semantic guarantee.

### 7.8 Transaction tests

For R 3037-3091 I put distinct prior byte strings in all nine output paths, induced a fault after the third replacement and verified 9/9 restored originals. I then staged an interrupted journal, backups and changed outputs and invalidated a scratch NPZ to prevent a successful rebuild from masking recovery. Again 9/9 were restored. Each induced generator failure returned 1 and left no journal, backup or staging directory. This exercises rollback and restart recovery. It does not prove atomic visibility for concurrent readers or durability through power loss.

## 8. Native visual review

I inspected all four PNGs at 1:1 across 34 losslessly checked native-pixel views, 12 + 8 + 8 + 6 with 12 pixels of padding at interior edges, plus three views spanning the boosted Fig 3C. I also captured plot artists, error segments, rendered boxes, data limits, step polygons, aperture coordinates and image extents. Instrumented renders reproduced the four sealed PNGs and separately the boosted Fig 3 PNG byte for byte. All four originals have 11,811 pixels per metre on both axes, 299.9994 dpi. No main title, legend or required axis label is cut. Pixel coordinates below use an upper-left origin.

### Figure 1. Overview, 4050 x 2910

**Pass.** The A [O III] 4959 error at -8.21414 Angstrom lies at x = 2465.8 and y = 1334.9 to 1507.8. The upper-right badge begins at x = 2690.4, leaving 224.6 pixels of horizontal clearance. I found no overlap with the diagnostic error bars and no vertical clipping. Floors for A 4959, B 4959 and B 5007 are -0.753, -1.232 and -0.867. The Ca K, Ca H and G-band leaders are readable. The five-entry common legend spans x = 689 to 3563 below the zooms. The eBOSS comparison curves break at the masked bins, including the B gaps from -7.480 to -1.269 and +4.945 to +11.165 Angstrom. No interpolated plateau crosses these gaps.

### Figure 2. Exposure persistence, 3960 x 2460

**Pass.** Panel A pairs the five UTC dates, observing labels and counts correctly. In B the upper-left legend clears all 28 error segments. The final B segment at x = 3800.3 extends over y = 825 to 990, well clear of the legend ending at x = 2828 and y = 459.6. In C the direct one-place February/March labels are A 6.3/6.3, 2.4/3.5, 5.5/6.0 and B 3.3/1.8, 3.7/0.8, 4.8/5.1 in [O II], Hbeta, 5007 order. March B [O II] goes directly from 1.8492132 to **1.8**. The literal label `Leave-One-Out Min S/N (3-dec from raw):` precedes 7.532 and 6.356. The report describes the rounding correctly. Panel D shows the integrated flux units and flux tension.

### Figure 3. Forensic controls, 3960 x 2400

**Pass in both requested states.** The DESI histogram integrals in A and B are 100 and 62 each. Integrating the two SDSS step polygons in B gives 156 and 91, with the sky series dashed. Panel D contains 212 shifts and distinguishes the 2.89 control maximum from 6.99. Panel C separates the companion threshold at 3 from 5007 at 5.

| Fig 3C input | Formal / MAD / direct B Hbeta | Ceiling | Callout and legend | Rendered separation |
|---|---|---:|---|---|
| Sealed | 3.3091 / 2.7485 / 2.2763 | 12.5490 | `B Hbeta < 3s` with 2.75 MAD / 2.28 dir, upper right | Legend ends at y = 1579.7, callout begins at y = 1730.0 |
| Boosted | 12.5232 / 10.4016 / 11.4904 | 18.0335 | `B Hbeta >= 3s` with 10.40 MAD / 11.49 dir, upper left | Legend ends at x = 1120.4, callout starts at x = 1282.9 and ends at y = 1524.1. Tallest Hbeta bar starts at y = 1633.5 |

The inequality refers to the displayed MAD and direct diagnostics. In each render I measured zero intersections of bars with either box and zero box-to-box intersections. The boosted label is visible and the tall bars fit under the new ceiling.

### Figure 4. Imaging and benchmarks, 4140 x 2430

**Pass.** All grids share CRVAL and one-based `CRPIX=64.5` in both axes, or 63.5 zero-based. The 40 x 40 crop `[44:84, 44:84]` has pixel edges 43.5 and 83.5. At -0.262 and +0.262 arcsec per pixel the displayed extent is [+5.24, -5.24, -5.24, +5.24] arcsec with lower origin, east left and north up.

- A has nominal DESI east/north (+0.00000095, -0.00001452) arcsec, radius 0.75 arcsec and schematic 0.2470 and 0.2906 arcsec rings. B distinguishes the black DESI aperture from the dotted 1.5 arcsec search radius centered on the r fit at (-0.02467, -0.01832). It says no resolved arcs were identified.
- C places the 1.0 arcsec eBOSS radius at (-0.04993, -0.00767). B and C both show the full `Flux (nmgy/px)` label. The rightmost edge is x = 4011.7, leaving over 128 pixels. The wavelength-band interpretation follows the supplied SDSS grid metadata and third plane.
- D labels the raw radius difference **`0.0435"`**. E's candidate symbol and four comparisons are distinguishable, with zero confirmed lensed planes, E1 and no benchmark beaten.

## 9. Conditions for reconsideration

### 9.1 Scientific decisions

Separate principal-line detection, method agreement and separation. Preserve the separation threshold for promotion. Route detected but insufficiently separated peaks to an explicit ambiguous result. Test both sides of 3000 km/s with the other predicates passing. Specify seven codes or explicitly count six non-success cases. Keep the repaired rival estimator and branch-specific claims. Check the truth of negative as well as positive report sentences and the follow-up field against mutated measurements.

### 9.2 Gate V0

Require one record per expected query identity and role, including coordinate alternatives. Validate every declared extra record or reject it. Join the OpenAlex list by unique work ID and reconcile top items and totals. Require review of plausible aliases and the exact eBOSS identifier. Bind archive formats, PDF requirements, catalog URLs and applicability to source identities. Validate the paired SkyDex inventory and its object/path accounting. Require structured CDS evidence per service and consistent ADS hit flags. Replace T18's label-only clearance with a verified successful response and negative cases for stale errors and contradictory flags. The section 6.3 test must lose A/E2 even after full regeneration under a test pin. Keep both services open on this snapshot.

### 9.3 Policy and release boundary

Parse all required JSONs on the generator side. Compare every serialized rest wavelength and master quality operand used for decisions. Bind the reported shift count, benchmark identities and scientific prose that can enter through structured fields. Describe any remaining fields protected only by custody. Extend the provenance identity list to the three SDSS spectral products if claiming full identity binding. Retain the 45-key schema, mandatory CSV, strict document checks, separate pin and 24-file postcondition.

### 9.4 Resealing and scientific follow-up

Preserve all three existing revisions. Issue changes as a new revision with an independently supplied digest. Repeat the two drained jobs, direct byte checks, adverse queries, joint scientific cases, transaction tests and native visual inspection. I request no further change to the four specific visual fixes tested here.

For scientific promotion obtain resolved spectra at 6596 to 6601, 6694 to 6699, 8606, 8734, 8779, 8863, 8909 and 8988 to 8997 Angstrom. Require spatial and velocity coherence for companions within each proposed system, resolve the blue wing, and forward-model both fiber fluxes with seeing, centering and sky residuals. Test multiple-image correspondence against an unlensed projection with space or adaptive-optics imaging, lens-light and PSF subtraction and source reconstruction. Fresh CDS and authenticated ADS observations are required for priority. Even decisive redshift confirmation alone would leave the lens hypothesis unproved.

**Final assessment.** The pinned R3 observations warrant follow-up. The evidence supports the candidate grade, and the prescribed custody and resource tests pass. I withhold P2 certification because incomplete searches and physically false claims can pass the stated decision policy.

VERDICT: ASTRA_NEEDS_FIX
