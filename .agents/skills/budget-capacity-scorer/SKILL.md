---
name: budget-capacity-scorer
description: >-
  Estimates realistic client spending capacity in local currency (transparently labeled Est.)
  and scores ICP fit priority (High, Medium, Low) using observable business signals such as
  branch count, team size, ad activity, product/service ticket size, and digital maturity.
  Use during deep-lead-loop Step 3 or whenever the user wants to know how much prospects can
  spend and which leads to prioritize first.
---

# Budget Capacity & Fit Scorer

Estimate how much each verified prospect can realistically spend on the matched service(s) and rank them by close likelihood and ROI — transparently grounding every estimate in observable public signals.

## Scoring Protocol

Read [budget-signals.md](./references/budget-signals.md) for tier anchors and local-market calibration.

For each audited lead:

1. **Gather Observable Capacity Signals (Verified Facts Only):**
   - **Footprint & Scale:** Single location vs. multi-branch clinic/retailer vs. multi-factory/enterprise group.
   - **Ticket Size / Margin:** Average price of what they sell (e.g., high-ticket dental implants, real estate, B2B SaaS contracts, vs. low-margin café).
   - **Active Spend Proof:** Running Meta/Google ads, hiring on careers/LinkedIn, paying for Shopify/HubSpot/paid SaaS tools, recent funding or expansion news.
   - **Local Market Purchasing Power:** Calibrate strictly to the target market's currency and local agency rates (e.g., BDT in Dhaka, INR in Bengaluru, AED in Dubai, GBP in UK, USD in US).

2. **Compute `est_budget` (Always Prefixed with `Est.`):**
   - Format: `Est. <low>-<high> <CURRENCY> (<1-clause signal rationale>)`
   - Examples:
     - `Est. 25,000-45,000 BDT (multi-doctor Banani clinic with active Facebook promotions)`
     - `Est. $2,500-$5,000 USD (Series A SaaS team of 35+ hiring 4 sales/marketing roles)`
   - Never present an estimate as a confirmed client quote.

3. **Assign `priority` (`High`, `Medium`, or `Low`):**
   - **High:** Clear verified need + strong spending-capacity signals + reachable public contact/decision-maker.
   - **Medium:** Clear verified need + moderate/unclear budget signals, OR strong budget with weaker public contact access.
   - **Low:** Small/micro budget capacity, minor gap, or hard-to-reach decision-maker.

## Output Fields Added per Lead

- `est_budget`: Local-currency range starting with `Est.` + concise observable rationale.
- `priority`: `High`, `Medium`, or `Low`.
- `budget_signals`: Short list of observable signals used (for audit transparency).
