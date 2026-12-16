---
name: lead-sheet-exporter
description: >-
  Validates QA-approved lead datasets and exports a formatted 4-tab CRM Excel (.xlsx) workbook
  (Verified Leads with clickable Source URLs & Priority badges, formula-driven Service & Budget
  Summary, ready-to-send Outreach Kit, and Methodology & QA Audit) plus an executive Markdown
  Lead Intelligence Report. Use in deep-lead-loop Step 5 or whenever exporting verified leads
  to Excel, CSV/Google Sheets, or an executive report.
---

# Lead Sheet & Report Exporter

Transform `05_verified_leads.json` into a polished, zero-placeholder **4-tab `.xlsx` CRM workbook** and an executive **Markdown Lead Intelligence Report** ready for immediate sales outreach or Google Sheets import.

## Workbook Structure

Read [lead-schema.md](./references/lead-schema.md) and [sample-leads.json](./examples/sample-leads.json) for the exact JSON schema and column contract.

1. **Tab 1 — `Verified Leads`:** 14 CRM-ready columns including `Industry / Channel`, `Contact Person / Role`, `Public Contact Info`, `Matched Service(s)`, `Observed Need / Evidence`, `Est. Budget Range`, color-coded `Priority / Fit`, `Pitch Hook`, clickable `=HYPERLINK(...)` Source URL, `QA Status`, `Outreach Status` (`Not Contacted`), and `Notes`. Auto-filters enabled and top header row frozen.
2. **Tab 2 — `Service & Budget Summary`:** Formula-driven `COUNTIF` total verified leads, `COUNTIFS` High-priority leads per service, typical estimated budget, top observed pain points, and a `SUM` totals row.
3. **Tab 3 — `Outreach Kit`:** Per-lead Cold Email Subject, Cold Email Body, WhatsApp/DM Opener, LinkedIn Note, Day 3 Follow-Up, and Day 7 Follow-Up ready to copy-paste or mail-merge.
4. **Tab 4 — `Methodology & QA Audit`:** Research date, target market, specialist skills dispatched, QA Verifier verdict (`total_checked`, `verified_passed`, `rejected_filtered`), and verified vs. estimated column disclosures.

## Execution Steps

1. Inspect CLI options for [export_lead_sheet.py](./scripts/export_lead_sheet.py) first:
   ```bash
   python <skill-dir>/scripts/export_lead_sheet.py --help
   ```
2. Run validation & export (4-tab `.xlsx`, `.md` report, and optional CRM-ready `.csv` files):
   ```bash
   python <skill-dir>/scripts/export_lead_sheet.py \
     --input leads_workspace/<run-id>/05_verified_leads.json \
     --output leads_workspace/<run-id>/verified_leads.xlsx \
     --markdown-report leads_workspace/<run-id>/lead_intelligence_report.md \
     --csv-dir leads_workspace/<run-id>/csv
   ```
3. If the script exits with `VALIDATION FAILED`, fix or quarantine the offending row via `lead-fact-checker` and re-run — never bypass validation.
4. If a Google Sheets plugin or MCP server is connected, optionally upload or sync the workbook; otherwise deliver the `.xlsx` and `.md` paths directly.
