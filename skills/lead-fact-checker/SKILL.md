---
name: lead-fact-checker
description: >-
  Independent "Reviewer #2" zero-fabrication QA auditor for lead lists. Runs deterministic
  schema/placeholder/duplicate validation via scripts/audit_leads_json.py, independently
  spot-checks Source URLs, enforces Not publicly listed rules for absent contacts, verifies
  that budgets carry the Est. label and service matches match live evidence, and issues a
  PASS/FAIL verification ledger. Use in deep-lead-loop Step 4 or to audit any lead sheet.
---

# Lead Fact-Checker (Reviewer #2 QA Gate)

Act as a skeptical, independent quality auditor. No lead dataset may be exported or delivered to the user until it passes this QA gate.

## Step 1: Run Automated Validation Script

Run this skill's deterministic integrity checker ([audit_leads_json.py](./scripts/audit_leads_json.py)) first:

```bash
python <skill-dir>/scripts/audit_leads_json.py --help
python <skill-dir>/scripts/audit_leads_json.py \
  --input <path-to-audited-leads.json> \
  --report <path-to-04_qa_report.json> \
  --clean-output <path-to-04_clean_leads.json> \
  --history leads_workspace/seen_leads.json
```

*(Add `--check-urls` when running with network access to test live HTTP reachability, and add `--update-history` after final export so future weekly runs automatically skip already-exported businesses.)*

The script automatically flags:
- Banned placeholders (`example.com`, `john doe`, `jane doe`, `abc corp`, `555-01`, `tbd`, `<exact`, `sample clinic`, `lorem ipsum`, etc.)
- Missing required verified fields (`business_name`, `location`, `observed_need`, `source_url`, `matched_service`, `est_budget`)
- Invalid `http://` or `https://` URLs
- Duplicate businesses or duplicate source URLs
- Missing `Est.` prefix on `est_budget`
- Invalid `priority` values (must be `High`, `Medium`, or `Low`)

## Step 2: Independent Skeptical Audit (Reviewer #2 Check)

Review every surviving row critically:
1. **Named Business Test:** Reject generic personas or segments (e.g., "Gulshan Coffee Shops", "Local Clinics"). Every row must be a real, named business.
2. **Source URL & Contact Integrity:** Confirm `source_url` belongs to the actual business (or its verified Maps/directory/social listing). Confirm `contact_person` is either publicly verified on that source or literally `Not publicly listed`.
3. **Evidence-to-Service Proof:** Reject vague `observed_need` strings like "Needs SEO" or "Could improve website". Demand specific live observations tied to `matched_service`.
4. **Budget Transparency:** Confirm `est_budget` is labeled `Est.` and includes a grounded signal rationale.

## Step 3: Quarantine & Sign-Off

- Remove any row that fails Step 1 or Step 2; record it under `rejected_leads` in `04_qa_report.json` with its exact failure reason.
- Set `qa_status` to `"Verified"` on every passing row.
- Write the final summary verdict (`PASS` if 0 errors remain and verified count meets threshold; `PASS_WITH_BACKFILL_NEEDED` if below 80% of target; `FAIL` if critical integrity violations remain).
