#!/usr/bin/env python3
"""One-command CPU-only repository verification & structural hygiene audit.

Checks:
  1. Python syntax compilation (`py_compile`) across all `.py` files.
  2. Fresh-60 deterministic verifier & 14-case adversarial mutation suite (`--offline-verify`).
  3. Surgical MXFP8-over-NVFP4 + BF16 MTP CPU self-test (`--self-test`).
  4. Reference results JSON schema & poster asset check.
  5. Structural hygiene scan (private IPv4 ranges, local user paths, raw currency
     symbols, credential prefixes, and non-example email domains) across text files.

Usage:
    CUDA_VISIBLE_DEVICES="" python3 verify_repo.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import py_compile
import re
import subprocess
import sys
import time
from typing import List, Tuple

os.environ["CUDA_VISIBLE_DEVICES"] = ""

REPO_ROOT = Path(__file__).resolve().parent

_PRIVATE_IP_RE = re.compile(
    r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3})\b"
)
_HOST_PATH_RE = re.compile(
    r"(?:/" + "data" + r"/|/" + "home" + r"/[a-zA-Z0-9_.-]+|/" + "Users" + r"/[a-zA-Z0-9_.-]+)"
)
_RAW_CURRENCY_RE = re.compile(r"(?:[" + chr(163) + chr(36) + chr(8364) + chr(165) + r"]\s*\d)")
_SECRET_RE = re.compile(r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b")
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
_PHONE_RE = re.compile(r"(?<!\d)(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}(?!\d)")
_SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

_ALLOWED_EMAIL_DOMAINS = frozenset({"pentatonic.com", "example.com", "example.org"})
_TEXT_EXTS = frozenset({".py", ".md", ".json", ".txt", ".yml", ".yaml", ".toml", ".sh", ""})


def check_py_compile() -> Tuple[bool, str]:
    py_files = sorted(
        p for p in REPO_ROOT.rglob("*.py")
        if ".git" not in p.parts and "__pycache__" not in p.parts
    )
    errors = []
    for p in py_files:
        try:
            py_compile.compile(str(p), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"{p.relative_to(REPO_ROOT)}: {exc.msg}")
    ok = len(errors) == 0 and len(py_files) > 0
    return ok, f"{len(py_files)}/{len(py_files)} Python files compiled cleanly" if ok else "; ".join(errors)


def check_benchmark_offline() -> Tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "benchmark" / "eval_cybernetics_bench.py"), "--offline-verify"],
        capture_output=True,
        text=True,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": ""},
        check=False,
    )
    if proc.returncode != 0:
        return False, f"exit={proc.returncode}: {proc.stderr.strip() or proc.stdout.strip()}"
    data = json.loads(proc.stdout)
    ok = (
        data.get("status") == "PASS"
        and data.get("oracle_perfect_r_physics") == "60/60"
        and data.get("oracle_perfect_r_strict") == "60/60"
        and data.get("adversarial_mutations_caught") == "14/14"
        and data.get("determinism_max_diff") == 0.0
    )
    return ok, f"oracle={data.get('oracle_perfect_r_strict')}, adv={data.get('adversarial_mutations_caught')}, {data.get('elapsed_ms')} ms"


def check_surgical_tool_self_test() -> Tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "tools" / "surgical_mxfp8_over_nvfp4.py"), "--self-test"],
        capture_output=True,
        text=True,
        env={**os.environ, "CUDA_VISIBLE_DEVICES": ""},
        check=False,
    )
    if proc.returncode != 0:
        return False, f"exit={proc.returncode}: {proc.stderr.strip() or proc.stdout.strip()}"
    data = json.loads(proc.stdout)
    m = data.get("manifest") or {}
    ok = (
        data.get("self_test") == "PASS"
        and data.get("nvfp4_overlap_guard") == "BLOCKED_AS_EXPECTED"
        and m.get("nvfp4_overlap_count") == 0
        and m.get("schema_mismatches") == 0
    )
    return ok, f"patched={m.get('patched_tensors_total')}/{m.get('total_tensors')}, overlap_guard=OK, {m.get('elapsed_s')} s"


def check_reference_json_and_assets() -> Tuple[bool, str]:
    ref_p = REPO_ROOT / "benchmark" / "reference_results" / "pentatonic_qwen4_nvfp4_v4.json"
    poster_p = REPO_ROOT / "assets" / "business-world-model-poster.jpg"
    if not ref_p.is_file():
        return False, "missing reference results JSON"
    ref = json.loads(ref_p.read_text(encoding="utf-8"))
    v4 = ref["blackwell_served_reference"]["Pentatonic_Physics_v4_NVFP4_CoAdapted_MTP"]
    if v4["overall_96_req_speed"]["mean_decode_tok_s"] != 395.1:
        return False, "unexpected v4 tok/s in reference JSON"
    if v4["fresh60"]["rejected_exact_perfect"] != 60:
        return False, "unexpected v4 rejected_exact_perfect in reference JSON"
    if not poster_p.is_file():
        return False, "missing assets/business-world-model-poster.jpg"
    hdr = poster_p.read_bytes()[:3]
    if hdr != b"\xff\xd8\xff":
        return False, f"poster is not a valid JPEG (header={hdr!r})"
    return True, f"reference JSON verified + JPEG poster ({poster_p.stat().st_size // 1024} KiB)"


def check_hygiene_zero_leaks() -> Tuple[bool, str]:
    violations: List[str] = []
    scanned = 0
    for p in sorted(REPO_ROOT.rglob("*")):
        if not p.is_file():
            continue
        if ".git" in p.parts or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() not in _TEXT_EXTS and p.name not in ("LICENSE", ".gitignore"):
            continue
        rel = str(p.relative_to(REPO_ROOT))
        text = p.read_text(encoding="utf-8", errors="strict")
        scanned += 1

        if _PRIVATE_IP_RE.search(text):
            violations.append(f"{rel}: private_ip")
        if _HOST_PATH_RE.search(text):
            violations.append(f"{rel}: private_host_path")
        if _RAW_CURRENCY_RE.search(text):
            violations.append(f"{rel}: raw_currency_amount")
        if _SECRET_RE.search(text):
            violations.append(f"{rel}: secret_token")
        if _PHONE_RE.search(text):
            violations.append(f"{rel}: phone_like_pii")
        if _SSN_RE.search(text):
            violations.append(f"{rel}: ssn_like_pii")
        for m in _EMAIL_RE.finditer(text):
            dom = m.group(1).lower()
            if not (dom.endswith(".example") or dom in _ALLOWED_EMAIL_DOMAINS):
                violations.append(f"{rel}: email_domain({dom})")

    ok = len(violations) == 0 and scanned > 0
    return ok, f"{scanned} text files scanned, 0 structural issues" if ok else f"{len(violations)} violations: {violations[:5]}"


def main() -> int:
    t0 = time.perf_counter()
    checks = [
        ("1. py_compile", check_py_compile),
        ("2. benchmark --offline-verify", check_benchmark_offline),
        ("3. surgical_mxfp8_over_nvfp4 --self-test", check_surgical_tool_self_test),
        ("4. reference_results & poster asset", check_reference_json_and_assets),
        ("5. structural hygiene scan", check_hygiene_zero_leaks),
    ]
    all_ok = True
    for label, fn in checks:
        ok, detail = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}: {detail}")
        if not ok:
            all_ok = False
    elapsed = round(time.perf_counter() - t0, 2)
    print(f"\nOVERALL: {'ALL CHECKS PASSED' if all_ok else 'FAILED'} ({elapsed}s, CPU-only)")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
