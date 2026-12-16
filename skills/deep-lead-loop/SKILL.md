---
name: deep-lead-loop
description: >-
  Master 5-step multi-agent lead generation workflow: (1) ICP & service plan, (2) parallel
  domain-specialist prospect discovery, (3) live website/listing gap audit & budget scoring,
  (4) independent Reviewer #2 zero-fabrication fact-check, and (5) personalized outreach kit +
  validated 4-tab Excel & Markdown export. Use when executing an end-to-end verified lead
  generation run orchestrated by lead-router.
---

# Deep Lead Loop (5-Step Multi-Agent Workflow)

Execute end-to-end verified client research as a structured, stateful 5-step multi-agent pipeline with clean JSON handoffs and zero fabricated data.

## Run Directory Setup

Create a dedicated run folder: `leads_workspace/<market-slug>-<YYYYMMDD>/`. Every stage reads the prior stage's JSON and writes its own output so parallel subagents never overwrite each other.

## Step 1: Plan ICP & Service-to-Specialist Allocation

Write `01_icp_plan.json` containing:
- `target_market`, `currency`, `target_lead_count`
- `services`: list of `{name, typical_budget, ideal_buyer_signals, top_pain_points}`
- `specialist_assignments`: split the target lead quota across 1–3 Domain Specialists (`local-smb-leads`, `b2b-saas-leads`, `ecommerce-d2c-leads`, `enterprise-industrial-leads`, `general-market-leads`), requesting **~30% extra raw candidates** (e.g., 20 raw candidates to yield 15 QA-verified leads after filtering).

## Step 2: Parallel Discovery Fan-Out (Multi-Agent)

Launch each assigned Domain Specialist **in parallel** using `invoke_subagent` with distinct Roles (such as `"Local SMB Prospector"`, `"E-commerce D2C Prospector"`, `"B2B SaaS Prospector"`):
- **Subagent Type Rule (Important):**
  - Use `TypeName: "self"` when subagents write their own `02_candidates_<domain>.json` shard file directly to `leads_workspace/<run-id>/`.
  - Use `TypeName: "research"` (read-only sandbox) **only** when subagents return structured JSON in their message reply for the coordinator to merge and write to disk.
- Instruct each subagent to read its assigned Domain Specialist `SKILL.md` (e.g., `local-smb-leads/SKILL.md`).
- Require every candidate to come from a **live web search, Google Maps listing, or live page inspection** during this session.
- **Over-quota rule:** Never pad a shard with guesses if fewer real leads are found; return only verified candidates.

## Step 3: Live Gap Audit & Budget Capacity Scoring

Merge all `02_candidates_*.json` shards, deduplicate by normalized business name and domain, and run two analysis passes:
1. **Follow `website-gap-auditor`:** Run its bundled `scripts/scan_prospect_sites.py` (`--input <path>/02_merged_candidates.json --output <path>/03a_scanned_candidates.json`) when network access is available, and inspect live listings/pages to confirm active operations, record concrete observed gaps, and assign the exact **1–2 matched services** from `01_icp_plan.json`. Drop any dead/closed businesses.
2. **Follow `budget-capacity-scorer`:** Use detected tech/ad-pixel signals (e.g., Meta Pixel, GTM, Shopify) plus footprint/review signals to score spending capacity in local currency (`Est. ...` + observable rationale) and assign `High`, `Medium`, or `Low` priority fit.

Save the enriched dataset to `03_audited_leads.json`.

## Step 4: Independent Zero-Fabrication QA (`lead-fact-checker`)

Spawn an independent **Reviewer #2 QA subagent** (`TypeName: "self"`, `Role: "Lead QA Fact-Checker"`) following `lead-fact-checker/SKILL.md`:
1. Run `lead-fact-checker`'s `scripts/audit_leads_json.py`:
   ```bash
   python <skills-dir>/lead-fact-checker/scripts/audit_leads_json.py \
     --input <path>/03_audited_leads.json \
     --report <path>/04_qa_report.json \
     --clean-output <path>/04_clean_leads.json \
     --history leads_workspace/seen_leads.json
   ```
2. Audit every row for invented names, unverified URLs, generic personas, missing `Est.` labels, cross-run repeats, or weak evidence-to-service matches.
3. Quarantine failed rows into `rejected_leads` inside `04_qa_report.json` with exact reasons.
4. If verified lead count drops below 80% of target, trigger one targeted backfill pass with the relevant Domain Specialist and re-audit.

## Step 5: Outreach Kit & Multi-Format Export

1. **Follow `outreach-pitch-writer`:** Generate evidence-backed personalized outreach (`pitch_hook`, cold email subject/body, WhatsApp/DM opener, LinkedIn note, and 2 follow-up angles) for every QA-approved lead, writing `05_verified_leads.json`.
2. **Follow `lead-sheet-exporter`:** Run its bundled `scripts/export_lead_sheet.py`:
   ```bash
   python <skills-dir>/lead-sheet-exporter/scripts/export_lead_sheet.py \
     --input leads_workspace/<run-id>/05_verified_leads.json \
     --output leads_workspace/<run-id>/verified_leads.xlsx \
     --markdown-report leads_workspace/<run-id>/lead_intelligence_report.md \
     --csv-dir leads_workspace/<run-id>/csv
   ```
3. Update cross-run deduplication memory with `--update-history leads_workspace/seen_leads.json` via `audit_leads_json.py` so future runs skip already-exported businesses.
4. Present the user with total verified leads per service, High-priority highlights, QA summary, and clickable paths to `.xlsx`, `.csv`, and `.md` outputs.
