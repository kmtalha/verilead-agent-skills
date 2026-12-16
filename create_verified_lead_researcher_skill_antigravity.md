# Antigravity Build Prompt: Create the `verified-lead-researcher` Agent Skill

> **How to use this file in Google Antigravity IDE:**
> Drop this file into your workspace (or attach it in Antigravity Agent chat) and tell Antigravity:
> *"Read `create_verified_lead_researcher_skill_antigravity.md` and build the complete `verified-lead-researcher` Agent Skill in this workspace, then verify it."*

---

## Objective

Create a production-ready Google Antigravity Agent Skill named **`verified-lead-researcher`** inside `.agents/skills/verified-lead-researcher/` (or `~/.gemini/config/skills/verified-lead-researcher/` if requested globally).

This skill must:
1. Accept a user's list of 4-5 (or any number of) services and a target location/market.
2. Research **real, verifiable businesses and prospects** using live web search, Google Maps, or browser inspection — **never fabricating** company names, contact people, emails, phone numbers, addresses, or URLs.
3. Match each real prospect to the exact 1-2 services they need based on concrete, observed gaps on their live website or listing.
4. Capture **verified client location** and **public contact person/user info** (marking missing public fields as `Not publicly listed`).
5. Estimate realistic **spending capacity / budget range** transparently labeled `(Est.)` with a brief rationale.
6. Validate zero fake placeholders and export an actionable **3-tab spreadsheet** (`.xlsx`, ready for Excel or direct Google Sheets import).

---

## Step 1: Create the Directory Structure

Create the following folder and files inside the current workspace:

```text
.agents/skills/verified-lead-researcher/
├── SKILL.md
├── references/
│   └── lead-schema.md
├── scripts/
│   └── export_lead_sheet.py
└── examples/
    └── sample-leads.json
```

---

## Step 2: Create `.agents/skills/verified-lead-researcher/SKILL.md`

Write the exact content below into `.agents/skills/verified-lead-researcher/SKILL.md`:

````markdown
---
name: verified-lead-researcher
description: Research real, verifiable potential clients for a list of services, match each prospect to the exact service they need, estimate their spending capacity, capture their real location and public contact person details, and deliver an actionable spreadsheet with zero fabricated data. Use whenever the user asks to find clients or leads for their services, map who needs their 4-5 services, check how much clients can spend, build a lead generation or client outreach sheet, or wants a real, verified client research report with locations and contact info. Do not use for cold-email copywriting only or generic market-size essays without named businesses.
---

# Verified Lead Researcher

Find real, verifiable potential clients for any set of services, match each prospect to the exact service they need, estimate realistic budgets, record verified locations and public contact person details, and deliver a ready-to-use 3-tab spreadsheet.

## When to Use

- The user lists 3 to 6 services (agency, freelance, IT, AI, marketing, consulting) and wants real potential clients who need them.
- The user wants verified client locations, public contact person/owner info, matched service, observed need, and budget estimates in a tracking sheet.

## Steps

### 1. Confirm Scope (Only If Missing)

Before searching, ensure you have:

- The user's list of services (and optional pricing tiers).
- Target location or market (for example, Dhaka, Bangladesh, UK, US, or global).
- Target lead count (default to 10 to 20 high-quality verified leads if unspecified).

If the service list or target location is missing, ask in one concise message before searching.

### 2. Discover Real Prospects via Live Tools

Use live web search, browser inspection, or connected Google Maps/search MCP tools to locate active businesses:

- Search for real businesses in the target city/region and industry.
- Open each candidate's actual website, Google Maps listing, or official social/directory page before including them.
- Never invent a company name, street address, person name, email, phone number, or URL. Every row must trace to a live source checked in the current session.

### 3. Extract Verified Facts vs. Estimates

Read `references/lead-schema.md` for the exact column schema. For each prospect:

- **Verified Facts:** Business name, exact location/address, publicly listed owner/founder/contact person and role (write `Not publicly listed` if absent), public website/phone/email/social URL, concrete observed gap from their live site/listing, and direct Verification Source URL.
- **Estimated Fields:** Matched 1 to 2 services from the user's list, realistic Estimated Budget Range in local currency labeled `(Est.)` with a short rationale, Fit/Priority (`High`, `Medium`, `Low`), and a 1-sentence personalized pitch hook referencing the observed gap.

### 4. Validate and Export the 3-Tab Spreadsheet

1. Save the verified leads to a structured JSON file following `examples/sample-leads.json`.
2. Run `python scripts/export_lead_sheet.py --help` first, then run it to validate zero fake placeholders and generate the formatted 3-tab `.xlsx` workbook:
   - Tab 1: `Verified Leads` (CRM-ready with `Outreach Status` and clickable source URLs)
   - Tab 2: `Service & Budget Summary` (formula-driven `COUNTIF` lead counts and budget ranges per service)
   - Tab 3: `Methodology & Data Integrity` (research date, search scope, and verified vs. estimated column notes)
3. If a Google Sheets MCP tool is connected, upload or sync the workbook to Google Sheets; otherwise deliver the `.xlsx` file ready for Excel or direct Google Sheets import.

### 5. Final Audit Before Responding

- Confirm zero placeholder domains (`example.com`), fake names (`John Doe`), or unverified URLs exist.
- Report the total verified leads found per service and provide the generated spreadsheet path or link.

## Gotchas

- **Do not fabricate missing contacts:** Small local businesses often do not list an owner's name or email publicly. Write `Not publicly listed` alongside their verified phone number, Facebook page, or Maps listing instead of guessing.
- **Do not confuse market segments with real leads:** Generic personas like "Dhaka Restaurants" are not leads. Always return real, named businesses with verifiable locations and URLs.
- **Budget is always an estimate:** Public sources rarely disclose exact budgets. Ground every estimate in visible business signals and label it with `Est.`.
````

---

## Step 3: Create `.agents/skills/verified-lead-researcher/references/lead-schema.md`

Write the exact content below into `.agents/skills/verified-lead-researcher/references/lead-schema.md`:

```markdown
# Verified Lead Schema and Integrity Rules

## Required Columns (Tab 1: Verified Leads)

| Column | Type | Rule |
| :--- | :--- | :--- |
| Client / Business Name | Verified | Exact legal or trading name from live listing or website |
| Location & Address | Verified | City, area, country, and street address or Google Maps URL |
| Contact Person / Role | Verified | Publicly listed founder, owner, or manager; otherwise `Not publicly listed` |
| Public Contact Info | Verified | Official website, public phone, email, or official social page |
| Matched Service(s) | Matched | 1 to 2 exact services from the user's provided list |
| Observed Need / Evidence | Verified | Concrete issue verified on their live website or listing |
| Est. Budget Range | Estimated | Local currency range prefixed with `Est.` plus brief rationale |
| Priority / Fit | Estimated | `High`, `Medium`, or `Low` |
| Pitch Hook | Generated | 1 personalized sentence referencing the observed gap |
| Source URL | Verified | Direct clickable `http(s)://` URL used to verify the lead |
| Outreach Status | Tracker | Default: `Not Contacted` |
| Notes | Tracker | Blank column for user follow-up notes |

## Prohibited Placeholders

Never output `John Doe`, `Jane Doe`, `Jane Smith`, `ABC Corp`, `info@example.com`, `example.com`, `555-01`, `TBD`, or unverified guesses.
```

---

## Step 4: Create `.agents/skills/verified-lead-researcher/scripts/export_lead_sheet.py`

Write the exact Python script below into `.agents/skills/verified-lead-researcher/scripts/export_lead_sheet.py`:

```python
#!/usr/bin/env python3
"""Validate verified leads JSON and export a 3-tab Excel workbook."""

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

BANNED_PATTERNS = [
    "example.com",
    "john doe",
    "jane doe",
    "jane smith",
    "abc corp",
    "test@test",
    "555-01",
    "placeholder",
    "tbd",
]

HEADERS = [
    "Client / Business Name",
    "Location & Address",
    "Contact Person / Role",
    "Public Contact Info",
    "Matched Service(s)",
    "Observed Need / Evidence",
    "Est. Budget Range",
    "Priority / Fit",
    "Pitch Hook",
    "Source URL",
    "Outreach Status",
    "Notes",
]


def validate_leads(leads: list[dict]) -> list[str]:
    errors = []
    if not leads:
        return ["No leads provided in input JSON."]
    for idx, lead in enumerate(leads, start=1):
        row_text = json.dumps(lead).lower()
        for bad in BANNED_PATTERNS:
            if bad in row_text:
                errors.append(f"Row {idx} contains banned placeholder '{bad}'")
        url = str(lead.get("source_url", "")).strip()
        if not (url.startswith("http://") or url.startswith("https://")):
            errors.append(f"Row {idx} missing valid http(s) source_url")
        if not str(lead.get("business_name", "")).strip():
            errors.append(f"Row {idx} missing business_name")
        if not str(lead.get("location", "")).strip():
            errors.append(f"Row {idx} missing verified location")
        if not str(lead.get("observed_need", "")).strip():
            errors.append(f"Row {idx} missing observed_need")
    return errors


def build_workbook(data: dict, output_path: Path) -> None:
    wb = Workbook()
    header_fill = PatternFill("solid", fgColor="1F4E78")
    header_font = Font(color="FFFFFF", bold=True)
    wrap_left = Alignment(horizontal="left", vertical="top", wrap_text=True)

    # Tab 1: Verified Leads
    ws1 = wb.active
    ws1.title = "Verified Leads"
    ws1.append(HEADERS)
    for col in range(1, len(HEADERS) + 1):
        cell = ws1.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for lead in data["leads"]:
        url = lead["source_url"].strip()
        ws1.append([
            lead["business_name"].strip(),
            lead["location"].strip(),
            lead.get("contact_person", "Not publicly listed").strip() or "Not publicly listed",
            lead.get("public_contact", "Not publicly listed").strip() or "Not publicly listed",
            lead["matched_service"].strip(),
            lead["observed_need"].strip(),
            lead["est_budget"].strip(),
            lead.get("priority", "Medium").strip(),
            lead.get("pitch_hook", "").strip(),
            f'=HYPERLINK("{url}", "Verify Source")',
            "Not Contacted",
            "",
        ])

    for row in ws1.iter_rows(min_row=2, max_row=ws1.max_row, max_col=len(HEADERS)):
        for cell in row:
            cell.alignment = wrap_left

    col_widths = [26, 30, 24, 28, 22, 36, 28, 14, 38, 18, 16, 24]
    for idx, width in enumerate(col_widths, start=1):
        col_letter = ws1.cell(row=1, column=idx).column_letter
        ws1.column_dimensions[col_letter].width = width
    ws1.freeze_panes = "A2"

    # Tab 2: Service & Budget Summary
    ws2 = wb.create_sheet("Service & Budget Summary")
    ws2.append(["Service Name", "Verified Leads Found", "Typical Est. Budget", "Top Observed Pain Points"])
    for col in range(1, 5):
        cell = ws2.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    last_lead_row = len(data["leads"]) + 1
    for i, svc in enumerate(data.get("services", []), start=2):
        ws2.append([
            svc["name"],
            f'=COUNTIF(\'Verified Leads\'!E2:E{last_lead_row}, "*"&A{i}&"*")',
            svc.get("typical_budget", "Varies (Est.)"),
            svc.get("top_pain_points", ""),
        ])
    for idx, width in enumerate([28, 22, 26, 44], start=1):
        ws2.column_dimensions[ws2.cell(row=1, column=idx).column_letter].width = width
    ws2.freeze_panes = "A2"

    # Tab 3: Methodology & Data Integrity
    ws3 = wb.create_sheet("Methodology & Data Integrity")
    ws3.append(["Field", "Details"])
    for col in range(1, 3):
        ws3.cell(row=1, column=col).fill = header_fill
        ws3.cell(row=1, column=col).font = header_font
    ws3.append(["Research Date", str(date.today())])
    ws3.append(["Target Market / Location", data.get("target_market", "Not specified")])
    ws3.append(["Verified Columns", "Business Name, Location, Contact Person, Public Contact, Observed Need, Source URL"])
    ws3.append(["Estimated Columns", "Est. Budget Range and Priority/Fit are market estimates, not confirmed client quotes."])
    ws3.column_dimensions["A"].width = 28
    ws3.column_dimensions["B"].width = 72

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate and export verified leads to a 3-tab Excel sheet.")
    parser.add_argument("--input", required=True, help="Path to verified leads JSON file")
    parser.add_argument("--output", required=True, help="Output .xlsx file path")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    errors = validate_leads(data.get("leads", []))
    if errors:
        print("VALIDATION FAILED:\n" + "\n".join(errors), file=sys.stderr)
        sys.exit(1)

    build_workbook(data, Path(args.output))
    print(f"Success: Exported {len(data['leads'])} verified leads to {args.output}")


if __name__ == "__main__":
    main()
```

---

## Step 5: Create `.agents/skills/verified-lead-researcher/examples/sample-leads.json`

Write the schema template below into `.agents/skills/verified-lead-researcher/examples/sample-leads.json`:

```json
{
  "target_market": "Dhaka, Bangladesh",
  "services": [
    {
      "name": "AI Chatbot",
      "typical_budget": "Est. 15,000-40,000 BDT",
      "top_pain_points": "Manual Facebook/WhatsApp replies and slow lead response"
    }
  ],
  "leads": [
    {
      "business_name": "<Exact verified business name>",
      "location": "<Verified area, city, and street address>",
      "contact_person": "Not publicly listed",
      "public_contact": "<Verified website or public phone>",
      "matched_service": "AI Chatbot",
      "observed_need": "<Exact issue observed on live website or page>",
      "est_budget": "Est. 20,000-35,000 BDT (mid-size clinic with active social ads)",
      "priority": "High",
      "pitch_hook": "<1-sentence pitch referencing the observed gap>",
      "source_url": "https://<verified-live-url>"
    }
  ]
}
```

---

## Step 6: Automated Verification (Run After Creating Files)

After creating all files above, run these checks in the terminal:

1. Ensure `openpyxl` is installed:
   ```bash
   python -c "import openpyxl" || pip install openpyxl
   ```
2. Verify the script CLI works:
   ```bash
   python .agents/skills/verified-lead-researcher/scripts/export_lead_sheet.py --help
   ```
3. Verify the skill structure and frontmatter:
   - Confirm `.agents/skills/verified-lead-researcher/SKILL.md` exists, contains valid YAML frontmatter with `name` and `description`, and is under 500 lines.
   - If using the Antigravity CLI, run `/skills reload`.
4. Report completion and provide a ready-to-run `/verified-lead-researcher` test command.

---

## Official Antigravity References

- [Google Antigravity Docs: Agent Skills](https://antigravity.google/docs/skills/)
- [Google Antigravity Docs: Workflows to Skills Migration](https://antigravity.google/docs/migration/workflows-to-skills/)
