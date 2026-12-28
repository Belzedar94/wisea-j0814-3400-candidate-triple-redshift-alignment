#!/usr/bin/env python3
"""
Offline Deterministic Reproduction Pipeline for WISEA J081452.91+340029.1
(DESI DR1 TARGETID 39632960101548185 / SDSS eBOSS 9358-57749-0405):
Candidate Triple-Redshift Galaxy Alignment (Revision 11 / bundle_p2_j0814_triple_z_v11).

Zero network imports. Zero astropy dependency. Zero warning suppression.
Reproduces all spectroscopic, multi-night (explicit DESI NIGHT + MJD-derived UTC dates),
independent-SDSS (including dynamic single-pixel jackknife with n_valid_omissions,
tie/threshold-loss handling, zero-support safety & singular/plural masked blue-wing audit),
control-sample (matched-method MAD sensitivities & paired raw/display control stats),
consistent joint-model rival-fit, complete role/identity-bound Gate V0 receipt evaluation
(ASCII full-string \\A...\\Z canonical OpenAlex W[1-9][0-9]* numeric uniqueness with
non-empty positive top_items, strict ASCII arXiv syntax grammar covering 9107-0703 old-style,
0704-1412 4-digit, and 1501+ 5-digit eras with scheme- and version-normalized uniqueness,
strict allowlist recovered-CDS validation covering a documented plain-text HTTP 200 ASCII
grammar with at most one row-count clause and one QUERY_STATUS clause, standalone <INFO/>
shorthand, and complete single-document IVOA DALI 1.1 / VOTable 1.3 <VOTABLE> parsing
requiring a unique explicit direct-child <RESOURCE type="results"> with an initial direct-
child literal <INFO name="QUERY_STATUS" value="OK"/> strictly before its primary <TABLE>,
requiring every additional direct-child <RESOURCE> to declare literal type="meta" explicitly
(rejecting omitted type under VOTable 1.3 default results, mixed-case type="Results", or
unknown types), comparing decoded tokens literally with zero .strip()/.upper() promotion,
and inspecting every <INFO> anywhere in the document, complete 12-key legacy-outage guard,
exact ADS flag pairing, and meaningful distinct saved samples), strict both-side typed master
metadata validation (incl. all 6 imaging WCS fields & physical catalog Dn4000 bounds) plus
complete 27/27 pre-conversion strict integer dtype validation across ALL native integer NPZ
arrays and 14-element adjacent-fiber status length checks (with null/N/A ratio handling for
zero-MAD Fiber 745 background), unified seven-code Scale v1.0 decision table (six downgrade
branches plus candidate success), imaging (exact CRPIX=64.5 / CD1_1<0 WCS), lensing-geometry,
benchmark, fully fit-derived dynamic report with predicate-matched prose and truth-preserving
precision on every explicit inequality and strict pair comparison (incl. 0.25 veto, 2.5s
reach-or-exceed, 3.0s, 5.0s at-least, 3000.0 km/s, and DESI/SDSS control maxima), verdict,
and 300-dpi figure products from frozen public archive arrays under data/.
"""

import argparse
import csv
from datetime import datetime, timedelta
import gc
import json
import math
import os
import re
import shutil
import sys
import xml.etree.ElementTree as ET

import numpy as np
from scipy.integrate import quad
from scipy.optimize import curve_fit

BUNDLE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BUNDLE_DIR, "data")

C_KMS = 299792.458
SCHEMA_VERSION = "1.0"
BUNDLE_REVISION = 11
MAX_SAFE_INT = 10**12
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

REST_LINES = [
    ("OII", "[O II] doublet", 3728.48, True, "r"),
    ("Hbeta", "Hbeta", 4862.683, False, "z"),
    ("OIII4959", "[O III] 4959", 4960.295, False, "z"),
    ("OIII5007", "[O III] 5007", 5008.24, False, "z"),
]

OIII_THEORY_RATIO = 2.98
H0_KMS_MPC = 70.0
OM_MATTER = 0.3
OL_LAMBDA = 0.7
RAD_TO_ARCSEC = 206264.80624709636
MJD_EPOCH = datetime(1858, 11, 17, 0, 0, 0)

FIG_FILES = [
    "figures/fig1_desi_sdss_triple_z_overview.png",
    "figures/fig2_five_night_persistence_and_splits.png",
    "figures/fig3_forensic_controls_and_empirical_snr.png",
    "figures/fig4_imaging_lensing_geometry_and_benchmarks.png",
]


def _is_exact_int(v):
    if type(v) is int:
        return True
    if isinstance(v, (bool, np.bool_, np.timedelta64, np.datetime64)):
        return False
    if isinstance(v, np.integer):
        dt = getattr(v, "dtype", None)
        return dt is not None and dt.kind in ("i", "u")
    return False


def _is_exact_float(v):
    if type(v) is float:
        return True
    if isinstance(v, (bool, np.bool_, np.timedelta64, np.datetime64)):
        return False
    if isinstance(v, np.floating):
        dt = getattr(v, "dtype", None)
        return dt is not None and dt.kind == "f"
    return False


def _is_finite_real(v):
    if _is_exact_int(v):
        return abs(int(v)) <= MAX_SAFE_INT
    if not _is_exact_float(v):
        return False
    try:
        fv = float(v)
    except (OverflowError, TypeError, ValueError):
        return False
    return math.isfinite(fv)


def _sanitize_strict(obj):
    if obj is None or type(obj) is bool:
        return obj
    if _is_exact_int(obj):
        iv = int(obj)
        if abs(iv) > MAX_SAFE_INT:
            raise ValueError(f"Integer exceeds serialization-safe bound {MAX_SAFE_INT}: {iv}")
        return iv
    if _is_exact_float(obj):
        fv = float(obj)
        if not math.isfinite(fv):
            raise ValueError(f"Non-finite float prohibited in strict JSON: {fv!r}")
        return 0.0 if fv == 0.0 else fv
    if type(obj) is str:
        if "\u2013" in obj or "\u2014" in obj:
            raise ValueError(f"Prohibited U+2013/U+2014 dash in JSON string: {obj[:80]!r}")
        return obj
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if type(k) is not str:
                raise TypeError(f"Non-string JSON object key prohibited: {type(k)}")
            if "\u2013" in k or "\u2014" in k:
                raise ValueError(f"Prohibited U+2013/U+2014 dash in JSON key: {k!r}")
            out[k] = _sanitize_strict(v)
        return out
    if isinstance(obj, (list, tuple)):
        return [_sanitize_strict(x) for x in obj]
    if isinstance(obj, np.ndarray):
        return _sanitize_strict(obj.tolist())
    raise TypeError(f"Unsupported type for strict JSON serialization: {type(obj)}")


def _reject_const(c):
    raise ValueError(f"Non-RFC8259 JSON constant prohibited: {c}")


def _strict_parse_float(s):
    v = float(s)
    if not math.isfinite(v):
        raise ValueError(f"Non-finite JSON float literal prohibited: {s!r}")
    return v


def _strict_parse_int(s):
    if len(s.lstrip("-")) > 15:
        raise ValueError(f"Integer literal exceeds safe serialization bound: {s[:24]!r}")
    v = int(s)
    if abs(v) > MAX_SAFE_INT:
        raise ValueError(f"Integer literal abs > {MAX_SAFE_INT}: {v}")
    return v


def _reject_dup_keys(pairs):
    obj = {}
    for k, v in pairs:
        if type(k) is not str:
            raise ValueError(f"Non-string JSON key prohibited: {type(k).__name__}")
        if k in obj:
            raise ValueError(f"Duplicate JSON object key prohibited: {k!r}")
        obj[k] = v
    return obj


def _check_json_tree_strict(obj, path="$"):
    if obj is None or type(obj) is bool:
        return
    if _is_exact_int(obj):
        if abs(int(obj)) > MAX_SAFE_INT:
            raise ValueError(f"Integer out of safe range at {path}: {obj}")
        return
    if _is_exact_float(obj):
        if not math.isfinite(float(obj)):
            raise ValueError(f"Non-finite float at {path}: {obj!r}")
        return
    if type(obj) is str:
        if "\u2013" in obj or "\u2014" in obj:
            raise ValueError(f"Prohibited decoded U+2013/U+2014 dash at {path}")
        return
    if type(obj) is list:
        for i, item in enumerate(obj):
            _check_json_tree_strict(item, f"{path}[{i}]")
        return
    if type(obj) is dict:
        for k, v in obj.items():
            if type(k) is not str:
                raise ValueError(f"Non-string dict key at {path}: {type(k).__name__}")
            if "\u2013" in k or "\u2014" in k:
                raise ValueError(f"Prohibited decoded U+2013/U+2014 dash in key at {path}")
            _check_json_tree_strict(v, f"{path}.{k}")
        return
    raise ValueError(f"Unsupported scalar/container type at {path}: {type(obj).__name__}")


def strict_json_loads(text):
    obj = json.loads(
        text,
        parse_constant=_reject_const,
        parse_float=_strict_parse_float,
        parse_int=_strict_parse_int,
        object_pairs_hook=_reject_dup_keys,
    )
    _check_json_tree_strict(obj)
    return obj


def _json_dump_strict(obj, path):
    clean = _sanitize_strict(obj)
    txt = json.dumps(clean, indent=2, ensure_ascii=True, allow_nan=False) + "\n"
    if "\u2013" in txt or "\u2014" in txt or "\\u2013" in txt.lower() or "\\u2014" in txt.lower():
        raise ValueError(f"Prohibited dash in JSON output: {path}")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def _write_text_lf(txt, path):
    if "\r" in txt:
        raise ValueError(f"CR byte prohibited in text output: {path}")
    if "\u2013" in txt or "\u2014" in txt:
        raise ValueError(f"Prohibited U+2013/U+2014 dash in text output: {path}")
    if not txt.endswith("\n"):
        txt = txt + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def _r(val, nd=4):
    if val is None or not math.isfinite(float(val)):
        return None
    v = round(float(val), nd)
    return 0.0 if v == 0.0 else v


def mjd_to_utc_dt(mjd_val):
    return MJD_EPOCH + timedelta(days=float(mjd_val))


def mjd_to_utc_date_iso(mjd_val):
    return mjd_to_utc_dt(mjd_val).strftime("%Y-%m-%d")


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


def evaluate_gate_v0_receipts(v0, expected_target=None):
    """
    Complete, role- and identity-bound auditable Gate V0 receipt evaluator covering EVERY claimed
    catalog (exact URL & applicability), Zenodo archive (exact format & filename), arXiv paper scan
    (mandatory PDF receipts for 2206.02764 and 2512.04275), all 5 bibliographic APIs (exact query
    roles, no duplicate/appended records, OpenAlex unique work-ID join, Crossref/OpenAlex/SkyDex
    alias screening), NED authoritative fields, SkyDex exact 20 paired URLs + GitHub tree object
    reconciliation, Euclid Q1 MER cone receipt, and structured per-endpoint CDS & exact ADS flags.
    """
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
        _check_json_tree_strict(v0, "$v0")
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
        or not (_is_finite_real(tgt.get("ra_deg")) and abs(float(tgt["ra_deg"]) - exp_ra) <= 1e-5)
        or not (_is_finite_real(tgt.get("dec_deg")) and abs(float(tgt["dec_deg"]) - exp_dec) <= 1e-5)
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

        if type(cat) is not str or cat not in EXPECTED_OFFICIAL_VAC_SPECS or cat in seen_vacs:
            vac_fail += 1
            issues.append(f"vac_unknown_or_dup:{cat}")
            continue
        seen_vacs.add(cat)
        exp_url, exp_app = EXPECTED_OFFICIAL_VAC_SPECS[cat]
        base_ok = (
            type(url) is str and url == exp_url
            and _is_exact_int(http_s) and int(http_s) == 200
            and err is None
            and _is_exact_int(n_rows) and int(n_rows) > 0
            and _is_exact_int(n_bytes) and int(n_bytes) > 0
            and type(sha) is str and bool(HEX64_RE.fullmatch(sha.lower()))
            and _is_exact_int(n_15) and int(n_15) >= 0
            and _is_finite_real(min_sep) and float(min_sep) >= 0.0
            and type(tid_app) is bool and (tid_app is exp_app)
            and has_tid_key
        )
        if exp_app is True:
            tid_ok = _is_exact_int(tid_m) and int(tid_m) >= 0
        else:
            tid_ok = tid_m is None

        if not (base_ok and tid_ok):
            vac_fail += 1
            issues.append(f"vac_invalid:{cat}")
            continue

        has_hit = (int(n_15) > 0) or (float(min_sep) <= 15.0) or (exp_app and int(tid_m) > 0)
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
        if type(src) is not str or src not in EXPECTED_ZENODO_SPECS or src in seen_zen:
            zen_fail += 1
            issues.append(f"zenodo_unknown_or_dup:{src}")
            continue
        seen_zen.add(src)
        exp_fmt, exp_fn = EXPECTED_ZENODO_SPECS[src]
        base_ok = (
            type(fn) is str and fn == exp_fn
            and _is_exact_int(n_bytes) and int(n_bytes) > 0
            and type(sha) is str and bool(HEX64_RE.fullmatch(sha.lower()))
        )
        if not base_ok:
            zen_fail += 1
            issues.append(f"zenodo_invalid_meta:{src}")
            continue
        if exp_fmt == "fits":
            if not (
                "tid_matches" in rec and "n_within_15as" in rec and "min_sep_as" in rec
                and _is_exact_int(rec["tid_matches"]) and int(rec["tid_matches"]) >= 0
                and _is_exact_int(rec["n_within_15as"]) and int(rec["n_within_15as"]) >= 0
                and _is_finite_real(rec["min_sep_as"]) and float(rec["min_sep_as"]) >= 0.0
                and _is_exact_int(rec.get("n_rows")) and int(rec["n_rows"]) > 0
            ):
                zen_fail += 1
                issues.append(f"zenodo_bad_fits_fields:{src}")
                continue
            if int(rec["tid_matches"]) > 0 or int(rec["n_within_15as"]) > 0 or float(rec["min_sep_as"]) <= 15.0:
                zen_hit += 1
                issues.append(f"zenodo_hit:{src}")
            else:
                zen_zero += 1
        elif exp_fmt == "csv":
            if not (
                "hit_081452" in rec and "hit_123_720" in rec
                and type(rec["hit_081452"]) is bool and type(rec["hit_123_720"]) is bool
                and _is_exact_int(rec.get("n_lines")) and int(rec["n_lines"]) > 0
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
                and _is_exact_int(rec["text_files_scanned"]) and int(rec["text_files_scanned"]) > 0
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
        if type(aid) is not str or aid not in EXPECTED_ARXIV_9_IDS or aid in seen_arx:
            arx_fail += 1
            issues.append(f"arxiv_unknown_or_dup:{aid}")
            continue
        seen_arx.add(aid)
        if aid in EXPECTED_ARXIV_PDF_IDS:
            pdf_ok = (
                rec.get("src_is_pdf") is True
                and _is_exact_int(rec.get("pdf_status")) and int(rec["pdf_status"]) == 200
                and _is_exact_int(rec.get("pdf_pages")) and int(rec["pdf_pages"]) > 0
            )
        else:
            pdf_ok = (
                rec.get("src_is_pdf") is not True
                and (rec.get("pdf_status") is None or (_is_exact_int(rec.get("pdf_status")) and int(rec["pdf_status"]) == 200))
            )
        if not (
            _is_exact_int(st) and int(st) == 200
            and _is_exact_int(fs_n) and int(fs_n) > 0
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

    # 4. NED authoritative lookup (binds preferred_name, obj_type, redshift, refcode, and screens note!)
    ned = v0.get("ned_object_lookup")
    ned_ok = False
    ned_hit = 0
    ned_fail = 0
    if not isinstance(ned, dict) or not (_is_exact_int(ned.get("http_status")) and int(ned["http_status"]) == 200):
        ned_fail = 1
        issues.append("ned_failed")
    else:
        otype = ned.get("obj_type")
        note = ned.get("note")
        pname = ned.get("preferred_name")
        nz = ned.get("redshift")
        nref = ned.get("refcode")
        if not (
            type(otype) is str and type(note) is str and bool(note.strip())
            and pname == exp_wisea
            and _is_finite_real(nz) and abs(float(nz) - 0.648711) <= 0.005
            and type(nref) is str and bool(nref.strip())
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
        or not (_is_exact_int(sdx.get("http_status")) and int(sdx["http_status"]) == 200)
        or sdx.get("error") is not None
        or not (_is_exact_int(sdx.get("llms_txt_bytes")) and int(sdx["llms_txt_bytes"]) > 0)
    ):
        sdx_fail += 1
        issues.append("skydex_failed")
    else:
        th = sdx.get("token_hits_in_llms_txt")
        cu = sdx.get("checked_lens_urls")
        cu_cnt = sdx.get("checked_lens_urls_count")
        if not (
            isinstance(th, dict) and set(th.keys()) == EXPECTED_SKYDEX_TOKENS
            and all(type(v) is bool for v in th.values())
            and isinstance(cu, dict) and _is_exact_int(cu_cnt) and int(cu_cnt) == 20
            and set(cu.keys()) == EXPECTED_SKYDEX_20_URLS
        ):
            sdx_fail += 1
            issues.append("skydex_malformed_or_incomplete_urls")
        else:
            url_bad = False
            url_hit = False
            for u, info in cu.items():
                if not (isinstance(info, dict) and _is_exact_int(info.get("http_status")) and int(info["http_status"]) == 200 and isinstance(info.get("matched_tokens"), list)):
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
            _is_exact_int(tb) and int(tb) >= 40000
            and isinstance(dpaths, list) and all(type(x) is str and bool(x.strip()) for x in dpaths)
            and len(set(dpaths)) == len(dpaths)
            and _is_exact_int(n_p) and int(n_p) == len(dpaths)
            and _is_exact_int(n_u) and int(n_u) >= 0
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
            if bad_slug or len(derived_slugs) != int(n_u):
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

    # 6a. arXiv API (exact 3 role-bound queries incl. coordinate variants; rejects appended/shortened queries)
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
                and type(q.get("query")) is str and q["query"].strip() == exp_arx_q[i_q]
                and _is_exact_int(q.get("http_status")) and int(q["http_status"]) == 200
                and q.get("error") is None
                and _is_exact_int(q.get("n_entries")) and int(q["n_entries"]) >= 0
                and isinstance(q.get("entries"), list)
                and int(q["n_entries"]) >= len(q["entries"])
                and (int(q["n_entries"]) == 0 or len(q["entries"]) > 0)
                and (int(q["n_entries"]) > 5 or len(q["entries"]) == int(q["n_entries"]))
            ):
                reg_fail += 1
                issues.append(f"arxiv_api_fail[{i_q}]")
            elif i_q < 2:
                if int(q["n_entries"]) > 0 or len(q["entries"]) > 0:
                    reg_hit += 1
                    issues.append(f"arxiv_api_hit[{i_q}]")
            else:
                seen_aid, seen_atitle = set(), set()
                for ent in q["entries"]:
                    m_arx = ARXIV_ENTRY_ID_RE.fullmatch(ent["id"]) if (isinstance(ent, dict) and type(ent.get("id")) is str) else None
                    if not (
                        isinstance(ent, dict)
                        and m_arx is not None
                        and type(ent.get("title")) is str and bool(ent["title"].strip())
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

    # 6b. DataCite API (exact 3 target queries; rejects duplicates & appended HTTP 503!)
    exp_dc_q = ("J081452.91+340029.1", exp_tid, "J0814+3400")
    if not (isinstance(dc_q, list) and len(dc_q) == 3):
        reg_fail += 1
        issues.append("datacite_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(dc_q):
            if not (
                isinstance(q, dict)
                and type(q.get("query")) is str and q["query"].strip() == exp_dc_q[i_q]
                and _is_exact_int(q.get("http_status")) and int(q["http_status"]) == 200
                and q.get("error") is None
                and _is_exact_int(q.get("total")) and int(q["total"]) >= 0
                and isinstance(q.get("items"), list)
            ):
                reg_fail += 1
                issues.append(f"datacite_fail[{i_q}]")
            elif int(q["total"]) > 0 or len(q["items"]) > 0:
                reg_hit += 1
                issues.append(f"datacite_hit[{i_q}]")

    # 6c. Zenodo API (exact 4 distinct role-bound queries; closes Sec. 6.3 duplicate-query attack!)
    exp_zn_q = ('"J081452"', f'"{exp_tid}"', '"J0814+3400"', '"DESI" "strong lens"')
    if not (isinstance(zn_q, list) and len(zn_q) == 4):
        reg_fail += 1
        issues.append("zenodo_api_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(zn_q):
            if not (
                isinstance(q, dict)
                and type(q.get("query")) is str and q["query"].strip() == exp_zn_q[i_q]
                and _is_exact_int(q.get("http_status")) and int(q["http_status"]) == 200
                and q.get("error") is None
                and _is_exact_int(q.get("total")) and int(q["total"]) >= 0
                and isinstance(q.get("items"), list)
                and int(q["total"]) >= len(q["items"])
            ):
                reg_fail += 1
                issues.append(f"zenodo_api_fail[{i_q}]")
            elif i_q < 3:
                if int(q["total"]) > 0 or len(q["items"]) > 0:
                    reg_hit += 1
                    issues.append(f"zenodo_api_hit[{i_q}]")
            else:
                if int(q["total"]) > 0 and len(q["items"]) == 0:
                    reg_fail += 1
                    issues.append("zenodo_api_topic_items_empty")
                seen_zid = set()
                for it in q["items"]:
                    if not (
                        isinstance(it, dict)
                        and _is_exact_int(it.get("id")) and int(it["id"]) > 0
                        and type(it.get("title")) is str and bool(it["title"].strip())
                    ):
                        reg_fail += 1
                        issues.append("zenodo_api_topic_item_malformed")
                        break
                    if int(it["id"]) in seen_zid:
                        reg_fail += 1
                        issues.append("zenodo_api_topic_item_duplicate")
                        break
                    seen_zid.add(int(it["id"]))
                    if _contains_target_alias(it["title"], exp_tid, exp_sdss):
                        reg_hit += 1
                        issues.append("zenodo_api_topic_target_hit")
                        break

    # 6d. OpenAlex API (exact 4 queries + full-string canonical work-ID join & top_items reconciliation!)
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
                and type(vitem.get("id")) is str and bool(OPENALEX_ID_RE.fullmatch(vitem["id"]))
                and type(vitem.get("title")) is str and bool(vitem["title"].strip())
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
                and type(q.get("query")) is str and q["query"].strip() == exp_oa_q[i_q]
                and _is_exact_int(q.get("http_status")) and int(q["http_status"]) == 200
                and q.get("error") is None
                and _is_exact_int(q.get("total_count")) and int(q["total_count"]) >= 0
                and isinstance(q.get("top_items"), list)
                and int(q["total_count"]) >= len(q["top_items"])
                and (int(q["total_count"]) == 0 or len(q["top_items"]) >= 1)
                and (int(q["total_count"]) > 5 or len(q["top_items"]) == int(q["total_count"]))
            ):
                reg_fail += 1
                issues.append(f"openalex_fail[{i_q}]")
                continue
            if i_q in (0, 2):
                if int(q["total_count"]) > 0 or len(q["top_items"]) > 0:
                    reg_hit += 1
                    issues.append(f"openalex_hit[{i_q}]")
            elif i_q == 1:
                if int(q["total_count"]) > len(vet_by_id):
                    reg_hit += 1
                    issues.append(f"openalex_unvetted_hit[{i_q}]")
                elif int(q["total_count"]) != len(vet_by_id):
                    reg_fail += 1
                    issues.append(f"openalex_vetted_count_mismatch[{i_q}]")
                seen_top, seen_top_nums = set(), set()
                for titem in q["top_items"]:
                    if not (
                        isinstance(titem, dict)
                        and type(titem.get("id")) is str and bool(OPENALEX_ID_RE.fullmatch(titem["id"]))
                        and type(titem.get("title")) is str and bool(titem["title"].strip())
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
                        and type(titem.get("id")) is str and bool(OPENALEX_ID_RE.fullmatch(titem["id"]))
                        and type(titem.get("title")) is str and bool(titem["title"].strip())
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

    # 6e. Crossref API (exact 4 queries, no appended 503, unique case-normalized DOIs, non-empty titles & full alias screening)
    exp_cr_q = ("J081452.91+340029.1", "J0814+3400 lens", exp_tid, "DESI double source plane lens")
    if not (isinstance(cr_q, list) and len(cr_q) == 4):
        reg_fail += 1
        issues.append("crossref_queries_missing_or_extra")
    else:
        for i_q, q in enumerate(cr_q):
            if not (
                isinstance(q, dict)
                and type(q.get("query")) is str and q["query"].strip() == exp_cr_q[i_q]
                and _is_exact_int(q.get("http_status")) and int(q["http_status"]) == 200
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
                        and type(item.get("doi")) is str and bool(item["doi"].strip()) and "\n" not in item["doi"] and "\r" not in item["doi"]
                        and type(item.get("title")) is str and bool(item["title"].strip())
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
            if _is_exact_int(hv) and int(hv) >= 1:
                cds_any_pos_hit = True
    if isinstance(cds_d, dict) and type(cds_st) is str:
        s_txt = cds_d.get("simbad_cds")
        v_txt = cds_d.get("vizier_cds_and_mirrors")
        p_txt = cds_d.get("policy_note")
        base_txt_ok = (
            type(s_txt) is str and bool(s_txt.strip())
            and type(v_txt) is str and bool(v_txt.strip())
            and type(p_txt) is str and bool(p_txt.strip())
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
                opt_http_ok = (opt_http is None) or (_is_exact_int(opt_http) and int(opt_http) in (404, 408, 500, 502, 503, 504))
                opt_ref_ok = (opt_ref is None) or (opt_ref is True)
                opt_neg_ok = (opt_neg is None) or (opt_neg is False)
                cds_ok = (
                    _has_outage_markers(s_txt) and _has_outage_markers(v_txt)
                    and opt_http_ok and opt_ref_ok and opt_neg_ok
                )
        elif base_txt_ok and cds_st in ("REACHABLE_ZERO_HITS", "PRIOR_ART_HIT"):
            # Explicit presence of error keys AND explicit query-success status ("OK") REQUIRED per endpoint!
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
                opt_http_ok = (opt_http is None) or (_is_exact_int(opt_http) and int(opt_http) == 200)
                opt_complete_ok = (
                    (cds_d.get("simbad_complete") is None or cds_d.get("simbad_complete") is True)
                    and (cds_d.get("vizier_complete") is None or cds_d.get("vizier_complete") is True)
                    and (cds_d.get("simbad_truncated") is None or cds_d.get("simbad_truncated") is False)
                    and (cds_d.get("vizier_truncated") is None or cds_d.get("vizier_truncated") is False)
                )
                struct_ok = (
                    opt_http_ok
                    and opt_complete_ok
                    and _is_exact_int(s_http) and int(s_http) == 200
                    and _is_exact_int(v_http) and int(v_http) == 200
                    and s_err is None and v_err is None
                    and s_qst == "OK" and v_qst == "OK"
                    and _is_exact_int(s_hits) and int(s_hits) >= 0
                    and _is_exact_int(v_hits) and int(v_hits) >= 0
                    and type(opt_ref) is bool and opt_ref is False
                    and type(opt_neg) is bool
                    and not _text_contradicts_recovered_cds(s_txt, expected_hits=int(s_hits))
                    and not _text_contradicts_recovered_cds(v_txt, expected_hits=int(v_hits))
                )
                if cds_st == "REACHABLE_ZERO_HITS":
                    cds_ok = struct_ok and (int(s_hits) == 0 and int(v_hits) == 0 and opt_neg is True)
                else:
                    cds_ok = struct_ok and ((int(s_hits) + int(v_hits)) >= 1 and opt_neg is False)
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
        type(ads_st) is str and _is_exact_int(ads_http)
        and type(ads_ref_flag) is bool and type(ads_neg_flag) is bool
        and ads_ep == "https://api.adsabs.harvard.edu/v1/search/query"
        and type(ads_note) is str and bool(ads_note.strip())
    ):
        if ads_st == "UNAUTHENTICATED_HTTP_401":
            ads_pair_ok = (int(ads_http) == 401 and ads_ref_flag is True and ads_neg_flag is False)
        elif ads_st == "REACHABLE_ZERO_HITS":
            ads_pair_ok = (int(ads_http) == 200 and ads_ref_flag is False and ads_neg_flag is True)
        elif ads_st == "PRIOR_ART_HIT":
            ads_pair_ok = (int(ads_http) == 200 and ads_ref_flag is False and ads_neg_flag is False)
    if not ads_pair_ok:
        ads_st = "UNKNOWN"
        reg_fail += 1
        issues.append("ads_status_http_or_flag_contradiction")
    ads_refresh = (ads_st != "REACHABLE_ZERO_HITS")
    if ads_st == "PRIOR_ART_HIT":
        reg_hit += 1
        issues.append("ads_hit")

    # 8. Space imaging receipt (incl. Euclid Q1 MER 15as cone receipt!)
    sp_cov = v0.get("space_imaging_coverage")
    v_space_img = sp_cov.get("verified_high_res_space_image") if isinstance(sp_cov, dict) else None
    euq = sp_cov.get("euclid_q1_mer_15as") if isinstance(sp_cov, dict) else None
    if type(v_space_img) is not bool:
        v_space_img = False
        reg_fail += 1
        issues.append("space_imaging_flag_missing")
    if not (
        isinstance(euq, dict)
        and _is_exact_int(euq.get("http_status")) and int(euq["http_status"]) == 200
        and euq.get("error") is None
        and _is_exact_int(euq.get("n_rows")) and int(euq["n_rows"]) >= 0
        and isinstance(euq.get("rows"), list) and len(euq["rows"]) == int(euq["n_rows"])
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


def linefit(wave, flux, ivar, center, sigma_v_kms, oii=False, sigma_inst_A=1.0, half_win=24.0):
    """Weighted Gaussian + linear continuum line fit on vacuum wavelength grid."""
    use = (
        (np.abs(wave - center) < half_win)
        & (ivar > 0.0)
        & np.isfinite(flux)
        & np.isfinite(ivar)
    )
    x = wave[use].astype(np.float64)
    n_pix = int(x.size)
    if n_pix < 9:
        return None, None, None, n_pix
    sig = math.sqrt(sigma_inst_A ** 2 + (center * sigma_v_kms / C_KMS) ** 2)

    def gfn(c):
        return np.exp(-0.5 * ((x - c) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)

    if oii:
        g = 0.5 * (
            gfn(center * (3727.092 / 3728.48))
            + gfn(center * (3729.875 / 3728.48))
        )
    else:
        g = gfn(center)

    A = np.column_stack([g, np.ones(n_pix, dtype=np.float64), (x - center) / half_win])
    W = ivar[use].astype(np.float64)
    M = A.T @ (W[:, None] * A)
    cov = np.linalg.pinv(M)
    c00 = float(cov[0, 0])
    if not math.isfinite(c00) or c00 <= 0.0:
        return None, None, None, n_pix
    y = flux[use].astype(np.float64)
    beta = cov @ (A.T @ (W * y))
    flx = float(beta[0])
    err = math.sqrt(c00)
    if not (math.isfinite(flx) and math.isfinite(err) and err > 0.0):
        return None, None, None, n_pix
    return flx, err, flx / err, n_pix


def linefit_with_chi2(wave, flux, ivar, center, sigma_v_kms, oii=False, ratio_red_to_blue=1.0, sigma_inst_A=1.0, half_win=24.0):
    """Weighted line fit also returning residual chi2 and dof for rival-fit diagnostics."""
    use = (
        (np.abs(wave - center) < half_win)
        & (ivar > 0.0)
        & np.isfinite(flux)
        & np.isfinite(ivar)
    )
    x = wave[use].astype(np.float64)
    n_pix = int(x.size)
    if n_pix < 9:
        return None, None, None, n_pix, None, 0
    sig = math.sqrt(sigma_inst_A ** 2 + (center * sigma_v_kms / C_KMS) ** 2)

    def gfn(c):
        return np.exp(-0.5 * ((x - c) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)

    if oii:
        w_b = 1.0 / (1.0 + ratio_red_to_blue)
        w_r = ratio_red_to_blue / (1.0 + ratio_red_to_blue)
        g = w_b * gfn(center * (3727.092 / 3728.48)) + w_r * gfn(center * (3729.875 / 3728.48))
    else:
        g = gfn(center)
    A = np.column_stack([g, np.ones(n_pix, dtype=np.float64), (x - center) / half_win])
    W = ivar[use].astype(np.float64)
    y = flux[use].astype(np.float64)
    cov = np.linalg.pinv(A.T @ (W[:, None] * A))
    beta = cov @ (A.T @ (W * y))
    resid = y - A @ beta
    chi2 = float(np.sum(W * resid ** 2))
    flx = float(beta[0])
    err = math.sqrt(float(cov[0, 0]))
    return flx, err, flx / err, n_pix, chi2, n_pix - 3


def linefit_profile_eval(wave, flux, ivar, center, sigma_v_kms, oii=False, sigma_inst_A=1.0, half_win=24.0):
    """Return full fitted model curve on the local fitting window for plotting."""
    use = (
        (np.abs(wave - center) < half_win)
        & (ivar > 0.0)
        & np.isfinite(flux)
        & np.isfinite(ivar)
    )
    x = wave[use].astype(np.float64)
    if x.size < 9:
        return None, None
    sig = math.sqrt(sigma_inst_A ** 2 + (center * sigma_v_kms / C_KMS) ** 2)

    def gfn(c, grid):
        return np.exp(-0.5 * ((grid - c) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)

    if oii:
        g = 0.5 * (
            gfn(center * (3727.092 / 3728.48), x)
            + gfn(center * (3729.875 / 3728.48), x)
        )
    else:
        g = gfn(center, x)
    A = np.column_stack([g, np.ones(x.size, dtype=np.float64), (x - center) / half_win])
    W = ivar[use].astype(np.float64)
    cov = np.linalg.pinv(A.T @ (W[:, None] * A))
    beta = cov @ (A.T @ (W * flux[use].astype(np.float64)))
    grid = np.linspace(center - half_win, center + half_win, 241)
    if oii:
        g_grid = 0.5 * (
            gfn(center * (3727.092 / 3728.48), grid)
            + gfn(center * (3729.875 / 3728.48), grid)
        )
    else:
        g_grid = gfn(center, grid)
    mod = beta[0] * g_grid + beta[1] + beta[2] * ((grid - center) / half_win)
    return grid, mod


def absorption_fit(wave, flux, ivar, rest_lam, z_fg, sigma_v_kms=260.0, half_win=60.0):
    """Weighted Gaussian absorption depth measurement for foreground passive lines."""
    cen = rest_lam * (1.0 + z_fg)
    use = (np.abs(wave - cen) < half_win) & (ivar > 0.0) & np.isfinite(flux) & np.isfinite(ivar)
    x = wave[use].astype(np.float64)
    n_pix = int(x.size)
    if n_pix < 12:
        return None, None, None, n_pix
    sig = math.sqrt(1.0 + (cen * sigma_v_kms / C_KMS) ** 2)
    g = np.exp(-0.5 * ((x - cen) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)
    A = np.column_stack([g, np.ones(n_pix, dtype=np.float64), (x - cen) / half_win])
    W = ivar[use].astype(np.float64)
    cov = np.linalg.pinv(A.T @ (W[:, None] * A))
    err = math.sqrt(float(cov[0, 0]))
    beta = cov @ (A.T @ (W * flux[use].astype(np.float64)))
    flx = float(beta[0])
    return flx, err, flx / err, n_pix


def measure_dn4000(wave, flux, ivar, z_fg):
    """Balogh et al. (1999) narrow 4000 Angstrom break Dn4000 (3850-3950 vs 4000-4100 rest, f_nu)."""
    rw = wave / (1.0 + z_fg)
    b_m = (rw >= 3850.0) & (rw <= 3950.0) & (ivar > 0.0) & np.isfinite(flux)
    r_m = (rw >= 4000.0) & (rw <= 4100.0) & (ivar > 0.0) & np.isfinite(flux)
    if int(np.sum(b_m)) < 5 or int(np.sum(r_m)) < 5:
        return None, None
    fnu = flux * (wave ** 2)
    iv_fnu = ivar / (wave ** 4)
    wb = float(np.sum(iv_fnu[b_m]))
    wr = float(np.sum(iv_fnu[r_m]))
    fb = float(np.sum(fnu[b_m] * iv_fnu[b_m])) / wb
    fr = float(np.sum(fnu[r_m] * iv_fnu[r_m])) / wr
    eb = 1.0 / math.sqrt(wb)
    er = 1.0 / math.sqrt(wr)
    dn = fr / fb
    dn_err = abs(dn) * math.hypot(er / fr, eb / fb)
    return float(dn), float(dn_err)


def comoving_dimless(z):
    """Dimensionless comoving distance chi(z) = integral_0^z dz' / E(z') in flat LCDM."""
    val, _ = quad(lambda zz: 1.0 / math.sqrt(OM_MATTER * (1.0 + zz) ** 3 + OL_LAMBDA), 0.0, float(z), epsabs=1e-12, epsrel=1e-12)
    return float(val)


def sis_lensing_efficiency_and_theta(z_l, z_s, sigma_v_kms):
    """Flat-LCDM singular isothermal sphere D_ls/D_s and Einstein radius in arcsec."""
    cl = comoving_dimless(z_l)
    cs = comoving_dimless(z_s)
    eff = (cs - cl) / cs
    theta_as = 4.0 * math.pi * ((float(sigma_v_kms) / C_KMS) ** 2) * eff * RAD_TO_ARCSEC
    return float(eff), float(theta_as)


def measure_imaging_fwhm_and_resid(img2d, res2d=None, pixscale_as=0.262):
    """Measure central 2D Gaussian FWHM (arcsec) and inner-1.5-arcsec residual peak SNR."""
    ny, nx = img2d.shape
    cx0, cy0 = (nx - 1) / 2.0, (ny - 1) / 2.0
    yy, xx = np.mgrid[0:ny, 0:nx]
    sub = (np.abs(xx - cx0) <= 10.0) & (np.abs(yy - cy0) <= 10.0) & np.isfinite(img2d)
    xs = xx[sub].astype(np.float64)
    ys = yy[sub].astype(np.float64)
    zz = img2d[sub].astype(np.float64)

    def g2d(coords, amp, x0, y0, sigx, sigy, bg):
        x, y = coords
        return amp * np.exp(-0.5 * (((x - x0) / sigx) ** 2 + ((y - y0) / sigy) ** 2)) + bg

    bg0 = float(np.median(zz))
    p0 = [float(np.max(zz) - bg0), cx0, cy0, 2.0, 2.0, bg0]
    popt, _ = curve_fit(g2d, (xs, ys), zz, p0=p0, maxfev=12000)
    sig_eff = math.sqrt(abs(float(popt[3]) * float(popt[4])))
    fwhm_as = 2.3548200450309493 * sig_eff * pixscale_as
    out = {
        "fwhm_arcsec_raw": float(fwhm_as),
        "fwhm_arcsec": _r(fwhm_as, 3),
        "centroid_x_px_raw": float(popt[1]),
        "centroid_y_px_raw": float(popt[2]),
        "centroid_x_px": _r(popt[1], 3),
        "centroid_y_px": _r(popt[2], 3),
        "sigma_x_px": _r(abs(popt[3]), 3),
        "sigma_y_px": _r(abs(popt[4]), 3),
    }
    if res2d is not None:
        r_as = np.hypot(xx - float(popt[1]), yy - float(popt[2])) * pixscale_as
        ann = (r_as >= 4.0) & (r_as <= 12.0) & np.isfinite(res2d)
        inner = (r_as <= 1.5) & np.isfinite(res2d)
        rv_ann = res2d[ann].astype(np.float64)
        med_ann = float(np.median(rv_ann))
        mad_ann = 1.4826 * float(np.median(np.abs(rv_ann - med_ann)))
        rv_in = res2d[inner].astype(np.float64) - med_ann
        out["resid_sky_mad"] = _r(mad_ann, 6)
        out["resid_inner_1p5as_max_snr_raw"] = float(np.max(rv_in) / mad_ann) if mad_ann > 0 else None
        out["resid_inner_1p5as_max_snr"] = _r(out["resid_inner_1p5as_max_snr_raw"], 2)
        out["resid_inner_1p5as_min_snr_raw"] = float(np.min(rv_in) / mad_ann) if mad_ann > 0 else None
        out["resid_inner_1p5as_min_snr"] = _r(out["resid_inner_1p5as_min_snr_raw"], 2)
    return out


def validate_master_metadata_strict(meta):
    """Enforce strict native JSON types BEFORE any int()/float() coercion on master metadata (closes R4 Sec. 7.2!)."""
    if not isinstance(meta, dict):
        raise ValueError("j0814_master_meta.json root must be dict")
    for sk in ("target_wisea", "short_name", "desi_targetid"):
        if type(meta.get(sk)) is not str or not meta[sk].strip():
            raise ValueError(f"master.{sk} must be non-empty str")
    if not (_is_finite_real(meta.get("ra_deg")) and 0.0 <= float(meta["ra_deg"]) <= 360.0):
        raise ValueError("master.ra_deg must be strict finite real in [0, 360]")
    if not (_is_finite_real(meta.get("dec_deg")) and -90.0 <= float(meta["dec_deg"]) <= 90.0):
        raise ValueError("master.dec_deg must be strict finite real in [-90, 90]")

    dm = meta.get("desi_coadd_meta")
    if not isinstance(dm, dict):
        raise ValueError("master.desi_coadd_meta must be dict")
    if dm.get("targetid") != meta["desi_targetid"]:
        raise ValueError("master.desi_coadd_meta.targetid disagrees with master.desi_targetid")
    if not (_is_finite_real(dm.get("target_ra")) and abs(float(dm["target_ra"]) - float(meta["ra_deg"])) <= 1e-9):
        raise ValueError("master.desi_coadd_meta.target_ra disagrees with master.ra_deg")
    if not (_is_finite_real(dm.get("target_dec")) and abs(float(dm["target_dec"]) - float(meta["dec_deg"])) <= 1e-9):
        raise ValueError("master.desi_coadd_meta.target_dec disagrees with master.dec_deg")
    for ik in ("coadd_numexp", "coadd_fiberstatus", "rr_zwarn"):
        if type(dm.get(ik)) is not int or abs(dm[ik]) > MAX_SAFE_INT:
            raise ValueError(f"master.desi_coadd_meta.{ik} must be strict int (got {type(dm.get(ik)).__name__})")
    if dm["coadd_numexp"] != 14:
        raise ValueError(f"master.desi_coadd_meta.coadd_numexp must be 14, got {dm['coadd_numexp']}")
    for fk in ("coadd_exptime", "rr_z", "rr_zerr", "rr_deltachi2", "shape_r_as", "flux_g", "flux_r", "flux_z", "flux_w1", "flux_w2", "ebv"):
        if not _is_finite_real(dm.get(fk)):
            raise ValueError(f"master.desi_coadd_meta.{fk} must be strict finite real")
    if type(dm.get("morphtype")) is not str or not dm["morphtype"].strip():
        raise ValueError("master.desi_coadd_meta.morphtype must be non-empty str")

    fs = meta.get("desi_fastspecfit_meta")
    if not isinstance(fs, dict):
        raise ValueError("master.desi_fastspecfit_meta must be dict")
    for fk in ("vdisp_kms", "vdisp_err_kms", "logmstar", "sfr_msun_yr", "dn4000", "rchi2", "rchi2_cont", "rchi2_line"):
        if not _is_finite_real(fs.get(fk)):
            raise ValueError(f"master.desi_fastspecfit_meta.{fk} must be strict finite real")
    if not (0.5 <= float(fs["dn4000"]) <= 5.0):
        raise ValueError(f"master.desi_fastspecfit_meta.dn4000 out of physical catalog bounds [0.5, 5.0]: {fs['dn4000']}")

    sm = meta.get("sdss_eboss_meta")
    if not isinstance(sm, dict):
        raise ValueError("master.sdss_eboss_meta must be dict")
    for ik in ("plate", "mjd", "fiberid", "zwarning"):
        if type(sm.get(ik)) is not int or abs(sm[ik]) > MAX_SAFE_INT:
            raise ValueError(f"master.sdss_eboss_meta.{ik} must be strict int (got {type(sm.get(ik)).__name__})")
    for fk in ("z", "z_err", "veldisp_kms", "veldisp_err_kms", "exptime_s", "plug_ra", "plug_dec"):
        if not _is_finite_real(sm.get(fk)):
            raise ValueError(f"master.sdss_eboss_meta.{fk} must be strict finite real")
    mmag = sm.get("modelmag_ugriz")
    if not (isinstance(mmag, list) and len(mmag) == 5 and all(_is_finite_real(x) for x in mmag)):
        raise ValueError("master.sdss_eboss_meta.modelmag_ugriz must be 5 finite reals")

    exps = meta.get("desi_14_exposures")
    if not isinstance(exps, list) or len(exps) != 14:
        raise ValueError("master.desi_14_exposures must be 14-element list")
    for idx_e, e in enumerate(exps):
        if not isinstance(e, dict):
            raise ValueError(f"master.desi_14_exposures[{idx_e}] must be dict")
        for ik in ("night", "expid", "fiber"):
            if type(e.get(ik)) is not int or abs(e[ik]) > MAX_SAFE_INT:
                raise ValueError(f"master.desi_14_exposures[{idx_e}].{ik} must be strict int")
        for fk in ("mjd", "exptime", "airmass"):
            if not _is_finite_real(e.get(fk)):
                raise ValueError(f"master.desi_14_exposures[{idx_e}].{fk} must be strict finite real")
        dobs = e.get("date_obs")
        exp_u = mjd_to_utc_date_iso(float(e["mjd"]))
        if type(dobs) is not str or not dobs.startswith(exp_u):
            raise ValueError(f"master.desi_14_exposures[{idx_e}].date_obs disagrees with MJD UTC date {exp_u}")

    z_cfg = meta.get("proposed_redshifts_initial_search")
    if not isinstance(z_cfg, dict):
        raise ValueError("master.proposed_redshifts_initial_search must be dict")
    for fk in ("z_fg_desi", "z_bg1_a", "sigma_v_bg1_kms", "z_bg2_b", "sigma_v_bg2_kms"):
        if not _is_finite_real(z_cfg.get(fk)):
            raise ValueError(f"master.proposed_redshifts_initial_search.{fk} must be strict finite real")
    if float(z_cfg["sigma_v_bg1_kms"]) <= 0.0 or float(z_cfg["sigma_v_bg2_kms"]) <= 0.0:
        raise ValueError("master.proposed_redshifts_initial_search widths must be > 0")

    im_m = meta.get("imaging_meta")
    if not isinstance(im_m, dict):
        raise ValueError("master.imaging_meta must be dict")
    for im_k in ("ls_dr10_img", "ls_dr10_mod", "ls_dr10_res", "sdss_img"):
        w_d = im_m.get(im_k)
        if not isinstance(w_d, dict):
            raise ValueError(f"master.imaging_meta.{im_k} must be dict")
        for wk in ("crval1", "crval2", "crpix1", "crpix2", "cd1_1", "cd2_2", "pixscale_as"):
            if not _is_finite_real(w_d.get(wk)):
                raise ValueError(f"master.imaging_meta.{im_k}.{wk} must be strict finite real (got {type(w_d.get(wk)).__name__})")
        if not (0.0 <= float(w_d["crval1"]) <= 360.0 and -90.0 <= float(w_d["crval2"]) <= 90.0):
            raise ValueError(f"master.imaging_meta.{im_k} crval1/crval2 out of sky bounds")
        if not (float(w_d["cd1_1"]) < 0.0 and float(w_d["cd2_2"]) > 0.0 and float(w_d["pixscale_as"]) > 0.0):
            raise ValueError(f"master.imaging_meta.{im_k} invalid WCS sign or pixscale")

    bms = meta.get("literature_dspl_benchmarks")
    if not isinstance(bms, list) or len(bms) != 4:
        raise ValueError("master.literature_dspl_benchmarks must be 4-element list")
    for ib, bm in enumerate(bms):
        if not isinstance(bm, dict) or type(bm.get("name")) is not str or type(bm.get("ref")) is not str:
            raise ValueError(f"master.literature_dspl_benchmarks[{ib}] invalid name/ref")
        if type(bm.get("n_confirmed_planes")) is not int or bm["n_confirmed_planes"] < 1:
            raise ValueError(f"master.literature_dspl_benchmarks[{ib}].n_confirmed_planes must be positive int")
        for fk in ("z_l", "z_s1", "z_s2"):
            if not _is_finite_real(bm.get(fk)):
                raise ValueError(f"master.literature_dspl_benchmarks[{ib}].{fk} must be strict finite real")
        if bm.get("z_s3") is not None and not _is_finite_real(bm.get("z_s3")):
            raise ValueError(f"master.literature_dspl_benchmarks[{ib}].z_s3 must be strict finite real or null")


def validate_frozen_inputs(data_dir):
    """Fail-closed validation of all frozen JSON and NPZ input payloads before science."""
    req_files = [
        "j0814_master_meta.json",
        "gate_v0_live_receipts.json",
        "acquisition_provenance.json",
        "desi_target_coadd.npz",
        "desi_local_galaxy_controls.npz",
        "desi_sky_fiber_controls.npz",
        "desi_14exp_cframes.npz",
        "sdss_target_and_controls.npz",
        "imaging_cutouts.npz",
    ]
    for fn in req_files:
        p = os.path.join(data_dir, fn)
        if not os.path.isfile(p):
            raise RuntimeError(f"Missing frozen input file: {fn}")

    meta = strict_json_loads(open(os.path.join(data_dir, "j0814_master_meta.json"), "rb").read().decode("utf-8", errors="strict"))
    v0 = strict_json_loads(open(os.path.join(data_dir, "gate_v0_live_receipts.json"), "rb").read().decode("utf-8", errors="strict"))
    prov = strict_json_loads(open(os.path.join(data_dir, "acquisition_provenance.json"), "rb").read().decode("utf-8", errors="strict"))
    if not (isinstance(meta, dict) and isinstance(v0, dict) and isinstance(prov, dict)):
        raise RuntimeError("All 3 required frozen JSON inputs must be strict JSON objects")
    validate_master_metadata_strict(meta)
    dc = np.load(os.path.join(data_dir, "desi_target_coadd.npz"), allow_pickle=False)
    dg = np.load(os.path.join(data_dir, "desi_local_galaxy_controls.npz"), allow_pickle=False)
    ds = np.load(os.path.join(data_dir, "desi_sky_fiber_controls.npz"), allow_pickle=False)
    cf = np.load(os.path.join(data_dir, "desi_14exp_cframes.npz"), allow_pickle=False)
    sd = np.load(os.path.join(data_dir, "sdss_target_and_controls.npz"), allow_pickle=False)
    im = np.load(os.path.join(data_dir, "imaging_cutouts.npz"), allow_pickle=False)

    # Pre-conversion strict integer dtype validation on ALL 27/27 native integer NPZ arrays (rejects float64 512.75 & bool!)
    def _require_strict_int_array(npz_obj, key, tag):
        arr_i = npz_obj[key]
        if not (isinstance(arr_i, np.ndarray) and np.issubdtype(arr_i.dtype, np.integer) and arr_i.dtype.kind in ("i", "u")):
            raise RuntimeError(f"Frozen {tag}[{key}] must have strict integer dtype (got {getattr(arr_i, 'dtype', type(arr_i))})")

    for k_i in (
        "nights", "expids", "r_mask", "z_mask",
        "adj745_r_mask", "adj745_r_fstat", "adj745_z_mask", "adj745_z_fstat",
        "adj747_r_mask", "adj747_r_fstat", "adj747_z_mask", "adj747_z_fstat",
    ):
        _require_strict_int_array(cf, k_i, "desi_14exp_cframes")
    for k_i in ("sparcl_mask", "b_mask", "r_mask", "z_mask"):
        _require_strict_int_array(dc, k_i, "desi_target_coadd")
    for k_i in ("targetids", "r_mask", "z_mask"):
        _require_strict_int_array(dg, k_i, "desi_local_galaxy_controls")
    _require_strict_int_array(ds, "sky_fibers", "desi_sky_fiber_controls")
    for k_i in ("tgt_and_mask", "sky_fiberids", "gal_fiberids", "sky_r_mask", "sky_z_mask", "gal_r_mask", "gal_z_mask"):
        _require_strict_int_array(sd, k_i, "sdss_target_and_controls")

    for vec_k in ("nights", "expids", "mjds", "exptimes", "adj745_r_fstat", "adj745_z_fstat", "adj747_r_fstat", "adj747_z_fstat"):
        arr_v = cf[vec_k]
        if arr_v.ndim != 1 or int(arr_v.shape[0]) != 14:
            raise RuntimeError(f"Frozen desi_14exp_cframes[{vec_k}] must have shape (14,), got {arr_v.shape}")

    if int(cf["nights"].size) != 14 or len(set(cf["nights"].tolist())) != 5:
        raise RuntimeError(f"Expected 14 exposures across 5 nights, got {cf['nights'].size}/{len(set(cf['nights'].tolist()))}")
    if int(dg["targetids"].size) < 50:
        raise RuntimeError(f"Insufficient DESI local galaxy controls: {dg['targetids'].size}")
    if int(ds["sky_fibers"].size) < 30:
        raise RuntimeError(f"Insufficient DESI sky fiber controls: {ds['sky_fibers'].size}")
    if int(sd["sky_fiberids"].size) < 30 or int(sd["gal_fiberids"].size) < 50:
        raise RuntimeError("Insufficient SDSS plate controls")
    if im["ls_dr10_img"].shape != (3, 128, 128) or im["sdss_img"].shape != (3, 128, 128):
        raise RuntimeError("Unexpected imaging cutout shapes")
    if (
        sorted(set(cf["adj745_z_fstat"].tolist())) != [512]
        or not bool(np.all(np.isfinite(cf["adj745_z_ivar"])))
        or int(np.sum(cf["adj745_z_ivar"] > 0.0)) != 0
        or sorted(set(cf["adj745_r_fstat"].tolist())) != [512]
        or not bool(np.all(np.isfinite(cf["adj745_r_ivar"])))
        or int(np.sum(cf["adj745_r_ivar"] > 0.0)) != 0
    ):
        raise RuntimeError("Frozen dead Fiber 745 hardware assumption violated (expected r & z status=[512], finite ivar with 0 positive pixels)")
    if (
        sorted(set(cf["adj747_z_fstat"].tolist())) != [0]
        or sorted(set(cf["adj747_r_fstat"].tolist())) != [0]
    ):
        raise RuntimeError("Frozen adjacent sky Fiber 747 hardware assumption violated (expected r & z status=[0])")

    for name, arr in (
        ("sparcl_wave", dc["sparcl_wave"]),
        ("r_wave", cf["r_wave"]),
        ("z_wave", cf["z_wave"]),
        ("sdss_tgt_wave", sd["tgt_wave"]),
    ):
        if not np.all(np.isfinite(arr)) or arr.size < 1000:
            raise RuntimeError(f"Invalid wavelength vector {name}")
    return meta, v0, dc, dg, ds, cf, sd, im


def derive_scale_v1_decision(
    dual_5007_any_method, dual_5007_method_agree, dv_sep_ok,
    a_multiline_ok, b_companion_ok, uncontam_doublet_ok,
    g1, g2, g3, g4, g5, g6, g7,
):
    """
    Unified seven-code Scale v1.0 decision table (six downgrade branches plus candidate success)
    shared identically by reproduce_all.py and verify_offline.py. Separates principal-line peak
    presence, two-method continuum agreement, velocity separation (>= 3000 km/s), foreground
    quality, companion/ratio identification, recurrence/controls, and disclosure/prior-art/imaging.
    Reserves NO_DUAL_BACKGROUND_EMISSION_DETECTED strictly for genuine absence of >= 5s dual peaks;
    routes detected peaks failing separation or two-method agreement to explicit ambiguous review.
    """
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


def build_canonical_claim(
    verdict_code, z_fg, z_a, z_b, dv_kms, a5007_sn, b5007_sn, sdss_b5007_sn,
    n_nights_both, n_b_pos, n_exp, sys_b_3line_conservative_pass, gv0_eval,
    theta_a, theta_b, flux_ratio_sdss_desi,
    dual_5007_method_agree=True, dv_sep_ok=True,
    a_multiline_ok=True, b_companion_ok=True, uncontam_doublet_ok=True,
    g3=True, g4=True, high_res_space_img=False,
):
    """Generate exact data-driven falsifiable claim conditioned on actual measured wavelengths, flags & Gate V0 status."""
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


def build_upgrade_to_e3(flux_ratio_sdss_desi, gv0_eval, z_a, z_b, high_res_space_img=False):
    """Dynamic follow-up guidance derived from actual tested wavelengths, SDSS/DESI ratio, imaging & Gate V0."""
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


def run_science(data_dir):
    meta, v0, dc, dg, ds, cf, sd, im = validate_frozen_inputs(data_dir)
    sm_meta = meta["sdss_eboss_meta"]
    expected_target = {
        "wisea_name": meta["target_wisea"],
        "desi_targetid": meta["desi_targetid"],
        "ra_deg": float(meta["ra_deg"]),
        "dec_deg": float(meta["dec_deg"]),
        "sdss_plate_mjd_fiber": f"{sm_meta['plate']}-{sm_meta['mjd']}-{sm_meta['fiberid']:04d}",
    }
    gv0_eval = evaluate_gate_v0_receipts(v0, expected_target=expected_target)

    dm = meta["desi_coadd_meta"]
    fs = meta["desi_fastspecfit_meta"]
    z_cfg = meta["proposed_redshifts_initial_search"]
    im_meta = meta["imaging_meta"]

    z_fg = float(dm["rr_z"])
    z_fg_sdss = float(sm_meta["z"])
    z_a = float(z_cfg["z_bg1_a"])
    sv_a = float(z_cfg["sigma_v_bg1_kms"])
    z_b = float(z_cfg["z_bg2_b"])
    sv_b = float(z_cfg["sigma_v_bg2_kms"])
    dv_ab_kms = float(C_KMS * math.log((1.0 + z_b) / (1.0 + z_a)))

    # 1. Foreground direct spectroscopic & photometric confirmation
    sw = dc["sparcl_wave"].astype(np.float64)
    sf = dc["sparcl_flux"].astype(np.float64)
    smod = dc["sparcl_model"].astype(np.float64)
    sfsc = dc["fastspec_cont"].astype(np.float64)
    siv = dc["sparcl_ivar"].astype(np.float64) * (dc["sparcl_mask"] == 0)

    dn4000_raw, dn4000_err_raw = measure_dn4000(sw, sf, siv, z_fg)
    fg_abs = {}
    for nm, rl in (("CaII_K", 3934.78), ("CaII_H", 3969.59), ("G_band", 4305.61)):
        f0, e0, sn0, npix = absorption_fit(sw, sf, siv, rl, z_fg)
        fg_abs[nm] = {
            "rest_A": rl,
            "obs_A": _r(rl * (1.0 + z_fg), 2),
            "flux_raw": f0, "flux": _r(f0, 3),
            "err_raw": e0, "err": _r(e0, 3),
            "snr_raw": sn0, "snr": _r(sn0, 2),
            "n_pix": npix,
        }

    ab_mags_desi = {}
    for band, fk in (("g", "flux_g"), ("r", "flux_r"), ("z", "flux_z"), ("W1", "flux_w1"), ("W2", "flux_w2")):
        fv = float(dm[fk])
        ab_mags_desi[band] = _r(22.5 - 2.5 * math.log10(fv), 3) if fv > 0 else None

    dz_fg_inst = abs(z_fg - z_fg_sdss) / (1.0 + z_fg)
    foreground_out = {
        "z_desi_rr": z_fg,
        "z_desi_err": float(dm["rr_zerr"]),
        "z_sdss_eboss": z_fg_sdss,
        "z_sdss_err": float(sm_meta["z_err"]),
        "dz_over_1pz_raw": float(dz_fg_inst),
        "dz_over_1pz": _r(dz_fg_inst, 6),
        "desi_deltachi2": float(dm["rr_deltachi2"]),
        "desi_zwarn": int(dm["rr_zwarn"]),
        "desi_coadd_fiberstatus": int(dm["coadd_fiberstatus"]),
        "sdss_zwarning": int(sm_meta["zwarning"]),
        "fastspec_vdisp_kms": float(fs["vdisp_kms"]),
        "fastspec_vdisp_err_kms": float(fs["vdisp_err_kms"]),
        "fastspec_logmstar": float(fs["logmstar"]),
        "fastspec_sfr_msun_yr": float(fs["sfr_msun_yr"]),
        "fastspec_dn4000": float(fs["dn4000"]),
        "direct_measured_dn4000_raw": dn4000_raw,
        "direct_measured_dn4000": _r(dn4000_raw, 4),
        "direct_measured_dn4000_err_raw": dn4000_err_raw,
        "direct_measured_dn4000_err": _r(dn4000_err_raw, 4),
        "absorption_lines": fg_abs,
        "desi_ab_mags": ab_mags_desi,
        "sdss_modelmag_griz": {
            "g": _r(sm_meta["modelmag_ugriz"][1], 3),
            "r": _r(sm_meta["modelmag_ugriz"][2], 3),
            "i": _r(sm_meta["modelmag_ugriz"][3], 3),
            "z": _r(sm_meta["modelmag_ugriz"][4], 3),
        },
        "shape_r_as": float(dm["shape_r_as"]),
        "morphtype": str(dm["morphtype"]),
    }

    # 2. DESI SPARCL coadd 3-way continuum fits + free-centroid + contamination-aware doublet check
    y_rr = sf - smod
    y_fs = sf - sfsc
    y_dir = sf

    desi_coadd_lines = {"A": {}, "B": {}}
    doublet_checks = {}
    for sname, zs, sv in (("A", z_a, sv_a), ("B", z_b, sv_b)):
        for lkey, llabel, l0, is_oii, cam in REST_LINES:
            cen = l0 * (1.0 + zs)
            f_rr, e_rr, sn_rr, np_rr = linefit(sw, y_rr, siv, cen, sv, is_oii)
            f_fs, e_fs, sn_fs, _ = linefit(sw, y_fs, siv, cen, sv, is_oii)
            f_di, e_di, sn_di, _ = linefit(sw, y_dir, siv, cen, sv, is_oii)

            offs = np.linspace(-4.0, 4.0, 161)
            sn_grid = []
            for dlam in offs:
                _, _, sn_d, _ = linefit(sw, y_rr, siv, cen + float(dlam), sv, is_oii)
                sn_grid.append(sn_d if sn_d is not None else -1e9)
            bi = int(np.argmax(sn_grid))
            best_dlam = float(offs[bi])
            best_sn = float(sn_grid[bi]) if sn_grid[bi] > -1e8 else None

            near_m = np.abs(sw - cen) < 3.0
            ring_m = (np.abs(sw - cen) >= 6.0) & (np.abs(sw - cen) <= 24.0)
            core_iv = float(np.median(siv[near_m])) if np.any(near_m) else 0.0
            ring_iv = float(np.median(siv[ring_m])) if np.any(ring_m) else 0.0
            iv_ratio = (core_iv / ring_iv) if ring_iv > 0 else 0.0

            desi_coadd_lines[sname][lkey] = {
                "label": llabel,
                "rest_A": l0,
                "obs_A_raw": float(cen),
                "obs_A": _r(cen, 2),
                "camera": cam,
                "n_pix": np_rr,
                "redrock_sub": {
                    "flux_raw": f_rr, "flux": _r(f_rr, 3),
                    "err_raw": e_rr, "err": _r(e_rr, 3),
                    "snr_raw": sn_rr, "snr": _r(sn_rr, 2),
                },
                "fastspec_sub": {
                    "flux_raw": f_fs, "flux": _r(f_fs, 3),
                    "err_raw": e_fs, "err": _r(e_fs, 3),
                    "snr_raw": sn_fs, "snr": _r(sn_fs, 2),
                },
                "direct_local": {
                    "flux_raw": f_di, "flux": _r(f_di, 3),
                    "err_raw": e_di, "err": _r(e_di, 3),
                    "snr_raw": sn_di, "snr": _r(sn_di, 2),
                },
                "free_centroid_dlam_A_raw": best_dlam,
                "free_centroid_dlam_A": _r(best_dlam, 2),
                "free_centroid_best_snr": _r(best_sn, 2),
                "median_ivar_core_raw": float(core_iv),
                "median_ivar_core": _r(core_iv, 1),
                "median_ivar_ring_raw": float(ring_iv),
                "median_ivar_ring": _r(ring_iv, 1),
                "ivar_core_over_ring_raw": float(iv_ratio),
                "ivar_core_over_ring": _r(iv_ratio, 3),
            }

        # Contamination-aware [O III] 5007 / 4959 doublet check:
        # Sky-trough 4959 windows (core/ring ivar < 0.25, e.g. A 4959 at 0.122) are excluded from positive
        # evidence AND isolated from acting as a decisive G2 veto (still recorded transparently!).
        d50 = desi_coadd_lines[sname]["OIII5007"]["redrock_sub"]
        d49 = desi_coadd_lines[sname]["OIII4959"]["redrock_sub"]
        iv_r49 = desi_coadd_lines[sname]["OIII4959"]["ivar_core_over_ring_raw"]
        contam_49 = bool(iv_r49 < 0.25)
        if d50["flux_raw"] is not None and d49["flux_raw"] is not None:
            diff = d50["flux_raw"] - OIII_THEORY_RATIO * d49["flux_raw"]
            err_diff = math.hypot(d50["err_raw"], OIII_THEORY_RATIO * d49["err_raw"])
            z_dev = abs(diff) / err_diff
            cons_3s = bool(z_dev <= 3.0)
            veto_applied = bool(not contam_49)
            doublet_checks[sname] = {
                "theory_ratio": OIII_THEORY_RATIO,
                "f5007_minus_2p98_f4959_raw": float(diff),
                "err_raw": float(err_diff),
                "deviation_sigma_raw": float(z_dev),
                "deviation_sigma": _r(z_dev, 2),
                "consistent_within_3sig": cons_3s,
                "oiii4959_ivar_core_over_ring_raw": float(iv_r49),
                "contaminated_sky_trough": contam_49,
                "veto_applied": veto_applied,
                "veto_passed": bool((not veto_applied) or cons_3s),
            }

    # 3. Fourteen individual DESI cframe exposures (5 DESI NIGHT groups -> exact MJD-derived UTC dates!)
    rw_cf = cf["r_wave"].astype(np.float64)
    zw_cf = cf["z_wave"].astype(np.float64)
    rmod_cf = np.interp(rw_cf, sw, smod)
    zmod_cf = np.interp(zw_cf, sw, smod)
    nights_arr = cf["nights"].astype(np.int64)
    expids_arr = cf["expids"].astype(np.int64)
    mjds_arr = cf["mjds"].astype(np.float64)
    expt_arr = cf["exptimes"].astype(np.float64)

    # Cross-verify MJD-derived UTC dates against frozen master metadata date_obs timestamps
    meta_exp_by_id = {int(e["expid"]): e for e in meta["desi_14_exposures"]}
    exp_utc_dates = []
    for i in range(14):
        eid = int(expids_arr[i])
        ud = mjd_to_utc_date_iso(mjds_arr[i])
        if eid in meta_exp_by_id:
            if not str(meta_exp_by_id[eid]["date_obs"]).startswith(ud):
                raise RuntimeError(f"MJD->UTC date mismatch on EXPID {eid}: {ud} vs {meta_exp_by_id[eid]['date_obs']}")
        exp_utc_dates.append(ud)

    def _coadd_subset(idx, cam, sub_mod=True):
        flx = cf[f"{cam}_flux"][idx].astype(np.float64)
        iv = cf[f"{cam}_ivar"][idx].astype(np.float64) * (cf[f"{cam}_mask"][idx] == 0)
        num = np.sum(flx * iv, axis=0)
        den = np.sum(iv, axis=0)
        cflx = np.where(den > 0.0, num / np.where(den > 0.0, den, 1.0), 0.0)
        w = rw_cf if cam == "r" else zw_cf
        if sub_mod:
            cflx = cflx - (rmod_cf if cam == "r" else zmod_cf)
        return w, cflx, den

    all_idx = np.arange(14)
    cframe_combined = {"redrock_sub": {}, "direct_local": {}}
    for mode_k, sub_m in (("redrock_sub", True), ("direct_local", False)):
        w_r, f_r, iv_r = _coadd_subset(all_idx, "r", sub_mod=sub_m)
        w_z, f_z, iv_z = _coadd_subset(all_idx, "z", sub_mod=sub_m)
        for sname, zs, sv in (("A", z_a, sv_a), ("B", z_b, sv_b)):
            cframe_combined[mode_k][sname] = {}
            for lkey, _, l0, is_oii, cam in REST_LINES:
                w, f, iv = (w_r, f_r, iv_r) if cam == "r" else (w_z, f_z, iv_z)
                fl, er, sn, _ = linefit(w, f, iv, l0 * (1.0 + zs), sv, is_oii)
                cframe_combined[mode_k][sname][lkey] = {
                    "flux_raw": fl, "flux": _r(fl, 3),
                    "err_raw": er, "err": _r(er, 3),
                    "snr_raw": sn, "snr": _r(sn, 2),
                }

    # Per-night measurements across all 5 DESI observing groups with exact UTC dates
    unique_nights = sorted(set(int(x) for x in nights_arr.tolist()))
    per_night = []
    for nt in unique_nights:
        idx = np.flatnonzero(nights_arr == nt)
        w_r, f_r, iv_r = _coadd_subset(idx, "r", sub_mod=True)
        w_z, f_z, iv_z = _coadd_subset(idx, "z", sub_mod=True)
        utc_dates_nt = sorted(set(exp_utc_dates[int(k)] for k in idx))
        if len(utc_dates_nt) != 1:
            raise RuntimeError(f"Expected single UTC date for DESI NIGHT {nt}, got {utc_dates_nt}")
        rec = {
            "desi_night_yyyymmdd": int(nt),
            "desi_night_iso": f"{nt // 10000:04d}-{(nt // 100) % 100:02d}-{nt % 100:02d}",
            "utc_date": utc_dates_nt[0],
            "n_exp": int(idx.size),
            "exptime_s_raw": float(np.sum(expt_arr[idx])),
            "exptime_s": _r(float(np.sum(expt_arr[idx])), 1),
            "expids": [int(expids_arr[k]) for k in idx],
        }
        for key, l0, zs, sv, is_oii, cam in (
            ("A_OII", 3728.48, z_a, sv_a, True, "r"),
            ("A_OIII5007", 5008.24, z_a, sv_a, False, "z"),
            ("B_OII", 3728.48, z_b, sv_b, True, "r"),
            ("B_OIII5007", 5008.24, z_b, sv_b, False, "z"),
        ):
            w, f, iv = (w_r, f_r, iv_r) if cam == "r" else (w_z, f_z, iv_z)
            fl, er, sn, _ = linefit(w, f, iv, l0 * (1.0 + zs), sv, is_oii)
            rec[f"{key}_flux_raw"] = fl
            rec[f"{key}_err_raw"] = er
            rec[f"{key}_snr_raw"] = sn
            rec[f"{key}_snr"] = _r(sn, 2)
        per_night.append(rec)

    feb_idx = np.flatnonzero(nights_arr < 20210300)
    mar_idx = np.flatnonzero(nights_arr >= 20210300)
    temporal_splits = {}
    for sp_name, idx in (("february", feb_idx), ("march", mar_idx)):
        w_r, f_r, iv_r = _coadd_subset(idx, "r", sub_mod=True)
        w_z, f_z, iv_z = _coadd_subset(idx, "z", sub_mod=True)
        d_sp = {"n_exp": int(idx.size), "exptime_s": _r(float(np.sum(expt_arr[idx])), 1)}
        for key, l0, zs, sv, is_oii, cam in (
            ("A_OII", 3728.48, z_a, sv_a, True, "r"),
            ("A_Hbeta", 4862.683, z_a, sv_a, False, "z"),
            ("A_OIII5007", 5008.24, z_a, sv_a, False, "z"),
            ("B_OII", 3728.48, z_b, sv_b, True, "r"),
            ("B_Hbeta", 4862.683, z_b, sv_b, False, "z"),
            ("B_OIII5007", 5008.24, z_b, sv_b, False, "z"),
        ):
            w, f, iv = (w_r, f_r, iv_r) if cam == "r" else (w_z, f_z, iv_z)
            fl, er, sn, _ = linefit(w, f, iv, l0 * (1.0 + zs), sv, is_oii)
            d_sp[f"{key}_snr_raw"] = sn
            d_sp[f"{key}_snr"] = _r(sn, 2)
        temporal_splits[sp_name] = d_sp

    per_exposure = []
    loo_a5007 = []
    loo_b5007 = []
    for i in range(14):
        idx_1 = np.array([i], dtype=np.int64)
        idx_loo = np.array([j for j in range(14) if j != i], dtype=np.int64)
        w_r1, f_r1, iv_r1 = _coadd_subset(idx_1, "r", sub_mod=True)
        w_z1, f_z1, iv_z1 = _coadd_subset(idx_1, "z", sub_mod=True)
        fa_o, ea_o, sna_o, _ = linefit(w_r1, f_r1, iv_r1, 3728.48 * (1.0 + z_a), sv_a, True)
        fa_5, ea_5, sna_5, _ = linefit(w_z1, f_z1, iv_z1, 5008.24 * (1.0 + z_a), sv_a, False)
        fb_5, eb_5, snb_5, _ = linefit(w_z1, f_z1, iv_z1, 5008.24 * (1.0 + z_b), sv_b, False)
        per_exposure.append({
            "desi_night": int(nights_arr[i]),
            "utc_date": exp_utc_dates[i],
            "mjd": float(mjds_arr[i]),
            "expid": int(expids_arr[i]),
            "exptime_s": _r(float(expt_arr[i]), 1),
            "A_OII_flux_raw": fa_o, "A_OII_err_raw": ea_o, "A_OII_snr_raw": sna_o, "A_OII_snr": _r(sna_o, 2),
            "A_OIII5007_flux_raw": fa_5, "A_OIII5007_err_raw": ea_5, "A_OIII5007_snr_raw": sna_5, "A_OIII5007_snr": _r(sna_5, 2),
            "B_OIII5007_flux_raw": fb_5, "B_OIII5007_err_raw": eb_5, "B_OIII5007_snr_raw": snb_5, "B_OIII5007_snr": _r(snb_5, 2),
        })
        w_zl, f_zl, iv_zl = _coadd_subset(idx_loo, "z", sub_mod=True)
        _, _, la5, _ = linefit(w_zl, f_zl, iv_zl, 5008.24 * (1.0 + z_a), sv_a, False)
        _, _, lb5, _ = linefit(w_zl, f_zl, iv_zl, 5008.24 * (1.0 + z_b), sv_b, False)
        loo_a5007.append(la5)
        loo_b5007.append(lb5)

    n_a5007_pos_exp = sum(1 for e in per_exposure if e["A_OIII5007_flux_raw"] is not None and e["A_OIII5007_flux_raw"] > 0.0)
    n_b5007_pos_exp = sum(1 for e in per_exposure if e["B_OIII5007_flux_raw"] is not None and e["B_OIII5007_flux_raw"] > 0.0)
    n_nights_both_ge2 = sum(
        1 for nrec in per_night
        if (nrec["A_OIII5007_snr_raw"] is not None and nrec["A_OIII5007_snr_raw"] >= 2.0)
        and (nrec["B_OIII5007_snr_raw"] is not None and nrec["B_OIII5007_snr_raw"] >= 2.0)
    )

    # 4. Adjacent fiber crosstalk audit (Fiber 745 bad/status=512 on r & z vs Fiber 747 healthy sky on r & z)
    wr_adj = cf["win_r_wave"].astype(np.float64)
    wz_adj = cf["win_z_wave"].astype(np.float64)
    adj_audit = {
        "fiber_745_status_unique": sorted(set(cf["adj745_z_fstat"].tolist())),
        "fiber_745_status_r_unique": sorted(set(cf["adj745_r_fstat"].tolist())),
        "fiber_745_usable_ivar_pixels_z": int(np.sum(cf["adj745_z_ivar"] > 0.0)),
        "fiber_745_usable_ivar_pixels_r": int(np.sum(cf["adj745_r_ivar"] > 0.0)),
        "fiber_747_status_unique": sorted(set(cf["adj747_z_fstat"].tolist())),
        "fiber_747_status_r_unique": sorted(set(cf["adj747_r_fstat"].tolist())),
        "fiber_747_sky_lines": {},
        "fiber_745_unweighted_core_diagnostic": {},
    }
    for key, l0, zs, sv, is_oii, cam in (
        ("A_OII", 3728.48, z_a, sv_a, True, "r"),
        ("A_OIII4959", 4960.295, z_a, sv_a, False, "z"),
        ("A_OIII5007", 5008.24, z_a, sv_a, False, "z"),
        ("B_OIII5007", 5008.24, z_b, sv_b, False, "z"),
    ):
        w = wr_adj if cam == "r" else wz_adj
        flx7 = cf[f"adj747_{cam}_flux"].astype(np.float64)
        iv7 = cf[f"adj747_{cam}_ivar"].astype(np.float64) * (cf[f"adj747_{cam}_mask"] == 0)
        num7 = np.sum(flx7 * iv7, axis=0)
        den7 = np.sum(iv7, axis=0)
        cf7 = np.where(den7 > 0.0, num7 / np.where(den7 > 0.0, den7, 1.0), 0.0)
        f7, e7, sn7, _ = linefit(w, cf7, den7, l0 * (1.0 + zs), sv, is_oii)
        adj_audit["fiber_747_sky_lines"][key] = {
            "flux_raw": f7, "err_raw": e7, "snr_raw": sn7, "snr": _r(sn7, 2),
        }
        cen = l0 * (1.0 + zs)
        m5 = np.mean(cf[f"adj745_{cam}_flux"].astype(np.float64), axis=0)
        core5 = np.abs(w - cen) <= 2.0
        bg5 = (np.abs(w - cen) >= 8.0) & (np.abs(w - cen) <= 24.0)
        med_bg = float(np.median(m5[bg5]))
        mad_bg = 1.4826 * float(np.median(np.abs(m5[bg5] - med_bg)))
        pk_core = float(np.max(m5[core5]) - med_bg)
        ratio_745 = float(pk_core / mad_bg) if mad_bg > 0.0 else None
        adj_audit["fiber_745_unweighted_core_diagnostic"][key] = {
            "core_max_minus_bg_raw": pk_core,
            "core_max_minus_bg": _r(pk_core, 3),
            "bg_mad_raw": mad_bg,
            "bg_mad": _r(mad_bg, 3),
            "core_peak_over_mad_raw": ratio_745,
            "core_peak_over_mad": _r(ratio_745, 2),
        }

    # 5. Independent SDSS eBOSS 9358-57749-0405 confirmation + flux discrepancy audit
    tw = sd["tgt_wave"].astype(np.float64)
    tf = sd["tgt_flux"].astype(np.float64)
    tmod = sd["tgt_model"].astype(np.float64)
    tiv = sd["tgt_ivar"].astype(np.float64) * (sd["tgt_and_mask"] == 0)
    twd = sd["tgt_wdisp"].astype(np.float64)
    tdlam = np.gradient(tw)

    sdss_lines = {"A": {}, "B": {}}
    for sname, zs, sv in (("A", z_a, sv_a), ("B", z_b, sv_b)):
        for lkey, llabel, l0, is_oii, _ in REST_LINES:
            cen = l0 * (1.0 + zs)
            near = (np.abs(tw - cen) < 24.0) & (tiv > 0.0) & (twd > 0.0)
            sig_inst = float(np.median(twd[near] * tdlam[near])) if np.any(near) else 1.47
            fl, er, sn, npix = linefit(tw, tf - tmod, tiv, cen, sv, is_oii, sigma_inst_A=sig_inst)
            sdss_lines[sname][lkey] = {
                "obs_A": _r(cen, 2),
                "sigma_inst_A": _r(sig_inst, 3),
                "n_pix": npix,
                "usable": bool(fl is not None),
                "flux_raw": fl, "flux": _r(fl, 3),
                "err_raw": er, "err": _r(er, 3),
                "snr_raw": sn, "snr": _r(sn, 2),
            }

    b50_desi = desi_coadd_lines["B"]["OIII5007"]["redrock_sub"]
    b50_sdss = sdss_lines["B"]["OIII5007"]

    # Dynamic eBOSS B 5007 single-pixel jackknife, ties & actual masked blue-wing audit (closes R5 Sec. 5.4 & 6.4!)
    cen_b50_sd = 5008.24 * (1.0 + z_b)
    sig_b50_sd = float(b50_sdss["sigma_inst_A"])
    win_sd = np.abs(tw - cen_b50_sd) < 24.0
    usable_sd_idx = np.flatnonzero(win_sd & (tiv > 0.0) & np.isfinite(tf - tmod))
    loo_pairs = []
    for k_px in usable_sd_idx:
        tiv_drop = tiv.copy()
        tiv_drop[int(k_px)] = 0.0
        _, _, sn_drop, _ = linefit(tw, tf - tmod, tiv_drop, cen_b50_sd, sv_b, False, sigma_inst_A=sig_b50_sd)
        if sn_drop is not None:
            loo_pairs.append((float(sn_drop), float(tw[int(k_px)])))
    if loo_pairs:
        jk_min_sn = min(sn for sn, _ in loo_pairs)
        tied_min = [(sn, wv) for sn, wv in loo_pairs if abs(sn - jk_min_sn) <= 1e-9]
        jk_n_tied = int(len(tied_min))
        jk_min_w = float(tied_min[0][1])
        jk_n_drop3 = int(sum(1 for sn, _ in loo_pairs if sn < 3.0))
    else:
        jk_min_sn, jk_min_w, jk_n_tied, jk_n_drop3 = None, None, 0, 0
    blue_mask_sel = (tw >= cen_b50_sd - 7.5) & (tw <= cen_b50_sd - 1.2) & (tiv <= 0.0)
    bw_waves = tw[blue_mask_sel]
    sdss_lines["B"]["OIII5007"]["jackknife"] = {
        "n_usable_pix": int(usable_sd_idx.size),
        "n_valid_omissions": int(len(loo_pairs)),
        "min_snr_wave_A_raw": jk_min_w,
        "min_snr_wave_A": _r(jk_min_w, 2),
        "min_snr_raw": jk_min_sn,
        "min_snr": _r(jk_min_sn, 2),
        "n_tied_at_min": int(jk_n_tied),
        "n_drop_below_3": int(jk_n_drop3),
        "n_masked_blue_wing": int(bw_waves.size),
        "masked_blue_min_A": _r(float(np.min(bw_waves)), 1) if bw_waves.size > 0 else None,
        "masked_blue_max_A": _r(float(np.max(bw_waves)), 1) if bw_waves.size > 0 else None,
    }

    if b50_desi["flux_raw"] is not None and b50_sdss["flux_raw"] is not None and b50_desi["flux_raw"] > 0.0:
        flux_ratio_sdss_desi = b50_sdss["flux_raw"] / b50_desi["flux_raw"]
        flux_diff_sigma = (b50_sdss["flux_raw"] - b50_desi["flux_raw"]) / math.hypot(b50_sdss["err_raw"], b50_desi["err_raw"])
    else:
        flux_ratio_sdss_desi, flux_diff_sigma = None, None

    # 6. Forensic Null Controls & Matched-Method Empirical Scatter Calibration
    # 6a. DESI 62 matched same-petal sky fibers
    desi_sky_ctrl = {}
    desi_sky_snrs = {}
    for key, l0, zs, sv, is_oii, cam in (
        ("A_OII", 3728.48, z_a, sv_a, True, "r"),
        ("A_Hbeta", 4862.683, z_a, sv_a, False, "z"),
        ("A_OIII5007", 5008.24, z_a, sv_a, False, "z"),
        ("B_OII", 3728.48, z_b, sv_b, True, "r"),
        ("B_Hbeta", 4862.683, z_b, sv_b, False, "z"),
        ("B_OIII5007", 5008.24, z_b, sv_b, False, "z"),
    ):
        w = ds[f"{cam}_wave"].astype(np.float64)
        cen = l0 * (1.0 + zs)
        vals = []
        for k in range(int(ds["sky_fibers"].size)):
            _, _, sn_k, _ = linefit(
                w, ds[f"{cam}_flux"][k].astype(np.float64), ds[f"{cam}_ivar"][k].astype(np.float64),
                cen, sv, is_oii,
            )
            if sn_k is not None:
                vals.append(sn_k)
        arr = np.asarray(vals, dtype=np.float64)
        med_s = float(np.median(arr))
        mad = 1.4826 * float(np.median(np.abs(arr - med_s)))
        desi_sky_snrs[key] = arr
        desi_sky_ctrl[key] = {
            "n_usable": int(arr.size),
            "median_snr_raw": med_s, "median_snr": _r(med_s, 3),
            "mad_sigma_raw": mad, "mad_sigma": _r(mad, 3),
            "max_snr_raw": float(np.max(arr)), "max_snr": _r(float(np.max(arr)), 2),
            "min_snr_raw": float(np.min(arr)), "min_snr": _r(float(np.min(arr)), 2),
        }

    # 6b. DESI 100 matched local comparison galaxies (BOTH FastSpecFit-subtracted AND direct-local matched methods!)
    desi_gal_ctrl = {}
    desi_gal_snrs = {}
    emp_scaled_snr = {}
    for key, sname, lkey, l0, zs, sv, is_oii, cam in (
        ("A_OII", "A", "OII", 3728.48, z_a, sv_a, True, "r"),
        ("A_Hbeta", "A", "Hbeta", 4862.683, z_a, sv_a, False, "z"),
        ("A_OIII5007", "A", "OIII5007", 5008.24, z_a, sv_a, False, "z"),
        ("B_OII", "B", "OII", 3728.48, z_b, sv_b, True, "r"),
        ("B_Hbeta", "B", "Hbeta", 4862.683, z_b, sv_b, False, "z"),
        ("B_OIII5007", "B", "OIII5007", 5008.24, z_b, sv_b, False, "z"),
    ):
        w = dg[f"{cam}_wave"].astype(np.float64)
        cen = l0 * (1.0 + zs)
        vals_fs = []
        vals_dir = []
        for k in range(int(dg["targetids"].size)):
            iv_k = dg[f"{cam}_ivar"][k].astype(np.float64) * (dg[f"{cam}_mask"][k] == 0)
            flx_k = dg[f"{cam}_flux"][k].astype(np.float64)
            y_k = flx_k - dg[f"{cam}_fscont"][k].astype(np.float64)
            _, _, sn_k, _ = linefit(w, y_k, iv_k, cen, sv, is_oii)
            if sn_k is not None:
                vals_fs.append(sn_k)
            _, _, sn_d, _ = linefit(w, flx_k, iv_k, cen, sv, is_oii)
            if sn_d is not None:
                vals_dir.append(sn_d)
        arr = np.asarray(vals_fs, dtype=np.float64)
        arr_d = np.asarray(vals_dir, dtype=np.float64)
        med = float(np.median(arr))
        mad = 1.4826 * float(np.median(np.abs(arr - med)))
        mad_dir = 1.4826 * float(np.median(np.abs(arr_d - float(np.median(arr_d)))))
        std = float(np.std(arr, ddof=1))
        clip_m = np.abs(arr - med) <= 3.5 * max(mad, 0.5)
        clip_std = float(np.std(arr[clip_m], ddof=1)) if int(np.sum(clip_m)) >= 10 else std
        scale_mad = max(1.0, mad)
        scale_mad_dir = max(1.0, mad_dir)

        formal_sn = desi_coadd_lines[sname][lkey]["redrock_sub"]["snr_raw"]
        fs_sn = desi_coadd_lines[sname][lkey]["fastspec_sub"]["snr_raw"]
        dir_sn = desi_coadd_lines[sname][lkey]["direct_local"]["snr_raw"]

        sn_mad_scaled = (formal_sn / scale_mad) if formal_sn is not None else None
        sn_fs_matched = (fs_sn / scale_mad) if fs_sn is not None else None
        sn_dir_matched = (dir_sn / scale_mad_dir) if dir_sn is not None else None
        sn_clip_scaled = (formal_sn / max(1.0, clip_std)) if formal_sn is not None else None

        desi_gal_snrs[key] = arr
        desi_gal_ctrl[key] = {
            "n_usable": int(arr.size),
            "median_snr_raw": med, "median_snr": _r(med, 3),
            "mad_sigma_raw": mad, "mad_sigma": _r(mad, 3),
            "direct_mad_sigma_raw": mad_dir, "direct_mad_sigma": _r(mad_dir, 3),
            "clipped_std_raw": clip_std, "clipped_std": _r(clip_std, 3),
            "unclipped_std_raw": std, "unclipped_std": _r(std, 3),
            "max_snr_raw": float(np.max(arr)), "max_snr": _r(float(np.max(arr)), 2),
            "min_snr_raw": float(np.min(arr)), "min_snr": _r(float(np.min(arr)), 2),
        }
        emp_scaled_snr[key] = {
            "formal_snr_raw": formal_sn, "formal_snr": _r(formal_sn, 2),
            "mad_scale_factor_raw": scale_mad, "mad_scale_factor": _r(scale_mad, 3),
            "snr_mad_scaled_raw": sn_mad_scaled, "snr_mad_scaled": _r(sn_mad_scaled, 2),
            "snr_fs_over_fs_mad_raw": sn_fs_matched, "snr_fs_over_fs_mad": _r(sn_fs_matched, 2),
            "snr_direct_over_direct_mad_raw": sn_dir_matched, "snr_direct_over_direct_mad": _r(sn_dir_matched, 2),
            "snr_clipped_std_scaled_raw": sn_clip_scaled, "snr_clipped_std_scaled": _r(sn_clip_scaled, 2),
        }

    # 6c. SDSS Plate 9358 sky fibers & comparison galaxies at A & B [O III] 5007
    pw_z = sd["pl_z_wave"].astype(np.float64)
    pdlam_z = np.gradient(pw_z)
    sdss_ctrl = {}
    sdss_ctrl_snrs = {}
    for key, zs, sv in (("A_OIII5007", z_a, sv_a), ("B_OIII5007", z_b, sv_b)):
        cen = 5008.24 * (1.0 + zs)
        sky_v = []
        for k in range(int(sd["sky_fiberids"].size)):
            iv_k = sd["sky_z_ivar"][k].astype(np.float64) * (sd["sky_z_mask"][k] == 0)
            wd_k = sd["sky_z_wdisp"][k].astype(np.float64)
            near = (np.abs(pw_z - cen) < 24.0) & (iv_k > 0.0) & (wd_k > 0.0)
            si = float(np.median(wd_k[near] * pdlam_z[near])) if np.any(near) else 1.47
            _, _, sn_k, _ = linefit(pw_z, sd["sky_z_flux"][k].astype(np.float64), iv_k, cen, sv, False, sigma_inst_A=si)
            if sn_k is not None:
                sky_v.append(sn_k)
        gal_v = []
        for k in range(int(sd["gal_fiberids"].size)):
            iv_k = sd["gal_z_ivar"][k].astype(np.float64) * (sd["gal_z_mask"][k] == 0)
            wd_k = sd["gal_z_wdisp"][k].astype(np.float64)
            near = (np.abs(pw_z - cen) < 24.0) & (iv_k > 0.0) & (wd_k > 0.0)
            si = float(np.median(wd_k[near] * pdlam_z[near])) if np.any(near) else 1.47
            y_k = sd["gal_z_flux"][k].astype(np.float64) - sd["gal_z_model"][k].astype(np.float64)
            _, _, sn_k, _ = linefit(pw_z, y_k, iv_k, cen, sv, False, sigma_inst_A=si)
            if sn_k is not None:
                gal_v.append(sn_k)
        s_arr = np.asarray(sky_v, dtype=np.float64)
        g_arr = np.asarray(gal_v, dtype=np.float64)
        sdss_ctrl_snrs[f"sky_{key}"] = s_arr
        sdss_ctrl_snrs[f"gal_{key}"] = g_arr
        s_mad = 1.4826 * float(np.median(np.abs(s_arr - np.median(s_arr))))
        g_mad = 1.4826 * float(np.median(np.abs(g_arr - np.median(g_arr))))
        sdss_ctrl[key] = {
            "sky_n_usable": int(s_arr.size),
            "sky_max_snr_raw": float(np.max(s_arr)), "sky_max_snr": _r(float(np.max(s_arr)), 2),
            "sky_mad_sigma_raw": s_mad, "sky_mad_sigma": _r(s_mad, 3),
            "gal_n_usable": int(g_arr.size),
            "gal_max_snr_raw": float(np.max(g_arr)), "gal_max_snr": _r(float(np.max(g_arr)), 2),
            "gal_mad_sigma_raw": g_mad, "gal_mad_sigma": _r(g_mad, 3),
        }

    # 6d. Common redshift-shift null controls (212 valid shifts across |k|=5..110; 200 excluding cross-plane alias)
    dz_grid = [round(k * 0.001, 4) for k in range(-110, 111) if abs(k) >= 5]
    sh_valid = 0
    sh_valid_no_cross = 0
    sh_hit_both = 0
    sh_hit_a = 0
    sh_hit_b = 0
    sh_hit_b_no_cross = 0
    sh_min5007 = []
    for dz in dz_grid:
        za_s = z_a + dz
        zb_s = z_b + dz
        if 5008.24 * (1.0 + zb_s) > 9750.0 or 3728.48 * (1.0 + za_s) < 3700.0:
            continue
        ao = linefit(sw, y_rr, siv, 3728.48 * (1.0 + za_s), sv_a, True)[2]
        ah = linefit(sw, y_rr, siv, 4862.683 * (1.0 + za_s), sv_a, False)[2]
        a5 = linefit(sw, y_rr, siv, 5008.24 * (1.0 + za_s), sv_a, False)[2]
        bo = linefit(sw, y_rr, siv, 3728.48 * (1.0 + zb_s), sv_b, True)[2]
        bh = linefit(sw, y_rr, siv, 4862.683 * (1.0 + zb_s), sv_b, False)[2]
        b5 = linefit(sw, y_rr, siv, 5008.24 * (1.0 + zb_s), sv_b, False)[2]
        if any(v is None for v in (ao, ah, a5, bo, bh, b5)):
            continue
        sh_valid += 1
        cross_alias = (abs(za_s - z_b) < 0.003) or (abs(zb_s - z_a) < 0.003)
        if not cross_alias:
            sh_valid_no_cross += 1
        pa = (ao >= 3.0) and (ah >= 3.0) and (a5 >= 5.0)
        pb = (bo >= 3.0) and (bh >= 3.0) and (b5 >= 5.0)
        if pa:
            sh_hit_a += 1
        if pb:
            sh_hit_b += 1
            if not cross_alias:
                sh_hit_b_no_cross += 1
        if pa and pb:
            sh_hit_both += 1
        sh_min5007.append(min(a5, b5))

    sh_min_arr = np.asarray(sh_min5007, dtype=np.float64)
    shifted_z_ctrl = {
        "n_valid_shifts": int(sh_valid),
        "n_valid_shifts_excl_cross_plane_alias": int(sh_valid_no_cross),
        "n_reproducing_both_3line_patterns": int(sh_hit_both),
        "n_reproducing_system_a_pattern": int(sh_hit_a),
        "n_reproducing_system_b_pattern_all": int(sh_hit_b),
        "n_reproducing_system_b_pattern_excl_cross_alias": int(sh_hit_b_no_cross),
        "max_joint_min_oiii5007_snr_raw": float(np.max(sh_min_arr)),
        "max_joint_min_oiii5007_snr": _r(float(np.max(sh_min_arr)), 2),
        "note": "Fixed-position comparison across 212 valid shifts (200 excluding cross-plane alias near dz=-0.026); does not constitute a calibrated survey-wide false-alarm rate.",
    }

    # 6e. Exploratory single-window rival-identification audit on 8995.21 A (R1 Section 4)
    cen_a50 = 5008.24 * (1.0 + z_a)
    cen_b50 = 5008.24 * (1.0 + z_b)
    _, _, _, _, chi2_a50, dof_a50 = linefit_with_chi2(sw, y_rr, siv, cen_a50, sv_a, oii=False)
    _, _, _, _, chi2_b50, dof_b50 = linefit_with_chi2(sw, y_rr, siv, cen_b50, sv_b, oii=False)
    # Fixed +/-24 A B window exploratory scan for [O II] doublet (z ~ 1.412) vs single Gaussian
    use_bwin = (np.abs(sw - cen_b50) < 24.0) & (siv > 0.0) & np.isfinite(y_rr)
    xw_b = sw[use_bwin].astype(np.float64)
    yw_b = y_rr[use_bwin].astype(np.float64)
    Ww_b = siv[use_bwin].astype(np.float64)
    best_dbl = {"chi2": 1e18}
    best_sgl = {"chi2": 1e18}
    for dlam in np.linspace(-4.0, 4.0, 81):
        c_try = cen_b50 + float(dlam)
        for sv_try in range(0, 161, 10):
            sig = math.sqrt(1.0 + (c_try * sv_try / C_KMS) ** 2)
            g_s = np.exp(-0.5 * ((xw_b - c_try) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)
            A_s = np.column_stack([g_s, np.ones(xw_b.size), (xw_b - cen_b50) / 24.0])
            b_s = np.linalg.pinv(A_s.T @ (Ww_b[:, None] * A_s)) @ (A_s.T @ (Ww_b * yw_b))
            c2_s = float(np.sum(Ww_b * (yw_b - A_s @ b_s) ** 2))
            if c2_s < best_sgl["chi2"]:
                best_sgl = {"chi2": c2_s, "center_A": c_try, "sigma_v_kms": float(sv_try)}
            g_bl = np.exp(-0.5 * ((xw_b - c_try * (3727.092 / 3728.48)) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)
            g_rd = np.exp(-0.5 * ((xw_b - c_try * (3729.875 / 3728.48)) / sig) ** 2) / (math.sqrt(2.0 * math.pi) * sig)
            for rat in (0.5, 1.0, 1.5):
                g_d = (g_bl + rat * g_rd) / (1.0 + rat)
                A_d = np.column_stack([g_d, np.ones(xw_b.size), (xw_b - cen_b50) / 24.0])
                b_d = np.linalg.pinv(A_d.T @ (Ww_b[:, None] * A_d)) @ (A_d.T @ (Ww_b * yw_b))
                c2_d = float(np.sum(Ww_b * (yw_b - A_d @ b_d) ** 2))
                if c2_d < best_dbl["chi2"]:
                    best_dbl = {
                        "chi2": c2_d, "center_A": c_try, "z_oii": c_try / 3728.48 - 1.0,
                        "sigma_v_kms": float(sv_try), "red_over_blue_ratio": float(rat),
                        "blue_A": c_try * (3727.092 / 3728.48), "red_A": c_try * (3729.875 / 3728.48),
                    }
    # Consistent joint 2-component (blue + red + linear bg in fixed 8995 +/- 24 A window) estimator across coadd, Feb, Mar
    sig_r = math.sqrt(1.0 + (best_dbl["center_A"] * best_dbl["sigma_v_kms"] / C_KMS) ** 2)

    def _fit_joint_oii_two_comp(w_in, y_in, iv_in):
        m_w = (np.abs(w_in - cen_b50) < 24.0) & (iv_in > 0.0) & np.isfinite(y_in) & np.isfinite(iv_in)
        xw = w_in[m_w].astype(np.float64)
        yw = y_in[m_w].astype(np.float64)
        Ww = iv_in[m_w].astype(np.float64)
        g_bl = np.exp(-0.5 * ((xw - best_dbl["blue_A"]) / sig_r) ** 2) / (math.sqrt(2.0 * math.pi) * sig_r)
        g_rd = np.exp(-0.5 * ((xw - best_dbl["red_A"]) / sig_r) ** 2) / (math.sqrt(2.0 * math.pi) * sig_r)
        A_2 = np.column_stack([g_bl, g_rd, np.ones(xw.size), (xw - cen_b50) / 24.0])
        cov_2 = np.linalg.pinv(A_2.T @ (Ww[:, None] * A_2))
        b_2 = cov_2 @ (A_2.T @ (Ww * yw))
        return float(b_2[0] / math.sqrt(float(cov_2[0, 0]))), float(b_2[1] / math.sqrt(float(cov_2[1, 1])))

    blue_sn_coadd, red_sn_coadd = _fit_joint_oii_two_comp(sw, y_rr, siv)
    w_zf, f_zf, iv_zf = _coadd_subset(feb_idx, "z", sub_mod=True)
    w_zm, f_zm, iv_zm = _coadd_subset(mar_idx, "z", sub_mod=True)
    feb_bl_sn, _ = _fit_joint_oii_two_comp(w_zf, f_zf, iv_zf)
    mar_bl_sn, _ = _fit_joint_oii_two_comp(w_zm, f_zm, iv_zm)
    # Hbeta rival at z_hb = 8995.21 / 4862.683 - 1
    z_hb_riv = cen_b50 / 4862.683 - 1.0
    _, _, hb_riv_oii_sn, _ = linefit(sw, y_rr, siv, 3728.48 * (1.0 + z_hb_riv), sv_b, oii=True)
    _, _, hb_riv_5007_sn, _ = linefit(sw, y_rr, siv, 5008.24 * (1.0 + z_hb_riv), sv_b, oii=False)
    rival_8995 = {
        "a5007_frozen_chi2": _r(chi2_a50, 2),
        "a5007_dof": int(dof_a50),
        "b5007_frozen_chi2": _r(chi2_b50, 2),
        "b5007_dof": int(dof_b50),
        "b_free_single_gaussian_chi2": _r(best_sgl["chi2"], 2),
        "exploratory_oii_doublet_z": _r(best_dbl["z_oii"], 6),
        "exploratory_oii_doublet_center_A": _r(best_dbl["center_A"], 3),
        "exploratory_oii_doublet_sigma_v_kms": _r(best_dbl["sigma_v_kms"], 1),
        "exploratory_oii_doublet_ratio": _r(best_dbl["red_over_blue_ratio"], 2),
        "exploratory_oii_doublet_chi2": _r(best_dbl["chi2"], 2),
        "exploratory_oii_blue_component_snr": _r(blue_sn_coadd, 2),
        "exploratory_oii_red_component_snr": _r(red_sn_coadd, 2),
        "exploratory_oii_blue_feb_snr": _r(feb_bl_sn, 2),
        "exploratory_oii_blue_mar_snr": _r(mar_bl_sn, 2),
        "exploratory_oii_blue_model_note": f"Joint 2-component (blue + red + linear continuum in fixed {cen_b50:.2f} +/- 24 A window) applied uniformly across coadd, Feb, and Mar subsets.",
        "hbeta_rival_z": _r(z_hb_riv, 5),
        "hbeta_rival_predicted_oii_snr": _r(hb_riv_oii_sn, 2),
        "hbeta_rival_predicted_5007_snr": _r(hb_riv_5007_sn, 2),
        "caveat": (
            f"Exploratory local chi2 scan on observed {cen_b50:.1f} A window without trials correction; "
            f"demonstrates {cen_b50:.1f} A alone does not uniquely identify [O III] 5007 and motivates "
            f"spatially resolved spectroscopy covering {int(math.floor(cen_b50 - 7.0))}-{int(math.ceil(cen_b50 + 1.8))} A and companion lines."
        ),
    }

    # 7. Imaging FWHMs, Legacy residuals, SIS Einstein radii & DSPL benchmarks
    img_meas = {
        "legacy_g": measure_imaging_fwhm_and_resid(im["ls_dr10_img"][0], im["ls_dr10_res"][0]),
        "legacy_r": measure_imaging_fwhm_and_resid(im["ls_dr10_img"][1], im["ls_dr10_res"][1]),
        "legacy_z": measure_imaging_fwhm_and_resid(im["ls_dr10_img"][2], im["ls_dr10_res"][2]),
        "sdss_i": measure_imaging_fwhm_and_resid(im["sdss_img"][2], None),
    }

    sigv_sis = float(fs["vdisp_kms"])
    eff_a, th_a = sis_lensing_efficiency_and_theta(z_fg, z_a, sigv_sis)
    eff_b, th_b = sis_lensing_efficiency_and_theta(z_fg, z_b, sigv_sis)
    beta_j0814 = eff_b / eff_a
    dtheta_as = th_b - th_a

    benchmarks = []
    for bm in meta["literature_dspl_benchmarks"]:
        e1, _ = sis_lensing_efficiency_and_theta(bm["z_l"], bm["z_s1"], 250.0)
        e2, _ = sis_lensing_efficiency_and_theta(bm["z_l"], bm["z_s2"], 250.0)
        benchmarks.append({
            "name": bm["name"],
            "ref": bm["ref"],
            "z_l": float(bm["z_l"]),
            "z_s1": float(bm["z_s1"]),
            "z_s2": float(bm["z_s2"]),
            "z_s3": float(bm["z_s3"]) if bm["z_s3"] is not None else None,
            "delta_z_s12": _r(float(bm["z_s2"]) - float(bm["z_s1"]), 5),
            "n_confirmed_planes": int(bm["n_confirmed_planes"]),
            "efficiency_ratio_raw": float(e2 / e1),
            "efficiency_ratio": _r(e2 / e1, 3),
        })

    lensing_geom = {
        "cosmology": {"H0_kms_Mpc": H0_KMS_MPC, "Omega_m": OM_MATTER, "Omega_L": OL_LAMBDA},
        "vdisp_used_kms": sigv_sis,
        "eff_A_raw": eff_a, "eff_A": _r(eff_a, 5),
        "theta_E_A_arcsec_raw": th_a, "theta_E_A_arcsec": _r(th_a, 4),
        "eff_B_raw": eff_b, "eff_B": _r(eff_b, 5),
        "theta_E_B_arcsec_raw": th_b, "theta_E_B_arcsec": _r(th_b, 4),
        "delta_theta_E_arcsec_raw": dtheta_as, "delta_theta_E_arcsec": _r(dtheta_as, 4),
        "delta_theta_E_legacy_px": _r(dtheta_as / 0.262, 2),
        "efficiency_ratio_B_over_A_raw": float(beta_j0814),
        "efficiency_ratio_B_over_A": _r(beta_j0814, 3),
        "delta_z_bg_raw": float(z_b - z_a),
        "delta_z_bg": _r(z_b - z_a, 5),
        "resolved_in_legacy_or_sdss": False,
        "high_res_space_imaging_verified": bool(gv0_eval["verified_high_res_space_image"]),
        "lensing_evidence_grade": "E1",
        "benchmark_beaten": None,
        "literature_benchmarks": benchmarks,
    }

    # 8. Repaired Scientific Decision Rules (G1-G7, closing R1 Sec. 7 & 9.1 counterfactuals!)
    a_oii_rr = desi_coadd_lines["A"]["OII"]["redrock_sub"]["snr_raw"]
    a_hb_rr = desi_coadd_lines["A"]["Hbeta"]["redrock_sub"]["snr_raw"]
    a_50_rr = desi_coadd_lines["A"]["OIII5007"]["redrock_sub"]["snr_raw"]
    a_50_di = desi_coadd_lines["A"]["OIII5007"]["direct_local"]["snr_raw"]
    b_oii_rr = desi_coadd_lines["B"]["OII"]["redrock_sub"]["snr_raw"]
    b_hb_rr = desi_coadd_lines["B"]["Hbeta"]["redrock_sub"]["snr_raw"]
    b_hb_fs = desi_coadd_lines["B"]["Hbeta"]["fastspec_sub"]["snr_raw"]
    b_hb_di = desi_coadd_lines["B"]["Hbeta"]["direct_local"]["snr_raw"]
    b_50_rr = desi_coadd_lines["B"]["OIII5007"]["redrock_sub"]["snr_raw"]
    b_50_di = desi_coadd_lines["B"]["OIII5007"]["direct_local"]["snr_raw"]
    sdss_b50 = sdss_lines["B"]["OIII5007"]["snr_raw"]

    dual_5007_any_method = bool(
        ((a_50_rr is not None and a_50_rr >= 5.0) or (a_50_di is not None and a_50_di >= 5.0))
        and ((b_50_rr is not None and b_50_rr >= 5.0) or (b_50_di is not None and b_50_di >= 5.0))
    )
    dual_5007_method_agree = bool(
        a_50_rr is not None and a_50_rr >= 5.0
        and b_50_rr is not None and b_50_rr >= 5.0
        and a_50_di is not None and a_50_di >= 5.0
        and b_50_di is not None and b_50_di >= 5.0
    )
    dv_sep_ok = bool(dv_ab_kms >= 3000.0)
    a_multiline_ok = bool(a_oii_rr is not None and a_oii_rr >= 3.0 and a_hb_rr is not None and a_hb_rr >= 3.0)
    b_companion_ok = bool((b_oii_rr is not None and b_oii_rr >= 3.0) or (b_hb_rr is not None and b_hb_rr >= 3.0))
    uncontam_doublet_ok = bool(doublet_checks["A"]["veto_passed"] and doublet_checks["B"]["veto_passed"])

    g1 = bool(
        dm["rr_zwarn"] == 0
        and dm["coadd_fiberstatus"] == 0
        and float(dm["rr_deltachi2"]) >= 500.0
        and sm_meta["zwarning"] == 0
        and dz_fg_inst < 0.001
        and dn4000_raw is not None and dn4000_raw >= 1.4
        and fg_abs["CaII_H"]["snr_raw"] is not None and fg_abs["CaII_H"]["snr_raw"] <= -3.0
    )
    g2 = bool(dual_5007_method_agree and dv_sep_ok and a_multiline_ok and b_companion_ok and uncontam_doublet_ok)
    min_loo_a = float(min(loo_a5007))
    min_loo_b = float(min(loo_b5007))
    g3 = bool(
        n_nights_both_ge2 == 5
        and temporal_splits["february"]["A_OIII5007_snr_raw"] >= 4.0
        and temporal_splits["march"]["A_OIII5007_snr_raw"] >= 4.0
        and temporal_splits["february"]["B_OIII5007_snr_raw"] >= 4.0
        and temporal_splits["march"]["B_OIII5007_snr_raw"] >= 4.0
        and min_loo_a >= 5.0
        and min_loo_b >= 5.0
        and n_b5007_pos_exp >= 12
    )
    g4 = bool(sdss_b50 is not None and sdss_b50 >= 3.0)
    g5 = bool(
        a_50_rr is not None and a_50_rr > desi_sky_ctrl["A_OIII5007"]["max_snr_raw"]
        and b_50_rr is not None and b_50_rr > desi_sky_ctrl["B_OIII5007"]["max_snr_raw"]
        and sdss_b50 is not None and sdss_b50 > sdss_ctrl["B_OIII5007"]["sky_max_snr_raw"]
        and adj_audit["fiber_747_status_unique"] == [0]
        and abs(adj_audit["fiber_747_sky_lines"]["A_OIII5007"]["snr_raw"]) < 2.5
        and abs(adj_audit["fiber_747_sky_lines"]["B_OIII5007"]["snr_raw"]) < 2.5
    )
    g6 = bool(
        a_50_rr is not None and a_50_rr > desi_gal_ctrl["A_OIII5007"]["max_snr_raw"]
        and b_50_rr is not None and b_50_rr > desi_gal_ctrl["B_OIII5007"]["max_snr_raw"]
        and sdss_b50 is not None and sdss_b50 > sdss_ctrl["B_OIII5007"]["gal_max_snr_raw"]
        and emp_scaled_snr["A_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
        and emp_scaled_snr["B_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
        and sh_hit_both == 0
    )
    g7 = bool(
        lensing_geom["lensing_evidence_grade"] == "E1"
        and lensing_geom["benchmark_beaten"] is None
        and (not lensing_geom["resolved_in_legacy_or_sdss"])
        and (not lensing_geom["high_res_space_imaging_verified"])
        and gv0_eval["receipts_valid"]
        and gv0_eval["total_prior_art_hits"] == 0
    )

    sys_a_3line_emp = bool(
        emp_scaled_snr["A_OII"]["snr_mad_scaled_raw"] >= 3.0
        and emp_scaled_snr["A_Hbeta"]["snr_mad_scaled_raw"] >= 3.0
        and emp_scaled_snr["A_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
    )
    sys_b_3line_emp = bool(
        emp_scaled_snr["B_OII"]["snr_mad_scaled_raw"] >= 3.0
        and emp_scaled_snr["B_Hbeta"]["snr_mad_scaled_raw"] >= 3.0
        and emp_scaled_snr["B_OIII5007"]["snr_mad_scaled_raw"] >= 5.0
    )
    sys_b_3line_conservative_pass = bool(
        sys_b_3line_emp
        and b_hb_fs is not None and b_hb_fs >= 3.0
        and b_hb_di is not None and b_hb_di >= 3.0
    )

    gates = {
        "G1_foreground_dual_instrument_confirmed": g1,
        "G2_dual_background_oiii5007_and_sep": g2,
        "G3_multi_night_and_loo_persistence": g3,
        "G4_independent_sdss_confirmation": g4,
        "G5_matched_sky_and_adjacent_fiber_clean": g5,
        "G6_empirical_galaxy_and_shifted_z_controls": g6,
        "G7_honest_lensing_and_caveats_disclosed": g7,
    }
    n_passed = sum(1 for v in gates.values() if v)
    n_total = len(gates)

    ic, eg, dt, vcode = derive_scale_v1_decision(
        dual_5007_any_method, dual_5007_method_agree, dv_sep_ok,
        a_multiline_ok, b_companion_ok, uncontam_doublet_ok,
        g1, g2, g3, g4, g5, g6, g7,
    )
    classification = f"{ic} \u00b7 {eg} \u00b7 [{dt}]"

    claim = build_canonical_claim(
        vcode, z_fg, z_a, z_b, dv_ab_kms,
        a_50_rr if a_50_rr is not None else 0.0,
        b_50_rr if b_50_rr is not None else 0.0,
        sdss_b50 if sdss_b50 is not None else 0.0,
        n_nights_both_ge2, n_b5007_pos_exp, 14,
        sys_b_3line_conservative_pass, gv0_eval,
        th_a, th_b, flux_ratio_sdss_desi,
        dual_5007_method_agree=dual_5007_method_agree, dv_sep_ok=dv_sep_ok,
        a_multiline_ok=a_multiline_ok, b_companion_ok=b_companion_ok,
        uncontam_doublet_ok=uncontam_doublet_ok, g3=g3, g4=g4,
        high_res_space_img=lensing_geom["high_res_space_imaging_verified"],
    )

    summary = {
        "z_fg_desi": _r(z_fg, 6),
        "z_fg_sdss": _r(z_fg_sdss, 6),
        "z_bg1_a": _r(z_a, 6),
        "z_bg2_b": _r(z_b, 6),
        "delta_v_ab_kms_raw": dv_ab_kms,
        "delta_v_ab_kms": _r(dv_ab_kms, 2),
        "desi_a_oiii5007_snr": _r(a_50_rr, 2),
        "desi_b_oiii5007_snr": _r(b_50_rr, 2),
        "desi_a_oii_snr": _r(a_oii_rr, 2),
        "desi_b_oii_snr": _r(b_oii_rr, 2),
        "desi_a_hbeta_snr": _r(a_hb_rr, 2),
        "desi_b_hbeta_snr": _r(b_hb_rr, 2),
        "desi_b_hbeta_direct_snr": _r(b_hb_di, 2),
        "sdss_b_oiii5007_snr": _r(sdss_b50, 2),
        "sdss_over_desi_b5007_flux_ratio_raw": flux_ratio_sdss_desi,
        "sdss_over_desi_b5007_flux_ratio": _r(flux_ratio_sdss_desi, 2),
        "sdss_minus_desi_b5007_sigma_raw": flux_diff_sigma,
        "sdss_minus_desi_b5007_sigma": _r(flux_diff_sigma, 2),
        "n_desi_exposures": 14,
        "n_desi_nights": 5,
        "n_nights_both_oiii5007_ge_2sig": int(n_nights_both_ge2),
        "n_exposures_a5007_positive": int(n_a5007_pos_exp),
        "n_exposures_b5007_positive": int(n_b5007_pos_exp),
        "loo_min_a5007_snr_raw": min_loo_a,
        "loo_min_a5007_snr": _r(min_loo_a, 2),
        "loo_min_b5007_snr_raw": min_loo_b,
        "loo_min_b5007_snr": _r(min_loo_b, 2),
        "system_a_passes_3line_empirical_mad": sys_a_3line_emp,
        "system_b_passes_3line_empirical_mad": sys_b_3line_emp,
        "system_b_passes_3line_conservative_cut": sys_b_3line_conservative_pass,
        "system_b_has_companion_ge_3sig": b_companion_ok,
        "n_desi_sky_fibers": int(desi_sky_ctrl["B_OIII5007"]["n_usable"]),
        "n_desi_local_galaxies": int(desi_gal_ctrl["B_OIII5007"]["n_usable"]),
        "n_sdss_sky_fibers": int(sdss_ctrl["B_OIII5007"]["sky_n_usable"]),
        "n_sdss_galaxies": int(sdss_ctrl["B_OIII5007"]["gal_n_usable"]),
        "n_shifted_z_controls": int(sh_valid),
        "n_shifted_z_both_hits": int(sh_hit_both),
        "theta_E_A_arcsec": lensing_geom["theta_E_A_arcsec"],
        "theta_E_B_arcsec": lensing_geom["theta_E_B_arcsec"],
        "lensing_evidence_grade": "E1",
        "gate_v0_total_prior_art_hits": int(gv0_eval["total_prior_art_hits"]),
        "gate_v0_failed_or_incomplete_checks": int(gv0_eval["total_failed_or_incomplete_checks"]),
        "gate_v0_cds_refresh_required": bool(gv0_eval["cds_refresh_required"]),
        "gate_v0_ads_refresh_required": bool(gv0_eval["ads_refresh_required"]),
        "benchmark_beaten": None,
    }

    metrics = {
        "schema_version": SCHEMA_VERSION,
        "bundle_revision": BUNDLE_REVISION,
        "target": {
            "wisea_name": meta["target_wisea"],
            "short_name": meta["short_name"],
            "desi_targetid": meta["desi_targetid"],
            "ra_deg": float(meta["ra_deg"]),
            "dec_deg": float(meta["dec_deg"]),
            "sdss_plate_mjd_fiber": f"{sm_meta['plate']}-{sm_meta['mjd']}-{sm_meta['fiberid']:04d}",
        },
        "fit_widths_kms": {"A": float(sv_a), "B": float(sv_b)},
        "foreground": foreground_out,
        "desi_coadd_lines": desi_coadd_lines,
        "oiii_doublet_checks": doublet_checks,
        "desi_14exp_cframes": {
            "combined": cframe_combined,
            "per_night": per_night,
            "temporal_splits": temporal_splits,
            "per_exposure": per_exposure,
            "loo_a5007_min_snr_raw": min_loo_a,
            "loo_a5007_min_snr": _r(min_loo_a, 2),
            "loo_b5007_min_snr_raw": min_loo_b,
            "loo_b5007_min_snr": _r(min_loo_b, 2),
        },
        "adjacent_fiber_audit": adj_audit,
        "sdss_eboss_lines": sdss_lines,
        "sdss_vs_desi_b5007_flux": {
            "sdss_flux_raw": b50_sdss["flux_raw"],
            "sdss_err_raw": b50_sdss["err_raw"],
            "desi_flux_raw": b50_desi["flux_raw"],
            "desi_err_raw": b50_desi["err_raw"],
            "ratio_sdss_over_desi_raw": flux_ratio_sdss_desi,
            "ratio_sdss_over_desi": _r(flux_ratio_sdss_desi, 2),
            "difference_sigma_raw": flux_diff_sigma,
            "difference_sigma": _r(flux_diff_sigma, 2),
        },
        "controls": {
            "desi_sky_fibers": desi_sky_ctrl,
            "desi_local_galaxies": desi_gal_ctrl,
            "empirical_scaled_snr": emp_scaled_snr,
            "sdss_plate_9358": sdss_ctrl,
            "shifted_redshift_grid": shifted_z_ctrl,
        },
        "rival_identification_8995A": rival_8995,
        "imaging": img_meas,
        "lensing_geometry": lensing_geom,
        "gate_v0_summary": gv0_eval,
        "scale_v1_gates": gates,
        "n_gates_passed": int(n_passed),
        "n_gates_total": int(n_total),
        "summary": summary,
    }

    verdict = {
        "schema_version": SCHEMA_VERSION,
        "bundle_revision": BUNDLE_REVISION,
        "candidate_id": f"{meta['target_wisea']} / DESI {meta['desi_targetid']}",
        "ra_deg": float(meta["ra_deg"]),
        "dec_deg": float(meta["dec_deg"]),
        "impact_class": ic,
        "evidence_grade": eg,
        "domain_tag": dt,
        "classification": classification,
        "verdict_code": vcode,
        "lensing_evidence_grade": "E1",
        "benchmark_beaten": None,
        "gates": gates,
        "n_gates_passed": int(n_passed),
        "n_gates_total": int(n_total),
        "falsifiable_claim": claim,
        "upgrade_to_E3": build_upgrade_to_e3(
            flux_ratio_sdss_desi, gv0_eval, z_a, z_b,
            high_res_space_img=lensing_geom["high_res_space_imaging_verified"],
        ),
        "published_or_pushed": False,
    }

    plot_ctx = {
        "sw": sw, "sf": sf, "smod": smod, "siv": siv, "y_rr": y_rr,
        "tw": tw, "tf": tf, "tmod": tmod, "tiv": tiv,
        "z_fg": z_fg, "z_a": z_a, "sv_a": sv_a, "z_b": z_b, "sv_b": sv_b,
        "desi_sky_snrs": desi_sky_snrs, "desi_gal_snrs": desi_gal_snrs,
        "sdss_ctrl_snrs": sdss_ctrl_snrs, "sh_min_arr": sh_min_arr,
        "ls_img": im["ls_dr10_img"].astype(np.float64),
        "ls_res": im["ls_dr10_res"].astype(np.float64),
        "sdss_i": im["sdss_img"][2].astype(np.float64),
        "im_meta": im_meta,
        "target_ra": float(meta["ra_deg"]),
        "target_dec": float(meta["dec_deg"]),
        "sdss_plug_ra": float(sm_meta["plug_ra"]),
        "sdss_plug_dec": float(sm_meta["plug_dec"]),
    }
    for _npz in (dc, dg, ds, cf, sd, im):
        _npz.close()
    del dc, dg, ds, cf, sd, im
    gc.collect()
    return metrics, verdict, plot_ctx


def write_line_measurements_csv(metrics, csv_path):
    cols = [
        "system", "transition", "obs_A", "desi_rr_flux", "desi_rr_err", "desi_rr_snr",
        "desi_fs_snr", "desi_direct_snr", "desi_emp_mad_snr", "cframe_14exp_snr",
        "sdss_flux", "sdss_err", "sdss_snr",
    ]
    rows = []
    for sname in ("A", "B"):
        for lkey, llabel, _, _, _ in REST_LINES:
            d = metrics["desi_coadd_lines"][sname][lkey]
            cf_d = metrics["desi_14exp_cframes"]["combined"]["redrock_sub"][sname][lkey]
            sd_d = metrics["sdss_eboss_lines"][sname][lkey]
            ekey = f"{sname}_{lkey}"
            emp_d = metrics["controls"]["empirical_scaled_snr"].get(ekey)
            rows.append({
                "system": sname,
                "transition": lkey,
                "obs_A": f"{d['obs_A']:.2f}",
                "desi_rr_flux": f"{d['redrock_sub']['flux']:.3f}" if d["redrock_sub"]["flux"] is not None else "",
                "desi_rr_err": f"{d['redrock_sub']['err']:.3f}" if d["redrock_sub"]["err"] is not None else "",
                "desi_rr_snr": f"{d['redrock_sub']['snr']:.2f}" if d["redrock_sub"]["snr"] is not None else "",
                "desi_fs_snr": f"{d['fastspec_sub']['snr']:.2f}" if d["fastspec_sub"]["snr"] is not None else "",
                "desi_direct_snr": f"{d['direct_local']['snr']:.2f}" if d["direct_local"]["snr"] is not None else "",
                "desi_emp_mad_snr": f"{emp_d['snr_mad_scaled']:.2f}" if (emp_d and emp_d["snr_mad_scaled"] is not None) else "",
                "cframe_14exp_snr": f"{cf_d['snr']:.2f}" if cf_d["snr"] is not None else "",
                "sdss_flux": f"{sd_d['flux']:.3f}" if sd_d["flux"] is not None else "",
                "sdss_err": f"{sd_d['err']:.3f}" if sd_d["err"] is not None else "",
                "sdss_snr": f"{sd_d['snr']:.2f}" if sd_d["snr"] is not None else "",
            })
    with open(csv_path, "w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def build_report_markdown(metrics, verdict):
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
        for lkey, llabel, _, _, _ in REST_LINES:
            d = metrics["desi_coadd_lines"][sname][lkey]
            rr = d["redrock_sub"]
            fs_d = d["fastspec_sub"]
            di_d = d["direct_local"]
            sd_d = metrics["sdss_eboss_lines"][sname][lkey]
            ekey = f"{sname}_{lkey}"
            emp_d = ctrl["empirical_scaled_snr"].get(ekey)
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


def make_figures(metrics, verdict, ctx, stage_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.gridspec import GridSpec
    from matplotlib.lines import Line2D
    from matplotlib.patches import Circle, Patch

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.2,
        "axes.edgecolor": "#333333",
        "axes.linewidth": 0.9,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
    })

    COL_A = "#0072B2"
    COL_B = "#D55E00"
    COL_SDSS = "#009E73"
    COL_FG = "#333333"
    COL_MOD = "#CC79A7"
    COL_AMB = "#E69F00"
    COL_SKY_SD = "#6A3D9A"

    fig_dir = os.path.join(stage_dir, "figures")
    os.makedirs(fig_dir, exist_ok=True)

    sw, sf, smod, siv, y_rr = ctx["sw"], ctx["sf"], ctx["smod"], ctx["siv"], ctx["y_rr"]
    tw, tf, tmod, tiv = ctx["tw"], ctx["tf"], ctx["tmod"], ctx["tiv"]
    z_fg, z_a, sv_a, z_b, sv_b = ctx["z_fg"], ctx["z_a"], ctx["sv_a"], ctx["z_b"], ctx["sv_b"]
    s = metrics["summary"]

    # ------------------------------------------------------------------
    # FIGURE 1: Full Foreground Spectrum + 2x4 Background Emission Grid
    # Fixes: Ca H leader away from [O II], broken SDSS steps with bin edges
    # & uncertainties across masked gaps, and unclipped residual/error y-limits.
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(13.5, 9.7), dpi=300)
    gs = GridSpec(3, 4, figure=fig, height_ratios=[1.28, 1.0, 1.0], hspace=0.48, wspace=0.28, left=0.068, right=0.985, top=0.91, bottom=0.105)

    ax0 = fig.add_subplot(gs[0, :])
    good = (siv > 0) & (sw >= 5200.0) & (sw <= 9400.0)
    w_ov = sw[good]
    f_ov = sf[good]
    iv_ov = siv[good]
    k_sm = np.ones(5) / 5.0
    f_sm = np.convolve(f_ov * iv_ov, k_sm, mode="same") / np.maximum(np.convolve(iv_ov, k_sm, mode="same"), 1e-12)
    ax0.plot(w_ov, f_sm, color=COL_FG, lw=0.85, alpha=0.88, label="DESI DR1 coadd (5-px ivar smooth)")
    ax0.plot(sw[good], smod[good], color=COL_MOD, lw=1.1, alpha=0.9, label=f"Redrock foreground model (z = {z_fg:.5f})")

    # Foreground absorption features with explicit leaders cleanly clear of [O II] guides!
    fg_marks = [
        (3934.78 * (1.0 + z_fg), "Ca II K", 6300.0, 2.08),
        (3969.59 * (1.0 + z_fg), "Ca II H", 6485.0, 2.24),
        (4305.61 * (1.0 + z_fg), "G-band", 7180.0, 2.12),
    ]
    for wl, lbl, x_txt, y_txt in fg_marks:
        ax0.axvline(wl, color="#888888", ls=":", lw=0.85, alpha=0.8)
        ax0.annotate(
            lbl, xy=(wl, 1.88), xytext=(x_txt, y_txt),
            arrowprops=dict(arrowstyle="->", color="#555555", lw=0.8),
            ha="center", va="center", fontsize=8.0, color="#333333", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="#BBBBBB", lw=0.5, alpha=0.92),
        )

    bg_marks = [
        (3728.48 * (1.0 + z_a), "A [O II]", COL_A, 1.56, -30),
        (3728.48 * (1.0 + z_b), "B [O II]", COL_B, 1.44, 34),
        (5008.24 * (1.0 + z_a), "A 5007", COL_A, 1.78, -26),
        (5008.24 * (1.0 + z_b), "B 5007", COL_B, 1.48, 26),
    ]
    for wl, lbl, col, yv, dx_pt in bg_marks:
        ax0.axvline(wl, color=col, ls="--", lw=0.95, alpha=0.75)
        ax0.annotate(lbl, xy=(wl, yv), xytext=(dx_pt, 0), textcoords="offset points",
                     ha="center", va="center", fontsize=8.0, color=col, fontweight="bold",
                     bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=col, lw=0.6, alpha=0.92))

    ax0.set_xlim(5250, 9350)
    ax0.set_ylim(-0.35, 2.48)
    ax0.set_ylabel(r"Flux ($10^{-17}$ erg s$^{-1}$ cm$^{-2}$ $\mathrm{\AA}^{-1}$)")
    ax0.set_xlabel("Observed Vacuum Wavelength (Angstrom)")
    ax0.set_title(f"DESI DR1 Full Red/NIR Coadd: Passive Foreground (z = {z_fg:.5f}) + Superposed Background Planes A & B", pad=7)
    ax0.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#CCCCCC")
    ax0.grid(alpha=0.22, lw=0.6)

    # Helper for gap-breaking SDSS pixel-edge step curves
    def _plot_broken_step_with_err(ax_s, w_all, y_all, iv_all, cen_v, col_s, lbl_s):
        in_w = np.abs(w_all - cen_v) <= 22.0
        idx_w = np.flatnonzero(in_w)
        if idx_w.size < 3:
            return None, None
        w_sub = w_all[idx_w]
        y_sub = y_all[idx_w]
        iv_sub = iv_all[idx_w]
        ok_sub = (iv_sub > 0.0) & np.isfinite(y_sub) & np.isfinite(iv_sub)
        if not np.any(ok_sub):
            return None, None
        # Compute exact pixel bin edges from full monotonic grid
        edges = np.empty(w_sub.size + 1, dtype=np.float64)
        edges[1:-1] = 0.5 * (w_sub[:-1] + w_sub[1:])
        edges[0] = w_sub[0] - 0.5 * (w_sub[1] - w_sub[0])
        edges[-1] = w_sub[-1] + 0.5 * (w_sub[-1] - w_sub[-2])
        # Shade masked SDSS pixel spans subtly & draw contiguous valid segments without bridging gaps!
        first_seg = True
        k0 = 0
        while k0 < w_sub.size:
            if not ok_sub[k0]:
                k1 = k0
                while k1 < w_sub.size and not ok_sub[k1]:
                    k1 += 1
                ax_s.axvspan(edges[k0] - cen_v, edges[k1] - cen_v, color="#E6F4EF", alpha=0.65, lw=0, zorder=0)
                k0 = k1
            else:
                k1 = k0
                while k1 < w_sub.size and ok_sub[k1]:
                    k1 += 1
                xs_e = np.repeat(edges[k0:k1 + 1] - cen_v, 2)[1:-1]
                ys_e = np.repeat(y_sub[k0:k1], 2)
                ax_s.plot(xs_e, ys_e, color=col_s, lw=1.05, alpha=0.88, zorder=3, label=lbl_s if first_seg else None)
                first_seg = False
                k0 = k1
        err_ok = 1.0 / np.sqrt(iv_sub[ok_sub])
        ax_s.errorbar(w_sub[ok_sub] - cen_v, y_sub[ok_sub], yerr=err_ok, fmt="none", ecolor=col_s, elinewidth=0.75, alpha=0.55, zorder=2.5)
        return float(np.min(y_sub[ok_sub])), float(np.max(y_sub[ok_sub]))

    for r_i, (sname, zs, sv, col) in enumerate((("A", z_a, sv_a, COL_A), ("B", z_b, sv_b, COL_B))):
        for c_i, (lkey, llabel, l0, is_oii, _) in enumerate(REST_LINES):
            ax = fig.add_subplot(gs[1 + r_i, c_i])
            cen = l0 * (1.0 + zs)
            d = metrics["desi_coadd_lines"][sname][lkey]
            sd_d = metrics["sdss_eboss_lines"][sname][lkey]
            win = (np.abs(sw - cen) <= 20.5) & (siv > 0)
            xd = sw[win] - cen
            yd = y_rr[win]
            ed = 1.0 / np.sqrt(siv[win])
            ax.axhline(0.0, color="#999999", lw=0.7, ls="-")
            ax.axvline(0.0, color=col, lw=0.8, ls=":", alpha=0.7)
            ax.errorbar(xd, yd, yerr=ed, fmt="none", ecolor="#BBBBBB", elinewidth=0.7, zorder=1)
            ax.step(xd, yd, where="mid", color="#222222", lw=0.95, zorder=2, label="DESI RR-sub")
            gx, gm = linefit_profile_eval(sw, y_rr, siv, cen, sv, is_oii)
            if gx is not None:
                ax.plot(gx - cen, gm, color=col, lw=1.6, zorder=4, label="Gaussian fit")

            sd_lo, sd_hi = None, None
            if lkey == "OIII5007":
                sd_lo, sd_hi = _plot_broken_step_with_err(ax, tw, tf - tmod, tiv, cen, COL_SDSS, "SDSS eBOSS (gaps=masked)")

            ax.set_xlim(-20.0, 20.0)
            # Enclose ALL DESI residuals and error bars cleanly (zero clipped DESI residuals or error bars!)
            y_lo = min(-0.55, float(np.min(yd - ed)) - 0.08)
            y_hi = max(1.15, float(np.max(yd + ed)) + 0.35)
            if sd_lo is not None:
                y_lo = min(y_lo, sd_lo - 0.12)
                y_hi = max(y_hi, sd_hi + 0.55)
            if sname == "B" and lkey == "OIII5007":
                y_hi = max(y_hi, 1.65)
            ax.set_ylim(y_lo, y_hi)

            sn_rr = d["redrock_sub"]["snr"]
            sn_di = d["direct_local"]["snr"]
            ax.set_title(f"Sys {sname} {llabel} ({cen:.1f} A)", fontsize=9.0, color=col, fontweight="bold", pad=4)

            badge = f"DESI RR: {sn_rr:.2f}s\nDirect: {sn_di:.2f}s"
            if sname == "A" and lkey == "OIII4959":
                badge += "\n(8x low ivar; excl.)"
                ax.text(0.965, 0.95, badge, transform=ax.transAxes, ha="right", va="top", fontsize=7.4,
                        bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#CCCCCC", alpha=0.92))
            else:
                if sd_d["usable"] and lkey == "OIII5007":
                    badge += f"\nSDSS: {sd_d['snr']:.2f}s"
                ax.text(0.035, 0.95, badge, transform=ax.transAxes, ha="left", va="top", fontsize=7.4,
                        bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#CCCCCC", alpha=0.92))
            if r_i == 1:
                ax.set_xlabel(r"$\Delta\lambda$ (Angstrom)")
            if c_i == 0:
                ax.set_ylabel("Residual Flux")
            ax.grid(alpha=0.2, lw=0.5)

    zoom_handles = [
        Line2D([0], [0], color="#222222", lw=1.0, label="DESI RR-sub residual"),
        Line2D([0], [0], color=COL_A, lw=1.7, label="System A Gaussian fit"),
        Line2D([0], [0], color=COL_B, lw=1.7, label="System B Gaussian fit"),
        Line2D([0], [0], color=COL_SDSS, lw=1.1, label="SDSS eBOSS (gaps = masked)"),
        Patch(facecolor="#E6F4EF", edgecolor="#99CBB9", lw=0.6, label="SDSS masked wavelength span"),
    ]
    fig.legend(
        handles=zoom_handles, loc="lower center", bbox_to_anchor=(0.525, 0.012),
        ncol=5, fontsize=8.0, frameon=True, framealpha=0.95, edgecolor="#CCCCCC",
    )

    fig.suptitle(
        f"WISEA J081452.91+340029.1 (DESI 39632960101548185) | Triple-Redshift Alignment Candidate ({verdict['classification']})",
        fontsize=12.0, fontweight="bold", y=0.975,
    )
    fig.savefig(os.path.join(stage_dir, FIG_FILES[0]), dpi=300, metadata={"Software": ""})
    plt.close("all")
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 2: 5-Group Persistence (exact UTC dates), 14-Exp Strip (unobstructed),
    # Splits/unrounded LOO min & Adj Fiber / SDSS Flux Inset with units
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(13.2, 8.2), dpi=300)
    gs = GridSpec(2, 2, figure=fig, hspace=0.42, wspace=0.26, left=0.068, right=0.975, top=0.895, bottom=0.085)

    ax1 = fig.add_subplot(gs[0, 0])
    pn = metrics["desi_14exp_cframes"]["per_night"]
    x_n = np.arange(len(pn))
    w_b = 0.25
    s_ao = [r["A_OII_snr"] for r in pn]
    s_a5 = [r["A_OIII5007_snr"] for r in pn]
    s_b5 = [r["B_OIII5007_snr"] for r in pn]
    ax1.bar(x_n - w_b, s_ao, width=w_b, color="#56B4E9", edgecolor="#222222", lw=0.6, label="A [O II]")
    ax1.bar(x_n, s_a5, width=w_b, color=COL_A, edgecolor="#222222", lw=0.6, label="A [O III] 5007")
    ax1.bar(x_n + w_b, s_b5, width=w_b, color=COL_B, edgecolor="#222222", lw=0.6, label="B [O III] 5007")
    ax1.axhline(2.0, color="#666666", ls="--", lw=0.9, label="2.0 sigma reference")
    for k in range(len(pn)):
        ax1.text(x_n[k], s_a5[k] + 0.14, f"{s_a5[k]:.1f}", ha="center", va="bottom", fontsize=7.5, color=COL_A, fontweight="bold")
        ax1.text(x_n[k] + w_b, s_b5[k] + 0.14, f"{s_b5[k]:.1f}", ha="center", va="bottom", fontsize=7.5, color=COL_B, fontweight="bold")
    ax1.set_xticks(x_n)
    ax1.set_xticklabels([f"{r['utc_date']} UTC\n(N{r['desi_night_yyyymmdd']}, {r['n_exp']}e)" for r in pn], fontsize=7.2)
    ax1.set_ylim(0, 6.05)
    ax1.set_ylabel("Per-Group Formal S/N")
    ax1.set_title("A. Persistence Across All 5 DESI Observing Groups (UTC Dates)", fontweight="bold", pad=6)
    ax1.legend(loc="upper right", ncol=2, fontsize=7.6, frameon=True)
    ax1.grid(axis="y", alpha=0.25)

    # Panel B: Legend moved cleanly to upper left (clear of ALL 14 error bars incl. exposure 14!)
    ax2 = fig.add_subplot(gs[0, 1])
    pe = metrics["desi_14exp_cframes"]["per_exposure"]
    xi = np.arange(1, 15)
    fa5 = [e["A_OIII5007_flux_raw"] for e in pe]
    ea5 = [e["A_OIII5007_err_raw"] for e in pe]
    fb5 = [e["B_OIII5007_flux_raw"] for e in pe]
    eb5 = [e["B_OIII5007_err_raw"] for e in pe]
    ax2.axhline(0.0, color="#555555", lw=0.9, ls="--")
    ax2.errorbar(xi - 0.15, fa5, yerr=ea5, fmt="o", ms=5.0, color=COL_A, elinewidth=1.0, capsize=2.5,
                 label=f"A [O III] 5007 ({s['n_exposures_a5007_positive']}/14 > 0)")
    ax2.errorbar(xi + 0.15, fb5, yerr=eb5, fmt="s", ms=4.8, color=COL_B, elinewidth=1.0, capsize=2.5,
                 label=f"B [O III] 5007 ({s['n_exposures_b5007_positive']}/14 > 0)")
    ax2.axhline(metrics["desi_coadd_lines"]["A"]["OIII5007"]["redrock_sub"]["flux"], color=COL_A, lw=0.8, ls=":", alpha=0.7)
    ax2.axhline(metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["flux"], color=COL_B, lw=0.8, ls=":", alpha=0.7)
    y_bot_b = min(-1.15, min(f - e for f, e in zip(fa5, ea5)) - 0.35, min(f - e for f, e in zip(fb5, eb5)) - 0.35)
    y_top_b = max(6.4, max(f + e for f, e in zip(fb5, eb5)) + 1.15)
    ax2.axvline(6.5, color="#888888", lw=0.8, ls="-.")
    ax2.text(3.5, y_top_b - 0.25, "Feb 2021 UTC (6 exps)", ha="center", va="top", fontsize=7.8, color="#555555")
    ax2.text(10.5, y_top_b - 0.25, "Mar 2021 UTC (8 exps)", ha="center", va="top", fontsize=7.8, color="#555555")
    ax2.set_xticks(xi)
    ax2.set_xlim(0.3, 14.7)
    ax2.set_ylim(y_bot_b, y_top_b)
    ax2.set_xlabel("Chronological DESI Exposure Index (1 to 14)")
    ax2.set_ylabel(r"Single-Exp Line Flux ($10^{-17}$ erg s$^{-1}$ cm$^{-2}$)")
    ax2.set_title("B. Single-Exposure Fluxes (No single exposure drives either peak)", fontweight="bold", pad=6)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.015, 0.90), fontsize=7.6, frameon=True, framealpha=0.94)
    ax2.grid(axis="y", alpha=0.25)

    # Panel C: Direct raw 1-decimal rounding on split bars + accurate 3-decimal LOO minima from raw fits
    ax3 = fig.add_subplot(gs[1, 0])
    sp = metrics["desi_14exp_cframes"]["temporal_splits"]
    cats = ["A [O II]", "A Hbeta", "A 5007", "B [O II]", "B Hbeta", "B 5007"]
    keys = ["A_OII", "A_Hbeta", "A_OIII5007", "B_OII", "B_Hbeta", "B_OIII5007"]
    feb_v = [sp["february"][f"{k}_snr_raw"] for k in keys]
    mar_v = [sp["march"][f"{k}_snr_raw"] for k in keys]
    xc = np.arange(len(cats))
    ax3.bar(xc - 0.19, feb_v, width=0.36, color=COL_A, alpha=0.85, edgecolor="#222222", lw=0.6, label="February 2021 (6 exps)")
    ax3.bar(xc + 0.19, mar_v, width=0.36, color=COL_B, alpha=0.85, edgecolor="#222222", lw=0.6, label="March 2021 (8 exps)")
    ax3.axhline(3.0, color="#666666", ls="--", lw=0.85)
    for k in range(len(cats)):
        ax3.text(xc[k] - 0.19, feb_v[k] + 0.12, f"{feb_v[k]:.1f}", ha="center", va="bottom", fontsize=7.3, color=COL_A)
        ax3.text(xc[k] + 0.19, mar_v[k] + 0.12, f"{mar_v[k]:.1f}", ha="center", va="bottom", fontsize=7.3, color=COL_B)
    ax3.set_xticks(xc)
    ax3.set_xticklabels(cats, fontsize=8.5)
    ax3.set_ylim(0, max(8.85, max(feb_v + mar_v) + 2.4))
    ax3.set_ylabel("Split-Coadd Formal S/N")
    ax3.set_title("C. Independent Monthly Splits (Feb vs Mar 2021)", fontweight="bold", pad=6)
    ax3.text(
        0.025, 0.96,
        f"Leave-One-Out Min S/N (3-dec from raw):\nA 5007 = {s['loo_min_a5007_snr_raw']:.3f}s | B 5007 = {s['loo_min_b5007_snr_raw']:.3f}s",
        transform=ax3.transAxes, ha="left", va="top", fontsize=7.5,
        bbox=dict(boxstyle="round,pad=0.25", fc="#F7F7F7", ec="#CCCCCC"),
    )
    ax3.legend(loc="upper right", fontsize=7.8, frameon=True)
    ax3.grid(axis="y", alpha=0.25)

    # Panel D: Explicit flux units in SDSS/DESI inset (safe when SDSS B has zero usable support!)
    ax4 = fig.add_subplot(gs[1, 1])
    adj = metrics["adjacent_fiber_audit"]["fiber_747_sky_lines"]
    sd_b_sn_val = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["snr"]
    labels_d = ["Target 746\nA 5007", "Adj Sky 747\nA 5007", "Target 746\nB 5007", "Adj Sky 747\nB 5007", "SDSS 405\nB 5007"]
    vals_d = [
        metrics["desi_coadd_lines"]["A"]["OIII5007"]["redrock_sub"]["snr"],
        adj["A_OIII5007"]["snr"],
        metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["snr"],
        adj["B_OIII5007"]["snr"],
        sd_b_sn_val if sd_b_sn_val is not None else 0.0,
    ]
    cols_d = [COL_A, "#999999", COL_B, "#999999", COL_SDSS]
    xd = np.arange(len(labels_d))
    ax4.bar(xd, vals_d, width=0.58, color=cols_d, edgecolor="#222222", lw=0.7)
    ax4.axhline(0.0, color="#333333", lw=0.8)
    ax4.axhline(3.0, color="#666666", ls="--", lw=0.85, label="3.0 sigma")
    for k, v in enumerate(vals_d):
        lbl_k = "N/A" if (k == 4 and sd_b_sn_val is None) else f"{v:+.2f}s"
        ax4.text(xd[k], v + 0.18, lbl_k, ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax4.set_xticks(xd)
    ax4.set_xticklabels(labels_d, fontsize=8.0)
    ax4.set_ylim(-0.6, 9.8)
    ax4.set_ylabel("Formal Line S/N")
    ax4.set_title("D. Adjacent Fiber 747 Check & Independent SDSS Support", fontweight="bold", pad=6)
    sd_b_flx = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["flux"]
    sd_b_err = metrics["sdss_eboss_lines"]["B"]["OIII5007"]["err"]
    de_b_flx = metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["flux"]
    de_b_err = metrics["desi_coadd_lines"]["B"]["OIII5007"]["redrock_sub"]["err"]
    if sd_b_flx is not None and s["sdss_over_desi_b5007_flux_ratio"] is not None:
        inset_d = (
            "Open SDSS/DESI Flux Tension\n"
            r"($10^{-17}$ erg s$^{-1}$ cm$^{-2}$):" + "\n"
            f"SDSS B 5007 = {sd_b_flx:.2f} +/- {sd_b_err:.2f}\n"
            f"DESI B 5007 = {de_b_flx:.2f} +/- {de_b_err:.2f}\n"
            f"Ratio = {s['sdss_over_desi_b5007_flux_ratio']:.2f}x ({s['sdss_minus_desi_b5007_sigma']:.2f}s)"
        )
    else:
        inset_d = (
            "SDSS/DESI Flux Comparison\n"
            r"($10^{-17}$ erg s$^{-1}$ cm$^{-2}$):" + "\n"
            "SDSS B 5007 = Unusable\n"
            f"DESI B 5007 = {de_b_flx:.2f} +/- {de_b_err:.2f}\n"
            "Ratio = N/A"
        )
    ax4.text(
        0.97, 0.95,
        inset_d,
        transform=ax4.transAxes, ha="right", va="top", fontsize=7.3,
        bbox=dict(boxstyle="round,pad=0.28", fc="#FFF9EB", ec=COL_AMB, lw=0.8),
    )
    ax4.grid(axis="y", alpha=0.25)

    fig.suptitle(
        "Multi-Night DESI Persistence (14 Exposures, 5 Observing Groups), Splits & Cross-Instrument Audit",
        fontsize=12.0, fontweight="bold", y=0.965,
    )
    fig.savefig(os.path.join(stage_dir, FIG_FILES[1]), dpi=300, metadata={"Software": ""})
    plt.close("all")
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 3: Forensic Controls (SDSS sky fibers added to Panel B,
    # explicit companion-line threshold label in Panel C, 100% dynamic labels)
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(13.2, 8.0), dpi=300)
    gs = GridSpec(2, 2, figure=fig, hspace=0.40, wspace=0.26, left=0.068, right=0.975, top=0.895, bottom=0.085)

    obs_a50 = metrics["desi_coadd_lines"]["A"]["OIII5007"]["obs_A"]
    obs_b50 = metrics["desi_coadd_lines"]["B"]["OIII5007"]["obs_A"]

    ax1 = fig.add_subplot(gs[0, 0])
    bins_a = np.linspace(-3.5, 9.0, 26)
    ax1.hist(ctx["desi_gal_snrs"]["A_OIII5007"], bins=bins_a, alpha=0.55, color="#8DA0CB", edgecolor="#333333", lw=0.5,
             label=f"{s['n_desi_local_galaxies']} DESI local galaxies (A 5007)")
    ax1.hist(ctx["desi_sky_snrs"]["A_OIII5007"], bins=bins_a, alpha=0.65, color="#B2DF8A", edgecolor="#333333", lw=0.5,
             label=f"{s['n_desi_sky_fibers']} DESI sky fibers (A 5007)")
    ta = s["desi_a_oiii5007_snr"]
    ax1.axvline(ta, color=COL_A, lw=2.2, ls="-", label=f"Target A 5007 ({ta:.2f}s)")
    ax1.annotate(f"Target A\n{ta:.2f}s", xy=(ta, 22.0), xytext=(ta - 1.65, 26.0),
                 arrowprops=dict(arrowstyle="->", color=COL_A, lw=1.2), fontsize=8.3, fontweight="bold", color=COL_A, ha="center")
    ax1.set_xlim(-3.8, 9.2)
    ax1.set_ylim(0, 34.5)
    ax1.set_xlabel(f"Formal S/N at {obs_a50:.2f} A (System A [O III] 5007)")
    ax1.set_ylabel("Control Count")
    ax1.set_title("A. DESI Sky & Galaxy Controls at System A [O III] 5007", fontweight="bold", pad=6)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True)
    ax1.grid(axis="y", alpha=0.25)

    # Panel B: ALL FOUR B 5007 control distributions (incl. 91 SDSS sky fibers!)
    ax2 = fig.add_subplot(gs[0, 1])
    bins_b = np.linspace(-3.5, 8.0, 24)
    ax2.hist(ctx["desi_gal_snrs"]["B_OIII5007"], bins=bins_b, alpha=0.45, color="#FC8D62", edgecolor="#333333", lw=0.5,
             label=f"{s['n_desi_local_galaxies']} DESI local galaxies (B 5007)")
    ax2.hist(ctx["desi_sky_snrs"]["B_OIII5007"], bins=bins_b, alpha=0.55, color="#A6D854", edgecolor="#333333", lw=0.5,
             label=f"{s['n_desi_sky_fibers']} DESI sky fibers (B 5007)")
    ax2.hist(ctx["sdss_ctrl_snrs"]["gal_B_OIII5007"], bins=bins_b, histtype="step", lw=1.5, color=COL_SDSS,
             label=f"{s['n_sdss_galaxies']} SDSS galaxies (B 5007)")
    ax2.hist(ctx["sdss_ctrl_snrs"]["sky_B_OIII5007"], bins=bins_b, histtype="step", lw=1.5, ls="--", color=COL_SKY_SD,
             label=f"{s['n_sdss_sky_fibers']} SDSS sky fibers (B 5007)")
    tb = s["desi_b_oiii5007_snr"]
    ts = s["sdss_b_oiii5007_snr"]
    ax2.axvline(tb, color=COL_B, lw=2.2, ls="-", label=f"DESI target B ({tb:.2f}s)")
    if ts is not None:
        ax2.axvline(ts, color=COL_SDSS, lw=2.0, ls="--", label=f"SDSS target B ({ts:.2f}s)")
    ax2.annotate(f"DESI B\n{tb:.2f}s", xy=(tb, 23.0), xytext=(tb - 1.30, 31.0),
                 arrowprops=dict(arrowstyle="->", color=COL_B, lw=1.2), fontsize=8.2, fontweight="bold", color=COL_B, ha="center")
    if ts is not None:
        ax2.annotate(f"SDSS B\n{ts:.2f}s", xy=(ts, 29.0), xytext=(ts + 1.15, 36.5),
                     arrowprops=dict(arrowstyle="->", color=COL_SDSS, lw=1.2), fontsize=8.2, fontweight="bold", color=COL_SDSS, ha="center")
    ax2.set_xlim(-3.8, 8.2)
    ax2.set_ylim(0, 44.5)
    ax2.set_xlabel(f"Formal S/N at {obs_b50:.2f} A (System B [O III] 5007)")
    ax2.set_ylabel("Control Count")
    ax2.set_title("B. DESI & SDSS Controls at System B [O III] 5007", fontweight="bold", pad=6)
    ax2.legend(loc="upper left", fontsize=6.9, frameon=True, framealpha=0.92)
    ax2.grid(axis="y", alpha=0.25)

    # Panel C: Companion-line threshold label + fully dynamic B Hbeta callout & y-limits (safe on counterfactuals!)
    ax3 = fig.add_subplot(gs[1, 0])
    keys_c = ["A_OII", "A_Hbeta", "A_OIII5007", "B_OII", "B_Hbeta", "B_OIII5007"]
    lbls_c = ["A [O II]", "A Hbeta", "A 5007", "B [O II]", "B Hbeta", "B 5007"]
    v_form = [metrics["controls"]["empirical_scaled_snr"][k]["formal_snr_raw"] for k in keys_c]
    v_emp = [metrics["controls"]["empirical_scaled_snr"][k]["snr_mad_scaled_raw"] for k in keys_c]
    v_dir = [
        metrics["desi_coadd_lines"][k.split("_")[0]][k.split("_")[1]]["direct_local"]["snr_raw"]
        for k in keys_c
    ]
    xc = np.arange(len(keys_c))
    bw = 0.26
    ax3.bar(xc - bw, v_form, width=bw, color="#4C72B0", edgecolor="#222222", lw=0.6, label="Formal RR-sub S/N")
    ax3.bar(xc, v_emp, width=bw, color=COL_AMB, edgecolor="#222222", lw=0.6, label="Emp. MAD-scaled S/N")
    ax3.bar(xc + bw, v_dir, width=bw, color="#8172B3", edgecolor="#222222", lw=0.6, label="Direct local cont. S/N")
    ax3.axhline(3.0, color="#C44E52", ls="--", lw=1.0, label="3.0 sigma companion-line threshold (5007 >= 5s)")
    bh_mad = metrics["controls"]["empirical_scaled_snr"]["B_Hbeta"]["snr_mad_scaled_raw"]
    bh_dir = metrics["desi_coadd_lines"]["B"]["Hbeta"]["direct_local"]["snr_raw"]
    bh_bar_top = max(v_form[4], bh_mad, bh_dir)
    if bh_mad < 3.0 or bh_dir < 3.0:
        y_max_c = max(11.2, max(v_form + v_emp + v_dir) + 3.4)
        bh_lbl = f"B Hbeta < 3s\n({bh_mad:.2f} MAD / {bh_dir:.2f} dir)"
        bh_ec, bh_fc, bh_tc = "#C44E52", "#FFF0F0", "#A02020"
        bh_xy = (4.0, max(bh_mad, bh_dir) + 0.12)
        bh_txt = (3.48, min(y_max_c - 3.6, max(bh_mad, bh_dir) + 3.5))
        leg_loc_c = "upper right"
    else:
        left_max_c = max(v_form[:3] + v_emp[:3] + v_dir[:3])
        y_max_c = max(13.0, max(v_form + v_emp + v_dir) * 1.44, left_max_c * 1.60)
        bh_lbl = f"B Hbeta >= 3s\n({bh_mad:.2f} MAD / {bh_dir:.2f} dir)"
        bh_ec, bh_fc, bh_tc = "#009E73", "#EDF9F4", "#00664B"
        bh_xy = (4.0, bh_bar_top + 0.15)
        bh_txt = (4.20, min(y_max_c - 1.6, bh_bar_top + 0.15 * y_max_c))
        leg_loc_c = "upper left"
    ax3.annotate(
        bh_lbl,
        xy=bh_xy, xytext=bh_txt,
        arrowprops=dict(arrowstyle="->", color=bh_ec, lw=1.2),
        fontsize=7.3, fontweight="bold", color=bh_tc, ha="center",
        bbox=dict(boxstyle="round,pad=0.20", fc=bh_fc, ec=bh_ec, lw=0.7),
    )
    ax3.set_xticks(xc)
    ax3.set_xticklabels(lbls_c, fontsize=8.4)
    ax3.set_ylim(0, y_max_c)
    ax3.set_ylabel("Significance (sigma)")
    ax3.set_title("C. Empirical Noise Calibration & Continuum Sensitivity", fontweight="bold", pad=6)
    ax3.legend(loc=leg_loc_c, fontsize=7.0, frameon=True, framealpha=0.94)
    ax3.grid(axis="y", alpha=0.25)

    # Panel D: Dynamic shifted-z null distribution
    ax4 = fig.add_subplot(gs[1, 1])
    sh_arr = ctx["sh_min_arr"]
    bins_d = np.linspace(-4.0, 7.6, 28)
    ax4.hist(sh_arr, bins=bins_d, color="#66C2A5", alpha=0.78, edgecolor="#222222", lw=0.6,
             label=f"{len(sh_arr)} shifted-z controls ({s['n_shifted_z_both_hits']} dual 3-line hits)")
    tgt_min = min(s["desi_a_oiii5007_snr"], s["desi_b_oiii5007_snr"])
    ax4.axvline(tgt_min, color=COL_B, lw=2.2, label=f"Target min(A 5007, B 5007) = {tgt_min:.2f}s")
    ax4.annotate(f"J0814+3400\nmin 5007 = {tgt_min:.2f}s\n(max control = {np.max(sh_arr):.2f}s)",
                 xy=(tgt_min, 18.0), xytext=(4.55, 31.0),
                 arrowprops=dict(arrowstyle="->", color=COL_B, lw=1.3),
                 fontsize=8.1, fontweight="bold", color=COL_B, ha="center",
                 bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=COL_B, lw=0.8))
    ax4.set_xlim(-4.2, 7.8)
    ax4.set_ylim(0, 50.0)
    ax4.set_xlabel("Joint min(A [O III] 5007 S/N, B [O III] 5007 S/N)")
    ax4.set_ylabel("Shifted-Redshift Trial Count")
    ax4.set_title(f"D. Common Shifted-Redshift Null Distribution ({len(sh_arr)} Shifts)", fontweight="bold", pad=6)
    ax4.legend(loc="upper left", fontsize=7.6, frameon=True)
    ax4.grid(axis="y", alpha=0.25)

    fig.suptitle(
        "Forensic Null Controls, Empirical Scatter Scaling & Shifted-Redshift Verification",
        fontsize=12.0, fontweight="bold", y=0.965,
    )
    fig.savefig(os.path.join(stage_dir, FIG_FILES[2]), dpi=300, metadata={"Software": ""})
    plt.close("all")
    gc.collect()

    # ------------------------------------------------------------------
    # FIGURE 4: Exact WCS-Transformed Cutouts (CRPIX=64.5 -> 0-based 63.5,
    # exact 40x40 crop = 0.262"/px, CD1_1<0 East-left/West-right, colorbar units,
    # 0.75" fiber vs 1.5" residual search circle, 0.0435" 4-decimal bar label!)
    # ------------------------------------------------------------------
    fig = plt.figure(figsize=(13.8, 8.1), dpi=300)
    gs = GridSpec(2, 3, figure=fig, height_ratios=[1.05, 1.0], hspace=0.42, wspace=0.40, left=0.088, right=0.935, top=0.895, bottom=0.085)

    w_ls = ctx["im_meta"]["ls_dr10_img"]
    crpix_x0 = float(w_ls["crpix1"]) - 1.0  # 63.5 (0-based)
    crpix_y0 = float(w_ls["crpix2"]) - 1.0  # 63.5 (0-based)
    cd11_as = float(w_ls["cd1_1"]) * 3600.0  # -0.262 arcsec/px (East left, West right!)
    cd22_as = float(w_ls["cd2_2"]) * 3600.0  # +0.262 arcsec/px (North up!)
    crval_ra = float(w_ls["crval1"])
    crval_dec = float(w_ls["crval2"])
    cos_dec = math.cos(math.radians(crval_dec))

    # Exact 40x40 slice [44:84] symmetric around 0-based 63.5 -> pixel edges [-20.0, +20.0] px -> exact 0.262"/px!
    i0, i1 = 44, 84
    sl = slice(i0, i1)
    x_edge_lo = (i0 - 0.5 - crpix_x0) * cd11_as   # +5.240" (East, left edge!)
    x_edge_hi = (i1 - 0.5 - crpix_x0) * cd11_as   # -5.240" (West, right edge!)
    y_edge_lo = (i0 - 0.5 - crpix_y0) * cd22_as   # -5.240" (South, bottom edge!)
    y_edge_hi = (i1 - 0.5 - crpix_y0) * cd22_as   # +5.240" (North, top edge!)
    ext_wcs = [x_edge_lo, x_edge_hi, y_edge_lo, y_edge_hi]

    # Exact aperture positions in (Delta RA cos Dec, Delta Dec) arcsec relative to CRVAL
    desi_dra = (ctx["target_ra"] - crval_ra) * cos_dec * 3600.0
    desi_ddec = (ctx["target_dec"] - crval_dec) * 3600.0
    sdss_dra = (ctx["sdss_plug_ra"] - crval_ra) * cos_dec * 3600.0
    sdss_ddec = (ctx["sdss_plug_dec"] - crval_dec) * 3600.0
    # Fitted r-band centroid in WCS offset coordinates (center of the 1.5" residual peak search!)
    r_cen_dra = (metrics["imaging"]["legacy_r"]["centroid_x_px_raw"] - crpix_x0) * cd11_as
    r_cen_ddec = (metrics["imaging"]["legacy_r"]["centroid_y_px_raw"] - crpix_y0) * cd22_as

    lg = metrics["lensing_geometry"]

    def _norm_asinh(a, scale=0.025):
        return np.arcsinh(np.clip(a, -0.02, None) / scale)

    # Panel A: Legacy DR10 grz RGB cutout (East left, North up, exact CRPIX=63.5!)
    ax1 = fig.add_subplot(gs[0, 0])
    rgb = np.stack([
        _norm_asinh(ctx["ls_img"][2][sl, sl], 0.035),
        _norm_asinh(ctx["ls_img"][1][sl, sl], 0.018),
        _norm_asinh(ctx["ls_img"][0][sl, sl], 0.010),
    ], axis=-1)
    lo_rgb, hi_rgb = np.percentile(rgb, [2, 99.7])
    rgb_disp = np.clip((rgb - lo_rgb) / max(hi_rgb - lo_rgb, 1e-6), 0.0, 1.0)
    ax1.imshow(rgb_disp, origin="lower", extent=ext_wcs, interpolation="nearest")
    ax1.add_patch(Circle((desi_dra, desi_ddec), 0.75, fill=False, ec="#FFFFFF", lw=1.2, ls="--"))
    ax1.add_patch(Circle((desi_dra, desi_ddec), lg["theta_E_A_arcsec_raw"], fill=False, ec="#56B4E9", lw=1.1))
    ax1.add_patch(Circle((desi_dra, desi_ddec), lg["theta_E_B_arcsec_raw"], fill=False, ec="#FFB000", lw=1.1))
    ax1.text(
        0.04, 0.95,
        f"Legacy DR10 grz (r FWHM={metrics['imaging']['legacy_r']['fwhm_arcsec']:.2f}\")\n"
        f"White: 1.5\" DESI fiber\n"
        f"Blue/Gold: {lg['theta_E_A_arcsec_raw']:.2f}\"/{lg['theta_E_B_arcsec_raw']:.2f}\" SIS (schematic)",
        transform=ax1.transAxes, ha="left", va="top", fontsize=7.0, color="white",
        bbox=dict(boxstyle="round,pad=0.22", fc="black", ec="#777777", alpha=0.75),
    )
    ax1.set_xlabel("Delta RA cos(Dec) (arcsec, East left)")
    ax1.set_ylabel("Delta Dec (arcsec, North up)")
    ax1.set_title("A. Legacy DR10 grz Cutout (WCS Aligned)", fontweight="bold", pad=6)

    # Panel B: Legacy DR10 r-band residual distinguishing 0.75" fiber vs 1.5" residual search circle + units!
    ax2 = fig.add_subplot(gs[0, 1])
    res_r = ctx["ls_res"][1][sl, sl]
    vmax_r = max(0.015, float(np.percentile(np.abs(res_r), 99.5)))
    im2 = ax2.imshow(res_r, origin="lower", extent=ext_wcs, cmap="RdBu_r", vmin=-vmax_r, vmax=vmax_r, interpolation="nearest")
    ax2.add_patch(Circle((desi_dra, desi_ddec), 0.75, fill=False, ec="#111111", lw=1.15, ls="--"))
    ax2.add_patch(Circle((r_cen_dra, r_cen_ddec), 1.50, fill=False, ec="#0072B2", lw=1.1, ls=":"))
    ax2.text(
        0.04, 0.95,
        f"Legacy r residual\nInner 1.5\" peak: {metrics['imaging']['legacy_r']['resid_inner_1p5as_max_snr']:+.2f}s\n"
        "(no resolved arcs identified)\nBlack: 0.75\" ap | Blue: 1.5\" search",
        transform=ax2.transAxes, ha="left", va="top", fontsize=6.9, color="#111111",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#888888", alpha=0.90),
    )
    cbar2 = fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.03)
    cbar2.set_label("Flux (nmgy/px)", fontsize=7.6)
    cbar2.ax.tick_params(labelsize=7.0)
    ax2.set_xlabel("Delta RA cos(Dec) (arcsec, East left)")
    ax2.set_ylabel("Delta Dec (arcsec, North up)")
    ax2.set_title("B. Legacy DR10 r-Band Model Residual", fontweight="bold", pad=6)

    # Panel C: Independent SDSS i-band cutout with exact SDSS plug fiber position + colorbar units
    ax3 = fig.add_subplot(gs[0, 2])
    sd_i = ctx["sdss_i"][sl, sl]
    vlo_s, vhi_s = np.percentile(sd_i, [5, 99.5])
    im3 = ax3.imshow(sd_i, origin="lower", extent=ext_wcs, cmap="magma", vmin=vlo_s, vmax=vhi_s, interpolation="nearest")
    ax3.add_patch(Circle((sdss_dra, sdss_ddec), 1.0, fill=False, ec="#00E5FF", lw=1.15, ls="--"))
    sdss_dir = "W" if sdss_dra < 0 else "E"
    ax3.text(
        0.04, 0.95,
        f"SDSS i cutout (FWHM={metrics['imaging']['sdss_i']['fwhm_arcsec']:.2f}\")\nCyan: 2.0\" eBOSS fiber\n(plug offset {abs(sdss_dra):.2f}\" {sdss_dir})",
        transform=ax3.transAxes, ha="left", va="top", fontsize=7.1, color="white",
        bbox=dict(boxstyle="round,pad=0.22", fc="black", ec="#777777", alpha=0.75),
    )
    cbar3 = fig.colorbar(im3, ax=ax3, fraction=0.046, pad=0.03)
    cbar3.set_label("Flux (nmgy/px)", fontsize=7.6)
    cbar3.ax.tick_params(labelsize=7.0)
    ax3.set_xlabel("Delta RA cos(Dec) (arcsec, East left)")
    ax3.set_ylabel("Delta Dec (arcsec, North up)")
    ax3.set_title("C. Independent SDSS i-Band Cutout", fontweight="bold", pad=6)

    # Panel D: Exact 4-decimal 0.0435" SIS dtheta label derived from raw difference!
    ax4 = fig.add_subplot(gs[1, 0])
    scale_names = ["SIS dtheta\n(B - A)", "SIS theta_E,A", "SIS theta_E,B", "DESI Fiber\nRadius", "SDSS i\nFWHM", "Legacy r\nFWHM"]
    scale_vals = [
        lg["delta_theta_E_arcsec_raw"], lg["theta_E_A_arcsec_raw"], lg["theta_E_B_arcsec_raw"],
        0.75, metrics["imaging"]["sdss_i"]["fwhm_arcsec_raw"], metrics["imaging"]["legacy_r"]["fwhm_arcsec_raw"],
    ]
    scale_fmts = [
        f"{lg['delta_theta_E_arcsec_raw']:.4f}\"",
        f"{lg['theta_E_A_arcsec_raw']:.3f}\"",
        f"{lg['theta_E_B_arcsec_raw']:.3f}\"",
        "0.750\"",
        f"{metrics['imaging']['sdss_i']['fwhm_arcsec_raw']:.3f}\"",
        f"{metrics['imaging']['legacy_r']['fwhm_arcsec_raw']:.3f}\"",
    ]
    scale_cols = [COL_AMB, COL_A, COL_B, "#666666", COL_SDSS, "#4C72B0"]
    ys_4 = np.arange(len(scale_names))
    ax4.barh(ys_4, scale_vals, color=scale_cols, edgecolor="#222222", lw=0.6, height=0.62)
    for k, (v, txt_v) in enumerate(zip(scale_vals, scale_fmts)):
        ax4.text(v + 0.03, ys_4[k], txt_v, va="center", ha="left", fontsize=8.0, fontweight="bold")
    ax4.set_yticks(ys_4)
    ax4.set_yticklabels(scale_names, fontsize=8.0)
    ax4.set_xlim(0, 1.98)
    ax4.set_xlabel("Angular Scale (arcsec)")
    ax4.set_title("D. Why Lensing Remains Unresolved (E1)", fontweight="bold", pad=6)
    ax4.grid(axis="x", alpha=0.25)

    # Panel E: Literature Confirmed DSPL Benchmarks vs J0814+3400 Candidate
    ax5 = fig.add_subplot(gs[1, 1:])
    bms = lg["literature_benchmarks"]
    bm_dz = [b["delta_z_s12"] for b in bms]
    bm_er = [b["efficiency_ratio"] for b in bms]
    bm_nm = [b["name"] for b in bms]

    ax5.scatter(bm_dz, bm_er, s=95, color="#4C72B0", edgecolor="#111111", lw=1.0, zorder=4, label="Confirmed multi-plane lenses (resolved arcs)")
    offsets_bm = {
        "Jackpot J0946+1006": (-10, -16),
        "Eye of Horus": (10, -12),
        "AGEL150745+052256": (10, 10),
        "AGEL035346-170639": (-10, 11),
    }
    for x_b, y_b, nm_b in zip(bm_dz, bm_er, bm_nm):
        ox, oy = offsets_bm.get(nm_b, (8, 6))
        ha_b = "right" if ox < 0 else "left"
        ax5.annotate(nm_b, xy=(x_b, y_b), xytext=(ox, oy), textcoords="offset points",
                     fontsize=8.2, color="#222222", ha=ha_b, va="center")

    ax5.scatter([lg["delta_z_bg"]], [lg["efficiency_ratio_B_over_A"]], s=140, marker="*",
                color=COL_B, edgecolor="#111111", lw=0.9, zorder=5,
                label="J0814+3400 candidate (0 confirmed lensed planes; E1)")
    ax5.annotate(
        f"J0814+3400 (Candidate Only; 0 resolved arcs)\ndz = {lg['delta_z_bg']:.4f}, beta = {lg['efficiency_ratio_B_over_A']:.3f}",
        xy=(lg["delta_z_bg"], lg["efficiency_ratio_B_over_A"]), xytext=(32, 20), textcoords="offset points",
        arrowprops=dict(arrowstyle="->", color=COL_B, lw=1.2),
        fontsize=8.2, fontweight="bold", color=COL_B,
        bbox=dict(boxstyle="round,pad=0.25", fc="#FFF7F2", ec=COL_B, lw=0.8),
    )
    ax5.set_xscale("log")
    ax5.set_xlim(0.016, 2.8)
    ax5.set_ylim(1.01, 1.62)
    ax5.set_xlabel(r"Background Redshift Separation $\Delta z = z_{s2} - z_{s1}$ (log scale)")
    ax5.set_ylabel(r"Lensing Efficiency Ratio $\beta = (D_{ls2}/D_{s2}) / (D_{ls1}/D_{s1})$")
    ax5.set_title("E. Comparison to Confirmed Literature DSPL Benchmarks (Benchmark Beaten: None)", fontweight="bold", pad=6)
    ax5.legend(loc="upper left", fontsize=7.9, frameon=True, framealpha=0.94)
    ax5.grid(True, which="both", alpha=0.22, lw=0.6)

    fig.suptitle(
        "Ground-Based Optical Imaging (WCS Aligned), SIS Lensing Scale Budget & Literature DSPL Benchmarks",
        fontsize=12.0, fontweight="bold", y=0.965,
    )
    fig.savefig(os.path.join(stage_dir, FIG_FILES[3]), dpi=300, metadata={"Software": ""})
    plt.close("all")
    gc.collect()


def _recover_interrupted_tx(root_dir):
    """If an interrupted transactional staging journal exists, roll back backups cleanly."""
    jpath = os.path.join(root_dir, ".tx_journal.json")
    if not os.path.exists(jpath):
        return
    try:
        j = json.load(open(jpath, encoding="utf-8"))
        bdir = j.get("backup_dir")
        sdir = j.get("stage_dir")
        targets = j.get("targets", [])
        if bdir and os.path.isdir(bdir):
            for rel in targets:
                src_b = os.path.join(bdir, rel)
                dst_t = os.path.join(root_dir, rel)
                if os.path.exists(src_b):
                    os.makedirs(os.path.dirname(dst_t), exist_ok=True)
                    shutil.copy2(src_b, dst_t)
                elif os.path.exists(dst_t):
                    os.remove(dst_t)
            shutil.rmtree(bdir, ignore_errors=True)
        if sdir and os.path.isdir(sdir):
            shutil.rmtree(sdir, ignore_errors=True)
    finally:
        if os.path.exists(jpath):
            os.remove(jpath)


def _commit_staged(root_dir, stage_dir, rel_targets, fail_after_n=None):
    """Atomic transactional swap with backup, crash-journal, and rollback on error."""
    bdir = os.path.join(root_dir, f".tx_backup_{os.getpid()}")
    jpath = os.path.join(root_dir, ".tx_journal.json")
    os.makedirs(bdir, exist_ok=True)
    for rel in rel_targets:
        dst = os.path.join(root_dir, rel)
        if os.path.exists(dst):
            b_dst = os.path.join(bdir, rel)
            os.makedirs(os.path.dirname(b_dst), exist_ok=True)
            shutil.copy2(dst, b_dst)
    _json_dump_strict({"stage_dir": stage_dir, "backup_dir": bdir, "targets": rel_targets}, jpath)
    try:
        for idx, rel in enumerate(rel_targets):
            if fail_after_n is not None and idx >= fail_after_n:
                raise RuntimeError(f"Simulated transactional fault after {idx} files")
            src = os.path.join(stage_dir, rel)
            dst = os.path.join(root_dir, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.replace(src, dst)
    except Exception:
        _recover_interrupted_tx(root_dir)
        raise
    else:
        shutil.rmtree(bdir, ignore_errors=True)
        shutil.rmtree(stage_dir, ignore_errors=True)
        if os.path.exists(jpath):
            os.remove(jpath)


def main():
    ap = argparse.ArgumentParser(description="Offline reproduction pipeline for WISEA J081452.91+340029.1 (Rev 11)")
    ap.add_argument("--no-plots", action="store_true", help="Skip PNG generation (marks .partial_build.json; not for sealed release)")
    ap.add_argument("--simulate-commit-fault-after", type=int, default=None, help="Internal rollback test hook")
    args = ap.parse_args()

    _recover_interrupted_tx(BUNDLE_DIR)
    metrics, verdict, plot_ctx = run_science(DATA_DIR)

    stage_dir = os.path.join(BUNDLE_DIR, f".stage_j0814_{os.getpid()}")
    if os.path.exists(stage_dir):
        shutil.rmtree(stage_dir)
    os.makedirs(os.path.join(stage_dir, "outputs"), exist_ok=True)

    try:
        _json_dump_strict(verdict, os.path.join(stage_dir, "VERDICT.json"))
        _json_dump_strict(verdict, os.path.join(stage_dir, "outputs", "VERDICT.json"))
        _json_dump_strict(metrics, os.path.join(stage_dir, "outputs", "verified_metrics.json"))
        write_line_measurements_csv(metrics, os.path.join(stage_dir, "outputs", "line_measurements.csv"))
        _write_text_lf(build_report_markdown(metrics, verdict), os.path.join(stage_dir, "REPORT.md"))

        rel_targets = [
            "VERDICT.json",
            "outputs/VERDICT.json",
            "outputs/verified_metrics.json",
            "outputs/line_measurements.csv",
            "REPORT.md",
        ]

        if not args.no_plots:
            make_figures(metrics, verdict, plot_ctx, stage_dir)
            rel_targets.extend(FIG_FILES)
        else:
            _json_dump_strict({"partial_build": True, "skipped_plots": FIG_FILES}, os.path.join(stage_dir, ".partial_build.json"))
            rel_targets.append(".partial_build.json")

        _commit_staged(BUNDLE_DIR, stage_dir, rel_targets, fail_after_n=args.simulate_commit_fault_after)
    except Exception:
        shutil.rmtree(stage_dir, ignore_errors=True)
        raise

    p_mark = os.path.join(BUNDLE_DIR, ".partial_build.json")
    if (not args.no_plots) and os.path.exists(p_mark):
        os.remove(p_mark)

    sdss_p_str = (
        f"{metrics['summary']['sdss_b_oiii5007_snr']:.2f}s"
        if metrics["summary"]["sdss_b_oiii5007_snr"] is not None
        else "N/A"
    )
    print(
        f"REPRODUCE_OK | {verdict['classification']} | {verdict['verdict_code']} | "
        f"gates={verdict['n_gates_passed']}/{verdict['n_gates_total']} | "
        f"A5007={metrics['summary']['desi_a_oiii5007_snr']:.2f}s | "
        f"B5007={metrics['summary']['desi_b_oiii5007_snr']:.2f}s | "
        f"SDSS_B5007={sdss_p_str}"
    )


if __name__ == "__main__":
    main()
