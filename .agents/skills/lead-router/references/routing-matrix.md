# Lead Suite Routing Matrix & Stage Handoff Contract

## 1. Mode-to-Skill Chaining Table

| User Intent / Mode | Trigger Examples | Skill Chain |
| :--- | :--- | :--- |
| **Full Lead Generation (Default)** | "Find 15 clients for my 4 services in Dhaka", "Build a verified outreach sheet" | `lead-router` -> `deep-lead-loop` -> [1–3 Domain Specialists in parallel] -> `website-gap-auditor` -> `budget-capacity-scorer` -> `lead-fact-checker` -> `outreach-pitch-writer` -> `lead-sheet-exporter` |
| **Quick Discovery Sprint** | "Give me 5 quick local leads", "--quick" | `lead-router` -> [1 Domain Specialist] -> `website-gap-auditor` -> `lead-fact-checker` -> `lead-sheet-exporter` |
| **Audit My Lead List** | "Check these 10 websites and tell me which service to pitch" | `lead-router` -> `website-gap-auditor` -> `budget-capacity-scorer` -> `lead-fact-checker` -> `lead-sheet-exporter` |
| **Outreach Campaign Pack** | "Write cold emails and WhatsApp scripts for these verified leads" | `lead-router` -> `outreach-pitch-writer` -> `lead-sheet-exporter` |
| **QA / Fact-Check Existing Sheet** | "Verify if these leads are real and check their URLs" | `lead-router` -> `lead-fact-checker` |

## 2. Service-to-Domain Specialist Mapping

| Service Type | Primary Domain Specialist | Secondary Specialist |
| :--- | :--- | :--- |
| Website Redesign / Landing Pages | `local-smb-leads` | `ecommerce-d2c-leads`, `b2b-saas-leads` |
| AI Customer Support / WhatsApp / Messenger Bot | `ecommerce-d2c-leads` | `local-smb-leads` |
| Local SEO / Google Business Profile | `local-smb-leads` | `general-market-leads` |
| Paid Ads / CRO / Funnel Optimization | `ecommerce-d2c-leads` | `b2b-saas-leads` |
| Data Engineering / BI / AI Workflow Automation | `b2b-saas-leads` | `enterprise-industrial-leads` |
| Custom ERP / Portal / Industrial Digitization | `enterprise-industrial-leads` | `b2b-saas-leads` |
| Consulting / Content / Branding / Niche B2B | `general-market-leads` | `b2b-saas-leads` |

## 3. Shared Workspace Artifact Contract

Every multi-agent run writes intermediate artifacts into `leads_workspace/<run-id>/`:

```text
leads_workspace/<run-id>/
├── 01_icp_plan.json          # Scope, services, currency, assigned domain specialists
├── 02_candidates_<domain>.json # Raw live-discovered prospects per parallel specialist
├── 03_audited_leads.json     # Enriched with live gap evidence + (Est.) budget & priority
├── 04_qa_report.json         # Independent Reviewer #2 audit log (PASS/FAIL + removals)
├── 05_verified_leads.json    # Final clean dataset (with outreach kit) ready for export
├── verified_leads.xlsx       # 4-tab formatted CRM Excel workbook
└── lead_intelligence_report.md # Executive summary & next actions
```

## 4. Multi-Agent Parallelism Guidelines

- **Subagent Type Selection:** Use `TypeName: "self"` for subagents that write shard JSON files or execute Python audit scripts (`audit_leads_json.py`, `scan_prospect_sites.py`). Use `TypeName: "research"` (read-only) only when subagents return JSON payloads in chat messages for the coordinator to save.
- **1–10 leads (single niche):** Run 1 Domain Specialist directly or via 1 subagent, then run an independent `lead-fact-checker` subagent before export.
- **11–25 leads (2–3 niches):** Fan out 2–3 parallel `invoke_subagent` calls (one per Domain Specialist, each writing its own `02_candidates_<domain>.json`), then merge and run Audit -> Budget -> independent QA -> Outreach -> Export.
- **25+ leads (multi-city / multi-vertical):** Use `run_workflow` to fan out discovery and website auditing across shards cleanly, then aggregate into `05_verified_leads.json`.
- **Cross-Run Memory:** Persist exported leads in `leads_workspace/seen_leads.json` so recurring weekly runs automatically filter previously contacted businesses.
