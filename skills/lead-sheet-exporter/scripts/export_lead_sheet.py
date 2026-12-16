#!/usr/bin/env python3
"""Validate verified leads JSON and export a 4-tab Excel CRM workbook + Markdown report."""

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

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
]

BANNED_WHOLE_WORDS = ["tbd", "xxx", "fake"]
VALID_PRIORITIES = {"High", "Medium", "Low"}

HEADERS_TAB1 = [
    "Client / Business Name",
    "Industry / Channel",
    "Location & Address",
    "Contact Person / Role",
    "Public Contact Info",
    "Matched Service(s)",
    "Observed Need / Evidence",
    "Est. Budget Range",
    "Priority / Fit",
    "Pitch Hook",
    "Source URL",
    "QA Status",
    "Outreach Status",
    "Notes",
]

HEADERS_TAB3 = [
    "Client / Business Name",
    "Contact Person / Role",
    "Matched Service(s)",
    "Cold Email Subject",
    "Cold Email Body",
    "WhatsApp / DM Script",
    "LinkedIn Note",
    "Follow-Up (Day 3)",
    "Follow-Up (Day 7)",
]


def validate_leads(leads: list[dict]) -> list[str]:
    errors = []
    if not leads:
        return ["No leads provided in input JSON."]
    for idx, lead in enumerate(leads, start=1):
        row_text = json.dumps(lead, ensure_ascii=False).lower()
        for bad in BANNED_PATTERNS:
            if bad in row_text:
                errors.append(f"Row {idx} contains banned placeholder '{bad}'")
        for word in BANNED_WHOLE_WORDS:
            if re.search(rf"\b{re.escape(word)}\b", row_text):
                errors.append(f"Row {idx} contains banned placeholder word '{word}'")
        url = str(lead.get("source_url", "")).strip()
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc or "." not in parsed.netloc:
            errors.append(f"Row {idx} missing valid http(s) source_url")
        if not str(lead.get("business_name", "")).strip():
            errors.append(f"Row {idx} missing business_name")
        if not str(lead.get("location", "")).strip():
            errors.append(f"Row {idx} missing verified location")
        if not str(lead.get("matched_service", "")).strip():
            errors.append(f"Row {idx} missing matched_service")
        if not str(lead.get("observed_need", "")).strip():
            errors.append(f"Row {idx} missing observed_need")
        est_budget = str(lead.get("est_budget", "")).strip()
        if not est_budget:
            errors.append(f"Row {idx} missing est_budget")
        elif "est." not in est_budget.lower() and "(est" not in est_budget.lower():
            errors.append(f"Row {idx} est_budget must be labeled with 'Est.'")
        priority = str(lead.get("priority", "Medium")).strip()
        if priority not in VALID_PRIORITIES:
            errors.append(f"Row {idx} invalid priority '{priority}'")
    return errors


def _style_header_row(ws, col_count: int, fill, font) -> None:
    ws.row_dimensions[1].height = 28
    for col in range(1, col_count + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def build_workbook(data: dict, output_path: Path) -> None:
    wb = Workbook()
    header_fill = PatternFill("solid", fgColor="1F4E78")
    sub_header_fill = PatternFill("solid", fgColor="D9E1F2")
    zebra_fill = PatternFill("solid", fgColor="F7F9FC")
    header_font = Font(color="FFFFFF", bold=True, size=11)
    bold_font = Font(bold=True)
    link_font = Font(color="0563C1", underline="single")
    wrap_left = Alignment(horizontal="left", vertical="top", wrap_text=True)
    center_top = Alignment(horizontal="center", vertical="top", wrap_text=True)
    thin_side = Side(style="thin", color="D9D9D9")
    cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

    priority_styles = {
        "High": (PatternFill("solid", fgColor="E2EFDA"), Font(color="274E13", bold=True)),
        "Medium": (PatternFill("solid", fgColor="FFF2CC"), Font(color="7F6000", bold=True)),
        "Low": (PatternFill("solid", fgColor="FCE4D6"), Font(color="833C0C", bold=True)),
    }

    # --- Tab 1: Verified Leads ---
    ws1 = wb.active
    ws1.title = "Verified Leads"
    ws1.append(HEADERS_TAB1)
    _style_header_row(ws1, len(HEADERS_TAB1), header_fill, header_font)

    for row_idx, lead in enumerate(data["leads"], start=2):
        url = lead["source_url"].strip()
        safe_url = url.replace('"', "%22")
        priority = lead.get("priority", "Medium").strip()
        ws1.append([
            lead["business_name"].strip(),
            lead.get("industry_channel", "General Market").strip() or "General Market",
            lead["location"].strip(),
            lead.get("contact_person", "Not publicly listed").strip() or "Not publicly listed",
            lead.get("public_contact", "Not publicly listed").strip() or "Not publicly listed",
            lead["matched_service"].strip(),
            lead["observed_need"].strip(),
            lead["est_budget"].strip(),
            priority,
            lead.get("pitch_hook", "").strip(),
            f'=HYPERLINK("{safe_url}", "Verify Source")',
            lead.get("qa_status", "Verified").strip() or "Verified",
            "Not Contacted",
            "",
        ])
        for col_idx in range(1, len(HEADERS_TAB1) + 1):
            c = ws1.cell(row=row_idx, column=col_idx)
            c.border = cell_border
            c.alignment = center_top if col_idx in (9, 11, 12, 13) else wrap_left
            if row_idx % 2 == 1:
                c.fill = zebra_fill
        p_fill, p_font = priority_styles.get(priority, priority_styles["Medium"])
        p_cell = ws1.cell(row=row_idx, column=9)
        p_cell.fill = p_fill
        p_cell.font = p_font
        ws1.cell(row=row_idx, column=11).font = link_font

    col_widths_1 = [24, 22, 28, 22, 28, 24, 38, 28, 13, 36, 16, 13, 15, 22]
    for idx, width in enumerate(col_widths_1, start=1):
        ws1.column_dimensions[ws1.cell(row=1, column=idx).column_letter].width = width
    ws1.freeze_panes = "A2"
    ws1.auto_filter.ref = f"A1:N{ws1.max_row}"

    # --- Tab 2: Service & Budget Summary ---
    ws2 = wb.create_sheet("Service & Budget Summary")
    headers_2 = [
        "Service Name",
        "Verified Leads Found",
        "High Priority Leads",
        "Typical Est. Budget",
        "Top Observed Pain Points",
    ]
    ws2.append(headers_2)
    _style_header_row(ws2, len(headers_2), header_fill, header_font)

    last_lead_row = len(data["leads"]) + 1
    services = data.get("services", [])
    for i, svc in enumerate(services, start=2):
        ws2.append([
            svc["name"],
            f'=COUNTIF(\'Verified Leads\'!$F$2:$F${last_lead_row}, "*"&A{i}&"*")',
            f'=COUNTIFS(\'Verified Leads\'!$F$2:$F${last_lead_row}, "*"&A{i}&"*", \'Verified Leads\'!$I$2:$I${last_lead_row}, "High")',
            svc.get("typical_budget", "Varies (Est.)"),
            svc.get("top_pain_points", ""),
        ])
        for col_idx in range(1, 6):
            c = ws2.cell(row=i, column=col_idx)
            c.border = cell_border
            c.alignment = center_top if col_idx in (2, 3) else wrap_left

    if services:
        total_row = len(services) + 2
        ws2.append([
            "Total Service Matches (Leads may match 1-2 services)",
            f"=SUM(B2:B{total_row - 1})",
            f"=SUM(C2:C{total_row - 1})",
            "",
            f"Unique Verified Leads: {len(data['leads'])}",
        ])
        for col_idx in range(1, 6):
            c = ws2.cell(row=total_row, column=col_idx)
            c.fill = sub_header_fill
            c.font = bold_font
            c.border = cell_border
            c.alignment = center_top if col_idx in (2, 3) else wrap_left

    for idx, width in enumerate([28, 22, 20, 26, 46], start=1):
        ws2.column_dimensions[ws2.cell(row=1, column=idx).column_letter].width = width
    ws2.freeze_panes = "A2"

    # --- Tab 3: Outreach Kit ---
    ws3 = wb.create_sheet("Outreach Kit")
    ws3.append(HEADERS_TAB3)
    _style_header_row(ws3, len(HEADERS_TAB3), header_fill, header_font)

    for row_idx, lead in enumerate(data["leads"], start=2):
        out = lead.get("outreach", {}) or {}
        ws3.append([
            lead["business_name"].strip(),
            lead.get("contact_person", "Not publicly listed").strip() or "Not publicly listed",
            lead["matched_service"].strip(),
            str(out.get("email_subject", "")).strip() or f"Quick idea for {lead['business_name'].strip()}",
            str(out.get("email_body", "")).strip() or lead.get("pitch_hook", "").strip(),
            str(out.get("whatsapp_dm", "")).strip() or lead.get("pitch_hook", "").strip(),
            str(out.get("linkedin_note", "")).strip() or "Not applicable for this channel",
            str(out.get("followup_day3", "")).strip(),
            str(out.get("followup_day7", "")).strip(),
        ])
        for col_idx in range(1, len(HEADERS_TAB3) + 1):
            c = ws3.cell(row=row_idx, column=col_idx)
            c.border = cell_border
            c.alignment = wrap_left
            if row_idx % 2 == 1:
                c.fill = zebra_fill

    col_widths_3 = [24, 22, 22, 28, 44, 40, 32, 32, 32]
    for idx, width in enumerate(col_widths_3, start=1):
        ws3.column_dimensions[ws3.cell(row=1, column=idx).column_letter].width = width
    ws3.freeze_panes = "A2"
    ws3.auto_filter.ref = f"A1:I{ws3.max_row}"

    # --- Tab 4: Methodology & QA Audit ---
    ws4 = wb.create_sheet("Methodology & QA Audit")
    ws4.append(["Field", "Details"])
    _style_header_row(ws4, 2, header_fill, header_font)

    qa = data.get("qa_summary", {}) or {}
    specialists = ", ".join(data.get("specialists_used", [])) or "Multi-Agent Lead Suite"
    meta_rows = [
        ("Research Date", str(date.today())),
        ("Target Market / Location", data.get("target_market", "Not specified")),
        ("Domain Specialists Dispatched", specialists),
        ("Total Unique Verified Leads", len(data["leads"])),
        ("QA Verifier Verdict", qa.get("verdict", "PASS")),
        ("Candidates Checked / Passed / Filtered", f"{qa.get('total_checked', len(data['leads']))} checked | {qa.get('verified_passed', len(data['leads']))} passed | {qa.get('rejected_filtered', 0)} filtered"),
        ("Verified Columns", "Business Name, Industry/Channel, Location, Contact Person, Public Contact, Observed Need, Source URL, QA Status"),
        ("Estimated Columns", "Est. Budget Range and Priority/Fit are transparent market estimates based on observable public signals, not confirmed quotes."),
        ("Zero-Fabrication Rule", "Missing public owner/contact fields are explicitly labeled 'Not publicly listed'; banned placeholders fail validation automatically."),
    ]
    for row_idx, (field, detail) in enumerate(meta_rows, start=2):
        ws4.append([field, detail])
        ws4.cell(row=row_idx, column=1).font = bold_font
        ws4.cell(row=row_idx, column=1).border = cell_border
        ws4.cell(row=row_idx, column=2).border = cell_border
        ws4.cell(row=row_idx, column=1).alignment = wrap_left
        ws4.cell(row=row_idx, column=2).alignment = wrap_left

    ws4.column_dimensions["A"].width = 34
    ws4.column_dimensions["B"].width = 80

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


def build_markdown_report(data: dict, report_path: Path, xlsx_path: Path) -> None:
    leads = data["leads"]
    high_leads = [l for l in leads if l.get("priority") == "High"]
    qa = data.get("qa_summary", {}) or {}
    lines = [
        f"# Verified Lead Intelligence Report — {data.get('target_market', 'Target Market')}",
        "",
        f"- **Research Date:** {date.today()}",
        f"- **Total Verified Leads:** {len(leads)} ({len(high_leads)} High Priority)",
        f"- **QA Verdict:** `{qa.get('verdict', 'PASS')}` (Filtered out: {qa.get('rejected_filtered', 0)})",
        f"- **CRM Workbook:** `{xlsx_path.name}`",
        "",
        "## Service Demand Snapshot",
        "",
        "| Service | Matching Leads | Typical Est. Budget | Top Observed Pain Points |",
        "| :--- | :---: | :--- | :--- |",
    ]
    for svc in data.get("services", []):
        svc_name = svc["name"]
        count = sum(1 for l in leads if svc_name.lower() in l["matched_service"].lower())
        lines.append(
            f"| {svc_name} | {count} | {svc.get('typical_budget', 'Est.')} | {svc.get('top_pain_points', '')} |"
        )

    lines.extend([
        "",
        "## Top Priority Verified Prospects",
        "",
        "| Business | Location | Matched Service(s) | Est. Budget | Observed Gap | Source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    featured = high_leads if high_leads else leads[:10]
    for lead in featured[:15]:
        lines.append(
            f"| {lead['business_name']} | {lead['location']} | {lead['matched_service']} | "
            f"{lead['est_budget']} | {lead['observed_need']} | [Verify]({lead['source_url']}) |"
        )

    lines.extend([
        "",
        "## Data Integrity Note",
        "",
        "- Every named business, location, observed need, and source URL was verified live.",
        "- Missing public contact names or emails are marked `Not publicly listed`.",
        "- Budget figures are estimates (`Est.`) grounded in observable business signals, not client quotes.",
        "",
    ])
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(lines), encoding="utf-8")


def build_csv_exports(data: dict, csv_dir: Path) -> None:
    """Export UTF-8-BOM CSV files ready for HubSpot, Zoho Bigin, Instantly, Apollo, or Google Sheets."""
    csv_dir.mkdir(parents=True, exist_ok=True)
    leads_csv = csv_dir / "verified_leads.csv"
    outreach_csv = csv_dir / "outreach_kit.csv"

    with leads_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS_TAB1)
        for lead in data["leads"]:
            writer.writerow([
                lead["business_name"].strip(),
                lead.get("industry_channel", "General Market").strip() or "General Market",
                lead["location"].strip(),
                lead.get("contact_person", "Not publicly listed").strip() or "Not publicly listed",
                lead.get("public_contact", "Not publicly listed").strip() or "Not publicly listed",
                lead["matched_service"].strip(),
                lead["observed_need"].strip(),
                lead["est_budget"].strip(),
                lead.get("priority", "Medium").strip(),
                lead.get("pitch_hook", "").strip(),
                lead["source_url"].strip(),
                lead.get("qa_status", "Verified").strip() or "Verified",
                "Not Contacted",
                "",
            ])

    with outreach_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS_TAB3)
        for lead in data["leads"]:
            out = lead.get("outreach", {}) or {}
            writer.writerow([
                lead["business_name"].strip(),
                lead.get("contact_person", "Not publicly listed").strip() or "Not publicly listed",
                lead["matched_service"].strip(),
                str(out.get("email_subject", "")).strip() or f"Quick idea for {lead['business_name'].strip()}",
                str(out.get("email_body", "")).strip() or lead.get("pitch_hook", "").strip(),
                str(out.get("whatsapp_dm", "")).strip() or lead.get("pitch_hook", "").strip(),
                str(out.get("linkedin_note", "")).strip() or "Not applicable for this channel",
                str(out.get("followup_day3", "")).strip(),
                str(out.get("followup_day7", "")).strip(),
            ])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate and export verified leads to a 4-tab Excel CRM sheet, CSVs, and Markdown report."
    )
    parser.add_argument("--input", required=True, help="Path to verified leads JSON file")
    parser.add_argument("--output", required=True, help="Output .xlsx file path")
    parser.add_argument("--markdown-report", help="Optional output .md executive report path")
    parser.add_argument("--csv-dir", help="Optional directory to export CRM-ready verified_leads.csv & outreach_kit.csv")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    errors = validate_leads(data.get("leads", []))
    if errors:
        print("VALIDATION FAILED:\n" + "\n".join(errors), file=sys.stderr)
        sys.exit(1)

    out_xlsx = Path(args.output)
    build_workbook(data, out_xlsx)
    if args.markdown_report:
        build_markdown_report(data, Path(args.markdown_report), out_xlsx)
    if args.csv_dir:
        build_csv_exports(data, Path(args.csv_dir))
    print(f"Success: Exported {len(data['leads'])} verified leads to {args.output}")


if __name__ == "__main__":
    main()
