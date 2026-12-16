# Multi-Agent Lead Generation Suite — Skills Catalog (12 Skills)

A layered, multi-agent Antigravity skill suite modeled on a **Router → Domain Specialists → Workflow & QA** architecture for discovering real, verifiable clients with zero fabricated data.

## Skills Catalog (12 Skills)

| Layer | Skill | Purpose |
| :--- | :--- | :--- |
| **Router** | `lead-router` | Detects target market, currency, services & task mode; routes to domain specialists and chains workflow skills |
| **Domain** | `local-smb-leads` | Google Maps, local directories & street-level SMBs (clinics, restaurants, real estate, salons, retail) |
| **Domain** | `b2b-saas-leads` | B2B SaaS, software firms, agencies & startups (tech stack, hiring signals, LinkedIn/Clutch/GitHub) |
| **Domain** | `ecommerce-d2c-leads` | Shopify/WooCommerce/F-commerce D2C brands (storefront UX, ad signals, checkout & DM order gaps) |
| **Domain** | `enterprise-industrial-leads` | Factories, exporters, hospital chains, universities & mid-market accounts (legacy portals, multi-branch ops) |
| **Domain** | `general-market-leads` | Universal fallback for hospitality, law/accounting, NGOs, creators, niche & cross-sector discovery |
| **Workflow** | `deep-lead-loop` | 5-step multi-agent loop: ICP plan → parallel specialist search → live gap audit → QA fact-check → outreach & export |
| **Workflow** | `website-gap-auditor` | Live website, Google Business Profile & social-page audit proving exact 1–2 matched services |
| **Workflow** | `budget-capacity-scorer` | Transparent `(Est.)` local-currency spending-capacity model & High/Medium/Low fit scoring from observable signals |
| **Workflow** | `lead-fact-checker` | Independent "Reviewer #2" zero-fabrication QA audit (`audit_leads_json.py`) + PASS/FAIL verification ledger |
| **Workflow** | `outreach-pitch-writer` | Evidence-backed personalized outreach kit (Cold Email, WhatsApp/DM, LinkedIn note & Day 3 / Day 7 follow-ups) |
| **Workflow** | `lead-sheet-exporter` | Schema-validated 4-tab `.xlsx` CRM workbook + executive `.md` Lead Intelligence Report (`export_lead_sheet.py`) |

*(Backward compatibility: `/verified-lead-researcher` remains active as an umbrella alias that routes straight into `lead-router` → `deep-lead-loop`.)*

---

## Multi-Agent Workflow Pipeline

```mermaid
flowchart TD
    U["User Prompt (Services + Market + Mode)"] --> R["Layer 1: lead-router"]
    R --> L["Layer 3: deep-lead-loop (01_icp_plan.json)"]

    L --> D1["Subagent: local-smb-leads"]
    L --> D2["Subagent: b2b-saas-leads"]
    L --> D3["Subagent: ecommerce-d2c-leads"]
    L --> D4["Subagent: enterprise-industrial-leads"]
    L --> D5["Subagent: general-market-leads"]

    D1 --> M["Merge & Deduplicate (02_candidates_*.json)"]
    D2 --> M
    D3 --> M
    D4 --> M
    D5 --> M

    M --> A["website-gap-auditor (Live Site/GBP Evidence)"]
    A --> B["budget-capacity-scorer (Est. Local Budget + Fit)"]
    B --> Q["Independent Subagent: lead-fact-checker (Reviewer #2)"]
    Q -- "FAIL / Quarantined Rows" --> R2["Backfill if < 80% Target"]
    Q -- "PASS (04_qa_report.json)" --> O["outreach-pitch-writer (Cold Email / WhatsApp / LinkedIn)"]
    O --> E["lead-sheet-exporter (4-Tab .xlsx + Executive .md Report)"]
```

---

## Automated CLI Helpers Included

1. **Live Website Technical, SEO, CMS & Chat-Widget Scanner (Stdlib-Only)**
   ```bash
   python .agents/skills/website-gap-auditor/scripts/scan_prospect_sites.py --url https://example-prospect.com
   python .agents/skills/website-gap-auditor/scripts/scan_prospect_sites.py --input <candidates.json> --output <scanned.json>
   ```

2. **Zero-Fabrication QA Auditor & Cross-Run Deduplication**
   ```bash
   python .agents/skills/lead-fact-checker/scripts/audit_leads_json.py --input <audited.json> --report <qa_report.json> --clean-output <clean.json> --history leads_workspace/seen_leads.json --update-history
   ```
   *(Add `--check-urls` for live HTTP reachability testing and `--strict` to fail on any rejected row.)*

3. **4-Tab CRM Excel, UTF-8 CSV & Markdown Report Exporter**
   ```bash
   python .agents/skills/lead-sheet-exporter/scripts/export_lead_sheet.py --input <verified.json> --output <verified_leads.xlsx> --markdown-report <report.md> --csv-dir <csv_dir>
   ```

---

## Quick-Start Commands

### 1. Full Multi-Agent Pipeline (Recommended)
```text
/lead-router Find 15 real, verified clients in Dhaka, Bangladesh (BDT) for my 4 services:
1. Website Redesign
2. AI WhatsApp & Messenger Support Chatbot
3. Local SEO & Google Business Profile Optimization
4. Meta Ads & Conversion Funnel Setup

Fan out across the relevant domain specialists, audit their live websites/pages, estimate realistic budgets, run the independent Reviewer #2 fact-check, write personalized outreach scripts, and export the 4-tab Excel CRM sheet + Markdown report.
```

### 2. Audit an Existing List of Prospects
```text
/website-gap-auditor Audit these 5 businesses against my services [list services] and score their spending capacity with budget-capacity-scorer: [paste URLs/names]
```

### 3. QA Fact-Check an Existing Lead File
```text
/lead-fact-checker Audit my lead JSON file for fabricated contacts, dead URLs, duplicates, and missing Est. labels.
```
