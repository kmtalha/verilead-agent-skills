<p align="center">
  <img src="./assets/verilead-banner.jpg" alt="VeriLead — 12-Skill Multi-Agent Verified Lead Generation Suite" width="100%" />
</p>

# VeriLead — Multi-Agent Verified Lead Generation Skills for AI Agents

[![Agent Skills](https://img.shields.io/badge/Antigravity%20Skills-12%20Multi--Agent%20Skills-1F4E78?style=for-the-badge)](./SKILLS_CATALOG.md)
[![Zero Fabrication](https://img.shields.io/badge/QA%20Gate-Zero--Fabrication%20Verified-274E13?style=for-the-badge)](#zero-fabrication-qa-gate)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](./requirements.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](./LICENSE)

**A production-ready 12-skill multi-agent AI lead generation workflow for Google Antigravity, Claude Code, Cursor, and open Agent Skill runners.**

Find **real, verifiable B2B, SaaS, E-commerce, Enterprise, and Local SMB clients**, automatically scan their live websites for technical/SEO/AI-chatbot gaps, estimate realistic local-currency budgets (`Est.`), enforce an independent **"Reviewer #2" zero-fabrication QA gate**, write evidence-backed cold outreach (Email, WhatsApp/DM, LinkedIn), and export a **4-tab Excel CRM workbook + UTF-8 CSVs + Markdown Executive Report**.

---

## Why This Multi-Agent Suite Ranks Above Single-Prompt AI Lead Tools

Most AI lead-generation prompts hallucinate fake company names (`ABC Corp`), fake contacts (`John Doe`, `info@example.com`), generic market segments ("Dhaka Restaurants"), and vague sales pitches. This repository fixes every one of those failure modes with a layered **Router → Parallel Domain Specialists → Workflow & Deterministic QA** architecture:

| Capability | Generic Single-Prompt AI | Multi-Agent Verified Lead Suite (This Repo) |
| :--- | :--- | :--- |
| **Lead Discovery** | Hallucinates names or lists generic personas | Fans out 5 specialized live-search agents (`local-smb`, `b2b-saas`, `ecommerce-d2c`, `enterprise`, `general`) |
| **Website & Tech Audit** | Guesses generic needs ("Needs SEO") | Runs deterministic Python HTML scanner (`scan_prospect_sites.py`) for SSL, mobile viewport, CMS, chat widgets & ad pixels |
| **Missing Contact Info** | Invents fake owner names & emails | Strictly enforces `Not publicly listed` alongside verified phone/website/social URLs |
| **Budget Estimation** | Random numbers presented as facts | Transparent local-currency `Est.` ranges grounded in observable signals (branches, ads, Meta Pixel, hiring) |
| **Quality Assurance** | Agent grades its own output | Independent **Reviewer #2** subagent + `audit_leads_json.py` quarantines placeholders, bad URLs & cross-run repeats |
| **Deliverables** | Unstructured markdown chat text | Formula-driven **4-tab `.xlsx` CRM** + **`.csv`** (HubSpot/Instantly/Apollo) + **Markdown Intelligence Report** |

---

## Multi-Agent Workflow Architecture

```mermaid
flowchart TD
    U["User Brief (Services + Market + Currency)"] --> R["Layer 1: lead-router"]
    R --> L["Layer 3: deep-lead-loop (01_icp_plan.json)"]

    L --> D1["Subagent: local-smb-leads"]
    L --> D2["Subagent: b2b-saas-leads"]
    L --> D3["Subagent: ecommerce-d2c-leads"]
    L --> D4["Subagent: enterprise-industrial-leads"]
    L --> D5["Subagent: general-market-leads"]

    D1 & D2 & D3 & D4 & D5 --> M["Merge & Deduplicate (02_candidates_*.json)"]
    M --> A["website-gap-auditor + scan_prospect_sites.py"]
    A --> B["budget-capacity-scorer (Est. Local Budget + Fit)"]
    B --> Q["Independent Reviewer #2: lead-fact-checker + audit_leads_json.py"]
    Q -- "Quarantined / Below Quota" --> BF["Targeted Backfill Pass"]
    Q -- "PASS + Cross-Run Dedup" --> O["outreach-pitch-writer (Email / WhatsApp / LinkedIn)"]
    O --> E["lead-sheet-exporter + export_lead_sheet.py (4-Tab .xlsx + .csv + .md)"]
```

---

## Skills Catalog (12 Modular Agent Skills)

Every skill lives in [`.agents/skills/`](./.agents/skills/) with progressive-disclosure YAML frontmatter (`SKILL.md` under 80 lines each) for minimal token overhead:

| Layer | Skill | Purpose |
| :--- | :--- | :--- |
| **Router** | [`lead-router`](./.agents/skills/lead-router/SKILL.md) | Detects target market, currency, services & task mode; routes to domain specialists and chains workflows |
| **Domain** | [`local-smb-leads`](./.agents/skills/local-smb-leads/SKILL.md) | Google Maps, local directories & street-level SMBs (clinics, restaurants, real estate, salons, retail) |
| **Domain** | [`b2b-saas-leads`](./.agents/skills/b2b-saas-leads/SKILL.md) | B2B SaaS, software houses, agencies & startups (tech stack, hiring signals, LinkedIn/Clutch/GitHub) |
| **Domain** | [`ecommerce-d2c-leads`](./.agents/skills/ecommerce-d2c-leads/SKILL.md) | Shopify, WooCommerce & F-commerce D2C brands (checkout friction, Meta ads, manual DM order gaps) |
| **Domain** | [`enterprise-industrial-leads`](./.agents/skills/enterprise-industrial-leads/SKILL.md) | Manufacturing, RMG exporters, hospital chains, private universities & mid-market accounts |
| **Domain** | [`general-market-leads`](./.agents/skills/general-market-leads/SKILL.md) | Universal fallback for hospitality, law/accounting, NGOs, creators, niche & cross-sector discovery |
| **Workflow** | [`deep-lead-loop`](./.agents/skills/deep-lead-loop/SKILL.md) | 5-step multi-agent orchestrator: ICP plan → parallel fan-out → live audit → QA gate → multi-format export |
| **Workflow** | [`website-gap-auditor`](./.agents/skills/website-gap-auditor/SKILL.md) | Live website, GBP & social audit powered by [`scan_prospect_sites.py`](./.agents/skills/website-gap-auditor/scripts/scan_prospect_sites.py) |
| **Workflow** | [`budget-capacity-scorer`](./.agents/skills/budget-capacity-scorer/SKILL.md) | Transparent `(Est.)` local-currency spending capacity & High/Medium/Low ICP fit scoring |
| **Workflow** | [`lead-fact-checker`](./.agents/skills/lead-fact-checker/SKILL.md) | Independent "Reviewer #2" zero-fabrication audit powered by [`audit_leads_json.py`](./.agents/skills/lead-fact-checker/scripts/audit_leads_json.py) |
| **Workflow** | [`outreach-pitch-writer`](./.agents/skills/outreach-pitch-writer/SKILL.md) | Evidence-backed Cold Email, WhatsApp/DM, LinkedIn note & Day 3 / Day 7 follow-up cadence |
| **Workflow** | [`lead-sheet-exporter`](./.agents/skills/lead-sheet-exporter/SKILL.md) | Validated 4-tab `.xlsx` CRM + `.csv` + `.md` report via [`export_lead_sheet.py`](./.agents/skills/lead-sheet-exporter/scripts/export_lead_sheet.py) |

*(Includes [`verified-lead-researcher`](./.agents/skills/verified-lead-researcher/SKILL.md) as a backward-compatible entry alias.)*

---

## Quick Start (30 Seconds)

### 1. Clone & Install Dependencies

```bash
git clone https://github.com/kmtalha/verilead-agent-skills.git
cd verilead-agent-skills
pip install -r requirements.txt
```

### 2. Activate in Google Antigravity IDE / CLI

Open this folder as your workspace (Antigravity automatically discovers `.agents/skills/*/SKILL.md`; in CLI run `/skills reload`).  
To make the suite available across **all** projects globally, copy `.agents/skills/*` into `~/.gemini/config/skills/`.

### 3. Run Your First Multi-Agent Lead Generation Prompt

#### Example A — Local SMB + E-commerce Agency (Any City & Local Currency)
```text
/lead-router Find 15 real, verified clients in Dhaka, Bangladesh (BDT) for my 4 services:
1. Website Redesign
2. AI WhatsApp & Messenger Support Chatbot
3. Local SEO & Google Business Profile Optimization
4. Meta Ads & Conversion Funnel Setup

Fan out across the relevant domain specialists, scan their live websites, estimate budgets, run the Reviewer #2 fact-check, write personalized outreach scripts, and export the 4-tab Excel CRM sheet, CSVs, and Markdown report.
```

#### Example B — B2B SaaS & Tech Agencies (US / UK / Global USD)
```text
/lead-router Find 15 verified B2B SaaS and IT agencies in Austin, Texas (USD) that need AI workflow automation or landing-page CRO. Audit their live sites, score spending capacity, verify zero fabrication, and build the outreach kit + CRM workbook.
```

#### Example C — Audit Your Own Existing Lead List
```text
/website-gap-auditor Scan these 10 business websites against my services [list services], estimate each client's spending capacity with budget-capacity-scorer, verify with lead-fact-checker, and export the CRM workbook.
```

---

## Built-In Python Automation Toolkit

All three helper scripts run standalone via CLI or automatically inside the multi-agent workflow:

### 1. Live Website Technical & Chat-Widget Scanner (Stdlib-Only)
Detects HTTPS/SSL enforcement, mobile viewport tags, SEO `<title>`/`<h1>`/meta description gaps, CMS (`Shopify`, `WooCommerce`, `WordPress`, `Wix`, `Webflow`, `Next.js`), live chat/booking widgets (`WhatsApp`, `Messenger`, `Tawk.to`, `Crisp`, `Intercom`, `HubSpot`, `Calendly`), outdated copyright years, and ad pixels (`Meta Pixel`, `GTM`, `GA4`, `TikTok Pixel`):

```bash
python .agents/skills/website-gap-auditor/scripts/scan_prospect_sites.py --url https://example-client-site.com
# Or batch-scan a candidate JSON file:
python .agents/skills/website-gap-auditor/scripts/scan_prospect_sites.py --input candidates.json --output scanned.json
```

### 2. Zero-Fabrication QA Gate & Cross-Run Deduplication (`#zero-fabrication-qa-gate`)
Blocks banned placeholders (`John Doe`, `example.com`, `555-01`, `TBD`), generic segments (`Local Dental Clinics`), missing `Est.` labels, invalid URLs, intra-batch duplicates, and **cross-run repeats** via persistent `seen_leads.json` history:

```bash
python .agents/skills/lead-fact-checker/scripts/audit_leads_json.py \
  --input 03_audited_leads.json \
  --report 04_qa_report.json \
  --clean-output 04_clean_leads.json \
  --history leads_workspace/seen_leads.json \
  --update-history
```

*(Add `--check-urls` for live HTTP reachability checks and `--strict` to exit non-zero on any rejected lead.)*

### 3. Multi-Format CRM Exporter (4-Tab `.xlsx` + `.csv` + `.md`)
Generates:
- **4-Tab Excel CRM (`verified_leads.xlsx`)**:
  1. `Verified Leads` — 14 columns, clickable `=HYPERLINK(...)` source URLs, color-coded `High`/`Medium`/`Low` priority badges, auto-filters, frozen headers
  2. `Service & Budget Summary` — Live `=COUNTIF`, `=COUNTIFS`, and `=SUM` formulas per service
  3. `Outreach Kit` — Cold Email Subject/Body, WhatsApp/DM opener, LinkedIn note, Day 3 & Day 7 follow-ups
  4. `Methodology & QA Audit` — Audit date, specialists used, Reviewer #2 verdict & filtered counts
- **UTF-8-BOM CSVs (`verified_leads.csv`, `outreach_kit.csv`)** — Ready for HubSpot, Zoho Bigin, Apollo, Instantly, Smartlead, or Google Sheets
- **Executive Markdown Report (`lead_intelligence_report.md`)**

```bash
python .agents/skills/lead-sheet-exporter/scripts/export_lead_sheet.py \
  --input 05_verified_leads.json \
  --output verified_leads.xlsx \
  --markdown-report lead_intelligence_report.md \
  --csv-dir csv_exports
```

---

## Frequently Asked Questions (FAQ)

### How does this prevent AI agents from fabricating emails or fake clients?
Every lead must pass through `lead-fact-checker` and `audit_leads_json.py` before export. The validator automatically rejects banned placeholders, invalid URLs, generic industry personas, and duplicate records, and enforces `Not publicly listed` whenever a founder name or direct email is absent from live public pages.

### Does this work outside Google Antigravity?
Yes. Every skill follows the open `SKILL.md` frontmatter convention (`name` + `description` + modular `references/` and `scripts/`), so it works natively in **Google Antigravity IDE/CLI** and adapts cleanly to **Claude Code, Cursor, Gemini CLI, and custom Python/LangGraph/CrewAI agent pipelines**. The 3 Python CLI tools work completely standalone.

### Can I run recurring weekly lead generation without pitching the same client twice?
Yes. Pass `--history leads_workspace/seen_leads.json --update-history` to `audit_leads_json.py`. It tracks normalized business names and domains (preserving full paths on shared platforms like Facebook, Instagram, LinkedIn, and Google Maps) so previously exported prospects are automatically skipped.

### How does the budget estimator work if companies don't publish their budget?
`budget-capacity-scorer` never claims a quote is confirmed. Every estimate is prefixed with `Est.` and grounded in directly observable public signals — multi-branch footprint, active Meta Pixel / Google Ads / social promotions, hiring volume, Shopify/SaaS stack, and local-market agency pricing benchmarks.

---

## Repository Structure

```text
.
├── .agents/skills/
│   ├── lead-router/                 # Layer 1: Intent router & routing matrix
│   ├── local-smb-leads/             # Layer 2: Maps & local SMB prospector
│   ├── b2b-saas-leads/              # Layer 2: B2B SaaS, tech & agency prospector
│   ├── ecommerce-d2c-leads/         # Layer 2: Shopify/Woo/F-commerce prospector
│   ├── enterprise-industrial-leads/ # Layer 2: Mid-market & industrial prospector
│   ├── general-market-leads/        # Layer 2: Universal fallback prospector
│   ├── deep-lead-loop/              # Layer 3: 5-step multi-agent workflow loop
│   ├── website-gap-auditor/         # Layer 3: Live site scanner & checklist
│   ├── budget-capacity-scorer/      # Layer 3: Est. local budget & fit rubric
│   ├── lead-fact-checker/           # Layer 3: Reviewer #2 QA + dedup script
│   ├── outreach-pitch-writer/       # Layer 3: Multi-channel cold outreach writer
│   ├── lead-sheet-exporter/         # Layer 3: 4-tab Excel + CSV + MD exporter
│   └── verified-lead-researcher/    # Backward-compatible umbrella alias
├── assets/
│   ├── verilead-banner.jpg          # GitHub hero & social preview banner
│   └── verilead-logo.jpg            # Square brand icon
├── SKILLS_CATALOG.md                # Visual catalog & quick-start guide
├── GITHUB_SEO_SETUP.md              # GitHub topics, metadata & release checklist
├── llms.txt                         # Machine-readable AI discovery index
├── requirements.txt                 # Python dependencies (openpyxl)
├── LICENSE                          # MIT License
└── README.md
```

---

## Contributing & Support

Pull requests for new vertical discovery specialists (e.g., `real-estate-leads`, `healthcare-leads`, `agency-rfp-leads`), CRM connectors, or additional CMS/chat detectors are welcome! If this multi-agent skill suite saves you hours of manual prospecting, consider giving the repo a **Star** on GitHub.
