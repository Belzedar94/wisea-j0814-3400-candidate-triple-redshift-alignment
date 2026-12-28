# Gate V0+++ Novelty & Prior-Art Clearance Audit: WISEA J081452.91+340029.1 (Rev 11)

**Target:** `WISEA J081452.91+340029.1` / `DESI TARGETID 39632960101548185` / `SDSS eBOSS 9358-57749-0405`
**Coordinates (ICRS):** `RA = 123.7204967303 deg`, `Dec = +34.0080351260 deg` (`08:14:52.92 +34:00:28.93`)
**Live Audit Timestamp:** `2026-12-27T16:42Z` (frozen machine receipts in `data/gate_v0_live_receipts.json`, cleaned in Rev 2 to replace 2 escaped non-ASCII dashes in unrelated literature titles -- specifically Crossref query 0 item 2 and OpenAlex vetted item 6, 0-based -- and align schema fields; unchanged byte-for-byte in Rev 3 through Rev 11)
**Novelty Status:** **`UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS`**

---

## 1. Executive Clearance Verdict

The foreground galaxy (`z = 0.64872`) is a standard cataloged DESI/SDSS/AllWISE source (NED `WISEA J081452.91+340029.1`, `2024AJ....168...58D` DESI EDR), with **zero** prior strong-lens, double-source-plane lens, or multi-redshift designation across every reachable public catalog, official DESI/SDSS FITS value-added catalog, Zenodo lens archive, full-text scanned DESI/Legacy strong-lens arXiv paper, bibliographic API, and SkyDex registry checked live.

**Mandatory Honesty Caveat:** During the live audit window (`2026-12-27T16:20Z` to `16:42Z`), CDS SIMBAD and VizieR mirrors were unreachable (HTTP 404 on Strasbourg SIMBAD endpoints; timeouts on Harvard/NAOJ/CADC mirrors; `vizier.cfa.harvard.edu` returned HTML `VOTable Error: The database is not currently reachable`), and NASA ADS API returned `HTTP 401` (`UNAUTHENTICATED_HTTP_401`) without an authenticated token. Per strict anti-false-zero policy, neither unreachable nor unauthenticated endpoints are counted as negative evidence. Priority clearance remains **open** until a fresh live sweep of CDS SIMBAD/VizieR and authenticated NASA ADS is completed prior to external submission.

---

## 2. Official DESI & SDSS Strong-Lensing FITS VAC Checks (`0 / 7,981` Undeduplicated Rows)

Every official machine-readable FITS value-added catalog was downloaded live and checked by exact spherical angular separation within `15 arcsec` (and by exact `TARGETID` match on DESI catalogs; `TARGETID` is marked `targetid_applicable = false, targetid_matches = null` on the two SDSS FITS VACs because SDSS catalogs do not carry DESI `TARGETID`s):

| Catalog | Rows Checked | Exact TARGETID Hits | Positional Hits (`<= 15"`) | Nearest Entry Separation |
| --- | ---: | ---: | ---: | ---: |
| DESI DR1 Strong-Lensing VAC (`desi-sl-vac-v1.fits`) | `2,176` | `0` | `0` | `3,705.9 arcsec` |
| DESI Single-Fiber Lens Search I (`desi_single_fiber_strong_lens_vac.fits`) | `4,110` | `0` | `0` | `4,662.1 arcsec` |
| SDSS eBOSS SILO Detections (`silo_eboss_detections-1.0.1.fits`) | `1,551` | `N/A (null)` | `0` | `11,315.3 arcsec` |
| SDSS eBOSS ELG Lens Catalog (`eboss_elg_lens_catalog_v5_13_2.fits`) | `144` | `N/A (null)` | `0` | `35,499.9 arcsec` |

---

## 3. Zenodo Strong-Lensing Archives Scanned Live (`0 / 3` Archives)

| Zenodo Record | Archive / File | Size / Rows | Hits (`081452`, `123.7204/5`, `TARGETID`) |
| --- | --- | --- | ---: |
| `zenodo:20616755` | `desi_single_fiber_strong_lens_vac_unique.fits` | `4,089` rows | `0` (TARGETID + cone; min sep `4,662.1 arcsec`) |
| `zenodo:20601415` | `storfer_2025_lens_candidates_UNIONS.csv` | `1,347` lines | `0` (coordinate/name substring scan only; no TARGETID column) |
| `zenodo:14788014` | `Lens-Foundry-I.zip` (DESI Strong Lens Foundry I) | `15.9 MB` (`2` text catalogs) | `0` |

---

## 4. Direct Full-Text / Source-Tarball Scans of 9 DESI & Legacy Strong-Lens Papers (`0 / 9`)

The complete arXiv e-print source tarballs or full PDFs of all 9 principal DESI/Legacy strong-lensing papers were downloaded live and scanned directly for `081452`, `0814+3400`, `123.7204`/`123.7205`, and `39632960101548185`:

| arXiv ID | Paper / Survey | Format Scanned | Matches |
| --- | --- | --- | ---: |
| `1906.00970` | Huang et al. (2020) DESI Legacy Imaging Lenses | Source tarball (`14` files) | `0` |
| `2005.04730` | Huang et al. (2021) Legacy Survey Strong Lenses | Source tarball (`15` files) | `0` |
| `2110.00023` | Stein et al. (2022) Self-Supervised Legacy Lenses | Source tarball (`5` files) | `0` |
| `2206.02764` | Storfer et al. (2024) Legacy Survey Strong Lenses | Full PDF text (`11` pages) | `0` |
| `2508.20087` | Inchausti et al. (2025) Legacy DR10 Strong Lenses | Source tarball (`17` files) | `0` |
| `2509.16033` | DESI DR1 Pair-wise Spectroscopic Lens Search | Source tarball (`3` files) | `0` |
| `2509.18089` | DESI Strong Lens Foundry II | Source tarball (`19` files) | `0` |
| `2512.04275` | Karp et al. (2025) DESI Spectroscopic Lens Search | Full PDF text (`25` pages) | `0` |
| `2611.07524` | HSC + DESI Strong Lens Search II | Source tarball (`5` files) | `0` |

---

## 5. Bibliographic, NED, SkyDex & Space-Imaging Live Checks

| Registry / Endpoint | HTTP / Live Status | Outcome |
| --- | --- | --- |
| NASA/IPAC NED ObjectLookup | `HTTP 200` | `WISEA J081452.91+340029.1`, type `G`, `z = 0.648711 +/- 6.998e-5` (`2024AJ....168...58D` DESI EDR). Zero lens or triple-z label. |
| arXiv API | `HTTP 200` | `0` direct matches on identifier, `TARGETID`, or coordinates. |
| Crossref API | `HTTP 200` | `0` target matches across WISEA name, `TARGETID`, and `J0814+3400` queries (generic top items inspected and unrelated). |
| OpenAlex API | `HTTP 200` | `0` matches for WISEA name or `TARGETID`. All `11` string hits for `J0814+3400` were individually inspected and recorded in `openalex_j0814_3400_all11_vetted_unrelated` as unrelated (pulsars, quasars, AGN at different coordinates). |
| DataCite & Zenodo APIs | `HTTP 200` | `0` matches across WISEA name, `TARGETID`, and `J0814+3400`. |
| SkyDex (`skydex.org/llms.txt` + GitHub `macrogrants/skydex`) | `HTTP 200` | `0` target matches across `llms.txt` (`20` keyword-matched URLs = `10` paired HTML/Markdown finding pages covering lenses, asteroids, and stellar triples) and a path-name inventory of `43,476` repository blobs (`17` blob paths containing `0814` belong to `2` unrelated objects: `Roman J222814.2-081432` and `UCAC4 237-008148`; file contents of unrelated paths were not bulk-downloaded). |
| ESA Euclid Q1 MER TAP (`15 arcsec`) | `HTTP 200` | `0` catalog rows within `15 arcsec` (catalog cone query only; does not independently certify sky footprint; no high-resolution HST/JWST/Euclid space image is verified in this bundle, and a footprint/exposure audit remains outstanding). |
| CDS SIMBAD & VizieR Mirrors | **`UNREACHABLE_AT_AUDIT_UTC`** | Strasbourg HTTP 404; Harvard/NAOJ/CADC timeouts and `VOTable Error: database not currently reachable`. **Must be refreshed before external submission.** |
| NASA ADS API | **`UNAUTHENTICATED_HTTP_401`** | Unauthenticated token rejected (`HTTP 401`, `counted_as_negative_evidence = false`, `refresh_required = true`); **must be refreshed before external submission.** |

---

## 6. Offline Receipt & Verification Policy Scope (Rev 11)

- **Recovered-CDS IVOA DALI 1.1 / VOTable 1.3 Grammar:** Both `reproduce_all.py` and `verify_offline.py` enforce identical recovered-CDS validation: a pure legacy outage (zero of the 12 structured endpoint keys) remains pending without negative evidence, whereas a recovered `<VOTABLE>` requires a unique explicit direct-child `<RESOURCE type="results">` with an initial direct-child literal `<INFO name="QUERY_STATUS" value="OK"/>` strictly before its primary `<TABLE>` (`<= 1` table), requires every additional direct-child `<RESOURCE>` to declare literal `type="meta"` explicitly (rejecting omitted `type` under VOTable 1.3 default `results`, mixed-case `type="Results"`, or unknown types), compares decoded `<INFO>` tokens literally without `.strip()`/`.upper()` promotion across every `<INFO>` in the document, isolates standalone `<INFO/>` shorthand to zero children, and restricts plain-text HTTP 200 summaries to an ASCII allowlist with at most one row-count clause and one `QUERY_STATUS` clause. Structured hits (`>= 1`) always trigger prior-art review.
- **Control-Statistic Bounds & Unified Zero Domain:** In `verify_offline.py`, raw `median_snr_raw` is bounded within `[min_snr_raw, max_snr_raw]` on all 6 DESI sky and 6 DESI galaxy records while displayed `median_snr` is matched to `round(median_snr_raw, 3)` within absolute tolerance `1e-12` (so ordinary 3-decimal rounding at extreme endpoints may sit outside the unrounded raw interval). All 38 raw MAD and standard-deviation statistics (DESI sky `mad_sigma_raw`, DESI local galaxy `mad_sigma_raw`/`direct_mad_sigma_raw`/`clipped_std_raw`/`unclipped_std_raw`, SDSS `sky_mad_sigma_raw`/`gal_mad_sigma_raw`, and Fiber 745 `bg_mad_raw`) accept finite values `>= 0.0` while `reproduce_all.py` floors empirical scale divisors at `1.0` (`max(1.0, raw_mad)`) and preserves derived-field consistency; all 38 displayed MAD/std statistics are both matched to `round(raw, 3)` within absolute `1e-12` and independently constrained `>= 0.0` (rejecting negative displays such as `-5e-13` or `-5e-324`).
- **Partial vs Full Regeneration Test Scope:** Inside `verify_offline.py --all`, counterfactual `T18` executes `6` `--no-plots` document regenerations (producing 5 text/JSON/CSV files plus the partial-build marker without rebuilding the 4 PNG figures) to test rejected CDS recoveries end to end, explicitly separate from the `2` full cold builds (rebuilding all 9 generated products including all 4 figures and asserting `24/24` byte closure) executed per `--all` run alongside `T1`-`T19` and `81` stage-attributed CLI negative verification controls (`C1`-`C81`).
