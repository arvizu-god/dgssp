"""Write ``paper/tex/numbers_auto.tex``: every number the manuscript quotes from
a machine-readable file, as a LaTeX macro.

Each macro is one lookup in one file under ``paper/data/`` or
``paper/hardware/``, formatted by a fixed rule, and carries a
``% src: <file>:<key>`` comment. Nothing is computed beyond a lookup, a unit
change (fraction to percent, ISO time to HH:MM), where named, a minimum or
maximum over a list, the last element of a stored half-open range
``[lo, hi)`` (printed as ``hi - 1``), and a list of integers printed as a
comma-separated tuple body or set body. Numbers that exist only in ``paper/notes/*.md`` go in the
hand-written ``paper/tex/numbers_manual.tex`` instead.

Naming (see ``paper/notes/style.md``):

- letters only (``\\FezJobThreeShots``, never ``\\FezJob3Shots``);
- record stems: ``NTwo`` = P-n2-M1-11, ``NThree`` = P-n3-M1-17,
  ``NThreeROne`` = P-n3-M1-17_r1, ``NThreeMTwo`` = P-n3-M2-17, ``NFour`` =
  P-n4-M1-10, ``NFourMTwo`` = P-n4-M2-02, ``SignedNFour`` = S-n4-g1-M2-00, and
  ``LOne`` / ``LTwo`` for the pinned layouts of job 3;
- ZNE values: ``...ZneClip`` is the reported value under REPORT_BOUNDS = clip
  (value and interval clipped to [P_u, 1]); ``...ZneRaw`` is the unclipped
  fit or bootstrap, used for error comparisons and for the values the gate
  removes. Never one macro for both.

Rounding is half-up on the value first rounded to 9 decimals, so a stored
3.1759999999997603 prints as 3.18 (2 dp) and 3.176 (3 dp), and 4.054999999999664
as 4.06, which is what the notes say.

Usage::

    python paper/scripts/make_numbers.py            # write the file
    python paper/scripts/make_numbers.py --check    # exit 1 if it would change
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Callable, Sequence
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "paper" / "tex" / "numbers_auto.tex"

# A path is a sequence of steps: a dict key (str), a list index (int), a filter
# on a list of dicts (dict: every item matches), or a split of a " / "-joined
# string (("split", i)) as written by check_claims.py. Two list steps take more
# than one item: ("where", {...}) keeps every match, and ("min"|"max", field)
# reduces the list to one number.
Path_ = list[Any]


# ---------------------------------------------------------------------------
# Formatting
# ---------------------------------------------------------------------------

def _dec(x: float, places: int) -> Decimal:
    q = Decimal(1).scaleb(-places)
    return Decimal(repr(round(float(x), 9))).quantize(q, rounding=ROUND_HALF_UP)


def _signed(text: str, explicit_plus: bool) -> str:
    if text.startswith("-"):
        body = text[1:]
        # -0.000 prints as 0.000
        if set(body) <= set("0."):
            return body
        return r"\ensuremath{-}" + body
    return (r"\ensuremath{+}" + text) if explicit_plus else text


def _thousands(text: str) -> str:
    head, dot, tail = text.partition(".")
    neg = head.startswith("-")
    digits = head.lstrip("-")
    if len(digits) > 4:
        groups: list[str] = []
        while digits:
            groups.insert(0, digits[-3:])
            digits = digits[:-3]
        digits = r"\,".join(groups)
    return ("-" if neg else "") + digits + dot + tail


def fmt_fixed(places: int, plus: bool = False) -> Callable[[Any], str]:
    def f(x: Any) -> str:
        return _signed(_thousands(str(_dec(x, places))), plus)
    return f


def fmt_abs(places: int) -> Callable[[Any], str]:
    def f(x: Any) -> str:
        return _thousands(str(_dec(abs(float(x)), places)))
    return f


def fmt_pct(places: int) -> Callable[[Any], str]:
    def f(x: Any) -> str:
        return _signed(str(_dec(float(x) * 100.0, places)), False)
    return f


def fmt_int(x: Any) -> str:
    if float(x) != int(float(x)):
        raise ValueError(f"not an integer: {x!r}")
    return _signed(_thousands(str(int(float(x)))), False)


def fmt_sci(places: int) -> Callable[[Any], str]:
    def f(x: Any) -> str:
        mant, exp = f"{float(x):.{places}e}".split("e")
        return rf"\ensuremath{{{mant}\times 10^{{{int(exp)}}}}}"
    return f


def fmt_str(x: Any) -> str:
    text = str(x)
    if re.search(r"[\\{}$&#^~%]", text):
        raise ValueError(f"string needs escaping: {text!r}")
    return text.replace("_", r"\_")


def fmt_token(x: Any) -> str:
    """A token from a check_claims.py string, already rounded there."""
    text = str(x).strip()
    if not re.fullmatch(r"[+-]?\d+(\.\d+)?", text):
        raise ValueError(f"not a number token: {text!r}")
    return _signed(text.lstrip("+"), text.startswith("+"))


def fmt_hhmm(x: Any) -> str:
    m = re.search(r"T(\d\d):(\d\d)", str(x))
    if not m:
        raise ValueError(f"not an ISO time: {x!r}")
    return f"{m.group(1)}:{m.group(2)}"


def fmt_hhmmss(x: Any) -> str:
    m = re.search(r"T(\d\d):(\d\d):(\d\d)", str(x))
    if not m:
        raise ValueError(f"not an ISO time: {x!r}")
    return ":".join(m.groups())


def fmt_date(x: Any) -> str:
    m = re.match(r"(\d{4}-\d\d-\d\d)", str(x))
    if not m:
        raise ValueError(f"not an ISO date: {x!r}")
    return m.group(1)


def fmt_range_last(x: Any) -> str:
    """Last element of a stored half-open range ``[lo, hi)``: prints ``hi - 1``."""
    return fmt_int(int(float(x)) - 1)


def fmt_int_list(x: Any) -> str:
    """Integers as a tuple body, e.g. ``2,1,1,\\ensuremath{-}2`` (wrap in parentheses)."""
    return ",".join(fmt_int(v) for v in x)


def fmt_scale_list(x: Any) -> str:
    """Scale factors as a set body, e.g. ``1, 1.25, 1.5`` (wrap in braces)."""
    return ", ".join(f"{float(v):g}" for v in x)


F1, F2, F3, F4, F5 = (fmt_fixed(p) for p in (1, 2, 3, 4, 5))
S2, S3 = fmt_fixed(2, plus=True), fmt_fixed(3, plus=True)
P0 = fmt_pct(0)
F0 = fmt_fixed(0)


# ---------------------------------------------------------------------------
# Lookup
# ---------------------------------------------------------------------------

_cache: dict[str, Any] = {}


def load(rel: str) -> Any:
    if rel not in _cache:
        _cache[rel] = json.loads((REPO / rel).read_text(encoding="utf-8"))
    return _cache[rel]


def _dotted(obj: Any, key: str) -> Any:
    for part in key.split("."):
        obj = obj.get(part) if isinstance(obj, dict) else None
    return obj


def walk(obj: Any, path: Sequence[Any]) -> Any:
    for step in path:
        if isinstance(step, tuple) and step[0] == "split":
            obj = str(obj).split(" / ")[step[1]]
        elif isinstance(step, tuple) and step[0] == "where":
            obj = [x for x in obj if all(x.get(k) == v for k, v in step[1].items())]
            if not obj:
                raise KeyError(f"{step}: no matches")
        elif isinstance(step, tuple) and step[0] in ("min", "max"):
            values = [float(x[step[1]]) for x in obj]
            obj = min(values) if step[0] == "min" else max(values)
        elif isinstance(step, tuple) and step[0] == "find":
            # The one list element whose dotted keys (e.g. "metrics.grid.n") match.
            hits = [x for x in obj if all(_dotted(x, k) == v for k, v in step[1].items())]
            if len(hits) != 1:
                raise KeyError(f"{step}: {len(hits)} matches")
            obj = hits[0]
        elif isinstance(step, dict):
            hits = [x for x in obj if all(x.get(k) == v for k, v in step.items())]
            if len(hits) != 1:
                raise KeyError(f"{step}: {len(hits)} matches")
            obj = hits[0]
        else:
            obj = obj[step]
    return obj


def render_path(path: Sequence[Any]) -> str:
    out = ""
    for step in path:
        if isinstance(step, tuple) and step[0] == "split":
            out += f"#{step[1]}"
        elif isinstance(step, tuple) and step[0] == "where":
            out += "[" + ",".join(f"{k}={v}" for k, v in step[1].items()) + ",*]"
        elif isinstance(step, tuple) and step[0] == "find":
            out += "[" + ",".join(f"{k}={v}" for k, v in step[1].items()) + "]"
        elif isinstance(step, tuple):
            out += f".{step[0]}({step[1]})"
        elif isinstance(step, dict):
            out += "[" + ",".join(f"{k}={v}" for k, v in step.items()) + "]"
        elif isinstance(step, int):
            out += f"[{step}]"
        elif re.fullmatch(r"[A-Za-z_][\w=.\-]*", step) and "." not in step:
            out += ("." if out else "") + step
        else:
            out += f'["{step}"]'
    return out


# ---------------------------------------------------------------------------
# The macros
# ---------------------------------------------------------------------------

D = "paper/data/"
HW1, HW2, HW3 = D + "hw_summary.json", D + "hw_summary_2026-10-28.json", D + "hw_summary_2026-10-29.json"
FIT = D + "hw_alpha_exec_2026-10-25/fit.json"
AR = D + "alpha_robustness.json"
SC = D + "scorecard_2026-10-29.json"
CJ = D + "hw_crossjob.json"
CC = D + "claims_check.json"
SIM = D + "sim_summary.json"
ZT = D + "zne_theory.json"
RBD = D + "report_bounds_diff.json"
USAGE = "paper/hardware/usage.json"
PREREG = "paper/hardware/preregistration_2026-10-29.json"
JOBS3 = "paper/hardware/jobs_2026-10-29.json"
DESIGN = "paper/hardware/design_job3.json"

Spec = tuple[str, str, Sequence[Any], Callable[[Any], str]]
SPECS: list[Spec] = []
SECTIONS: list[tuple[int, str]] = []


def section(title: str) -> None:
    SECTIONS.append((len(SPECS), title))


def add(name: str, rel: str, path: Sequence[Any], fmt: Callable[[Any], str]) -> None:
    SPECS.append((name, rel, list(path), fmt))


def claim(name: str, cid: str, i: int, fmt: Callable[[Any], str] = fmt_token) -> None:
    add(name, CC, ["claims", {"id": cid}, "recomputed", ("split", i)], fmt)


# --- Jobs and device -------------------------------------------------------
section("Jobs and device (ibm_fez)")
for word, rel in (("One", HW1), ("Two", HW2), ("Three", HW3)):
    c = ["config"]
    add(f"FezJob{word}Id", rel, c + ["job_id"], fmt_str)
    add(f"FezJob{word}Shots", rel, c + ["shots"], fmt_int)
    add(f"FezJob{word}Pubs", rel, c + ["circuits"], fmt_int)
    add(f"FezJob{word}TotalShots", rel, c + ["total_shots"], fmt_int)
    add(f"FezJob{word}QpuSeconds", rel, c + ["qpu_charged_s"], fmt_int)
    add(f"FezJob{word}QpuEstimateSeconds", rel, c + ["qpu_estimate_s"], F1)
    add(f"FezJob{word}QubitsUsed", rel, c + ["qubits_used"], fmt_int)
    add(f"FezJob{word}CreatedDate", rel, c + ["created_utc"], fmt_date)
    add(f"FezJob{word}CreatedTime", rel, c + ["created_utc"], fmt_hhmm)
    add(f"FezJob{word}RunDate", rel, c + ["running_utc"], fmt_date)
    add(f"FezJob{word}RunStart", rel, c + ["running_utc"], fmt_hhmm)
    add(f"FezJob{word}RunEnd", rel, c + ["finished_utc"], fmt_hhmm)
    add(f"FezJob{word}TwirlShotsPerRandomization", rel,
        c + ["twirling_shots_per_randomization"], fmt_int)
    add(f"FezJob{word}ZneBootstrap", rel, c + ["zne_bootstrap"], fmt_int)
    add(f"FezJob{word}CodeCommit", rel, c + ["code_commit"], fmt_str)
add("FezNumQubits", HW1, ["config", "num_qubits"], fmt_int)
add("FezOptLevel", HW1, ["config", "optimization_level"], fmt_int)
add("FezSeedMin", HW1, ["config", "seed_min"], fmt_int)
add("FezSeedMax", HW1, ["config", "seed_max_inclusive"], fmt_int)
add("FezTwirlRandomizations", HW1, ["config", "twirling_randomizations"], fmt_int)
add("FezProbeId", USAGE, ["dbf9tu7gdj9s73fn4u40", "job_id"], fmt_str)
add("FezProbeQpuSeconds", CJ, ["qpu", "jobs", "dbf9tu7gdj9s73fn4u40"], fmt_int)
add("FezTotalQpuSeconds", CJ, ["qpu", "total_seconds"], fmt_int)
for pkg, name in (("qiskit", "QiskitVersion"), ("qiskit-ibm-runtime", "QiskitRuntimeVersion"),
                  ("qiskit-aer", "QiskitAerVersion"), ("mitiq", "MitiqVersion"),
                  ("numpy", "NumpyVersion"), ("scipy", "ScipyVersion")):
    add(name, HW1, ["config", "packages", pkg], fmt_str)

# --- Noise-model factor alpha ------------------------------------------------
section("Noise-model factor (job 1 fit; robustness)")
fa = ["fits", "all"]
add("AlphaHatAll", FIT, fa + ["alpha"], F2)
add("AlphaHatAllExact", FIT, fa + ["alpha"], F3)
add("AlphaHatAllLo", FIT, fa + ["ci_scaled", 0], F2)
add("AlphaHatAllHi", FIT, fa + ["ci_scaled", 1], F2)
add("AlphaHatAllLoExact", FIT, fa + ["ci_scaled", 0], F3)
add("AlphaHatAllHiExact", FIT, fa + ["ci_scaled", 1], F3)
add("AlphaHatAllChiSq", FIT, fa + ["chi2_min"], F1)
add("AlphaHatAllDof", FIT, fa + ["dof"], fmt_int)
add("AlphaHatAllChiSqRed", FIT, fa + ["chi2_red"], F2)
add("AlphaFitPubs", FIT, fa + ["n_pubs"], fmt_int)
add("AlphaFitBootstrap", FIT, fa + ["B"], fmt_int)
add("AlphaFitSimSeed", FIT, ["seed_simulator"], fmt_int)
add("AlphaLambdaOne", FIT, ["fits", "lambda1", "alpha"], F2)
add("AlphaLambdaThree", FIT, ["fits", "lambda3", "alpha"], F2)
add("AlphaLambdaOneChiSqRed", FIT, ["fits", "lambda1", "chi2_red"], F1)
add("AlphaLambdaThreeChiSqRed", FIT, ["fits", "lambda3", "chi2_red"], F1)
va, v2, vr = ["variants", "all"], ["variants", "2q"], ["variants", "readout"]
add("AlphaLooMin", AR, va + ["all", "loo_range", 0], F2)
add("AlphaLooMax", AR, va + ["all", "loo_range", 1], F2)
add("AlphaHatTwoQ", AR, v2 + ["all", "alpha"], F2)
add("AlphaHatTwoQExact", AR, v2 + ["all", "alpha"], F3)
add("AlphaHatTwoQLo", AR, v2 + ["all", "ci_scaled", 0], F2)
add("AlphaHatTwoQHi", AR, v2 + ["all", "ci_scaled", 1], F2)
add("AlphaHatTwoQChiSqRed", AR, v2 + ["all", "chi2_red"], F2)
add("AlphaTwoQDeltaChiSq", AR, v2 + ["delta_chi2_vs_all"], F1)
add("AlphaTwoQLambdaOne", AR, v2 + ["lambda1", "alpha"], F2)
add("AlphaTwoQLambdaThree", AR, v2 + ["lambda3", "alpha"], F2)
add("AlphaReadoutGridEdge", AR, vr + ["all", "alpha"], F0)
add("AlphaReadoutChiSqRed", AR, vr + ["all", "chi2_red"], F1)
oos = ["out_of_sample_job2"]
add("JobTwoRmsAllExecCal", AR, va + oos + ["lambda1_rms"], F3)
add("JobTwoRmsAllExecCalWithout", AR, va + oos + ["lambda1_rms_without_failure"], F3)
add("JobTwoRmsTwoQExecCal", AR, v2 + oos + ["lambda1_rms"], F3)
add("JobTwoRmsTwoQExecCalWithout", AR, v2 + oos + ["lambda1_rms_without_failure"], F3)
dep = ["depth"]
add("AlphaRSlope", AR, dep + ["alpha_r_vs_2q", "slope_per_100_2q"], F2)
add("AlphaRSlopeLo", AR, dep + ["alpha_r_vs_2q", "slope_per_100_2q_ci", 0], F2)
add("AlphaRSlopeHi", AR, dep + ["alpha_r_vs_2q", "slope_per_100_2q_ci", 1], S2)
add("AlphaRTrendChiSqRed", AR, dep + ["alpha_r_vs_2q", "chi2_red"], F2)
add("ExponentSlope", AR, dep + ["exponent_vs_2q", "slope_per_100_2q"], F2)
add("ExponentSlopeLo", AR, dep + ["exponent_vs_2q", "slope_per_100_2q_ci", 0], F2)
add("ExponentSlopeHi", AR, dep + ["exponent_vs_2q", "slope_per_100_2q_ci", 1], F2)
add("AlphaRSplitDiff", AR, dep + ["alpha_r_split", "difference"], F2)
add("ExponentSplitDiff", AR, dep + ["exponent_split", "difference"], F2)
add("ExponentSplitZ", AR, dep + ["exponent_split", "z"], F1)
add("ResidualRms", AR, ["residuals", "rms"], F3)
add("ResidualMaxAbs", AR, ["residuals", "max_abs"], fmt_abs(3))
add("ResidualChiSqRed", AR, ["residuals", "chi2_red"], F1)
dd = ["day_to_day"]
add("AlphaRDayOneNTwo", AR, dd + ["alpha_r", "2026-10-25"], F2)
add("AlphaRDayTwoNTwo", AR, dd + ["alpha_r", "2026-10-28"], F2)
add("AlphaRDayOneNTwoLo", AR, dd + ["alpha_r_ci_scaled", "2026-10-25", 0], F2)
add("AlphaRDayOneNTwoHi", AR, dd + ["alpha_r_ci_scaled", "2026-10-25", 1], F2)
add("AlphaRDayTwoNTwoLo", AR, dd + ["alpha_r_ci_scaled", "2026-10-28", 0], F2)
add("AlphaRDayTwoNTwoHi", AR, dd + ["alpha_r_ci_scaled", "2026-10-28", 1], F2)
add("AlphaRDayDiff", AR, dd + ["difference"], S2)
add("AlphaRDayDiffLo", AR, dd + ["difference_ci_bootstrap", 0], F2)
add("AlphaRDayDiffHi", AR, dd + ["difference_ci_bootstrap", 1], S2)
trend: Path_ = dep + ["rows", ("where", {"in_trend": True})]
add("AlphaRTrendRecords", AR, dep + ["alpha_r_vs_2q", "n"], fmt_int)
add("AlphaRTrendMin", AR, trend + [("min", "alpha_r")], F2)
add("AlphaRTrendMax", AR, trend + [("max", "alpha_r")], F2)
add("AlphaHatTwoQLoExact", AR, v2 + ["all", "ci_scaled", 0], F3)
add("AlphaHatTwoQHiExact", AR, v2 + ["all", "ci_scaled", 1], F3)

# --- Layer fidelity -----------------------------------------------------------
section("Layer fidelity (reported, not tested)")
lf = ["reported_untested", "layer_fidelity"]
for word, path in (("One", ["days_1_2", "2026-10-25"]), ("Two", ["days_1_2", "2026-10-28"]),
                   ("Three", ["day_3"])):
    add(f"EplgDay{word}", SC, lf + path + ["eplg"], F5)
    add(f"EplgRatioDay{word}", SC, lf + path + ["ratio_eplg_to_device_cz"], F2)
    add(f"MedianCzDay{word}", SC, lf + path + ["device_cz_median"], fmt_sci(2))
    add(f"LfAgeHoursDay{word}", SC, lf + path + ["lf_age_at_run_h"], F1)
# EPLG over the process infidelity implied by the same chain's isolated CZ errors
# (alpha_robustness.md §5; jobs 1 and 2 only, the layered block has no job-3 entry).
for word, date in (("One", "2026-10-25"), ("Two", "2026-10-28")):
    add(f"EplgChainRatioDay{word}", AR,
        ["layered", "days", date, "ratio_eplg_to_chain_isolated_process"], F2)

# --- Job 1 (odd grid) --------------------------------------------------------
section("Job 1, odd grid, per record (lambda = 1 unless stated)")
STEMS = {
    "P-n2-M1-11": "NTwo", "P-n3-M1-17": "NThree", "P-n3-M1-17_r1": "NThreeROne",
    "P-n3-M1-17_r3": "NThreeRThree", "P-n3-M2-17": "NThreeMTwo", "P-n4-M1-10": "NFour",
    "P-n4-M1-10_r1": "NFourROne", "P-n4-M1-10_r2": "NFourRTwo", "P-n4-M1-10_r4": "NFourRFour",
    "P-n4-M2-02": "NFourMTwo", "S-n4-g1-M2-00": "SignedNFour", "P-n2-M2-03": "NTwoMTwo",
    "P-n2-M0-06": "NTwoMZero", "P-n3-M0-06": "NThreeMZero", "P-n4-M0-09": "NFourMZero",
}
for key, stem in STEMS.items():
    rec = ["records", {"key": key}]
    add(f"JobOne{stem}TwoQ", HW1, rec + ["two_q_count"], fmt_int)
    add(f"JobOne{stem}Psol", HW1, rec + ["hardware"], F3)
    add(f"JobOne{stem}PsolLo", HW1, rec + ["hardware_lo"], F3)
    add(f"JobOne{stem}PsolHi", HW1, rec + ["hardware_hi"], F3)
    add(f"JobOne{stem}Ideal", HW1, rec + ["p_ideal"], F3)
    add(f"JobOne{stem}Status", HW1, rec + ["zne_status"], fmt_str)
    if "M0" not in key and key != "P-n2-M2-03":
        add(f"JobOne{stem}Kept", HW1, rec + ["kept_hardware"], F3)
        add(f"JobOne{stem}KeptPct", HW1, rec + ["kept_hardware"], P0)
        add(f"JobOne{stem}KeptPctTenths", HW1, rec + ["kept_hardware"], fmt_pct(1))
    if "M0" in key:
        add(f"JobOne{stem}TvRaw", HW1, rec + ["tv_raw"], F3)
        add(f"JobOne{stem}TvClip", HW1, rec + ["tv_pointwise_clip"], F3)
        add(f"JobOne{stem}TvSimplex", HW1, rec + ["tv_pointwise_simplex"], F4)
rec = ["records", {"key": "P-n2-M1-11"}]
add("JobOneNTwoZneClip", HW1, rec + ["zne_reported"], F3)
add("JobOneNTwoZneClipLo", HW1, rec + ["zne_reported_lo"], F3)
add("JobOneNTwoZneClipHi", HW1, rec + ["zne_reported_hi"], F3)
add("JobOneNTwoZneRawHi", RBD, ["json", HW1, "changes", {"path": "records[0].zne_reported_hi"}, "old"], F3)
add("JobOneNTwoMitiq", HW1, rec + ["mitiq"], F3)
add("JobOneNTwoTvRaw", HW1, rec + ["tv_raw"], F3)
add("JobOneNTwoTvClip", HW1, rec + ["tv_pointwise_clip"], F3)
for key, stem in (("P-n3-M2-17", "NThreeMTwo"), ("P-n4-M2-02", "NFourMTwo"),
                  ("P-n4-M1-10_r2", "NFourRTwo"), ("P-n3-M1-17_r3", "NThreeRThree")):
    add(f"JobOne{stem}ZneRaw", HW1, ["records", {"key": key}, "zne_value"], F1)
for key, stem in (("P-n3-M2-17", "NThreeMTwo"), ("P-n4-M1-10_r2", "NFourRTwo"),
                  ("P-n3-M1-17_r3", "NThreeRThree")):
    rec = ["records", {"key": key}]
    add(f"JobOne{stem}Mitiq", HW1, rec + ["mitiq"], F3)
    add(f"JobOne{stem}MitiqLo", HW1, rec + ["mitiq_lo"], F3)
    add(f"JobOne{stem}MitiqHi", HW1, rec + ["mitiq_hi"], F3)
st = ["statuses"]
add("JobOneCountResolved", HW1, st + ["resolved"], fmt_int)
add("JobOneCountIdentifiedNotResolved", HW1, st + ["identified, not resolved"], fmt_int)
add("JobOneCountNotIdentifiable", HW1, st + ["not identifiable"], fmt_int)
add("JobOneCountNoSignal", HW1, st + ["no signal"], fmt_int)
bands = ["survival", "bands"]
add("BandMeasuredLower", HW1, bands + ["measured", "lower"], fmt_int)
add("BandMeasuredUpper", HW1, bands + ["measured", "upper"], fmt_int)
add("BandAlphaOneLower", HW1, bands + ["alpha_1", "lower"], fmt_int)
add("BandAlphaOneUpper", HW1, bands + ["alpha_1", "upper"], fmt_int)
add("BandAlphaHatLower", HW1, bands + ["alpha_hat", "lower"], fmt_int)
add("BandAlphaHatUpper", HW1, bands + ["alpha_hat", "upper"], fmt_int)
med = ["survival", "medians", "alpha_1"]
add("JobOneMedianTwoQError", HW1, med + ["two_qubit"], fmt_sci(2))
add("JobOneMedianOneQError", HW1, med + ["one_qubit"], fmt_sci(2))
for i, key in enumerate(("P-n2-M1-11", "P-n3-M2-17")):
    stem = STEMS[key]
    add(f"JobOneDrift{stem}Z", HW1, ["drift", i, "z"], F2)
    add(f"JobOneDrift{stem}P", HW1, ["drift", i, "tv_p_value"], F2)
# Session 3 (Sect. 7): P_u of the records the prose names (exact fractions: 4 decimals
# where 3 would round), and the folded points of P-n3-M2-17 that Mitiq floors.
for key, stem, fmt in (("P-n2-M1-11", "NTwo", F3), ("P-n3-M1-17", "NThree", F3),
                       ("P-n3-M2-17", "NThreeMTwo", F3), ("P-n4-M1-10", "NFour", F4),
                       ("P-n4-M2-02", "NFourMTwo", F3)):
    add(f"JobOne{stem}Pu", HW1, ["records", {"key": key}, "p_uniform"], fmt)
rec = ["records", {"key": "P-n3-M2-17"}, "detail", "hardware"]
add("JobOneNThreeMTwoLambdaThree", HW1, rec + [1], F3)
add("JobOneNThreeMTwoLambdaFive", HW1, rec + [2], F3)
mvh = ["model_vs_hardware", "p_solution", "alpha_1", "all"]
add("JobOneModelDevAllPubs", HW1, mvh + ["mean_signed"], F3)
add("JobOneModelPubsWithSignal", HW1, mvh + ["n"], fmt_int)
add("JobOneModelPubsBelow", HW1, mvh + ["n_negative"], fmt_int)

# --- Job 2 (gentle grid) ------------------------------------------------------
section("Job 2, gentle grid, per record")
for key in ("P-n2-M1-11", "P-n3-M1-17", "P-n3-M1-17_r1", "P-n3-M2-17"):
    stem = STEMS[key]
    rec = ["records", {"key": key}]
    add(f"JobTwo{stem}TwoQ", HW2, rec + ["two_q_count"], fmt_int)
    add(f"JobTwo{stem}Psol", HW2, rec + ["hardware"], F3)
    add(f"JobTwo{stem}PsolLo", HW2, rec + ["hardware_lo"], F3)
    add(f"JobTwo{stem}PsolHi", HW2, rec + ["hardware_hi"], F3)
    add(f"JobTwo{stem}Status", HW2, rec + ["zne_status"], fmt_str)
    add(f"JobTwo{stem}Mitiq", HW2, rec + ["mitiq"], F3)
    if key != "P-n3-M2-17":
        add(f"JobTwo{stem}ZneClip", HW2, rec + ["zne_reported"], F3)
        add(f"JobTwo{stem}ZneClipLo", HW2, rec + ["zne_reported_lo"], F3)
        add(f"JobTwo{stem}ZneClipHi", HW2, rec + ["zne_reported_hi"], F3)
for i, key in ((0, "P-n2-M1-11"), (2, "P-n3-M1-17")):
    add(f"JobTwo{STEMS[key]}ZneRawHi", RBD,
        ["json", HW2, "changes", {"path": f"records[{i}].zne_reported_hi"}, "old"], F3)
rec = ["records", {"key": "P-n3-M2-17"}]
add("JobTwoNThreeMTwoMitiqLo", HW2, rec + ["mitiq_lo"], fmt_sci(1))
add("JobTwoNThreeMTwoMitiqHi", HW2, rec + ["mitiq_hi"], fmt_sci(1))
add("JobTwoNThreeMTwoTvClip", HW2, rec + ["tv_pointwise_clip"], F3)
for i, key in enumerate(("P-n2-M1-11", "P-n3-M2-17")):
    add(f"JobTwoDrift{STEMS[key]}Z", HW2, ["drift", i, "z"], F2)
    add(f"JobTwoDrift{STEMS[key]}P", HW2, ["drift", i, "tv_p_value"], F2)
mvh = ["model_vs_hardware", "p_solution", "alpha_1", "all"]
add("JobTwoModelDevAllPubs", HW2, mvh + ["mean_signed"], F3)
# Session 3 (Sect. 7.5, 7.2): pointwise distances of the resolved job-2 records, and the
# a priori survival test on job 2 (status agreement at alpha = 1 and alpha-hat).
for key in ("P-n2-M1-11", "P-n3-M1-17", "P-n3-M1-17_r1"):
    rec = ["records", {"key": key}]
    add(f"JobTwo{STEMS[key]}TvRaw", HW2, rec + ["tv_raw"], F3)
    add(f"JobTwo{STEMS[key]}TvClip", HW2, rec + ["tv_pointwise_clip"], F3)
ag = ["survival", "identifiable_agreement"]
add("SurvivalJobTwoAgreementAlphaOne", HW2, ag + ["alpha_1", "agree"], fmt_int)
add("SurvivalJobTwoAgreementAlphaHat", HW2, ag + ["alpha_hat", "agree"], fmt_int)
add("SurvivalJobTwoRecords", HW2, ag + ["alpha_1", "of"], fmt_int)

# Session 8 (Appendices D, E): the drift tests of every job (D_TV between the two copies,
# its bootstrap interval, the shot-noise null) and the pointwise distances of every
# job-1 and job-2 record with signal. Lookups only; names that exist above are skipped.
section("Appendices: drift tests (jobs 1-3) and pointwise D_TV per record (jobs 1-2)")
_have = {spec[0] for spec in SPECS}


def add_new(name: str, rel: str, path: Sequence[Any], fmt: Callable[[Any], str]) -> None:
    if name not in _have:
        add(name, rel, path, fmt)


for word, rel in (("One", HW1), ("Two", HW2), ("Three", HW3)):
    for i, stem in enumerate(("NTwo", "NThreeMTwo")):
        dr = ["drift", i]
        add_new(f"Job{word}Drift{stem}P", rel, dr + ["tv_p_value"], F2)
        add_new(f"Job{word}Drift{stem}Tv", rel, dr + ["tv"], F3)
        add_new(f"Job{word}Drift{stem}TvLo", rel, dr + ["tv_ci", 0], F3)
        add_new(f"Job{word}Drift{stem}TvHi", rel, dr + ["tv_ci", 1], F3)
        add_new(f"Job{word}Drift{stem}TvNull", rel, dr + ["tv_null_mean"], F3)
for word, rel, keys in (("One", HW1, [k for k in STEMS if "M0" not in k and k != "P-n2-M2-03"]),
                        ("Two", HW2, ["P-n2-M1-11", "P-n3-M1-17", "P-n3-M1-17_r1", "P-n3-M2-17"])):
    for key in keys:
        rec = ["records", {"key": key}]
        add_new(f"Job{word}{STEMS[key]}TvRaw", rel, rec + ["tv_raw"], F3)
        add_new(f"Job{word}{STEMS[key]}TvClip", rel, rec + ["tv_pointwise_clip"], F3)
        add_new(f"Job{word}{STEMS[key]}TvSimplex", rel, rec + ["tv_pointwise_simplex"], F3)
# Appendix C: the alpha fit on each scale factor alone (intervals, PUB counts, lambda = 5).
for word, sub in (("One", "lambda1"), ("Three", "lambda3"), ("Five", "lambda5")):
    fs = ["fits", sub]
    add_new(f"AlphaLambda{word}", FIT, fs + ["alpha"], F2)
    add_new(f"AlphaLambda{word}Lo", FIT, fs + ["ci_scaled", 0], F2)
    add_new(f"AlphaLambda{word}Hi", FIT, fs + ["ci_scaled", 1], F2)
    add_new(f"AlphaLambda{word}ChiSqRed", FIT, fs + ["chi2_red"], F1)
    add_new(f"AlphaLambda{word}Pubs", FIT, fs + ["n_pubs"], fmt_int)
# Appendix G: P-n3-M2-17 on job 1 against the alpha-hat model (signal kept).
add_new("JobOneNThreeMTwoKeptModelAlpha", HW1, ["records", {"key": "P-n3-M2-17"}, "kept_model_alpha"], F3)
# Appendix G: the thresholds of Q7's categories, as pre-registered.
add_new("QSevenRandomK", PREREG, ["criteria", {"id": "Q7"}, "random_k_sigma"], fmt_fixed(0))
add_new("QSevenFineThreshold", PREREG, ["criteria", {"id": "Q7"}, "fine_threshold"], F2)

# --- Claims recomputed by check_claims.py -----------------------------------
section("Recomputed by check_claims.py (pre-rounded tokens)")
claim("JobOneMitiqDiffNTwo", "R1a", 0)
claim("JobTwoMitiqDiffNTwo", "R1b", 0)
claim("JobTwoMitiqDiffNThree", "R1b", 1)
claim("JobTwoMitiqDiffNThreeROne", "R1b", 2)
claim("PointwiseMZeroRatioClip", "R2", 3)
claim("PointwiseMZeroRatioSimplex", "R2", 4)
claim("SurvivalAlphaHatLargestGap", "R3", 0)
claim("NThreeMTwoDayGapSigma", "R4", 0)
claim("SimRecoveryPlannedNTwo", "R5", 0)
claim("SimRecoveryPlannedNThree", "R5", 1)
claim("SimRecoveryPlannedNFour", "R5", 2)
claim("SimRecoveryPlannedNThreeExact", "R5x", 0)
claim("SimSweepNFourNoisyROne", "R6", 0)
claim("SimSweepNFourNoisyRTwo", "R6", 1)
claim("SimSweepNFourNoisyRThree", "R6", 2)
claim("SimSweepNFourNoisyRFour", "R6", 3)
claim("JobOneModelDevDistinct", "R10a", 0)
claim("JobOneDistinctCircuits", "R10a", 1)
claim("JobTwoModelDevDistinct", "R10a", 2)
claim("JobTwoDistinctCircuits", "R10a", 3)
claim("JobOneDriftCopies", "R10b", 1)
claim("PointwiseCoinTossLower", "A", 0)
claim("PointwiseCoinTossRecords", "A", 1)
claim("PointwiseCoinTossHigher", "A", 2)
claim("PointwiseCoinTossMax", "A", 3)
claim("SimStrictOutOfRange", "B", 0)
claim("SimStrictFits", "B", 1)
claim("SimStrictMaxValue", "B", 3)
claim("SimReportedOutOfRange", "B3", 0)
claim("SimStrictMedianBias", "B4", 0)
claim("SimRelaxedExtraOutOfRange", "B2", 0)
claim("SimRelaxedMaxValue", "B2", 1)
claim("SurvivalAlphaOneAgreement", "D2", 0)
claim("SurvivalRecords", "D2", 1)
claim("SurvivalAlphaHatAgreement", "D", 1)
claim("JobOneTvShotFloorGap", "G1", 0)
claim("JobOneTvHwModelAlphaHat", "G1", 1)
claim("JobOneTvShotFloor", "G1", 2)
claim("JobTwoTvHwModelAlphaHat", "G2", 0)
claim("JobTwoTvShotFloor", "G2", 1)
claim("JobTwoTvFloorRatio", "G2", 2)
claim("JobTwoAlphaHatDevNTwo", "H.P-n2-M1-11", 0)
claim("JobTwoAlphaHatDevNThreeMTwo", "H.P-n3-M2-17", 0)
claim("JobTwoAlphaHatDevNThree", "H.P-n3-M1-17", 0)
claim("JobTwoAlphaHatDevNThreeROne", "H.P-n3-M1-17_r1", 0)
claim("JobTwoAlphaHatMaxOk", "H.max", 0)
claim("OddGridNThreeLambdaThree", "J", 0)
claim("OddGridNThreeLambdaThreeZ", "J", 2)
claim("NFourMTwoLambdaFiveZ", "K", 0)
claim("NFourMTwoChiSqRed", "K", 1)
claim("FalseInformativeExpected", "K2", 1)
claim("SimSweepResolvedChiSqRed", "K3", 0)
claim("JobOneNFourSigma", "S2", 0)
claim("JobOneNFourMTwoSigma", "S2", 1)
claim("JobOneSignedNFourSigma", "S2", 2)
claim("JobThreeDriftNTwoZ", "J3.drift", 0)
claim("JobThreeDriftNThreeMTwoZ", "J3.drift", 1)

# --- Job 3 (pre-registered): scorecard ---------------------------------------
section("Job 3 (pre-registered): scorecard verdicts and numbers")
q = ["questions"]
add("PreregShaShort", SC, ["preregistration", "sha256"], lambda x: fmt_str(str(x)[:12]))
add("PreregManifestShaShort", SC, ["manifest_sha256"], lambda x: fmt_str(str(x)[:12]))
add("PreregCreatedTime", PREREG, ["created_utc"], fmt_hhmmss)
add("PreregCalibrationTime", PREREG, ["calibration", "timestamp"], fmt_hhmm)
add("JobThreeSubmittedTime", JOBS3, ["jobs", 0, "submitted_utc"], fmt_hhmmss)
add("JobThreeCreatedTime", USAGE, ["dbi285dep8hs73an3gpg", "metrics", "timestamps", "created"],
    fmt_hhmmss)
add("JobThreeExecCalibrationTime", HW3, ["config", "calibration_exec"], fmt_hhmm)
q1 = q + ["Q1"]
add("QOneThreshold", SC, q1 + ["threshold_abs"], F2)
for word, s in (("Fitted", "fitted"), ("Oos", "out_of_sample")):
    p = q1 + ["sets", s]
    add(f"QOne{word}Rms", SC, p + ["rms"], F3)
    add(f"QOne{word}Max", SC, p + ["max_abs"], F3)
    add(f"QOne{word}NOut", SC, p + ["n_out"], fmt_int)
    add(f"QOne{word}N", SC, p + ["n"], fmt_int)
    add(f"QOne{word}Verdict", SC, p + ["verdict"], fmt_str)
q2 = q + ["Q2"]
add("QTwoMargin", SC, q2 + ["margin"], F3)
for word, s in (("Oos", "out_of_sample"), ("Fitted", "fitted")):
    p = q2 + ["sets", s]
    add(f"QTwo{word}RmsAll", SC, p + ["rms", "all"], F3)
    add(f"QTwo{word}RmsTwoQ", SC, p + ["rms", "2q"], F3)
    add(f"QTwo{word}Verdict", SC, p + ["verdict"], fmt_str)
add("QThreeVerdict", SC, q + ["Q3", "verdict"], fmt_str)
add("QThreeOddStatus", SC, q + ["Q3", "odd_status"], fmt_str)
add("QThreeGentleStatus", SC, q + ["Q3", "gentle_status"], fmt_str)
add("QThreePredictedOddStatus", SC, q + ["Q3", "predicted", "odd_status"], fmt_str)
q4 = q + ["Q4"]
add("QFourRelSeMax", DESIGN, ["criteria", {"id": "Q4"}, "parts", "Q4a",
                             "eligible_max_predicted_relative_se"], F1)
add("QFourWindowLo", SC, q4 + ["Q4a", "window", 0], F2)
add("QFourWindowHi", SC, q4 + ["Q4a", "window", 1], F2)
for word, key, grid in (("NTwoGentle", "P-n2-M1-11_L1", "gentle"), ("NTwoRule", "P-n2-M1-11_L1", "rule"),
                        ("NThreeROneGentle", "P-n3-M1-17_r1_L1", "gentle")):
    add(f"QFourARatio{word}", SC, q4 + ["Q4a", "rows", {"key": key, "grid": grid}, "ratio_q4a"], F3)
    add(f"QFourBRatio{word}", CJ, ["error_formula", "pre_registered_job_3", "forecast_ratios_eligible",
                                   f"{key}/{grid}"], F3)
add("QFourCObserved", SC, q4 + ["Q4c", "observed"], F3)
add("QFourCPredicted", SC, q4 + ["Q4c", "predicted"], F3)
add("QFourCTolerancePct", SC, q4 + ["Q4c", "tolerance_rel"], P0)
q5 = q + ["Q5"]
add("QFiveMatches", SC, q5 + ["matches"], fmt_int)
add("QFiveN", SC, q5 + ["n"], fmt_int)
add("QFiveExpected", SC, q5 + ["expected"], F1)
q6 = q + ["Q6"]
add("QSixChiSqRed", SC, q6 + ["chi2_red_differences"], F2)
add("QSixShiftDayOne", SC, q6 + ["shifts", "2026-10-25", "shift"], F3)
add("QSixShiftDayTwo", SC, q6 + ["shifts", "2026-10-28", "shift"], F3)
add("QSixBetweenChiSqRed", SC, q6 + ["chi2_red_between"], F2)
add("QSixSpearman", SC, q6 + ["spearman", "rho"], F2)
add("QSixN", SC, q6 + ["n"], fmt_int)
add("QSixVerdict", SC, q6 + ["verdict"], fmt_str)
q7 = q + ["Q7", "layouts"]
for lay in ("L1", "L2"):
    w = "LOne" if lay == "L1" else "LTwo"
    add(f"QSeven{w}Observed", SC, q7 + [lay, "observed"], F3)
    add(f"QSeven{w}Predicted", SC, q7 + [lay, "predicted"], F3)
    add(f"QSeven{w}Z", SC, q7 + [lay, "z_above_random"], F1)
    add(f"QSeven{w}Category", SC, q7 + [lay, "category"], fmt_str)
add("QSevenSentence", SC, q + ["Q7", "sentence"], fmt_str)
q8 = q + ["Q8"]
add("QEightVerdict", SC, q8 + ["verdict"], fmt_str)
add("QEightStatus", SC, q8 + ["status"], fmt_str)
add("QEightLambdaOne", SC, q8 + ["reported_value"], F3)
add("QEightIdeal", SC, q8 + ["p_ideal"], F3)
add("QEightPredictedZneClip", SC, q8 + ["predicted", "reported_value"], F3)
q9 = q + ["Q9"]
add("QNineDayOneResidual", SC, q9 + ["day1", "residual"], S3)
add("QNineDayOneZ", SC, q9 + ["day1", "z"], fmt_fixed(1, plus=True))
add("QNineDayThreeResidual", SC, q9 + ["residual"], S3)
add("QNineDayThreeZ", SC, q9 + ["z"], fmt_fixed(1, plus=True))

section("Job 3: lambda = 1 against the pre-registered prediction (Q1) and alpha_r (Q6)")
LAM1 = (("fitted", "P-n2-M1-11_L1", "NTwoLOne"), ("fitted", "P-n3-M1-17_L1", "NThreeLOne"),
        ("fitted", "P-n3-M1-17_r1_L1", "NThreeROneLOne"), ("fitted", "P-n4-M1-10_r1_L1", "NFourROneLOne"),
        ("fitted", "P-n4-M1-10_r2_L1", "NFourRTwoLOne"), ("out_of_sample", "P-n2-M1-11_L2", "NTwoLTwo"),
        ("out_of_sample", "P-n3-M1-17_L2", "NThreeLTwo"), ("out_of_sample", "P-n3-M1-17_r1_L2", "NThreeROneLTwo"))
for s_, key, w in LAM1:
    rp: Path_ = ["questions", "Q1", "sets", s_, "records", key]
    add(f"JobThree{w}Observed", SC, rp + ["observed"], F3)
    add(f"JobThree{w}Predicted", SC, rp + ["predicted"], F3)
    add(f"JobThree{w}Deviation", SC, rp + ["deviation"], S3)
ALPHAR = LAM1 + (("layout_test", "P-n3-M2-17_L1", "NThreeMTwoLOne"),
                 ("layout_test", "P-n3-M2-17_L2", "NThreeMTwoLTwo"))
for _, key, w in ALPHAR:
    ap: Path_ = ["questions", "Q6", "rows", {"key": key}]
    add(f"AlphaRRef{w}", SC, ap + ["alpha_ref"], F2)
    add(f"AlphaRDayThree{w}", SC, ap + ["alpha_day3"], F2)
    add(f"AlphaRChange{w}", SC, ap + ["difference"], S2)

section("Job 3: same-job grid fits (Clip = reported; Raw = unclipped)")
GF = [("NTwoLOneGentle", "P-n2-M1-11_L1", "gentle"), ("NTwoLOneRule", "P-n2-M1-11_L1", "rule"),
      ("NThreeLOneOdd", "P-n3-M1-17_L1", "odd"), ("NThreeLOneGentle", "P-n3-M1-17_L1", "gentle"),
      ("NThreeROneLOneGentle", "P-n3-M1-17_r1_L1", "gentle"),
      ("NFourROneLOneGentle", "P-n4-M1-10_r1_L1", "gentle")]
for word, key, grid in GF:
    gp: Path_ = ["grid_fits", {"key": key, "grid_name": grid}]
    add(f"JobThree{word}Status", SC, gp + ["status"], fmt_str)
    add(f"JobThree{word}ZneClip", SC, gp + ["reported_value"], F3)
    add(f"JobThree{word}SeBootRaw", SC, gp + ["se_boot"], F3)
    add(f"JobThree{word}SeFormulaRaw", SC, gp + ["se_formula"], F3)
    if grid != "odd" and key != "P-n4-M1-10_r1_L1":
        add(f"JobThree{word}ZneClipLo", SC, gp + ["reported_lo"], F3)
        add(f"JobThree{word}ZneClipHi", SC, gp + ["reported_hi"], F3)
        add(f"JobThree{word}ZneRawHi", SC, gp + ["ci", 1], F3)
    else:
        add(f"JobThree{word}ZneRaw", SC, gp + ["value"], F3)
add("JobThreeNTwoIdeal", SC, ["grid_fits", {"key": "P-n2-M1-11_L1", "grid_name": "gentle"}, "p_ideal"], F3)
add("JobThreeNThreeIdeal", SC, ["grid_fits", {"key": "P-n3-M1-17_L1", "grid_name": "gentle"}, "p_ideal"], F3)
add("JobThreeNThreeROneIdeal", SC, ["grid_fits", {"key": "P-n3-M1-17_r1_L1", "grid_name": "gentle"}, "p_ideal"], F3)

section("Across jobs (hw_crossjob.json)")
for word, cls in (("All", "all"), ("TwoQ", "2q")):
    for dword, dk in (("JobTwo", "2026-10-28"), ("JobThreeDayTwoCircuits", "2026-10-29_day2_circuits"),
                      ("JobThreeDayOneCircuits", "2026-10-29_day1_circuits")):
        p = ["out_of_sample", cls, dk]
        add(f"{dword}Rms{word}PlanCal", CJ, p + ["rms"], F3)
        add(f"{dword}Rms{word}PlanCalWithout", CJ, p + ["rms_without_layout_test"], F3)
for day, lay, word in (("2026-10-25", "L1", "DayOneLOne"), ("2026-10-28", "L2", "DayTwoLTwo"),
                       ("2026-10-29", "L1", "DayThreeLOne"), ("2026-10-29", "L2", "DayThreeLTwo")):
    add(f"NThreeMTwo{word}Pooled", CJ, ["layout_test", "rows", {"day": day, "layout": lay}, "observed"], F3)
ef = ["error_formula"]
add("ZneResolvedJobsOneTwo", CJ, ef + ["post_hoc_jobs_1_2", "summary", "n"], fmt_int)
add("ZneCoverJobsOneTwo", CJ, ef + ["post_hoc_jobs_1_2", "summary", "n_interval_contains_ideal"], fmt_int)
add("ZneRatioMinJobsOneTwo", CJ, ef + ["post_hoc_jobs_1_2", "summary", "ratio_min"], F3)
add("ZneRatioMaxJobsOneTwo", CJ, ef + ["post_hoc_jobs_1_2", "summary", "ratio_max"], F3)
add("ZneResolvedJobThree", CJ, ef + ["pre_registered_job_3", "summary", "n"], fmt_int)
add("ZneCoverJobThree", CJ, ef + ["pre_registered_job_3", "summary", "n_interval_contains_ideal"], fmt_int)
add("BootstrapB", CJ, ef + ["bootstrap", "B"], fmt_int)
add("BootstrapSeed", CJ, ef + ["bootstrap", "seed"], fmt_int)
ph = ["post_hoc"]
add("PostHocQSixChiSqRed", CJ, ph + ["q6", "without_records_on_candidates", "chi2_red"], F2)
add("PostHocQSixBetweenChiSqRed", CJ, ph + ["q6", "without_records_on_candidates",
                                            "chi2_red_between_day3"], F2)
add("PostHocNTwoLTwoDeviation", CJ, ph + ["deviations_all", "P-n2-M1-11_L2"], F3)
add("PostHocNTwoLTwoDayTwoDeviation", CJ, ph + ["same_qubits_on_day_2", "P-n2-M1-11_L2_deviation"], S3)
# Session 3 (Sect. 7.2, post hoc paragraph): the records below prediction and the
# qubits they share; CZ errors of their shared couplers on job 3's execution calibration.
add("PostHocBelowCount", CJ, ph + ["below_prediction"], lambda x: str(len(x)))
add("PostHocAboveCount", CJ, ph + ["at_or_above_prediction"], lambda x: str(len(x)))
for i, word in enumerate(("A", "B", "C")):
    add(f"PostHocQubit{word}", CJ, ph + ["qubits_in_every_below_and_no_above", i], fmt_int)
cal3 = ph + ["calibration_of_candidates", "2026-10-29"]
for coupler, word in (("90-91", "A"), ("91-92", "B"), ("91-98", "C")):
    add(f"PostHocCz{word}", CJ, cal3 + ["cz", coupler], F4)
add("PostHocCzMedian", CJ, cal3 + ["device_cz_median"], F4)
add("AlphaRDayThreeNTwo", SC, ["questions", "Q6", "rows", {"key": "P-n2-M1-11_L1"}, "alpha_day3"], F2)
add("AlphaRDayThreeNTwoDiff", SC, ["questions", "Q6", "rows", {"key": "P-n2-M1-11_L1"}, "difference"], F2)

# --- Simulation ---------------------------------------------------------------
section("Simulation (fake_marrakesh, rule v2)")
add("SimInstances", SIM, ["n_instances"], fmt_int)
add("SimOddSevenInstances", SIM, ["per_grid", "odd7", "n_instances"], fmt_int)
NW = {2: "NTwo", 3: "NThree", 4: "NFour", 5: "NFive", 6: "NSix"}
for n, w in NW.items():
    for grid, gw in (("odd", "Odd"), ("planned", "Planned")):
        p = ["grid_comparison", str(n), grid]
        add(f"Sim{gw}ResolvedPct{w}", SIM, p + ["fraction_resolved_with_signal"], P0)
        add(f"Sim{gw}IdentifiablePct{w}", SIM, p + ["fraction_identifiable_with_signal"], P0)
for grid, gw in (("planned", "Planned"), ("odd", "Odd")):
    pg = ["per_grid", grid]
    add(f"Sim{gw}WithSignal", SIM, pg + ["n_with_signal"], fmt_int)
    add(f"Sim{gw}RecoveryPooled", SIM, pg + ["signal_recovery_median"], F2)
    add(f"Sim{gw}RecoveryN", SIM, pg + ["signal_recovery_n"], fmt_int)
    pa = pg + ["pathology"]
    add(f"Sim{gw}MZeroInstances", SIM, pa + ["n_m0"], fmt_int)
    add(f"Sim{gw}MZeroTvRaw", SIM, pa + ["median_tv_lambda1"], F3)
    add(f"Sim{gw}MZeroTvClip", SIM, pa + ["median_tv_clip"], F3)
    add(f"Sim{gw}MZeroTvSimplex", SIM, pa + ["median_tv_simplex"], F4)
for meth, mw in (("exponential", "Exp"), ("richardson", "Richardson"),
                 ("quadratic", "Quadratic"), ("linear", "Linear")):
    pm: Path_ = ["models", {"grid": "odd7", "method": meth}]
    add(f"SimModel{mw}MedianError", SIM, pm + ["median_abs_error"], F3)
    add(f"SimModel{mw}Used", SIM, pm + ["n_used"], fmt_int)
add("SimModelCandidates", SIM, ["models", {"grid": "odd7", "method": "exponential"}, "n_candidates"], fmt_int)
add("SimOddSevenWithSignal", SIM, ["per_grid", "odd7", "n_with_signal"], fmt_int)

# Resolved fits against the exact ideal (gap G15; zne_theory.md section 7.4).
# Bias and standardized error use the fitted value before clipping; coverage is
# that of the stored (unclipped) bootstrap interval.
section("Simulation: resolved fits against the exact ideal (zne_theory.json:simulation_se)")
for grid, gw in (("odd", "Odd"), ("odd7", "OddSeven"), ("planned", "Planned")):
    po: Path_ = ["simulation_se", grid, "overall"]
    add(f"SimResolvedFits{gw}", ZT, po + ["n"], fmt_int)
    add(f"SimStandardizedError{gw}", ZT, po + ["median_standardised_error"], fmt_fixed(1))
    add(f"SimResolvedBias{gw}", ZT, po + ["median_bias"], S3)
    add(f"SimCoveragePct{gw}", ZT, po + ["coverage_bootstrap"], P0)
for n, w in NW.items():
    pn: Path_ = ["simulation_se", "planned", "by_n", str(n)]
    add(f"SimResolvedFitsPlanned{w}", ZT, pn + ["n"], fmt_int)
    add(f"SimStandardizedErrorPlanned{w}", ZT, pn + ["median_standardised_error"], fmt_fixed(1))
    add(f"SimResolvedBiasPlanned{w}", ZT, pn + ["median_bias"], S3)
    add(f"SimCoveragePctPlanned{w}", ZT, pn + ["coverage_bootstrap"], P0)

# M = 0 pointwise diagnostic (Sect. 6.5): every M = 0 instance, odd grid and
# planned run (all on the fallback grid). Distances to the exact (uniform) ideal.
section("Simulation: pointwise ZNE at M = 0 (zne_theory.json:pointwise_m0)")
for grid, gw in (("odd", "Odd"), ("planned", "Planned")):
    pm0: Path_ = ["pointwise_m0", grid]
    add(f"Sim{gw}MZeroAnyCap", ZT, pm0 + ["tv_clip_any_cap", "n"], fmt_int)
    add(f"Sim{gw}MZeroTvClipAnyCap", ZT, pm0 + ["tv_clip_any_cap", "median"], F3)
    add(f"Sim{gw}MZeroTvClipNoCap", ZT, pm0 + ["tv_clip_no_cap", "median"], F3)
    add(f"Sim{gw}MZeroSingleStringPct", ZT, pm0 + ["fraction_simplex_single_string"], P0)

# Grover-iteration sweep on fake_marrakesh (Sect. 6.7). Noisy: the 10 000-shot
# noisy stage; ZNE: the reported value of the odd-grid scalar fit (8192 shots
# per scale factor); analytic: sin^2((2r+1) theta), the exact ideal here.
section("Simulation: Grover-iteration sweep (sim_sweep_fake)")
RW = {1: "ROne", 2: "RTwo", 3: "RThree", 4: "RFour"}
for inst, stem, rs in (("P-n3-M1-17", "NThree", (1, 2, 3)), ("P-n4-M1-10", "NFour", (1, 2, 3, 4))):
    noisy = D + f"sim_sweep_fake/{inst}_noisy.json"
    zne = D + f"sim_sweep_fake/{inst}_zne.json"
    for r in rs:
        row: Path_ = ["rows", {"iterations": r}]
        add(f"SimSweep{stem}Analytic{RW[r]}", noisy, row + ["analytic"], F3)
        if stem == "NThree":
            add(f"SimSweep{stem}Noisy{RW[r]}", noisy, row + ["p_sol"], F3)
        add(f"SimSweep{stem}Zne{RW[r]}Rep", zne, row + ["zne", "reported_value"], F3)
add("SimSweepNoisyShots", D + "sim_sweep_fake/P-n3-M1-17_noisy.json", ["rows", 0, "shots"], fmt_int)

# --- Instances (family, hardware subset, sweep) -------------------------------
section("Instances (hardware_subset.json, sweep.json)")
HS = "paper/instances/hardware_subset.json"
add("SubsetSeedMin", HS, ["policy", "sabre_seeds", 0], fmt_int)
add("SubsetSeedMax", HS, ["policy", "sabre_seeds", 1], fmt_range_last)
for name, stem in (("P-n2-M2-03", "NTwoMTwo"), ("P-n3-M1-17", "NThree"),
                   ("P-n4-M1-10", "NFour"), ("S-n4-g1-M2-00", "SignedNFour"),
                   ("P-n3-M2-17", "NThreeMTwo")):  # P-n3-M2-17: Appendix G (session 8)
    sel: Path_ = ["selected", {"name": name}]
    add(f"{stem}Items", HS, sel + ["items"], fmt_int_list)
    add(f"{stem}Target", HS, sel + ["target"], fmt_int)


# --- Noise scaling (hardware manifests) ---------------------------------------
section("Noise scaling (manifests)")
M1 = "paper/hardware/manifest_2026-10-25.json"
M2 = "paper/hardware/manifest_2026-10-28.json"
M3 = "paper/hardware/manifest_2026-10-29.json"
add("FoldSeed", M1, ["settings", "fold_seed"], fmt_int)
add("ZneBootstrapSeed", M1, ["settings", "zne", "bootstrap_seed"], fmt_int)
add("ResolvabilityK", "paper/data/hw_2026-10-25/P-n2-M1-11.json", ["zne_fit", "resolvability_k"], lambda x: fmt_int(int(float(x))))
add("AlphaGrid", FIT, ["alphas"], fmt_scale_list)
add("AlphaFitShots", FIT, ["shots"], fmt_int)
add("SimulatorSeed", FIT, ["seed_simulator"], lambda x: str(int(x)))
add("AlphaRecordBootstrapB", AR, ["depth", "B"], fmt_int)
add("AlphaRecordBootstrapSeed", AR, ["depth", "seed"], fmt_int)
add("TvBootstrapB", HW1, ["drift", 0, "tv_B"], fmt_int)
add("TvBootstrapSeed", HW1, ["drift", 0, "tv_seed"], fmt_int)
add("FezSafetyFactor", HW1, ["config", "qpu_estimate_safety_factor"], lambda x: f"{float(x):g}")
add("GridOdd", M1, ["records", {"key": "P-n2-M1-11"}, "nominal_scales"], fmt_scale_list)
add("GridGentle", M2, ["records", {"key": "P-n2-M1-11"}, "nominal_scales"], fmt_scale_list)
add("GridRule", M3, ["records", {"key": "P-n2-M1-11_L1"}, "grids", "rule"], fmt_scale_list)

# --- Resource model (Sect. 4) -------------------------------------------------
# Transpile-only sweep on three fake backends; one Grover iteration. g(w), the
# CX count of a width-w MCZ in the ancilla-free reference, is the stored MCX
# cost with w - 1 controls (resource_model.md §5.2).
section("Resource model (resources_fits.json, resources.json)")
RF = D + "resources_fits.json"
RJ = D + "resources.json"
add("ResOptLevel", RF, ["optimization_level"], fmt_int)
add("ResSeedMin", RF, ["seed_range", 0], fmt_int)
add("ResSeedMax", RF, ["seed_range", 1], fmt_range_last)
for w, word in ((3, "Three"), (4, "Four"), (5, "Five"), (6, "Six"), (7, "Seven"), (8, "Eight")):
    add(f"Gw{word}", RF, ["mcx_noaux_cx_cost", str(w - 1)], fmt_int)
EIGHT: Path_ = [("find", {"metrics.grid.n": 8, "metrics.grid.b": 8, "metrics.grid.family": "dense",
                          "metrics.grid.sign": "positive", "backend": "fake_marrakesh"}), "transpiled"]
add("ResMarrakeshTwoQNEightBEight", RJ, EIGHT + ["two_q_count"], fmt_int)
add("ResMarrakeshSurvNEightBEight", RJ, EIGHT + ["survival"], fmt_sci(1))

# Ancilla-free MCX synthesis (mcx_synthesis.py): the reference plugin V24 against
# HP24 on a bare mcx, 2-15 controls. Grid max = widest MCZ of the resource grid.
section("MCX synthesis (mcx_synthesis.json)")
MX = D + "mcx_synthesis.json"
add("McxGridMaxControls", MX, ["summary", "grid_max_controls"], fmt_int)
add("McxGridMaxWidth", MX, ["summary", "grid_max_width_mcz"], fmt_int)
add("VTwentyFourGridMax", MX, ["summary", "v24_at_grid_max"], fmt_int)
add("HPTwentyFourGridMax", MX, ["summary", "hp24_at_grid_max"], fmt_int)
add("HPCheaperFromControls", MX, ["summary", "hp24_cheaper_from_controls"], fmt_int)
add("HPCheaperFromWidth", MX, ["summary", "hp24_cheaper_from_width_mcz"], fmt_int)
add("McxControlsMax", MX, ["metadata", "controls", 1], fmt_int)
add("VTwentyFourControlsMax", MX, ["summary", "v24_at_max_controls"], fmt_int)
add("HPTwentyFourControlsMax", MX, ["summary", "hp24_at_max_controls"], fmt_int)

# --- ZNE theory --------------------------------------------------------------
section("ZNE theory (zne_theory.json)")
add("OptimalStepLimit", ZT, ["optimal_step", "limit"], F4)
add("OptimalStepLimitShort", ZT, ["optimal_step", "limit"], F3)
add("ExpRateMax", ZT, ["parameters", "exp_rate_max"], F0)
add("CiToSe", ZT, ["parameters", "ci_to_se"], F2)


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

HEADER = r"""%% numbers_auto.tex -- GENERATED by paper/scripts/make_numbers.py. DO NOT EDIT.
%% Regenerate:  python paper/scripts/make_numbers.py
%% Every macro is one lookup in a committed file; its source is on the same line
%% as "% src: <file>:<key>". Numbers that exist only in paper/notes/*.md are in
%% numbers_manual.tex. ZNE: ...ZneClip = reported (REPORT_BOUNDS = clip);
%% ...ZneRaw = unclipped, for error comparisons. Rounding: half-up.
"""


def build() -> str:
    names: set[str] = set()
    lines = [HEADER]
    marks = dict(SECTIONS)
    for i, (name, rel, path, fmt) in enumerate(SPECS):
        if i in marks:
            lines.append(f"\n%% --- {marks[i]} ---")
        if not re.fullmatch(r"[A-Za-z]+", name):
            raise ValueError(f"macro name must be letters only: {name}")
        if name in names:
            raise ValueError(f"duplicate macro: {name}")
        names.add(name)
        value = fmt(walk(load(rel), path))
        lines.append(f"\\newcommand{{\\{name}}}{{{value}}}% src: {rel}:{render_path(path)}")
    lines.append(f"\n%% {len(SPECS)} macros.\n")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if numbers_auto.tex is not what this script writes")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args(argv)
    text = build()
    if args.check:
        current = args.out.read_text(encoding="utf-8") if args.out.exists() else ""
        if current != text:
            print(f"{args.out} is stale; run make_numbers.py", file=sys.stderr)
            return 1
        print(f"{args.out} is current ({len(SPECS)} macros)")
        return 0
    args.out.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {args.out} ({len(SPECS)} macros)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
