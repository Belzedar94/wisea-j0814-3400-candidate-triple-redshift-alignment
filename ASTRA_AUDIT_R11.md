A . E2 . [OBJ]

# ASTRA_R11 independent P2 referee report for WISEA J081452.91+340029.1

2026-12-28 | Revision 11 | `schema_version = "1.0"` | DESI TARGETID `39632960101548185` | SDSS eBOSS `9358-57749-0405`

## 1. Decision

**I certify Revision 11 at P2 for `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT`. All five R10 conditions are closed.** The sealed result passes 7/7 gates with gravitational lensing strictly **E1**, `benchmark_beaten = null` and `published_or_pushed = false`. The release covered by this decision has [manifest](bundle_p2_j0814_triple_z_v11/SHA256SUMS.txt) SHA-256 `760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435`.

At ICRS (123.72049673, +34.00803513) deg, a passive foreground at z = 0.64872 and recurring peaks at 8863.47 and 8995.21 Angstrom, with weaker companion features, support a candidate alignment consistent with z = 0.76978 and 0.79608 behind the foreground. The peaks recur in all five DESI groups. The 8995 Angstrom feature also has eBOSS support, with a large flux discrepancy and sensitivity to one pixel. Its identification as [O III] 5007 remains open against [O II] at z = 1.41158. No multiple imaging or priority is established.

| R10 requirement | Independent R11 result | Evidence here |
|---|---|---|
| 5.3 and 8.1.1, unique effective result | Pass. Missing, unknown and mixed-case sibling types fail. Explicit metadata in either order succeeds. | 4.1-4.2 |
| 8.1.2, grid and decision propagation | Pass. Both programs agree on 40/40 core endpoint trials. C80 and C81 lose only G7. Structured hits still require review. | 4.2-4.4 |
| 6.2 and 8.1.3, zero domain | Pass. The 12 previous exceptions are gone. All 38 fields pass the required zero controls and all 532 boundary outcomes agree. | 5.1-5.3 |
| 6.3 and 8.1.4, three documents | Pass. Each states the same raw and display rules and distinguishes six partial T18 builds from two full builds per run. | 6 |
| 8.1.5, custody and scientific comparison | Pass. Eleven external anchors, four matching rebuilds in two drained outer jobs, both peaks below 400.0 MiB and independent spectral and lensing calculations. | 3, 5.4-5.5, 7-8 |

This certification covers the specified internal verification contract and the observable candidate pattern. It carries no authorization to submit or publish.

## 2. Scope, independence and scientific standard

I reviewed the [R10 referee report](ASTRA_R10_J0814_TRIPLE_Z_AUDIT.md), [README](bundle_p2_j0814_triple_z_v11/README.md), [science report](bundle_p2_j0814_triple_z_v11/REPORT.md), [Gate V0 report](bundle_p2_j0814_triple_z_v11/GATE_V0_REPORT.md), [red-team audit](bundle_p2_j0814_triple_z_v11/RED_TEAM_AUDIT.md) and [verdict](bundle_p2_j0814_triple_z_v11/VERDICT.json). In the rest of this report R denotes [reproduce_all.py](bundle_p2_j0814_triple_z_v11/reproduce_all.py) and V denotes [verify_offline.py](bundle_p2_j0814_triple_z_v11/verify_offline.py). All program line references are to R11. I used the [master metadata](bundle_p2_j0814_triple_z_v11/data/j0814_master_meta.json), the six NPZ files and the [acquisition](bundle_p2_j0814_triple_z_v11/data/acquisition_provenance.json) and [search](bundle_p2_j0814_triple_z_v11/data/gate_v0_live_receipts.json) records.

My unit of assessment under [Scale v1.0, sections 1 and 2](../../../DISCOVERY_CLASSIFICATION_SCALE.md) is the association of spectral features in this individual aperture. The identification of the foreground, the persistence of the two peaks, the identity of the transitions, the lens interpretation and priority have different tests. An exact rebuild can repeat a shared scientific assumption. Conversely, a regenerated downgrade can be a correct application of policy even though its bytes must fail the release pin.

* **Level 1** binds the actual release to the external digest. I independently checked exact file sets and bytes, and observed the process trees and cold directories from outside V.
* **Level 2** tests rules on controlled changes. I chose expected outcomes independently, checked both evaluators, and tested the link from inputs through the generated decision to V's document checks. Every altered input and locally calculated test digest was confined to disposable copies.
* **Science** uses an independent implementation of the measurements on the frozen samples. It conditions on the target, initial redshifts, widths and available epochs. The study has no blind target selection, fresh observation or measured survey trials factor.

I consulted public standards and comparison papers separately from the offline runs. I made no live target search, upstream archive reacquisition, publication, upload or push.

## 3. Level 1. Release custody

### 3.1 External anchors and byte inventory

I checked the lexical ancestors using file attributes, enumerated entries without following reparse points, required the literal ASCII directories `data`, `figures` and `outputs`, and compared the payload paths with an independently specified set of 23. I required every file including the manifest to be regular with one link. I rebuilt each manifest in memory from the file contents using sorted relative paths, lowercase SHA-256, two spaces and LF, then compared the bytes and the supplied digest. All eleven passed.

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
| 11 | 24 | 8,818,130 | `760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435` |

The ten previous seals account for **240/240** files. R11 accounts for **24/24** and is below 40,000,000 B. There were no caches or extra entries. All eleven pairs of verdict files were identical within their release. For R11 I verified six UTF-8 JSON files with duplicate detection after decoding, finite numbers and the project integer cap. Rejection of duplicate names and the integer cap strengthen the baseline [RFC 8259 rules](https://www.rfc-editor.org/rfc/rfc8259#section-4). The raw UTF-8 sequences for U+2013 and U+2014 occurred zero times across 14 text files and four PNGs. Decoded text, recursive JSON strings and keys, and PNG text metadata also had zero occurrences. I verified the PNG containers and decoded all four rasters. V's own text loop at V 3700-3714 covers UTF-8 files. The raster checks here are additional.

Direct comparison to R10 gives **14/14 required payloads plus the report**, or **15 equal files**. All nine `data/` entries, [line measurements](bundle_p2_j0814_triple_z_v11/outputs/line_measurements.csv), four PNGs and `REPORT.md` are identical. The nine differences are the manifest, three policy documents, both scripts, both verdicts and [verified metrics](bundle_p2_j0814_triple_z_v11/outputs/verified_metrics.json). Figure sizes in order are 4050 x 2910, 3960 x 2460, 3960 x 2400 and 4140 x 2430 pixels at 299.9994 dpi.

| R11 file | SHA-256 |
|---|---|
| R | `ffcf7d80b162f08320811b25180474e7b70c35190b262dee01ba0b712de07dc6` |
| V | `df23a0075c9ecc97ff9b1689e5c73eb71520b89c6953fe758a5f16e952cc7312` |
| Both verdicts | `c3f1914d03c88454ab74bc59f2fbc130df630a693361f550ffdf1b3255124248` |
| Metrics | `7e69e3b15c3ed8b8e1307f0534c0595e4a7601b7ac2520dedfdeb4adea3e6a26` |
| CSV | `d3f1b1c6889b653f715ad01b7d3a25916de2907ed4c42f4beb3d08129db33622` |
| Science report | `65f6fbc73ef49d4019181bc5cdbc2f0e5b7d8771b63c115166a34edf581f98bd` |

### 3.2 Drained Win32 jobs

I used a 64-bit PowerShell and C# observer outside each job. A separate observer calibration returned the intended exit code 2 and separated 3 bytes of stdout from 4 bytes of stderr. For each audit I created a new unnamed job, started the interpreter with `CREATE_SUSPENDED | CREATE_NO_WINDOW` (`0x08000004`), assigned it, checked that there was one active member, and resumed its primary thread. I polled [basic job accounting](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_accounting_information) with a 10 ms sleep until `ActiveProcesses == 0`, waited for the parent handle and verified zero again. I took [PeakJobMemoryUsed](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_extended_limit_information) from the 64-bit extended job structure, 144 bytes with the peak at offset 136. Windows tracks this maximum continuously. The process-count maximum and scratch sizes are sampled.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
python -B -W error::SyntaxWarning -W error::RuntimeWarning verify_offline.py --all --verify-pin 760c1422f34727efd9d32e358d6e78c710a787cedbb1284cf5b475e5dc196435
```

I used a fresh release copy, scratch path and Matplotlib cache per invocation. I disabled user-site packages and bytecode generation, restricted OMP, MKL and NumExpr to one thread and directed proxies to loopback port 9. Proxy settings alone provide no OS-level network isolation. I ran one top-level Python task at a time, allowing V's own required children. The second job began after the first drained. Times below are UTC on 2026-12-28.

The host was Windows 10 build 19045, CPython 3.12.0 x64, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8 and Python-Markdown 3.10.

| Job | PID | Start to final check | Seconds | Polls | Processes total / max sampled / final | Exit | stdout / stderr B |
|---|---:|---|---:|---:|---|---:|---:|
| 1 | 44136 | 14:25:55.003 to 14:36:47.539 | 652.534 | 41,696 | 237 / 4 / 0 | 0 | 1,620 / 0 |
| 2 | 14552 | 14:36:47.628 to 14:47:56.239 | 668.609 | 42,606 | 237 / 4 / 0 | 0 | 1,620 / 0 |

| Job | Outer peak B | MiB | Margin to 419,430,400 B | Inner peaks in MiB | Sealed vs cold 1 / cold 2 | T1-T19 | C1-C81 |
|---|---:|---:|---:|---|---|---|---|
| 1 | 402,911,232 | 384.246094 | 16,519,168 B | 340.105 / 340.430 | 24/24 and 24/24 | 19/19 | 81/81 |
| 2 | 402,223,104 | 383.589844 | 17,207,296 B | 340.094 / 340.375 | 24/24 and 24/24 | 19/19 | 81/81 |

Both complete logs ended in `ALL_CHECKS_PASSED`. Their stdout SHA-256 digests, including variable timing and memory readings, were `e74485eec342a9dbccb7369eaf63f47dca2f78ee67699e09f822c6d7f32e8436` and `c178806a423a66f6c588f3dc191ba33a8124a13f19f832c1d2363577729721d1`. The **400.0 MiB limit passed twice** on this host.

In every cold directory the observer saw **15 retained files with all nine products absent**, then directly compared the 24 files to the original release before V removed that directory. This independently covers the two verdicts, metrics, CSV, report and four regenerated PNGs as well as the retained files. Each outer log reported both inner builds with exit 0 and zero stderr. V 3945-3980 places AST and hygiene checks and the cold document checks in short-lived processes. V 3982-4021 performs the wipe, complete rebuild, job check, post-replay closure and policy check. The outer job measurement includes the rest of the suite.

### 3.3 Custody challenges and receipts

V 499-534, 550-602 and 628-717 check lexical paths, names, link counts and digests. The root is obtained with `abspath`. There is no intervening `Path.resolve()` to erase a lexical junction. I observed separate root and ancestor junction refusals. All 16 malformed pins failed the format test, including uppercase, wrong length, fullwidth digits, empty input and space, tab, LF, CR or U+00A0 at either end. The exact accepted syntax is `\A[0-9a-f]{64}\Z`. A well-formed wrong digest fails authentication.

In a scratch tree I appended a byte, removed a file and introduced an extra hard link separately for each of the 24 paths. I also added an empty unexpected directory, a cache and a directory named `output` followed by U+017F. All **75/75** changes failed both `check_manifest` and the post-replay function at V 3921-3943. The restored tree passed. Literal directory names and cardinality matter, even when case folding would merge names.

I recomputed all **8/8** sibling byte lengths and SHA-256 values. I constructed the expected archive map independently using the 14 exposure nights and IDs, r1/z1 camera names, healpix 6412, survey and reduction, plate, MJD, fiber, cutout positions, layers, bands, sizes, scale and ordered query parameters. The 28 cframes, coadd, Redrock, FastSpecFit, SPARCL, three SDSS products and four cutouts gave **39/39 exact full HTTPS URLs**. Each record has a different filename, URL and whole lowercase 64-hex digest. The upstream sizes sum to 2,291,133,405 B. V 831-923 checks these declarations via `check_acquisition_provenance_offline` in hygiene.

The verifier rejected **251/251** targeted changes. I changed the size and digest on each sibling, then on each upstream record changed the URL, appended LF to the digest, changed the filename, and duplicated each of filename, URL and digest from another row. I also swapped the spectrum and plate URLs. One fresh well-formed unique placeholder digest in isolation passed the receipt parser and failed the supplied pin. That is the expected boundary. The release authenticates the declarations. Independent verification of remote bytes requires access to the actual upstream streams.

### 3.4 Code and test attribution

I parsed and compiled both complete programs. The R11 syntax trees contain 49 top-level functions in R and 57 in V. Comparing function bodies with R10 localizes R changes to the recovery parser and main, and V changes to the parser, policy, counterfactuals, CLI suite and entry point. The XML helpers and strict pair formatters have matching syntax trees across R and V. Shared logic makes independent expected outcomes important.

V 4024-5291 covers the 19 counterfactual groups. T1-T4 challenge the signal and sky, T5-T7 cover transactions and partial builds, T8-T10 cover lensing, types and documents, T11-T15 change line support, foreground or prior art, T16 tests closure, T17 tests joint decisions, T18 tests receipts and T19 exercises numerical, typing and prose boundaries. I counted **81 consecutive case IDs and 54 distinct nonempty diagnostic strings** in the CLI suite. The observer separately recorded all 81 numbered case directories in each job. V 5338-5352 and 5593-5598 require exit 2, empty stdout, `VERIFY_FAIL:` and the stage-specific substring on stderr. The attribution is by substring, so different cases can legitimately share one diagnostic. V reports the aggregate only after all cases succeed.

## 4. Level 2. Interpreting a recovered CDS result

### 4.1 Independent oracle and R10 section 5.3

**R10 sections 8.1.1 and 8.1.2 are closed.** [DALI 1.1 section 4.4](https://www.ivoa.net/documents/DALI/20170517/REC-DALI-1.1.html) assigns the pre-table status to the primary results resource and describes subsequent overflow and error status. [VOTable 1.3, Resource declaration](https://www.ivoa.net/documents/VOTable/20130920/REC-VOTable-1.3-20130920.html) defaults an omitted resource type to `results`. An untyped second resource cannot be presumed to be metadata.

For an independent check I compiled the [VOTable 1.3 XSD distributed with Astropy](https://raw.githubusercontent.com/astropy/astropy/main/astropy/io/votable/data/VOTable.v1.3.xsd) as data in .NET, with DTD processing prohibited and external resolution off. The schema digest was `54487928513288af7257b25117ef17ccfbd08540ddd931e8c8e146132789dfb7`. The type default is on line 534. The validating reader supplied `results` with `IsDefault = true` for every omitted sibling. All 20 primary-grid documents and the additional split example were schema-valid. Mixed-case `Results` failed schema enumeration.

The program logic at R 397-554 and V 943-1100 is sufficient for the stated selection rule on a parsed document. Every RESOURCE must be a direct child of the root. The programs classify each such element by its decoded unqualified type. Only literal `results` increments the count and only literal `meta` is otherwise admitted. A missing, unknown or case-variant value fails immediately. Exactly one primary must remain. Every INFO has its literal name and value checked, has zero element children and must be in an allowed location. Only an INFO in that primary before any table can set the initial success flag. A second primary table fails. This excludes a borrowed status, and a later ERROR or OVERFLOW cannot be hidden behind the first OK.

This is a restricted grammar for stored summaries. It permits a status-only primary under the at-most-one rule and a separate standalone INFO shorthand. It also permits an unqualified form. It does not purport to validate all VOTable content, prove that a remote query executed, or implement arbitrary DAL responses. A plain row count describes a response. The structured hit fields supply the target-match evidence.

### 4.2 Grid and witnesses

I constructed the primary resource `P` by substituting the following status `I` and table `T` for the two symbols in `IT`, without intervening spaces or line breaks.

```text
I = <INFO name="QUERY_STATUS" value="OK"/>
T = <TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>
P = <RESOURCE type="results">IT</RESOURCE>
```

I enclosed the two resources in `<VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">...</VOTABLE>` and prefixed `HTTP 200 `. I used the R10 section 5.3 structured zero record, preserving the original policy note and every unrelated record. Both endpoints supplied integer 200, null error, literal OK and integer zero hits for these zero tests. The record claimed `REACHABLE_ZERO_HITS`, refresh false and negative evidence true. I put the test document in `simbad_cds` and then in `vizier_cds_and_mirrors` with `HTTP 200, no errors` in the other field. For each trial I compared the complete R and V return objects by sorted JSON serialization to distinguish Booleans, numbers and nulls. Counts below are endpoint trials per program.

| Sibling, before and after P | Contents | Documents | Effective results | R | V |
|---|---|---:|---:|---|---|
| Explicit `type="results"` | empty, I, T, IT | 8 | 2 | 16/16 reject | 16/16 reject |
| No type attribute | empty, I, T, IT | 8 | 2 | 16/16 reject | 16/16 reject |
| Explicit `type="meta"` | empty, I | 4 | 1 | 8/8 accept | 8/8 accept |
| Core grid | | **20** | | **40/40 correct** | **40/40 correct** |

The separate empty mixed-case `type="Results"` sibling after P was rejected **2/2**. Expanding it to the full eight-document grid gave **16/16** rejections. Eleven other invalid type spellings, four contents, two orders and both endpoints gave 176/176 refusals. The single-table split also failed 2/2.

I extracted C76, C80 and C81 from the CLI syntax tree and compared them directly to my generated strings. C80 is C76 with only the second ` type="results"` removed. C81 also removes the first table. Its only table and only status are now in different effective results. The exact two resource bodies of C81 are

```xml
<RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE>
<RESOURCE><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE>
```

V 5589-5590 includes both CLI cases and expects `cds_status_or_structured_evidence_invalid`. Those cases keep stale products with a test digest, so both need to refuse the old clearance. A newly generated truthful downgrade should instead pass document validation.

### 4.3 Literal tokens, status order and positive counts

| Additional independent test | Outcome in each evaluator |
|---|---|
| 90 negative and 20 positive text examples, each on both endpoints | 180/180 rejected and 40/40 accepted as predicted |
| Every length 0 through 5 sequence of initial or subsequent OK, ERROR, OVERFLOW and TABLE in one primary | 2,730/2,730 expected, 30 accepted |
| HTTP codes 100-599 under HTTP, HTTP/1.1 and HTTP/2 on both endpoints | 3,000/3,000 expected, only 200 cleared |
| Two clauses drawn from six forms, three separators and two endpoints | 216/216 expected, no duplicate row or status clauses |
| Every nonempty subset missing from eight mandatory endpoint keys | 255/255 invalid |
| Insert one of 12 endpoint fields in a legacy outage | 12/12 invalid, both positive insertions retained |
| Cross text location, hit location, zero or hit label and 112 recovery examples | 896/896 retained the structured hit and required review |

The literal tests included the successful trailing OK, standalone INFO, XML declaration, legal whitespace and `O&#75;` or `O&#x4b;` decoded to OK. A space added to OK, case conversion, U+00A0, long s in QUERY_STATUS, a child in the shorthand, a namespace-shadowed value, encoded OVERFLOW, metadata-only status, late-only status and INFO under FIELD failed. The plain branch rejects non-ASCII digits, duplicate row or status clauses, extra prose and markup fragments. The XML checks follow the restricted policy after [XML 1.0 decoding and whitespace handling](https://www.w3.org/TR/xml/#AVNormalize).

I separately crossed the actual outage label, recovered zero and prior-art hit with 200, 401, 404 and 503 and all four refresh and negative-evidence Boolean pairs. Both programs agreed with **48/48 CDS and 48/48 ADS** expectations. Four CDS and three ADS combinations were valid. A valid hit still requires review. In my first test harness I expected only the generic diagnostic for a mixed legacy outage. Both programs correctly also record `cds_mixed_outage_and_structured_endpoint_fields` while counting one failed check. I corrected that expectation for this branch and reran the entire receipt suite. The single-diagnostic assertion for ambiguous recovered zeros was unchanged.

### 4.4 Propagation into actual products

I performed **21 separate receipt regenerations**. In each disposable copy I changed only the CDS evidence and refreshed the affected sibling information in the acquisition index. Offline provenance passed. The release pin and V's document check on the stale clearance both refused every alteration, the latter with the Gate V0 summary diagnostic. I removed the nine generated products and any prior partial marker, checked the 15 retained files and called R's main with fresh arguments. I checked empty captured stderr, product sets, twin verdict bytes, the full gate summary, grade, code and gate vector, agreement of both report builders and V with real report and CSV paths.

| Synthetic CDS input | Runs | Failed checks | Hits | Refresh CDS | G7 | Result |
|---|---:|---:|---:|---|---|---|
| C80 on both endpoints separately | 2 | 1 | 0 | true | false | 6/7, disclosure review |
| C81 on both endpoints separately | 2 | 1 | 0 | true | false | 6/7, disclosure review |
| C76, reversed C80 and mixed-case sibling, each on both endpoints | 6 | 1 | 0 | true | false | 6/7, disclosure review |
| Explicit meta before or after, valid trailing OK and standalone INFO, each on both endpoints | 8 | 0 | 0 | false | true | 7/7, candidate |
| C80 with a hit on the other endpoint or C81 with a hit on the same endpoint | 2 | 1 | 1 | true | false | 6/7, prior-art review |
| Consistent positive receipt | 1 | 0 | 1 | true | false | 6/7, prior-art review |

All **21/21** updated documents passed V for the actual decision. The ten rejected zero claims produced `receipts_valid = false`, `simbad_vizier_status = UNKNOWN`, `INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN` and **B . E1 . [OBJ]**, `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED`. The eight successful synthetic zeros produced `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH` with **A . E2 . [OBJ]**. The three hit experiments took `PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW` with the same B disclosure code. R 1220-1304 retains the structured hit independently of validity and R 1356 gives it priority. R 2908-2915 requires valid receipts and zero hits for G7. The hit count here counts the affected CDS check.

Eighteen experiments used `--no-plots` and wrote five products plus a partial marker with no figures present. The other three tested the full path with all figures, a local test manifest, hygiene and document validation. Their locally computed digests identify experiments only.

| Full VizieR experiment | G7 | SHA-256 of local test manifest |
|---|---|---|
| C80 | false | `27cd637e9d224436e8539fcd106b7a1b1238fd1043bdd1c6293d0903e56fb821` |
| C81 | false | `5a2aac8a24ff2f41f339da6bb329af2641053ffb06dfda3769c751505a598b38` |
| Explicit meta with OK before P | true | `87819f69d5de35105e250fda2223c5af42395196a3055e6c5550c4fddc2e9a0b` |

The ten rejected zero cases share verdict SHA-256 `07ec99d403d049e37d0be485073419080e8f77385f1be5d427efc67d4eedd329` and science report SHA-256 `1e924cebd3dccdcdaefb13e61281e080d8fb55b538cdb6374bbd15c4b5876504`. The eight valid zero cases instead share verdict `ac3fb9daf14059c2931f40efaf41863e220eb6944f78691d69c803d2573db3ac` and report `998246e431f29d638c31b274ca9b88c6aa0cf40d06cbf248837eb4bb2a3eed63`. This distinguishes the repaired R11 decisions from the R10 false clearance.

## 5. Level 2. Numerical and document policy

### 5.1 Medians

**Pass.** On the six sky and six local galaxy records V 3176-3197 tests `min_snr_raw <= median_snr_raw <= max_snr_raw` and separately `abs(median_snr - round(median_snr_raw, 3)) <= 1e-12`. All 12 frozen pairs matched. I independently tried missing values, Booleans, numeric strings, a unit increment and -123 in each member of each pair. V refused all 120. Perturbations of either sign at `5e-13` passed and at `1.05e-12` failed, 48/48 expected.

All 24 exact endpoints passed with recomputed displays. All 24 next floats outward failed. In 13 valid endpoint cases the rounded display fell outside the unrounded interval. For example, 2.320938867273128 rounds to 2.321. Testing the display against the raw bounds would cause false refusals.

### 5.2 The 38 fields and the R10 exceptions

**R10 sections 6.2 and 8.1.3 are closed.** At V 3199-3206 both galaxy MAD comparisons now permit finite zero. V 484-493 checks the display floor independently of absolute error. The sky, galaxy, plate and dead-fiber checks are at V 3176-3243 and 3291-3309. R 2570-2600 and V 3208-3230 use divisors `max(1.0, raw)` for the applicable MAD or clipped standard deviation. Raw measurements are retained. The dead-fiber quotient has its own null rule.

I enumerated the fields from the actual records. Every original raw value is positive and every display agrees at three decimals. The last two columns count rows passing with display zero.

| Record | Statistic, paired with its raw member | Rows | Raw zero | Small positive raw |
|---|---|---:|---:|---:|
| `desi_sky_fibers` | `mad_sigma` | 6 | 6 | 6 |
| `desi_local_galaxies` | `mad_sigma` | 6 | 6 | 6 |
| `desi_local_galaxies` | `direct_mad_sigma` | 6 | 6 | 6 |
| `desi_local_galaxies` | `clipped_std` | 6 | 6 | 6 |
| `desi_local_galaxies` | `unclipped_std` | 6 | 6 | 6 |
| `sdss_plate_9358` | `sky_mad_sigma` | 2 | 2 | 2 |
| `sdss_plate_9358` | `gal_mad_sigma` | 2 | 2 | 2 |
| `fiber_745_unweighted_core_diagnostic` | `bg_mad` | 4 | 4 | 4 |
| Total | | **38** | **38** | **38** |

I scaled the r and z sky fluxes, galaxy fluxes and FastSpecFit continua, the plate z sky and galaxy fluxes and galaxy model, and the 745 fluxes by `1e-5`. I preserved weights and masks, refreshed the scratch sibling hashes and regenerated the documents. All 38 raw values were strictly between zero and 0.0005. All 38 displayed as zero. Thus I could vary one raw and display pair at a time without accidentally changing an empirical divisor. I recomputed the 745 ratio or set both ratio fields to null as required. I wrote the metrics, twin verdicts, CSV and report, checked agreement of the two report builders and ran V on the written records with `root_dir`.

| Display tested | Expected | Raw exactly 0 | Raw small positive |
|---|---|---:|---:|
| `0.0` | Accept | 38/38 | 38/38 |
| `+5e-13` | Accept | 38/38 | 38/38 |
| `+1e-12` | Accept | 38/38 | 38/38 |
| `-5e-324`, the first negative binary64 value | Reject | 38/38 | 38/38 |
| `-5e-13` | Reject | 38/38 | 38/38 |
| `-1e-12` | Reject | 38/38 | 38/38 |
| `nextafter(1e-12, 1.0) = 1.0000000000000002e-12` | Reject | 38/38 | 38/38 |

That is **532/532**, with 228 accepts and 304 refusals. The positive raw column isolates the independent sign test. I separately refused 684 isolated adverse substitutions across the raw and display fields, including Booleans, strings, nulls and nonfinite numbers. V's T19n uses two raw states and five displays for each field. My grid also tests `+5e-13` and `-1e-12` and binds the written report and CSV.

### 5.3 Measurements generated from altered arrays

I restored the frozen inputs before each trial, modified both DESI arms, and regenerated the products using R. For the first three trials the only changed archive was `desi_local_galaxy_controls.npz`. The zero-pair counts come directly from generated metrics.

| Array experiment | Zero raw and display pairs | R | V document policy |
|---|---|---|---|
| Set galaxy flux equal to FS continuum | 6 subtracted MADs and 12 standard deviations | 7/7 | Pass |
| Set galaxy flux to zero, retain FS continuum | 6 direct MADs | 7/7 | Pass |
| Set both galaxy arrays to zero | All 24 galaxy pairs | 7/7 | Pass, including full rebuild with figures |
| Also zero sky, plate z controls and 745 diagnostic flux | All 38 pairs | 7/7 | Pass |
| Apply small scaling as in section 5.2 | All 38 raw values positive, all 38 displays zero | 7/7 | Pass |

For all six galaxy rows I checked the actual raw quotients for RR/FS, FS/FS, direct/direct and clipped-standard-deviation scaling, their displayed values and the stored scale factor. With both arrays zero, each divisor is exactly 1.0. All **30/30** independent changes of 0.01 to these derived raw fields were rejected. With all control arrays flat, the four 745 ratios were null, the report displayed `N/A (zero background MAD)`, and all four numeric-zero substitutions failed.

The full galaxy-zero test manifest digest was `c3c007d57a9db759ad20984d3e4793be2afc3a6069aee4c631826a0f3585c8f4`. The original pin rejected these altered data. A flat comparison sample has little scientific value. These tests establish that the arithmetic and serialization agree at zero. They add no evidence for the object.

### 5.4 Strict JSON, master fields and arrays

R 332, 1612 and 1722 and V 429, 720 and 3679 separate ingestion, master validation and hygiene. On each of the three mandatory frozen JSON inputs I introduced 16 defects including nonfinite constants, exponent overflow, integers outside both bounds, leading zero, trailing comma, unquoted name, duplicate after decoding and the two forbidden dashes as literals, escaped values or escaped keys. Both parsers, R's frozen-input path and V's hygiene path refused **48/48**. The project cap is `abs(integer) <= 10^12`. The DESI ID is a string.

I replaced the 213 numeric master leaves individually with false and their textual representations. R and V agreed on **426/426**. The 352 changes in validated fields failed, including all six WCS coefficients for each cutout. The 74 allowed changes were under `objid` (38), `shape` (24), `cmodelmag_ugriz` (10) and `sn_median_all` (2). The pin protects those auxiliary fields. Three warning or status integers also rejected false, float zero, string zero, NumPy time delta, date and scalar array, 18/18. The catalog Dn4000 accepted 0.5 and 5, refused their immediate outer neighbors and 30.

A separate ZIP and NPY header inspection counted 102 uniquely named entries within the six archives, 8,439,028 uncompressed bytes. I checked the native descriptors and lengths before NumPy conversion. The four r and z 745/747 status arrays are signed 32-bit integers of shape `(14,)`. I then changed one native integer member at a time to float64 filled with 512.75, Boolean false or NumPy time deltas. R 1754-1772 rejected **81/81 at the integer dtype check**.

| Archive | NPY members | Integer members | Rejections |
|---|---:|---:|---:|
| DESI cframes | 30 | 12 | 36 |
| DESI target coadd | 18 | 4 | 12 |
| DESI local galaxies | 13 | 3 | 9 |
| DESI sky | 7 | 1 | 3 |
| SDSS target and controls | 30 | 7 | 21 |
| Imaging | 4 | 0 | 0 |
| Total | 102 | **27** | **81** |

For each status vector I substituted `(1,)`, `(13,)`, `(15,)`, `(14,1)` and `(1,14)`. All 20 failed at the shape check. A wrong final status on each vector and positive, infinite or NaN weights in either 745 arm failed 10/10 hardware checks. Standalone V document validation checks the serialized diagnostics. R validates the NPZ representation in the cold builds.

### 5.5 Bibliographic identities, decisions and printed inequalities

Against a calendar oracle I compared all 10,000 YYMM strings in each of three ASCII identifier shapes with positive sequence one. Both programs agreed on all 30,000, accepting 189 legacy months from 9107 through 0703 across the century boundary, 93 four-digit months from 0704 through 1412 and 1,020 five-digit months from 1501 through 9912. Seven allowed IDs and 12 invalid ones also went through both full evaluators, including version zero, invalid months, wrong widths, zero sequence, Unicode digits and trailing LF. This tests the chosen syntax against [arXiv's identifier eras](https://info.arxiv.org/help/arxiv_identifier.html). Assignment of an ID to a real paper is a separate matter. I also deleted, appended or duplicated each of 34 VAC, Zenodo, paper and API roles individually. All 102 prevented clean clearance.

I independently specified the following priority order for the 13 Boolean inputs to R 1814 and V 1950. I checked the complete returned tuple for every input combination. The constrained subset additionally makes method agreement imply peak presence and defines G2 as the conjunction of method agreement, separation, A companions, a B companion and the doublet veto. These logical constraints do not model population frequencies.

| First applicable outcome | Grade | All | Constrained |
|---|---|---:|---:|
| `NO_DUAL_BACKGROUND_EMISSION_DETECTED` | C . E1 . [NULL] | 4,096 | 1,024 |
| `FOREGROUND_QUALITY_INDETERMINATE` | C . E1 . [OBJ] | 2,048 | 1,024 |
| `REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE` | B . E1 . [OBJ] | 8 | 8 |
| `AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION` | B . E1 . [OBJ] | 1,016 | 984 |
| `UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED` | B . E1 . [OBJ] | 960 | 30 |
| `DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED` | B . E1 . [OBJ] | 32 | 1 |
| `CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT` | A . E2 . [OBJ] | 32 | 1 |
| Total, both implementations correct | | **8,192** | **3,072** |

The repeated-unidentified branch requires isolated B-companion failure within the identification conditions plus recurrence and SDSS support. Other identification failures are ambiguous. Given identification, failure of G3, G4, G5 or G6 takes precedence over disclosure. This exhausts the Boolean function only. Its inputs still require empirical tests.

* V refused 136 changes to the 45-key summary, 18 individual verdict-key deletions and 21 gate alterations across the verdict, metrics and both together, with counts adjusted. It refused a missing CSV, every one of 117 individual header or cell edits and 73 report changes. The document check compares canonical source and rendered HTML with one h1, seven h2 and five visible tables. Python-Markdown was available. The optional cmarkgfm renderer was absent.
* I exercised 15 upper values with 1,000 successive lower binary64 neighbors each, testing a pair and both orders of two controls below one target. All 45,000 R and V results agreed and preserved strict ordering when re-read as decimal and binary64 numbers. One written report kept 6.994955867657043 below 6.994955867657044 and both 3.946940305378817 controls below 3.946940305378818.
* I checked 160,000 formatter outcomes around 0.25, 2.5, 3, 5 and 3000 including signs and both display precisions at 5. Twelve written 747 cases over the two lines and both signs switched G5 and the phrase `reaching or exceeding` at absolute 2.5, with equality failing. Three B direct/direct trials switched the `at least 5s` claim at 5, with equality passing. These are finite floating-point tests.

## 6. Documentation and scope of the build tests

**R10 sections 6.3 and 8.1.4 are closed.** I read each statement in its document and checked it against the implementation. Line numbers refer to the unwrapped UTF-8 files.

| Document | Recovered CDS grammar | Raw median interval, display tolerance, 38 raw and display domains, divisor floor | T18 six partial builds versus two full builds per invocation |
|---|---:|---:|---:|
| [README](bundle_p2_j0814_triple_z_v11/README.md) | 41 | 41 | 47 |
| [Red-team audit](bundle_p2_j0814_triple_z_v11/RED_TEAM_AUDIT.md) | 35 | 37 | 38 |
| [Gate V0](bundle_p2_j0814_triple_z_v11/GATE_V0_REPORT.md) | 77 | 78 | 79 |

All three state that the median interval applies to the raw value. A rounded endpoint may fall outside that interval. They specify round to three decimals with absolute tolerance `1e-12`, finite raw MAD and standard deviation at least zero including both galaxy MADs, a separate nonnegative display requirement and the empirical divisor floor of one.

V 4672-4710 exercises both endpoints and structured hits. The six T18 VizieR substitutions at V 4711-4744 cover a namespace conflict, plain text claiming one match, OK only in metadata, a long s in the decoded status name, C80 and C81. At R 4201-4243, each invocation of R with `--no-plots` writes five products (the verdict pair, metrics, CSV and science report) and `.partial_build.json`. That path skips the four PNGs. Existing figures in a copied directory are no evidence of a rebuild. The separate loop at V 5646 invokes two full wipes with all four figures regenerated each time. This gives **12 T18 document regenerations and four full cold builds** across the two outer jobs. Other counterfactuals and my independent mutations are outside these counts.

## 7. Scientific assessment

### 7.1 What is frozen about priority

The [search receipts](bundle_p2_j0814_triple_z_v11/data/gate_v0_live_receipts.json) are dated `2026-12-27T16:42:24Z`. I recover `UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`. The 15 arcsec checks report zero positional hits in 2,176, 4,110, 1,551 and 144 rows, totaling **7,981 before deduplication**. The first two VACs also tested the DESI ID. The SDSS catalogs appropriately leave that count null. The 4,089-row Zenodo file and the single-fiber VAC have the same nearest separation and overlapping scope. Treating them as independent searches would overstate the evidence.

Three Zenodo archives, nine paper scans, NED, bibliographic queries, 11 inspected OpenAlex short-name hits, the SkyDex index and 43,476 blob paths represent different levels of coverage. A path or substring scan can miss a cross-identification. NED already lists the foreground. The Euclid Q1 cone returned zero rows and cannot establish the sky footprint or absence of archival imaging. The frozen CDS outage and unauthenticated ADS 401 contribute no negative evidence. Zero failed checks for the permitted outage pair leaves **both refresh flags true**. An assertion of a successful recovery with contradictory evidence receives different treatment under section 4.

A [DESI single-fiber search](https://arxiv.org/abs/2512.04275) selected candidates via projected emission in foreground spectra. That technique motivates follow-up here. Independent priority clearance and resolved evidence for lensing remain separate questions.

### 7.2 Foreground and emission-line fits

I read the six archives with `allow_pickle=False` in a separate program importing neither R nor V. I computed the following estimates before opening the saved metrics for comparison. For each emission feature I masked flagged samples where a mask was provided, required positive finite inverse variance and finite flux, and used a half-window of 24 Angstrom with at least nine good samples. I multiplied by the square root of the weight, projected out a local linear continuum by QR and normalized the remaining integrated-flux template. Its inner product with the weighted data gives signed S/N. The reciprocal of its pre-normalization norm gives the flux error. This avoids solving R's normal equations. Errors assume diagonal pixel noise.

The foreground redshifts are 0.64871987 (DESI) and 0.64902973 (SDSS), differing by 0.00018794 after division by `1 + z_fg`. Redrock delta chi-square is 1607.05. Redshift warnings and DESI coadd status are zero. With inverse-variance weighted means in flux per unit frequency over rest 4000-4100 and 3850-3950 Angstrom I obtain narrow 4000 Angstrom breaks of **1.74965 +/- 0.04121** and **1.94309 +/- 0.14470**. DESI Ca K, Ca H and G-band absorption have signed S/N of -4.79, -8.24 and -5.65. This supports a passive foreground and passes G1. The separate catalog break is 1.75942.

I tested `z_A = 0.7697766241` and `z_B = 0.7960820680` at velocity widths 20 and 49 km/s. Instrumental sigma was 1 Angstrom for DESI and the local median dispersion in pixels times the wavelength step for eBOSS. I combined instrumental and velocity widths in quadrature. I used equal flux in the [O II] 3727.092 and 3729.875 components. The quantity `c ln[(1+z_B)/(1+z_A)] = 4423.236 km/s` expresses spectral spacing. It does not imply a bound pair.

| Trial feature | Vacuum Angstrom | DESI RR flux +/- error | RR S/N | FS S/N | Direct S/N | eBOSS S/N |
|---|---:|---|---:|---:|---:|---:|
| A [O II] | 6598.58 | 2.387 +/- 0.268 | 8.91 | 8.85 | 9.15 | 1.20 |
| A Hbeta | 8605.86 | 0.527 +/- 0.126 | 4.17 | 4.28 | 5.04 | 0.79 |
| A [O III] 4959 | 8778.61 | 1.213 +/- 0.437 | 2.78 | 2.95 | 2.60 | unusable |
| A [O III] 5007 | 8863.47 | 1.201 +/- 0.148 | 8.13 | 8.18 | 8.08 | 1.27 |
| B [O II] | 6696.66 | 1.084 +/- 0.295 | 3.68 | 4.16 | 4.01 | 2.12 |
| B Hbeta | 8733.78 | 0.528 +/- 0.159 | 3.31 | 2.85 | 2.28 | 0.69 |
| B [O III] 4959 | 8909.10 | 0.263 +/- 0.179 | 1.47 | 1.72 | 0.89 | 1.64 |
| B [O III] 5007 | 8995.21 | 1.332 +/- 0.190 | 6.99 | 6.94 | 6.63 | 3.95 |

RR and FS subtract the Redrock and FastSpecFit models respectively. Direct fits the local continuum on the observed flux. The three share photons. Flux units are `10^-17 erg s^-1 cm^-2`. I matched **93/93** finite raw flux, error and S/N entries to within `3.87e-13` and all three unavailable eBOSS A 4959 entries.

For the 5007 minus 2.98 times 4959 flux test I get -1.84 and +0.97 standard errors. At A 4959 the core to annulus inverse-variance ratio is 0.12248, below the 0.25 cutoff. Excluding that line from positive evidence and from the veto is appropriate. At B 4959 it is 0.91992 and the veto passes. Neither weak member establishes its doublet. G2 passes the specified test of both strong peaks in RR and direct fits, separation, the two A companions, at least one B companion and the applicable vetoes. A secure identification of every companion would require more.

### 7.3 Persistence, comparison spectra and null tests

The 14 exposure IDs and observing groups on fiber 746 agree with the metadata. MJD and the UTC start strings agree within 0.397 ms. Exposure times sum to 14,226.945 s, versus 14,226.905 s in the coadd record. The 0.040 s difference is immaterial to the result. I summed the valid inverse weights per wavelength and subtracted the interpolated foreground model on the target stacks.

| DESI NIGHT | N | A 5007 S/N | B 5007 S/N | A / B S/N leaving out the whole group | Rival blue / red S/N in the group |
|---|---:|---:|---:|---|---|
| 20210208 | 1 | 3.19 | 2.83 | 7.53 / 6.43 | 0.19 / 3.13 |
| 20210212 | 5 | 4.64 | 3.99 | 6.73 / 5.82 | 1.20 / 4.08 |
| 20210305 | 2 | 3.45 | 2.61 | 7.52 / 6.55 | 3.06 / 2.86 |
| 20210306 | 2 | 3.11 | 3.42 | 7.61 / 6.11 | 1.67 / 3.60 |
| 20210309 | 4 | 4.27 | 2.90 | 6.99 / 6.38 | 2.90 / 3.21 |

**G3 passes.** Both peaks have positive amplitudes in 14/14 exposures. Minimum leave-one-exposure-out S/N is 7.53237 and 6.35613. The February and March splits give 5.546 and 5.975 for A and 4.813 and 5.109 for B. B Hbeta falls from 3.68 to 0.83 and B [O II] from 3.32 to 1.85. The coadd and the leave-out tests overlap. The last column uses the fixed rival geometry described below.

**G4 passes specifically at the B wavelength.** eBOSS gives 4.751 +/- 1.204 versus DESI 1.332 +/- 0.190, a ratio of 3.566 and a difference of 2.805 standard errors for independent random errors. Dropping 8994.976 Angstrom reduces S/N from 3.947 to 2.683. This is the only one of 17 pixel omissions below 3. That pixel contributes 55.56% of the squared norm of the whitened line estimator. The masked blue samples are 8988.766, 8990.834 and 8992.907 Angstrom. The nominal SDSS plug is 0.050 arcsec west and 0.008 south of the catalog position. Aperture size, seeing, actual centering, calibration and subtraction can affect the flux comparison. I leave the discrepancy open.

I recovered **78/78** raw control values to within `3.95e-13`, including the 38 dispersion fields, 12 medians, 24 DESI extrema and four plate maxima. I used 1.4826 times median absolute deviation and sample standard deviations, clipping at 3.5 times the larger of the robust dispersion and 0.5. Sample IDs were distinct within each group. The target was absent and the two plate groups were disjoint.

| Location | Target S/N | Sky maximum | Galaxy maximum | Usable sky / galaxies |
|---|---:|---:|---:|---|
| DESI A 5007 | 8.129 | 2.321 | 2.277 | 62 / 100 |
| DESI B 5007 | 6.995 | 2.809 | 3.870 | 62 / 100 |
| eBOSS B 5007 | 3.947 | 1.656 | 2.837 | 91 of 92 / 156 of 158 |

**G5 passes.** Sky fiber 747 has zero status and S/N 0.656 and 0.368 at the peaks. It already belongs to the sky set. Fiber 745 has status 512 and no positive inverse variance among 7,000 r and 12,250 z pixels. Its unweighted core excesses divided by background MAD are 1.62 and 0.92 at the peaks and 4.39 at A 4959. The 745 side cannot exclude crosstalk quantitatively.

**G6 passes.** Under RR/FS, FS/FS and direct/direct calibration I find 8.13, 8.18 and 8.08 for A 5007, and 6.75, 6.70 and 5.32 for B 5007. B Hbeta drops to 2.75, 2.37 and 1.67. B [O II] gives 3.36, 3.80 and 2.85. Even A Hbeta gives 2.84 under RR/FS. One comparison galaxy reaches 5.36 at B Hbeta. The strong-peak result does not extend to all companions.

I offset both redshifts by the same `k/1000` for every integer with `5 <= abs(k) <= 110`. Of 212 usable shifts, zero reproduced both formal 3/3/5 patterns, one reproduced B alone, and zero passed A plus the looser B companion rule. The maximum weaker 5007 score was 2.890. Excluding offsets within 0.003 of the other plane leaves 200 trials with maximum 2.422 and removes the lone B hit. These are correlated local comparisons after selection. They do not calibrate a survey-wide false-alarm probability.

### 7.4 Can 8995 Angstrom be assigned uniquely?

**The observed peak is robust to exposure removal. Its identification remains provisional.** Single-pixel omissions in DESI give minimum S/N of 6.50 and 5.88 at A and B 5007, 2.99970 at B [O II], and 2.48 at B Hbeta. A Hbeta falls to 2.24 without the 8606.4 Angstrom pixel. As a sensitivity calculation I imposed correlation `0.3^abs(i-j)` on standardized pixel noise while keeping the fitted estimator fixed. Then B 5007, [O II] and Hbeta have S/N 5.30, 2.78 and 2.51. The adopted covariance is illustrative.

| DESI B window half-width, Angstrom | 14 | 18 | 24 | 30 | 36 |
|---|---:|---:|---:|---:|---:|
| Linear continuum S/N | 5.77 | 6.26 | 6.99 | 6.93 | 6.69 |
| Quadratic continuum S/N | 3.90 | 4.54 | 4.90 | 6.11 | 6.64 |

Thus the at-least-five statement is conditional on the specified methods. With the frozen line template the B residual chi-square is **87.27 for 57 degrees of freedom**, compared with **59.05 for 57** at A. For the Hbeta interpretation at z = 0.849845, the predicted [O II] and 5007 windows have S/N -2.40 and 1.61.

I projected out a linear continuum using the same 60 B pixels throughout. I scanned center offsets of -4 to +4 Angstrom at 0.1 steps and velocity sigma of 0 to 160 km/s at 10 steps. For [O II] I tried red-to-blue ratios 0.5, 1 and 1.5. The best single Gaussian has chi-square 81.68 at 8992.61 Angstrom and 140 km/s. The doublet reaches **73.95** at z = 1.411575, 60 km/s and ratio 1.5, at the edge of the ratio grid. Its components land at **8988.16 and 8994.87 Angstrom**.

At that geometry I separately fitted the two amplitudes together with a local line. Their coadd scores are 3.45 and 7.46. The blue score is 0.95 in February, 4.02 in March and 0.08 in eBOSS. The last column of the night table shows the blue support distributed unevenly over the groups. Using the fixed proposed 5007 and fixed coadd-selected doublet templates gives the following chi-squares.

| Data | Proposed 5007 | Rival [O II] |
|---|---:|---:|
| February | 59.21 | 59.98 |
| March | 76.57 | 61.16 |
| eBOSS | 7.75 | 11.22 |

I repeated the shape search on one month and transferred those parameters to the other, refitting only the amplitude and continuum. The free single and doublet scored 77.21 and 67.80 on March using February shapes, versus 65.27 and 65.10 on February using March shapes. The preference is concentrated in March. The selected window, unequal model flexibility, shared discovery data, masks and unknown covariance preclude treating these gains as calibrated odds. The rival survives. Neither transition assignment is established by this window.

### 7.5 Imaging, geometry and the lens claim

For a single singular isothermal sphere in flat LCDM with matter fraction 0.3 I integrated comoving distances by 80-point Gauss-Legendre quadrature. I used `f_s = 1 - chi_l / chi_s` and `theta_E = 4 pi (sigma / c)^2 f_s` in radians. H0 cancels. Using the stellar dispersion 257.33 +/- 20.33 km/s as a mass proxy gives conditional predictions.

| Hypothesis | Efficiency | Radius, arcsec | Error from dispersion alone, arcsec |
|---|---:|---:|---:|
| A | 0.129344 | 0.24701 | 0.03904 |
| B | 0.152143 | 0.29055 | 0.04592 |

These errors share the dispersion. The difference is 0.04354 arcsec, or 0.166 pixel at 0.262 arcsec per pixel. The far-to-near efficiency ratio is 1.17627. The convention in [Sahu et al., equation 7](https://arxiv.org/html/2504.00656v1) gives its reciprocal, 0.85015. Neither is a measured image ratio. The mass profile, external structure and deflection by a possible intermediate galaxy introduce additional uncertainties.

I fitted an axis-aligned Gaussian and constant to each central 20 x 20 pixel cutout. The geometric-mean FWHMs of Legacy g/r/z are 1.260, 1.508 and 1.405 arcsec. The third stored SDSS plane gives 1.248 arcsec. The acquisition URL requests `griz` while the metadata label three planes `gri`. I cannot verify the third band's label against the original FITS header offline. These are convolved galaxy widths. An independent PSF is unavailable. Within 1.5 arcsec the Legacy residual peaks stand 2.42, 3.27 and 2.43 robust scales above the median in a 4 to 12 arcsec annulus. Selection of maxima and galaxy subtraction complicate their interpretation. I find no compelling resolved arc or matching counterimage in [figure 4](bundle_p2_j0814_triple_z_v11/figures/fig4_imaging_lensing_geometry_and_benchmarks.png). The plotted SIS circles are schematic.

For the first two background redshifts in each benchmark I recover far-to-near ratios of 1.388 for [Jackpot J0946+1006](https://arxiv.org/pdf/2104.12790), 1.528 for the [Eye of Horus](https://arxiv.org/abs/1606.09363), 1.060 for [AGEL150745+052256](https://arxiv.org/html/2504.00656v1) and 1.091 for [AGEL035346-170639](https://arxiv.org/html/2509.15012v1). These systems have spatial evidence unavailable for J0814. A source redshift gap of 0.02631 in this candidate establishes no record among confirmed lenses. An unlensed projection remains viable. I retain **zero confirmed lensed planes, E1 for gravitational lensing and `benchmark_beaten = null`**.

### 7.6 Grade, falsifiers and next observation

I assign **A . E2 . [OBJ]** to the candidate pattern. Like the individual quantified phenomena at A in Scale v1.0, this configuration warrants a dedicated observation. The measured wavelengths, recurrence and competing identifications specify the target, aperture comparisons and discriminating spectral windows for another team. The repeated peaks, complementary instrument, controls, explicit rival and internal reproduction support E2 for this precise claim. The grade does not assert three secure systemic redshifts. No shared reference or confirmed rare-lens census changes. Independent external recovery of the same claim would be needed for E3.

The most discriminating follow-up is spatially resolved spectroscopy with explicit sky controls, a measured PSF and matched extractions around 6596-6602, 6694-6700, 8606, 8734, 8779, 8863, 8909 and 8988-8998 Angstrom. Compare the spatial and velocity centroids of the proposed companions. Resolve both predicted rival components and test whether the large eBOSS/DESI flux ratio follows aperture. A coherent higher-redshift doublet with sensitive limits against the B companions would undermine the proposed B assignment. A sky or fiber origin for a principal peak would challenge the candidate itself. For lensing, seek matching multiple images after deflector subtraction in high-resolution data and compare a common lens model, allowing a second deflector, against an unlensed projection. Refresh CDS and authenticated ADS before any priority claim.

## 8. Closing control and limits

I repeated the original inventory and compared all eleven trees with the opening snapshot. **264/264 files** retained their exact paths, file identities, modification times at nanosecond representation, sizes and SHA-256 values. All supplied manifest pins and the required R10 parity passed again. I found zero extra entries, caches, additional hard links or reparse points. Both outer working copies and the four observed cold trees independently matched the release on all 24 paths and bytes.

The largest sampled scratch inventories for the two outer jobs were 23,669,108 and 32,557,842 B. The subsequent probes reused one disposable bundle. All sampled inventories stayed below 100,000,000 B. These are file-length samples, distinct from the continuously tracked Win32 job peaks. All test files were confined to `D:/tmp_astra_j0814_r11/` and removed at closeout. This report is the only durable audit output.

I found no remaining blocker under the stated two-level contract. The Boolean table is exhaustive for its 13 inputs. The parser, file, floating-point, regeneration and scientific tests are bounded by the cases, data and host described here. The release remains a candidate with unresolved line identification, lensing and priority.

VERDICT: ASTRA_CERTIFIED_P2_EUREKA
