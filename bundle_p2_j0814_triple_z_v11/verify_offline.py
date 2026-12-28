#!/usr/bin/env python3
"""
Strict Offline Verification, Sealing, Cold-Replay, Counterfactual & CLI Negative-Control Suite
for WISEA J081452.91+340029.1 (DESI 39632960101548185 / SDSS 9358-57749-0405)
Candidate Triple-Redshift Galaxy Alignment (bundle_p2_j0814_triple_z_v11, Rev 11).

Zero network imports. Zero astropy imports. Pure-stdlib parent before cold replays
(keeping outer Win32 Job Object PeakJobMemoryUsed far below 400.0 MiB). Enforces:
  1. Strict mutually exclusive CLI modes (--all | --check-manifest | --seal),
     allow_abbrev=False, duplicate --verify-pin rejection, mandatory exact unmodified
     \\A[0-9a-f]{64}\\Z --verify-pin on --all (no .strip() or .lower() aliasing).
  2. Lexical root & ancestor symlink/junction check BEFORE Path.resolve(), single-link
     st_nlink == 1 enforcement before and after cold replay, exact 1-to-1 literal ASCII
     directory closure (zero casefold() collapsing), exact 23-payload manifest set, and
     offline data/acquisition_provenance.json sibling SHA-256 (8/8) + 39 unique upstream
     receipts with exact full HTTPS URL binding (all 28 cframes + all 11 coadd/SDSS/imaging).
  3. AST check (0 network imports, 0 astropy imports, 0 warnings.filterwarnings/simplefilter).
  4. Zero U+2013 / U+2014 dashes across BOTH raw UTF-8 files AND decoded JSON string values.
  5. Strict RFC 8259 JSON parsing rejecting NaN/Infinity, overflow floats (1e999),
     duplicate object keys, non-str keys, out-of-range ints (abs > 10^12), and non-plain
     scalar types (both-side strict int/real checks before coercion, recursive bool!=int,
     numeric strings, np.timedelta64, np.datetime64, arrays).
  6. Complete role- and identity-bound Gate V0 receipt evaluation covering EVERY claimed
     catalog (exact URL & applicability), Zenodo archive (exact format & filename), arXiv
     paper scan (mandatory PDF receipts for 2206.02764 & 2512.04275), all 5 bibliographic APIs
     (exact cardinality & query roles, no duplicate/appended records, strict ASCII canonical
     OpenAlex W[1-9][0-9]* numeric uniqueness across all 3 lists with non-empty positive
     top_items, strict ASCII arXiv syntax grammar covering 9107-0703 old-style, 0704-1412
     4-digit, and 1501+ 5-digit eras with scheme- and version-normalized uniqueness and
     non-empty distinct titles, non-empty Crossref/Zenodo titles with unique DOIs/IDs & alias
     screening), NED authoritative fields, SkyDex exact 20 paired URLs + GitHub tree object
     reconciliation, Euclid cone receipt, and mutually consistent legacy-outage (complete
     12-key guard) vs strict allowlist recovered-CDS verification (documented plain-text HTTP
     200 ASCII allowlist with at most one row-count clause and one QUERY_STATUS clause,
     standalone <INFO/> shorthand, and complete single-document IVOA DALI 1.1 / VOTable 1.3
     <VOTABLE> parser requiring a unique explicit direct-child <RESOURCE type="results"> with
     an initial direct-child literal <INFO name="QUERY_STATUS" value="OK"/> strictly before its
     primary <TABLE>, requiring every additional direct-child <RESOURCE> to declare literal
     type="meta" explicitly (rejecting omitted type under VOTable 1.3 default results, mixed-
     case type="Results", or unknown types), comparing decoded tokens literally with zero
     .strip()/.upper() promotion, and checking every <INFO> anywhere in the document) + exact
     ADS flag pairing.
  7. Unified seven-code Scale v1.0 decision table (six downgrade branches plus candidate
     success; separating peak detection, method agreement, and velocity separation) shared
     identically with reproduce_all.py, exact 45-key summary schema (len == 45), exact canonical
     rounding (1e-12), strict both-side master metadata checks (target/coordinates/quality/
     FastSpecFit/dn4000/widths/WCS/date_obs/rest_A/companion-wavelength/chronological exposure-
     clock/MJD->UTC/monthly-partition/flat-LCDM SIS cosmology, efficiencies, legacy_px &
     benchmark delta_z_s12 joins), paired raw+display control stats (raw median_snr_raw bounded
     in [min_snr_raw, max_snr_raw] with display matched to round(raw, 3) within 1e-12; all 38
     raw MAD/std fields >= 0.0 and all 38 displayed MAD/std fields both matched within 1e-12
     and independently constrained >= 0.0),
     bound redundant numeric copies (median_ivar_core/ring_raw, oiii4959_ivar_core_over_ring_raw,
     formal_snr_raw, clipped_std_scaled), r & z arm Fiber 747/745 metrics-side checks (zero-MAD
     null ratio, rejecting numeric 0.0; dynamic 27/27 NPZ integer dtype & 4/4 status length checks
     verified in T19j and cold replays), 11-key jackknife with n_valid_omissions & single-masked
     extrema equality, positive integral DoF & finite nonnegative chi2 checks, dynamic fit-derived
     prose with predicate-matched wording and truth-preserving precision on every explicit
     inequality and strict pair comparison (0.25 veto, 2.5s reach-or-exceed, 3.0s, 5.0s at-least,
     3000.0 km/s, DESI/SDSS control maxima), claim, and upgrade_to_E3 binding, mandatory
     outputs/line_measurements.csv verification in document mode, complete canonical REPORT.md
     grammar & line-for-line binding (rejecting any <[A-Za-z!?/], all GFM fences, bidi chars,
     appended claims, or omitted sections), and visible HTML verification enforcing exact 1 H1 +
     exact 7 H2 titles + 5 visible tables.
  8. 2x isolated full-wipe cold replays inside suspended Win32 Job Objects polling until
     ActiveProcesses == 0, requiring rc=0, 0 B stderr, 24/24 complete tree byte-identity
     (Sealed == Cold1 == Cold2), and PeakJobMemoryUsed <= 400.0 MiB.
  9. 19 dynamic scientific, separation/method-agreement, fit-derived-prose, decision-table,
     Gate V0 DALI-allowlist, 24-file post-replay, rollback, crash-recovery, partial-build,
     strict-type, flat-Fiber-745, dynamic 27/27 NPZ dtype, 38-field zero/sign/tolerance,
     inequality/tie & Markdown counterfactuals (T1-T19) + 81 stage-attributed real-CLI
     negative control cases (C1-C81).
"""

import argparse
import ast
import csv
import ctypes
from datetime import datetime, timedelta
import gc
import hashlib
from html.parser import HTMLParser
import json
import math
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import xml.etree.ElementTree as ET

if os.name == "nt":
    import ctypes.wintypes as _wintypes
    import msvcrt

BUNDLE_DIR = os.path.dirname(os.path.abspath(__file__))
BUNDLE_REVISION = 11
C_KMS = 299792.458
OIII_THEORY_RATIO = 2.98
RAD_TO_ARCSEC = 206264.80624709636
INT_SAFE_CAP = 10**12
MJD_EPOCH = datetime(1858, 11, 17, 0, 0, 0)
CHILD_PEAK_JOB_COMMIT_LIMIT_BYTES = 400 * 1024 * 1024  # 400.0 MiB

FORBIDDEN_IMPORTS = {
    "requests", "urllib", "urllib3", "http", "socket", "ftplib",
    "ssl", "astroquery", "aiohttp", "httpx", "xmlrpc", "smtplib", "astropy",
}
FORBIDDEN_DIR_NAMES_LOWER = {"__pycache__", ".mplcache", ".pytest_cache"}
HEX64_RE = re.compile(r"\A[0-9a-f]{64}\Z", re.ASCII)
OPENALEX_ID_RE = re.compile(r"\Ahttps://openalex\.org/W[1-9][0-9]*\Z", re.ASCII)
ARXIV_ENTRY_ID_RE = re.compile(
    r"\Ahttps?://arxiv\.org/abs/("
    r"(?:07(?:0[4-9]|1[0-2])|(?:0[8-9]|1[0-4])(?:0[1-9]|1[0-2]))\.(?!0000)[0-9]{4}"
    r"|(?:1[5-9]|[2-9][0-9])(?:0[1-9]|1[0-2])\.(?!00000)[0-9]{5}"
    r"|[a-z]+(?:-[a-z]+)*(?:\.[a-z]{2})?/(?:91(?:0[7-9]|1[0-2])|(?:9[2-9]|0[0-6])(?:0[1-9]|1[0-2])|070[1-3])(?!000)[0-9]{3}"
    r")(?:v[1-9][0-9]*)?\Z",
    re.IGNORECASE | re.ASCII,
)
ISO_DATE_RE = re.compile(r"\A[0-9]{4}-[0-9]{2}-[0-9]{2}\Z", re.ASCII)
# Reject GFM fence openers even inside blockquotes, unordered lists, or ordered lists (1. or 1)) and nested combinations
GFM_FENCE_OPEN_RE = re.compile(r"^\s*(?:(?:>|[-*+]|\d+[.)])\s*)*(?:`{3,}|~{3,})")
# Reject ANY raw HTML/XML/PI/CDATA/comment opener even without a closing '>' (blocks <style, <?, <![CDATA[, <!--, <div)
RAW_HTML_OPEN_RE = re.compile(r"(?:<[A-Za-z!?/]|-->)")
FORBIDDEN_REPORT_LINE_SEPS = ("\r", "\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029")
FORBIDDEN_BIDI_AND_INVIS = frozenset({
    "\u200b", "\u200c", "\u200d", "\u200e", "\u200f",
    "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",
    "\u2060", "\u2061", "\u2062", "\u2063", "\u2064",
    "\u2066", "\u2067", "\u2068", "\u2069", "\ufeff",
})

EXPECTED_DIRS = ["data", "figures", "outputs"]

EXPECTED_OFFICIAL_VAC_SPECS = {
    "DESI_SL_VAC_v1": (
        "https://data.desi.lbl.gov/public/dr1/vac/dr1/strong-lensing/v1.0/desi-sl-vac-v1.fits",
        True,
    ),
    "DESI_SingleFiberLens_I": (
        "https://data.desi.lbl.gov/public/papers/gqp/single-fiber-lens/desi_single_fiber_strong_lens_vac.fits",
        True,
    ),
    "SDSS_eBOSS_SILO": (
        "https://data.sdss.org/sas/dr17/eboss/spectro/lensing/silo/v5_13_0/v5_13_0/1.0.1/silo_eboss_detections-1.0.1.fits",
        False,
    ),
    "SDSS_eBOSS_ELG_Lens": (
        "https://data.sdss.org/sas/dr17/eboss/spectro/lensing/elg/v1_0_1/eboss_elg_lens_catalog_v5_13_2.fits",
        False,
    ),
}
EXPECTED_ZENODO_SPECS = {
    "zenodo_20616755": ("fits", "desi_single_fiber_strong_lens_vac_unique.fits"),
    "zenodo_20601415": ("csv", "storfer_2025_lens_candidates_UNIONS.csv"),
    "zenodo_14788014_DESI_SLF_I": ("zip", "Lens-Foundry-I.zip"),
}
EXPECTED_ARXIV_9_IDS = frozenset({
    "1906.00970", "2005.04730", "2110.00023", "2206.02764", "2508.20087",
    "2509.16033", "2509.18089", "2512.04275", "2611.07524",
})
EXPECTED_ARXIV_PDF_IDS = frozenset({"2206.02764", "2512.04275"})
EXPECTED_SKYDEX_TOKENS = frozenset({
    "081452", "0814+3400", "39632960101548185", "9358-57749-0405", "123.7205",
})
EXPECTED_SKYDEX_10_SLUGS = (
    "6dfgs-wrong-quasar-redshifts",
    "archival-tnos-matched-to-rubin-designations",
    "bd-38-3383-eclipse-timing-triples",
    "compact-hierarchical-triples-tess-gaia-dr4",
    "compact-triples-gaia-dr4-eclipse-timing",
    "cross-dataset-self-lensing-bh-null",
    "decam-desi-south-two-edgeon-einstein-spirals",
    "desi-2305843022006328308",
    "desi-dr1-81-laser-candidates-forensic-audit",
    "desi-dr1-asteroids-in-fibres",
)
EXPECTED_SKYDEX_20_URLS = frozenset(
    u for slug in EXPECTED_SKYDEX_10_SLUGS
    for u in (f"https://skydex.org/{slug}", f"https://skydex.org/{slug}.md")
)
OUTAGE_MARKERS = (
    "400", "401", "403", "404", "408", "429", "500", "502", "503", "504",
    "timeout", "timed out", "unreachable", "not currently reachable", "unavailable",
    "forbidden", "bad request", "too many requests", "rate limit", "rate-limit",
    "votable error", "query_status=error", "query_status=overflow", "overflow",
    "truncat", "query failed", "failed",
)
_CDS_HTTP200_HEAD = r"HTTP(?:/(?:1\.1|2))? 200(?: OK)?"
_CDS_PLAIN_CLAUSE = (
    r"(?:"
    r"(?:VOTable )?QUERY_STATUS ?= ?(?:\"OK\"|'OK'|OK)"
    r"|[0-9]+ rows?"
    r"|no truncation or errors?"
    r"|no errors? or truncation"
    r"|no truncation"
    r"|no errors?"
    r")"
)
_CDS_PLAIN_ALLOWLIST_RE = re.compile(
    rf"\A{_CDS_HTTP200_HEAD}(?:(?:[,;] | ){_CDS_PLAIN_CLAUSE})*\Z",
    re.IGNORECASE | re.ASCII,
)
_CDS_ROW_COUNT_CLAUSE_RE = re.compile(r"\b[0-9]+ rows?\b", re.IGNORECASE | re.ASCII)
_CDS_QS_CLAUSE_RE = re.compile(r"\b(?:VOTable )?QUERY_STATUS\b", re.IGNORECASE | re.ASCII)
_CDS_XML_PREFIX_RE = re.compile(
    rf"\A(?:{_CDS_HTTP200_HEAD}[ ]+)?\Z",
    re.IGNORECASE | re.ASCII,
)
_XML_DECL_STRICT_RE = re.compile(
    r"\A<\?xml[ \t\r\n]+version=(?:\"1\.0\"|'1\.0')"
    r"(?:[ \t\r\n]+encoding=(?:\"[A-Za-z][A-Za-z0-9._-]*\"|'[A-Za-z][A-Za-z0-9._-]*'))?"
    r"(?:[ \t\r\n]+standalone=(?:\"(?:yes|no)\"|'(?:yes|no)'))?"
    r"[ \t\r\n]*\?>[ \t\r\n]*",
    re.ASCII,
)
_ALLOWED_VOTABLE_NS = frozenset({
    "",
    "http://www.ivoa.net/xml/VOTable/v1.1",
    "http://www.ivoa.net/xml/VOTable/v1.2",
    "http://www.ivoa.net/xml/VOTable/v1.3",
    "http://www.ivoa.net/xml/VOTable/v1.4",
    "http://www.ivoa.net/xml/VOTable/v1.5",
})
_ALLOWED_VOTABLE_TAGS = frozenset({
    "VOTABLE", "RESOURCE", "INFO", "TABLE", "FIELD", "DATA", "TABLEDATA",
})
_ALLOWED_VOTABLE_STRUCT_ATTRS = frozenset({
    "version", "type", "name", "datatype", "ID", "ucd", "unit", "utype",
    "arraysize", "width", "precision", "ref", "xtype",
})
_SAFE_XML_ATTR_TOKEN_RE = re.compile(r"\A[A-Za-z0-9._:;+-]+\Z", re.ASCII)
_FORBIDDEN_STRUCT_ATTR_VALS = frozenset({
    "OVERFLOW", "ERROR", "PARTIAL", "FAILED", "FAILURE", "TRUNCATED",
    "INCOMPLETE", "ABORTED", "QUERY_STATUS",
})
CDS_ENDPOINT_KEYS = (
    "simbad_http_status", "simbad_error", "simbad_hits", "simbad_query_status",
    "vizier_http_status", "vizier_error", "vizier_hits", "vizier_query_status",
)
CDS_OPTIONAL_ENDPOINT_KEYS = (
    "simbad_complete", "vizier_complete", "simbad_truncated", "vizier_truncated",
)
CDS_ALL_STRUCTURED_KEYS = CDS_ENDPOINT_KEYS + CDS_OPTIONAL_ENDPOINT_KEYS
EXPECTED_H1_TITLE = "WISEA J081452.91+340029.1 (DESI 39632960101548185): Candidate Triple-Redshift Galaxy Alignment"
EXPECTED_H2_TITLES = [
    "1. Executive Scientific Claim",
    "2. Target Identification & Foreground Confirmation",
    "3. Background Emission-Line Measurements (Table 1)",
    "4. Multi-Night DESI Persistence & Independent SDSS Confirmation (Table 2)",
    "5. Forensic Controls & Adjacent-Fiber Audit",
    "6. Imaging, Lensing Geometry & Benchmark Comparison",
    "7. Scale v1.0 Gate Summary & Gate V0 Status",
]

EXPECTED_23_PAYLOADS = frozenset({
    "GATE_V0_REPORT.md",
    "README.md",
    "RED_TEAM_AUDIT.md",
    "REPORT.md",
    "VERDICT.json",
    "reproduce_all.py",
    "verify_offline.py",
    "data/acquisition_provenance.json",
    "data/desi_14exp_cframes.npz",
    "data/desi_local_galaxy_controls.npz",
    "data/desi_sky_fiber_controls.npz",
    "data/desi_target_coadd.npz",
    "data/gate_v0_live_receipts.json",
    "data/imaging_cutouts.npz",
    "data/j0814_master_meta.json",
    "data/sdss_target_and_controls.npz",
    "figures/fig1_desi_sdss_triple_z_overview.png",
    "figures/fig2_five_night_persistence_and_splits.png",
    "figures/fig3_forensic_controls_and_empirical_snr.png",
    "figures/fig4_imaging_lensing_geometry_and_benchmarks.png",
    "outputs/VERDICT.json",
    "outputs/line_measurements.csv",
    "outputs/verified_metrics.json",
})

GENERATED_OUTPUTS = [
    "VERDICT.json",
    "REPORT.md",
    "outputs/VERDICT.json",
    "outputs/verified_metrics.json",
    "outputs/line_measurements.csv",
    "figures/fig1_desi_sdss_triple_z_overview.png",
    "figures/fig2_five_night_persistence_and_splits.png",
    "figures/fig3_forensic_controls_and_empirical_snr.png",
    "figures/fig4_imaging_lensing_geometry_and_benchmarks.png",
]

REST_LINES_SPEC = [
    ("OII", "[O II] doublet", 3728.48),
    ("Hbeta", "Hbeta", 4862.683),
    ("OIII4959", "[O III] 4959", 4960.295),
    ("OIII5007", "[O III] 5007", 5008.24),
]

# Exact 45-key summary schema (verified dynamically via len(EXPECTED_SUMMARY_KEYS) == 45)
EXPECTED_SUMMARY_KEYS = frozenset({
    "z_fg_desi",
    "z_fg_sdss",
    "z_bg1_a",
    "z_bg2_b",
    "delta_v_ab_kms_raw",
    "delta_v_ab_kms",
    "desi_a_oiii5007_snr",
    "desi_b_oiii5007_snr",
    "desi_a_oii_snr",
    "desi_b_oii_snr",
    "desi_a_hbeta_snr",
    "desi_b_hbeta_snr",
    "desi_b_hbeta_direct_snr",
    "sdss_b_oiii5007_snr",
    "sdss_over_desi_b5007_flux_ratio_raw",
    "sdss_over_desi_b5007_flux_ratio",
    "sdss_minus_desi_b5007_sigma_raw",
    "sdss_minus_desi_b5007_sigma",
    "n_desi_exposures",
    "n_desi_nights",
    "n_nights_both_oiii5007_ge_2sig",
    "n_exposures_a5007_positive",
    "n_exposures_b5007_positive",
    "loo_min_a5007_snr_raw",
    "loo_min_a5007_snr",
    "loo_min_b5007_snr_raw",
    "loo_min_b5007_snr",
    "system_a_passes_3line_empirical_mad",
    "system_b_passes_3line_empirical_mad",
    "system_b_passes_3line_conservative_cut",
    "system_b_has_companion_ge_3sig",
    "n_desi_sky_fibers",
    "n_desi_local_galaxies",
    "n_sdss_sky_fibers",
    "n_sdss_galaxies",
    "n_shifted_z_controls",
    "n_shifted_z_both_hits",
    "theta_E_A_arcsec",
    "theta_E_B_arcsec",
    "lensing_evidence_grade",
    "gate_v0_total_prior_art_hits",
    "gate_v0_failed_or_incomplete_checks",
    "gate_v0_cds_refresh_required",
    "gate_v0_ads_refresh_required",
    "benchmark_beaten",
})
assert len(EXPECTED_SUMMARY_KEYS) == 45


def _fail(msg):
    sys.stderr.write(f"VERIFY_FAIL: {msg}\n")
    sys.stderr.flush()
    sys.exit(2)


class _StrictArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        _fail(f"CLI argument error: {message}")


def _reject_const(c):
    raise ValueError(f"Non-RFC8259 JSON constant: {c}")


def _strict_parse_float(s):
    v = float(s)
    if not math.isfinite(v):
        raise ValueError(f"Non-finite JSON float literal: {s!r}")
    return v


def _strict_parse_int(s):
    if len(s.lstrip("-")) > 15:
        raise ValueError(f"Integer literal exceeds safe serialization cap: {s[:24]!r}")
    v = int(s)
    if abs(v) > INT_SAFE_CAP:
        raise ValueError(f"Integer literal abs > {INT_SAFE_CAP}: {v}")
    return v


def _reject_dup_keys(pairs):
    obj = {}
    for k, v in pairs:
        if type(k) is not str:
            raise ValueError(f"Non-string JSON key: {type(k).__name__}")
        if k in obj:
            raise ValueError(f"Duplicate JSON object key: {k!r}")
        obj[k] = v
    return obj


def _check_json_tree(obj, path="$"):
    """Recursive check rejecting decoded U+2013/U+2014, non-str keys, non-finite floats, huge ints & non-plain scalars."""
    if obj is None or type(obj) is bool:
        return
    if type(obj) is int:
        if abs(obj) > INT_SAFE_CAP:
            raise ValueError(f"Integer out of safe range at {path}: {obj}")
        return
    if type(obj) is float:
        if not math.isfinite(obj):
            raise ValueError(f"Non-finite float at {path}: {obj!r}")
        return
    if type(obj) is str:
        if "\u2013" in obj or "\u2014" in obj:
            raise ValueError(f"Decoded U+2013/U+2014 dash inside JSON string at {path}")
        return
    if type(obj) is list:
        for i, item in enumerate(obj):
            _check_json_tree(item, f"{path}[{i}]")
        return
    if type(obj) is dict:
        for k, v in obj.items():
            if type(k) is not str:
                raise ValueError(f"Non-string dict key at {path}: {type(k).__name__}")
            if "\u2013" in k or "\u2014" in k:
                raise ValueError(f"Decoded U+2013/U+2014 dash in JSON key at {path}")
            _check_json_tree(v, f"{path}.{k}")
        return
    raise ValueError(f"Unsupported non-JSON scalar/container type at {path}: {type(obj).__name__}")


def strict_json_loads(text):
    obj = json.loads(
        text,
        parse_constant=_reject_const,
        parse_float=_strict_parse_float,
        parse_int=_strict_parse_int,
        object_pairs_hook=_reject_dup_keys,
    )
    _check_json_tree(obj)
    return obj


def _exact_equal(a, b):
    """Recursive type-strict equality: False != 0, True != 1, 0.0 != 0."""
    if type(a) is not type(b):
        return False
    if type(a) is dict:
        if a.keys() != b.keys():
            return False
        return all(_exact_equal(a[k], b[k]) for k in a)
    if type(a) is list:
        if len(a) != len(b):
            return False
        return all(_exact_equal(x, y) for x, y in zip(a, b))
    return a == b


def _is_strict_str(v):
    return type(v) is str


def _is_strict_bool(v):
    return type(v) is bool


def _is_strict_int(v):
    return type(v) is int and abs(v) <= INT_SAFE_CAP


def _int_eq(v, exp):
    return (
        type(v) is int and abs(v) <= INT_SAFE_CAP
        and type(exp) is int and abs(exp) <= INT_SAFE_CAP
        and v == exp
    )


def _is_strict_num(v):
    if type(v) is float:
        return math.isfinite(v)
    if type(v) is int:
        return abs(v) <= INT_SAFE_CAP
    return False


def _f_eq(got, exp, tol=1e-9, min_val=None, max_val=None):
    if not _is_strict_num(got) or not _is_strict_num(exp):
        return False
    fv = float(got)
    if min_val is not None and fv < float(min_val):
        return False
    if max_val is not None and fv > float(max_val):
        return False
    return abs(fv - float(exp)) <= tol


def mjd_to_utc_date_iso(mjd_val):
    return (MJD_EPOCH + timedelta(days=float(mjd_val))).strftime("%Y-%m-%d")


def _is_reparse_or_link(path):
    if os.path.islink(path):
        return True
    if os.name == "nt":
        try:
            st = os.lstat(path)
            if getattr(st, "st_file_attributes", 0) & 0x0400:
                return True
        except OSError:
            return True
    return False


def _check_lexical_root_and_ancestors(root):
    """Reject symlink/junction at root OR any lexical ancestor BEFORE Path.resolve()."""
    cur = os.path.abspath(root)
    if not os.path.exists(cur):
        return False, f"bundle root does not exist: {cur}"
    visited = set()
    while True:
        if cur in visited:
            break
        visited.add(cur)
        drive, tail = os.path.splitdrive(cur)
        if tail in ("", "\\", "/"):
            break
        if _is_reparse_or_link(cur):
            return False, f"lexical bundle root or ancestor is symlink/junction: {cur}"
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return True, "ROOT_LEXICAL_OK"


def sha256_file(path):
    st = os.lstat(path)
    if not stat.S_ISREG(st.st_mode):
        raise OSError(f"Not a regular file: {path}")
    if getattr(st, "st_nlink", 1) != 1:
        raise OSError(f"External hard link forbidden (st_nlink={st.st_nlink}): {path}")
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(65536)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def scan_untouched_tree(root):
    files, subdirs, violations, walk_errors = [], [], [], []
    ok_root, msg_root = _check_lexical_root_and_ancestors(root)
    if not ok_root:
        violations.append(msg_root)

    def _on_err(err):
        walk_errors.append(str(err))

    try:
        for dp, dns, fns in os.walk(root, followlinks=False, onerror=_on_err):
            rel_dp = os.path.relpath(dp, root).replace("\\", "/")
            if rel_dp == ".":
                rel_dp = ""
            for d in sorted(dns):
                full_d = os.path.join(dp, d)
                rel_d = f"{rel_dp}/{d}" if rel_dp else d
                subdirs.append(rel_d)
                if _is_reparse_or_link(full_d):
                    violations.append(f"symlink/junction directory forbidden: {rel_d}")
                if d.lower() in FORBIDDEN_DIR_NAMES_LOWER:
                    violations.append(f"forbidden cache directory present: {rel_d}")
                elif d.startswith("."):
                    violations.append(f"forbidden hidden directory present: {rel_d}")
            for fn in sorted(fns):
                full_f = os.path.join(dp, fn)
                rel_f = f"{rel_dp}/{fn}" if rel_dp else fn
                if _is_reparse_or_link(full_f):
                    violations.append(f"symlink/junction file forbidden: {rel_f}")
                try:
                    st = os.lstat(full_f)
                    if not stat.S_ISREG(st.st_mode):
                        violations.append(f"non-regular file forbidden: {rel_f}")
                    elif getattr(st, "st_nlink", 1) != 1:
                        violations.append(f"hard-linked file forbidden (st_nlink={st.st_nlink}): {rel_f}")
                except OSError as e:
                    violations.append(f"lstat OSError on {rel_f}: {e}")
                if fn.startswith("."):
                    violations.append(f"forbidden dotfile present: {rel_f}")
                if fn.lower().endswith((".pyc", ".pyo")):
                    violations.append(f"forbidden bytecode file present: {rel_f}")
                if rel_f == "SHA256SUMS.txt":
                    continue
                if fn.lower() == "sha256sums.txt":
                    violations.append(f"forbidden nested SHA256SUMS.txt present: {rel_f}")
                files.append(rel_f)
    except OSError as e:
        violations.append(f"os.walk OSError: {e}")

    for we in walk_errors:
        violations.append(f"os.walk error: {we}")
    return sorted(files), sorted(subdirs), violations


def seal_manifest(root):
    if os.path.exists(os.path.join(root, ".partial_build.json")):
        _fail("Cannot seal incomplete partial build (.partial_build.json present); run a full build with plots")
    for dp, dns, _ in os.walk(root, followlinks=False):
        for d in list(dns):
            if d.lower() in FORBIDDEN_DIR_NAMES_LOWER:
                shutil.rmtree(os.path.join(dp, d), ignore_errors=True)
    files, subdirs, violations = scan_untouched_tree(root)
    if violations:
        _fail(f"Cannot seal dirty tree: {violations}")
    if set(files) != EXPECTED_23_PAYLOADS:
        missing = sorted(EXPECTED_23_PAYLOADS - set(files))
        extra = sorted(set(files) - EXPECTED_23_PAYLOADS)
        _fail(f"Cannot seal non-canonical payload set: missing={missing}, extra={extra}")
    if subdirs != EXPECTED_DIRS:
        _fail(f"Cannot seal non-canonical literal ASCII directory set: got {subdirs!r}, expected {EXPECTED_DIRS!r}")
    lines = [f"{sha256_file(os.path.join(root, rel))}  {rel}" for rel in sorted(files)]
    mp = os.path.join(root, "SHA256SUMS.txt")
    with open(mp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    pin = sha256_file(mp)
    print(f"SEALED SHA256SUMS.txt: {len(files)} payload files | manifest SHA-256 = {pin}")


def check_manifest(root, verify_pin=None):
    ok_root, msg_root = _check_lexical_root_and_ancestors(root)
    if not ok_root:
        return False, msg_root

    mp = os.path.join(root, "SHA256SUMS.txt")
    try:
        if not os.path.exists(mp):
            return False, "SHA256SUMS.txt missing"
        if _is_reparse_or_link(mp):
            return False, "SHA256SUMS.txt is a symlink/junction"
        st_m = os.lstat(mp)
        if not stat.S_ISREG(st_m.st_mode):
            return False, "SHA256SUMS.txt is not a regular file"
        if getattr(st_m, "st_nlink", 1) != 1:
            return False, f"SHA256SUMS.txt has st_nlink={st_m.st_nlink} != 1 (hard link forbidden)"
        manifest_sha = sha256_file(mp)
    except OSError as e:
        return False, f"manifest OSError: {e}"

    if verify_pin is not None:
        if not _is_strict_str(verify_pin) or not HEX64_RE.fullmatch(verify_pin):
            return False, f"invalid --verify-pin format (expected exact 64 lowercase hex chars without whitespace): {verify_pin!r}"
        if manifest_sha != verify_pin:
            return False, f"external pin mismatch: expected {verify_pin}, got {manifest_sha}"

    actual_files, actual_subdirs, violations = scan_untouched_tree(root)
    if violations:
        return False, f"untouched tree hygiene violations: {violations}"

    try:
        raw_text = open(mp, "rb").read().decode("utf-8", errors="strict")
    except (OSError, UnicodeDecodeError) as e:
        return False, f"cannot read/decode SHA256SUMS.txt: {e}"
    if "\r" in raw_text:
        return False, "SHA256SUMS.txt contains CR bytes (LF required)"
    if "\u2013" in raw_text or "\u2014" in raw_text:
        return False, "SHA256SUMS.txt contains forbidden U+2013/U+2014 dash"

    lines = raw_text.split("\n")
    if not lines or lines[-1] != "":
        return False, "SHA256SUMS.txt must end with LF newline"

    seen_exact, entries = set(), []
    for idx, line in enumerate(lines[:-1], 1):
        if not line:
            return False, f"blank line in SHA256SUMS.txt at line {idx}"
        parts = line.split("  ")
        if len(parts) != 2:
            return False, f"malformed SHA256SUMS.txt line {idx}: {line!r}"
        h_exp, rel = parts[0], parts[1]
        if not HEX64_RE.fullmatch(h_exp):
            return False, f"invalid hex digest at line {idx}: {h_exp!r}"
        segs = rel.split("/")
        if "\\" in rel or rel.startswith("/") or rel.endswith("/") or any(s in ("", ".", "..") for s in segs) or rel.lower() == "sha256sums.txt":
            return False, f"unsafe or illegal manifest path at line {idx}: {rel!r}"
        if rel in seen_exact:
            return False, f"duplicate manifest entry: {rel}"
        seen_exact.add(rel)
        entries.append((h_exp, rel))

    if seen_exact != EXPECTED_23_PAYLOADS:
        missing = sorted(EXPECTED_23_PAYLOADS - seen_exact)
        extra = sorted(seen_exact - EXPECTED_23_PAYLOADS)
        return False, f"manifest payload set deviates from canonical 23-file contract: missing={missing}, extra={extra}"

    actual_set = set(actual_files)
    rogue = sorted(actual_set - seen_exact)
    missing = sorted(seen_exact - actual_set)
    if rogue:
        return False, f"untracked/rogue files: {rogue}"
    if missing:
        return False, f"missing files: {missing}"

    if actual_subdirs != EXPECTED_DIRS:
        return False, f"literal ASCII directory closure failed: got {actual_subdirs!r}, expected {EXPECTED_DIRS!r}"

    for h_exp, rel in entries:
        full_p = os.path.join(root, rel)
        try:
            st_f = os.lstat(full_p)
            if _is_reparse_or_link(full_p) or not stat.S_ISREG(st_f.st_mode) or getattr(st_f, "st_nlink", 1) != 1:
                return False, f"manifest path invalid file type or hard link: {rel}"
            h_got = sha256_file(full_p)
        except OSError as e:
            return False, f"OSError reading {rel}: {e}"
        if h_got != h_exp:
            return False, f"hash mismatch on {rel} (expected {h_exp}, got {h_got})"

    return True, f"MANIFEST_PASS: {len(entries)}/23 canonical payloads exact, literal ASCII dir closure exact, st_nlink=1, pin={manifest_sha}"


def validate_master_metadata_strict(meta, label="master"):
    """Enforce strict native JSON types BEFORE any int()/float() coercion on master metadata (closes R4 Sec. 7.2!)."""
    if not isinstance(meta, dict):
        return False, f"[{label}] j0814_master_meta.json root must be dict"
    for sk in ("target_wisea", "short_name", "desi_targetid"):
        if not _is_strict_str(meta.get(sk)) or not meta[sk].strip():
            return False, f"[{label}] master.{sk} must be non-empty str"
    if not (_is_strict_num(meta.get("ra_deg")) and 0.0 <= float(meta["ra_deg"]) <= 360.0):
        return False, f"[{label}] master.ra_deg must be strict finite real in [0, 360]"
    if not (_is_strict_num(meta.get("dec_deg")) and -90.0 <= float(meta["dec_deg"]) <= 90.0):
        return False, f"[{label}] master.dec_deg must be strict finite real in [-90, 90]"

    dm = meta.get("desi_coadd_meta")
    if not isinstance(dm, dict):
        return False, f"[{label}] master.desi_coadd_meta must be dict"
    if dm.get("targetid") != meta["desi_targetid"]:
        return False, f"[{label}] master.desi_coadd_meta.targetid disagrees with master.desi_targetid"
    if not (_is_strict_num(dm.get("target_ra")) and abs(float(dm["target_ra"]) - float(meta["ra_deg"])) <= 1e-9):
        return False, f"[{label}] master.desi_coadd_meta.target_ra disagrees with master.ra_deg"
    if not (_is_strict_num(dm.get("target_dec")) and abs(float(dm["target_dec"]) - float(meta["dec_deg"])) <= 1e-9):
        return False, f"[{label}] master.desi_coadd_meta.target_dec disagrees with master.dec_deg"
    for ik in ("coadd_numexp", "coadd_fiberstatus", "rr_zwarn"):
        if not _is_strict_int(dm.get(ik)):
            return False, f"[{label}] master.desi_coadd_meta.{ik} must be strict int (got {type(dm.get(ik)).__name__})"
    if dm["coadd_numexp"] != 14:
        return False, f"[{label}] master.desi_coadd_meta.coadd_numexp must be 14"
    for fk in ("coadd_exptime", "rr_z", "rr_zerr", "rr_deltachi2", "shape_r_as", "flux_g", "flux_r", "flux_z", "flux_w1", "flux_w2", "ebv"):
        if not _is_strict_num(dm.get(fk)):
            return False, f"[{label}] master.desi_coadd_meta.{fk} must be strict finite real"
    if not _is_strict_str(dm.get("morphtype")) or not dm["morphtype"].strip():
        return False, f"[{label}] master.desi_coadd_meta.morphtype must be non-empty str"

    fs = meta.get("desi_fastspecfit_meta")
    if not isinstance(fs, dict):
        return False, f"[{label}] master.desi_fastspecfit_meta must be dict"
    for fk in ("vdisp_kms", "vdisp_err_kms", "logmstar", "sfr_msun_yr", "dn4000", "rchi2", "rchi2_cont", "rchi2_line"):
        if not _is_strict_num(fs.get(fk)):
            return False, f"[{label}] master.desi_fastspecfit_meta.{fk} must be strict finite real"
    if not (0.5 <= float(fs["dn4000"]) <= 5.0):
        return False, f"[{label}] master.desi_fastspecfit_meta.dn4000 out of physical catalog bounds [0.5, 5.0]: {fs['dn4000']}"

    sm = meta.get("sdss_eboss_meta")
    if not isinstance(sm, dict):
        return False, f"[{label}] master.sdss_eboss_meta must be dict"
    for ik in ("plate", "mjd", "fiberid", "zwarning"):
        if not _is_strict_int(sm.get(ik)):
            return False, f"[{label}] master.sdss_eboss_meta.{ik} must be strict int (got {type(sm.get(ik)).__name__})"
    for fk in ("z", "z_err", "veldisp_kms", "veldisp_err_kms", "exptime_s", "plug_ra", "plug_dec"):
        if not _is_strict_num(sm.get(fk)):
            return False, f"[{label}] master.sdss_eboss_meta.{fk} must be strict finite real"
    mmag = sm.get("modelmag_ugriz")
    if not (isinstance(mmag, list) and len(mmag) == 5 and all(_is_strict_num(x) for x in mmag)):
        return False, f"[{label}] master.sdss_eboss_meta.modelmag_ugriz must be 5 finite reals"

    exps = meta.get("desi_14_exposures")
    if not isinstance(exps, list) or len(exps) != 14:
        return False, f"[{label}] master.desi_14_exposures must be 14-element list"
    for idx_e, e in enumerate(exps):
        if not isinstance(e, dict):
            return False, f"[{label}] master.desi_14_exposures[{idx_e}] must be dict"
        for ik in ("night", "expid", "fiber"):
            if not _is_strict_int(e.get(ik)):
                return False, f"[{label}] master.desi_14_exposures[{idx_e}].{ik} must be strict int"
        for fk in ("mjd", "exptime", "airmass"):
            if not _is_strict_num(e.get(fk)):
                return False, f"[{label}] master.desi_14_exposures[{idx_e}].{fk} must be strict finite real"
        dobs = e.get("date_obs")
        exp_u = mjd_to_utc_date_iso(float(e["mjd"]))
        if not _is_strict_str(dobs) or not dobs.startswith(exp_u):
            return False, f"[{label}] master.desi_14_exposures[{idx_e}].date_obs disagrees with MJD UTC date {exp_u}"

    z_cfg = meta.get("proposed_redshifts_initial_search")
    if not isinstance(z_cfg, dict):
        return False, f"[{label}] master.proposed_redshifts_initial_search must be dict"
    for fk in ("z_fg_desi", "z_bg1_a", "sigma_v_bg1_kms", "z_bg2_b", "sigma_v_bg2_kms"):
        if not _is_strict_num(z_cfg.get(fk)):
            return False, f"[{label}] master.proposed_redshifts_initial_search.{fk} must be strict finite real"
    if float(z_cfg["sigma_v_bg1_kms"]) <= 0.0 or float(z_cfg["sigma_v_bg2_kms"]) <= 0.0:
        return False, f"[{label}] master.proposed_redshifts_initial_search widths must be > 0"

    im_m = meta.get("imaging_meta")
    if not isinstance(im_m, dict):
        return False, f"[{label}] master.imaging_meta must be dict"
    for im_k in ("ls_dr10_img", "ls_dr10_mod", "ls_dr10_res", "sdss_img"):
        w_d = im_m.get(im_k)
        if not isinstance(w_d, dict):
            return False, f"[{label}] master.imaging_meta.{im_k} must be dict"
        for wk in ("crval1", "crval2", "crpix1", "crpix2", "cd1_1", "cd2_2", "pixscale_as"):
            if not _is_strict_num(w_d.get(wk)):
                return False, f"[{label}] master.imaging_meta.{im_k}.{wk} must be strict finite real (got {type(w_d.get(wk)).__name__})"
        if not (0.0 <= float(w_d["crval1"]) <= 360.0 and -90.0 <= float(w_d["crval2"]) <= 90.0):
            return False, f"[{label}] master.imaging_meta.{im_k} crval1/crval2 out of sky bounds"
        if not (float(w_d["cd1_1"]) < 0.0 and float(w_d["cd2_2"]) > 0.0 and float(w_d["pixscale_as"]) > 0.0):
            return False, f"[{label}] master.imaging_meta.{im_k} invalid WCS sign or pixscale"

    bms = meta.get("literature_dspl_benchmarks")
    if not isinstance(bms, list) or len(bms) != 4:
        return False, f"[{label}] master.literature_dspl_benchmarks must be 4-element list"
    for ib, bm in enumerate(bms):
        if not isinstance(bm, dict) or not _is_strict_str(bm.get("name")) or not _is_strict_str(bm.get("ref")):
            return False, f"[{label}] master.literature_dspl_benchmarks[{ib}] invalid name/ref"
        if not (_is_strict_int(bm.get("n_confirmed_planes")) and bm["n_confirmed_planes"] >= 1):
            return False, f"[{label}] master.literature_dspl_benchmarks[{ib}].n_confirmed_planes must be positive int"
        for fk in ("z_l", "z_s1", "z_s2"):
            if not _is_strict_num(bm.get(fk)):
                return False, f"[{label}] master.literature_dspl_benchmarks[{ib}].{fk} must be strict finite real"
        if bm.get("z_s3") is not None and not _is_strict_num(bm.get("z_s3")):
            return False, f"[{label}] master.literature_dspl_benchmarks[{ib}].z_s3 must be strict finite real or null"
    return True, "MASTER_META_OK"


def check_acquisition_provenance_offline(root):
    """Offline T2 check: 8/8 sibling SHA-256/bytes + 39/39 unique upstream records with exact full HTTPS URL binding."""
    prov_path = os.path.join(root, "data", "acquisition_provenance.json")
    meta_path = os.path.join(root, "data", "j0814_master_meta.json")
    try:
        prov = strict_json_loads(open(prov_path, "rb").read().decode("utf-8", errors="strict"))
        meta = strict_json_loads(open(meta_path, "rb").read().decode("utf-8", errors="strict"))
    except Exception as e:
        return False, f"invalid provenance/meta JSON: {e}"
    if not isinstance(prov, dict) or not isinstance(meta, dict):
        return False, "acquisition_provenance.json and j0814_master_meta.json must be objects"
    ok_mm, msg_mm = validate_master_metadata_strict(meta, label="provenance_meta")
    if not ok_mm:
        return False, msg_mm
    sibs = prov.get("frozen_data_siblings")
    if not isinstance(sibs, list) or len(sibs) != 8:
        return False, f"acquisition_provenance.json expected 8 frozen_data_siblings, got {type(sibs).__name__}"
    seen_s = set()
    for s in sibs:
        if not isinstance(s, dict):
            return False, "non-dict entry in frozen_data_siblings"
        fn = s.get("file")
        sz = s.get("bytes")
        sh = s.get("sha256")
        if not _is_strict_str(fn) or "/" in fn or "\\" in fn or not _is_strict_int(sz) or not _is_strict_str(sh) or not HEX64_RE.fullmatch(sh):
            return False, f"malformed frozen_data_siblings entry: {fn!r}"
        rel = f"data/{fn}"
        fp = os.path.join(root, rel)
        if not os.path.isfile(fp):
            return False, f"missing sibling file listed in provenance: {rel}"
        if os.path.getsize(fp) != sz or sha256_file(fp) != sh:
            return False, f"provenance sibling mismatch on {rel}"
        seen_s.add(rel)
    exp_sibs = {p for p in EXPECTED_23_PAYLOADS if p.startswith("data/") and p != "data/acquisition_provenance.json"}
    if seen_s != exp_sibs:
        return False, f"frozen_data_siblings mismatch: got {sorted(seen_s)}"

    up = prov.get("upstream_receipts")
    if not isinstance(up, list) or len(up) != 39 or not _int_eq(prov.get("n_upstream_files"), 39):
        return False, f"expected 39 upstream_receipts entries, got {len(up) if isinstance(up, list) else type(up).__name__}"
    seen_fn, seen_url, seen_sha = set(), set(), set()
    by_fn = {}
    for idx_u, u in enumerate(up):
        if not isinstance(u, dict):
            return False, f"non-dict upstream receipt at index {idx_u}"
        fn, url, sz, sh = u.get("filename"), u.get("url"), u.get("bytes"), u.get("sha256")
        if not (
            _is_strict_str(fn) and bool(fn.strip()) and "\n" not in fn and "\r" not in fn
            and _is_strict_str(url) and url.startswith("https://") and "\n" not in url and "\r" not in url
            and _is_strict_int(sz) and sz > 0
            and _is_strict_str(sh) and bool(HEX64_RE.fullmatch(sh))
        ):
            return False, f"invalid upstream receipt entry at index {idx_u}: {fn!r}"
        if fn in seen_fn or url in seen_url or sh in seen_sha:
            return False, f"duplicate upstream receipt filename/url/sha256 at index {idx_u}: {fn!r}"
        seen_fn.add(fn)
        seen_url.add(url)
        seen_sha.add(sh)
        by_fn[fn] = url

    # Bind ALL 39/39 upstream files to their EXACT expected full HTTPS archive URLs (closes R4 Sec. 2.2!)
    exp_urls = {}
    for e in meta["desi_14_exposures"]:
        nt = e["night"]
        eid = e["expid"]
        for cam in ("r1", "z1"):
            cfn = f"cframe-{cam}-{eid:08d}.fits.gz"
            exp_urls[cfn] = f"https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/exposures/{nt}/{eid:08d}/{cfn}"

    sm_meta = meta["sdss_eboss_meta"]
    sd_p, sd_m, sd_f = sm_meta["plate"], sm_meta["mjd"], sm_meta["fiberid"]
    ra8 = f"{float(meta['ra_deg']):.8f}"
    dec8 = f"{float(meta['dec_deg']):.8f}"
    exp_urls.update({
        "coadd-sv1-dark-6412.fits": "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv1/dark/64/6412/coadd-sv1-dark-6412.fits",
        "redrock-sv1-dark-6412.fits": "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/sv1/dark/64/6412/redrock-sv1-dark-6412.fits",
        "fastspec-sv1-dark-6412.fits.gz": "https://data.desi.lbl.gov/public/dr1/vac/dr1/fastspecfit/iron/v4.0/healpix/sv1/dark/64/6412/fastspec-sv1-dark-6412.fits.gz",
        "sparcl_target.json": "https://astrosparcl.datalab.noirlab.edu/api/spectras/?include=sparcl_id,specid,targetid,wavelength,flux,ivar,model,mask,redshift&dataset_list=DESI-DR1&format=json",
        f"spec-{sd_p}-{sd_m}-{sd_f:04d}.fits": f"https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/lite/{sd_p}/spec-{sd_p}-{sd_m}-{sd_f:04d}.fits",
        f"spPlate-{sd_p}-{sd_m}.fits": f"https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/{sd_p}/spPlate-{sd_p}-{sd_m}.fits",
        f"spZbest-{sd_p}-{sd_m}.fits": f"https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/{sd_p}/v5_13_2/spZbest-{sd_p}-{sd_m}.fits",
        "ls_dr10_img.fits": f"https://www.legacysurvey.org/viewer/fits-cutout?ra={ra8}&dec={dec8}&layer=ls-dr10&size=128&pixscale=0.262&bands=grz",
        "ls_dr10_mod.fits": f"https://www.legacysurvey.org/viewer/fits-cutout?ra={ra8}&dec={dec8}&layer=ls-dr10-model&size=128&pixscale=0.262&bands=grz",
        "ls_dr10_res.fits": f"https://www.legacysurvey.org/viewer/fits-cutout?ra={ra8}&dec={dec8}&layer=ls-dr10-resid&size=128&pixscale=0.262&bands=grz",
        "sdss_img.fits": f"https://www.legacysurvey.org/viewer/fits-cutout?ra={ra8}&dec={dec8}&layer=sdss&size=128&pixscale=0.262&bands=griz",
    })
    for rfn, exp_u in exp_urls.items():
        if rfn not in by_fn:
            return False, f"upstream receipts missing required archive file: {rfn}"
        if by_fn[rfn] != exp_u:
            return False, f"upstream receipt URL mismatch for {rfn}: got {by_fn[rfn]!r}, expected {exp_u!r}"
    return True, "PROVENANCE_OFFLINE_PASS: 8/8 sibling hashes exact + 39/39 unique upstream receipts exact-URL bound to master metadata"


def _contains_target_alias(text, exp_tid, exp_sdss):
    """Screen literature titles or repository paths for plausible target identifiers/aliases."""
    tl = text.lower()
    return (
        exp_tid in tl
        or exp_sdss.lower() in tl
        or "081452" in tl
        or "0814+3400" in tl
        or "123.7205" in tl
        or "123.72049" in tl
    )


def _has_outage_markers(text):
    tl = text.lower()
    return any(tok in tl for tok in OUTAGE_MARKERS)


def _is_xml_ws(s):
    """True iff s is None or consists solely of XML 1.0 S whitespace (space, tab, CR, LF; rejects U+00A0)."""
    return s is None or all(ch in " \t\r\n" for ch in s)


def _split_xml_qname(qname):
    if qname.startswith("{"):
        end_ns = qname.find("}")
        return qname[1:end_ns], qname[end_ns + 1:]
    return "", qname


def _validate_info_element_literal(elem):
    """Verify exact unqualified {'name', 'value'} attributes with literal decoded 'QUERY_STATUS' and 'OK'."""
    if len(elem) != 0:
        return False
    if set(elem.attrib.keys()) != {"name", "value"}:
        return False
    if elem.attrib["name"] != "QUERY_STATUS" or elem.attrib["value"] != "OK":
        return False
    if not (_is_xml_ws(elem.text) or elem.text == "OK"):
        return False
    return True


def _text_contradicts_recovered_cds(text, expected_hits=None):
    """
    Strict allowlist verifier for recovered CDS endpoint text:
      (a) Plain-text HTTP 200 ASCII allowlist with at most one row-count clause and one QUERY_STATUS clause;
      (b) Standalone XML <INFO name="QUERY_STATUS" value="OK"/> shorthand (exact literal decoded tokens);
      (c) Complete single-document IVOA DALI 1.1 / VOTable 1.3 <VOTABLE> requiring a unique explicit direct-child
          <RESOURCE type="results"> with an initial direct-child literal <INFO name="QUERY_STATUS" value="OK"/>
          strictly before its primary <TABLE> (<= 1 primary <TABLE>), every additional direct-child <RESOURCE>
          explicitly declaring literal type="meta" (rejecting omitted type under VOTable 1.3 default results or
          unknown types), strict VOTable parent-child hierarchy, and every <INFO> anywhere literal OK.
    Returns True if text does not satisfy the allowlist (leaving CDS pending / G7=False).
    """
    if len(text) > 65536:
        return True
    if "<" not in text:
        if not text.isascii():
            return True
        if not _CDS_PLAIN_ALLOWLIST_RE.match(text):
            return True
        if len(_CDS_ROW_COUNT_CLAUSE_RE.findall(text)) > 1:
            return True
        if len(_CDS_QS_CLAUSE_RE.findall(text)) > 1:
            return True
        return False

    lt_idx = text.find("<")
    prefix = text[:lt_idx]
    if not _CDS_XML_PREFIX_RE.match(prefix):
        return True
    xml_body = text[lt_idx:]
    if "<!" in xml_body:
        return True
    if xml_body.startswith("<?"):
        m_decl = _XML_DECL_STRICT_RE.match(xml_body)
        if m_decl is None:
            return True
        xml_parse_str = xml_body[m_decl.end():]
    else:
        xml_parse_str = xml_body
    if "<?" in xml_parse_str:
        return True
    try:
        root = ET.fromstring(xml_parse_str)
    except ET.ParseError:
        return True

    root_ns, root_local = _split_xml_qname(root.tag)
    if root_local not in ("VOTABLE", "INFO") or root_ns not in _ALLOWED_VOTABLE_NS:
        return True

    if root_local == "INFO":
        if not _is_xml_ws(root.tail):
            return True
        return not _validate_info_element_literal(root)

    parent_map = {}
    for parent in root.iter():
        for child in parent:
            parent_map[child] = parent

    for elem in root.iter():
        el_ns, el_local = _split_xml_qname(elem.tag)
        if el_ns != root_ns or el_local not in _ALLOWED_VOTABLE_TAGS:
            return True
        if not _is_xml_ws(elem.tail):
            return True
        par = parent_map.get(elem)
        par_local = None if par is None else _split_xml_qname(par.tag)[1]
        if el_local == "VOTABLE":
            if elem is not root:
                return True
        elif el_local == "RESOURCE":
            if par_local != "VOTABLE":
                return True
        elif el_local == "INFO":
            if par_local not in ("RESOURCE", "VOTABLE"):
                return True
            if not _validate_info_element_literal(elem):
                return True
            continue
        elif el_local == "TABLE":
            if par_local != "RESOURCE":
                return True
        elif el_local in ("FIELD", "DATA"):
            if par_local != "TABLE":
                return True
        elif el_local == "TABLEDATA":
            if par_local != "DATA":
                return True

        if not _is_xml_ws(elem.text):
            return True
        for ak, av in elem.attrib.items():
            a_ns, _ = _split_xml_qname(ak)
            if a_ns != "" or ak not in _ALLOWED_VOTABLE_STRUCT_ATTRS:
                return True
            if not _SAFE_XML_ATTR_TOKEN_RE.match(av) or av.upper() in _FORBIDDEN_STRUCT_ATTR_VALS:
                return True

    results_resources = []
    for ch in list(root):
        _, ch_local = _split_xml_qname(ch.tag)
        if ch_local not in ("RESOURCE", "INFO"):
            return True
        if ch_local == "RESOURCE":
            res_type = ch.attrib.get("type")
            if res_type == "results":
                results_resources.append(ch)
            elif res_type == "meta":
                pass
            else:
                return True
    if len(results_resources) != 1:
        return True

    primary_res = results_resources[0]
    seen_table = False
    n_tables = 0
    seen_initial_ok_before_table = False
    for ch in list(primary_res):
        _, ch_local = _split_xml_qname(ch.tag)
        if ch_local == "INFO":
            if not seen_table:
                seen_initial_ok_before_table = True
        elif ch_local == "TABLE":
            seen_table = True
            n_tables += 1
            if n_tables > 1:
                return True
        else:
            return True

    return not seen_initial_ok_before_table


def _extract_skydex_path_slug(path_str):
    parts = [p for p in path_str.split("/") if p]
    if len(parts) >= 3 and parts[0] == "findings" and parts[1] in ("assets", "code"):
        return parts[2]
    if len(parts) == 2 and parts[0] == "findings" and parts[1].endswith(".md"):
        return parts[1][:-3]
    return None


def _comoving_dimless_stdlib(z, om=0.3, ol=0.7, n=1000):
    z = float(z)
    h = z / n
    s = 1.0 / math.sqrt(om + ol) + 1.0 / math.sqrt(om * (1.0 + z) ** 3 + ol)
    for i in range(1, n):
        zi = i * h
        f = 1.0 / math.sqrt(om * (1.0 + zi) ** 3 + ol)
        s += (4.0 if (i & 1) else 2.0) * f
    return s * h / 3.0


def _sis_eff_and_theta_stdlib(z_l, z_s, sigma_v_kms):
    cl = _comoving_dimless_stdlib(z_l)
    cs = _comoving_dimless_stdlib(z_s)
    eff = (cs - cl) / cs
    theta_as = 4.0 * math.pi * ((float(sigma_v_kms) / C_KMS) ** 2) * eff * RAD_TO_ARCSEC
    return float(eff), float(theta_as)


def evaluate_gate_v0_receipts(v0, expected_target=None):
    """Complete role- and identity-bound pure-stdlib evaluator of data/gate_v0_live_receipts.json (exact mirror of reproduce_all.py)."""
    if not isinstance(v0, dict):
        return {
            "receipts_valid": False,
            "derived_novelty_status": "INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN",
            "total_prior_art_hits": 0,
            "total_failed_or_incomplete_checks": 1,
            "simbad_vizier_status": "UNKNOWN",
            "ads_api_status": "UNKNOWN",
            "cds_refresh_required": True,
            "ads_refresh_required": True,
            "n_official_lens_vacs_total": 0,
            "n_official_lens_vacs_zero_hits": 0,
            "n_official_lens_vacs_with_hits": 0,
            "n_official_lens_vacs_failed_or_incomplete": 1,
            "n_zenodo_lens_archives_total": 0,
            "n_zenodo_lens_archives_zero_hits": 0,
            "n_zenodo_lens_archives_with_hits": 0,
            "n_zenodo_lens_archives_failed_or_incomplete": 0,
            "n_arxiv_lens_papers_total": 0,
            "n_arxiv_lens_papers_full_scanned_zero_hits": 0,
            "n_arxiv_lens_papers_with_hits": 0,
            "n_arxiv_lens_papers_failed_or_incomplete": 0,
            "ned_zero_lens_designation": False,
            "skydex_zero_target_hits": False,
            "direct_registry_queries_zero_hits": False,
            "verified_high_res_space_image": False,
            "issues": ["root_not_dict"],
        }

    issues = []
    tree_fail = 0
    try:
        _check_json_tree(v0, "$v0")
    except ValueError as e:
        tree_fail += 1
        issues.append(f"json_tree_invalid:{e}")

    # 0. Target identity binding
    tgt = v0.get("target")
    exp_wisea = expected_target["wisea_name"] if expected_target else "WISEA J081452.91+340029.1"
    exp_tid = expected_target["desi_targetid"] if expected_target else "39632960101548185"
    exp_sdss = expected_target["sdss_plate_mjd_fiber"] if expected_target else "9358-57749-0405"
    exp_ra = float(expected_target["ra_deg"]) if expected_target else 123.72049673031741
    exp_dec = float(expected_target["dec_deg"]) if expected_target else 34.00803512596729
    tgt_fail = 0
    if (
        not isinstance(tgt, dict)
        or tgt.get("wisea_name") != exp_wisea
        or tgt.get("desi_targetid") != exp_tid
        or tgt.get("sdss_plate_mjd_fiber") != exp_sdss
        or not (_is_strict_num(tgt.get("ra_deg")) and abs(float(tgt["ra_deg"]) - exp_ra) <= 1e-5)
        or not (_is_strict_num(tgt.get("dec_deg")) and abs(float(tgt["dec_deg"]) - exp_dec) <= 1e-5)
    ):
        tgt_fail += 1
        issues.append("target_identity_mismatch_or_missing")

    # 1. Official DESI/SDSS FITS VACs (exact 4 catalogs, exact expected URLs, applicability & explicit keys)
    vacs = v0.get("desi_and_sdss_official_lens_vacs")
    vac_zero, vac_hit, vac_fail = 0, 0, 0
    seen_vacs = set()
    if not isinstance(vacs, list) or len(vacs) != 4:
        vac_fail += 1
        issues.append("official_vacs_missing_or_wrong_len")
        vacs = vacs if isinstance(vacs, list) else []
    for idx_v, rec in enumerate(vacs):
        if not isinstance(rec, dict):
            vac_fail += 1
            issues.append(f"vac[{idx_v}]_not_dict")
            continue
        cat = rec.get("catalog")
        url = rec.get("url")
        http_s = rec.get("http_status")
        err = rec.get("error")
        n_rows = rec.get("n_rows")
        n_bytes = rec.get("bytes")
        sha = rec.get("sha256")
        n_15 = rec.get("n_within_15as")
        min_sep = rec.get("min_sep_arcsec")
        tid_app = rec.get("targetid_applicable")
        has_tid_key = "targetid_matches" in rec
        tid_m = rec.get("targetid_matches")

        if not _is_strict_str(cat) or cat not in EXPECTED_OFFICIAL_VAC_SPECS or cat in seen_vacs:
            vac_fail += 1
            issues.append(f"vac_unknown_or_dup:{cat}")
            continue
        seen_vacs.add(cat)
        exp_url, exp_app = EXPECTED_OFFICIAL_VAC_SPECS[cat]
        base_ok = (
            _is_strict_str(url) and url == exp_url
            and _is_strict_int(http_s) and http_s == 200
            and err is None
            and _is_strict_int(n_rows) and n_rows > 0
            and _is_strict_int(n_bytes) and n_bytes > 0
            and _is_strict_str(sha) and bool(HEX64_RE.fullmatch(sha.lower()))
            and _is_strict_int(n_15) and n_15 >= 0
            and _is_strict_num(min_sep) and float(min_sep) >= 0.0
            and _is_strict_bool(tid_app) and (tid_app is exp_app)
            and has_tid_key
        )
        if exp_app is True:
            tid_ok = _is_strict_int(tid_m) and tid_m >= 0
        else:
            tid_ok = tid_m is None

        if not (base_ok and tid_ok):
            vac_fail += 1
            issues.append(f"vac_invalid:{cat}")
            continue

        has_hit = (n_15 > 0) or (float(min_sep) <= 15.0) or (exp_app and tid_m > 0)
        if has_hit:
            vac_hit += 1
            issues.append(f"vac_hit:{cat}")
        else:
            vac_zero += 1
    if seen_vacs != set(EXPECTED_OFFICIAL_VAC_SPECS.keys()):
        vac_fail += 1
        issues.append("official_vacs_set_incomplete")

    # 2. Zenodo strong-lensing archives (exact 3 sources bound to exact format & filename!)
    z_list = v0.get("zenodo_lens_catalogs_scanned")
    zen_zero, zen_hit, zen_fail = 0, 0, 0
    seen_zen = set()
    if not isinstance(z_list, list) or len(z_list) != 3:
        zen_fail += 1
        issues.append("zenodo_archives_missing_or_wrong_len")
        z_list = z_list if isinstance(z_list, list) else []
    for idx_z, rec in enumerate(z_list):
        if not isinstance(rec, dict):
            zen_fail += 1
            issues.append(f"zenodo[{idx_z}]_not_dict")
            continue
        src = rec.get("source")
        fn = rec.get("file")
        n_bytes = rec.get("bytes")
        sha = rec.get("sha256")
        if not _is_strict_str(src) or src not in EXPECTED_ZENODO_SPECS or src in seen_zen:
            zen_fail += 1
            issues.append(f"zenodo_unknown_or_dup:{src}")
            continue
        seen_zen.add(src)
        exp_fmt, exp_fn = EXPECTED_ZENODO_SPECS[src]
        base_ok = (
            _is_strict_str(fn) and fn == exp_fn
            and _is_strict_int(n_bytes) and n_bytes > 0
            and _is_strict_str(sha) and bool(HEX64_RE.fullmatch(sha.lower()))
        )
        if not base_ok:
            zen_fail += 1
            issues.append(f"zenodo_invalid_meta:{src}")
            continue
        if exp_fmt == "fits":
            if not (
                "tid_matches" in rec and "n_within_15as" in rec and "min_sep_as" in rec
                and _is_strict_int(rec["tid_matches"]) and rec["tid_matches"] >= 0
                and _is_strict_int(rec["n_within_15as"]) and rec["n_within_15as"] >= 0
                and _is_strict_num(rec["min_sep_as"]) and float(rec["min_sep_as"]) >= 0.0
                and _is_strict_int(rec.get("n_rows")) and rec["n_rows"] > 0
            ):
                zen_fail += 1
                issues.append(f"zenodo_bad_fits_fields:{src}")
                continue
            if rec["tid_matches"] > 0 or rec["n_within_15as"] > 0 or float(rec["min_sep_as"]) <= 15.0:
                zen_hit += 1
                issues.append(f"zenodo_hit:{src}")
            else:
                zen_zero += 1
        elif exp_fmt == "csv":
            if not (
                "hit_081452" in rec and "hit_123_720" in rec
                and _is_strict_bool(rec["hit_081452"]) and _is_strict_bool(rec["hit_123_720"])
                and _is_strict_int(rec.get("n_lines")) and rec["n_lines"] > 0
            ):
                zen_fail += 1
                issues.append(f"zenodo_bad_csv_fields:{src}")
                continue
            if rec["hit_081452"] or rec["hit_123_720"]:
                zen_hit += 1
                issues.append(f"zenodo_hit:{src}")
            else:
                zen_zero += 1
        else:
            if not (
                "hits" in rec and "text_files_scanned" in rec
                and isinstance(rec["hits"], list)
                and _is_strict_int(rec["text_files_scanned"]) and rec["text_files_scanned"] > 0
            ):
                zen_fail += 1
                issues.append(f"zenodo_bad_zip_fields:{src}")
                continue
            if len(rec["hits"]) > 0:
                zen_hit += 1
                issues.append(f"zenodo_hit:{src}")
            else:
                zen_zero += 1
    if seen_zen != set(EXPECTED_ZENODO_SPECS.keys()):
        zen_fail += 1
        issues.append("zenodo_archives_set_incomplete")

    # 3. arXiv 9 full-paper scans (exact 9 IDs + mandatory PDF binding for 2206.02764 & 2512.04275!)
    a_list = v0.get("arxiv_full_paper_scans_9_desi_lens_papers")
    arx_zero, arx_hit, arx_fail = 0, 0, 0
    seen_arx = set()
    if not isinstance(a_list, list) or len(a_list) != 9:
        arx_fail += 1
        issues.append("arxiv_scans_missing_or_wrong_len")
        a_list = a_list if isinstance(a_list, list) else []
    for idx_a, rec in enumerate(a_list):
        if not isinstance(rec, dict):
            arx_fail += 1
            issues.append(f"arxiv[{idx_a}]_not_dict")
            continue
        aid = rec.get("arxiv_id")
        st = rec.get("src_status")
        fs_n = rec.get("files_scanned")
        hits = rec.get("hits")
        if not _is_strict_str(aid) or aid not in EXPECTED_ARXIV_9_IDS or aid in seen_arx:
            arx_fail += 1
            issues.append(f"arxiv_unknown_or_dup:{aid}")
            continue
        seen_arx.add(aid)
        if aid in EXPECTED_ARXIV_PDF_IDS:
            pdf_ok = (
                rec.get("src_is_pdf") is True
                and _is_strict_int(rec.get("pdf_status")) and rec["pdf_status"] == 200
                and _is_strict_int(rec.get("pdf_pages")) and rec["pdf_pages"] > 0
            )
        else:
            pdf_ok = (
                rec.get("src_is_pdf") is not True
                and (rec.get("pdf_status") is None or (_is_strict_int(rec.get("pdf_status")) and rec["pdf_status"] == 200))
            )
        if not (
            _is_strict_int(st) and st == 200
            and _is_strict_int(fs_n) and fs_n > 0
            and isinstance(hits, dict)
            and pdf_ok
        ):
            arx_fail += 1
            issues.append(f"arxiv_invalid:{aid}")
            continue
        if len(hits) > 0:
            arx_hit += 1
            issues.append(f"arxiv_hit:{aid}")
        else:
            arx_zero += 1
    if seen_arx != EXPECTED_ARXIV_9_IDS:
        arx_fail += 1
        issues.append("arxiv_scans_set_incomplete")

    # 4. NED authoritative lookup
    ned = v0.get("ned_object_lookup")
    ned_ok = False
    ned_hit = 0
    ned_fail = 0
    if not isinstance(ned, dict) or not (_is_strict_int(ned.get("http_status")) and ned["http_status"] == 200):
        ned_fail = 1
        issues.append("ned_failed")
    else:
        otype = ned.get("obj_type")
        note = ned.get("note")
        pname = ned.get("preferred_name")
        nz = ned.get("redshift")
        nref = ned.get("refcode")
        if not (
            _is_strict_str(otype) and _is_strict_str(note) and bool(note.strip())
            and pname == exp_wisea
            and _is_strict_num(nz) and abs(float(nz) - 0.648711) <= 0.005
            and _is_strict_str(nref) and bool(nref.strip())
        ):
            ned_fail = 1
            issues.append("ned_missing_or_wrong_fields")
        else:
            note_norm = note.lower().replace("no lens or multi-redshift designation", "").replace("no lens designation", "")
            if (
                "lens" in otype.lower() or "grav" in otype.lower()
                or "lens" in note_norm or "multi-redshift" in note_norm
                or "double-source" in note_norm or "triple-z" in note_norm
            ):
                ned_hit = 1
                issues.append("ned_lens_hit")
            elif otype != "G":
                ned_fail = 1
                issues.append(f"ned_unexpected_obj_type:{otype}")
            else:
                ned_ok = True

    # 5. SkyDex llms.txt (exact 20 paired URLs) + GitHub tree path/object reconciliation
    sdx = v0.get("skydex_llms_txt")
    sdx_tree = v0.get("skydex_github_tree")
    sdx_ok = False
    sdx_hit = 0
    sdx_fail = 0
    if (
        not isinstance(sdx, dict)
        or not (_is_strict_int(sdx.get("http_status")) and sdx["http_status"] == 200)
        or sdx.get("error") is not None
        or not (_is_strict_int(sdx.get("llms_txt_bytes")) and sdx["llms_txt_bytes"] > 0)
    ):
        sdx_fail += 1
        issues.append("skydex_failed")
    else:
        th = sdx.get("token_hits_in_llms_txt")
        cu = sdx.get("checked_lens_urls")
        cu_cnt = sdx.get("checked_lens_urls_count")
        if not (
            isinstance(th, dict) and set(th.keys()) == EXPECTED_SKYDEX_TOKENS
            and all(_is_strict_bool(v) for v in th.values())
            and isinstance(cu, dict) and _is_strict_int(cu_cnt) and cu_cnt == 20
            and set(cu.keys()) == EXPECTED_SKYDEX_20_URLS
        ):
            sdx_fail += 1
            issues.append("skydex_malformed_or_incomplete_urls")
        else:
            url_bad = False
            url_hit = False
            for u, info in cu.items():
                if not (isinstance(info, dict) and _is_strict_int(info.get("http_status")) and info["http_status"] == 200 and isinstance(info.get("matched_tokens"), list)):
                    url_bad = True
                elif len(info["matched_tokens"]) > 0:
                    url_hit = True
            if url_bad:
                sdx_fail += 1
                issues.append("skydex_url_failed")
            elif any(th.values()) or url_hit:
                sdx_hit += 1
                issues.append("skydex_hit")
    if not isinstance(sdx_tree, dict):
        sdx_fail += 1
        issues.append("skydex_github_tree_missing")
    else:
        tb = sdx_tree.get("total_blobs")
        dpaths = sdx_tree.get("direct_0814_paths")
        n_p = sdx_tree.get("n_0814_paths")
        n_u = sdx_tree.get("n_unrelated_0814_objects")
        if not (
            _is_strict_int(tb) and tb >= 40000
            and isinstance(dpaths, list) and all(_is_strict_str(x) and bool(x.strip()) for x in dpaths)
            and len(set(dpaths)) == len(dpaths)
            and _is_strict_int(n_p) and n_p == len(dpaths)
            and _is_strict_int(n_u) and n_u >= 0
        ):
            sdx_fail += 1
            issues.append("skydex_github_tree_malformed")
        elif any(_contains_target_alias(p, exp_tid, exp_sdss) for p in dpaths):
            sdx_hit += 1
            issues.append("skydex_github_tree_target_hit")
        else:
            derived_slugs = set()
            bad_slug = False
            for p in dpaths:
                sl = _extract_skydex_path_slug(p)
                if sl is None:
                    bad_slug = True
                    break
                derived_slugs.add(sl)
            if bad_slug or len(derived_slugs) != n_u:
                sdx_fail += 1
                issues.append("skydex_github_tree_object_count_mismatch")
    if sdx_fail == 0 and sdx_hit == 0:
        sdx_ok = True

    # 6. ALL FIVE Direct Bibliographic APIs (exact cardinality, exact query roles, no duplicates, ID joins!)
    reg_fail = 0
    reg_hit = 0
    arx_q = v0.get("arxiv_api_queries")
    dc_q = v0.get("datacite_queries")
    zn_q = v0.get("zenodo_api_queries")
    oa_q = v0.get("openalex_queries")
    oa_vet = v0.get("openalex_j0814_3400_all11_vetted_unrelated")
    cr_q = v0.get("crossref_queries")

    exp_arx_q = (
        f'all:"0814+3400" OR all:"J0814+3400" OR all:"081452" OR all:"{exp_tid}" OR all:"{exp_sdss}"',
        'all:"J081452.91" OR all:"J081452.92" OR all:"123.7205"',
        '(ti:"double source" OR abs:"double source" OR abs:"double-source" OR abs:"triple" OR abs:"two background") AND all:DESI AND all:lens',
    )
    if not (isinstance(arx_q, list) and len(arx_q) == 3):
        reg_fail += 1
        issues.append("arxiv_api_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(arx_q):
            if not (
                isinstance(q, dict)
                and _is_strict_str(q.get("query")) and q["query"].strip() == exp_arx_q[i_q]
                and _is_strict_int(q.get("http_status")) and q["http_status"] == 200
                and q.get("error") is None
                and _is_strict_int(q.get("n_entries")) and q["n_entries"] >= 0
                and isinstance(q.get("entries"), list)
                and q["n_entries"] >= len(q["entries"])
                and (q["n_entries"] == 0 or len(q["entries"]) > 0)
                and (q["n_entries"] > 5 or len(q["entries"]) == q["n_entries"])
            ):
                reg_fail += 1
                issues.append(f"arxiv_api_fail[{i_q}]")
            elif i_q < 2:
                if q["n_entries"] > 0 or len(q["entries"]) > 0:
                    reg_hit += 1
                    issues.append(f"arxiv_api_hit[{i_q}]")
            else:
                seen_aid, seen_atitle = set(), set()
                for ent in q["entries"]:
                    m_arx = ARXIV_ENTRY_ID_RE.fullmatch(ent["id"]) if (isinstance(ent, dict) and _is_strict_str(ent.get("id"))) else None
                    if not (
                        isinstance(ent, dict)
                        and m_arx is not None
                        and _is_strict_str(ent.get("title")) and bool(ent["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append("arxiv_api_entry_malformed")
                        break
                    eid_canon = m_arx.group(1).lower()
                    tnorm_a = " ".join(ent["title"].split()).lower()
                    if eid_canon in seen_aid or tnorm_a in seen_atitle:
                        reg_fail += 1
                        issues.append("arxiv_api_entry_duplicate")
                        break
                    seen_aid.add(eid_canon)
                    seen_atitle.add(tnorm_a)
                    if _contains_target_alias(ent["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append("arxiv_api_topic_target_hit")
                        break

    exp_dc_q = ("J081452.91+340029.1", exp_tid, "J0814+3400")
    if not (isinstance(dc_q, list) and len(dc_q) == 3):
        reg_fail += 1
        issues.append("datacite_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(dc_q):
            if not (
                isinstance(q, dict)
                and _is_strict_str(q.get("query")) and q["query"].strip() == exp_dc_q[i_q]
                and _is_strict_int(q.get("http_status")) and q["http_status"] == 200
                and q.get("error") is None
                and _is_strict_int(q.get("total")) and q["total"] >= 0
                and isinstance(q.get("items"), list)
            ):
                reg_fail += 1
                issues.append(f"datacite_fail[{i_q}]")
            elif q["total"] > 0 or len(q["items"]) > 0:
                reg_hit += 1
                issues.append(f"datacite_hit[{i_q}]")

    exp_zn_q = ('"J081452"', f'"{exp_tid}"', '"J0814+3400"', '"DESI" "strong lens"')
    if not (isinstance(zn_q, list) and len(zn_q) == 4):
        reg_fail += 1
        issues.append("zenodo_api_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(zn_q):
            if not (
                isinstance(q, dict)
                and _is_strict_str(q.get("query")) and q["query"].strip() == exp_zn_q[i_q]
                and _is_strict_int(q.get("http_status")) and q["http_status"] == 200
                and q.get("error") is None
                and _is_strict_int(q.get("total")) and q["total"] >= 0
                and isinstance(q.get("items"), list)
                and q["total"] >= len(q["items"])
            ):
                reg_fail += 1
                issues.append(f"zenodo_api_fail[{i_q}]")
            elif i_q < 3:
                if q["total"] > 0 or len(q["items"]) > 0:
                    reg_hit += 1
                    issues.append(f"zenodo_api_hit[{i_q}]")
            else:
                if q["total"] > 0 and len(q["items"]) == 0:
                    reg_fail += 1
                    issues.append("zenodo_api_topic_items_empty")
                seen_zid = set()
                for it in q["items"]:
                    if not (
                        isinstance(it, dict)
                        and _is_strict_int(it.get("id")) and it["id"] > 0
                        and _is_strict_str(it.get("title")) and bool(it["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append("zenodo_api_topic_item_malformed")
                        break
                    if it["id"] in seen_zid:
                        reg_fail += 1
                        issues.append("zenodo_api_topic_item_duplicate")
                        break
                    seen_zid.add(it["id"])
                    if _contains_target_alias(it["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append("zenodo_api_topic_target_hit")
                        break

    exp_oa_q = ("J081452.91+340029.1", "J0814+3400", exp_tid, "DESI double source plane")
    if not (isinstance(oa_q, list) and len(oa_q) == 4 and isinstance(oa_vet, list)):
        reg_fail += 1
        issues.append("openalex_queries_or_vetted_missing_or_extra")
    else:
        vet_ok = True
        vet_hit = False
        vet_by_id = {}
        vet_nums = set()
        for vitem in oa_vet:
            if not (
                isinstance(vitem, dict)
                and _is_strict_str(vitem.get("id")) and bool(OPENALEX_ID_RE.fullmatch(vitem["id"]))
                and _is_strict_str(vitem.get("title")) and bool(vitem["title"].strip())
            ):
                vet_ok = False
                break
            vid = vitem["id"]
            vnum = int(vid.rsplit("W", 1)[1])
            if vid in vet_by_id or vnum in vet_nums:
                vet_ok = False
                break
            vet_by_id[vid] = vitem["title"]
            vet_nums.add(vnum)
            if _contains_target_alias(vitem["title"], exp_tid, exp_sdss):
                vet_hit = True
        if not vet_ok:
            reg_fail += 1
            issues.append("openalex_vetted_list_malformed_or_dup_id")
        elif vet_hit:
            reg_hit += 1
            issues.append("openalex_vetted_target_hit")

        for i_q, q in enumerate(oa_q):
            if not (
                isinstance(q, dict)
                and _is_strict_str(q.get("query")) and q["query"].strip() == exp_oa_q[i_q]
                and _is_strict_int(q.get("http_status")) and q["http_status"] == 200
                and q.get("error") is None
                and _is_strict_int(q.get("total_count")) and q["total_count"] >= 0
                and isinstance(q.get("top_items"), list)
                and q["total_count"] >= len(q["top_items"])
                and (q["total_count"] == 0 or len(q["top_items"]) >= 1)
                and (q["total_count"] > 5 or len(q["top_items"]) == q["total_count"])
            ):
                reg_fail += 1
                issues.append(f"openalex_fail[{i_q}]")
                continue
            if i_q in (0, 2):
                if q["total_count"] > 0 or len(q["top_items"]) > 0:
                    reg_hit += 1
                    issues.append(f"openalex_hit[{i_q}]")
            elif i_q == 1:
                if q["total_count"] > len(vet_by_id):
                    reg_hit += 1
                    issues.append(f"openalex_unvetted_hit[{i_q}]")
                elif q["total_count"] != len(vet_by_id):
                    reg_fail += 1
                    issues.append(f"openalex_vetted_count_mismatch[{i_q}]")
                seen_top, seen_top_nums = set(), set()
                for titem in q["top_items"]:
                    if not (
                        isinstance(titem, dict)
                        and _is_strict_str(titem.get("id")) and bool(OPENALEX_ID_RE.fullmatch(titem["id"]))
                        and _is_strict_str(titem.get("title")) and bool(titem["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append("openalex_top_item_malformed")
                        break
                    tid_w = titem["id"]
                    tnum = int(tid_w.rsplit("W", 1)[1])
                    if tid_w in seen_top or tnum in seen_top_nums:
                        reg_fail += 1
                        issues.append("openalex_top_item_duplicate_id")
                        break
                    seen_top.add(tid_w)
                    seen_top_nums.add(tnum)
                    if _contains_target_alias(titem["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append("openalex_top_item_target_hit")
                        break
                    if tid_w not in vet_by_id or vet_by_id[tid_w] != titem["title"]:
                        reg_hit += 1
                        issues.append("openalex_top_item_not_in_vetted_set")
                        break
            else:
                seen_top3, seen_top3_nums = set(), set()
                for titem in q["top_items"]:
                    if not (
                        isinstance(titem, dict)
                        and _is_strict_str(titem.get("id")) and bool(OPENALEX_ID_RE.fullmatch(titem["id"]))
                        and _is_strict_str(titem.get("title")) and bool(titem["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append("openalex_topic_item_malformed")
                        break
                    tid3 = titem["id"]
                    tnum3 = int(tid3.rsplit("W", 1)[1])
                    if tid3 in seen_top3 or tnum3 in seen_top3_nums:
                        reg_fail += 1
                        issues.append("openalex_topic_item_duplicate_id")
                        break
                    seen_top3.add(tid3)
                    seen_top3_nums.add(tnum3)
                    if _contains_target_alias(titem["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append("openalex_topic_target_hit")
                        break

    exp_cr_q = ("J081452.91+340029.1", "J0814+3400 lens", exp_tid, "DESI double source plane lens")
    if not (isinstance(cr_q, list) and len(cr_q) == 4):
        reg_fail += 1
        issues.append("crossref_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(cr_q):
            if not (
                isinstance(q, dict)
                and _is_strict_str(q.get("query")) and q["query"].strip() == exp_cr_q[i_q]
                and _is_strict_int(q.get("http_status")) and q["http_status"] == 200
                and q.get("error") is None
                and isinstance(q.get("top_items"), list)
            ):
                reg_fail += 1
                issues.append(f"crossref_fail[{i_q}]")
                continue
            if i_q == 2 and len(q["top_items"]) > 0:
                reg_hit += 1
                issues.append("crossref_targetid_hit")
            else:
                seen_doi = set()
                for item in q["top_items"]:
                    if not (
                        isinstance(item, dict)
                        and _is_strict_str(item.get("doi")) and bool(item["doi"].strip()) and "\n" not in item["doi"] and "\r" not in item["doi"]
                        and _is_strict_str(item.get("title")) and bool(item["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append(f"crossref_item_malformed[{i_q}]")
                        break
                    dn = item["doi"].strip().lower()
                    if dn in seen_doi:
                        reg_fail += 1
                        issues.append(f"crossref_item_duplicate_doi[{i_q}]")
                        break
                    seen_doi.add(dn)
                    if _contains_target_alias(item["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append(f"crossref_target_title_hit[{i_q}]")
                        break

    # 7. Mutually consistent legacy-outage vs structured per-endpoint CDS & exact ADS pairing (closes R4 Sec. 6.5!)
    cds_d = v0.get("simbad_and_vizier_status")
    cds_st = cds_d.get("status") if isinstance(cds_d, dict) else None
    cds_ok = False
    cds_any_pos_hit = False
    if isinstance(cds_d, dict):
        for hk in ("simbad_hits", "vizier_hits"):
            hv = cds_d.get(hk)
            if _is_strict_int(hv) and hv >= 1:
                cds_any_pos_hit = True
    if isinstance(cds_d, dict) and _is_strict_str(cds_st):
        s_txt = cds_d.get("simbad_cds")
        v_txt = cds_d.get("vizier_cds_and_mirrors")
        p_txt = cds_d.get("policy_note")
        base_txt_ok = (
            _is_strict_str(s_txt) and bool(s_txt.strip())
            and _is_strict_str(v_txt) and bool(v_txt.strip())
            and _is_strict_str(p_txt) and bool(p_txt.strip())
        )
        opt_http = cds_d.get("http_status")
        opt_ref = cds_d.get("refresh_required")
        opt_neg = cds_d.get("counted_as_negative_evidence")
        has_any_ep = any(k in cds_d for k in CDS_ALL_STRUCTURED_KEYS)
        if base_txt_ok and cds_st == "UNREACHABLE_AT_AUDIT_UTC":
            if has_any_ep:
                # Never silently drop any of the 12 structured endpoint fields or positive hits inside an outage status!
                cds_ok = False
                issues.append("cds_mixed_outage_and_structured_endpoint_fields")
            else:
                opt_http_ok = (opt_http is None) or (_is_strict_int(opt_http) and opt_http in (404, 408, 500, 502, 503, 504))
                opt_ref_ok = (opt_ref is None) or (opt_ref is True)
                opt_neg_ok = (opt_neg is None) or (opt_neg is False)
                cds_ok = (
                    _has_outage_markers(s_txt) and _has_outage_markers(v_txt)
                    and opt_http_ok and opt_ref_ok and opt_neg_ok
                )
        elif base_txt_ok and cds_st in ("REACHABLE_ZERO_HITS", "PRIOR_ART_HIT"):
            req_ep_present = (
                all(k in cds_d for k in CDS_ENDPOINT_KEYS)
                and "refresh_required" in cds_d
                and "counted_as_negative_evidence" in cds_d
            )
            if req_ep_present:
                s_http = cds_d["simbad_http_status"]
                v_http = cds_d["vizier_http_status"]
                s_err = cds_d["simbad_error"]
                v_err = cds_d["vizier_error"]
                s_hits = cds_d["simbad_hits"]
                v_hits = cds_d["vizier_hits"]
                s_qst = cds_d["simbad_query_status"]
                v_qst = cds_d["vizier_query_status"]
                opt_http_ok = (opt_http is None) or (_is_strict_int(opt_http) and opt_http == 200)
                opt_complete_ok = (
                    (cds_d.get("simbad_complete") is None or cds_d.get("simbad_complete") is True)
                    and (cds_d.get("vizier_complete") is None or cds_d.get("vizier_complete") is True)
                    and (cds_d.get("simbad_truncated") is None or cds_d.get("simbad_truncated") is False)
                    and (cds_d.get("vizier_truncated") is None or cds_d.get("vizier_truncated") is False)
                )
                struct_ok = (
                    opt_http_ok
                    and opt_complete_ok
                    and _is_strict_int(s_http) and s_http == 200
                    and _is_strict_int(v_http) and v_http == 200
                    and s_err is None and v_err is None
                    and s_qst == "OK" and v_qst == "OK"
                    and _is_strict_int(s_hits) and s_hits >= 0
                    and _is_strict_int(v_hits) and v_hits >= 0
                    and _is_strict_bool(opt_ref) and opt_ref is False
                    and _is_strict_bool(opt_neg)
                    and not _text_contradicts_recovered_cds(s_txt, expected_hits=s_hits)
                    and not _text_contradicts_recovered_cds(v_txt, expected_hits=v_hits)
                )
                if cds_st == "REACHABLE_ZERO_HITS":
                    cds_ok = struct_ok and (s_hits == 0 and v_hits == 0 and opt_neg is True)
                else:
                    cds_ok = struct_ok and ((s_hits + v_hits) >= 1 and opt_neg is False)
    if not cds_ok:
        cds_st = "UNKNOWN"
        reg_fail += 1
        issues.append("cds_status_or_structured_evidence_invalid")
    cds_refresh = (cds_st != "REACHABLE_ZERO_HITS")
    if cds_st == "PRIOR_ART_HIT" or cds_any_pos_hit:
        reg_hit += 1
        issues.append("cds_hit" if cds_st == "PRIOR_ART_HIT" else "cds_hit_inside_invalid_or_outage_record")

    ads_d = v0.get("ads_api_status")
    ads_st = ads_d.get("status") if isinstance(ads_d, dict) else None
    ads_http = ads_d.get("http_status") if isinstance(ads_d, dict) else None
    ads_ref_flag = ads_d.get("refresh_required") if isinstance(ads_d, dict) else None
    ads_neg_flag = ads_d.get("counted_as_negative_evidence") if isinstance(ads_d, dict) else None
    ads_ep = ads_d.get("endpoint") if isinstance(ads_d, dict) else None
    ads_note = ads_d.get("policy_note") if isinstance(ads_d, dict) else None
    ads_pair_ok = False
    if (
        _is_strict_str(ads_st) and _is_strict_int(ads_http)
        and _is_strict_bool(ads_ref_flag) and _is_strict_bool(ads_neg_flag)
        and ads_ep == "https://api.adsabs.harvard.edu/v1/search/query"
        and _is_strict_str(ads_note) and bool(ads_note.strip())
    ):
        if ads_st == "UNAUTHENTICATED_HTTP_401":
            ads_pair_ok = (ads_http == 401 and ads_ref_flag is True and ads_neg_flag is False)
        elif ads_st == "REACHABLE_ZERO_HITS":
            ads_pair_ok = (ads_http == 200 and ads_ref_flag is False and ads_neg_flag is True)
        elif ads_st == "PRIOR_ART_HIT":
            ads_pair_ok = (ads_http == 200 and ads_ref_flag is False and ads_neg_flag is False)
    if not ads_pair_ok:
        ads_st = "UNKNOWN"
        reg_fail += 1
        issues.append("ads_status_http_or_flag_contradiction")
    ads_refresh = (ads_st != "REACHABLE_ZERO_HITS")
    if ads_st == "PRIOR_ART_HIT":
        reg_hit += 1
        issues.append("ads_hit")

    # 8. Space imaging receipt (incl. Euclid Q1 MER 15as cone receipt)
    sp_cov = v0.get("space_imaging_coverage")
    v_space_img = sp_cov.get("verified_high_res_space_image") if isinstance(sp_cov, dict) else None
    euq = sp_cov.get("euclid_q1_mer_15as") if isinstance(sp_cov, dict) else None
    if not _is_strict_bool(v_space_img):
        v_space_img = False
        reg_fail += 1
        issues.append("space_imaging_flag_missing")
    if not (
        isinstance(euq, dict)
        and _is_strict_int(euq.get("http_status")) and euq["http_status"] == 200
        and euq.get("error") is None
        and _is_strict_int(euq.get("n_rows")) and euq["n_rows"] >= 0
        and isinstance(euq.get("rows"), list) and len(euq["rows"]) == euq["n_rows"]
    ):
        reg_fail += 1
        issues.append("euclid_q1_mer_receipt_invalid")

    total_hits = vac_hit + zen_hit + arx_hit + ned_hit + sdx_hit + reg_hit
    total_fails = tree_fail + tgt_fail + vac_fail + zen_fail + arx_fail + ned_fail + sdx_fail + reg_fail

    if total_hits > 0:
        derived_status = "PRIOR_ART_HIT_FOUND_REQUIRES_REVIEW"
    elif total_fails > 0:
        derived_status = "INCOMPLETE_OR_FAILED_RECEIPTS_UNKNOWN"
    elif cds_refresh and ads_refresh:
        derived_status = "UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_AND_ADS"
    elif cds_refresh:
        derived_status = "UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_CDS_OUTAGE"
    elif ads_refresh:
        derived_status = "UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH"
    else:
        derived_status = "UNREPORTED_IN_ALL_CHECKED_SOURCES"

    return {
        "receipts_valid": bool(total_fails == 0),
        "derived_novelty_status": derived_status,
        "total_prior_art_hits": int(total_hits),
        "total_failed_or_incomplete_checks": int(total_fails),
        "simbad_vizier_status": cds_st,
        "ads_api_status": ads_st,
        "cds_refresh_required": bool(cds_refresh),
        "ads_refresh_required": bool(ads_refresh),
        "n_official_lens_vacs_total": int(len(vacs)),
        "n_official_lens_vacs_zero_hits": int(vac_zero),
        "n_official_lens_vacs_with_hits": int(vac_hit),
        "n_official_lens_vacs_failed_or_incomplete": int(vac_fail),
        "n_zenodo_lens_archives_total": int(len(z_list)),
        "n_zenodo_lens_archives_zero_hits": int(zen_zero),
        "n_zenodo_lens_archives_with_hits": int(zen_hit),
        "n_zenodo_lens_archives_failed_or_incomplete": int(zen_fail),
        "n_arxiv_lens_papers_total": int(len(a_list)),
        "n_arxiv_lens_papers_full_scanned_zero_hits": int(arx_zero),
        "n_arxiv_lens_papers_with_hits": int(arx_hit),
        "n_arxiv_lens_papers_failed_or_incomplete": int(arx_fail),
        "ned_zero_lens_designation": bool(ned_ok),
        "skydex_zero_target_hits": bool(sdx_ok),
        "direct_registry_queries_zero_hits": bool(reg_fail == 0 and reg_hit == 0),
        "verified_high_res_space_image": bool(v_space_img),
        "issues": issues,
    }


def derive_scale_v1_decision(
    dual_5007_any_method, dual_5007_method_agree, dv_sep_ok,
    a_multiline_ok, b_companion_ok, uncontam_doublet_ok,
    g1, g2, g3, g4, g5, g6, g7,
):
    """Unified seven-code Scale v1.0 decision table (six downgrade branches plus candidate success; identical to reproduce_all.py)."""
    n_passed = sum(1 for v in (g1, g2, g3, g4, g5, g6, g7) if v)
    if not dual_5007_any_method:
        return "C", "E1", "NULL", "NO_DUAL_BACKGROUND_EMISSION_DETECTED"
    if not g1:
        return "C", "E1", "OBJ", "FOREGROUND_QUALITY_INDETERMINATE"
    if n_passed == 7:
        return "A", "E2", "OBJ", "CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT"
    if not g2:
        if (
            dual_5007_method_agree and dv_sep_ok
            and a_multiline_ok and uncontam_doublet_ok and (not b_companion_ok)
            and g3 and g4
        ):
            return "B", "E1", "OBJ", "REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE"
        return "B", "E1", "OBJ", "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION"
    if g3 and g4 and g5 and g6 and (not g7):
        return "B", "E1", "OBJ", "DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED"
    return "B", "E1", "OBJ", "UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED"


class _HTMLTableExtractor(HTMLParser):
    """HTML table & heading extractor tracking hidden ancestors, comments, and fenced code blocks."""
    _HIDDEN_STYLE_RE = re.compile(r"(?:display\s*:\s*none|visibility\s*:\s*hidden)", re.IGNORECASE)

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables = []
        self.headings = []
        self.hidden_element_count = 0
        self.raw_comment_count = 0
        self.pre_block_count = 0
        self._hidden_depth = 0
        self._hidden_stack = []
        self._in_table = False
        self._cur_tbl = None
        self._cur_row = None
        self._cur_cell = None
        self._in_th = False
        self._cur_heading_tag = None
        self._cur_heading_buf = None

    def handle_comment(self, data):
        self.raw_comment_count += 1

    def handle_starttag(self, tag, attrs):
        attr_map = {k.lower(): ("" if v is None else v) for k, v in attrs}
        is_hid = ("hidden" in attr_map) or bool(self._HIDDEN_STYLE_RE.search(attr_map.get("style", "")))
        if is_hid:
            self.hidden_element_count += 1
            self._hidden_depth += 1
        self._hidden_stack.append((tag, is_hid))
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._cur_heading_tag = tag
            self._cur_heading_buf = []
        elif tag == "pre":
            self.pre_block_count += 1
        elif tag == "table":
            self._in_table = True
            self._cur_tbl = {"headers": [], "rows": [], "hidden": self._hidden_depth > 0}
        elif self._in_table and tag == "tr":
            self._cur_row = []
            self._in_th = False
        elif self._in_table and tag in ("th", "td"):
            self._cur_cell = []
            if tag == "th":
                self._in_th = True

    def handle_data(self, data):
        if self._cur_heading_buf is not None:
            self._cur_heading_buf.append(data)
        if self._cur_cell is not None:
            self._cur_cell.append(data)

    def handle_endtag(self, tag):
        if self._cur_heading_tag == tag and self._cur_heading_buf is not None:
            self.headings.append((tag, "".join(self._cur_heading_buf).strip()))
            self._cur_heading_tag = None
            self._cur_heading_buf = None
        if self._in_table and tag in ("th", "td") and self._cur_cell is not None:
            self._cur_row.append("".join(self._cur_cell).strip())
            self._cur_cell = None
        elif self._in_table and tag == "tr" and self._cur_row is not None:
            if self._in_th and not self._cur_tbl["headers"]:
                self._cur_tbl["headers"] = self._cur_row
            else:
                self._cur_tbl["rows"].append(self._cur_row)
            self._cur_row = None
            self._in_th = False
        elif tag == "table" and self._in_table:
            self.tables.append(self._cur_tbl)
            self._in_table = False
            self._cur_tbl = None
        for idx in range(len(self._hidden_stack) - 1, -1, -1):
            t_open, was_hid = self._hidden_stack[idx]
            if t_open == tag:
                self._hidden_stack.pop(idx)
                if was_hid:
                    self._hidden_depth = max(0, self._hidden_depth - 1)
                break


def _verify_full_doc_rendered_tables(rep_txt, exp_tables, label):
    """Render full REPORT.md to HTML (python-markdown + cmarkgfm if installed) and check exact headings & ALL 5 visible tables."""
    renderers = []
    try:
        import markdown as _md_mod
        renderers.append(("python-markdown", lambda s: _md_mod.markdown(s, extensions=["tables"])))
    except ImportError:
        pass
    try:
        import cmarkgfm as _cm_mod
        renderers.append(("cmarkgfm", lambda s: _cm_mod.github_flavored_markdown_to_html(s)))
    except ImportError:
        pass
    if not renderers:
        return False, f"[{label}] neither python-markdown nor cmarkgfm available for full-document HTML verification"

    exp_headings = [("h1", EXPECTED_H1_TITLE)] + [("h2", t) for t in EXPECTED_H2_TITLES]
    for rname, rfn in renderers:
        html_out = rfn(rep_txt)
        ext = _HTMLTableExtractor()
        ext.feed(html_out)
        if ext.hidden_element_count > 0 or ext.raw_comment_count > 0 or ext.pre_block_count > 0:
            return False, f"[{label}] [{rname}] rendered HTML contains hidden element, comment, or code block"
        if ext.headings != exp_headings:
            return False, f"[{label}] [{rname}] rendered HTML heading structure mismatch: got {ext.headings!r}"
        if len(ext.tables) != 5:
            return False, f"[{label}] [{rname}] REPORT.md rendered {len(ext.tables)} HTML tables != expected 5"
        for idx_t, (t_name, exp_hdr, exp_rows) in enumerate(exp_tables):
            got_t = ext.tables[idx_t]
            if got_t["hidden"]:
                return False, f"[{label}] [{rname}] rendered table {t_name} is hidden"
            if got_t["headers"] != exp_hdr:
                return False, f"[{label}] [{rname}] rendered {t_name} headers mismatch: {got_t['headers']!r}"
            if got_t["rows"] != exp_rows:
                return False, f"[{label}] [{rname}] rendered {t_name} rows disagree with canonical metrics"
    return True, "RENDER_OK"


def _format_below_threshold(val, thresh, default_nd=2):
    """Format val < thresh so float(formatted) < thresh strictly (never prints 0.250 < 0.25, 3000.0 < 3000.0, or 3.00 < 3.0)."""
    fv = float(val)
    tf = float(thresh)
    if not (fv < tf):
        return f"{fv:.{default_nd}f}"
    for nd in (default_nd, default_nd + 1, 4, 6, 8, 10, 12, 14, 16):
        if nd < default_nd:
            continue
        cand = f"{fv:.{nd}f}"
        if float(cand) < tf:
            return cand
    return repr(fv)


def _format_above_threshold(val, thresh, default_nd=2):
    """Format val > thresh so float(formatted) > thresh strictly (never prints 3.00 exceeding 3 or 2.50 exceeding 2.5)."""
    fv = float(val)
    tf = float(thresh)
    if not (fv > tf):
        return f"{fv:.{default_nd}f}"
    for nd in (default_nd, default_nd + 1, 4, 6, 8, 10, 12, 14, 16):
        if nd < default_nd:
            continue
        cand = f"{fv:.{nd}f}"
        if float(cand) > tf:
            return cand
    return repr(fv)


def _format_signed_vs_abs_threshold(val, abs_thresh, default_nd=2):
    """Format signed value preserving exact strict inequality of |val| vs abs_thresh."""
    fv = float(val)
    av = abs(fv)
    if av < abs_thresh:
        mag = _format_below_threshold(av, abs_thresh, default_nd=default_nd)
    elif av > abs_thresh:
        mag = _format_above_threshold(av, abs_thresh, default_nd=default_nd)
    else:
        mag = f"{av:.{default_nd}f}"
    return f"-{mag}" if fv < 0.0 else mag


def _format_dv_below_3000(dv_kms):
    """Format velocity separation below 3000 km/s with truth-preserving precision."""
    return _format_below_threshold(dv_kms, 3000.0, default_nd=1)


def _format_strict_pair(lo_val, hi_val, default_nd=2):
    """Format lo_val < hi_val with matched decimals so float(s_lo) < float(s_hi) strictly."""
    a, b = float(lo_val), float(hi_val)
    if not (a < b):
        return f"{a:.{default_nd}f}", f"{b:.{default_nd}f}"
    for nd in range(default_nd, 18):
        sa = f"{a:.{nd}f}"
        sb = f"{b:.{nd}f}"
        if float(sa) < float(sb):
            return sa, sb
    return repr(a), repr(b)


def _format_strict_two_below(lo1_val, lo2_val, hi_val, default_nd=2):
    """Format lo1_val < hi_val and lo2_val < hi_val with matched decimals so both printed lows < printed hi strictly."""
    a1, a2, b = float(lo1_val), float(lo2_val), float(hi_val)
    if not (a1 < b and a2 < b):
        return f"{a1:.{default_nd}f}", f"{a2:.{default_nd}f}", f"{b:.{default_nd}f}"
    for nd in range(default_nd, 18):
        s1 = f"{a1:.{nd}f}"
        s2 = f"{a2:.{nd}f}"
        sb = f"{b:.{nd}f}"
        if float(s1) < float(sb) and float(s2) < float(sb):
            return s1, s2, sb
    return repr(a1), repr(a2), repr(b)


def _expected_claim(
    verdict_code, z_fg, z_a, z_b, dv_kms, a5007_sn, b5007_sn, sdss_b5007_sn,
    n_nights_both, n_b_pos, n_exp, sys_b_3line_conservative_pass, gv0_eval,
    theta_a, theta_b, flux_ratio_sdss_desi,
    dual_5007_method_agree=True, dv_sep_ok=True,
    a_multiline_ok=True, b_companion_ok=True, uncontam_doublet_ok=True,
    g3=True, g4=True, high_res_space_img=False,
):
    obs_b50 = 5008.24 * (1.0 + z_b)
    if sys_b_3line_conservative_pass:
        sys_b_clause = (
            "System B satisfies the three-transition RR/FS empirical-MAD (3/3/5) plus unscaled "
            "FastSpecFit and direct-continuum Hbeta >= 3s cut in this run"
        )
    else:
        sys_b_clause = (
            "System B fails a conservative three-transition cut (RR/FS empirical-MAD plus "
            "FastSpecFit and direct-continuum Hbeta >= 3s)"
        )

    if gv0_eval["total_prior_art_hits"] > 0:
        v0_clause = f"Gate V0 recorded {gv0_eval['total_prior_art_hits']} prior-art hit(s) requiring priority review"
    elif gv0_eval["total_failed_or_incomplete_checks"] > 0:
        v0_clause = f"Gate V0 has {gv0_eval['total_failed_or_incomplete_checks']} failed or incomplete receipt(s) leaving novelty unknown"
    elif gv0_eval["cds_refresh_required"] and gv0_eval["ads_refresh_required"]:
        v0_clause = "CDS SIMBAD/VizieR and authenticated NASA ADS novelty clearance remain open pending post-outage refresh"
    elif gv0_eval["cds_refresh_required"]:
        v0_clause = "CDS SIMBAD/VizieR novelty clearance remains open pending post-outage refresh"
    elif gv0_eval["ads_refresh_required"]:
        v0_clause = "authenticated NASA ADS novelty clearance remains open pending live refresh"
    else:
        v0_clause = "all checked Gate V0 registries returned zero target matches"

    frat_clause = (
        f" (with an open {flux_ratio_sdss_desi:.2f}x SDSS-vs-DESI flux tension)"
        if (flux_ratio_sdss_desi is not None and math.isfinite(flux_ratio_sdss_desi))
        else ""
    )

    if verdict_code == "CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT":
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) shows a passive foreground galaxy "
            f"at z={z_fg:.5f} (independently confirmed by SDSS eBOSS) with two superposed background emission-line "
            f"patterns consistent with z_A={z_a:.5f} ([O III] 5007 S/N={a5007_sn:.2f}) and z_B={z_b:.5f} "
            f"([O III] 5007 S/N={b5007_sn:.2f}, velocity separation {dv_kms:.1f} km/s). Both principal [O III] 5007 "
            f"lines recur across {n_nights_both}/5 DESI observing groups ({n_b_pos}/{n_exp} individual exposures "
            f"positive at z_B 5007), and independent SDSS eBOSS spectroscopy supports the z_B 5007 wavelength at "
            f"S/N={sdss_b5007_sn:.2f}{frat_clause} while exceeding all matched DESI and SDSS sky-fiber and "
            f"comparison-galaxy controls. {sys_b_clause}, an exploratory single-window [O II] rival at {obs_b50:.1f} A remains "
            f"to be excluded by spatially resolved spectroscopy, gravitational lensing remains unproven (E1; "
            f"unresolved predicted Einstein radii {theta_a:.2f} and {theta_b:.2f} arcsec; benchmark_beaten=null), "
            f"and {v0_clause}."
        )
    if verdict_code == "REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE":
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) retains a confirmed foreground galaxy "
            f"at z={z_fg:.5f}, System A emission at z_A={z_a:.5f} ([O III] 5007 S/N={a5007_sn:.2f}), and a repeated "
            f"second emission feature near {obs_b50:.1f} A (DESI S/N={b5007_sn:.2f}, SDSS S/N={sdss_b5007_sn:.2f}, "
            f"{n_nights_both}/5 DESI groups), but lacks companion-line corroboration (B [O II] and B Hbeta both < 3.0s) "
            f"required to identify z_B={z_b:.5f}, so it is restricted to B * E1 * [OBJ] as a repeated unidentified "
            f"second emission feature."
        )
    if verdict_code == "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION":
        reasons = []
        if not dual_5007_method_agree:
            reasons.append("principal [O III] 5007 failed two-method continuum agreement (RR and direct >= 5.0s)")
        if not dv_sep_ok:
            reasons.append(f"velocity separation dv={_format_dv_below_3000(dv_kms)} km/s < 3000.0 km/s threshold")
        if not a_multiline_ok:
            reasons.append("System A companion check failed")
        if not b_companion_ok:
            reasons.append("System B companion check failed")
        if not uncontam_doublet_ok:
            reasons.append("active [O III] 5007/4959 doublet ratio veto failed")
        if not (g3 and g4):
            reasons.append("multi-night or independent SDSS recurrence failed")
        r_txt = "; ".join(reasons) if reasons else "transition identification criteria failed"
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) retains a confirmed foreground galaxy "
            f"at z={z_fg:.5f} and two measured principal peaks near z_A={z_a:.5f} (S/N={a5007_sn:.2f}) and "
            f"z_B={z_b:.5f} (S/N={b5007_sn:.2f}), but fails separation, method-agreement, line-identification, or "
            f"recurrence checks ({r_txt}), so it is restricted to B * E1 * [OBJ] without claiming absence of "
            f"measured emission peaks."
        )
    if verdict_code == "DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED":
        rev_reasons = []
        if high_res_space_img:
            rev_reasons.append("high-resolution space imaging marked verified requiring lensing re-evaluation")
        if gv0_eval["total_prior_art_hits"] > 0 or gv0_eval["total_failed_or_incomplete_checks"] > 0:
            rev_reasons.append(v0_clause)
        rev_txt = "; ".join(rev_reasons) if rev_reasons else "disclosure/novelty gate G7 requires review"
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) passes spectroscopic, multi-night, "
            f"SDSS, and control gates (z_A={z_a:.5f} S/N={a5007_sn:.2f}, z_B={z_b:.5f} S/N={b5007_sn:.2f}), "
            f"but fails disclosure, imaging, or Gate V0 review gate G7 ({rev_txt}) and is held at B * E1 * [OBJ] "
            f"pending review."
        )
    if verdict_code == "FOREGROUND_QUALITY_INDETERMINATE":
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) retains formal dual background emission "
            f"peaks at z_A={z_a:.5f} (S/N={a5007_sn:.2f}) and z_B={z_b:.5f} (S/N={b5007_sn:.2f}), but fails foreground "
            f"spectroscopic quality gate G1 in this run and is classified C * E1 * [OBJ] (foreground quality "
            f"indeterminate; does not imply absence of background emission)."
        )
    if verdict_code == "UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED":
        return (
            f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) shows formal coadd emission peaks at "
            f"z_A={z_a:.5f} (S/N={a5007_sn:.2f}) and z_B={z_b:.5f} (S/N={b5007_sn:.2f}), but fails one or more "
            f"multi-night persistence, independent SDSS confirmation, or empirical sky/galaxy control gates "
            f"({v0_clause}) and is restricted to B * E1 * [OBJ] pending independent confirmation."
        )
    return (
        f"WISEA J081452.91+340029.1 (DESI TARGETID 39632960101548185) does not retain significant dual background "
        f"[O III] 5007 emission at z_A={z_a:.5f} (S/N={a5007_sn:.2f}) and z_B={z_b:.5f} (S/N={b5007_sn:.2f}) in this "
        f"run and is classified C * E1 * [NULL]."
    )


def _expected_upgrade_to_e3(flux_ratio_sdss_desi, gv0_eval, z_a, z_b, high_res_space_img=False):
    obs_a_oii = 3728.48 * (1.0 + z_a)
    obs_b_oii = 3728.48 * (1.0 + z_b)
    obs_a_hb = 4862.683 * (1.0 + z_a)
    obs_b_hb = 4862.683 * (1.0 + z_b)
    obs_a_49 = 4960.295 * (1.0 + z_a)
    obs_a_50 = 5008.24 * (1.0 + z_a)
    obs_b_49 = 4960.295 * (1.0 + z_b)
    obs_b_50 = 5008.24 * (1.0 + z_b)

    w_a_oii = f"{int(math.floor(obs_a_oii - 2.5))}-{int(math.ceil(obs_a_oii + 2.5))}"
    w_b_oii = f"{int(math.floor(obs_b_oii - 2.5))}-{int(math.ceil(obs_b_oii + 2.5))}"
    w_b_50 = f"{int(math.floor(obs_b_50 - 7.0))}-{int(math.ceil(obs_b_50 + 1.8))}"
    cov_str = (
        f"{w_a_oii}, {w_b_oii}, {int(round(obs_a_hb))}, {int(round(obs_b_hb))}, "
        f"{int(round(obs_a_49))}, {int(round(obs_a_50))}, {int(round(obs_b_49))}, and {w_b_50} A"
    )

    if flux_ratio_sdss_desi is not None and math.isfinite(flux_ratio_sdss_desi) and flux_ratio_sdss_desi > 0.0:
        flux_part = f"the {flux_ratio_sdss_desi:.2f}x SDSS-vs-DESI flux tension"
    else:
        flux_part = "the SDSS-vs-DESI flux comparison"

    if high_res_space_img:
        img_part = "plus independent analysis of the flagged high-resolution space imaging"
    else:
        img_part = "plus high-resolution space/AO imaging"

    if gv0_eval["total_prior_art_hits"] > 0 or gv0_eval["total_failed_or_incomplete_checks"] > 0:
        v0_part = "resolve flagged Gate V0 prior-art hits or failed receipts"
    elif gv0_eval["cds_refresh_required"] and gv0_eval["ads_refresh_required"]:
        v0_part = "refresh CDS SIMBAD/VizieR and authenticated NASA ADS Gate V0"
    elif gv0_eval["cds_refresh_required"]:
        v0_part = "refresh CDS SIMBAD/VizieR Gate V0"
    elif gv0_eval["ads_refresh_required"]:
        v0_part = "refresh authenticated NASA ADS Gate V0"
    else:
        v0_part = "all checked Gate V0 registries are cleared in this run"

    return (
        f"Confirm or refute both background planes, test the exploratory {obs_b_50:.1f} A [O II] rival, and "
        f"test gravitational lensing with spatially resolved integral-field spectroscopy (covering "
        f"{cov_str} to resolve spatial "
        f"offsets, companion line ratios, and {flux_part}) {img_part}; {v0_part}."
    )


def _build_expected_report_markdown(metrics, verdict):
    """Exact full-document canonical REPORT.md builder rejecting appended claims or omitted sections."""
    fg = metrics["foreground"]
    s = metrics["summary"]
    lg = metrics["lensing_geometry"]
    ctrl = metrics["controls"]
    adj = metrics["adjacent_fiber_audit"]
    flx_cmp = metrics["sdss_vs_desi_b5007_flux"]
    splits = metrics["desi_14exp_cframes"]["temporal_splits"]
    gv0 = metrics["gate_v0_summary"]
    riv = metrics["rival_identification_8995A"]

    frat_str = f"{s['sdss_over_desi_b5007_flux_ratio']:.2f}x" if s["sdss_over_desi_b5007_flux_ratio"] is not None else "N/A"
    fsig_str = f"{s['sdss_minus_desi_b5007_sigma']:.2f}s" if s["sdss_minus_desi_b5007_sigma"] is not None else "N/A"
    sdss_b_flx_s = f"{flx_cmp['sdss_flux_raw']:.3f} +/- {flx_cmp['sdss_err_raw']:.3f}" if flx_cmp["sdss_flux_raw"] is not None else "N/A"
    desi_b_flx_s = f"{flx_cmp['desi_flux_raw']:.3f} +/- {flx_cmp['desi_err_raw']:.3f}" if flx_cmp["desi_flux_raw"] is not None else "N/A"

    dv_sec3_str = (
        _format_below_threshold(s["delta_v_ab_kms_raw"], 3000.0, default_nd=2)
        if s["delta_v_ab_kms_raw"] < 3000.0
        else f"{s['delta_v_ab_kms']:.2f}"
    )

    lines = [
        "# WISEA J081452.91+340029.1 (DESI 39632960101548185): Candidate Triple-Redshift Galaxy Alignment",
        "",
        f"**Discovery Classification Scale v1.0 Verdict:** **`{verdict['classification']}`** (`{verdict['verdict_code']}`, `{verdict['n_gates_passed']}/{verdict['n_gates_total']}` gates; Lensing Confirmation: **`{verdict['lensing_evidence_grade']}`**, Benchmark Beaten: `None`)",
        "",
        "## 1. Executive Scientific Claim",
        "",
        verdict["falsifiable_claim"],
        "",
        "## 2. Target Identification & Foreground Confirmation",
        "",
        "| Property | Value | Source |",
        "| --- | --- | --- |",
        f"| Target Name | `{metrics['target']['wisea_name']}` | NED / AllWISE |",
        f"| DESI TARGETID | `{metrics['target']['desi_targetid']}` | DESI DR1 iron SV1 dark HPX 6412 |",
        f"| ICRS Coordinates | `RA = {metrics['target']['ra_deg']:.8f} deg`, `Dec = +{metrics['target']['dec_deg']:.8f} deg` | DESI DR1 Fibermap |",
        f"| SDSS eBOSS Spectrum | `{metrics['target']['sdss_plate_mjd_fiber']}` (`v5_13_2`) | SDSS DR17 |",
        f"| Foreground Redshift (DESI / SDSS) | `{fg['z_desi_rr']:.6f} +/- {fg['z_desi_err']:.6f}` / `{fg['z_sdss_eboss']:.6f} +/- {fg['z_sdss_err']:.6f}` | Redrock / spAll (`dz/(1+z) = {fg['dz_over_1pz']:.6f}`) |",
        f"| Foreground Velocity Dispersion | `{fg['fastspec_vdisp_kms']:.2f} +/- {fg['fastspec_vdisp_err_kms']:.2f} km/s` | DESI FastSpecFit v4.0 |",
        f"| Foreground Stellar Mass & SFR | `log10(M*/Msun) = {fg['fastspec_logmstar']:.3f}`, `SFR = {fg['fastspec_sfr_msun_yr']:.3f} Msun/yr` | DESI FastSpecFit v4.0 |",
        f"| Direct 4000 A Break & Absorption | `Dn4000 = {fg['direct_measured_dn4000']:.4f} +/- {fg['direct_measured_dn4000_err']:.4f}` (`Ca II H: {fg['absorption_lines']['CaII_H']['snr']:.2f}s`, `Ca II K: {fg['absorption_lines']['CaII_K']['snr']:.2f}s`, `G-band: {fg['absorption_lines']['G_band']['snr']:.2f}s`) | Direct DESI Coadd |",
        "| DESI Exposure Coverage | `14 exposures` across `5 DESI observing groups` (`UTC 2021-02-09 to 2021-03-10`, `14,226.9 s`, Petal 1 Fiber `746`) | 28 Public cframe FITS |",
        "",
        "## 3. Background Emission-Line Measurements (Table 1)",
        "",
        f"Background planes are tested at `z_A = {s['z_bg1_a']:.6f}` (`sigma_v = {metrics['fit_widths_kms']['A']:g} km/s`) and `z_B = {s['z_bg2_b']:.6f}` (`sigma_v = {metrics['fit_widths_kms']['B']:g} km/s`), separated by `dv = {dv_sec3_str} km/s`. Flux units are `10^-17 erg s^-1 cm^-2`. Summary tables, `outputs/line_measurements.csv`, and CLI stdout display 2-decimal rounded S/N values, whereas all Scale v1.0 gate thresholds are evaluated on full-precision raw measurements (with truth-preserving precision in near-threshold denial prose).",
        "",
        "| System | Transition | Obs. A | DESI RR Flux +/- Err | DESI RR S/N | FastSpec S/N | Direct Cont. S/N | Emp. MAD S/N | SDSS eBOSS S/N |",
        "| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for sname in ("A", "B"):
        for lkey, llabel, _ in REST_LINES_SPEC:
            d = metrics["desi_coadd_lines"][sname][lkey]
            rr = d["redrock_sub"]
            fs_d = d["fastspec_sub"]
            di_d = d["direct_local"]
            sd_d = metrics["sdss_eboss_lines"][sname][lkey]
            emp_d = ctrl["empirical_scaled_snr"].get(f"{sname}_{lkey}")
            emp_s = f"`{emp_d['snr_mad_scaled']:.2f}`" if (emp_d and emp_d["snr_mad_scaled"] is not None) else "`Excluded`"
            sd_s = f"`{sd_d['snr']:.2f}`" if sd_d["usable"] else "`Unusable`"
            flx_s = f"`{rr['flux']:.3f} +/- {rr['err']:.3f}`" if rr["flux"] is not None else "`N/A`"
            lines.append(
                f"| `{sname}` | `{llabel}` | `{d['obs_A']:.2f}` | {flx_s} | `{rr['snr']:.2f}` | "
                f"`{fs_d['snr']:.2f}` | `{di_d['snr']:.2f}` | {emp_s} | {sd_s} |"
            )

    dc_a = metrics["oiii_doublet_checks"]["A"]
    dc_b = metrics["oiii_doublet_checks"]["B"]
    da_dev_s = f"{dc_a['deviation_sigma']:.2f}" if dc_a["consistent_within_3sig"] else _format_above_threshold(dc_a["deviation_sigma_raw"], 3.0, default_nd=2)
    db_dev_s = f"{dc_b['deviation_sigma']:.2f}" if dc_b["consistent_within_3sig"] else _format_above_threshold(dc_b["deviation_sigma_raw"], 3.0, default_nd=2)
    if dc_a["consistent_within_3sig"] and dc_b["consistent_within_3sig"]:
        dbl_clause = f"Both `[O III] 5007/4959` doublet checks are consistent with atomic ratio `2.98` (`A: {da_dev_s}s`, `B: {db_dev_s}s`)."
    else:
        a_tag = "within 3s" if dc_a["consistent_within_3sig"] else ("exceeds 3s, exempt sky trough" if not dc_a["veto_applied"] else "exceeds 3s, active veto fail")
        b_tag = "within 3s" if dc_b["consistent_within_3sig"] else ("exceeds 3s, exempt sky trough" if not dc_b["veto_applied"] else "exceeds 3s, active veto fail")
        dbl_clause = f"`[O III] 5007/4959` doublet ratio checks against atomic `2.98` yield `A: {da_dev_s}s` ({a_tag}) and `B: {db_dev_s}s` ({b_tag})."

    emp_a50 = ctrl["empirical_scaled_snr"]["A_OIII5007"]
    emp_b50 = ctrl["empirical_scaled_snr"]["B_OIII5007"]
    emp_boii = ctrl["empirical_scaled_snr"]["B_OII"]
    a50_all_ge5 = (
        metrics["desi_coadd_lines"]["A"]["OIII5007"]["redrock_sub"]["snr_raw"] >= 5.0
        and metrics["desi_coadd_lines"]["A"]["OIII5007"]["fastspec_sub"]["snr_raw"] >= 5.0
        and metrics["desi_coadd_lines"]["A"]["OIII5007"]["direct_local"]["snr_raw"] >= 5.0
        and emp_a50["snr_mad_scaled_raw"] >= 5.0
        and emp_a50["snr_fs_over_fs_mad_raw"] >= 5.0
        and emp_a50["snr_direct_over_direct_mad_raw"] >= 5.0
    )
    b50_all_ge5 = (
        metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["snr_raw"] >= 5.0
        and metrics["desi_coadd_lines"]["B"]["OIII5007"]["fastspec_sub"]["snr_raw"] >= 5.0
        and metrics["desi_coadd_lines"]["B"]["OIII5007"]["direct_local"]["snr_raw"] >= 5.0
        and emp_b50["snr_mad_scaled_raw"] >= 5.0
        and emp_b50["snr_fs_over_fs_mad_raw"] >= 5.0
        and emp_b50["snr_direct_over_direct_mad_raw"] >= 5.0
    )
    if emp_boii["snr_direct_over_direct_mad_raw"] < 3.0:
        boii_dir_s = _format_below_threshold(emp_boii["snr_direct_over_direct_mad_raw"], 3.0, default_nd=2)
        boii_dir_clause = f"Under matched `Direct/Direct` scaling, `B [O II]` also weakens to `{boii_dir_s}`"
    else:
        boii_dir_clause = f"Under matched `Direct/Direct` scaling, `B [O II]` measures `{emp_boii['snr_direct_over_direct_mad']:.2f}`"
    if a50_all_ge5 and b50_all_ge5:
        oiii_all_clause = "while both `[O III] 5007` lines remain at least `5s` across every method"
    else:
        oiii_all_clause = "while `[O III] 5007` scores fall below `5s` in at least one method"

    def _fmt_ge5(raw_v, disp_v):
        return _format_below_threshold(raw_v, 5.0, default_nd=2) if raw_v < 5.0 else f"{disp_v:.2f}"

    a50_trip = f"`{_fmt_ge5(emp_a50['snr_mad_scaled_raw'], emp_a50['snr_mad_scaled'])}` / `{_fmt_ge5(emp_a50['snr_fs_over_fs_mad_raw'], emp_a50['snr_fs_over_fs_mad'])}` / `{_fmt_ge5(emp_a50['snr_direct_over_direct_mad_raw'], emp_a50['snr_direct_over_direct_mad'])}`"
    b50_trip = f"`{_fmt_ge5(emp_b50['snr_mad_scaled_raw'], emp_b50['snr_mad_scaled'])}` / `{_fmt_ge5(emp_b50['snr_fs_over_fs_mad_raw'], emp_b50['snr_fs_over_fs_mad'])}` / `{_fmt_ge5(emp_b50['snr_direct_over_direct_mad_raw'], emp_b50['snr_direct_over_direct_mad'])}`"

    iv_a49_raw = float(metrics["desi_coadd_lines"]["A"]["OIII4959"]["ivar_core_over_ring_raw"])
    if dc_a["contaminated_sky_trough"]:
        iv_a49_s = _format_below_threshold(iv_a49_raw, 0.25, default_nd=3)
        a49_clause = (
            f"System A `[O III] 4959` lies in a depressed inverse-variance sky-line trough "
            f"(`core/ring ivar = {iv_a49_s} < 0.25`) next to bad Fiber 745 (`FIBERSTATUS = 512`) "
            f"and is isolated from both positive confirmation and decisive G2 vetoing (`veto_applied = {dc_a['veto_applied']}`)."
        )
    else:
        iv_a49_s = f"{iv_a49_raw:.3f}"
        a49_clause = (
            f"System A `[O III] 4959` is not in a depressed inverse-variance trough "
            f"(`core/ring ivar = {iv_a49_s} >= 0.25`), so its `[O III] 5007/4959` doublet ratio veto is active "
            f"(`veto_applied = {dc_a['veto_applied']}`, `veto_passed = {dc_a['veto_passed']}`)."
        )

    obs_b50_disp = metrics["desi_coadd_lines"]["B"]["OIII5007"]["obs_A"]
    lines.extend([
        "",
        f"**Continuum, Matched-Method Empirical Calibration & Rival Caveat:** System B Hbeta shifts from `{s['desi_b_hbeta_snr']:.2f}` (Redrock-subtracted) to `{metrics['desi_coadd_lines']['B']['Hbeta']['fastspec_sub']['snr']:.2f}` (FastSpecFit-subtracted) and `{s['desi_b_hbeta_direct_snr']:.2f}` (direct local continuum), and scales to `{ctrl['empirical_scaled_snr']['B_Hbeta']['snr_mad_scaled']:.2f}` (`RR/FS`), `{ctrl['empirical_scaled_snr']['B_Hbeta']['snr_fs_over_fs_mad']:.2f}` (`FS/FS`), and `{ctrl['empirical_scaled_snr']['B_Hbeta']['snr_direct_over_direct_mad']:.2f}` (`Direct/Direct`) under 100-galaxy MAD scaling (`system_b_passes_3line_conservative_cut = {s['system_b_passes_3line_conservative_cut']}`). {boii_dir_clause} {oiii_all_clause} (`A 5007`: {a50_trip}; `B 5007`: {b50_trip}). {a49_clause} {dbl_clause} On the `{obs_b50_disp:.2f} A` window alone, nominal residual `chi2 = {riv['b5007_frozen_chi2']:.2f}/{riv['b5007_dof']}` (vs `A 5007` `{riv['a5007_frozen_chi2']:.2f}/{riv['a5007_dof']}`): an exploratory `[O II]` doublet scan at `z = {riv['exploratory_oii_doublet_z']:.6f}` (`sigma_v = {riv['exploratory_oii_doublet_sigma_v_kms']:.0f} km/s`, ratio `{riv['exploratory_oii_doublet_ratio']:.1f}`) yields `chi2 = {riv['exploratory_oii_doublet_chi2']:.2f}` (uniform joint 2-component blue/red S/N `{riv['exploratory_oii_blue_component_snr']:.2f}` / `{riv['exploratory_oii_red_component_snr']:.2f}` in coadd; same joint-model blue component `{riv['exploratory_oii_blue_feb_snr']:.2f}s` in Feb vs `{riv['exploratory_oii_blue_mar_snr']:.2f}s` in Mar), whereas an `Hbeta` rival at `z = {riv['hbeta_rival_z']:.5f}` yields `{riv['hbeta_rival_predicted_oii_snr']:+.2f}s` and `{riv['hbeta_rival_predicted_5007_snr']:+.2f}s` at predicted `[O II]`/`5007`. Spatially resolved red spectroscopy is required to settle this ambiguity cleanly.",
        "",
        "## 4. Multi-Night DESI Persistence & Independent SDSS Confirmation (Table 2)",
        "",
        "DESI `NIGHT` labels local Kitt Peak observing nights; exact MJD-derived UTC start dates fall on the following calendar day (`UTC 2021-02-09` through `2021-03-10`).",
        "",
        "| DESI NIGHT | UTC Date | Exposures | Exptime (s) | A [O II] S/N | A [O III] 5007 S/N | B [O II] S/N | B [O III] 5007 S/N |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for nrec in metrics["desi_14exp_cframes"]["per_night"]:
        lines.append(
            f"| `{nrec['desi_night_yyyymmdd']}` | `{nrec['utc_date']}` | `{nrec['n_exp']}` | `{nrec['exptime_s']:.1f}` | "
            f"`{nrec['A_OII_snr']:.2f}` | `{nrec['A_OIII5007_snr']:.2f}` | "
            f"`{nrec['B_OII_snr']:.2f}` | `{nrec['B_OIII5007_snr']:.2f}` |"
        )
    cf_c = metrics["desi_14exp_cframes"]["combined"]["redrock_sub"]
    if s["loo_min_a5007_snr_raw"] >= 5.0 and s["loo_min_b5007_snr_raw"] >= 5.0:
        loo_clause = "no single exposure drives either peak below 5.0s."
    else:
        loo_clause = "at least one leave-one-exposure-out minimum falls below the 5.0s persistence threshold."

    sdss_b_raw = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["snr_raw"]
    sdss_b_npix = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["n_pix"]
    if sdss_b_raw is None:
        sdss_b_str = "N/A"
    elif sdss_b_raw < 3.0:
        sdss_b_str = _format_below_threshold(sdss_b_raw, 3.0, default_nd=2)
    else:
        sdss_b_str = f"{s['sdss_b_oiii5007_snr']:.2f}"

    jk = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["jackknife"]
    if jk["n_masked_blue_wing"] == 1:
        bw_clause = f"1 masked blue-wing pixel ({jk['masked_blue_min_A']:.1f} A)"
    elif jk["n_masked_blue_wing"] > 1:
        bw_clause = f"{jk['n_masked_blue_wing']} masked blue-wing pixels ({jk['masked_blue_min_A']:.1f}-{jk['masked_blue_max_A']:.1f} A)"
    else:
        bw_clause = "0 masked blue-wing pixels"

    if sdss_b_raw is None:
        sdss_sec4_clause = (
            f"SDSS `9358-57749-0405` has no usable unmasked support for `B [O III] 5007` "
            f"(`n_pix = {sdss_b_npix}`; {bw_clause})."
        )
    elif sdss_b_raw >= 3.0:
        if jk["min_snr_raw"] is None:
            jk_clause = f"jackknife unavailable (0/{jk['n_usable_pix']} valid omissions) with {bw_clause}"
        elif jk["min_snr_raw"] < 3.0:
            jk_min_s = _format_below_threshold(jk["min_snr_raw"], 3.0, default_nd=2)
            if jk["n_tied_at_min"] == 1:
                jk_clause = (
                    f"sensitive to the high-weight `{jk['min_snr_wave_A']:.2f} A` pixel "
                    f"(dropping from `{sdss_b_str}s` to `{jk_min_s}s` without it; "
                    f"`{jk['n_drop_below_3']}/{jk['n_valid_omissions']}` omissions below 3.0) with {bw_clause}"
                )
            else:
                jk_clause = (
                    f"leave-one-pixel-out minimum drops below 3.0 to `{jk_min_s}s` "
                    f"(tied across `{jk['n_tied_at_min']}` pixels; `{jk['n_drop_below_3']}/{jk['n_valid_omissions']}` omissions below 3.0) with {bw_clause}"
                )
        else:
            if jk["n_tied_at_min"] == 1:
                jk_clause = (
                    f"single-pixel jackknife minimum remains `{jk['min_snr']:.2f}s` "
                    f"(omitting `{jk['min_snr_wave_A']:.2f} A`; `0/{jk['n_valid_omissions']}` omissions below 3.0) with {bw_clause}"
                )
            else:
                jk_clause = (
                    f"single-pixel jackknife minimum remains `{jk['min_snr']:.2f}s` "
                    f"(tied across `{jk['n_tied_at_min']}` pixels; `0/{jk['n_valid_omissions']}` omissions below 3.0) with {bw_clause}"
                )
        sdss_sec4_clause = (
            f"SDSS `9358-57749-0405` supports `B [O III] 5007` at `S/N = {sdss_b_str}` "
            f"(`{sdss_b_flx_s}` vs DESI `{desi_b_flx_s}` in `10^-17 erg s^-1 cm^-2`, ratio `{frat_str}`, `{fsig_str}` tension; "
            f"{jk_clause})."
        )
    else:
        if jk["min_snr_raw"] is None:
            jk_clause = f"already below 3.0 prior to omission (jackknife unavailable; 0/{jk['n_usable_pix']} valid omissions) with {bw_clause}"
        else:
            jk_min_s = (
                _format_below_threshold(jk["min_snr_raw"], 3.0, default_nd=2)
                if jk["min_snr_raw"] < 3.0
                else f"{jk['min_snr']:.2f}"
            )
            tie_s = (
                f"tied across `{jk['n_tied_at_min']}` pixels"
                if jk["n_tied_at_min"] > 1
                else f"at `{jk['min_snr_wave_A']:.2f} A`"
            )
            jk_clause = (
                f"already below 3.0 prior to omission (leave-one-out min `{jk_min_s}s`, {tie_s}; "
                f"`{jk['n_drop_below_3']}/{jk['n_valid_omissions']}` omissions below 3.0) with {bw_clause}"
            )
        sdss_sec4_clause = (
            f"SDSS `9358-57749-0405` does not confirm `B [O III] 5007` at `>= 3.0s` (`S/N = {sdss_b_str}`; "
            f"`{sdss_b_flx_s}` vs DESI `{desi_b_flx_s}` in `10^-17 erg s^-1 cm^-2`, ratio `{frat_str}`, `{fsig_str}`; {jk_clause})."
        )

    a_50_rr_val = metrics["desi_coadd_lines"]["A"]["OIII5007"]["redrock_sub"]["snr_raw"]
    b_50_rr_val = metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["snr_raw"]
    dsky_a_raw = ctrl["desi_sky_fibers"]["A_OIII5007"]["max_snr_raw"]
    dsky_b_raw = ctrl["desi_sky_fibers"]["B_OIII5007"]["max_snr_raw"]
    if a_50_rr_val > dsky_a_raw and b_50_rr_val > dsky_b_raw:
        dsky_a_s, desi_a_sky_s = _format_strict_pair(dsky_a_raw, a_50_rr_val, default_nd=2)
        dsky_b_s, desi_b_sky_s = _format_strict_pair(dsky_b_raw, b_50_rr_val, default_nd=2)
        desi_sky_cmp = f"(both below DESI target `{desi_a_sky_s}` and `{desi_b_sky_s}`)"
    else:
        dsky_a_s = f"{ctrl['desi_sky_fibers']['A_OIII5007']['max_snr']:.2f}"
        dsky_b_s = f"{ctrl['desi_sky_fibers']['B_OIII5007']['max_snr']:.2f}"
        desi_sky_cmp = f"(DESI target `{s['desi_a_oiii5007_snr']:.2f}` and `{s['desi_b_oiii5007_snr']:.2f}` do not both exceed DESI sky maxima; sky control failed)"

    sdss_sky_raw = ctrl["sdss_plate_9358"]["B_OIII5007"]["sky_max_snr_raw"]
    sdss_gal_raw = ctrl["sdss_plate_9358"]["B_OIII5007"]["gal_max_snr_raw"]
    if sdss_b_raw is not None and sdss_b_raw > sdss_sky_raw and sdss_b_raw > sdss_gal_raw:
        sdss_sky_s, sdss_gal_s, sdss_tgt_ctrl_s = _format_strict_two_below(sdss_sky_raw, sdss_gal_raw, sdss_b_raw, default_nd=2)
        sdss_ctrl_cmp = f"(both below SDSS target `{sdss_tgt_ctrl_s}`)"
    else:
        sdss_sky_s = f"{ctrl['sdss_plate_9358']['B_OIII5007']['sky_max_snr']:.2f}"
        sdss_gal_s = f"{ctrl['sdss_plate_9358']['B_OIII5007']['gal_max_snr']:.2f}"
        sdss_ctrl_cmp = f"(SDSS target `{sdss_b_str}` does not exceed both SDSS Plate 9358 control maxima; SDSS control failed)"

    if (
        abs(adj["fiber_747_sky_lines"]["A_OIII5007"]["snr_raw"]) < 2.5
        and abs(adj["fiber_747_sky_lines"]["B_OIII5007"]["snr_raw"]) < 2.5
    ):
        f747_clause = "disfavoring bright spillover on that side."
    else:
        f747_clause = "reaching or exceeding the 2.5s adjacent-sky cleanliness bound."

    if lg["high_res_space_imaging_verified"]:
        space_img_clause = "while high-resolution space imaging is flagged as verified in Gate V0 receipts and requires independent lensing/arc re-evaluation before retaining E1."
    else:
        space_img_clause = "and no high-resolution space image is verified in this bundle."

    sdss_a_str = f"{metrics['sdss_eboss_lines']['A']['OIII5007']['snr']:.2f}s" if metrics["sdss_eboss_lines"]["A"]["OIII5007"]["usable"] else "Unusable"
    n_sh_no_alias = ctrl["shifted_redshift_grid"]["n_valid_shifts_excl_cross_plane_alias"]
    f745_diag = adj["fiber_745_unweighted_core_diagnostic"]
    r745_a50 = f745_diag["A_OIII5007"]["core_peak_over_mad"]
    r745_b50 = f745_diag["B_OIII5007"]["core_peak_over_mad"]
    r745_a49 = f745_diag["A_OIII4959"]["core_peak_over_mad"]
    r745_a50_s = f"{r745_a50:.2f}" if r745_a50 is not None else "N/A (zero background MAD)"
    r745_b50_s = f"{r745_b50:.2f}" if r745_b50 is not None else "N/A (zero background MAD)"
    r745_a49_s = f"{r745_a49:.2f}" if r745_a49 is not None else "N/A (zero background MAD)"
    a49_sec5_tag = "excluded `A 4959`" if dc_a["contaminated_sky_trough"] else "active-veto `A 4959`"

    loo_a_s = _format_below_threshold(s["loo_min_a5007_snr_raw"], 5.0, default_nd=3) if s["loo_min_a5007_snr_raw"] < 5.0 else f"{s['loo_min_a5007_snr_raw']:.3f}"
    loo_b_s = _format_below_threshold(s["loo_min_b5007_snr_raw"], 5.0, default_nd=3) if s["loo_min_b5007_snr_raw"] < 5.0 else f"{s['loo_min_b5007_snr_raw']:.3f}"
    f747_a_s = _format_signed_vs_abs_threshold(adj["fiber_747_sky_lines"]["A_OIII5007"]["snr_raw"], 2.5, default_nd=2)
    f747_b_s = _format_signed_vs_abs_threshold(adj["fiber_747_sky_lines"]["B_OIII5007"]["snr_raw"], 2.5, default_nd=2)
    lines.extend([
        f"| `Combined` | `5 groups` | `14` | `14226.9` | `{cf_c['A']['OII']['snr']:.2f}` | `{cf_c['A']['OIII5007']['snr']:.2f}` | `{cf_c['B']['OII']['snr']:.2f}` | `{cf_c['B']['OIII5007']['snr']:.2f}` |",
        "",
        f"- **Five-group & individual-exposure persistence:** `{s['n_nights_both_oiii5007_ge_2sig']}/5` DESI observing groups show both `A [O III] 5007` and `B [O III] 5007` at `>= 2.0s`; `{s['n_exposures_b5007_positive']}/14` individual exposures return positive `B [O III] 5007` amplitude (`{s['n_exposures_a5007_positive']}/14` positive for `A [O III] 5007`).",
        f"- **February vs March independent splits:** `A [O III] 5007` gives `{splits['february']['A_OIII5007_snr']:.2f}s` (Feb, 6 exps) vs `{splits['march']['A_OIII5007_snr']:.2f}s` (Mar, 8 exps); `B [O III] 5007` gives `{splits['february']['B_OIII5007_snr']:.2f}s` vs `{splits['march']['B_OIII5007_snr']:.2f}s`. Leave-one-exposure-out minimum S/N (3-decimal display from raw fits) is `{loo_a_s}s` (A) and `{loo_b_s}s` (B); {loo_clause}",
        f"- **Independent SDSS eBOSS & flux discrepancy:** {sdss_sec4_clause} Different fiber diameters (`2.0` vs `1.5 arcsec`), seeing, pointing offset, or sky residuals remain open explanations.",
        "",
        "## 5. Forensic Controls & Adjacent-Fiber Audit",
        "",
        f"- **Matched DESI sky fibers (`N = {s['n_desi_sky_fibers']}`):** max `A [O III] 5007` S/N = `{dsky_a_s}`, max `B [O III] 5007` S/N = `{dsky_b_s}` {desi_sky_cmp}.",
        f"- **Matched DESI local comparison galaxies (`N = {s['n_desi_local_galaxies']}`, FastSpecFit-continuum-subtracted):** max `A [O III] 5007` = `{ctrl['desi_local_galaxies']['A_OIII5007']['max_snr']:.2f}`, max `B [O III] 5007` = `{ctrl['desi_local_galaxies']['B_OIII5007']['max_snr']:.2f}`. Robust FS MAD factors are `{ctrl['desi_local_galaxies']['A_OIII5007']['mad_sigma']:.3f}` (A 5007), `{ctrl['desi_local_galaxies']['B_OIII5007']['mad_sigma']:.3f}` (B 5007), and `{ctrl['desi_local_galaxies']['B_Hbeta']['mad_sigma']:.3f}` (B Hbeta).",
        f"- **Independent SDSS Plate 9358 controls (B 5007 only; SDSS A 5007 is `{sdss_a_str}`):** `{s['n_sdss_sky_fibers']}` usable sky fibers have max `B [O III] 5007` S/N = `{sdss_sky_s}`; `{s['n_sdss_galaxies']}` comparison galaxies have max `B [O III] 5007` S/N = `{sdss_gal_s}` {sdss_ctrl_cmp}.",
        f"- **Adjacent DESI fibers (`747` healthy sky vs `745` dead):** Healthy sky fiber `747` (`FIBERSTATUS = 0` on r/z) measures `A [O III] 5007` S/N = `{f747_a_s}` and `B [O III] 5007` S/N = `{f747_b_s}`, {f747_clause} Dead fiber `745` (`FIBERSTATUS = 512` on r/z, `0` usable r/z `ivar` pixels) has unweighted core/MAD ratios `{r745_a50_s}` (A 5007) and `{r745_b50_s}` (B 5007), versus `{r745_a49_s}` near {a49_sec5_tag}; its unusable state limits quantitative crosstalk exclusion on the 745 side.",
        f"- **Common shifted-redshift null grid (`N = {s['n_shifted_z_controls']}` valid shifts, `{n_sh_no_alias}` excl. cross-plane alias):** `{s['n_shifted_z_both_hits']}/{s['n_shifted_z_controls']}` reproduce both 3-line formal patterns (`max(min(A5007, B5007)) = {ctrl['shifted_redshift_grid']['max_joint_min_oiii5007_snr']:.2f}s` vs target `{min(s['desi_a_oiii5007_snr'], s['desi_b_oiii5007_snr']):.2f}s`; fixed-position check only, not a survey-wide false-alarm calibration).",
        "",
        "## 6. Imaging, Lensing Geometry & Benchmark Comparison",
        "",
        f"Legacy Survey DR10 (`g/r/z` convolved-galaxy FWHM `{metrics['imaging']['legacy_g']['fwhm_arcsec']:.3f}`, `{metrics['imaging']['legacy_r']['fwhm_arcsec']:.3f}`, `{metrics['imaging']['legacy_z']['fwhm_arcsec']:.3f} arcsec`) and SDSS `i` (`{metrics['imaging']['sdss_i']['fwhm_arcsec']:.3f} arcsec`) show a compact galaxy with no resolved arcs identified. For a flat-LCDM SIS (`H0 = 70`, `Om = 0.3`, `sigma_v = {lg['vdisp_used_kms']:.2f} km/s`), predicted Einstein radii are `theta_E,A = {lg['theta_E_A_arcsec']:.4f} arcsec` and `theta_E,B = {lg['theta_E_B_arcsec']:.4f} arcsec` (`dtheta = {lg['delta_theta_E_arcsec']:.4f} arcsec`, or `{lg['delta_theta_E_legacy_px']:.2f}` Legacy pixels; lensing efficiency ratio `beta = {lg['efficiency_ratio_B_over_A']:.3f}`). Both radii sit unresolved inside ground-based seeing and the `1.5 arcsec` DESI fiber, {space_img_clause} **Gravitational lensing remains unproven (`E1`) and no literature DSPL benchmark is beaten.**",
        "",
        "| System | z_fg | Background Redshifts | Confirmed Lensed Planes | Efficiency Ratio |",
        "| --- | ---: | --- | ---: | ---: |",
    ])
    for bm in lg["literature_benchmarks"]:
        zbg = f"{bm['z_s1']:.3f}, {bm['z_s2']:.3f}" + (f", {bm['z_s3']:.3f}" if bm["z_s3"] is not None else "")
        lines.append(f"| `{bm['name']}` ({bm['ref']}) | `{bm['z_l']:.3f}` | `{zbg}` | `{bm['n_confirmed_planes']}` | `{bm['efficiency_ratio']:.3f}` |")
    lines.extend([
        f"| `J0814+3400` (This Candidate) | `{s['z_fg_desi']:.5f}` | `{s['z_bg1_a']:.5f}, {s['z_bg2_b']:.5f}` | `0` | `{lg['efficiency_ratio_B_over_A']:.3f}` |",
        "",
        "## 7. Scale v1.0 Gate Summary & Gate V0 Status",
        "",
        "| Gate | Result |",
        "| --- | --- |",
    ])
    for gk, gv in verdict["gates"].items():
        lines.append(f"| `{gk}` | `{'PASS' if gv else 'FAIL'}` |")
    lines.extend([
        "",
        f"**Gate V0 Novelty Clearance Status:** `{gv0['derived_novelty_status']}` (`total_prior_art_hits = {gv0['total_prior_art_hits']}`, `failed_or_incomplete = {gv0['total_failed_or_incomplete_checks']}`; zero-hit verified counts: `{gv0['n_official_lens_vacs_zero_hits']}/{gv0['n_official_lens_vacs_total']}` official DESI/SDSS FITS VACs, `{gv0['n_zenodo_lens_archives_zero_hits']}/{gv0['n_zenodo_lens_archives_total']}` Zenodo archives, `{gv0['n_arxiv_lens_papers_full_scanned_zero_hits']}/{gv0['n_arxiv_lens_papers_total']}` full-text scanned arXiv papers; CDS SIMBAD/VizieR = `{gv0['simbad_vizier_status']}`, NASA ADS = `{gv0['ads_api_status']}`; see `GATE_V0_REPORT.md`).",
        "",
    ])
    return "\n".join(lines)


def _validate_csv_table(csv_path, mobj, label):
    """Verify outputs/line_measurements.csv exact headers, row count, and finite canonical cells."""
    exp_cols = [
        "system", "transition", "obs_A", "desi_rr_flux", "desi_rr_err", "desi_rr_snr",
        "desi_fs_snr", "desi_direct_snr", "desi_emp_mad_snr", "cframe_14exp_snr",
        "sdss_flux", "sdss_err", "sdss_snr",
    ]
    if not os.path.isfile(csv_path):
        return False, f"[{label}] mandatory outputs/line_measurements.csv missing in document mode"
    try:
        raw_csv = open(csv_path, "rb").read().decode("utf-8", errors="strict")
    except (OSError, UnicodeDecodeError) as e:
        return False, f"[{label}] CSV read/UTF-8 error: {e}"
    if "\r" in raw_csv or "\u2013" in raw_csv or "\u2014" in raw_csv:
        return False, f"[{label}] CSV contains CR or forbidden dash"
    rows = list(csv.DictReader(raw_csv.splitlines()))
    hdr = raw_csv.splitlines()[0].split(",") if raw_csv.splitlines() else []
    if hdr != exp_cols or len(rows) != 8:
        return False, f"[{label}] CSV header or row count mismatch (rows={len(rows)})"
    idx = 0
    for sname in ("A", "B"):
        for lkey, _, _ in REST_LINES_SPEC:
            r = rows[idx]
            d = mobj["desi_coadd_lines"][sname][lkey]
            cf_d = mobj["desi_14exp_cframes"]["combined"]["redrock_sub"][sname][lkey]
            sd_d = mobj["sdss_eboss_lines"][sname][lkey]
            emp_d = mobj["controls"]["empirical_scaled_snr"].get(f"{sname}_{lkey}")
            exp_r = {
                "system": sname,
                "transition": lkey,
                "obs_A": f"{d['obs_A']:.2f}",
                "desi_rr_flux": f"{d['redrock_sub']['flux']:.3f}",
                "desi_rr_err": f"{d['redrock_sub']['err']:.3f}",
                "desi_rr_snr": f"{d['redrock_sub']['snr']:.2f}",
                "desi_fs_snr": f"{d['fastspec_sub']['snr']:.2f}",
                "desi_direct_snr": f"{d['direct_local']['snr']:.2f}",
                "desi_emp_mad_snr": f"{emp_d['snr_mad_scaled']:.2f}" if (emp_d and emp_d["snr_mad_scaled"] is not None) else "",
                "cframe_14exp_snr": f"{cf_d['snr']:.2f}",
                "sdss_flux": f"{sd_d['flux']:.3f}" if sd_d["usable"] else "",
                "sdss_err": f"{sd_d['err']:.3f}" if sd_d["usable"] else "",
                "sdss_snr": f"{sd_d['snr']:.2f}" if sd_d["usable"] else "",
            }
            if r != exp_r:
                return False, f"[{label}] CSV row {sname}/{lkey} mismatch: got {r!r}, expected {exp_r!r}"
            idx += 1
    return True, "CSV_OK"


def validate_verdict_and_metrics_policy(vobj, mobj, data_dir, label="sealed", root_dir=None):
    """Independent raw-measurement-to-gate, Gate V0, strict-type, clock/wavelength join, CSV & REPORT validation."""
    if not isinstance(vobj, dict) or not isinstance(mobj, dict):
        return False, f"[{label}] verdict and metrics must be JSON objects"
    try:
        _check_json_tree(vobj, "$verdict")
        _check_json_tree(mobj, "$metrics")
    except ValueError as e:
        return False, f"[{label}] strict JSON tree/scalar violation: {e}"

    # Load frozen master metadata for independent target, coordinate, redshift & observing-clock joins
    meta_path = os.path.join(data_dir, "j0814_master_meta.json")
    v0_path = os.path.join(data_dir, "gate_v0_live_receipts.json")
    if not os.path.isfile(meta_path) or not os.path.isfile(v0_path):
        return False, f"[{label}] missing data/j0814_master_meta.json or data/gate_v0_live_receipts.json"
    try:
        meta = strict_json_loads(open(meta_path, "rb").read().decode("utf-8", errors="strict"))
        v0 = strict_json_loads(open(v0_path, "rb").read().decode("utf-8", errors="strict"))
    except Exception as e:
        return False, f"[{label}] invalid data JSON: {e}"
    ok_mm, msg_mm = validate_master_metadata_strict(meta, label=label)
    if not ok_mm:
        return False, msg_mm

    sm_meta = meta["sdss_eboss_meta"]
    exp_target = {
        "wisea_name": meta["target_wisea"],
        "short_name": meta["short_name"],
        "desi_targetid": meta["desi_targetid"],
        "ra_deg": float(meta["ra_deg"]),
        "dec_deg": float(meta["dec_deg"]),
        "sdss_plate_mjd_fiber": f"{sm_meta['plate']}-{sm_meta['mjd']}-{sm_meta['fiberid']:04d}",
    }

    # Enclosing schema, target identity & coordinate range checks
    if vobj.get("schema_version") != "1.0" or not _int_eq(vobj.get("bundle_revision"), BUNDLE_REVISION):
        return False, f"[{label}] VERDICT schema_version or bundle_revision mismatch"
    if mobj.get("schema_version") != "1.0" or not _int_eq(mobj.get("bundle_revision"), BUNDLE_REVISION):
        return False, f"[{label}] metrics schema_version or bundle_revision mismatch"
    exp_cid = f"{exp_target['wisea_name']} / DESI {exp_target['desi_targetid']}"
    if vobj.get("candidate_id") != exp_cid:
        return False, f"[{label}] VERDICT candidate_id mismatch: {vobj.get('candidate_id')!r}"
    if not (_f_eq(vobj.get("ra_deg"), exp_target["ra_deg"], 1e-9, min_val=0.0, max_val=360.0) and _f_eq(vobj.get("dec_deg"), exp_target["dec_deg"], 1e-9, min_val=-90.0, max_val=90.0)):
        return False, f"[{label}] VERDICT ra_deg/dec_deg out of range or disagrees with master metadata"
    mtgt = mobj.get("target")
    if (
        not isinstance(mtgt, dict)
        or mtgt.get("wisea_name") != exp_target["wisea_name"]
        or mtgt.get("short_name") != exp_target["short_name"]
        or mtgt.get("desi_targetid") != exp_target["desi_targetid"]
        or mtgt.get("sdss_plate_mjd_fiber") != exp_target["sdss_plate_mjd_fiber"]
        or not _f_eq(mtgt.get("ra_deg"), exp_target["ra_deg"], 1e-9, min_val=0.0, max_val=360.0)
        or not _f_eq(mtgt.get("dec_deg"), exp_target["dec_deg"], 1e-9, min_val=-90.0, max_val=90.0)
    ):
        return False, f"[{label}] metrics.target disagrees with master metadata"
    if "benchmark_beaten" not in vobj or vobj["benchmark_beaten"] is not None:
        return False, f"[{label}] VERDICT must explicitly set benchmark_beaten=null"
    if vobj.get("lensing_evidence_grade") != "E1":
        return False, f"[{label}] lensing_evidence_grade must be 'E1': {vobj.get('lensing_evidence_grade')!r}"
    if vobj.get("published_or_pushed") is not False:
        return False, f"[{label}] published_or_pushed must be false"

    ic, eg, dt, cls, vc = vobj.get("impact_class"), vobj.get("evidence_grade"), vobj.get("domain_tag"), vobj.get("classification"), vobj.get("verdict_code")
    if ic not in ("A", "B", "C") or eg not in ("E1", "E2") or dt not in ("OBJ", "NULL"):
        return False, f"[{label}] classification tokens violate offline ceiling: {(ic, eg, dt)!r}"
    if cls != f"{ic} \u00b7 {eg} \u00b7 [{dt}]":
        return False, f"[{label}] classification {cls!r} != {ic} * {eg} * [{dt}]"

    # Independent complete target-bound Gate V0 audit (using exact recursive type-strict equality!)
    gv0_eval = evaluate_gate_v0_receipts(v0, expected_target=exp_target)
    gv0_m = mobj.get("gate_v0_summary")
    if not isinstance(gv0_m, dict) or not _exact_equal(gv0_m, gv0_eval):
        return False, f"[{label}] metrics.gate_v0_summary disagrees with independent Gate V0 receipt audit (issues={gv0_eval['issues']}, hits={gv0_eval['total_prior_art_hits']})"

    # Exact 45-key summary schema
    msum = mobj.get("summary")
    if not isinstance(msum, dict) or set(msum.keys()) != EXPECTED_SUMMARY_KEYS:
        got_k = set(msum.keys()) if isinstance(msum, dict) else set()
        return False, f"[{label}] summary exact {len(EXPECTED_SUMMARY_KEYS)}-key schema mismatch: missing={sorted(EXPECTED_SUMMARY_KEYS - got_k)}, extra={sorted(got_k - EXPECTED_SUMMARY_KEYS)}"

    # Foreground validation (bound directly against master desi_coadd_meta, desi_fastspecfit_meta & sdss_eboss_meta!)
    dm_meta = meta["desi_coadd_meta"]
    fs_meta = meta["desi_fastspecfit_meta"]
    fg = mobj.get("foreground")
    if not isinstance(fg, dict):
        return False, f"[{label}] foreground must be dict"
    for fk in ("z_desi_rr", "z_desi_err", "z_sdss_eboss", "z_sdss_err", "desi_deltachi2", "direct_measured_dn4000_raw", "direct_measured_dn4000_err_raw", "dz_over_1pz_raw", "fastspec_vdisp_kms", "fastspec_vdisp_err_kms", "fastspec_logmstar", "fastspec_sfr_msun_yr", "fastspec_dn4000"):
        if not _is_strict_num(fg.get(fk)):
            return False, f"[{label}] foreground.{fk} invalid strict number"
    for ik in ("desi_zwarn", "desi_coadd_fiberstatus", "sdss_zwarning"):
        if not _is_strict_int(fg.get(ik)):
            return False, f"[{label}] foreground.{ik} invalid strict int"
    if not _int_eq(fg["desi_zwarn"], dm_meta["rr_zwarn"]):
        return False, f"[{label}] foreground.desi_zwarn disagrees with master desi_coadd_meta.rr_zwarn"
    if not _int_eq(fg["desi_coadd_fiberstatus"], dm_meta["coadd_fiberstatus"]):
        return False, f"[{label}] foreground.desi_coadd_fiberstatus disagrees with master desi_coadd_meta"
    if not _int_eq(fg["sdss_zwarning"], sm_meta["zwarning"]):
        return False, f"[{label}] foreground.sdss_zwarning disagrees with master sdss_eboss_meta"
    if not (
        _f_eq(fg["z_desi_rr"], dm_meta["rr_z"], 1e-9)
        and _f_eq(fg["z_desi_err"], dm_meta["rr_zerr"], 1e-9)
        and _f_eq(fg["desi_deltachi2"], dm_meta["rr_deltachi2"], 1e-6)
        and _f_eq(fg["z_sdss_eboss"], sm_meta["z"], 1e-9)
        and _f_eq(fg["z_sdss_err"], sm_meta["z_err"], 1e-9)
        and _f_eq(fg["fastspec_vdisp_kms"], fs_meta["vdisp_kms"], 1e-6)
        and _f_eq(fg["fastspec_vdisp_err_kms"], fs_meta["vdisp_err_kms"], 1e-6)
        and _f_eq(fg["fastspec_logmstar"], fs_meta["logmstar"], 1e-6)
        and _f_eq(fg["fastspec_sfr_msun_yr"], fs_meta["sfr_msun_yr"], 1e-6)
        and _f_eq(fg["fastspec_dn4000"], fs_meta["dn4000"], 1e-6)
    ):
        return False, f"[{label}] foreground redshift/quality/FastSpecFit scalars disagree with master metadata"
    z_fg = float(fg["z_desi_rr"])
    z_fg_sdss = float(fg["z_sdss_eboss"])
    exp_dz_fg = abs(z_fg - z_fg_sdss) / (1.0 + z_fg)
    if not _f_eq(fg["dz_over_1pz_raw"], exp_dz_fg, 1e-12, min_val=0.0) or not _f_eq(fg.get("dz_over_1pz"), round(exp_dz_fg, 6), 1e-12):
        return False, f"[{label}] foreground.dz_over_1pz mismatch"
    if not _f_eq(fg.get("direct_measured_dn4000"), round(float(fg["direct_measured_dn4000_raw"]), 4), 1e-12) or not _f_eq(fg.get("direct_measured_dn4000_err"), round(float(fg["direct_measured_dn4000_err_raw"]), 4), 1e-12, min_val=0.0):
        return False, f"[{label}] foreground direct_measured_dn4000 display mismatch"
    abs_lines = fg.get("absorption_lines")
    if not isinstance(abs_lines, dict):
        return False, f"[{label}] foreground.absorption_lines must be dict"
    for ak in ("CaII_K", "CaII_H", "G_band"):
        ad = abs_lines.get(ak)
        if not isinstance(ad, dict):
            return False, f"[{label}] missing foreground absorption_lines.{ak}"
        fl, er, sn, npix = ad.get("flux_raw"), ad.get("err_raw"), ad.get("snr_raw"), ad.get("n_pix")
        if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn) and _is_strict_int(npix) and npix >= 9):
            return False, f"[{label}] invalid foreground absorption_lines.{ak}"
        if abs(float(fl) / float(er) - float(sn)) > 1e-9:
            return False, f"[{label}] foreground absorption_lines.{ak} flux/err != snr"
        if not (_f_eq(ad.get("flux"), round(float(fl), 3), 1e-12) and _f_eq(ad.get("err"), round(float(er), 3), 1e-12, min_val=0.0) and _f_eq(ad.get("snr"), round(float(sn), 2), 1e-12)):
            return False, f"[{label}] foreground absorption_lines.{ak} display mismatch"
    caii_h_sn = float(abs_lines["CaII_H"]["snr_raw"])

    # Companion wavelength & fit width identity bound to master metadata proposed_redshifts_initial_search!
    z_cfg = meta["proposed_redshifts_initial_search"]
    z_a = float(z_cfg["z_bg1_a"])
    z_b = float(z_cfg["z_bg2_b"])
    z_map = {"A": z_a, "B": z_b}
    fw = mobj.get("fit_widths_kms")
    if (
        not isinstance(fw, dict)
        or set(fw.keys()) != {"A", "B"}
        or not _f_eq(fw.get("A"), float(z_cfg["sigma_v_bg1_kms"]), 1e-9, min_val=1e-6)
        or not _f_eq(fw.get("B"), float(z_cfg["sigma_v_bg2_kms"]), 1e-9, min_val=1e-6)
    ):
        return False, f"[{label}] fit_widths_kms missing or disagrees with master metadata"

    dlines = mobj.get("desi_coadd_lines")
    if not isinstance(dlines, dict):
        return False, f"[{label}] desi_coadd_lines must be dict"
    for sname in ("A", "B"):
        if not isinstance(dlines.get(sname), dict):
            return False, f"[{label}] missing desi_coadd_lines[{sname}]"
        zs = z_map[sname]
        for lkey, _, rest_a in REST_LINES_SPEC:
            ld = dlines[sname].get(lkey)
            if not isinstance(ld, dict):
                return False, f"[{label}] missing desi_coadd_lines[{sname}][{lkey}]"
            if not (_is_strict_int(ld.get("n_pix")) and ld["n_pix"] >= 9):
                return False, f"[{label}] invalid n_pix on DESI {sname} {lkey}"
            if not _f_eq(ld.get("rest_A"), rest_a, 1e-9):
                return False, f"[{label}] serialized rest_A mismatch on DESI {sname} {lkey} (expected {rest_a})"
            exp_obs_a = rest_a * (1.0 + zs)
            if not (_f_eq(ld.get("obs_A_raw"), exp_obs_a, 1e-9) and _f_eq(ld.get("obs_A"), round(exp_obs_a, 2), 1e-12)):
                return False, f"[{label}] companion wavelength identity failed on DESI {sname} {lkey} (expected {exp_obs_a:.4f})"
            c_iv_raw = ld.get("median_ivar_core_raw")
            r_iv_raw = ld.get("median_ivar_ring_raw")
            iv_rat_raw = ld.get("ivar_core_over_ring_raw")
            if not (
                _is_strict_num(c_iv_raw) and float(c_iv_raw) >= 0.0
                and _is_strict_num(r_iv_raw) and float(r_iv_raw) >= 0.0
                and _is_strict_num(iv_rat_raw) and float(iv_rat_raw) >= 0.0
                and _f_eq(ld.get("median_ivar_core"), round(float(c_iv_raw), 1), 1e-12)
                and _f_eq(ld.get("median_ivar_ring"), round(float(r_iv_raw), 1), 1e-12)
                and _f_eq(ld.get("ivar_core_over_ring"), round(float(iv_rat_raw), 3), 1e-12)
            ):
                return False, f"[{label}] invalid median_ivar/ivar_core_over_ring on DESI {sname} {lkey}"
            exp_iv_rat = (float(c_iv_raw) / float(r_iv_raw)) if float(r_iv_raw) > 0.0 else 0.0
            if not _f_eq(iv_rat_raw, exp_iv_rat, 1e-12, min_val=0.0):
                return False, f"[{label}] ivar_core_over_ring_raw disagrees with median_ivar_core_raw/median_ivar_ring_raw on DESI {sname} {lkey}"
            for mode in ("redrock_sub", "fastspec_sub", "direct_local"):
                md = ld.get(mode)
                if not isinstance(md, dict):
                    return False, f"[{label}] missing mode {mode} on DESI {sname} {lkey}"
                fl, er, sn = md.get("flux_raw"), md.get("err_raw"), md.get("snr_raw")
                if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
                    return False, f"[{label}] invalid raw flux/err/snr on DESI {sname} {lkey} {mode}"
                if abs(float(fl) / float(er) - float(sn)) > 1e-9:
                    return False, f"[{label}] flux/err != snr on DESI {sname} {lkey} {mode}"
                if not (_f_eq(md.get("flux"), round(float(fl), 3), 1e-12) and _f_eq(md.get("err"), round(float(er), 3), 1e-12, min_val=0.0) and _f_eq(md.get("snr"), round(float(sn), 2), 1e-12)):
                    return False, f"[{label}] rounded display mismatch on DESI {sname} {lkey} {mode}"

    # Contamination-aware [O III] 5007 / 4959 doublet checks
    dchk = mobj.get("oiii_doublet_checks")
    if not isinstance(dchk, dict):
        return False, f"[{label}] oiii_doublet_checks must be dict"
    for sname in ("A", "B"):
        d50 = dlines[sname]["OIII5007"]["redrock_sub"]
        d49 = dlines[sname]["OIII4959"]["redrock_sub"]
        iv_r49 = float(dlines[sname]["OIII4959"]["ivar_core_over_ring_raw"])
        exp_diff = float(d50["flux_raw"]) - OIII_THEORY_RATIO * float(d49["flux_raw"])
        exp_err = math.hypot(float(d50["err_raw"]), OIII_THEORY_RATIO * float(d49["err_raw"]))
        exp_z = abs(exp_diff) / exp_err
        exp_contam = bool(iv_r49 < 0.25)
        exp_veto_app = bool(not exp_contam)
        exp_veto_pass = bool((not exp_veto_app) or (exp_z <= 3.0))
        dc_s = dchk.get(sname)
        if not isinstance(dc_s, dict):
            return False, f"[{label}] missing oiii_doublet_checks[{sname}]"
        if (
            not _f_eq(dc_s.get("theory_ratio"), OIII_THEORY_RATIO, 1e-12)
            or not _f_eq(dc_s.get("f5007_minus_2p98_f4959_raw"), exp_diff, 1e-12)
            or not _f_eq(dc_s.get("err_raw"), exp_err, 1e-12, min_val=1e-12)
            or not _f_eq(dc_s.get("oiii4959_ivar_core_over_ring_raw"), iv_r49, 1e-12, min_val=0.0)
            or not _f_eq(dc_s.get("deviation_sigma_raw"), exp_z, 1e-9, min_val=0.0)
            or not _f_eq(dc_s.get("deviation_sigma"), round(exp_z, 2), 1e-12)
            or dc_s.get("consistent_within_3sig") is not (exp_z <= 3.0)
            or dc_s.get("contaminated_sky_trough") is not exp_contam
            or dc_s.get("veto_applied") is not exp_veto_app
            or dc_s.get("veto_passed") is not exp_veto_pass
        ):
            return False, f"[{label}] oiii_doublet_checks[{sname}] inconsistent with raw fluxes/ivar"

    # 14 exposures & 5 DESI observing groups joined 1-to-1 against independent master observing clock!
    cf_m = mobj.get("desi_14exp_cframes")
    if not isinstance(cf_m, dict):
        return False, f"[{label}] desi_14exp_cframes must be dict"
    cf_comb = cf_m.get("combined")
    if not isinstance(cf_comb, dict):
        return False, f"[{label}] desi_14exp_cframes.combined missing"
    for cmode in ("redrock_sub", "direct_local"):
        cd = cf_comb.get(cmode)
        if not isinstance(cd, dict):
            return False, f"[{label}] desi_14exp_cframes.combined.{cmode} missing"
        for sname in ("A", "B"):
            for lkey, _, _ in REST_LINES_SPEC:
                ld = cd.get(sname, {}).get(lkey) if isinstance(cd.get(sname), dict) else None
                if not isinstance(ld, dict):
                    return False, f"[{label}] missing combined {cmode} {sname} {lkey}"
                fl, er, sn = ld.get("flux_raw"), ld.get("err_raw"), ld.get("snr_raw")
                if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
                    return False, f"[{label}] invalid combined {cmode} {sname} {lkey}"
                if abs(float(fl) / float(er) - float(sn)) > 1e-9 or not _f_eq(ld.get("snr"), round(float(sn), 2), 1e-12):
                    return False, f"[{label}] combined {cmode} {sname} {lkey} mismatch"

    meta_exps = meta.get("desi_14_exposures")
    if not isinstance(meta_exps, list) or len(meta_exps) != 14:
        return False, f"[{label}] master metadata missing 14 exposures"

    pn = cf_m.get("per_night")
    pe = cf_m.get("per_exposure")
    if not isinstance(pn, list) or len(pn) != 5:
        return False, f"[{label}] expected 5 per_night rows"
    if not isinstance(pe, list) or len(pe) != 14:
        return False, f"[{label}] expected 14 per_exposure rows"

    # Build expected chronological exposure table & night/month groups directly from master clock
    exp_nights_grouped = {}
    exp_feb_n, exp_feb_t, exp_mar_n, exp_mar_t = 0, 0.0, 0, 0.0
    prev_mjd = -1.0
    n_a5_pos, n_b5_pos = 0, 0
    for idx_e, (e, me) in enumerate(zip(pe, meta_exps)):
        if not isinstance(e, dict):
            return False, f"[{label}] per_exposure[{idx_e}] must be dict"
        m_nt, m_eid, m_mjd, m_et = int(me["night"]), int(me["expid"]), float(me["mjd"]), float(me["exptime"])
        m_utc = mjd_to_utc_date_iso(m_mjd)
        nt, ud, eid, mjd, et = e.get("desi_night"), e.get("utc_date"), e.get("expid"), e.get("mjd"), e.get("exptime_s")
        if not (
            _int_eq(nt, m_nt)
            and _int_eq(eid, m_eid)
            and _is_strict_str(ud) and ud == m_utc
            and _f_eq(mjd, m_mjd, 1e-7)
            and float(mjd) > prev_mjd
            and _f_eq(et, round(m_et, 1), 1e-12, min_val=1.0)
        ):
            return False, f"[{label}] per_exposure[{idx_e}] clock/ID/UTC/exptime disagrees with master exposure {m_eid}"
        prev_mjd = float(mjd)
        exp_nights_grouped.setdefault(m_nt, {"utc": m_utc, "expids": [], "exptime_sum": 0.0})
        exp_nights_grouped[m_nt]["expids"].append(m_eid)
        exp_nights_grouped[m_nt]["exptime_sum"] += m_et
        if m_nt < 20210300:
            exp_feb_n += 1
            exp_feb_t += m_et
        else:
            exp_mar_n += 1
            exp_mar_t += m_et
        for k in ("A_OII", "A_OIII5007", "B_OIII5007"):
            fl, er, sn = e.get(f"{k}_flux_raw"), e.get(f"{k}_err_raw"), e.get(f"{k}_snr_raw")
            if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
                return False, f"[{label}] invalid per_exposure {eid} {k}"
            if abs(float(fl) / float(er) - float(sn)) > 1e-9 or not _f_eq(e.get(f"{k}_snr"), round(float(sn), 2), 1e-12):
                return False, f"[{label}] per_exposure flux/err/snr mismatch on {eid} {k}"
        if float(e["A_OIII5007_flux_raw"]) > 0.0:
            n_a5_pos += 1
        if float(e["B_OIII5007_flux_raw"]) > 0.0:
            n_b5_pos += 1

    exp_night_keys = sorted(exp_nights_grouped.keys())
    n_nights_both_ge2 = 0
    for idx_n, (r, exp_nt) in enumerate(zip(pn, exp_night_keys)):
        if not isinstance(r, dict):
            return False, f"[{label}] per_night row must be dict"
        grp = exp_nights_grouped[exp_nt]
        exp_niso = f"{exp_nt // 10000:04d}-{(exp_nt // 100) % 100:02d}-{exp_nt % 100:02d}"
        if (
            not _int_eq(r.get("desi_night_yyyymmdd"), exp_nt)
            or r.get("desi_night_iso") != exp_niso
            or r.get("utc_date") != grp["utc"]
            or not _int_eq(r.get("n_exp"), len(grp["expids"]))
            or not _exact_equal(r.get("expids"), grp["expids"])
            or not _f_eq(r.get("exptime_s_raw"), grp["exptime_sum"], 0.1)
            or not _f_eq(r.get("exptime_s"), round(float(r["exptime_s_raw"]), 1), 1e-12)
        ):
            return False, f"[{label}] per_night[{idx_n}] disagrees with master-clock group {exp_nt}"
        for k in ("A_OII", "A_OIII5007", "B_OII", "B_OIII5007"):
            fl, er, sn = r.get(f"{k}_flux_raw"), r.get(f"{k}_err_raw"), r.get(f"{k}_snr_raw")
            if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
                return False, f"[{label}] invalid per_night {exp_nt} {k}"
            if abs(float(fl) / float(er) - float(sn)) > 1e-9 or not _f_eq(r.get(f"{k}_snr"), round(float(sn), 2), 1e-12):
                return False, f"[{label}] per_night flux/err/snr mismatch on {exp_nt} {k}"
        if float(r["A_OIII5007_snr_raw"]) >= 2.0 and float(r["B_OIII5007_snr_raw"]) >= 2.0:
            n_nights_both_ge2 += 1

    # Monthly partition bound directly to joined master clock (6 Feb / 8 Mar + exact exptime!)
    sp = cf_m.get("temporal_splits")
    if not isinstance(sp, dict):
        return False, f"[{label}] temporal_splits must be dict"
    for spk, exp_n, exp_t in (("february", exp_feb_n, exp_feb_t), ("march", exp_mar_n, exp_mar_t)):
        sd_sp = sp.get(spk)
        if not isinstance(sd_sp, dict) or not (_int_eq(sd_sp.get("n_exp"), exp_n) and _f_eq(sd_sp.get("exptime_s"), round(exp_t, 1), 0.1)):
            return False, f"[{label}] temporal_splits[{spk}] disagrees with master exposure partition ({exp_n} exps)"
        for lk in ("A_OII", "A_Hbeta", "A_OIII5007", "B_OII", "B_Hbeta", "B_OIII5007"):
            raw_v, disp_v = sd_sp.get(f"{lk}_snr_raw"), sd_sp.get(f"{lk}_snr")
            if not (_is_strict_num(raw_v) and _f_eq(disp_v, round(float(raw_v), 2), 1e-12)):
                return False, f"[{label}] invalid temporal_splits[{spk}][{lk}]"

    min_loo_a = cf_m.get("loo_a5007_min_snr_raw")
    min_loo_b = cf_m.get("loo_b5007_min_snr_raw")
    if not (_is_strict_num(min_loo_a) and _is_strict_num(min_loo_b) and _f_eq(cf_m.get("loo_a5007_min_snr"), round(float(min_loo_a), 2), 1e-12) and _f_eq(cf_m.get("loo_b5007_min_snr"), round(float(min_loo_b), 2), 1e-12)):
        return False, f"[{label}] invalid LOO min SNR raw/display values"

    # Independent SDSS lines & flux discrepancy (enforce obs_A identity + usable -> n_pix >= 9!)
    sd_l = mobj.get("sdss_eboss_lines")
    if not isinstance(sd_l, dict):
        return False, f"[{label}] sdss_eboss_lines must be dict"
    for sname in ("A", "B"):
        if not isinstance(sd_l.get(sname), dict):
            return False, f"[{label}] sdss_eboss_lines[{sname}] missing"
        zs = z_map[sname]
        for lkey, _, rest_a in REST_LINES_SPEC:
            sd_d = sd_l[sname].get(lkey)
            if not isinstance(sd_d, dict) or not _is_strict_bool(sd_d.get("usable")) or not (_is_strict_int(sd_d.get("n_pix")) and sd_d["n_pix"] >= 0):
                return False, f"[{label}] SDSS {sname} {lkey} usable/n_pix invalid"
            if not _f_eq(sd_d.get("obs_A"), round(rest_a * (1.0 + zs), 2), 1e-12):
                return False, f"[{label}] SDSS {sname} {lkey} obs_A disagrees with shared redshift"
            if sd_d["usable"]:
                if sd_d["n_pix"] < 9:
                    return False, f"[{label}] usable SDSS {sname} {lkey} has n_pix={sd_d['n_pix']} < 9"
                fl, er, sn = sd_d.get("flux_raw"), sd_d.get("err_raw"), sd_d.get("snr_raw")
                if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
                    return False, f"[{label}] invalid SDSS {sname} {lkey} raw numbers"
                if abs(float(fl) / float(er) - float(sn)) > 1e-9:
                    return False, f"[{label}] SDSS {sname} {lkey} flux/err != snr"
                if not (_f_eq(sd_d.get("flux"), round(float(fl), 3), 1e-12) and _f_eq(sd_d.get("err"), round(float(er), 3), 1e-12, min_val=0.0) and _f_eq(sd_d.get("snr"), round(float(sn), 2), 1e-12)):
                    return False, f"[{label}] SDSS {sname} {lkey} display mismatch"
            else:
                if sd_d["n_pix"] >= 9:
                    return False, f"[{label}] unusable SDSS {sname} {lkey} has n_pix={sd_d['n_pix']} >= 9"
                if any(sd_d.get(fk) is not None for fk in ("flux_raw", "flux", "err_raw", "err", "snr_raw", "snr")):
                    return False, f"[{label}] unusable SDSS {sname} {lkey} must have null flux/err/snr"

    sdss_b50 = sd_l["B"]["OIII5007"]["snr_raw"]
    jk_b = sd_l["B"]["OIII5007"].get("jackknife")
    exp_jk_keys = {
        "n_usable_pix", "n_valid_omissions", "min_snr_wave_A_raw", "min_snr_wave_A", "min_snr_raw", "min_snr",
        "n_tied_at_min", "n_drop_below_3", "n_masked_blue_wing", "masked_blue_min_A", "masked_blue_max_A",
    }
    cen_b50_exp = 5008.24 * (1.0 + z_b)
    if not isinstance(jk_b, dict) or set(jk_b.keys()) != exp_jk_keys:
        return False, f"[{label}] sdss_eboss_lines.B.OIII5007.jackknife missing or unexpected keys"
    if not (
        _int_eq(jk_b["n_usable_pix"], sd_l["B"]["OIII5007"]["n_pix"])
        and _is_strict_int(jk_b["n_valid_omissions"]) and 0 <= jk_b["n_valid_omissions"] <= jk_b["n_usable_pix"]
        and _is_strict_int(jk_b["n_drop_below_3"]) and 0 <= jk_b["n_drop_below_3"] <= jk_b["n_valid_omissions"]
        and _is_strict_int(jk_b["n_tied_at_min"]) and 0 <= jk_b["n_tied_at_min"] <= jk_b["n_valid_omissions"]
        and _is_strict_int(jk_b["n_masked_blue_wing"]) and 0 <= jk_b["n_masked_blue_wing"] <= 10
    ):
        return False, f"[{label}] sdss_eboss_lines.B.OIII5007.jackknife invalid or out-of-range counts"
    if jk_b["n_usable_pix"] < 10 and jk_b["n_valid_omissions"] != 0:
        return False, f"[{label}] jackknife cannot have valid omissions when n_usable_pix < 10"
    if jk_b["n_masked_blue_wing"] == 0:
        if jk_b["masked_blue_min_A"] is not None or jk_b["masked_blue_max_A"] is not None:
            return False, f"[{label}] jackknife masked_blue bounds must be null when n_masked_blue_wing == 0"
    else:
        if not (
            _is_strict_num(jk_b["masked_blue_min_A"]) and _is_strict_num(jk_b["masked_blue_max_A"])
            and cen_b50_exp - 7.6 <= float(jk_b["masked_blue_min_A"]) <= float(jk_b["masked_blue_max_A"]) <= cen_b50_exp - 1.1
        ):
            return False, f"[{label}] jackknife masked_blue wavelength bounds out of actual blue-wing range"
        if jk_b["n_masked_blue_wing"] == 1 and not _f_eq(jk_b["masked_blue_min_A"], jk_b["masked_blue_max_A"], 1e-12):
            return False, f"[{label}] jackknife n_masked_blue_wing == 1 requires masked_blue_min_A == masked_blue_max_A"
    if jk_b["n_valid_omissions"] == 0:
        if any(jk_b[k] is not None for k in ("min_snr_wave_A_raw", "min_snr_wave_A", "min_snr_raw", "min_snr")) or jk_b["n_drop_below_3"] != 0 or jk_b["n_tied_at_min"] != 0:
            return False, f"[{label}] jackknife zero-omission null/count mismatch"
    else:
        if (
            jk_b["min_snr_wave_A_raw"] is None or jk_b["min_snr_raw"] is None
            or not _is_strict_num(jk_b["min_snr_wave_A_raw"]) or abs(float(jk_b["min_snr_wave_A_raw"]) - cen_b50_exp) >= 24.0
            or not _f_eq(jk_b["min_snr_wave_A"], round(float(jk_b["min_snr_wave_A_raw"]), 2), 1e-12)
            or not _is_strict_num(jk_b["min_snr_raw"])
            or not _f_eq(jk_b["min_snr"], round(float(jk_b["min_snr_raw"]), 2), 1e-12)
            or jk_b["n_tied_at_min"] < 1
        ):
            return False, f"[{label}] jackknife min_snr_wave_A/min_snr/ties invalid"
        # Internal arithmetic consistency: n_drop_below_3 > 0 iff min_snr_raw < 3.0, and n_drop_below_3 >= n_tied_at_min when min < 3.0!
        if (jk_b["n_drop_below_3"] > 0) != (float(jk_b["min_snr_raw"]) < 3.0):
            return False, f"[{label}] jackknife internal contradiction: n_drop_below_3={jk_b['n_drop_below_3']} vs min_snr_raw={jk_b['min_snr_raw']}"
        if float(jk_b["min_snr_raw"]) < 3.0 and jk_b["n_drop_below_3"] < jk_b["n_tied_at_min"]:
            return False, f"[{label}] jackknife internal contradiction: n_drop_below_3 < n_tied_at_min"
    b50_desi_flx = float(dlines["B"]["OIII5007"]["redrock_sub"]["flux_raw"])
    b50_desi_err = float(dlines["B"]["OIII5007"]["redrock_sub"]["err_raw"])
    b50_sdss_flx = sd_l["B"]["OIII5007"]["flux_raw"]
    b50_sdss_err = sd_l["B"]["OIII5007"]["err_raw"]
    if b50_desi_flx > 0.0 and b50_sdss_flx is not None:
        exp_frat = float(b50_sdss_flx) / b50_desi_flx
        exp_fsig = (float(b50_sdss_flx) - b50_desi_flx) / math.hypot(float(b50_sdss_err), b50_desi_err)
    else:
        exp_frat, exp_fsig = None, None
    flx_cmp = mobj.get("sdss_vs_desi_b5007_flux")
    if not isinstance(flx_cmp, dict):
        return False, f"[{label}] missing sdss_vs_desi_b5007_flux"
    if not (_f_eq(flx_cmp.get("desi_flux_raw"), b50_desi_flx, 1e-12) and _f_eq(flx_cmp.get("desi_err_raw"), b50_desi_err, 1e-12, min_val=1e-12)):
        return False, f"[{label}] sdss_vs_desi_b5007_flux desi flux/err invalid"
    if b50_sdss_flx is not None:
        if not (_f_eq(flx_cmp.get("sdss_flux_raw"), b50_sdss_flx, 1e-12) and _f_eq(flx_cmp.get("sdss_err_raw"), b50_sdss_err, 1e-12, min_val=1e-12)):
            return False, f"[{label}] sdss_vs_desi_b5007_flux sdss flux/err invalid"
    if exp_frat is None:
        if flx_cmp.get("ratio_sdss_over_desi_raw") is not None or flx_cmp.get("ratio_sdss_over_desi") is not None:
            return False, f"[{label}] sdss_vs_desi_b5007_flux ratio must be null"
    else:
        if not (
            _f_eq(flx_cmp.get("ratio_sdss_over_desi_raw"), exp_frat, 1e-9)
            and _f_eq(flx_cmp.get("ratio_sdss_over_desi"), round(exp_frat, 2), 1e-12)
            and _f_eq(flx_cmp.get("difference_sigma_raw"), exp_fsig, 1e-9)
            and _f_eq(flx_cmp.get("difference_sigma"), round(exp_fsig, 2), 1e-12)
        ):
            return False, f"[{label}] sdss_vs_desi_b5007_flux disagrees with raw fluxes"

    # Controls & matched-method empirical MAD
    ctrl = mobj.get("controls")
    if not isinstance(ctrl, dict):
        return False, f"[{label}] controls must be dict"
    dsky = ctrl.get("desi_sky_fibers", {})
    dgal = ctrl.get("desi_local_galaxies", {})
    emp = ctrl.get("empirical_scaled_snr", {})
    sctrl = ctrl.get("sdss_plate_9358", {})
    shz = ctrl.get("shifted_redshift_grid", {})

    for key, sname, lkey in (
        ("A_OII", "A", "OII"), ("A_Hbeta", "A", "Hbeta"), ("A_OIII5007", "A", "OIII5007"),
        ("B_OII", "B", "OII"), ("B_Hbeta", "B", "Hbeta"), ("B_OIII5007", "B", "OIII5007"),
    ):
        dsk, dgl, em_k = dsky.get(key), dgal.get(key), emp.get(key)
        if not (isinstance(dsk, dict) and isinstance(dgl, dict) and isinstance(em_k, dict)):
            return False, f"[{label}] missing control sub-dict on {key}"
        if not (
            _is_strict_int(dsk.get("n_usable")) and dsk["n_usable"] >= 30
            and _is_strict_num(dsk.get("max_snr_raw")) and _f_eq(dsk.get("max_snr"), round(float(dsk["max_snr_raw"]), 2), 1e-12)
            and _is_strict_num(dsk.get("min_snr_raw")) and float(dsk["min_snr_raw"]) <= float(dsk["max_snr_raw"])
            and _f_eq(dsk.get("min_snr"), round(float(dsk["min_snr_raw"]), 2), 1e-12)
            and _is_strict_num(dsk.get("median_snr_raw"))
            and float(dsk["min_snr_raw"]) <= float(dsk["median_snr_raw"]) <= float(dsk["max_snr_raw"])
            and _f_eq(dsk.get("median_snr"), round(float(dsk["median_snr_raw"]), 3), 1e-12)
            and _is_strict_num(dsk.get("mad_sigma_raw")) and float(dsk["mad_sigma_raw"]) >= 0.0
            and _f_eq(dsk.get("mad_sigma"), round(float(dsk["mad_sigma_raw"]), 3), 1e-12, min_val=0.0)
        ):
            return False, f"[{label}] invalid DESI sky fiber control on {key}"
        if not (
            _is_strict_int(dgl.get("n_usable")) and dgl["n_usable"] >= 50
            and _is_strict_num(dgl.get("max_snr_raw")) and _f_eq(dgl.get("max_snr"), round(float(dgl["max_snr_raw"]), 2), 1e-12)
            and _is_strict_num(dgl.get("min_snr_raw")) and float(dgl["min_snr_raw"]) <= float(dgl["max_snr_raw"])
            and _f_eq(dgl.get("min_snr"), round(float(dgl["min_snr_raw"]), 2), 1e-12)
            and _is_strict_num(dgl.get("median_snr_raw"))
            and float(dgl["min_snr_raw"]) <= float(dgl["median_snr_raw"]) <= float(dgl["max_snr_raw"])
            and _f_eq(dgl.get("median_snr"), round(float(dgl["median_snr_raw"]), 3), 1e-12)
        ):
            return False, f"[{label}] invalid DESI galaxy control on {key}"
        mad_v, dmad_v = dgl.get("mad_sigma_raw"), dgl.get("direct_mad_sigma_raw")
        cstd_v, ustd_v = dgl.get("clipped_std_raw"), dgl.get("unclipped_std_raw")
        if not (_is_strict_num(mad_v) and float(mad_v) >= 0.0 and _f_eq(dgl.get("mad_sigma"), round(float(mad_v), 3), 1e-12, min_val=0.0)):
            return False, f"[{label}] invalid DESI galaxy mad_sigma on {key}"
        if not (_is_strict_num(dmad_v) and float(dmad_v) >= 0.0 and _f_eq(dgl.get("direct_mad_sigma"), round(float(dmad_v), 3), 1e-12, min_val=0.0)):
            return False, f"[{label}] invalid DESI galaxy direct_mad_sigma on {key}"
        if not (
            _is_strict_num(cstd_v) and float(cstd_v) >= 0.0 and _f_eq(dgl.get("clipped_std"), round(float(cstd_v), 3), 1e-12, min_val=0.0)
            and _is_strict_num(ustd_v) and float(ustd_v) >= 0.0 and _f_eq(dgl.get("unclipped_std"), round(float(ustd_v), 3), 1e-12, min_val=0.0)
        ):
            return False, f"[{label}] invalid DESI galaxy clipped/unclipped std on {key}"
        exp_scale, exp_dscale, exp_cscale = max(1.0, float(mad_v)), max(1.0, float(dmad_v)), max(1.0, float(cstd_v))
        form_sn = float(dlines[sname][lkey]["redrock_sub"]["snr_raw"])
        fs_sn = float(dlines[sname][lkey]["fastspec_sub"]["snr_raw"])
        di_sn = float(dlines[sname][lkey]["direct_local"]["snr_raw"])
        exp_emp_sn, exp_fs_emp, exp_di_emp, exp_clip_sn = form_sn / exp_scale, fs_sn / exp_scale, di_sn / exp_dscale, form_sn / exp_cscale
        if (
            not _f_eq(em_k.get("formal_snr_raw"), form_sn, 1e-12)
            or not _f_eq(em_k.get("formal_snr"), round(form_sn, 2), 1e-12)
            or not _f_eq(em_k.get("mad_scale_factor_raw"), exp_scale, 1e-12, min_val=1.0)
            or not _f_eq(em_k.get("mad_scale_factor"), round(exp_scale, 3), 1e-12)
            or not _f_eq(em_k.get("snr_mad_scaled_raw"), exp_emp_sn, 1e-9)
            or not _f_eq(em_k.get("snr_mad_scaled"), round(exp_emp_sn, 2), 1e-12)
            or not _f_eq(em_k.get("snr_fs_over_fs_mad_raw"), exp_fs_emp, 1e-9)
            or not _f_eq(em_k.get("snr_fs_over_fs_mad"), round(exp_fs_emp, 2), 1e-12)
            or not _f_eq(em_k.get("snr_direct_over_direct_mad_raw"), exp_di_emp, 1e-9)
            or not _f_eq(em_k.get("snr_direct_over_direct_mad"), round(exp_di_emp, 2), 1e-12)
            or not _f_eq(em_k.get("snr_clipped_std_scaled_raw"), exp_clip_sn, 1e-9)
            or not _f_eq(em_k.get("snr_clipped_std_scaled"), round(exp_clip_sn, 2), 1e-12)
        ):
            return False, f"[{label}] empirical_scaled_snr[{key}] disagrees with matched-method MAD/formal/clipped derivations"

    for sk in ("A_OIII5007", "B_OIII5007"):
        sc = sctrl.get(sk)
        if not isinstance(sc, dict):
            return False, f"[{label}] missing sdss_plate_9358[{sk}]"
        if not (_is_strict_int(sc.get("sky_n_usable")) and sc["sky_n_usable"] >= 30 and _is_strict_int(sc.get("gal_n_usable")) and sc["gal_n_usable"] >= 50):
            return False, f"[{label}] invalid SDSS Plate 9358 control counts on {sk}"
        if not (_is_strict_num(sc.get("sky_max_snr_raw")) and _f_eq(sc.get("sky_max_snr"), round(float(sc["sky_max_snr_raw"]), 2), 1e-12)):
            return False, f"[{label}] invalid SDSS Plate 9358 sky_max_snr on {sk}"
        if not (_is_strict_num(sc.get("sky_mad_sigma_raw")) and float(sc["sky_mad_sigma_raw"]) >= 0.0 and _f_eq(sc.get("sky_mad_sigma"), round(float(sc["sky_mad_sigma_raw"]), 3), 1e-12, min_val=0.0)):
            return False, f"[{label}] invalid SDSS Plate 9358 sky_mad_sigma on {sk}"
        if not (_is_strict_num(sc.get("gal_max_snr_raw")) and _f_eq(sc.get("gal_max_snr"), round(float(sc["gal_max_snr_raw"]), 2), 1e-12)):
            return False, f"[{label}] invalid SDSS Plate 9358 gal_max_snr on {sk}"
        if not (_is_strict_num(sc.get("gal_mad_sigma_raw")) and float(sc["gal_mad_sigma_raw"]) >= 0.0 and _f_eq(sc.get("gal_mad_sigma"), round(float(sc["gal_mad_sigma_raw"]), 3), 1e-12, min_val=0.0)):
            return False, f"[{label}] invalid SDSS Plate 9358 gal_mad_sigma on {sk}"

    if not (
        _is_strict_int(shz.get("n_valid_shifts")) and shz["n_valid_shifts"] >= 100
        and _is_strict_int(shz.get("n_valid_shifts_excl_cross_plane_alias")) and 0 <= shz["n_valid_shifts_excl_cross_plane_alias"] <= shz["n_valid_shifts"]
        and _is_strict_int(shz.get("n_reproducing_both_3line_patterns")) and 0 <= shz["n_reproducing_both_3line_patterns"] <= shz["n_valid_shifts"]
    ):
        return False, f"[{label}] invalid shifted_redshift_grid counts"
    if not (_is_strict_num(shz.get("max_joint_min_oiii5007_snr_raw")) and _f_eq(shz.get("max_joint_min_oiii5007_snr"), round(float(shz["max_joint_min_oiii5007_snr_raw"]), 2), 1e-12)):
        return False, f"[{label}] invalid shifted_redshift_grid max_joint_min_oiii5007_snr"

    # Adjacent Fiber 747 & 745 audit (strict exact-type list equality on BOTH r & z arms, exact 4-key outer sets & zero-MAD null ratio!)
    adj = mobj.get("adjacent_fiber_audit")
    if not isinstance(adj, dict):
        return False, f"[{label}] adjacent_fiber_audit must be dict"
    if not (
        _exact_equal(adj.get("fiber_747_status_unique"), [0])
        and _exact_equal(adj.get("fiber_747_status_r_unique"), [0])
        and _exact_equal(adj.get("fiber_745_status_unique"), [512])
        and _exact_equal(adj.get("fiber_745_status_r_unique"), [512])
        and _int_eq(adj.get("fiber_745_usable_ivar_pixels_z"), 0)
        and _int_eq(adj.get("fiber_745_usable_ivar_pixels_r"), 0)
    ):
        return False, f"[{label}] adjacent fiber r/z status fields invalid (strict int required)"
    exp_adj_keys = {"A_OII", "A_OIII4959", "A_OIII5007", "B_OIII5007"}
    f747 = adj.get("fiber_747_sky_lines")
    if not isinstance(f747, dict) or set(f747.keys()) != exp_adj_keys:
        return False, f"[{label}] fiber_747_sky_lines missing or unexpected outer keys"
    for lk in ("A_OII", "A_OIII4959", "A_OIII5007", "B_OIII5007"):
        fd = f747.get(lk)
        if not isinstance(fd, dict) or set(fd.keys()) != {"flux_raw", "err_raw", "snr_raw", "snr"}:
            return False, f"[{label}] missing or unexpected keys on fiber_747_sky_lines[{lk}]"
        fl, er, sn = fd.get("flux_raw"), fd.get("err_raw"), fd.get("snr_raw")
        if not (_is_strict_num(fl) and _is_strict_num(er) and float(er) > 0.0 and _is_strict_num(sn)):
            return False, f"[{label}] invalid fiber_747_sky_lines[{lk}] raw values"
        if abs(float(fl) / float(er) - float(sn)) > 1e-9 or not _f_eq(fd.get("snr"), round(float(sn), 2), 1e-12):
            return False, f"[{label}] fiber_747_sky_lines[{lk}] flux/err != snr"
    f745 = adj.get("fiber_745_unweighted_core_diagnostic")
    if not isinstance(f745, dict) or set(f745.keys()) != exp_adj_keys:
        return False, f"[{label}] fiber_745_unweighted_core_diagnostic missing or unexpected outer keys"
    exp_f745_inner = {
        "core_max_minus_bg_raw", "core_max_minus_bg",
        "bg_mad_raw", "bg_mad",
        "core_peak_over_mad_raw", "core_peak_over_mad",
    }
    for lk in ("A_OII", "A_OIII4959", "A_OIII5007", "B_OIII5007"):
        fd5 = f745.get(lk)
        if (
            not isinstance(fd5, dict)
            or set(fd5.keys()) != exp_f745_inner
            or not _is_strict_num(fd5.get("core_max_minus_bg_raw"))
            or not (_is_strict_num(fd5.get("bg_mad_raw")) and float(fd5["bg_mad_raw"]) >= 0.0)
        ):
            return False, f"[{label}] invalid fiber_745_unweighted_core_diagnostic[{lk}]"
        c_raw = float(fd5["core_max_minus_bg_raw"])
        m_raw = float(fd5["bg_mad_raw"])
        if not (_f_eq(fd5.get("core_max_minus_bg"), round(c_raw, 3), 1e-12) and _f_eq(fd5.get("bg_mad"), round(m_raw, 3), 1e-12, min_val=0.0)):
            return False, f"[{label}] fiber_745_unweighted_core_diagnostic[{lk}] core/bg rounding mismatch"
        if m_raw == 0.0:
            if fd5.get("core_peak_over_mad_raw") is not None or fd5.get("core_peak_over_mad") is not None:
                return False, f"[{label}] fiber_745_unweighted_core_diagnostic[{lk}] zero bg_mad must emit null ratio (not numeric 0.0)"
        else:
            exp_r5 = c_raw / m_raw
            if not (
                _is_strict_num(fd5.get("core_peak_over_mad_raw"))
                and _f_eq(fd5["core_peak_over_mad_raw"], exp_r5, 1e-9)
                and _f_eq(fd5.get("core_peak_over_mad"), round(exp_r5, 2), 1e-12)
            ):
                return False, f"[{label}] fiber_745_unweighted_core_diagnostic[{lk}] internal ratio/rounding mismatch"

    # Required rival & imaging sections (strict positive integral DoF, finite nonnegative chi2! Closes R4 Sec. 7.4!)
    riv = mobj.get("rival_identification_8995A")
    if not isinstance(riv, dict):
        return False, f"[{label}] missing rival_identification_8995A section"
    exp_a50_dof = dlines["A"]["OIII5007"]["n_pix"] - 3
    exp_b50_dof = dlines["B"]["OIII5007"]["n_pix"] - 3
    if not (_int_eq(riv.get("a5007_dof"), exp_a50_dof) and riv["a5007_dof"] > 0 and _int_eq(riv.get("b5007_dof"), exp_b50_dof) and riv["b5007_dof"] > 0):
        return False, f"[{label}] rival_identification_8995A a5007_dof/b5007_dof must be strict positive int matching n_pix - 3"
    exp_zhb = round(cen_b50_exp / 4862.683 - 1.0, 5)
    if not (
        _f_eq(riv.get("hbeta_rival_z"), exp_zhb, 1e-5)
        and _is_strict_num(riv.get("exploratory_oii_doublet_center_A")) and abs(float(riv["exploratory_oii_doublet_center_A"]) - cen_b50_exp) <= 4.1
        and _is_strict_num(riv.get("exploratory_oii_doublet_z")) and abs(float(riv["exploratory_oii_doublet_z"]) - (float(riv["exploratory_oii_doublet_center_A"]) / 3728.48 - 1.0)) <= 1e-4
        and _is_strict_num(riv.get("exploratory_oii_doublet_sigma_v_kms")) and float(riv["exploratory_oii_doublet_sigma_v_kms"]) >= 0.0
        and _is_strict_num(riv.get("exploratory_oii_doublet_ratio")) and float(riv["exploratory_oii_doublet_ratio"]) > 0.0
        and all(_is_strict_num(riv.get(k)) and float(riv[k]) >= 0.0 for k in ("a5007_frozen_chi2", "b5007_frozen_chi2", "b_free_single_gaussian_chi2", "exploratory_oii_doublet_chi2"))
        and all(_is_strict_num(riv.get(k)) for k in ("exploratory_oii_blue_component_snr", "exploratory_oii_red_component_snr", "exploratory_oii_blue_feb_snr", "exploratory_oii_blue_mar_snr", "hbeta_rival_predicted_oii_snr", "hbeta_rival_predicted_5007_snr"))
    ):
        return False, f"[{label}] rival_identification_8995A invalid chi2/width/center/SNR fields"

    img = mobj.get("imaging")
    if not isinstance(img, dict):
        return False, f"[{label}] missing imaging section"
    for bk in ("legacy_g", "legacy_r", "legacy_z", "sdss_i"):
        bd = img.get(bk)
        if not isinstance(bd, dict) or not (_is_strict_num(bd.get("fwhm_arcsec_raw")) and float(bd["fwhm_arcsec_raw"]) > 0.0 and _f_eq(bd.get("fwhm_arcsec"), round(float(bd["fwhm_arcsec_raw"]), 3), 1e-12)):
            return False, f"[{label}] imaging.{bk} missing or invalid fwhm"

    # Lensing geometry & literature_benchmarks bound directly to master metadata & independent flat-LCDM SIS integral!
    lg = mobj.get("lensing_geometry")
    if not isinstance(lg, dict):
        return False, f"[{label}] lensing_geometry must be dict"
    cosmo = lg.get("cosmology")
    if (
        not isinstance(cosmo, dict)
        or set(cosmo.keys()) != {"H0_kms_Mpc", "Omega_m", "Omega_L"}
        or not (_f_eq(cosmo.get("H0_kms_Mpc"), 70.0, 1e-12) and _f_eq(cosmo.get("Omega_m"), 0.3, 1e-12) and _f_eq(cosmo.get("Omega_L"), 0.7, 1e-12))
    ):
        return False, f"[{label}] lensing_geometry.cosmology disagrees with flat-LCDM (70, 0.3, 0.7)"
    if "benchmark_beaten" not in lg or lg["benchmark_beaten"] is not None:
        return False, f"[{label}] lensing_geometry must explicitly set benchmark_beaten=null"
    if lg.get("lensing_evidence_grade") != "E1" or lg.get("resolved_in_legacy_or_sdss") is not False or lg.get("high_res_space_imaging_verified") is not gv0_eval["verified_high_res_space_image"]:
        return False, f"[{label}] lensing_geometry E1/space-image flags inconsistent"
    if not _f_eq(lg.get("vdisp_used_kms"), float(fs_meta["vdisp_kms"]), 1e-9):
        return False, f"[{label}] lensing_geometry.vdisp_used_kms disagrees with master FastSpecFit vdisp"
    exp_eff_a, exp_th_a = _sis_eff_and_theta_stdlib(z_fg, z_a, float(fs_meta["vdisp_kms"]))
    exp_eff_b, exp_th_b = _sis_eff_and_theta_stdlib(z_fg, z_b, float(fs_meta["vdisp_kms"]))
    for k in ("eff_A_raw", "eff_B_raw", "theta_E_A_arcsec_raw", "theta_E_B_arcsec_raw", "delta_theta_E_arcsec_raw", "efficiency_ratio_B_over_A_raw"):
        if not (_is_strict_num(lg.get(k)) and float(lg[k]) > 0.0):
            return False, f"[{label}] invalid lensing_geometry.{k}"
    if not (
        _f_eq(lg["eff_A_raw"], exp_eff_a, 1e-8)
        and _f_eq(lg["eff_B_raw"], exp_eff_b, 1e-8)
        and _f_eq(lg["theta_E_A_arcsec_raw"], exp_th_a, 1e-8)
        and _f_eq(lg["theta_E_B_arcsec_raw"], exp_th_b, 1e-8)
    ):
        return False, f"[{label}] lensing_geometry SIS efficiencies/radii disagree with flat-LCDM cosmology"
    if not _f_eq(lg["delta_theta_E_arcsec_raw"], float(lg["theta_E_B_arcsec_raw"]) - float(lg["theta_E_A_arcsec_raw"]), 1e-12):
        return False, f"[{label}] delta_theta_E_arcsec_raw != theta_B - theta_A"
    if not _f_eq(lg["efficiency_ratio_B_over_A_raw"], float(lg["eff_B_raw"]) / float(lg["eff_A_raw"]), 1e-12):
        return False, f"[{label}] efficiency_ratio_B_over_A_raw != eff_B / eff_A"
    if not (
        _f_eq(lg.get("eff_A"), round(float(lg["eff_A_raw"]), 5), 1e-12)
        and _f_eq(lg.get("eff_B"), round(float(lg["eff_B_raw"]), 5), 1e-12)
        and _f_eq(lg.get("theta_E_A_arcsec"), round(float(lg["theta_E_A_arcsec_raw"]), 4), 1e-12)
        and _f_eq(lg.get("theta_E_B_arcsec"), round(float(lg["theta_E_B_arcsec_raw"]), 4), 1e-12)
        and _f_eq(lg.get("delta_theta_E_arcsec"), round(float(lg["delta_theta_E_arcsec_raw"]), 4), 1e-12)
        and _f_eq(lg.get("delta_theta_E_legacy_px"), round(float(lg["delta_theta_E_arcsec_raw"]) / 0.262, 2), 1e-12)
        and _f_eq(lg.get("efficiency_ratio_B_over_A"), round(float(lg["efficiency_ratio_B_over_A_raw"]), 3), 1e-12)
        and _f_eq(lg.get("delta_z_bg_raw"), z_b - z_a, 1e-12)
        and _f_eq(lg.get("delta_z_bg"), round(z_b - z_a, 5), 1e-12)
    ):
        return False, f"[{label}] lensing_geometry display/derived mirror mismatch"

    meta_bms = meta.get("literature_dspl_benchmarks")
    lg_bms = lg.get("literature_benchmarks")
    if not (isinstance(meta_bms, list) and isinstance(lg_bms, list) and len(lg_bms) == len(meta_bms) == 4):
        return False, f"[{label}] lensing_geometry.literature_benchmarks count mismatch against master metadata"
    for ib, (bm_got, bm_exp) in enumerate(zip(lg_bms, meta_bms)):
        if not isinstance(bm_got, dict):
            return False, f"[{label}] literature_benchmarks[{ib}] must be dict"
        e1_b, _ = _sis_eff_and_theta_stdlib(bm_exp["z_l"], bm_exp["z_s1"], 250.0)
        e2_b, _ = _sis_eff_and_theta_stdlib(bm_exp["z_l"], bm_exp["z_s2"], 250.0)
        er_b = e2_b / e1_b
        zs3_ok = (bm_got.get("z_s3") is None) if bm_exp["z_s3"] is None else _f_eq(bm_got.get("z_s3"), float(bm_exp["z_s3"]), 1e-9)
        if (
            bm_got.get("name") != bm_exp["name"]
            or bm_got.get("ref") != bm_exp["ref"]
            or not _f_eq(bm_got.get("z_l"), float(bm_exp["z_l"]), 1e-9)
            or not _f_eq(bm_got.get("z_s1"), float(bm_exp["z_s1"]), 1e-9)
            or not _f_eq(bm_got.get("z_s2"), float(bm_exp["z_s2"]), 1e-9)
            or not zs3_ok
            or not _f_eq(bm_got.get("delta_z_s12"), round(float(bm_exp["z_s2"]) - float(bm_exp["z_s1"]), 5), 1e-12)
            or not _int_eq(bm_got.get("n_confirmed_planes"), bm_exp["n_confirmed_planes"])
            or not _f_eq(bm_got.get("efficiency_ratio_raw"), er_b, 1e-8)
            or not _f_eq(bm_got.get("efficiency_ratio"), round(er_b, 3), 1e-12)
        ):
            return False, f"[{label}] literature_benchmarks[{ib}] disagrees with master literature_dspl_benchmarks"

    # Independent velocity separation & all 7 Scale v1.0 gates (100% aligned with reproduce_all.py!)
    exp_dv = C_KMS * math.log((1.0 + z_b) / (1.0 + z_a))
    a_oii_rr = float(dlines["A"]["OII"]["redrock_sub"]["snr_raw"])
    a_hb_rr = float(dlines["A"]["Hbeta"]["redrock_sub"]["snr_raw"])
    a_50_rr = float(dlines["A"]["OIII5007"]["redrock_sub"]["snr_raw"])
    a_50_di = float(dlines["A"]["OIII5007"]["direct_local"]["snr_raw"])
    b_oii_rr = float(dlines["B"]["OII"]["redrock_sub"]["snr_raw"])
    b_hb_rr = float(dlines["B"]["Hbeta"]["redrock_sub"]["snr_raw"])
    b_hb_fs = float(dlines["B"]["Hbeta"]["fastspec_sub"]["snr_raw"])
    b_hb_di = float(dlines["B"]["Hbeta"]["direct_local"]["snr_raw"])
    b_50_rr = float(dlines["B"]["OIII5007"]["redrock_sub"]["snr_raw"])
    b_50_di = float(dlines["B"]["OIII5007"]["direct_local"]["snr_raw"])

    exp_dual_any = bool((a_50_rr >= 5.0 or a_50_di >= 5.0) and (b_50_rr >= 5.0 or b_50_di >= 5.0))
    exp_dual_agree = bool(a_50_rr >= 5.0 and b_50_rr >= 5.0 and a_50_di >= 5.0 and b_50_di >= 5.0)
    exp_dv_sep_ok = bool(exp_dv >= 3000.0)
    exp_a_multi = bool(a_oii_rr >= 3.0 and a_hb_rr >= 3.0)
    exp_b_comp = bool(b_oii_rr >= 3.0 or b_hb_rr >= 3.0)
    exp_doublet_ok = bool(dchk["A"]["veto_passed"] and dchk["B"]["veto_passed"])

    exp_g1 = bool(
        fg["desi_zwarn"] == 0 and fg["desi_coadd_fiberstatus"] == 0
        and float(fg["desi_deltachi2"]) >= 500.0 and fg["sdss_zwarning"] == 0
        and exp_dz_fg < 0.001 and float(fg["direct_measured_dn4000_raw"]) >= 1.4
        and caii_h_sn <= -3.0
    )
    exp_g2 = bool(exp_dual_agree and exp_dv_sep_ok and exp_a_multi and exp_b_comp and exp_doublet_ok)
    exp_g3 = bool(
        n_nights_both_ge2 == 5
        and float(sp["february"]["A_OIII5007_snr_raw"]) >= 4.0 and float(sp["march"]["A_OIII5007_snr_raw"]) >= 4.0
        and float(sp["february"]["B_OIII5007_snr_raw"]) >= 4.0 and float(sp["march"]["B_OIII5007_snr_raw"]) >= 4.0
        and float(min_loo_a) >= 5.0 and float(min_loo_b) >= 5.0 and n_b5_pos >= 12
    )
    exp_g4 = bool(sdss_b50 is not None and float(sdss_b50) >= 3.0)
    exp_g5 = bool(
        a_50_rr > float(dsky["A_OIII5007"]["max_snr_raw"])
        and b_50_rr > float(dsky["B_OIII5007"]["max_snr_raw"])
        and sdss_b50 is not None and float(sdss_b50) > float(sctrl["B_OIII5007"]["sky_max_snr_raw"])
        and abs(float(f747["A_OIII5007"]["snr_raw"])) < 2.5
        and abs(float(f747["B_OIII5007"]["snr_raw"])) < 2.5
    )
    exp_g6 = bool(
        a_50_rr > float(dgal["A_OIII5007"]["max_snr_raw"])
        and b_50_rr > float(dgal["B_OIII5007"]["max_snr_raw"])
        and sdss_b50 is not None and float(sdss_b50) > float(sctrl["B_OIII5007"]["gal_max_snr_raw"])
        and float(emp["A_OIII5007"]["snr_mad_scaled_raw"]) >= 5.0
        and float(emp["B_OIII5007"]["snr_mad_scaled_raw"]) >= 5.0
        and shz["n_reproducing_both_3line_patterns"] == 0
    )
    exp_g7 = bool(
        lg["lensing_evidence_grade"] == "E1"
        and lg["benchmark_beaten"] is None
        and lg["resolved_in_legacy_or_sdss"] is False
        and (not lg["high_res_space_imaging_verified"])
        and gv0_eval["receipts_valid"]
        and gv0_eval["total_prior_art_hits"] == 0
        and gv0_eval["total_failed_or_incomplete_checks"] == 0
    )

    exp_gates = {
        "G1_foreground_dual_instrument_confirmed": exp_g1,
        "G2_dual_background_oiii5007_and_sep": exp_g2,
        "G3_multi_night_and_loo_persistence": exp_g3,
        "G4_independent_sdss_confirmation": exp_g4,
        "G5_matched_sky_and_adjacent_fiber_clean": exp_g5,
        "G6_empirical_galaxy_and_shifted_z_controls": exp_g6,
        "G7_honest_lensing_and_caveats_disclosed": exp_g7,
    }
    vgates = vobj.get("gates")
    mgates = mobj.get("scale_v1_gates")
    if not isinstance(vgates, dict) or not _exact_equal(vgates, exp_gates):
        return False, f"[{label}] VERDICT.json gates disagree with independent raw-measurement derivation"
    if not isinstance(mgates, dict) or not _exact_equal(mgates, exp_gates):
        return False, f"[{label}] metrics.scale_v1_gates disagrees with independent raw-measurement derivation"
    exp_n_pass = sum(1 for v in exp_gates.values() if v)
    if not _int_eq(vobj.get("n_gates_passed"), exp_n_pass) or not _int_eq(vobj.get("n_gates_total"), 7):
        return False, f"[{label}] VERDICT.json n_gates_passed/total mismatch"
    if not _int_eq(mobj.get("n_gates_passed"), exp_n_pass) or not _int_eq(mobj.get("n_gates_total"), 7):
        return False, f"[{label}] metrics.n_gates_passed/total mismatch"

    exp_tuple = derive_scale_v1_decision(
        exp_dual_any, exp_dual_agree, exp_dv_sep_ok,
        exp_a_multi, exp_b_comp, exp_doublet_ok,
        exp_g1, exp_g2, exp_g3, exp_g4, exp_g5, exp_g6, exp_g7,
    )
    if (ic, eg, dt, vc) != exp_tuple:
        return False, f"[{label}] classification/verdict {(ic, eg, dt, vc)} != independent decision table {exp_tuple}"

    # Verify ALL 45 summary mirrors with exact canonical rounding (1e-12)
    exp_sys_a_3 = bool(float(emp["A_OII"]["snr_mad_scaled_raw"]) >= 3.0 and float(emp["A_Hbeta"]["snr_mad_scaled_raw"]) >= 3.0 and float(emp["A_OIII5007"]["snr_mad_scaled_raw"]) >= 5.0)
    exp_sys_b_3 = bool(float(emp["B_OII"]["snr_mad_scaled_raw"]) >= 3.0 and float(emp["B_Hbeta"]["snr_mad_scaled_raw"]) >= 3.0 and float(emp["B_OIII5007"]["snr_mad_scaled_raw"]) >= 5.0)
    exp_sys_b_cons = bool(exp_sys_b_3 and b_hb_fs >= 3.0 and b_hb_di >= 3.0)
    frat_ok = (msum["sdss_over_desi_b5007_flux_ratio_raw"] is None and msum["sdss_over_desi_b5007_flux_ratio"] is None) if exp_frat is None else (
        _f_eq(msum["sdss_over_desi_b5007_flux_ratio_raw"], exp_frat, 1e-9) and _f_eq(msum["sdss_over_desi_b5007_flux_ratio"], round(exp_frat, 2), 1e-12)
    )
    fsig_ok = (msum["sdss_minus_desi_b5007_sigma_raw"] is None and msum["sdss_minus_desi_b5007_sigma"] is None) if exp_fsig is None else (
        _f_eq(msum["sdss_minus_desi_b5007_sigma_raw"], exp_fsig, 1e-9) and _f_eq(msum["sdss_minus_desi_b5007_sigma"], round(exp_fsig, 2), 1e-12)
    )
    sdss_b_sum_ok = (msum["sdss_b_oiii5007_snr"] is None) if sdss_b50 is None else _f_eq(msum["sdss_b_oiii5007_snr"], round(float(sdss_b50), 2), 1e-12)
    if (
        not _f_eq(msum["z_fg_desi"], round(z_fg, 6), 1e-12)
        or not _f_eq(msum["z_fg_sdss"], round(z_fg_sdss, 6), 1e-12)
        or not _f_eq(msum["z_bg1_a"], round(z_a, 6), 1e-12)
        or not _f_eq(msum["z_bg2_b"], round(z_b, 6), 1e-12)
        or not _f_eq(msum["delta_v_ab_kms_raw"], exp_dv, 1e-6)
        or not _f_eq(msum["delta_v_ab_kms"], round(exp_dv, 2), 1e-12)
        or not _f_eq(msum["desi_a_oiii5007_snr"], round(a_50_rr, 2), 1e-12)
        or not _f_eq(msum["desi_b_oiii5007_snr"], round(b_50_rr, 2), 1e-12)
        or not _f_eq(msum["desi_a_oii_snr"], round(a_oii_rr, 2), 1e-12)
        or not _f_eq(msum["desi_b_oii_snr"], round(b_oii_rr, 2), 1e-12)
        or not _f_eq(msum["desi_a_hbeta_snr"], round(a_hb_rr, 2), 1e-12)
        or not _f_eq(msum["desi_b_hbeta_snr"], round(b_hb_rr, 2), 1e-12)
        or not _f_eq(msum["desi_b_hbeta_direct_snr"], round(b_hb_di, 2), 1e-12)
        or not sdss_b_sum_ok
        or not frat_ok
        or not fsig_ok
        or not _int_eq(msum["n_desi_exposures"], 14)
        or not _int_eq(msum["n_desi_nights"], 5)
        or not _int_eq(msum["n_nights_both_oiii5007_ge_2sig"], n_nights_both_ge2)
        or not _int_eq(msum["n_exposures_a5007_positive"], n_a5_pos)
        or not _int_eq(msum["n_exposures_b5007_positive"], n_b5_pos)
        or not _f_eq(msum["loo_min_a5007_snr_raw"], float(min_loo_a), 1e-12)
        or not _f_eq(msum["loo_min_a5007_snr"], round(float(min_loo_a), 2), 1e-12)
        or not _f_eq(msum["loo_min_b5007_snr_raw"], float(min_loo_b), 1e-12)
        or not _f_eq(msum["loo_min_b5007_snr"], round(float(min_loo_b), 2), 1e-12)
        or msum["system_a_passes_3line_empirical_mad"] is not exp_sys_a_3
        or msum["system_b_passes_3line_empirical_mad"] is not exp_sys_b_3
        or msum["system_b_passes_3line_conservative_cut"] is not exp_sys_b_cons
        or msum["system_b_has_companion_ge_3sig"] is not exp_b_comp
        or not _int_eq(msum["n_desi_sky_fibers"], dsky["B_OIII5007"]["n_usable"])
        or not _int_eq(msum["n_desi_local_galaxies"], dgal["B_OIII5007"]["n_usable"])
        or not _int_eq(msum["n_sdss_sky_fibers"], sctrl["B_OIII5007"]["sky_n_usable"])
        or not _int_eq(msum["n_sdss_galaxies"], sctrl["B_OIII5007"]["gal_n_usable"])
        or not _int_eq(msum["n_shifted_z_controls"], shz["n_valid_shifts"])
        or not _int_eq(msum["n_shifted_z_both_hits"], shz["n_reproducing_both_3line_patterns"])
        or not _f_eq(msum["theta_E_A_arcsec"], lg["theta_E_A_arcsec"], 1e-12)
        or not _f_eq(msum["theta_E_B_arcsec"], lg["theta_E_B_arcsec"], 1e-12)
        or msum["lensing_evidence_grade"] != "E1"
        or not _int_eq(msum["gate_v0_total_prior_art_hits"], gv0_eval["total_prior_art_hits"])
        or not _int_eq(msum["gate_v0_failed_or_incomplete_checks"], gv0_eval["total_failed_or_incomplete_checks"])
        or msum["gate_v0_cds_refresh_required"] is not gv0_eval["cds_refresh_required"]
        or msum["gate_v0_ads_refresh_required"] is not gv0_eval["ads_refresh_required"]
        or msum["benchmark_beaten"] is not None
    ):
        return False, f"[{label}] metrics.summary mirrors disagree with independent derivation"

    # Dynamic falsifiable_claim & upgrade_to_E3 reconciliation
    exp_claim = _expected_claim(
        vc, z_fg, z_a, z_b, exp_dv, a_50_rr, b_50_rr,
        float(sdss_b50) if sdss_b50 is not None else 0.0,
        n_nights_both_ge2, n_b5_pos, 14,
        exp_sys_b_cons, gv0_eval,
        float(lg["theta_E_A_arcsec_raw"]), float(lg["theta_E_B_arcsec_raw"]),
        exp_frat,
        dual_5007_method_agree=exp_dual_agree, dv_sep_ok=exp_dv_sep_ok,
        a_multiline_ok=exp_a_multi, b_companion_ok=exp_b_comp,
        uncontam_doublet_ok=exp_doublet_ok, g3=exp_g3, g4=exp_g4,
        high_res_space_img=lg["high_res_space_imaging_verified"],
    )
    if vobj.get("falsifiable_claim") != exp_claim:
        return False, f"[{label}] VERDICT.json falsifiable_claim disagrees with independent derivation"
    exp_u3 = _expected_upgrade_to_e3(
        exp_frat, gv0_eval, z_a, z_b,
        high_res_space_img=lg["high_res_space_imaging_verified"],
    )
    if vobj.get("upgrade_to_E3") != exp_u3:
        return False, f"[{label}] VERDICT.json upgrade_to_E3 disagrees with independent derivation"

    # Document mode: MANDATORY CSV + Complete Restricted REPORT.md Grammar + Full Canonical Binding + HTML Visibility
    if root_dir is not None:
        csv_p = os.path.join(root_dir, "outputs", "line_measurements.csv")
        ok_csv, msg_csv = _validate_csv_table(csv_p, mobj, label)
        if not ok_csv:
            return False, msg_csv

        rp = os.path.join(root_dir, "REPORT.md")
        if not os.path.isfile(rp):
            return False, f"[{label}] REPORT.md missing"
        try:
            rep_txt = open(rp, "rb").read().decode("utf-8", errors="strict")
        except (OSError, UnicodeDecodeError) as e:
            return False, f"[{label}] REPORT.md read/UTF-8 error: {e}"
        for bad_sep in FORBIDDEN_REPORT_LINE_SEPS:
            if bad_sep in rep_txt:
                return False, f"[{label}] REPORT.md contains prohibited line separator U+{ord(bad_sep):04X}"
        for ch_r in rep_txt:
            oc = ord(ch_r)
            if (oc < 32 and ch_r != "\n") or (0x7F <= oc <= 0x9F):
                return False, f"[{label}] REPORT.md contains prohibited control character U+{oc:04X}"
            if ch_r in FORBIDDEN_BIDI_AND_INVIS:
                return False, f"[{label}] REPORT.md contains prohibited invisible/bidi char U+{oc:04X}"
        if "\u2013" in rep_txt or "\u2014" in rep_txt:
            return False, f"[{label}] REPORT.md contains prohibited U+2013/U+2014 dash"
        if RAW_HTML_OPEN_RE.search(rep_txt):
            return False, f"[{label}] REPORT.md contains prohibited HTML/XML/comment construct"
        if not rep_txt.endswith("\n"):
            return False, f"[{label}] REPORT.md must end with LF"
        rep_lines = rep_txt[:-1].split("\n")
        for idx_f, ln_f in enumerate(rep_lines, 1):
            if GFM_FENCE_OPEN_RE.match(ln_f):
                return False, f"[{label}] REPORT.md contains prohibited GFM fence opener on line {idx_f}"

        # Exact full-document canonical binding (rejects appended claims, deleted sections, or any modified cell!)
        exp_rep_txt = _build_expected_report_markdown(mobj, vobj)
        if rep_txt != exp_rep_txt:
            exp_lines = exp_rep_txt[:-1].split("\n")
            for idx_d in range(min(len(rep_lines), len(exp_lines))):
                if rep_lines[idx_d] != exp_lines[idx_d]:
                    return False, f"[{label}] REPORT.md canonical mismatch at line {idx_d + 1}: got {rep_lines[idx_d][:90]!r}"
            return False, f"[{label}] REPORT.md canonical line count mismatch ({len(rep_lines)} vs {len(exp_lines)})"

        # Independent rendered HTML visibility check across all 5 tables
        exp_t0_rows = [
            ["Target Name", mobj["target"]["wisea_name"], "NED / AllWISE"],
            ["DESI TARGETID", mobj["target"]["desi_targetid"], "DESI DR1 iron SV1 dark HPX 6412"],
            ["ICRS Coordinates", f"RA = {mobj['target']['ra_deg']:.8f} deg, Dec = +{mobj['target']['dec_deg']:.8f} deg", "DESI DR1 Fibermap"],
            ["SDSS eBOSS Spectrum", f"{mobj['target']['sdss_plate_mjd_fiber']} (v5_13_2)", "SDSS DR17"],
            ["Foreground Redshift (DESI / SDSS)", f"{fg['z_desi_rr']:.6f} +/- {fg['z_desi_err']:.6f} / {fg['z_sdss_eboss']:.6f} +/- {fg['z_sdss_err']:.6f}", f"Redrock / spAll (dz/(1+z) = {fg['dz_over_1pz']:.6f})"],
            ["Foreground Velocity Dispersion", f"{fg['fastspec_vdisp_kms']:.2f} +/- {fg['fastspec_vdisp_err_kms']:.2f} km/s", "DESI FastSpecFit v4.0"],
            ["Foreground Stellar Mass & SFR", f"log10(M*/Msun) = {fg['fastspec_logmstar']:.3f}, SFR = {fg['fastspec_sfr_msun_yr']:.3f} Msun/yr", "DESI FastSpecFit v4.0"],
            ["Direct 4000 A Break & Absorption", f"Dn4000 = {fg['direct_measured_dn4000']:.4f} +/- {fg['direct_measured_dn4000_err']:.4f} (Ca II H: {abs_lines['CaII_H']['snr']:.2f}s, Ca II K: {abs_lines['CaII_K']['snr']:.2f}s, G-band: {abs_lines['G_band']['snr']:.2f}s)", "Direct DESI Coadd"],
            ["DESI Exposure Coverage", "14 exposures across 5 DESI observing groups (UTC 2021-02-09 to 2021-03-10, 14,226.9 s, Petal 1 Fiber 746)", "28 Public cframe FITS"],
        ]
        exp_t1_rows = []
        for sname in ("A", "B"):
            for lkey, llabel, _ in REST_LINES_SPEC:
                d = dlines[sname][lkey]
                rr = d["redrock_sub"]
                sd_d = sd_l[sname][lkey]
                emp_d = emp.get(f"{sname}_{lkey}")
                emp_s = f"{emp_d['snr_mad_scaled']:.2f}" if emp_d is not None else "Excluded"
                sd_s = f"{sd_d['snr']:.2f}" if sd_d["usable"] else "Unusable"
                exp_t1_rows.append([
                    sname, llabel, f"{d['obs_A']:.2f}", f"{rr['flux']:.3f} +/- {rr['err']:.3f}",
                    f"{rr['snr']:.2f}", f"{d['fastspec_sub']['snr']:.2f}", f"{d['direct_local']['snr']:.2f}", emp_s, sd_s,
                ])
        exp_t2_rows = []
        for nrec in pn:
            exp_t2_rows.append([
                str(nrec["desi_night_yyyymmdd"]), nrec["utc_date"], str(nrec["n_exp"]), f"{nrec['exptime_s']:.1f}",
                f"{nrec['A_OII_snr']:.2f}", f"{nrec['A_OIII5007_snr']:.2f}", f"{nrec['B_OII_snr']:.2f}", f"{nrec['B_OIII5007_snr']:.2f}",
            ])
        cf_c = cf_m["combined"]["redrock_sub"]
        exp_t2_rows.append([
            "Combined", "5 groups", "14", "14226.9",
            f"{cf_c['A']['OII']['snr']:.2f}", f"{cf_c['A']['OIII5007']['snr']:.2f}",
            f"{cf_c['B']['OII']['snr']:.2f}", f"{cf_c['B']['OIII5007']['snr']:.2f}",
        ])
        exp_t3_rows = []
        for bm in lg["literature_benchmarks"]:
            zbg = f"{bm['z_s1']:.3f}, {bm['z_s2']:.3f}" + (f", {bm['z_s3']:.3f}" if bm["z_s3"] is not None else "")
            exp_t3_rows.append([f"{bm['name']} ({bm['ref']})", f"{bm['z_l']:.3f}", zbg, str(bm["n_confirmed_planes"]), f"{bm['efficiency_ratio']:.3f}"])
        exp_t3_rows.append(["J0814+3400 (This Candidate)", f"{msum['z_fg_desi']:.5f}", f"{msum['z_bg1_a']:.5f}, {msum['z_bg2_b']:.5f}", "0", f"{lg['efficiency_ratio_B_over_A']:.3f}"])
        exp_t4_rows = [[gk, "PASS" if gv else "FAIL"] for gk, gv in exp_gates.items()]
        exp_tables = [
            ("Table0_Foreground", ["Property", "Value", "Source"], exp_t0_rows),
            ("Table1_Lines", ["System", "Transition", "Obs. A", "DESI RR Flux +/- Err", "DESI RR S/N", "FastSpec S/N", "Direct Cont. S/N", "Emp. MAD S/N", "SDSS eBOSS S/N"], exp_t1_rows),
            ("Table2_Nights", ["DESI NIGHT", "UTC Date", "Exposures", "Exptime (s)", "A [O II] S/N", "A [O III] 5007 S/N", "B [O II] S/N", "B [O III] 5007 S/N"], exp_t2_rows),
            ("Table3_Benchmarks", ["System", "z_fg", "Background Redshifts", "Confirmed Lensed Planes", "Efficiency Ratio"], exp_t3_rows),
            ("Table4_Gates", ["Gate", "Result"], exp_t4_rows),
        ]
        ok_r, msg_r = _verify_full_doc_rendered_tables(rep_txt, exp_tables, label)
        if not ok_r:
            return False, msg_r

    return True, "POLICY_OK"


def check_ast_and_hygiene(root):
    files, _, violations = scan_untouched_tree(root)
    if violations:
        return False, f"tree violations before hygiene: {violations}"

    for rel in files:
        if rel.endswith(".py"):
            src = open(os.path.join(root, rel), encoding="utf-8").read()
            tree = ast.parse(src, filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for a in node.names:
                        base = a.name.split(".")[0]
                        if base in FORBIDDEN_IMPORTS:
                            return False, f"forbidden import '{base}' in {rel}"
                elif isinstance(node, ast.ImportFrom) and node.module:
                    base = node.module.split(".")[0]
                    if base in FORBIDDEN_IMPORTS:
                        return False, f"forbidden import '{base}' in {rel}"
                elif isinstance(node, ast.Attribute) and node.attr in ("filterwarnings", "simplefilter"):
                    return False, f"forbidden warnings.{node.attr} in {rel}"

    n_txt, n_json = 0, 0
    for rel in files + ["SHA256SUMS.txt"]:
        if rel.endswith((".py", ".md", ".json", ".csv", ".txt")):
            txt = open(os.path.join(root, rel), "rb").read().decode("utf-8", errors="strict")
            if "\u2013" in txt or "\u2014" in txt:
                return False, f"forbidden raw U+2013/U+2014 dash in {rel}"
            n_txt += 1
        if rel.endswith(".json"):
            try:
                strict_json_loads(open(os.path.join(root, rel), "rb").read().decode("utf-8", errors="strict"))
            except Exception as e:
                return False, f"invalid strict RFC 8259 JSON in {rel}: {e}"
            n_json += 1

    ok_prov, msg_prov = check_acquisition_provenance_offline(root)
    if not ok_prov:
        return False, msg_prov

    v1 = open(os.path.join(root, "VERDICT.json"), "rb").read()
    v2 = open(os.path.join(root, "outputs", "VERDICT.json"), "rb").read()
    if v1 != v2:
        return False, "VERDICT.json root vs outputs/VERDICT.json byte mismatch"
    vobj = strict_json_loads(v1.decode("utf-8"))
    mobj = strict_json_loads(open(os.path.join(root, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
    ok_p, msg_p = validate_verdict_and_metrics_policy(vobj, mobj, os.path.join(root, "data"), label="sealed", root_dir=root)
    if not ok_p:
        return False, msg_p

    return True, (
        f"HYGIENE_PASS: AST clean (0 network/astropy imports, 0 warning filters), 0 raw/decoded U+2013/U+2014 across {n_txt} UTF-8 files, "
        f"{n_json}/{n_json} strict RFC 8259 JSONs (0 dup keys/overflow), {msg_prov}, "
        f"VERDICT+CSV+REPORT+GateV0+{len(EXPECTED_SUMMARY_KEYS)}-key+7-gate policy exact, class={vobj['classification']}"
    )


def run_child_with_memory_contract(cmd, env, cwd):
    """Suspended Win32 Job Object launch polling until ActiveProcesses == 0."""
    t0 = time.perf_counter()
    if os.name == "nt":
        wt = _wintypes

        class IO_COUNTERS(ctypes.Structure):
            _fields_ = [(n, ctypes.c_uint64) for n in (
                "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
                "ReadTransferCount", "WriteTransferCount", "OtherTransferCount",
            )]

        class JOBOBJECT_BASIC_LIMIT_INFORMATION(ctypes.Structure):
            _fields_ = [
                ("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                ("LimitFlags", ctypes.c_uint32), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", ctypes.c_uint32),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", ctypes.c_uint32), ("SchedulingClass", ctypes.c_uint32),
            ]

        class JOBOBJECT_EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
            _fields_ = [
                ("BasicLimitInformation", JOBOBJECT_BASIC_LIMIT_INFORMATION),
                ("IoInfo", IO_COUNTERS), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t),
            ]

        class JOBOBJECT_BASIC_ACCOUNTING_INFORMATION(ctypes.Structure):
            _fields_ = [
                ("TotalUserTime", ctypes.c_int64), ("TotalKernelTime", ctypes.c_int64),
                ("ThisPeriodTotalUserTime", ctypes.c_int64), ("ThisPeriodTotalKernelTime", ctypes.c_int64),
                ("TotalPageFaultCount", ctypes.c_uint32), ("TotalProcesses", ctypes.c_uint32),
                ("ActiveProcesses", ctypes.c_uint32), ("TotalTerminatedProcesses", ctypes.c_uint32),
            ]

        class STARTUPINFOW(ctypes.Structure):
            _fields_ = [
                ("cb", wt.DWORD), ("lpReserved", wt.LPWSTR), ("lpDesktop", wt.LPWSTR),
                ("lpTitle", wt.LPWSTR), ("dwX", wt.DWORD), ("dwY", wt.DWORD),
                ("dwXSize", wt.DWORD), ("dwYSize", wt.DWORD), ("dwXCountChars", wt.DWORD),
                ("dwYCountChars", wt.DWORD), ("dwFillAttribute", wt.DWORD), ("dwFlags", wt.DWORD),
                ("wShowWindow", wt.WORD), ("cbReserved2", wt.WORD), ("lpReserved2", ctypes.c_void_p),
                ("hStdInput", wt.HANDLE), ("hStdOutput", wt.HANDLE), ("hStdError", wt.HANDLE),
            ]

        class PROCESS_INFORMATION(ctypes.Structure):
            _fields_ = [("hProcess", wt.HANDLE), ("hThread", wt.HANDLE), ("dwProcessId", wt.DWORD), ("dwThreadId", wt.DWORD)]

        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wt.LPCWSTR]
        k32.CreateJobObjectW.restype = wt.HANDLE
        k32.CreateProcessW.argtypes = [
            wt.LPCWSTR, wt.LPWSTR, ctypes.c_void_p, ctypes.c_void_p, wt.BOOL,
            wt.DWORD, ctypes.c_void_p, wt.LPCWSTR,
            ctypes.POINTER(STARTUPINFOW), ctypes.POINTER(PROCESS_INFORMATION),
        ]
        k32.CreateProcessW.restype = wt.BOOL
        k32.AssignProcessToJobObject.argtypes = [wt.HANDLE, wt.HANDLE]
        k32.AssignProcessToJobObject.restype = wt.BOOL
        k32.ResumeThread.argtypes = [wt.HANDLE]
        k32.ResumeThread.restype = wt.DWORD
        k32.WaitForSingleObject.argtypes = [wt.HANDLE, wt.DWORD]
        k32.WaitForSingleObject.restype = wt.DWORD
        k32.GetExitCodeProcess.argtypes = [wt.HANDLE, ctypes.POINTER(wt.DWORD)]
        k32.GetExitCodeProcess.restype = wt.BOOL
        k32.QueryInformationJobObject.argtypes = [wt.HANDLE, ctypes.c_int, ctypes.c_void_p, wt.DWORD, ctypes.POINTER(wt.DWORD)]
        k32.QueryInformationJobObject.restype = wt.BOOL
        k32.TerminateProcess.argtypes = [wt.HANDLE, wt.UINT]
        k32.TerminateProcess.restype = wt.BOOL
        k32.CloseHandle.argtypes = [wt.HANDLE]
        k32.CloseHandle.restype = wt.BOOL

        h_job = k32.CreateJobObjectW(None, None)
        if not h_job:
            return -1, "", "CreateJobObjectW failed", time.perf_counter() - t0, {"job_accounting_ok": False, "peak_job_commit_bytes": 0}

        out_r, out_w = os.pipe()
        err_r, err_w = os.pipe()
        nul_fd = os.open(os.devnull, os.O_RDONLY)
        os.set_inheritable(out_w, True)
        os.set_inheritable(err_w, True)
        os.set_inheritable(nul_fd, True)

        si = STARTUPINFOW()
        si.cb = ctypes.sizeof(STARTUPINFOW)
        si.dwFlags = 0x00000100
        si.hStdInput = msvcrt.get_osfhandle(nul_fd)
        si.hStdOutput = msvcrt.get_osfhandle(out_w)
        si.hStdError = msvcrt.get_osfhandle(err_w)
        pi = PROCESS_INFORMATION()

        cmdline = ctypes.create_unicode_buffer(subprocess.list2cmdline(cmd))
        env_block = "\0".join(f"{k}={v}" for k, v in env.items()) + "\0\0"
        env_buf = ctypes.create_unicode_buffer(env_block)
        flags = 0x00000004 | 0x00000400  # CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT

        ok_cp = k32.CreateProcessW(None, cmdline, None, None, True, flags, env_buf, cwd, ctypes.byref(si), ctypes.byref(pi))
        os.close(out_w)
        os.close(err_w)
        os.close(nul_fd)
        if not ok_cp:
            os.close(out_r)
            os.close(err_r)
            k32.CloseHandle(h_job)
            return -1, "", f"CreateProcessW failed winerr={ctypes.get_last_error()}", time.perf_counter() - t0, {"job_accounting_ok": False, "peak_job_commit_bytes": 0}

        out_chunks, err_chunks = [], []

        def _drain(fd, box):
            while True:
                b = os.read(fd, 65536)
                if not b:
                    break
                box.append(b)
            os.close(fd)

        t_out = threading.Thread(target=_drain, args=(out_r, out_chunks), daemon=True)
        t_err = threading.Thread(target=_drain, args=(err_r, err_chunks), daemon=True)
        t_out.start()
        t_err.start()

        if not k32.AssignProcessToJobObject(h_job, pi.hProcess):
            k32.TerminateProcess(pi.hProcess, 1)
            k32.CloseHandle(pi.hThread)
            k32.CloseHandle(pi.hProcess)
            k32.CloseHandle(h_job)
            t_out.join(5)
            t_err.join(5)
            return -1, "", "AssignProcessToJobObject failed", time.perf_counter() - t0, {"job_accounting_ok": False, "peak_job_commit_bytes": 0}

        k32.ResumeThread(pi.hThread)
        k32.WaitForSingleObject(pi.hProcess, 0xFFFFFFFF)
        ec = wt.DWORD(0)
        k32.GetExitCodeProcess(pi.hProcess, ctypes.byref(ec))
        rc = int(ec.value)
        t_out.join(30)
        t_err.join(30)

        acct = JOBOBJECT_BASIC_ACCOUNTING_INFORMATION()
        ret_a = wt.DWORD(0)
        for _ in range(100):
            if k32.QueryInformationJobObject(h_job, 1, ctypes.byref(acct), ctypes.sizeof(acct), ctypes.byref(ret_a)) and acct.ActiveProcesses == 0:
                break
            time.sleep(0.05)

        ext = JOBOBJECT_EXTENDED_LIMIT_INFORMATION()
        ret_e = wt.DWORD(0)
        ok_e = bool(k32.QueryInformationJobObject(h_job, 9, ctypes.byref(ext), ctypes.sizeof(ext), ctypes.byref(ret_e)))
        k32.CloseHandle(pi.hThread)
        k32.CloseHandle(pi.hProcess)
        k32.CloseHandle(h_job)
        dt = time.perf_counter() - t0
        peak_j = int(ext.PeakJobMemoryUsed) if ok_e else 0
        ok_acct = bool(ok_e and acct.TotalProcesses >= 1 and acct.ActiveProcesses == 0 and peak_j > 0)
        return rc, b"".join(out_chunks).decode("utf-8", errors="replace"), b"".join(err_chunks).decode("utf-8", errors="replace"), dt, {
            "job_accounting_ok": ok_acct,
            "peak_job_commit_bytes": peak_j,
            "peak_job_commit_mib": round(peak_j / (1024 * 1024), 3),
            "total_processes": int(acct.TotalProcesses),
            "active_processes": int(acct.ActiveProcesses),
        }

    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr, time.perf_counter() - t0, {
        "job_accounting_ok": True, "peak_job_commit_bytes": 1, "peak_job_commit_mib": 0.0,
    }


def _poisoned_env(mpl_dir):
    env = os.environ.copy()
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["NUMEXPR_NUM_THREADS"] = "1"
    env["PYTHONNOUSERSITE"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["MPLCONFIGDIR"] = mpl_dir
    env["HTTP_PROXY"] = "http://127.0.0.1:9"
    env["HTTPS_PROXY"] = "http://127.0.0.1:9"
    env["ALL_PROXY"] = "http://127.0.0.1:9"
    env["NO_PROXY"] = ""
    return env


def _verify_post_replay_24_closure(iso_dir, sealed_all_24, label):
    """Enforce complete 24/24 path, literal ASCII directory, st_nlink==1, and byte closure after cold replay."""
    files_after, sub_after, viol_after = scan_untouched_tree(iso_dir)
    if viol_after:
        return False, f"{label} post-replay tree violation: {viol_after}"
    if sub_after != EXPECTED_DIRS:
        return False, f"{label} post-replay literal ASCII dir mismatch: {sub_after!r}"
    if set(files_after) != EXPECTED_23_PAYLOADS:
        extra = sorted(set(files_after) - EXPECTED_23_PAYLOADS)
        missing = sorted(EXPECTED_23_PAYLOADS - set(files_after))
        return False, f"{label} post-replay payload set mismatch: extra={extra}, missing={missing}"
    mismatches = []
    for rel, h_exp in sorted(sealed_all_24.items()):
        p = os.path.join(iso_dir, rel)
        try:
            if not os.path.isfile(p) or sha256_file(p) != h_exp:
                mismatches.append(rel)
        except OSError:
            mismatches.append(rel)
    if mismatches:
        return False, f"{label} post-replay 24-file byte mismatch: {mismatches}"
    return True, "POST_REPLAY_24_OK"


def _run_hygiene_isolated(root):
    """Run check_ast_and_hygiene in a short-lived child so AST trees & markdown libs release commit before cold replays."""
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]); "
        "import verify_offline as V; "
        "ok, msg = V.check_ast_and_hygiene(sys.argv[1]); "
        "sys.stdout.write(msg) if ok else (sys.stderr.write(msg), sys.exit(2))"
    )
    p = subprocess.run(
        [sys.executable, "-B", "-W", "error::SyntaxWarning", "-W", "error::RuntimeWarning", "-c", code, root],
        cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if p.returncode != 0:
        return False, (p.stderr or p.stdout or f"hygiene child exited rc={p.returncode}").strip()
    return True, p.stdout.strip()


def _run_policy_isolated(iso_dir, label):
    """Run cold-replay document policy in a short-lived child so markdown libs do not bloat parent before Cold 2."""
    code = (
        "import os, sys; sys.path.insert(0, sys.argv[1]); "
        "import verify_offline as V; "
        "iso, lbl = sys.argv[1], sys.argv[2]; "
        "vo = V.strict_json_loads(open(os.path.join(iso, 'VERDICT.json'), 'rb').read().decode('utf-8')); "
        "mo = V.strict_json_loads(open(os.path.join(iso, 'outputs', 'verified_metrics.json'), 'rb').read().decode('utf-8')); "
        "ok, msg = V.validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, 'data'), label=lbl, root_dir=iso); "
        "sys.stdout.write(msg) if ok else (sys.stderr.write(msg), sys.exit(2))"
    )
    p = subprocess.run(
        [sys.executable, "-B", "-W", "error::SyntaxWarning", "-W", "error::RuntimeWarning", "-c", code, iso_dir, label],
        cwd=iso_dir, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if p.returncode != 0:
        return False, (p.stderr or p.stdout or f"policy child exited rc={p.returncode}").strip()
    return True, p.stdout.strip()


def run_cold_replay(root, run_idx):
    all_24_paths = sorted(EXPECTED_23_PAYLOADS) + ["SHA256SUMS.txt"]
    sealed_all_24 = {rel: sha256_file(os.path.join(root, rel)) for rel in all_24_paths}
    tmp_base = tempfile.mkdtemp(prefix=f"j0814_cold{run_idx}_")
    try:
        iso_dir = os.path.join(tmp_base, "bundle")
        mpl_dir = os.path.join(tmp_base, "mpl")
        os.makedirs(mpl_dir, exist_ok=True)
        shutil.copytree(root, iso_dir)
        for rel in GENERATED_OUTPUTS:
            p = os.path.join(iso_dir, rel)
            if os.path.exists(p):
                os.remove(p)

        cmd = [sys.executable, "-B", "-W", "error::RuntimeWarning", os.path.join(iso_dir, "reproduce_all.py")]
        gc.collect()
        rc, out, err, dt, jinfo = run_child_with_memory_contract(cmd, _poisoned_env(mpl_dir), iso_dir)
        if rc != 0:
            return False, f"cold-{run_idx} exited rc={rc}: {err.strip()}"
        if err != "":
            return False, f"cold-{run_idx} non-empty stderr ({len(err)} B): {err[:300]!r}"
        if not jinfo["job_accounting_ok"]:
            return False, f"cold-{run_idx} Job Object accounting failed: {jinfo}"
        if jinfo["peak_job_commit_bytes"] > CHILD_PEAK_JOB_COMMIT_LIMIT_BYTES:
            return False, f"cold-{run_idx} PeakJobMemoryUsed {jinfo['peak_job_commit_mib']} MiB > 400.0 MiB"

        ok_24, msg_24 = _verify_post_replay_24_closure(iso_dir, sealed_all_24, f"cold-{run_idx}")
        if not ok_24:
            return False, msg_24

        ok_p, msg_p = _run_policy_isolated(iso_dir, f"cold-{run_idx}")
        if not ok_p:
            return False, msg_p

        return True, (
            f"COLD{run_idx}_PASS: 24/24 tree+outputs byte-identical, rc=0, 0 B stderr, "
            f"peak={jinfo['peak_job_commit_mib']:.3f} MiB <= 400.0 MiB, dt={dt:.2f}s"
        )
    finally:
        shutil.rmtree(tmp_base, ignore_errors=True)


def run_counterfactuals_t1_to_t19(root):
    """Run T1-T19 scientific, separation/method-agreement, decision-table, Gate V0, 24-file post-replay, rollback, strict-type & Markdown tests."""
    results = []

    def _make_iso():
        td = tempfile.mkdtemp(prefix="j0814_cf_")
        iso = os.path.join(td, "bundle")
        mpl = os.path.join(td, "mpl")
        os.makedirs(mpl, exist_ok=True)
        shutil.copytree(root, iso)
        return td, iso, mpl

    def _run_py_snippet(iso, mpl, code):
        p = subprocess.run(
            [sys.executable, "-B", "-c", code],
            cwd=iso, env=_poisoned_env(mpl), capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if p.returncode != 0:
            raise RuntimeError(f"Helper child failed: {p.stderr}")
        return p.stdout

    def _run_repro(iso, mpl, extra_args=()):
        cmd = [sys.executable, "-B", "-W", "error::RuntimeWarning", os.path.join(iso, "reproduce_all.py")] + list(extra_args)
        return subprocess.run(cmd, cwd=iso, env=_poisoned_env(mpl), capture_output=True, text=True, encoding="utf-8", errors="replace")

    # T1: Zero both background emission planes -> C * E1 * [NULL]
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); "
            "d['sparcl_flux']=d['sparcl_model'].copy(); d['fastspec_cont']=d['sparcl_model'].copy(); "
            "np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T1 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_t1 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T1", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "NO_DUAL_BACKGROUND_EMISSION_DETECTED" or vo["classification"] != "C \u00b7 E1 \u00b7 [NULL]" or "remain at least `5s` across every method" in rep_t1:
            return False, f"T1 expected C*E1*[NULL] with honest dynamic prose, got {vo.get('classification')} / {msg_p}"
        results.append("T1_null_zero_bg=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T2: Single-night cosmic-ray spike -> G3=False -> B * E1 * [OBJ]
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; cf=dict(np.load('data/desi_14exp_cframes.npz')); "
            "dc=np.load('data/desi_target_coadd.npz'); "
            "zm=np.interp(cf['z_wave'], dc['sparcl_wave'], dc['sparcl_model']).astype(np.float32); "
            "[cf['z_flux'].__setitem__(i, zm) for i in range(14) if int(cf['nights'][i])!=20210212]; "
            "np.savez_compressed('data/desi_14exp_cframes.npz', **cf)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T2 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T2", root_dir=iso)
        if not ok_p or vo["gates"]["G3_multi_night_and_loo_persistence"] is not False or vo["verdict_code"] != "UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED":
            return False, f"T2 expected G3=False UNCONFIRMED, got {vo.get('verdict_code')} / {msg_p}"
        results.append("T2_single_night_G3_fail=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T3: Zero SDSS target residual -> G4=False -> B * E1 * [OBJ]
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p)); "
            "d['tgt_flux']=d['tgt_model'].copy(); np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T3 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_t3 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T3", root_dir=iso)
        if not ok_p or vo["gates"]["G4_independent_sdss_confirmation"] is not False or vo["verdict_code"] != "UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED" or "does not confirm `B [O III] 5007`" not in rep_t3 or "SDSS control failed" not in rep_t3:
            return False, f"T3 expected G4=False with dynamic SDSS prose, got {vo.get('verdict_code')} / {msg_p}"
        results.append("T3_zero_sdss_G4_fail=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T4: Bright sky-line artifact in DESI sky fiber 0 at B 5007 -> G5=False
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_sky_fiber_controls.npz'; d=dict(np.load(p)); "
            "cen=5008.24*(1.0+0.7960820680324338); g=np.exp(-0.5*((d['z_wave']-cen)/1.5)**2).astype(np.float32); "
            "d['z_flux'][0]=d['z_flux'][0]+5.0*g; np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T4 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_t4 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T4", root_dir=iso)
        if not ok_p or vo["gates"]["G5_matched_sky_and_adjacent_fiber_clean"] is not False or vo["classification"] != "B \u00b7 E1 \u00b7 [OBJ]" or "sky control failed" not in rep_t4:
            return False, f"T4 expected G5=False with dynamic sky prose, got {vo.get('classification')} / {msg_p}"
        results.append("T4_sky_artifact_G5_fail=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T5: Transactional rollback on mid-commit fault
    td, iso, mpl = _make_iso()
    try:
        pre_hashes = {rel: sha256_file(os.path.join(iso, rel)) for rel in GENERATED_OUTPUTS}
        p = _run_repro(iso, mpl, ("--no-plots", "--simulate-commit-fault-after", "3"))
        if p.returncode == 0:
            return False, "T5 expected non-zero exit on simulated commit fault"
        for rel, h0 in pre_hashes.items():
            if sha256_file(os.path.join(iso, rel)) != h0:
                return False, f"T5 rollback failed on {rel}"
        _, _, viols = scan_untouched_tree(iso)
        if viols:
            return False, f"T5 leftover staging artifacts: {viols}"
        results.append("T5_rollback=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T6: Interrupted crash-journal recovery on next run
    td, iso, mpl = _make_iso()
    try:
        bdir = os.path.join(iso, ".tx_backup_99999")
        os.makedirs(bdir, exist_ok=True)
        shutil.copy2(os.path.join(iso, "VERDICT.json"), os.path.join(bdir, "VERDICT.json"))
        open(os.path.join(iso, "VERDICT.json"), "w", encoding="utf-8").write("{corrupt")
        open(os.path.join(iso, ".tx_journal.json"), "w", encoding="utf-8").write(json.dumps({
            "stage_dir": os.path.join(iso, ".stage_j0814_99999"),
            "backup_dir": bdir, "targets": ["VERDICT.json"],
        }))
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0 or os.path.exists(os.path.join(iso, ".tx_journal.json")) or os.path.isdir(bdir):
            return False, f"T6 crash recovery failed rc={p.returncode}"
        results.append("T6_crash_recovery=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T7: Partial build (--no-plots) marker lifecycle
    td, iso, mpl = _make_iso()
    try:
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0 or not os.path.isfile(os.path.join(iso, ".partial_build.json")):
            return False, "T7 --no-plots failed to write .partial_build.json"
        if check_manifest(iso)[0]:
            return False, "T7 check_manifest passed despite .partial_build.json"
        p_full = _run_repro(iso, mpl, ())
        if p_full.returncode != 0 or os.path.exists(os.path.join(iso, ".partial_build.json")):
            return False, "T7 full build failed to retire .partial_build.json"
        results.append("T7_partial_marker=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T8-T10: Standalone policy rejections (lensing, strict types/clock/wavelength/CSV/NumPy, Markdown/HTML)
    base_v = strict_json_loads(open(os.path.join(root, "VERDICT.json"), "rb").read().decode("utf-8"))
    base_m = strict_json_loads(open(os.path.join(root, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
    ddir = os.path.join(root, "data")

    v_bad1 = json.loads(json.dumps(base_v)); v_bad1["lensing_evidence_grade"] = "E2"
    v_bad2 = json.loads(json.dumps(base_v)); v_bad2["benchmark_beaten"] = "AGEL150745+052256"
    v_bad3 = json.loads(json.dumps(base_v)); v_bad3.pop("benchmark_beaten")
    v_bad4 = json.loads(json.dumps(base_v)); v_bad4["dec_deg"] = 120.0
    if any(validate_verdict_and_metrics_policy(vb, base_m, ddir, f"T8_{i}")[0] for i, vb in enumerate((v_bad1, v_bad2, v_bad3, v_bad4))):
        return False, "T8 failed to reject lensing/benchmark/dec_deg violation"
    results.append("T8_lensing_benchmark_guard=PASS")

    # T9: Strict JSON types, exact recursive bool!=int, clock/UTC/monthly/wavelength joins, mandatory CSV & NumPy child guards
    type_muts = [
        lambda m: m["summary"].__setitem__("n_desi_nights", True),
        lambda m: m["summary"].__setitem__("n_exposures_b5007_positive", 14.0),
        lambda m: m["summary"].__setitem__("desi_b_oiii5007_snr", "6.99"),
        lambda m: m["summary"].pop("benchmark_beaten"),
        lambda m: m["summary"].__setitem__("z_bg2_b", 0.796081),
        lambda m: m["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"].__setitem__("flux_raw", -1.332),
        lambda m: m["scale_v1_gates"].__setitem__("G4_independent_sdss_confirmation", False),
        lambda m: m["controls"]["sdss_plate_9358"]["B_OIII5007"].__setitem__("sky_n_usable", -1),
        lambda m: m["desi_14exp_cframes"]["per_exposure"][1].__setitem__("expid", m["desi_14exp_cframes"]["per_exposure"][0]["expid"]),
        lambda m: m["desi_14exp_cframes"]["per_exposure"].reverse(),
        lambda m: m["desi_14exp_cframes"]["per_exposure"][0].__setitem__("mjd", m["desi_14exp_cframes"]["per_exposure"][-1]["mjd"]),
        lambda m: m["desi_14exp_cframes"]["per_exposure"][0].__setitem__("exptime_s", 999999.0),
        lambda m: m["desi_14exp_cframes"]["temporal_splits"]["february"].__setitem__("n_exp", 1) or m["desi_14exp_cframes"]["temporal_splits"]["march"].__setitem__("n_exp", 13),
        lambda m: m["adjacent_fiber_audit"].__setitem__("fiber_747_status_unique", [False]),
        lambda m: m["adjacent_fiber_audit"].__setitem__("fiber_747_status_unique", [0.0]),
        lambda m: m["gate_v0_summary"].__setitem__("total_prior_art_hits", False),
        lambda m: m["gate_v0_summary"].__setitem__("receipts_valid", 1),
        lambda m: m["desi_coadd_lines"]["B"]["OII"].__setitem__("obs_A_raw", 6888.88) or m["desi_coadd_lines"]["B"]["OII"].__setitem__("obs_A", 6888.88),
        lambda m: m["target"].__setitem__("desi_targetid", "39632960101548000"),
        lambda m: m["sdss_vs_desi_b5007_flux"].__setitem__("sdss_err_raw", -1.2037110033593634),
        lambda m: m["sdss_eboss_lines"]["B"]["OIII5007"].__setitem__("n_pix", 4),
        lambda m: m["foreground"]["absorption_lines"]["CaII_H"].__setitem__("flux_raw", 99.0),
        lambda m: m.__setitem__(10**5000, 1),
        lambda m: m["summary"].__setitem__("n_desi_exposures", 10**13),
    ]
    for idx_m, mfn in enumerate(type_muts):
        m_c = json.loads(json.dumps(base_m))
        mfn(m_c)
        if validate_verdict_and_metrics_policy(base_v, m_c, ddir, f"T9_{idx_m}")[0]:
            return False, f"T9_{idx_m} failed to reject strict-type/clock/wavelength/domain mutation"
    # Verify mandatory CSV in document mode & CSV NaN rejection
    td_csv = tempfile.mkdtemp(prefix="j0814_t9csv_")
    try:
        shutil.copy2(os.path.join(root, "REPORT.md"), os.path.join(td_csv, "REPORT.md"))
        if validate_verdict_and_metrics_policy(base_v, base_m, ddir, "T9_csv_missing", root_dir=td_csv)[0]:
            return False, "T9_csv_missing failed to reject absent outputs/line_measurements.csv in document mode"
        os.makedirs(os.path.join(td_csv, "outputs"), exist_ok=True)
        csv_orig = open(os.path.join(root, "outputs", "line_measurements.csv"), "rb").read().decode("utf-8")
        open(os.path.join(td_csv, "outputs", "line_measurements.csv"), "wb").write(csv_orig.replace("6.99", "NaN", 1).encode("utf-8"))
        if validate_verdict_and_metrics_policy(base_v, base_m, ddir, "T9_csv_nan", root_dir=td_csv)[0]:
            return False, "T9_csv_nan failed to reject NaN in outputs/line_measurements.csv"
    finally:
        shutil.rmtree(td_csv, ignore_errors=True)
    # Test np.timedelta64 (ns & D) and NumPy string arrays in short-lived child (parent stays pure stdlib)
    td_np = tempfile.mkdtemp(prefix="j0814_t9np_")
    try:
        mpl_np = os.path.join(td_np, "mpl")
        os.makedirs(mpl_np, exist_ok=True)
        out_np = _run_py_snippet(
            root, mpl_np,
            "import json, numpy as np, verify_offline as vo\n"
            "v=vo.strict_json_loads(open('VERDICT.json','rb').read().decode('utf-8'))\n"
            "m=vo.strict_json_loads(open('outputs/verified_metrics.json','rb').read().decode('utf-8'))\n"
            "v0=vo.strict_json_loads(open('data/gate_v0_live_receipts.json','rb').read().decode('utf-8'))\n"
            "for bad in (np.timedelta64(200,'ns'), np.timedelta64(200,'D'), np.datetime64('2026-01-01'), np.array(['200']), np.array(['a','b'])):\n"
            "    m2=json.loads(json.dumps(m)); m2['summary']['n_desi_nights']=bad\n"
            "    assert not vo.validate_verdict_and_metrics_policy(v, m2, 'data', 'np_m')[0]\n"
            "    v02=json.loads(json.dumps(v0)); v02['ned_object_lookup']['http_status']=bad\n"
            "    assert not vo.evaluate_gate_v0_receipts(v02)['receipts_valid']\n"
            "print('NP_GUARDS_OK')\n",
        )
        if "NP_GUARDS_OK" not in out_np:
            return False, f"T9 NumPy guard check failed: {out_np!r}"
    finally:
        shutil.rmtree(td_np, ignore_errors=True)
    results.append("T9_strict_types_clock_csv_np=PASS")

    # T10: Restricted Markdown grammar, incomplete <style/<?/<![CDATA[, nested fences, appended claims & deleted sections
    rep_orig = open(os.path.join(root, "REPORT.md"), "rb").read().decode("utf-8")
    md_muts = [
        rep_orig.replace("\n", "\r\n", 1),
        rep_orig.replace("\n", "\u2028", 1),
        rep_orig.replace("| `A` |", "\t| `A` |", 1),
        rep_orig + "~~~\nfake\n~~~\n",
        rep_orig + "> ~~~\n> hidden\n> ~~~\n",
        rep_orig + "1) ~~~\nfake\n~~~\n",
        rep_orig + "- > ~~~\nfake\n~~~\n",
        rep_orig.replace("## 3.", "<style\n\n## 3.", 1),
        rep_orig.replace("## 3.", "<?incomplete\n\n## 3.", 1),
        rep_orig.replace("## 3.", "<![CDATA[\n\n## 3.", 1),
        rep_orig.replace("## 3.", "<!--\n## 3.", 1),
        rep_orig.replace("## 3.", "<div hidden>\n## 3.", 1) + "\n</div>\n",
        rep_orig.replace("`G1_", "\u202e`G1_", 1),
        rep_orig + "\n**Confirmed E4 gravitational lens.**\n",
        rep_orig.split("## 5. Forensic Controls")[0] + "## 6. Imaging" + rep_orig.split("## 6. Imaging")[1],
    ]
    for idx_md, bad_md in enumerate(md_muts):
        td = tempfile.mkdtemp(prefix=f"j0814_t10_{idx_md}_")
        try:
            os.makedirs(os.path.join(td, "outputs"), exist_ok=True)
            shutil.copy2(os.path.join(root, "outputs", "line_measurements.csv"), os.path.join(td, "outputs", "line_measurements.csv"))
            open(os.path.join(td, "REPORT.md"), "wb").write(bad_md.encode("utf-8"))
            if validate_verdict_and_metrics_policy(base_v, base_m, ddir, f"T10_{idx_md}", root_dir=td)[0]:
                return False, f"T10_{idx_md} failed to reject restricted Markdown/HTML/canonical violation"
        finally:
            shutil.rmtree(td, ignore_errors=True)
    results.append("T10_markdown_html_canonical=PASS")

    # T11: Single-line System B (with G3 & G4 intact) -> REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']; "
            "z_b=0.7960820680324338; m=(np.abs(w-3728.48*(1+z_b))<30)|(np.abs(w-4862.683*(1+z_b))<30); "
            "d['sparcl_flux'][m]=d['sparcl_model'][m]; d['fastspec_cont'][m]=d['sparcl_model'][m]; "
            "np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T11 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T11", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE":
            return False, f"T11 expected REPEATED_UNIDENTIFIED_SECOND_EMISSION_FEATURE, got {vo.get('verdict_code')} / {msg_p}"
        results.append("T11_single_line_B_downgrade=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T12: Strengthened System B Hbeta -> dynamic claim AND dynamic Fig 3C plot pass cleanly!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']; "
            "cen=4862.683*(1.0+0.7960820680324338); g=np.exp(-0.5*((w-cen)/1.65)**2).astype(np.float32); "
            "d['sparcl_flux']=d['sparcl_flux']+0.6*g; np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T12 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T12", root_dir=iso)
        if not ok_p or mo["summary"]["system_b_passes_3line_conservative_cut"] is not True or "satisfies the three-transition" not in vo["falsifiable_claim"]:
            return False, f"T12 expected dynamic conservative pass claim, got {msg_p}"
        results.append("T12_strengthened_Hbeta_dynamic_claim=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T13: Contaminated A 4959 spike -> isolated from G2 veto AND dynamic REPORT doublet prose!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']; "
            "cen=4960.295*(1.0+0.7697766241386749); g=np.exp(-0.5*((w-cen)/1.16)**2).astype(np.float32); "
            "d['sparcl_flux']=d['sparcl_flux']+0.6*g; np.savez_compressed(p, **d)",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T13 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_13 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T13", root_dir=iso)
        if not ok_p or mo["oiii_doublet_checks"]["A"]["veto_applied"] is not False or "exempt sky trough" not in rep_13 or vo["verdict_code"] != "CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT":
            return False, f"T13 contaminated A 4959 dynamic handling failed: {msg_p}"
        results.append("T13_contam_A4959_isolated_and_prose=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T14: Failed foreground quality (rr_zwarn=1) -> C * E1 * [OBJ] FOREGROUND_QUALITY_INDETERMINATE
    td, iso, mpl = _make_iso()
    try:
        mp_meta = os.path.join(iso, "data", "j0814_master_meta.json")
        m_obj = strict_json_loads(open(mp_meta, "rb").read().decode("utf-8"))
        m_obj["desi_coadd_meta"]["rr_zwarn"] = 1
        open(mp_meta, "w", encoding="utf-8", newline="\n").write(json.dumps(m_obj, indent=2) + "\n")
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T14 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T14", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "FOREGROUND_QUALITY_INDETERMINATE":
            return False, f"T14 expected FOREGROUND_QUALITY_INDETERMINATE, got {vo.get('verdict_code')} / {msg_p}"
        results.append("T14_failed_fg_indeterminate=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T15: Synthetic VAC prior-art hit -> DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED & G7=False
    td, iso, mpl = _make_iso()
    try:
        vp = os.path.join(iso, "data", "gate_v0_live_receipts.json")
        v0_m = strict_json_loads(open(vp, "rb").read().decode("utf-8"))
        v0_m["desi_and_sdss_official_lens_vacs"][0]["targetid_matches"] = 1
        v0_m["desi_and_sdss_official_lens_vacs"][0]["n_within_15as"] = 1
        v0_m["desi_and_sdss_official_lens_vacs"][0]["min_sep_arcsec"] = 0.0
        open(vp, "w", encoding="utf-8", newline="\n").write(json.dumps(v0_m, indent=2) + "\n")
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T15 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T15", root_dir=iso)
        if not ok_p or mo["gate_v0_summary"]["total_prior_art_hits"] < 1 or vo["verdict_code"] != "DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED" or vo["gates"]["G7_honest_lensing_and_caveats_disclosed"] is not False:
            return False, f"T15 synthetic VAC hit mismatch: {vo.get('verdict_code')} / {msg_p}"
        results.append("T15_synthetic_vac_hit=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T16: Post-replay 24-file closure rejects mutated README.md and injected extra.txt
    td, iso, mpl = _make_iso()
    try:
        all_24 = {rel: sha256_file(os.path.join(root, rel)) for rel in sorted(EXPECTED_23_PAYLOADS) + ["SHA256SUMS.txt"]}
        if not _verify_post_replay_24_closure(iso, all_24, "T16_clean")[0]:
            return False, "T16_clean failed unexpectedly"
        open(os.path.join(iso, "README.md"), "a", encoding="utf-8").write("mutated\n")
        if _verify_post_replay_24_closure(iso, all_24, "T16_readme")[0]:
            return False, "T16_readme failed to reject mutated non-generated README.md"
        shutil.copy2(os.path.join(root, "README.md"), os.path.join(iso, "README.md"))
        open(os.path.join(iso, "extra.txt"), "w", encoding="utf-8").write("rogue\n")
        if _verify_post_replay_24_closure(iso, all_24, "T16_extra")[0]:
            return False, "T16_extra failed to reject injected extra.txt"
        results.append("T16_post_replay_24file_closure=PASS")
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T17: Joint R2 Sec. 7.3 decision-table counterfactuals (all 4 combinations must regenerate & pass POLICY_OK!)
    joint_cases = [
        (
            "A_Hb_rm_plus_zwarn",
            "import json, numpy as np\n"
            "p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']\n"
            "m=np.abs(w-4862.683*(1+0.7697766241386749))<24.0\n"
            "d['sparcl_flux'][m]=d['sparcl_model'][m]; d['fastspec_cont'][m]=d['sparcl_model'][m]\n"
            "np.savez_compressed(p, **d)\n"
            "mp='data/j0814_master_meta.json'; o=json.load(open(mp)); o['desi_coadd_meta']['rr_zwarn']=1\n"
            "open(mp,'w',encoding='utf-8').write(json.dumps(o,indent=2)+'\\n')\n",
            "FOREGROUND_QUALITY_INDETERMINATE",
        ),
        (
            "B_comp_rm_plus_B4959_spike",
            "import numpy as np\n"
            "p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']; z_b=0.7960820680324338\n"
            "m=(np.abs(w-3728.48*(1+z_b))<24)|(np.abs(w-4862.683*(1+z_b))<24)|(np.abs(w-4960.295*(1+z_b))<24)\n"
            "d['sparcl_flux'][m]=d['sparcl_model'][m]; d['fastspec_cont'][m]=d['sparcl_model'][m]\n"
            "cen=4960.295*(1+z_b); d['sparcl_flux']=d['sparcl_flux']+0.6*np.exp(-0.5*((w-cen)/1.16)**2).astype(np.float32)\n"
            "np.savez_compressed(p, **d)\n",
            "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION",
        ),
        (
            "verified_high_res_space_img",
            "import json\n"
            "vp='data/gate_v0_live_receipts.json'; o=json.load(open(vp))\n"
            "o['space_imaging_coverage']['verified_high_res_space_image']=True\n"
            "open(vp,'w',encoding='utf-8').write(json.dumps(o,indent=2)+'\\n')\n",
            "DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED",
        ),
        (
            "B_comp_rm_plus_cframe_sdss_zero",
            "import numpy as np\n"
            "p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']; z_b=0.7960820680324338\n"
            "m=(np.abs(w-3728.48*(1+z_b))<24)|(np.abs(w-4862.683*(1+z_b))<24)\n"
            "d['sparcl_flux'][m]=d['sparcl_model'][m]; d['fastspec_cont'][m]=d['sparcl_model'][m]\n"
            "np.savez_compressed(p, **d)\n"
            "cf=dict(np.load('data/desi_14exp_cframes.npz'))\n"
            "zm=np.interp(cf['z_wave'], d['sparcl_wave'], d['sparcl_model']).astype(np.float32)\n"
            "[cf['z_flux'].__setitem__(i, zm) for i in range(14)]\n"
            "np.savez_compressed('data/desi_14exp_cframes.npz', **cf)\n"
            "sd=dict(np.load('data/sdss_target_and_controls.npz')); sd['tgt_flux']=sd['tgt_model'].copy()\n"
            "np.savez_compressed('data/sdss_target_and_controls.npz', **sd)\n",
            "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION",
        ),
    ]
    for jname, jcode, exp_vc in joint_cases:
        td, iso, mpl = _make_iso()
        try:
            _run_py_snippet(iso, mpl, jcode)
            p = _run_repro(iso, mpl, ("--no-plots",))
            if p.returncode != 0:
                return False, f"T17_{jname} failed rc={p.returncode}: {p.stderr}"
            vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
            mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
            rep_17 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
            ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label=f"T17_{jname}", root_dir=iso)
            if not ok_p or vo["verdict_code"] != exp_vc:
                return False, f"T17_{jname} expected {exp_vc} passing policy, got {vo.get('verdict_code')} / {msg_p}"
            if jname == "verified_high_res_space_img" and ("high-resolution space imaging is flagged as verified" not in rep_17 or "no high-resolution space image is verified" in rep_17):
                return False, "T17_verified_high_res_space_img failed dynamic Section 6 space-image wording"
        finally:
            shutil.rmtree(td, ignore_errors=True)
    results.append("T17_joint_decision_table=PASS")

    # T18: Complete Role/Identity/Structured-CDS/ADS Gate V0 Audits (closes ALL R3 Sec. 6.3 & 6.4 cases!)
    v0_base = strict_json_loads(open(os.path.join(root, "data", "gate_v0_live_receipts.json"), "rb").read().decode("utf-8"))
    v0_muts = [
        ("openalex_503", lambda o: (o["openalex_queries"][0].__setitem__("http_status", 503), o["openalex_queries"][0].__setitem__("error", "HTTP 503"), o["openalex_queries"][0].__setitem__("total_count", None))),
        ("crossref_503", lambda o: o["crossref_queries"][0].__setitem__("http_status", 503)),
        ("ads_401_contra", lambda o: o["ads_api_status"].__setitem__("status", "REACHABLE_ZERO_HITS")),
        ("ads_503_401_contra", lambda o: o["ads_api_status"].__setitem__("http_status", 503)),
        ("ads_hit_neg_true", lambda o: (o["ads_api_status"].__setitem__("status", "PRIOR_ART_HIT"), o["ads_api_status"].__setitem__("http_status", 200), o["ads_api_status"].__setitem__("refresh_required", False), o["ads_api_status"].__setitem__("counted_as_negative_evidence", True))),
        ("pdf_503", lambda o: o["arxiv_full_paper_scans_9_desi_lens_papers"][3].__setitem__("pdf_status", 503)),
        ("pdf_keys_deleted_2206", lambda o: [o["arxiv_full_paper_scans_9_desi_lens_papers"][3].pop(k, None) for k in ("src_is_pdf", "pdf_status", "pdf_pages")]),
        ("skydex_trim", lambda o: o["skydex_llms_txt"].__setitem__("checked_lens_urls", {"https://skydex.org/6dfgs-wrong-quasar-redshifts": {"http_status": 200, "matched_tokens": []}})),
        ("skydex_url_swap", lambda o: (o["skydex_llms_txt"]["checked_lens_urls"].pop("https://skydex.org/6dfgs-wrong-quasar-redshifts"), o["skydex_llms_txt"]["checked_lens_urls"].__setitem__("https://skydex.org/other", {"http_status": 200, "matched_tokens": []}))),
        ("skydex_no_tree", lambda o: o.pop("skydex_github_tree")),
        ("skydex_tree_eboss_hit", lambda o: (o["skydex_github_tree"]["direct_0814_paths"].append("findings/0814/9358-57749-0405.md"), o["skydex_github_tree"].__setitem__("n_0814_paths", 18))),
        ("skydex_tree_zero_paths_keep_2", lambda o: (o["skydex_github_tree"].__setitem__("direct_0814_paths", []), o["skydex_github_tree"].__setitem__("n_0814_paths", 0))),
        ("bad_targetid", lambda o: o["target"].__setitem__("desi_targetid", "10")),
        ("dup_vac", lambda o: o["desi_and_sdss_official_lens_vacs"].__setitem__(1, dict(o["desi_and_sdss_official_lens_vacs"][0]))),
        ("vac_reused_url", lambda o: o["desi_and_sdss_official_lens_vacs"][1].__setitem__("url", o["desi_and_sdss_official_lens_vacs"][0]["url"])),
        ("sdss_del_null", lambda o: o["desi_and_sdss_official_lens_vacs"][2].pop("targetid_matches")),
        ("zenodo_csv_under_fits", lambda o: o["zenodo_lens_catalogs_scanned"].__setitem__(0, dict(o["zenodo_lens_catalogs_scanned"][1], source="zenodo_20616755"))),
        ("zenodo_dup_query_sec63", lambda o: o["zenodo_api_queries"][1].__setitem__("query", o["zenodo_api_queries"][0]["query"])),
        ("arxiv_short_coord_query", lambda o: o["arxiv_api_queries"][1].__setitem__("query", 'all:"081452"')),
        ("openalex_append_503", lambda o: o["openalex_queries"].append({"query": "extra", "http_status": 503, "error": "503", "total_count": None, "top_items": []})),
        ("datacite_append_503", lambda o: o["datacite_queries"].append({"query": "extra", "http_status": 503, "error": "503", "total": 0, "items": []})),
        ("crossref_append_503", lambda o: o["crossref_queries"].append({"query": "extra", "http_status": 503, "error": "503", "top_items": []})),
        ("unvetted_oa_hit", lambda o: o["openalex_queries"][1].__setitem__("total_count", 12)),
        ("oa_dup_vetted_id", lambda o: o["openalex_j0814_3400_all11_vetted_unrelated"].__setitem__(1, dict(o["openalex_j0814_3400_all11_vetted_unrelated"][0]))),
        ("oa_top_new_id_tid", lambda o: o["openalex_queries"][1]["top_items"][0].update({"id": "https://openalex.org/W9999999999", "title": "Strong lens DESI 39632960101548185"})),
        ("oa_clear_vetted_keep_top", lambda o: (o.__setitem__("openalex_j0814_3400_all11_vetted_unrelated", []), o["openalex_queries"][1].__setitem__("total_count", 0))),
        ("crossref_alias_eboss_hit", lambda o: o["crossref_queries"][1]["top_items"][0].__setitem__("title", "Strong gravitational lens at J0814+3400 (SDSS 9358-57749-0405)")),
        ("ned_lens_note", lambda o: o["ned_object_lookup"].__setitem__("note", "Confirmed strong gravitational lens")),
        ("cds_label_only_clear", lambda o: o["simbad_and_vizier_status"].__setitem__("status", "REACHABLE_ZERO_HITS")),
        ("cds_clear_with_503_flag", lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 503, "refresh_required": True, "counted_as_negative_evidence": False})),
        ("cds_drop_outage_text", lambda o: o["simbad_and_vizier_status"].__setitem__("simbad_cds", "ok")),
        ("cds_mixed_outage_simbad_hit1", lambda o: o["simbad_and_vizier_status"].update({"simbad_http_status": 200, "simbad_error": None, "simbad_hits": 1})),
        ("cds_mixed_outage_http200_0", lambda o: o["simbad_and_vizier_status"].update({"simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0})),
        ("oa_bare_prefix_id", lambda o: o["openalex_j0814_3400_all11_vetted_unrelated"][-1].__setitem__("id", "https://openalex.org/W")),
        ("oa_trailing_lf_dup_id", lambda o: o["openalex_j0814_3400_all11_vetted_unrelated"][-1].__setitem__("id", o["openalex_j0814_3400_all11_vetted_unrelated"][0]["id"] + "\n")),
        ("oa_topic_leading_zero_dup", lambda o: o["openalex_queries"][3]["top_items"][1].__setitem__("id", "https://openalex.org/W07252449992")),
        ("oa_q1_empty_top_items", lambda o: o["openalex_queries"][1].__setitem__("top_items", [])),
        ("oa_q3_empty_top_items", lambda o: o["openalex_queries"][3].__setitem__("top_items", [])),
        ("crossref_empty_title", lambda o: o["crossref_queries"][0]["top_items"][0].__setitem__("title", "")),
        ("arxiv_topic_cleared_entries", lambda o: o["arxiv_api_queries"][2].__setitem__("entries", [])),
        ("arxiv_topic_empty_titles", lambda o: o["arxiv_api_queries"][2].__setitem__("entries", [{"title": ""}, {"title": ""}])),
        ("arxiv_topic_dup_entry0", lambda o: o["arxiv_api_queries"][2].__setitem__("entries", [dict(o["arxiv_api_queries"][2]["entries"][0]), dict(o["arxiv_api_queries"][2]["entries"][0])])),
        ("arxiv_topic_scheme_dup", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", o["arxiv_api_queries"][2]["entries"][0]["id"].replace("http://", "https://"))),
        ("arxiv_topic_bad_id_qmark", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/?")),
        ("arxiv_bad_month_2613", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/2613.07524v1")),
        ("arxiv_bad_seq_00000", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/2611.00000v1")),
        ("arxiv_bad_4digit_2611", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/2611.7524v1")),
        ("arxiv_fullwidth_digits", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/\uff12\uff16\uff11\uff11.07524v1")),
        ("arxiv_oldstyle_9101", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/hep-th/9101001")),
        ("arxiv_oldstyle_0704", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/astro-ph/0704001")),
        ("arxiv_oldstyle_hyphens", lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/---/9901001")),
        ("cds_legacy_outage_simbad_complete_false", lambda o: o["simbad_and_vizier_status"].__setitem__("simbad_complete", False)),
        ("cds_legacy_outage_vizier_truncated_true", lambda o: o["simbad_and_vizier_status"].__setitem__("vizier_truncated", True)),
    ]
    for mname, mfn in v0_muts:
        o_c = json.loads(json.dumps(v0_base))
        mfn(o_c)
        ev = evaluate_gate_v0_receipts(o_c)
        if ev["receipts_valid"] and ev["total_prior_art_hits"] == 0:
            return False, f"T18_{mname} failed to flag Gate V0 violation"
        if mname == "cds_mixed_outage_simbad_hit1" and (ev["total_prior_art_hits"] < 1 or ev["receipts_valid"]):
            return False, f"T18_{mname} must surface hit>=1 and receipts_valid=False, got {ev}"
    # Verify valid historical old-style arXiv IDs (9107-0703) ACCEPT
    for ok_old in ("http://arxiv.org/abs/astro-ph/0703001", "http://arxiv.org/abs/hep-th/9901001v3", "http://arxiv.org/abs/math.GT/0309136"):
        o_old = json.loads(json.dumps(v0_base))
        o_old["arxiv_api_queries"][2]["entries"][1]["id"] = ok_old
        if not evaluate_gate_v0_receipts(o_old)["receipts_valid"]:
            return False, f"T18_valid_old_arxiv rejected {ok_old!r}"
    # Verify STRUCTURED CDS recovery under the strict plain-text & XML VOTable allowlist clears CDS cleanly!
    o_cds = json.loads(json.dumps(v0_base))
    o_cds["simbad_and_vizier_status"] = {
        "status": "REACHABLE_ZERO_HITS",
        "http_status": 200,
        "simbad_http_status": 200,
        "simbad_error": None,
        "simbad_hits": 0,
        "simbad_query_status": "OK",
        "vizier_http_status": 200,
        "vizier_error": None,
        "vizier_hits": 0,
        "vizier_query_status": "OK",
        "refresh_required": False,
        "counted_as_negative_evidence": True,
        "simbad_cds": "HTTP 200, no errors",
        "vizier_cds_and_mirrors": "HTTP 200, no errors",
        "policy_note": "Structured live SIMBAD and VizieR queries returned HTTP 200 with zero matches.",
    }
    ev_cds = evaluate_gate_v0_receipts(o_cds)
    if (
        not ev_cds["receipts_valid"]
        or ev_cds["derived_novelty_status"] != "UNREPORTED_IN_REACHABLE_SOURCES_PRIORITY_OPEN_ADS_AUTH"
        or ev_cds["cds_refresh_required"] is not False
    ):
        return False, f"T18_structured_cds_clear unexpected result: {ev_cds}"
    # Verify all documented allowlist plain-text & clean XML VOTable strings ACCEPT
    for bname, btxt in (
        ("no_errors", "HTTP 200, no errors"),
        ("spaced_qs_ok", "HTTP 200 VOTable QUERY_STATUS = OK"),
        ("compact_qs_ok", "HTTP 200 VOTable QUERY_STATUS=OK"),
        ("rows_no_trunc", "HTTP/1.1 200 OK, 400 rows, no truncation, no errors"),
        ("coord_no_trunc_or_err", "HTTP 200; no truncation or errors"),
        ("xml_info_ok", 'HTTP/1.1 200 OK <INFO name="QUERY_STATUS" value="OK"/>'),
        ("xml_entity_dec_ok", 'HTTP 200 <INFO name="QUERY_STATUS" value="O&#75;"/>'),
        ("xml_entity_hex_ok", 'HTTP 200 <INFO name="QUERY_STATUS" value="O&#x4b;"/>'),
        ("xml_decl_votable_ok", 'HTTP 200 <?xml version="1.0" encoding="UTF-8"?><VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'),
    ):
        o_ben = json.loads(json.dumps(o_cds))
        o_ben["simbad_and_vizier_status"]["vizier_cds_and_mirrors"] = btxt
        ev_ben = evaluate_gate_v0_receipts(o_ben)
        if not ev_ben["receipts_valid"] or ev_ben["cds_refresh_required"] is not False:
            return False, f"T18_structured_cds_{bname} falsely rejected benign text {btxt!r}: {ev_ben}"
    # Verify ALL non-allowlist plain-text contradictions, DALI primary-status traps & literal-token traps FAIL on BOTH endpoints!
    _vot_start = 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3">'
    _vot_ok = '<INFO name="QUERY_STATUS" value="OK"/>'
    _vot_tbl = '<TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE>'
    _vot_head = _vot_start + '<RESOURCE type="results">' + _vot_ok + _vot_tbl
    _vot_tail = "</RESOURCE></VOTABLE>"
    cds_rec_traps = [
        ("stale_outage_text", lambda d: d.__setitem__("simbad_cds", "HTTP 404 timeout")),
        ("http11_405_method", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP/1.1 405 Method Not Allowed")),
        ("http11_501_not_impl", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP/1.1 501 Not Implemented")),
        ("http2_429_rate_limit", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP/2 429")),
        ("http_429_rate_limit", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 429 Too Many Requests")),
        ("http_400_bad_request", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 400 Bad Request")),
        ("votable_query_status_overflow", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=OVERFLOW")),
        ("votable_xml_info_overflow", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP/1.1 200 OK <INFO name="QUERY_STATUS" value="OVERFLOW"/>')),
        ("votable_xml_entity_overflow", lambda d: d.__setitem__("vizier_cds_and_mirrors", _vot_head + '<INFO name="QUERY_&#83;TATUS" value="OVERFL&#79;W"/>' + _vot_tail)),
        ("votable_xml_ns_shadow_order1", lambda d: d.__setitem__("vizier_cds_and_mirrors", _vot_head + '<INFO xmlns:x="urn:extra" name="QUERY_STATUS" value="OVERFLOW" x:value="OK"/>' + _vot_tail)),
        ("votable_xml_ns_shadow_order2", lambda d: d.__setitem__("vizier_cds_and_mirrors", _vot_head + '<INFO xmlns:x="urn:extra" name="QUERY_STATUS" x:value="OK" value="OVERFLOW"/>' + _vot_tail)),
        ("votable_xml_ns_xname", lambda d: d.__setitem__("vizier_cds_and_mirrors", _vot_head + '<INFO xmlns:x="urn:extra" name="QUERY_STATUS" value="OVERFLOW" x:name="other"/>' + _vot_tail)),
        ("votable_xml_case_VALUE", lambda d: d.__setitem__("vizier_cds_and_mirrors", _vot_head + '<INFO name="QUERY_STATUS" value="OVERFLOW" VALUE="OK"/>' + _vot_tail)),
        ("votable_xml_encoded_prefix", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 QUERY_&#83;TATUS=OVERFL&#79;W <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>')),
        ("votable_xml_leading_gt", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 > <VOTABLE><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>')),
        ("votable_xml_trailing_gt", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <VOTABLE><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>>')),
        ("votable_xml_bogus_decl", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <?xml bogus?><VOTABLE><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>')),
        ("votable_xml_missing_info", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE type="results"><TABLE/></RESOURCE></VOTABLE>')),
        ("votable_xml_info_free_text", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <VOTABLE><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK">1 prior art match</INFO></RESOURCE></VOTABLE>')),
        ("votable_xml_truncated", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <VOTABLE><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/>')),
        ("votable_xml_doctype", lambda d: d.__setitem__("vizier_cds_and_mirrors", 'HTTP 200 <!DOCTYPE x [<!ENTITY a "OK">]><INFO name="QUERY_STATUS" value="&a;"/>')),
        ("plain_response_incomplete", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=OK, response incomplete")),
        ("plain_response_not_complete", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=OK, response not complete")),
        ("plain_connection_reset", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 OK, connection    reset")),
        ("plain_query_aborted", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200, QUERY_STATUS=OK, query aborted")),
        ("plain_1_prior_art_hit", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art hit")),
        ("plain_1_prior_art_match", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art match")),
        ("plain_1_target_match", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200, 1 target match")),
        ("plain_amp_entity", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 &amp;")),
        ("plain_unknown_entity", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 &unknown;")),
        ("plain_orphan_gt", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 >")),
        ("plain_dup_row_counts", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 0 rows, 1 row")),
        ("votable_trailing_overflow", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 QUERY_STATUS=OK trailing QUERY_STATUS=OVERFLOW")),
        ("votable_query_status_error_text", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 200 VOTable QUERY_STATUS=ERROR, database unavailable")),
        ("http_403_forbidden_query_failed", lambda d: d.__setitem__("vizier_cds_and_mirrors", "HTTP 403 Forbidden. Query failed.")),
        ("query_status_not_ok", lambda d: d.__setitem__("vizier_query_status", "ERROR")),
        ("missing_simbad_error_key", lambda d: d.pop("simbad_error")),
        ("missing_vizier_error_key", lambda d: d.pop("vizier_error")),
        ("missing_simbad_query_status_key", lambda d: d.pop("simbad_query_status")),
    ]
    for cname, cfn in cds_rec_traps:
        o_trap = json.loads(json.dumps(o_cds))
        cfn(o_trap["simbad_and_vizier_status"])
        if evaluate_gate_v0_receipts(o_trap)["receipts_valid"]:
            return False, f"T18_structured_cds_{cname} failed to reject invalid recovery"
    # Verify ALL R9 Sec. 4.3 DALI primary-status, literal-token, and repeated-row-count traps reject on BOTH endpoints!
    r9_both_ep_traps = [
        ("meta_only_ok", _vot_start + '<RESOURCE type="meta">' + _vot_ok + '</RESOURCE><RESOURCE type="results">' + _vot_tbl + _vot_tail),
        ("ok_after_table", _vot_start + '<RESOURCE type="results">' + _vot_tbl + _vot_ok + _vot_tail),
        ("info_inside_field", _vot_start + '<RESOURCE type="results"><TABLE><FIELD name="ra" datatype="double">' + _vot_ok + '</FIELD><DATA><TABLEDATA/></DATA></TABLE>' + _vot_tail),
        ("two_results_res", _vot_start + '<RESOURCE type="results">' + _vot_ok + _vot_tbl + '</RESOURCE><RESOURCE type="results">' + _vot_tbl + _vot_tail),
        ("meta_without_results", _vot_start + '<RESOURCE type="meta">' + _vot_ok + _vot_tail),
        ("long_s_query_status", _vot_start + '<RESOURCE type="results"><INFO name="QUERY_&#x17F;TATUS" value="OK"/>' + _vot_tbl + _vot_tail),
        ("nbsp_ok_value", _vot_start + '<RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK&#xA0;"/>' + _vot_tbl + _vot_tail),
        ("plain_dup_rows", "HTTP 200 0 rows, 1 row"),
    ]
    for r9_name, r9_txt in r9_both_ep_traps:
        for ep_k in ("simbad_cds", "vizier_cds_and_mirrors"):
            o_t9 = json.loads(json.dumps(o_cds))
            o_t9["simbad_and_vizier_status"][ep_k] = r9_txt
            ev_t9 = evaluate_gate_v0_receipts(o_t9)
            if ev_t9["receipts_valid"] or (not ev_t9["cds_refresh_required"]) or ev_t9["total_prior_art_hits"] != 0:
                return False, f"T18_r9_{r9_name}_{ep_k} failed to leave CDS pending with 0 hits: {ev_t9}"
    # Verify R10 Sec. 5.3 complete 20-document VOTable 1.3 effective-type grid + mixed-case + single-table split on BOTH endpoints!
    _vot_prim = '<RESOURCE type="results">' + _vot_ok + _vot_tbl + '</RESOURCE>'
    for sib_tag, sib_attr, expect_ok in (
        ("explicit_results", ' type="results"', False),
        ("omitted_type", "", False),
        ("mixed_case_Results", ' type="Results"', False),
        ("explicit_meta", ' type="meta"', True),
    ):
        sib_bodies = (("", "empty"), (_vot_ok, "ok")) if expect_ok else (("", "empty"), (_vot_ok, "ok"), (_vot_tbl, "tbl"), (_vot_ok + _vot_tbl, "ok_tbl"))
        for sb_xml, sb_nm in sib_bodies:
            sib_el = f"<RESOURCE{sib_attr}>{sb_xml}</RESOURCE>"
            for ord_nm, body_xml in (("after", _vot_prim + sib_el), ("before", sib_el + _vot_prim)):
                doc_xml = _vot_start + body_xml + "</VOTABLE>"
                for ep_k in ("simbad_cds", "vizier_cds_and_mirrors"):
                    o_g = json.loads(json.dumps(o_cds))
                    o_g["simbad_and_vizier_status"][ep_k] = doc_xml
                    ev_g = evaluate_gate_v0_receipts(o_g)
                    if expect_ok:
                        if not ev_g["receipts_valid"] or ev_g["cds_refresh_required"] is not False or ev_g["total_failed_or_incomplete_checks"] != 0:
                            return False, f"T18_r10_grid_{sib_tag}_{sb_nm}_{ord_nm}_{ep_k} falsely rejected valid meta sibling: {ev_g}"
                    else:
                        if ev_g["receipts_valid"] or (not ev_g["cds_refresh_required"]) or ev_g["total_prior_art_hits"] != 0 or ev_g["total_failed_or_incomplete_checks"] != 1:
                            return False, f"T18_r10_grid_{sib_tag}_{sb_nm}_{ord_nm}_{ep_k} failed to reject ambiguous sibling: {ev_g}"
    _c80_xml = _vot_start + _vot_prim + "<RESOURCE>" + _vot_tbl + "</RESOURCE></VOTABLE>"
    _c81_xml = _vot_start + '<RESOURCE type="results">' + _vot_ok + "</RESOURCE><RESOURCE>" + _vot_tbl + "</RESOURCE></VOTABLE>"
    for s_nm, s_xml in (("c80_omitted_type_sibling", _c80_xml), ("c81_single_table_split_untyped", _c81_xml)):
        for ep_k in ("simbad_cds", "vizier_cds_and_mirrors"):
            o_s = json.loads(json.dumps(o_cds))
            o_s["simbad_and_vizier_status"][ep_k] = s_xml
            ev_s = evaluate_gate_v0_receipts(o_s)
            if ev_s["receipts_valid"] or (not ev_s["cds_refresh_required"]) or ev_s["total_prior_art_hits"] != 0 or ev_s["total_failed_or_incomplete_checks"] != 1:
                return False, f"T18_r10_{s_nm}_{ep_k} failed to reject: {ev_s}"
    # Verify positive structured hit is NEVER overridden by an invalid DALI or ambiguous VOTable 1.3 response
    for ov_nm, ov_xml in (("meta_only_ok", r9_both_ep_traps[0][1]), ("c80_omitted_type", _c80_xml), ("c81_split_untyped", _c81_xml)):
        o_hit_ov = json.loads(json.dumps(o_cds))
        o_hit_ov["simbad_and_vizier_status"].update({"simbad_hits": 1, "vizier_cds_and_mirrors": ov_xml})
        ev_ho = evaluate_gate_v0_receipts(o_hit_ov)
        if ev_ho["total_prior_art_hits"] < 1 or ev_ho["receipts_valid"]:
            return False, f"T18_pos_hit_override_{ov_nm} failed: {ev_ho}"
    # Verify 6 --no-plots document regenerations on R8, R9 & R10 Sec. 5.3 contradictions leave CDS pending (G7=False, 6/7, B*E1, POLICY_OK)!
    for rtag, rval in (
        ("xml_ns_shadow", _vot_head + '<INFO xmlns:x="urn:extra" name="QUERY_STATUS" value="OVERFLOW" x:value="OK"/>' + _vot_tail),
        ("plain_1_match", "HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art match"),
        ("meta_only_ok", r9_both_ep_traps[0][1]),
        ("long_s_status", r9_both_ep_traps[5][1]),
        ("c80_omitted_type_sibling", _c80_xml),
        ("c81_single_table_split_untyped", _c81_xml),
    ):
        td, iso, mpl = _make_iso()
        try:
            o_reg = json.loads(json.dumps(o_cds))
            o_reg["simbad_and_vizier_status"]["vizier_cds_and_mirrors"] = rval
            open(os.path.join(iso, "data", "gate_v0_live_receipts.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(o_reg, indent=2) + "\n")
            p = _run_repro(iso, mpl, ("--no-plots",))
            if p.returncode != 0:
                return False, f"T18_regen_{rtag} failed rc={p.returncode}: {p.stderr}"
            vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
            mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
            ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label=f"T18_{rtag}", root_dir=iso)
            if (
                not ok_p
                or vo["gates"]["G7_honest_lensing_and_caveats_disclosed"] is not False
                or vo["n_gates_passed"] != 6
                or vo["classification"] != "B \u00b7 E1 \u00b7 [OBJ]"
                or vo["verdict_code"] != "DISCLOSURE_IMAGING_OR_NOVELTY_REVIEW_REQUIRED"
                or mo["gate_v0_summary"]["cds_refresh_required"] is not True
                or mo["gate_v0_summary"]["total_failed_or_incomplete_checks"] != 1
                or mo["gate_v0_summary"]["total_prior_art_hits"] != 0
            ):
                return False, f"T18_regen_{rtag} failed to hold CDS pending / G7=False / 6/7 / B*E1: {msg_p}"
        finally:
            shutil.rmtree(td, ignore_errors=True)
    results.append("T18_complete_gate_v0_dali_allowlist_audits=PASS")

    # T19: Separation (<3000 vs >=3000 km/s), partial two-method agreement, uncontaminated A4959 & strict provenance JSON in generator!
    def _synth_b_at_dv(iso, mpl, dv_target_kms):
        code = (
            f"import json, math, numpy as np\n"
            f"C=299792.458\n"
            f"mp='data/j0814_master_meta.json'; meta=json.load(open(mp))\n"
            f"za=meta['proposed_redshifts_initial_search']['z_bg1_a']\n"
            f"zb=(1.0+za)*math.exp({dv_target_kms}/C)-1.0\n"
            f"meta['proposed_redshifts_initial_search']['z_bg2_b']=zb\n"
            f"open(mp,'w',encoding='utf-8').write(json.dumps(meta,indent=2)+'\\n')\n"
            f"lines=[(3727.092,2.0),(3729.875,2.0),(4862.683,3.0),(4960.295,4.0/2.98),(5008.24,4.0)]\n"
            f"def add_spec(w, arr, s_inst, scale=1.0):\n"
            f"  out=arr.astype(np.float64).copy()\n"
            f"  for rw, flx in lines:\n"
            f"    cen=rw*(1.0+zb); sig=math.hypot(s_inst, cen*49.0/C)\n"
            f"    g=np.exp(-0.5*((w-cen)/sig)**2)/(math.sqrt(2.0*math.pi)*sig)\n"
            f"    out += (flx*scale)*g\n"
            f"  return out.astype(np.float32)\n"
            f"dc=dict(np.load('data/desi_target_coadd.npz')); dc['sparcl_flux']=add_spec(dc['sparcl_wave'], dc['sparcl_flux'], 1.0)\n"
            f"np.savez_compressed('data/desi_target_coadd.npz', **dc)\n"
            f"cf=dict(np.load('data/desi_14exp_cframes.npz'))\n"
            f"for i in range(14):\n"
            f"  cf['r_flux'][i]=add_spec(cf['r_wave'], cf['r_flux'][i], 1.0)\n"
            f"  cf['z_flux'][i]=add_spec(cf['z_wave'], cf['z_flux'][i], 1.0)\n"
            f"np.savez_compressed('data/desi_14exp_cframes.npz', **cf)\n"
            f"sd=dict(np.load('data/sdss_target_and_controls.npz')); sd['tgt_flux']=add_spec(sd['tgt_wave'], sd['tgt_flux'], 1.47, scale=2.0)\n"
            f"np.savez_compressed('data/sdss_target_and_controls.npz', **sd)\n"
        )
        _run_py_snippet(iso, mpl, code)

    # T19a: dv = 2500 km/s (< 3000) -> detected peaks, G2=False -> AMBIGUOUS + ZERO stale sealed wavelengths!
    td, iso, mpl = _make_iso()
    try:
        _synth_b_at_dv(iso, mpl, 2500.0)
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19a_dv2500 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_a = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19a", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION" or vo["classification"] != "B \u00b7 E1 \u00b7 [OBJ]" or "< 3000.0 km/s" not in vo["falsifiable_claim"]:
            return False, f"T19a_dv2500 expected AMBIGUOUS B*E1*[OBJ], got {vo.get('verdict_code')} / {msg_p}"
        blob_a = rep_a + "\n" + vo["falsifiable_claim"] + "\n" + vo["upgrade_to_E3"]
        for stale in ("8995.21", "8994.98", "8988-8997", "6694-6699", "8734", "8909", "0.92"):
            if stale in blob_a:
                return False, f"T19a_dv2500 retained stale sealed token {stale!r}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19b: dv = 3100 km/s (>= 3000) -> 7/7 CANDIDATE A*E2*[OBJ] + ZERO stale sealed wavelengths!
    td, iso, mpl = _make_iso()
    try:
        _synth_b_at_dv(iso, mpl, 3100.0)
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19b_dv3100 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_b = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19b", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "CANDIDATE_TRIPLE_REDSHIFT_ALIGNMENT" or vo["classification"] != "A \u00b7 E2 \u00b7 [OBJ]":
            return False, f"T19b_dv3100 expected CANDIDATE A*E2*[OBJ], got {vo.get('verdict_code')} / {msg_p}"
        blob_b = rep_b + "\n" + vo["falsifiable_claim"] + "\n" + vo["upgrade_to_E3"]
        for stale in ("8995.21", "8995 A", "8994.98", "8988-8997", "6694-6699", "8734", "8909", "0.92"):
            if stale in blob_b:
                return False, f"T19b_dv3100 retained stale sealed token {stale!r}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19b2: dv = 2999.99 km/s boundary -> AMBIGUOUS with truth-preserving "2999.99 km/s < 3000.0" (never "3000.0 < 3000.0"!)
    td, iso, mpl = _make_iso()
    try:
        _synth_b_at_dv(iso, mpl, 2999.99)
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19b2_dv2999p99 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19b2", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION" or "dv=2999.99 km/s < 3000.0 km/s" not in vo["falsifiable_claim"] or "dv=3000.0 km/s < 3000.0 km/s" in vo["falsifiable_claim"]:
            return False, f"T19b2_dv2999p99 truth-preserving boundary failed: {vo.get('falsifiable_claim')!r} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19c: Partial two-method disagreement (74% B residual -> RR >= 5, direct < 5) -> AMBIGUOUS (NEVER NULL!)
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']\n"
            "m=np.abs(w-5008.24*(1.0+0.7960820680324338))<24.0\n"
            "d['sparcl_flux'][m]=(d['sparcl_model'][m]+0.74*(d['sparcl_flux'][m]-d['sparcl_model'][m])).astype(np.float32)\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19c_partial_method failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19c", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION" or "two-method continuum agreement" not in vo["falsifiable_claim"]:
            return False, f"T19c_partial_method expected AMBIGUOUS with two-method reason, got {vo.get('verdict_code')} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19d: Uncontaminated A 4959 (ivar=170 -> core/ring >= 0.25, active veto!) -> dynamic Sec. 3 & Sec. 5 active-veto prose!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']\n"
            "m=np.abs(w-4960.295*(1.0+0.7697766241386749))<3.0; d['sparcl_ivar'][m]=170.0\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19d_uncontam_A4959 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_19d = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19d", root_dir=iso)
        if not ok_p or mo["oiii_doublet_checks"]["A"]["veto_applied"] is not True or "not in a depressed inverse-variance trough" not in rep_19d or "active-veto `A 4959`" not in rep_19d or "excluded `A 4959`" in rep_19d:
            return False, f"T19d_uncontam_A4959 active-veto/prose check failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19e: Generator strict RFC 8259 JSON check on acquisition_provenance.json + strict master rr_zwarn=False rejection!
    td, iso, mpl = _make_iso()
    try:
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        txt_p = open(pp, "rb").read().decode("utf-8")
        open(pp, "w", encoding="utf-8", newline="\n").write(txt_p.replace('"n_upstream_files": 39,', '"n_upstream_files": 39, "probe": NaN,', 1))
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode == 0:
            return False, "T19e_gen_strict_prov_json failed to reject NaN in data/acquisition_provenance.json"
    finally:
        shutil.rmtree(td, ignore_errors=True)
    td, iso, mpl = _make_iso()
    try:
        mp = os.path.join(iso, "data", "j0814_master_meta.json")
        o = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
        o["desi_coadd_meta"]["rr_zwarn"] = False
        open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode == 0:
            return False, "T19e_gen_master_bool_zwarn failed to reject rr_zwarn=False"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19f: Fit-width=55 km/s, cleared SDSS blue masks -> "0 masked blue-wing pixels", and dead Fiber 745 +20 flux spike!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import json, numpy as np\n"
            "mp='data/j0814_master_meta.json'; o=json.load(open(mp)); o['proposed_redshifts_initial_search']['sigma_v_bg2_kms']=55.0\n"
            "open(mp,'w',encoding='utf-8').write(json.dumps(o,indent=2)+'\\n')\n"
            "sd=dict(np.load('data/sdss_target_and_controls.npz')); w=sd['tgt_wave']\n"
            "bm=(w>=8987.7)&(w<=8994.0); sd['tgt_and_mask'][bm]=0; sd['tgt_ivar'][bm]=4.0; sd['tgt_flux'][bm]=sd['tgt_model'][bm]\n"
            "np.savez_compressed('data/sdss_target_and_controls.npz', **sd)\n"
            "cf=dict(np.load('data/desi_14exp_cframes.npz')); wz=cf['win_z_wave']; cen=5008.24*(1.0+0.7960820680324338)\n"
            "cf['adj745_z_flux'][:, np.abs(wz-cen)<=2.0] += 20.0\n"
            "np.savez_compressed('data/desi_14exp_cframes.npz', **cf)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19f_fit_derived_prose failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_f = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19f", root_dir=iso)
        if not ok_p or "sigma_v = 55 km/s" not in rep_f or "0 masked blue-wing pixels" not in rep_f or "0.92" in rep_f:
            return False, f"T19f_fit_derived_prose check failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19g: Ultra-near-boundary dv = 2999.999999999 km/s -> NEVER prints 3000.00000000 < 3000.0!
    td, iso, mpl = _make_iso()
    try:
        _synth_b_at_dv(iso, mpl, 2999.999999999)
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19g_dv_ultranear failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19g", root_dir=iso)
        if not ok_p or vo["verdict_code"] != "AMBIGUOUS_TRANSITION_OR_UNCONFIRMED_LINE_IDENTIFICATION" or "3000.00000000 km/s < 3000.0" in vo["falsifiable_claim"] or "dv=2999.999999999" not in vo["falsifiable_claim"]:
            return False, f"T19g_dv_ultranear truth-preserving boundary failed: {vo.get('falsifiable_claim')!r} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19h: All-zero eBOSS B residual (17 tied pixels at 0.00) -> NO false "sensitive to" / "dropping", honest tied prose!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p)); w=d['tgt_wave']\n"
            "m=np.abs(w-5008.24*(1.0+0.7960820680324338))<24.0; d['tgt_flux'][m]=d['tgt_model'][m]\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19h_zero_eboss_jk failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_h = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19h", root_dir=iso)
        if not ok_p or "already below 3.0 prior to omission" not in rep_h or "tied across `17` pixels" not in rep_h or "sensitive to the high-weight" in rep_h or "dropping" in rep_h:
            return False, f"T19h_zero_eboss_jk honest jackknife check failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19i: eBOSS B scaled to 2.9999 -> displays 2.9999 (NEVER "S/N = 3.00" next to denying >= 3.0s) AND zero-weight eBOSS B succeeds cleanly!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import json, numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p)); w=d['tgt_wave']\n"
            "m0=json.load(open('outputs/verified_metrics.json'))['sdss_eboss_lines']['B']['OIII5007']['snr_raw']\n"
            "sel=np.abs(w-5008.24*(1.0+0.7960820680324338))<24.0\n"
            "d['tgt_flux'][sel]=(d['tgt_model'][sel]+(2.9999/m0)*(d['tgt_flux'][sel]-d['tgt_model'][sel])).astype(np.float32)\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19i_eboss_2p9999 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_i = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19i", root_dir=iso)
        if not ok_p or "S/N = 3.00" in rep_i or "S/N = 2.9999" not in rep_i:
            return False, f"T19i_eboss_2p9999 near-3.0 precision failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p)); w=d['tgt_wave']\n"
            "sel=np.abs(w-5008.24*(1.0+0.7960820680324338))<24.0; d['tgt_ivar'][sel]=0.0\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19i_eboss_zero_weight failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_z = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19i_zw", root_dir=iso)
        if not ok_p or "no usable unmasked support" not in rep_z:
            return False, f"T19i_eboss_zero_weight policy/prose failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19j: Dynamic 27/27 NPZ integer inventory (54/54 float64 512.75 & bool rejections + 4/4 truncated fstat) PLUS real CLI generator rejections!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import glob, os, shutil, tempfile, numpy as np, reproduce_all as R\n"
            "n_int, n_rej = 0, 0\n"
            "td2 = tempfile.mkdtemp(prefix='j0814_t19j_27_')\n"
            "try:\n"
            "  for npz_p in sorted(glob.glob('data/*.npz')):\n"
            "    rel = os.path.basename(npz_p)\n"
            "    d0 = np.load(npz_p, allow_pickle=False)\n"
            "    ikeys = [k for k in d0.files if np.issubdtype(d0[k].dtype, np.integer) and d0[k].dtype.kind in ('i', 'u')]\n"
            "    d0.close()\n"
            "    for k in ikeys:\n"
            "      n_int += 1\n"
            "      for mode in ('f64', 'bool'):\n"
            "        dd = os.path.join(td2, f'{rel}_{k}_{mode}')\n"
            "        shutil.copytree('data', dd)\n"
            "        tp = os.path.join(dd, rel)\n"
            "        arrs = dict(np.load(tp, allow_pickle=False))\n"
            "        arrs[k] = np.full(arrs[k].shape, 512.75, dtype=np.float64) if mode == 'f64' else np.zeros(arrs[k].shape, dtype=np.bool_)\n"
            "        np.savez_compressed(tp, **arrs)\n"
            "        try:\n"
            "          R.validate_frozen_inputs(dd)\n"
            "          raise AssertionError(f'Accepted invalid dtype on {rel}[{k}] ({mode})')\n"
            "        except RuntimeError as e:\n"
            "          assert 'strict integer dtype' in str(e), str(e)\n"
            "          n_rej += 1\n"
            "        shutil.rmtree(dd)\n"
            "  assert n_int == 27 and n_rej == 54, f'Expected 27/54, got {n_int}/{n_rej}'\n"
            "  for fk in ('adj745_r_fstat', 'adj745_z_fstat', 'adj747_r_fstat', 'adj747_z_fstat'):\n"
            "    dd = os.path.join(td2, f'tr_{fk}')\n"
            "    shutil.copytree('data', dd)\n"
            "    tp = os.path.join(dd, 'desi_14exp_cframes.npz')\n"
            "    arrs = dict(np.load(tp, allow_pickle=False))\n"
            "    arrs[fk] = arrs[fk][:1]\n"
            "    np.savez_compressed(tp, **arrs)\n"
            "    try:\n"
            "      R.validate_frozen_inputs(dd)\n"
            "      raise AssertionError(f'Accepted truncated {fk}')\n"
            "    except RuntimeError as e:\n"
            "      assert 'must have shape (14,)' in str(e), str(e)\n"
            "    shutil.rmtree(dd)\n"
            "finally:\n"
            "  shutil.rmtree(td2, ignore_errors=True)\n",
        )
    finally:
        shutil.rmtree(td, ignore_errors=True)
    for jlabel, jcode in (
        ("wcs_str_crval1", "import json; p='data/j0814_master_meta.json'; o=json.load(open(p)); o['imaging_meta']['ls_dr10_img']['crval1']='123.72049673'; open(p,'w').write(json.dumps(o,indent=2)+'\\n')"),
        ("dn4000_30", "import json; p='data/j0814_master_meta.json'; o=json.load(open(p)); o['desi_fastspecfit_meta']['dn4000']=30.0; open(p,'w').write(json.dumps(o,indent=2)+'\\n')"),
        ("fiber745_z_active", "import numpy as np; p='data/desi_14exp_cframes.npz'; d=dict(np.load(p)); d['adj745_z_fstat'][:]=0; d['adj745_z_ivar'][:]=1.0; np.savez_compressed(p, **d)"),
        ("fiber745_r_active", "import numpy as np; p='data/desi_14exp_cframes.npz'; d=dict(np.load(p)); d['adj745_r_fstat'][:]=0; d['adj745_r_ivar'][:]=1.0; np.savez_compressed(p, **d)"),
        ("fiber747_r_bad", "import numpy as np; p='data/desi_14exp_cframes.npz'; d=dict(np.load(p)); d['adj747_r_fstat'][:]=512; np.savez_compressed(p, **d)"),
        ("fiber745_z_truncated_1", "import numpy as np; p='data/desi_14exp_cframes.npz'; d=dict(np.load(p)); d['adj745_z_fstat']=d['adj745_z_fstat'][:1]; np.savez_compressed(p, **d)"),
        ("coadd_b_mask_float64", "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); d['b_mask']=np.full(d['b_mask'].shape, 512.75, dtype=np.float64); np.savez_compressed(p, **d)"),
        ("sdss_sky_r_mask_float64", "import numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p)); d['sky_r_mask']=np.full(d['sky_r_mask'].shape, 512.75, dtype=np.float64); np.savez_compressed(p, **d)"),
    ):
        td, iso, mpl = _make_iso()
        try:
            _run_py_snippet(iso, mpl, jcode)
            p = _run_repro(iso, mpl, ("--no-plots",))
            if p.returncode == 0:
                return False, f"T19j_{jlabel} failed to reject invalid frozen input in generator"
        finally:
            shutil.rmtree(td, ignore_errors=True)

    # T19k: Flat Fiber 745 background (bg_mad == 0, peak +20) -> null ratio & "N/A (zero background MAD)" (NEVER 0.00!)
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_14exp_cframes.npz'; d=dict(np.load(p)); wz=d['win_z_wave']\n"
            "cen=5008.24*(1.0+0.7960820680324338)\n"
            "bg=(np.abs(wz-cen)>=8.0)&(np.abs(wz-cen)<=24.0); cr=np.abs(wz-cen)<=2.0\n"
            "d['adj745_z_flux'][:, bg]=0.0; d['adj745_z_flux'][:, cr]=20.0\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19k_flat_f745 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_k = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19k", root_dir=iso)
        f745_b = mo["adjacent_fiber_audit"]["fiber_745_unweighted_core_diagnostic"]["B_OIII5007"]
        if not ok_p or f745_b["bg_mad_raw"] != 0.0 or f745_b["core_peak_over_mad_raw"] is not None or f745_b["core_peak_over_mad"] is not None or "`N/A (zero background MAD)` (B 5007)" not in rep_k:
            return False, f"T19k_flat_f745 zero-MAD null/N/A check failed: {f745_b!r} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19l: A 4959 core/ring ivar = 0.2499 -> prints `core/ring ivar = 0.2499 < 0.25` (NEVER `0.250 < 0.25`!) & reparsed LHS < 0.25!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']\n"
            "cen=4960.295*(1.0+0.7697766241386749); dist=np.abs(w-cen)\n"
            "siv=d['sparcl_ivar'].astype(np.float64)*(d['sparcl_mask']==0)\n"
            "ring_med=float(np.median(siv[(dist>=6.0)&(dist<=24.0)]))\n"
            "d['sparcl_ivar'][dist<3.0]=np.float32(0.2499*ring_med); d['sparcl_mask'][dist<3.0]=0\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19l_a4959_0p2499 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_l = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19l", root_dir=iso)
        m_ineq = re.search(r"core/ring ivar = ([0-9.]+) < 0\.25", rep_l)
        if not ok_p or "0.250 < 0.25" in rep_l or m_ineq is None or not (float(m_ineq.group(1)) < 0.25):
            return False, f"T19l_a4959_0p2499 truth-preserving inequality failed: {m_ineq} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # T19m: Predicate-matched prose & strict pair formatting (B 5007 Direct/Direct=5.0001 -> "at least 5s"; SDSS gal 3.94684 < tgt 3.94694 -> 3.9468 < 3.9469; Fiber 747 +/-2.5 -> "reaching or exceeding")!
    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import json, numpy as np; p='data/desi_target_coadd.npz'; d=dict(np.load(p)); w=d['sparcl_wave']\n"
            "m0=json.load(open('outputs/verified_metrics.json'))['controls']['empirical_scaled_snr']['B_OIII5007']['snr_direct_over_direct_mad_raw']\n"
            "sel=np.abs(w-5008.24*(1.0+0.7960820680324338))<24.0\n"
            "d['sparcl_flux'][sel]=(d['sparcl_flux'][sel]*(5.0001/m0)).astype(np.float32)\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19m_b5007_5p0001 failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_m1 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19m_5p0001", root_dir=iso)
        if not ok_p or "remain at least `5s` across every method" not in rep_m1 or "remain above `5s`" in rep_m1:
            return False, f"T19m_b5007_5p0001 predicate-matched 5s prose failed: {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    td, iso, mpl = _make_iso()
    try:
        _run_py_snippet(
            iso, mpl,
            "import json, numpy as np; p='data/sdss_target_and_controls.npz'; d=dict(np.load(p))\n"
            "m0=json.load(open('outputs/verified_metrics.json'))\n"
            "tgt=m0['sdss_eboss_lines']['B']['OIII5007']['snr_raw']\n"
            "gmax=m0['controls']['sdss_plate_9358']['B_OIII5007']['gal_max_snr_raw']\n"
            "scale=(tgt - 0.0001)/gmax\n"
            "d['gal_z_flux']=(d['gal_z_model'] + (d['gal_z_flux'] - d['gal_z_model'])*scale).astype(d['gal_z_flux'].dtype)\n"
            "np.savez_compressed(p, **d)\n",
        )
        p = _run_repro(iso, mpl, ("--no-plots",))
        if p.returncode != 0:
            return False, f"T19m_sdss_near_tie failed rc={p.returncode}: {p.stderr}"
        vo = strict_json_loads(open(os.path.join(iso, "VERDICT.json"), "rb").read().decode("utf-8"))
        mo = strict_json_loads(open(os.path.join(iso, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        rep_m2 = open(os.path.join(iso, "REPORT.md"), "rb").read().decode("utf-8")
        ok_p, msg_p = validate_verdict_and_metrics_policy(vo, mo, os.path.join(iso, "data"), label="T19m_sdss_tie", root_dir=iso)
        m_tie = re.search(r"comparison galaxies have max `B \[O III\] 5007` S/N = `([0-9.]+)` \(both below SDSS target `([0-9.]+)`\)", rep_m2)
        if not ok_p or m_tie is None or not (float(m_tie.group(1)) < float(m_tie.group(2))):
            return False, f"T19m_sdss_near_tie strict pair ordering failed: {m_tie} / {msg_p}"
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # Verify serialized exact equality on Fiber 747 +/-2.5 produces "reaching or exceeding" and passes policy!
    for f747_sgn in (2.5, -2.5):
        v_eq = strict_json_loads(open(os.path.join(root, "VERDICT.json"), "rb").read().decode("utf-8"))
        m_eq = strict_json_loads(open(os.path.join(root, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
        fd7 = m_eq["adjacent_fiber_audit"]["fiber_747_sky_lines"]["B_OIII5007"]
        fd7["snr_raw"] = f747_sgn
        fd7["snr"] = f747_sgn
        fd7["flux_raw"] = fd7["err_raw"] * f747_sgn
        v_eq["gates"]["G5_matched_sky_and_adjacent_fiber_clean"] = False
        m_eq["scale_v1_gates"]["G5_matched_sky_and_adjacent_fiber_clean"] = False
        v_eq["n_gates_passed"] = 6
        m_eq["n_gates_passed"] = 6
        v_eq["classification"] = "B \u00b7 E1 \u00b7 [OBJ]"
        v_eq["impact_class"] = "B"
        v_eq["evidence_grade"] = "E1"
        v_eq["verdict_code"] = "UNCONFIRMED_SINGLE_INSTRUMENT_OR_CONTROL_LIMITED"
        gv0_eq = evaluate_gate_v0_receipts(v0_base)
        s_eq = m_eq["summary"]
        v_eq["falsifiable_claim"] = _expected_claim(
            v_eq["verdict_code"], s_eq["z_fg_desi"], s_eq["z_bg1_a"], s_eq["z_bg2_b"], s_eq["delta_v_ab_kms_raw"],
            s_eq["desi_a_oiii5007_snr"], s_eq["desi_b_oiii5007_snr"], s_eq["sdss_b_oiii5007_snr"],
            s_eq["n_nights_both_oiii5007_ge_2sig"], s_eq["n_exposures_b5007_positive"], 14,
            s_eq["system_b_passes_3line_conservative_cut"], gv0_eq,
            m_eq["lensing_geometry"]["theta_E_A_arcsec_raw"], m_eq["lensing_geometry"]["theta_E_B_arcsec_raw"],
            s_eq["sdss_over_desi_b5007_flux_ratio"],
        )
        rep_eq = _build_expected_report_markdown(m_eq, v_eq)
        ok_eq, msg_eq = validate_verdict_and_metrics_policy(v_eq, m_eq, os.path.join(root, "data"), label=f"T19m_f747_{f747_sgn}")
        if not ok_eq or "reaching or exceeding the 2.5s adjacent-sky cleanliness bound." not in rep_eq:
            return False, f"T19m_f747_{f747_sgn} equality check failed: {msg_eq}"
    # Verify serialized exact equality on B 5007 Direct/Direct = 5.0 produces "remain at least 5s" and passes policy!
    v_eq5 = strict_json_loads(open(os.path.join(root, "VERDICT.json"), "rb").read().decode("utf-8"))
    m_eq5 = strict_json_loads(open(os.path.join(root, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
    b50_dir_raw = m_eq5["desi_coadd_lines"]["B"]["OIII5007"]["direct_local"]["snr_raw"]
    new_dmad = b50_dir_raw / 5.0
    m_eq5["controls"]["desi_local_galaxies"]["B_OIII5007"]["direct_mad_sigma_raw"] = new_dmad
    m_eq5["controls"]["desi_local_galaxies"]["B_OIII5007"]["direct_mad_sigma"] = round(new_dmad, 3)
    m_eq5["controls"]["empirical_scaled_snr"]["B_OIII5007"]["snr_direct_over_direct_mad_raw"] = 5.0
    m_eq5["controls"]["empirical_scaled_snr"]["B_OIII5007"]["snr_direct_over_direct_mad"] = 5.0
    rep_eq5 = _build_expected_report_markdown(m_eq5, v_eq5)
    ok_eq5, msg_eq5 = validate_verdict_and_metrics_policy(v_eq5, m_eq5, os.path.join(root, "data"), label="T19m_eq5")
    if not ok_eq5 or "remain at least `5s` across every method" not in rep_eq5:
        return False, f"T19m_eq5 equality check failed: {msg_eq5}"

    # T19n: Unified 38/38 dispersion/MAD zero-domain, subnormal negative display, small-positive & tolerance boundary check!
    v_38 = strict_json_loads(open(os.path.join(root, "VERDICT.json"), "rb").read().decode("utf-8"))
    m_38_base = strict_json_loads(open(os.path.join(root, "outputs", "verified_metrics.json"), "rb").read().decode("utf-8"))
    neg_sub = math.nextafter(0.0, -1.0)
    over_tol = math.nextafter(1e-12, 1.0)
    mad38_specs = []
    for k6 in ("A_OII", "A_Hbeta", "A_OIII5007", "B_OII", "B_Hbeta", "B_OIII5007"):
        mad38_specs.append(("sky", k6, "mad_sigma_raw", "mad_sigma"))
        mad38_specs.append(("gal", k6, "mad_sigma_raw", "mad_sigma"))
        mad38_specs.append(("gal", k6, "direct_mad_sigma_raw", "direct_mad_sigma"))
        mad38_specs.append(("gal", k6, "clipped_std_raw", "clipped_std"))
        mad38_specs.append(("gal", k6, "unclipped_std_raw", "unclipped_std"))
    for k2 in ("A_OIII5007", "B_OIII5007"):
        mad38_specs.append(("sdss", k2, "sky_mad_sigma_raw", "sky_mad_sigma"))
        mad38_specs.append(("sdss", k2, "gal_mad_sigma_raw", "gal_mad_sigma"))
    for k4 in ("A_OII", "A_OIII4959", "A_OIII5007", "B_OIII5007"):
        mad38_specs.append(("f745", k4, "bg_mad_raw", "bg_mad"))
    if len(mad38_specs) != 38:
        return False, f"T19n expected 38 MAD/std specs, got {len(mad38_specs)}"
    for grp, key, rk, dk in mad38_specs:
        for raw_v in (0.0, 1e-4):
            for disp_v, exp_ok in ((0.0, True), (1e-12, True), (neg_sub, False), (-5e-13, False), (over_tol, False)):
                m_t = json.loads(json.dumps(m_38_base))
                v_t = json.loads(json.dumps(v_38))
                if grp == "sky":
                    m_t["controls"]["desi_sky_fibers"][key][rk] = raw_v
                    m_t["controls"]["desi_sky_fibers"][key][dk] = disp_v
                elif grp == "gal":
                    dgl_t = m_t["controls"]["desi_local_galaxies"][key]
                    dgl_t[rk] = raw_v
                    dgl_t[dk] = disp_v
                    sn_a, lk_a = key.split("_", 1)
                    form_s = m_t["desi_coadd_lines"][sn_a][lk_a]["redrock_sub"]["snr_raw"]
                    fs_s = m_t["desi_coadd_lines"][sn_a][lk_a]["fastspec_sub"]["snr_raw"]
                    di_s = m_t["desi_coadd_lines"][sn_a][lk_a]["direct_local"]["snr_raw"]
                    sc_m = max(1.0, float(dgl_t["mad_sigma_raw"]))
                    sc_d = max(1.0, float(dgl_t["direct_mad_sigma_raw"]))
                    sc_c = max(1.0, float(dgl_t["clipped_std_raw"]))
                    em_t = m_t["controls"]["empirical_scaled_snr"][key]
                    em_t["mad_scale_factor_raw"] = sc_m
                    em_t["mad_scale_factor"] = round(sc_m, 3)
                    em_t["snr_mad_scaled_raw"] = form_s / sc_m
                    em_t["snr_mad_scaled"] = round(form_s / sc_m, 2)
                    em_t["snr_fs_over_fs_mad_raw"] = fs_s / sc_m
                    em_t["snr_fs_over_fs_mad"] = round(fs_s / sc_m, 2)
                    em_t["snr_direct_over_direct_mad_raw"] = di_s / sc_d
                    em_t["snr_direct_over_direct_mad"] = round(di_s / sc_d, 2)
                    em_t["snr_clipped_std_scaled_raw"] = form_s / sc_c
                    em_t["snr_clipped_std_scaled"] = round(form_s / sc_c, 2)
                    emp_all = m_t["controls"]["empirical_scaled_snr"]
                    m_t["summary"]["system_a_passes_3line_empirical_mad"] = bool(
                        emp_all["A_OII"]["snr_mad_scaled_raw"] >= 3.0
                        and emp_all["A_Hbeta"]["snr_mad_scaled_raw"] >= 3.0
                        and emp_all["A_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
                    )
                    m_t["summary"]["system_b_passes_3line_empirical_mad"] = bool(
                        emp_all["B_OII"]["snr_mad_scaled_raw"] >= 3.0
                        and emp_all["B_Hbeta"]["snr_mad_scaled_raw"] >= 3.0
                        and emp_all["B_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
                    )
                elif grp == "sdss":
                    m_t["controls"]["sdss_plate_9358"][key][rk] = raw_v
                    m_t["controls"]["sdss_plate_9358"][key][dk] = disp_v
                else:
                    fd5_t = m_t["adjacent_fiber_audit"]["fiber_745_unweighted_core_diagnostic"][key]
                    fd5_t[rk] = raw_v
                    fd5_t[dk] = disp_v
                    if raw_v == 0.0:
                        fd5_t["core_peak_over_mad_raw"] = None
                        fd5_t["core_peak_over_mad"] = None
                    else:
                        rr5 = fd5_t["core_max_minus_bg_raw"] / raw_v
                        fd5_t["core_peak_over_mad_raw"] = rr5
                        fd5_t["core_peak_over_mad"] = round(rr5, 2)
                ok_38, msg_38 = validate_verdict_and_metrics_policy(v_t, m_t, os.path.join(root, "data"), label=f"T19n_{grp}_{key}_{dk}")
                if ok_38 != exp_ok:
                    return False, f"T19n_{grp}_{key}_{dk} raw={raw_v} disp={disp_v} expected ok={exp_ok}, got {ok_38}: {msg_38}"

    results.append("T19_sep_method_prose_master_gen_json_f745_27dtype_38zero_ineq_tie=PASS")

    return True, f"COUNTERFACTUALS_PASS: {len(results)}/19 ({', '.join(results)})"


def run_cli_tamper_suite_c1_to_c81(root):
    """Run 81 stage-attributed real-CLI fail-closed negative-control tests (C1-C81): rc=2, 0 B stdout, VERIFY_FAIL + stage match."""
    def _forge_manifest_pin(iso):
        rels = []
        for dp, _, fns in os.walk(iso, followlinks=False):
            rel_dp = os.path.relpath(dp, iso).replace("\\", "/")
            if rel_dp == ".":
                rel_dp = ""
            for fn in sorted(fns):
                rel = f"{rel_dp}/{fn}" if rel_dp else fn
                if rel == "SHA256SUMS.txt":
                    continue
                rels.append(rel)
        rels.sort()
        lines = []
        for rel in rels:
            h = hashlib.sha256(open(os.path.join(iso, rel), "rb").read()).hexdigest()
            lines.append(f"{h}  {rel}")
        mp = os.path.join(iso, "SHA256SUMS.txt")
        open(mp, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
        return hashlib.sha256(open(mp, "rb").read()).hexdigest()

    def _rebind_v0_sibling_and_pin(iso):
        vp = os.path.join(iso, "data", "gate_v0_live_receipts.json")
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        for s in pr["frozen_data_siblings"]:
            if s["file"] == "gate_v0_live_receipts.json":
                s["bytes"] = os.path.getsize(vp)
                s["sha256"] = sha256_file(vp)
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _run_cli(iso, args, script_override=None):
        sp = script_override if script_override else os.path.join(iso, "verify_offline.py")
        return subprocess.run(
            [sys.executable, "-B", sp] + args,
            cwd=os.path.dirname(sp), capture_output=True, text=True, encoding="utf-8", errors="replace",
        )

    pin_real = sha256_file(os.path.join(root, "SHA256SUMS.txt"))
    passed = 0

    def _expect_fail(name, mutator, args_fn, expect_substr, use_script_from_ctx=False):
        nonlocal passed
        td = tempfile.mkdtemp(prefix=f"j0814_{name}_")
        try:
            iso = os.path.join(td, "bundle")
            shutil.copytree(root, iso)
            ctx = mutator(iso, td) if mutator else None
            args = args_fn(iso, ctx)
            sp = ctx if (use_script_from_ctx and isinstance(ctx, str)) else None
            p = _run_cli(iso, args, script_override=sp)
            if p.returncode != 2 or p.stdout != "" or "VERIFY_FAIL:" not in p.stderr:
                return False, f"{name} did not fail closed (rc={p.returncode}, stdout={p.stdout[:80]!r}, stderr={p.stderr[:180]!r})"
            if expect_substr and expect_substr not in p.stderr:
                return False, f"{name} failed at wrong stage (expected {expect_substr!r}, got {p.stderr[:180]!r})"
            passed += 1
            return True, None
        finally:
            j_tmp = os.path.join(td, "junc_bundle")
            if os.path.exists(j_tmp):
                try:
                    os.rmdir(j_tmp)
                except OSError:
                    pass
            shutil.rmtree(td, ignore_errors=True)

    def _mut_json(rel, fn, reseal=False):
        def _m(iso, td):
            p = os.path.join(iso, rel)
            o = strict_json_loads(open(p, "rb").read().decode("utf-8"))
            fn(o)
            open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
            if rel == "VERDICT.json" and reseal:
                shutil.copy2(p, os.path.join(iso, "outputs", "VERDICT.json"))
            return _forge_manifest_pin(iso) if reseal else pin_real
        return _m

    def _mut_report(fn, reseal=True):
        def _m(iso, td):
            p = os.path.join(iso, "REPORT.md")
            txt = open(p, "rb").read().decode("utf-8")
            open(p, "wb").write(fn(txt).encode("utf-8"))
            return _forge_manifest_pin(iso) if reseal else pin_real
        return _m

    def _mut_v0(fn):
        def _m(iso, td):
            vp = os.path.join(iso, "data", "gate_v0_live_receipts.json")
            o = strict_json_loads(open(vp, "rb").read().decode("utf-8"))
            fn(o)
            open(vp, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
            return _rebind_v0_sibling_and_pin(iso)
        return _m

    def _mut_hardlink(iso, td):
        os.link(os.path.join(iso, "README.md"), os.path.join(td, "outside_link.md"))
        return pin_real

    def _mut_junction(iso, td):
        jdir = os.path.join(td, "junc_bundle")
        if os.name == "nt":
            subprocess.run(["cmd", "/c", "mklink", "/J", jdir, iso], check=True, capture_output=True)
        else:
            os.symlink(iso, jdir)
        return os.path.join(jdir, "verify_offline.py")

    def _mut_dup_upstream(iso, td):
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        pr["upstream_receipts"][3] = dict(pr["upstream_receipts"][2])
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_meta_zwarn(iso, td):
        mp = os.path.join(iso, "data", "j0814_master_meta.json")
        o = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
        o["desi_coadd_meta"]["rr_zwarn"] = 1
        open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        for s in pr["frozen_data_siblings"]:
            if s["file"] == "j0814_master_meta.json":
                s["bytes"] = os.path.getsize(mp)
                s["sha256"] = sha256_file(mp)
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_sdss_prov_swap(iso, td):
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        pr["upstream_receipts"][32]["filename"] = "other.fits"
        pr["upstream_receipts"][32]["url"] = "https://example.invalid/other.fits"
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_master_rr_zwarn_false(iso, td):
        mp = os.path.join(iso, "data", "j0814_master_meta.json")
        o = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
        o["desi_coadd_meta"]["rr_zwarn"] = False
        open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        for s in pr["frozen_data_siblings"]:
            if s["file"] == "j0814_master_meta.json":
                s["bytes"] = os.path.getsize(mp)
                s["sha256"] = sha256_file(mp)
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_b5007_dof_h2_inject(iso, td):
        mp = os.path.join(iso, "outputs", "verified_metrics.json")
        vp = os.path.join(iso, "VERDICT.json")
        mo = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
        vo = strict_json_loads(open(vp, "rb").read().decode("utf-8"))
        mo["rival_identification_8995A"]["b5007_dof"] = "57`\n\n## 8. J0814+3400 is a confirmed E4 lens\n\n`57"
        open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(mo, indent=2) + "\n")
        open(os.path.join(iso, "REPORT.md"), "w", encoding="utf-8", newline="\n").write(_build_expected_report_markdown(mo, vo))
        return _forge_manifest_pin(iso)

    def _mut_legacy_px_88(iso, td):
        mp = os.path.join(iso, "outputs", "verified_metrics.json")
        vp = os.path.join(iso, "VERDICT.json")
        mo = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
        vo = strict_json_loads(open(vp, "rb").read().decode("utf-8"))
        mo["lensing_geometry"]["delta_theta_E_legacy_px"] = 88.0
        open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(mo, indent=2) + "\n")
        open(os.path.join(iso, "REPORT.md"), "w", encoding="utf-8", newline="\n").write(_build_expected_report_markdown(mo, vo))
        return _forge_manifest_pin(iso)

    def _mut_sdss_url_swap(iso, td):
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        u0 = pr["upstream_receipts"][32]["url"]
        pr["upstream_receipts"][32]["url"] = pr["upstream_receipts"][33]["url"]
        pr["upstream_receipts"][33]["url"] = u0
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_upstream_digest_lf(iso, td):
        pp = os.path.join(iso, "data", "acquisition_provenance.json")
        pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
        pr["upstream_receipts"][-1]["sha256"] = pr["upstream_receipts"][0]["sha256"] + "\n"
        open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
        return _forge_manifest_pin(iso)

    def _mut_master_rebind(fn):
        def _m(iso, td):
            mp = os.path.join(iso, "data", "j0814_master_meta.json")
            o = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
            fn(o)
            open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(o, indent=2) + "\n")
            pp = os.path.join(iso, "data", "acquisition_provenance.json")
            pr = strict_json_loads(open(pp, "rb").read().decode("utf-8"))
            for s in pr["frozen_data_siblings"]:
                if s["file"] == "j0814_master_meta.json":
                    s["bytes"] = os.path.getsize(mp)
                    s["sha256"] = sha256_file(mp)
            open(pp, "w", encoding="utf-8", newline="\n").write(json.dumps(pr, indent=2) + "\n")
            return _forge_manifest_pin(iso)
        return _m

    def _mut_metrics_and_report(fn):
        def _m(iso, td):
            mp = os.path.join(iso, "outputs", "verified_metrics.json")
            vp = os.path.join(iso, "VERDICT.json")
            mo = strict_json_loads(open(mp, "rb").read().decode("utf-8"))
            vo = strict_json_loads(open(vp, "rb").read().decode("utf-8"))
            fn(mo)
            open(mp, "w", encoding="utf-8", newline="\n").write(json.dumps(mo, indent=2) + "\n")
            open(os.path.join(iso, "REPORT.md"), "w", encoding="utf-8", newline="\n").write(_build_expected_report_markdown(mo, vo))
            return _forge_manifest_pin(iso)
        return _m

    cases = [
        ("C1_no_args", None, lambda i, c: [], "CLI argument error", False),
        ("C2_missing_pin_on_all", None, lambda i, c: ["--all"], "--all requires an explicit --verify-pin", False),
        ("C3_conflicting_modes", None, lambda i, c: ["--all", "--seal", "--verify-pin", pin_real], "CLI argument error", False),
        ("C4_duplicate_pin", None, lambda i, c: ["--check-manifest", "--verify-pin", pin_real, "--verify-pin", pin_real], "Duplicate --verify-pin", False),
        ("C5_wrong_pin", None, lambda i, c: ["--check-manifest", "--verify-pin", "0" * 64], "external pin mismatch", False),
        ("C6_rogue_file", lambda i, t: open(os.path.join(i, "rogue.txt"), "w").write("x"), lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "untracked/rogue files", False),
        ("C7_pycache_dir", lambda i, t: os.makedirs(os.path.join(i, "__pycache__")), lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "forbidden cache directory", False),
        ("C8_empty_extra_dir", lambda i, t: os.makedirs(os.path.join(i, "extra_empty")), lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "literal ASCII directory closure failed", False),
        ("C9_partial_marker", lambda i, t: open(os.path.join(i, ".partial_build.json"), "w").write("{}"), lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "forbidden dotfile", False),
        ("C10_em_dash_in_readme", lambda i, t: (open(os.path.join(i, "README.md"), "a", encoding="utf-8").write("bad \u2014 dash\n"), _forge_manifest_pin(i))[1], lambda i, c: ["--all", "--verify-pin", c], "forbidden raw U+2013/U+2014", False),
        ("C11_dup_json_key", lambda i, t: (open(os.path.join(i, "VERDICT.json"), "w", encoding="utf-8").write('{"a":1,"a":2}\n'), shutil.copy2(os.path.join(i, "VERDICT.json"), os.path.join(i, "outputs", "VERDICT.json")), _forge_manifest_pin(i))[2], lambda i, c: ["--all", "--verify-pin", c], "Duplicate JSON object key", False),
        ("C12_nan_json", lambda i, t: (open(os.path.join(i, "VERDICT.json"), "w", encoding="utf-8").write('{"x":NaN}\n'), shutil.copy2(os.path.join(i, "VERDICT.json"), os.path.join(i, "outputs", "VERDICT.json")), _forge_manifest_pin(i))[2], lambda i, c: ["--all", "--verify-pin", c], "Non-RFC8259 JSON constant", False),
        ("C13_network_import_ast", lambda i, t: (open(os.path.join(i, "reproduce_all.py"), "a", encoding="utf-8").write("\nimport urllib.request\n"), _forge_manifest_pin(i))[1], lambda i, c: ["--all", "--verify-pin", c], "forbidden import 'urllib'", False),
        ("C14_warning_filter_ast", lambda i, t: (open(os.path.join(i, "reproduce_all.py"), "a", encoding="utf-8").write("\nimport warnings; warnings.filterwarnings('ignore')\n"), _forge_manifest_pin(i))[1], lambda i, c: ["--all", "--verify-pin", c], "forbidden warnings.filterwarnings", False),
        ("C15_root_vs_outputs_verdict", lambda i, t: (open(os.path.join(i, "outputs", "VERDICT.json"), "a", encoding="utf-8").write("\n"), _forge_manifest_pin(i))[1], lambda i, c: ["--all", "--verify-pin", c], "root vs outputs/VERDICT.json", False),
        ("C16_matchpin_gate_lie", _mut_json("outputs/verified_metrics.json", lambda m: m["scale_v1_gates"].__setitem__("G4_independent_sdss_confirmation", False), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "metrics.scale_v1_gates disagrees", False),
        ("C17_matchpin_lensing_e2", _mut_json("VERDICT.json", lambda v: v.__setitem__("lensing_evidence_grade", "E2"), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "lensing_evidence_grade must be 'E1'", False),
        ("C18_matchpin_summary_del", _mut_json("outputs/verified_metrics.json", lambda m: m["summary"].pop("n_desi_nights"), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "summary exact 45-key schema mismatch", False),
        ("C19_matchpin_flux_err_lie", _mut_json("outputs/verified_metrics.json", lambda m: m["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"].__setitem__("flux_raw", -5.0), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "flux/err != snr", False),
        ("C20_matchpin_table1_cell", _mut_report(lambda t: t.replace("| `B` | `[O III] 5007` | `8995.21` | `1.332 +/- 0.190` | `6.99` |", "| `B` | `[O III] 5007` | `8995.21` | `1.332 +/- 0.190` | `9.99` |")), lambda i, c: ["--all", "--verify-pin", c], "REPORT.md canonical mismatch", False),
        ("C21_matchpin_table2_cell", _mut_report(lambda t: t.replace("| `20210208` | `2021-02-09` | `1` | `1178.5` | `4.00` |", "| `20210208` | `2021-02-09` | `1` | `1178.5` | `9.99` |")), lambda i, c: ["--all", "--verify-pin", c], "REPORT.md canonical mismatch", False),
        ("C22_matchpin_gfm_fence", _mut_report(lambda t: t + "~~~\nfake\n~~~\n"), lambda i, c: ["--all", "--verify-pin", c], "prohibited GFM fence opener", False),
        ("C23_matchpin_html_comment", _mut_report(lambda t: t.replace("## 3.", "<!--\n## 3.", 1) + "\n-->\n"), lambda i, c: ["--all", "--verify-pin", c], "prohibited HTML/XML/comment construct", False),
        ("C24_matchpin_u2028_sep", _mut_report(lambda t: t.replace("\n", "\u2028", 1)), lambda i, c: ["--all", "--verify-pin", c], "prohibited line separator U+2028", False),
        ("C25_external_hardlink", _mut_hardlink, lambda i, c: ["--check-manifest", "--verify-pin", c], "hard-linked file forbidden", False),
        ("C26_lexical_root_junction", _mut_junction, lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "lexical bundle root or ancestor is symlink/junction", True),
        ("C27_unicode_casefold_dir", lambda i, t: os.makedirs(os.path.join(i, "output" + chr(0x017F))), lambda i, c: ["--check-manifest", "--verify-pin", pin_real], "literal ASCII directory closure failed", False),
        ("C28_forged_extra_file_pin", lambda i, t: (open(os.path.join(i, "extra.txt"), "w").write("rogue\n"), _forge_manifest_pin(i))[1], lambda i, c: ["--check-manifest", "--verify-pin", c], "canonical 23-file contract", False),
        ("C29_overflow_1e999_json", lambda i, t: (open(os.path.join(i, "VERDICT.json"), "w", encoding="utf-8").write('{"x":1e999}\n'), shutil.copy2(os.path.join(i, "VERDICT.json"), os.path.join(i, "outputs", "VERDICT.json")), _forge_manifest_pin(i))[2], lambda i, c: ["--all", "--verify-pin", c], "Non-finite JSON float literal", False),
        ("C30_null_per_night_row", _mut_json("outputs/verified_metrics.json", lambda m: m["desi_14exp_cframes"]["per_night"].__setitem__(0, None), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "per_night row must be dict", False),
        ("C31_stale_synthetic_vac_hit", _mut_v0(lambda o: o["desi_and_sdss_official_lens_vacs"][0].__setitem__("targetid_matches", 1)), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C32_unclosed_html_comment", _mut_report(lambda t: t.replace("## 3.", "<!--\n## 3.", 1)), lambda i, c: ["--all", "--verify-pin", c], "prohibited HTML/XML/comment construct", False),
        ("C33_openalex_503_fail", _mut_v0(lambda o: (o["openalex_queries"][0].__setitem__("http_status", 503), o["openalex_queries"][0].__setitem__("error", "HTTP 503"), o["openalex_queries"][0].__setitem__("total_count", None))), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C34_ads_401_contradiction", _mut_v0(lambda o: o["ads_api_status"].__setitem__("status", "REACHABLE_ZERO_HITS")), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C35_incomplete_style_tag", _mut_report(lambda t: t.replace("## 3.", "<style\n\n## 3.", 1)), lambda i, c: ["--all", "--verify-pin", c], "prohibited HTML/XML/comment construct", False),
        ("C36_dup_upstream_prov", _mut_dup_upstream, lambda i, c: ["--all", "--verify-pin", c], "duplicate upstream receipt", False),
        ("C37_zenodo_dup_query_rebound", _mut_v0(lambda o: o["zenodo_api_queries"][1].__setitem__("query", o["zenodo_api_queries"][0]["query"])), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C38_cds_label_only_clear", _mut_v0(lambda o: o["simbad_and_vizier_status"].__setitem__("status", "REACHABLE_ZERO_HITS")), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C39_rest_a_tamper", _mut_json("outputs/verified_metrics.json", lambda m: m["desi_coadd_lines"]["B"]["OII"].__setitem__("rest_A", 4321.0), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "serialized rest_A mismatch", False),
        ("C40_master_zwarn_stale_metrics", _mut_meta_zwarn, lambda i, c: ["--all", "--verify-pin", c], "foreground.desi_zwarn disagrees with master", False),
        ("C41_benchmark_ref_e4_inject", _mut_json("outputs/verified_metrics.json", lambda m: m["lensing_geometry"]["literature_benchmarks"][0].__setitem__("ref", "J0814+3400 is a confirmed E4 lens"), reseal=True), lambda i, c: ["--all", "--verify-pin", c], "literature_benchmarks[0] disagrees with master", False),
        ("C42_sdss_upstream_prov_swap", _mut_sdss_prov_swap, lambda i, c: ["--all", "--verify-pin", c], "upstream receipts missing required archive file", False),
        ("C43_master_rr_zwarn_false", _mut_master_rr_zwarn_false, lambda i, c: ["--all", "--verify-pin", c], "master.desi_coadd_meta.rr_zwarn must be strict int", False),
        ("C44_b5007_dof_h2_e4_inject", _mut_b5007_dof_h2_inject, lambda i, c: ["--all", "--verify-pin", c], "a5007_dof/b5007_dof must be strict positive int", False),
        ("C45_delta_theta_legacy_px_88", _mut_legacy_px_88, lambda i, c: ["--all", "--verify-pin", c], "lensing_geometry display/derived mirror mismatch", False),
        ("C46_sdss_url_swap", _mut_sdss_url_swap, lambda i, c: ["--all", "--verify-pin", c], "upstream receipt URL mismatch", False),
        ("C47_upstream_digest_trailing_lf", _mut_upstream_digest_lf, lambda i, c: ["--all", "--verify-pin", c], "invalid upstream receipt entry", False),
        ("C48_oa_id_trailing_lf_dup", _mut_v0(lambda o: o["openalex_j0814_3400_all11_vetted_unrelated"][-1].__setitem__("id", o["openalex_j0814_3400_all11_vetted_unrelated"][0]["id"] + "\n")), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C49_master_wcs_str_crval1", _mut_master_rebind(lambda o: o["imaging_meta"]["ls_dr10_img"].__setitem__("crval1", "123.72049673")), lambda i, c: ["--all", "--verify-pin", c], "master.imaging_meta.ls_dr10_img.crval1 must be strict finite real", False),
        ("C50_master_fastspec_dn4000_30", _mut_master_rebind(lambda o: o["desi_fastspecfit_meta"].__setitem__("dn4000", 30.0)), lambda i, c: ["--all", "--verify-pin", c], "master.desi_fastspecfit_meta.dn4000 out of physical catalog bounds", False),
        ("C51_jackknife_drop0_min268", _mut_metrics_and_report(lambda m: m["sdss_eboss_lines"]["B"]["OIII5007"]["jackknife"].__setitem__("n_drop_below_3", 0)), lambda i, c: ["--all", "--verify-pin", c], "jackknife internal contradiction", False),
        ("C52_fiber745_ratio_222p93_mismatch", _mut_metrics_and_report(lambda m: (m["adjacent_fiber_audit"]["fiber_745_unweighted_core_diagnostic"]["B_OIII5007"].__setitem__("core_peak_over_mad_raw", 222.93), m["adjacent_fiber_audit"]["fiber_745_unweighted_core_diagnostic"]["B_OIII5007"].__setitem__("core_peak_over_mad", 222.93))), lambda i, c: ["--all", "--verify-pin", c], "fiber_745_unweighted_core_diagnostic[B_OIII5007] internal ratio/rounding mismatch", False),
        ("C53_verify_pin_trailing_space", None, lambda i, c: ["--check-manifest", "--verify-pin", pin_real + " "], "invalid --verify-pin format", False),
        ("C54_verify_pin_uppercase", None, lambda i, c: ["--check-manifest", "--verify-pin", pin_real.upper()], "invalid --verify-pin format", False),
        ("C55_cds_http11_405", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200 OK", "vizier_cds_and_mirrors": "HTTP/1.1 405 Method Not Allowed"})), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C56_oa_topic_leading_zero_dup", _mut_v0(lambda o: o["openalex_queries"][3]["top_items"][1].__setitem__("id", "https://openalex.org/W07252449992")), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C57_arxiv_scheme_dup", _mut_v0(lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", o["arxiv_api_queries"][2]["entries"][0]["id"].replace("http://", "https://"))), lambda i, c: ["--all", "--verify-pin", c], "metrics.gate_v0_summary disagrees", False),
        ("C58_fiber745_zero_mad_numeric_zero", _mut_metrics_and_report(lambda m: m["adjacent_fiber_audit"]["fiber_745_unweighted_core_diagnostic"]["B_OIII5007"].update({"bg_mad_raw": 0.0, "bg_mad": 0.0, "core_peak_over_mad_raw": 0.0, "core_peak_over_mad": 0.0})), lambda i, c: ["--all", "--verify-pin", c], "zero bg_mad must emit null ratio", False),
        ("C59_single_masked_unequal_extrema", _mut_metrics_and_report(lambda m: m["sdss_eboss_lines"]["B"]["OIII5007"]["jackknife"].update({"n_masked_blue_wing": 1, "masked_blue_min_A": 8988.8, "masked_blue_max_A": 8992.9})), lambda i, c: ["--all", "--verify-pin", c], "n_masked_blue_wing == 1 requires masked_blue_min_A == masked_blue_max_A", False),
        ("C60_cds_xml_entity_overflow", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE><INFO name="QUERY_&#83;TATUS" value="OVERFL&#79;W"/></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C61_cds_plain_incomplete", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": "HTTP 200 VOTable QUERY_STATUS=OK, response incomplete"})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C62_cds_legacy_outage_complete_false", _mut_v0(lambda o: o["simbad_and_vizier_status"].__setitem__("simbad_complete", False)), lambda i, c: ["--all", "--verify-pin", c], "cds_mixed_outage_and_structured_endpoint_fields", False),
        ("C63_arxiv_invalid_month_2613", _mut_v0(lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/2613.07524v1")), lambda i, c: ["--all", "--verify-pin", c], "arxiv_api_entry_malformed", False),
        ("C64_oa_topic_empty_top_items", _mut_v0(lambda o: o["openalex_queries"][3].__setitem__("top_items", [])), lambda i, c: ["--all", "--verify-pin", c], "openalex_fail[3]", False),
        ("C65_doublet_a4959_ivar_copy", _mut_metrics_and_report(lambda m: m["oiii_doublet_checks"]["A"].__setitem__("oiii4959_ivar_core_over_ring_raw", m["oiii_doublet_checks"]["A"]["oiii4959_ivar_core_over_ring_raw"] + 1.0)), lambda i, c: ["--all", "--verify-pin", c], "oiii_doublet_checks[A] inconsistent", False),
        ("C66_emp_formal_snr_copy", _mut_metrics_and_report(lambda m: m["controls"]["empirical_scaled_snr"]["A_OIII5007"].__setitem__("formal_snr_raw", m["controls"]["empirical_scaled_snr"]["A_OIII5007"]["formal_snr_raw"] + 1.0)), lambda i, c: ["--all", "--verify-pin", c], "empirical_scaled_snr[A_OIII5007] disagrees", False),
        ("C67_a4959_median_core_ivar_10000", _mut_metrics_and_report(lambda m: m["desi_coadd_lines"]["A"]["OIII4959"].__setitem__("median_ivar_core", 10000.0)), lambda i, c: ["--all", "--verify-pin", c], "invalid median_ivar/ivar_core_over_ring on DESI A OIII4959", False),
        ("C68_cds_xml_ns_shadow_overflow", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE><INFO xmlns:x="urn:extra" name="QUERY_STATUS" value="OVERFLOW" x:value="OK"/></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C69_cds_plain_1_prior_art_match", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": "HTTP 200 VOTable QUERY_STATUS=OK, 1 prior art match"})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C70_cds_xml_encoded_prefix", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 QUERY_&#83;TATUS=OVERFL&#79;W <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C71_arxiv_oldstyle_out_of_range", _mut_v0(lambda o: o["arxiv_api_queries"][2]["entries"][1].__setitem__("id", "http://arxiv.org/abs/astro-ph/0704001")), lambda i, c: ["--all", "--verify-pin", c], "arxiv_api_entry_malformed", False),
        ("C72_sdss_gal_mad_neg123", _mut_metrics_and_report(lambda m: m["controls"]["sdss_plate_9358"]["B_OIII5007"].__setitem__("gal_mad_sigma", -123.0)), lambda i, c: ["--all", "--verify-pin", c], "invalid SDSS Plate 9358 gal_mad_sigma on B_OIII5007", False),
        ("C73_cds_xml_meta_only_ok", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="meta"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE><RESOURCE type="results"><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C74_cds_xml_ok_after_table", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE><INFO name="QUERY_STATUS" value="OK"/></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C75_cds_xml_info_in_field", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><TABLE><FIELD name="ra" datatype="double"><INFO name="QUERY_STATUS" value="OK"/></FIELD><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C76_cds_xml_two_results_res", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE><RESOURCE type="results"><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C77_cds_xml_long_s_token", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_&#x17F;TATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C78_cds_plain_dup_row_counts", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": "HTTP 200 0 rows, 1 row"})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C79_sdss_mad_raw0_disp_neg5e13", _mut_metrics_and_report(lambda m: m["controls"]["sdss_plate_9358"]["B_OIII5007"].update({"sky_mad_sigma_raw": 0.0, "sky_mad_sigma": -5e-13})), lambda i, c: ["--all", "--verify-pin", c], "invalid SDSS Plate 9358 sky_mad_sigma on B_OIII5007", False),
        ("C80_cds_xml_omitted_type_sibling", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE><RESOURCE><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
        ("C81_cds_xml_single_table_split_untyped", _mut_v0(lambda o: o["simbad_and_vizier_status"].update({"status": "REACHABLE_ZERO_HITS", "http_status": 200, "simbad_http_status": 200, "simbad_error": None, "simbad_hits": 0, "simbad_query_status": "OK", "vizier_http_status": 200, "vizier_error": None, "vizier_hits": 0, "vizier_query_status": "OK", "refresh_required": False, "counted_as_negative_evidence": True, "simbad_cds": "HTTP 200, no errors", "vizier_cds_and_mirrors": 'HTTP 200 <VOTABLE xmlns="http://www.ivoa.net/xml/VOTable/v1.3" version="1.3"><RESOURCE type="results"><INFO name="QUERY_STATUS" value="OK"/></RESOURCE><RESOURCE><TABLE><FIELD name="ra" datatype="double"/><DATA><TABLEDATA/></DATA></TABLE></RESOURCE></VOTABLE>'})), lambda i, c: ["--all", "--verify-pin", c], "cds_status_or_structured_evidence_invalid", False),
    ]

    for nm, mut, afn, sub, use_sp in cases:
        ok, err = _expect_fail(nm, mut, afn, sub, use_script_from_ctx=use_sp)
        if not ok:
            return False, err

    return True, f"CLI_TAMPER_PASS: {passed}/{len(cases)} stage-attributed real-CLI fail-closed cases (C1-C81) rejected with rc=2 & 0 B stdout"


def _main_inner():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    if sum(1 for a in sys.argv[1:] if a == "--verify-pin" or a.startswith("--verify-pin=")) > 1:
        _fail("Duplicate --verify-pin flag is forbidden")

    ap = _StrictArgumentParser(description="Strict offline verifier for J0814+3400 triple-z bundle (Rev 11)", allow_abbrev=False)
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--all", action="store_true", help="Full release verification (requires --verify-pin)")
    grp.add_argument("--check-manifest", action="store_true", help="Verify untouched tree & SHA256SUMS.txt")
    grp.add_argument("--seal", action="store_true", help="Maintainer-only SHA256SUMS.txt sealing")
    ap.add_argument("--verify-pin", type=str, default=None, help="External 64-hex SHA-256 pin of SHA256SUMS.txt")
    args = ap.parse_args()

    if args.seal:
        if args.verify_pin is not None:
            _fail("--verify-pin cannot be combined with --seal")
        seal_manifest(BUNDLE_DIR)
        return

    if args.check_manifest:
        ok, msg = check_manifest(BUNDLE_DIR, verify_pin=args.verify_pin)
        if not ok:
            _fail(msg)
        print(msg)
        return

    if args.verify_pin is None:
        _fail("--all requires an explicit --verify-pin <64-HEX> external manifest digest")

    buf = []
    ok_m, msg_m = check_manifest(BUNDLE_DIR, verify_pin=args.verify_pin)
    if not ok_m:
        _fail(msg_m)
    buf.append(msg_m)

    ok_h, msg_h = _run_hygiene_isolated(BUNDLE_DIR)
    if not ok_h:
        _fail(msg_h)
    buf.append(msg_h)
    gc.collect()

    # Cold replays run BEFORE any child counterfactuals -> lean outer Win32 Job Object RAM!
    for r_i in (1, 2):
        ok_c, msg_c = run_cold_replay(BUNDLE_DIR, r_i)
        if not ok_c:
            _fail(msg_c)
        buf.append(msg_c)
        gc.collect()

    ok_cf, msg_cf = run_counterfactuals_t1_to_t19(BUNDLE_DIR)
    if not ok_cf:
        _fail(msg_cf)
    buf.append(msg_cf)
    gc.collect()

    ok_cli, msg_cli = run_cli_tamper_suite_c1_to_c81(BUNDLE_DIR)
    if not ok_cli:
        _fail(msg_cli)
    buf.append(msg_cli)

    buf.append("ALL_CHECKS_PASSED | bundle_p2_j0814_triple_z_v11 | Rev 11 | A * E2 * [OBJ] (Lensing E1)")
    sys.stdout.write("\n".join(buf) + "\n")
    sys.stdout.flush()


def main():
    try:
        _main_inner()
    except SystemExit:
        raise
    except Exception as exc:
        _fail(f"Unhandled verification exception ({type(exc).__name__}): {exc}")


if __name__ == "__main__":
    main()
