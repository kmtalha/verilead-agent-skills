---
name: website-gap-auditor
description: >-
  Evidence-based prospect auditor that inspects each candidate's live website, Google Business
  Profile, or official social channels to verify active operations, document concrete technical,
  UX, SEO, conversion, or AI-automation gaps, and match each business to the exact 1 to 2
  services they actually need. Use during deep-lead-loop Step 3 or whenever the user wants an
  audit of an existing list of business URLs or prospects.
---

# Website & Listing Gap Auditor

Turn raw candidate businesses into **evidence-backed service matches** by inspecting each prospect's real live digital footprint.

## Audit Protocol

Read [audit-checklist.md](./references/audit-checklist.md) for the full inspection rubric.

For each candidate in `02_candidates_*.json` (or a user-supplied URL list):

1. **Automated Technical Scan (First Pass):** When network access is available, run this skill's deterministic HTML/SSL/SEO/CMS/chat-widget scanner ([scan_prospect_sites.py](./scripts/scan_prospect_sites.py)):
   ```bash
   python <skill-dir>/scripts/scan_prospect_sites.py --help
   python <skill-dir>/scripts/scan_prospect_sites.py \
     --input leads_workspace/<run-id>/02_merged_candidates.json \
     --output leads_workspace/<run-id>/03a_scanned_candidates.json
   ```
   *(Or scan a single URL with `--url https://...`.)* The script automatically detects HTTPS enforcement, mobile viewport tags, `<title>`/`<h1>`/meta description gaps, CMS platforms (Shopify, WooCommerce, WordPress, Wix, Webflow, Next.js), live chat/WhatsApp/booking widgets, outdated footer years, and active ad pixels (Meta Pixel, GTM, Google Analytics — useful for `budget-capacity-scorer`).
2. **Live Reachability & Listing Verification:** Open or inspect the candidate's live website, Google Maps/GBP listing, or official Facebook/Instagram/LinkedIn page to confirm anything automated HTTP probes couldn't see (e.g., social pages, JS-rendered widgets, recent Google reviews).
   - If the business is permanently closed, parked, or unreachable with no active official page, drop it and note why.
3. **Evidence Collection (2–3 Concrete Facts):** Combine scanner findings + live inspection across only the dimensions relevant to the user's service catalog:
   - **Website & UX:** Mobile layout, SSL/HTTPS status, load friction, outdated copyright/design, broken links or contact forms.
   - **Conversion & AI Automation:** Presence/absence of live chat, WhatsApp/Messenger bot, self-serve booking, instant quote/lead capture.
   - **Local SEO & Visibility:** Title/meta basics, Google Business Profile completeness, review response cadence, local keyword presence.
   - **Social & Paid Media:** Posting recency, manual "DM/inbox for price" replies, landing-page mismatch.
   - **Data / B2B Ops:** Legacy PDF catalogs, manual inquiry/support workflows, hiring signals.
4. **Exact Service Matching (Max 2 Services):**
   - Pick the **1–2 services** from the user's exact service list that directly solve the observed gaps.
   - **Never force-fit** a service that has no visible evidence. If a company already has a modern website and active AI chatbot, do *not* pitch Website Redesign or AI Chatbot — match a real gap or drop the candidate.
5. **Write Grounded Evidence String:**
   - Format `observed_need` concisely with concrete proof:
     - *Good:* `"Live site lacks SSL redirect on checkout, has no WhatsApp/AI chat widget despite 180+ SKUs, and product pages use generic titles."`
     - *Bad:* `"Needs better marketing and a new website."` (too vague — rejected by `lead-fact-checker`).

## Output Fields Added per Lead

- `matched_service`: Exact 1–2 service names from the user's list (comma-separated if 2).
- `observed_need`: Specific, verifiable issue(s) observed live during this session.
- `audit_evidence_notes`: Optional bullet notes supporting the gap (e.g., detected CMS, chat widget status, GBP review count).
- `source_checked_date`: Today's ISO date (`YYYY-MM-DD`).
