---
name: verified-lead-researcher
description: >-
  Backward-compatible umbrella entry point for the 12-skill Multi-Agent Lead Generation Suite.
  Delegates directly to lead-router and deep-lead-loop to discover real, verifiable clients in
  parallel, audit live website/listing gaps, estimate spending capacity, run an independent
  zero-fabrication Reviewer #2 fact-check, write personalized outreach, and export a 4-tab
  CRM Excel sheet + Markdown report. Use whenever the user invokes /verified-lead-researcher
  or asks to find verified clients for their services.
---

# Verified Lead Researcher (Umbrella Entry Point)

This skill is upgraded to run the full **12-Skill Multi-Agent Lead Generation Suite**.

## Execution

1. Immediately load and follow the `lead-router` skill (`lead-router/SKILL.md`).
2. Let `lead-router` parse the user's services, target market/currency, and mode, select 1–3 Domain Discovery specialists (`local-smb-leads`, `b2b-saas-leads`, `ecommerce-d2c-leads`, `enterprise-industrial-leads`, `general-market-leads`), and execute the `deep-lead-loop` skill (`deep-lead-loop/SKILL.md`).
3. Enforce the independent `lead-fact-checker` QA gate before exporting via `lead-sheet-exporter`.

*(See workspace `SKILLS_CATALOG.md` for the full 12-skill catalog and workflow diagram.)*
