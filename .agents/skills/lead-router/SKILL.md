---
name: lead-router
description: >-
  Entry-point router for the 12-skill multi-agent Lead Generation Suite. Detects target market,
  local currency, language, service catalog, business verticals, and requested deliverable mode,
  then routes to the right Domain Discovery specialist skills and chains the Workflow skills
  (deep-lead-loop, website-gap-auditor, budget-capacity-scorer, lead-fact-checker,
  outreach-pitch-writer, lead-sheet-exporter). Use whenever the user asks to find clients or
  verified leads, research who needs their services, audit prospect websites, estimate client
  budgets, write personalized cold outreach, or build a lead-generation spreadsheet or CRM sheet.
---

# Lead Router (Multi-Agent Entry Point)

Route every lead-generation, client-research, prospect-audit, or outreach request through the 3-layer **Multi-Agent Lead Generation Suite** so real prospects are discovered in parallel, audited on live evidence, fact-checked with zero fabrication, and exported cleanly.

## 12-Skill Architecture

Read [routing-matrix.md](./references/routing-matrix.md) for the full routing table and handoff contract.

- **Layer 1 — Router:** `lead-router` (this skill)
- **Layer 2 — Domain Discovery Specialists (pick 1 to 3 based on ICP):**
  - `local-smb-leads` — Local physical/service SMBs (Google Maps, clinics, restaurants, real estate, salons, retail)
  - `b2b-saas-leads` — B2B software, IT agencies, startups, tech & consulting firms
  - `ecommerce-d2c-leads` — Shopify/WooCommerce/F-commerce D2C stores & consumer brands
  - `enterprise-industrial-leads` — Factories, healthcare networks, universities, exporters & mid-market accounts
  - `general-market-leads` — Universal fallback (hospitality, legal, NGOs, creators, niche or mixed verticals)
- **Layer 3 — Workflow & QA Agents (chain in order):**
  - `deep-lead-loop` — Master 5-step multi-agent orchestrator (plan -> parallel discovery -> audit -> QA -> export)
  - `website-gap-auditor` — Live website/GBP/social evidence audit matching exact 1–2 services
  - `budget-capacity-scorer` — Transparent `(Est.)` local-currency budget & High/Medium/Low fit scoring
  - `lead-fact-checker` — Independent "Reviewer #2" zero-fabrication verification & PASS/FAIL sign-off
  - `outreach-pitch-writer` — Evidence-backed Cold Email, WhatsApp/DM, LinkedIn & 3-step follow-up kit
  - `lead-sheet-exporter` — Validated 4-tab `.xlsx` CRM workbook + executive `.md` Lead Intelligence Report

## Step 1: Parse Request & Confirm Scope

Extract these five parameters from the user prompt:
1. **Services offered** (e.g., 3–6 agency, AI, web, SEO, marketing, or consulting services + optional prices).
2. **Target geography & currency** (e.g., Dhaka/BDT, London/GBP, Austin/USD, Dubai/AED, or Global/USD).
3. **Target verticals / ICP** (infer from services if unspecified, or route across 2–3 relevant Domain Specialists).
4. **Target lead volume** (default: `15` verified leads; use `--quick` / `5–8` for fast checks, `25+` for batch workflows).
5. **Task mode**:
   - **Full Pipeline (default):** Find verified leads + audit gaps + estimate budgets + QA + outreach hooks + `.xlsx` export -> chain `deep-lead-loop`.
   - **Discovery Only:** Only need named, verified businesses -> route directly to selected Domain Specialist(s) + `lead-fact-checker`.
   - **Audit Existing List:** User provides a list/CSV of businesses -> chain `website-gap-auditor` -> `budget-capacity-scorer` -> `lead-fact-checker` -> `lead-sheet-exporter`.
   - **Outreach Only:** User provides verified leads -> run `outreach-pitch-writer` (and optionally re-export via `lead-sheet-exporter`).
   - **QA Check Only:** User asks to verify an existing lead sheet -> run `lead-fact-checker`.

If **both** the service list and target location are missing, ask for them in one brief message before dispatching agents.

## Step 2: Select Domain Specialists

Map each service/vertical to 1–3 Domain Specialists:
- Local SEO, Google Business Profile, clinic/restaurant/local chatbots, local ads -> `local-smb-leads`
- B2B automation, SaaS UI/UX, DevOps, AI agents, lead gen for tech firms -> `b2b-saas-leads`
- Shopify/WooCommerce redesign, CRO, Meta/TikTok ads, WhatsApp/Messenger order bots -> `ecommerce-d2c-leads`
- ERP/CRM integration, custom AI/data pipelines, B2B export portals, ISO/industrial digitization -> `enterprise-industrial-leads`
- Mixed, ambiguous, legal/education/NGO/creator niches -> `general-market-leads`

## Step 3: Dispatch & Chain Workflow

1. For **Full Pipeline** requests, load and execute `deep-lead-loop`, passing the selected Domain Specialists and target run folder `leads_workspace/<slug-date>/`.
2. For **targeted single-mode** requests (Audit Only, Outreach Only, QA Only), load only the required Workflow skill(s) in sequence.
3. Never skip `lead-fact-checker` before delivering any new lead list to the user.

## Non-Negotiable Integrity Rules

- **Zero fabrication:** Never invent a business name, address, person name, email, phone number, or URL.
- **Explicit missing fields:** Write `Not publicly listed` when a founder/owner name or direct email is absent from public pages.
- **Transparent estimates:** Every budget figure must be prefixed with `Est.` and tied to observable business signals.
