#!/usr/bin/env python3
"""Deterministic zero-fabrication QA auditor with cross-run deduplication for verified lead JSON."""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

BANNED_PATTERNS = [
    "example.com",
    "example.org",
    "john doe",
    "jane doe",
    "jane smith",
    "abc corp",
    "acme corp",
    "test@test",
    "info@company.com",
    "555-01",
    "123 main st",
    "placeholder",
    "lorem ipsum",
    "<exact",
    "<verified",
    "sample clinic",
    "sample company",
]

BANNED_WHOLE_WORDS = ["tbd", "n/a", "xxx", "fake"]

VALID_PRIORITIES = {"High", "Medium", "Low"}

SHARED_PLATFORM_HOSTS = {
    "facebook.com",
    "www.facebook.com",
    "m.facebook.com",
    "instagram.com",
    "www.instagram.com",
    "linkedin.com",
    "www.linkedin.com",
    "maps.google.com",
    "goo.gl",
    "maps.app.goo.gl",
    "google.com",
    "www.google.com",
    "clutch.co",
    "goodfirms.co",
    "yelp.com",
    "www.yelp.com",
}

GENERIC_SEGMENT_PATTERNS = [
    r"^(local|small|top|best)\s+\w+\s+(businesses|clinics|restaurants|shops|stores|companies)$",
]


def normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", name.lower())


def normalize_url_key(url: str) -> str:
    parsed = urlparse(url.strip().lower())
    host = parsed.netloc.removeprefix("www.")
    if not host:
        return ""
    if parsed.netloc in SHARED_PLATFORM_HOSTS or host in SHARED_PLATFORM_HOSTS:
        path = parsed.path.rstrip("/")
        return f"{host}{path}"
    return host


def load_history(history_path: Path | None) -> tuple[dict[str, str], dict[str, str]]:
    if not history_path or not history_path.exists():
        return {}, {}
    try:
        raw = json.loads(history_path.read_text(encoding="utf-8"))
        return dict(raw.get("names", {})), dict(raw.get("urls", {}))
    except Exception:
        return {}, {}


def save_history(history_path: Path, hist_names: dict[str, str], hist_urls: dict[str, str], passed_leads: list[dict]) -> None:
    today = str(date.today())
    for lead in passed_leads:
        nk = normalize_name(str(lead.get("business_name", "")))
        uk = normalize_url_key(str(lead.get("source_url", "")))
        if nk:
            hist_names.setdefault(nk, f"{lead['business_name']} ({today})")
        if uk:
            hist_urls.setdefault(uk, f"{lead['business_name']} ({today})")
    history_path.parent.mkdir(parents=True, exist_ok=True)
    history_path.write_text(
        json.dumps({"updated_at": today, "names": hist_names, "urls": hist_urls}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def check_url_live(url: str, timeout: int = 8) -> tuple[bool, str]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (VerifiedLeadQA/1.0)"},
        method="HEAD",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return True, f"HTTP {resp.status}"
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 405):
            return True, f"HTTP {exc.code} (HEAD restricted)"
        return False, f"HTTP {exc.code}"
    except Exception as exc:
        return False, f"Unreachable ({type(exc).__name__})"


def audit_dataset(
    data: dict,
    check_urls: bool = False,
    hist_names: dict[str, str] | None = None,
    hist_urls: dict[str, str] | None = None,
) -> dict:
    leads = data.get("leads", [])
    passed_leads = []
    rejected_leads = []
    warnings = []
    seen_names: dict[str, int] = {}
    seen_urls: dict[str, int] = {}
    hist_names = hist_names or {}
    hist_urls = hist_urls or {}

    if not isinstance(leads, list) or not leads:
        return {
            "audit_date": str(date.today()),
            "verdict": "FAIL",
            "total_input": 0,
            "passed_count": 0,
            "rejected_count": 0,
            "warnings": [],
            "errors": ["No leads array found or leads list is empty."],
            "passed_leads": [],
            "rejected_leads": [],
        }

    for idx, lead in enumerate(leads, start=1):
        row_errors = []
        row_warnings = []
        row_text = json.dumps(lead, ensure_ascii=False).lower()

        # 1. Banned placeholder substrings
        for bad in BANNED_PATTERNS:
            if bad in row_text:
                row_errors.append(f"Contains banned placeholder '{bad}'")

        # 2. Banned standalone placeholder words
        for word in BANNED_WHOLE_WORDS:
            if re.search(rf"\b{re.escape(word)}\b", row_text):
                row_errors.append(f"Contains banned placeholder word '{word}'")

        # 3. Required verified fields
        bname = str(lead.get("business_name", "")).strip()
        location = str(lead.get("location", "")).strip()
        matched_service = str(lead.get("matched_service", "")).strip()
        observed_need = str(lead.get("observed_need", "")).strip()
        est_budget = str(lead.get("est_budget", "")).strip()
        url = str(lead.get("source_url", "")).strip()
        priority = str(lead.get("priority", "Medium")).strip()

        if not bname:
            row_errors.append("Missing business_name")
        else:
            for pat in GENERIC_SEGMENT_PATTERNS:
                if re.match(pat, bname.lower()):
                    row_errors.append(f"Generic market segment instead of named business: '{bname}'")

        if not location:
            row_errors.append("Missing verified location")
        if not matched_service:
            row_errors.append("Missing matched_service")
        if len(observed_need) < 15:
            row_errors.append("observed_need is missing or too vague (<15 chars)")

        # 4. Budget transparency
        if not est_budget:
            row_errors.append("Missing est_budget")
        elif "est." not in est_budget.lower() and "(est" not in est_budget.lower():
            row_errors.append("est_budget must include transparent 'Est.' label")

        # 5. Priority validation
        if priority not in VALID_PRIORITIES:
            row_errors.append(f"Invalid priority '{priority}' (expected High, Medium, or Low)")

        # 6. URL syntax & optional live check
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc or "." not in parsed.netloc:
            row_errors.append(f"Invalid http(s) source_url: '{url}'")
        elif check_urls:
            ok, detail = check_url_live(url)
            if not ok:
                row_errors.append(f"Live URL check failed: {detail}")
            else:
                row_warnings.append(f"URL check: {detail}")

        # 7. Intra-run and cross-run duplicate detection
        norm_name = normalize_name(bname)
        url_key = normalize_url_key(url)
        if norm_name:
            if norm_name in seen_names:
                row_errors.append(f"Duplicate business_name in current batch (matches row {seen_names[norm_name]})")
            elif norm_name in hist_names:
                row_errors.append(f"Previously exported lead (cross-run duplicate): {hist_names[norm_name]}")
            else:
                seen_names[norm_name] = idx

        if url_key:
            if url_key in seen_urls:
                row_warnings.append(f"Shares normalized source domain/path with row {seen_urls[url_key]}")
            elif url_key in hist_urls and norm_name not in hist_names:
                row_errors.append(f"Previously exported domain/page (cross-run duplicate): {hist_urls[url_key]}")
            else:
                seen_urls[url_key] = idx

        # 8. Contact person default check
        contact_person = str(lead.get("contact_person", "")).strip()
        if not contact_person:
            row_warnings.append("Empty contact_person; defaulted to 'Not publicly listed'")

        if row_errors:
            rejected_leads.append({
                "row": idx,
                "business_name": bname or f"Row {idx}",
                "reasons": row_errors,
            })
        else:
            clean = dict(lead)
            clean["contact_person"] = contact_person or "Not publicly listed"
            clean["public_contact"] = str(lead.get("public_contact", "")).strip() or "Not publicly listed"
            clean["qa_status"] = "Verified"
            clean.setdefault("source_checked_date", str(date.today()))
            passed_leads.append(clean)
            if row_warnings:
                warnings.append({"row": idx, "business_name": bname, "notes": row_warnings})

    verdict = "PASS" if len(rejected_leads) == 0 else ("PASS_WITH_REMOVALS" if passed_leads else "FAIL")
    return {
        "audit_date": str(date.today()),
        "verdict": verdict,
        "total_input": len(leads),
        "passed_count": len(passed_leads),
        "rejected_count": len(rejected_leads),
        "warnings": warnings,
        "errors": [],
        "passed_leads": passed_leads,
        "rejected_leads": rejected_leads,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-fabrication QA auditor for verified leads JSON.")
    parser.add_argument("--input", required=True, help="Input audited leads JSON file")
    parser.add_argument("--report", help="Optional path to write QA report JSON")
    parser.add_argument("--clean-output", help="Optional path to write filtered clean leads JSON")
    parser.add_argument("--history", help="Path to seen_leads.json for cross-run deduplication")
    parser.add_argument("--update-history", action="store_true", help="Record newly verified leads into --history file")
    parser.add_argument("--check-urls", action="store_true", help="Perform live HTTP reachability check on source_url")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if ANY lead is rejected")
    args = parser.parse_args()

    history_path = Path(args.history) if args.history else None
    hist_names, hist_urls = load_history(history_path)

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = audit_dataset(data, check_urls=args.check_urls, hist_names=hist_names, hist_urls=hist_urls)

    if args.report:
        rp = Path(args.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.clean_output:
        clean_data = dict(data)
        clean_data["leads"] = report["passed_leads"]
        clean_data["qa_summary"] = {
            "audit_date": report["audit_date"],
            "verdict": report["verdict"],
            "total_checked": report["total_input"],
            "verified_passed": report["passed_count"],
            "rejected_filtered": report["rejected_count"],
        }
        cp = Path(args.clean_output)
        cp.parent.mkdir(parents=True, exist_ok=True)
        cp.write_text(json.dumps(clean_data, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.update_history and history_path and report["passed_leads"]:
        save_history(history_path, hist_names, hist_urls, report["passed_leads"])

    print(
        f"QA Verdict: {report['verdict']} | "
        f"Passed: {report['passed_count']}/{report['total_input']} | "
        f"Rejected: {report['rejected_count']}"
    )
    if report["rejected_leads"]:
        for rej in report["rejected_leads"]:
            print(f"  - Row {rej['row']} ({rej['business_name']}): {'; '.join(rej['reasons'])}", file=sys.stderr)

    if report["verdict"] == "FAIL" or (args.strict and report["rejected_count"] > 0):
        sys.exit(1)


if __name__ == "__main__":
    main()
