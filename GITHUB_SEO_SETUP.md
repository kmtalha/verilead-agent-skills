# GitHub SEO, AI Discovery & Launch Checklist

Use this ready-to-copy metadata when creating your GitHub repository so it ranks well on **GitHub Search**, **Google Search**, and **AI coding/search assistants (ChatGPT, Gemini, Perplexity, Claude)**.

---

## 1. Recommended Repository Name (Pick One)

1. **`verilead-agent-skills`** *(Best branded + SEO name — matches the VeriLead logo & banner in `assets/`)*
2. **`verified-lead-generation-agent-skills`** *(Pure keyword-rich name for Google + GitHub search)*
3. **`antigravity-lead-generation-skills`** *(Best if targeting the Google Antigravity ecosystem specifically)*

---

## 2. GitHub "About" Description (157 chars — Paste Exactly)

```text
VeriLead: 12-skill multi-agent AI lead generation suite with live website gap scanner, Reviewer #2 zero-fabrication QA, outreach kit, and 4-tab Excel/CSV CRM.
```

---

## 3. High-Ranking GitHub Topics (Paste Up to 20 Tags)

```text
ai-agents, multi-agent, agent-skills, antigravity, antigravity-skills, lead-generation, b2b-lead-generation, sales-automation, cold-outreach, website-audit, seo-audit, crm-export, python, openpyxl, zero-hallucination, llm-workflow, ai-automation, agency-tools, claude-code-skills, prospecting
```

---

## 4. Clean Git Initialization & Push Commands (Windows PowerShell)

*(Optional: Before pushing, decide whether to keep `create_verified_lead_researcher_skill_antigravity.md` in root or move it into a `docs/` folder.)*

```powershell
git init
git branch -M main
git add .
git commit -m "feat: launch 12-skill multi-agent verified lead generation suite (v1.0.0)"
git remote add origin https://github.com/kmtalha/verilead-agent-skills.git
git push -u origin main
```

---

## 5. Create a v1.0.0 Release (Boosts GitHub Indexing & Trust)

```powershell
git tag -a v1.0.0 -m "v1.0.0: 12-Skill Multi-Agent Verified Lead Generation Suite"
git push origin v1.0.0
```

Then on GitHub → **Releases** → edit `v1.0.0` with a concise changelog highlighting:
- 12 modular `SKILL.md` multi-agent skills (Router + 5 Domain Specialists + 6 Workflow & QA skills)
- Deterministic live website technical/SEO/chat-widget/ad-pixel scanner (`scan_prospect_sites.py`)
- Independent Reviewer #2 zero-fabrication QA gate with cross-run deduplication (`audit_leads_json.py`)
- Formula-driven 4-tab Excel CRM + UTF-8 CSV + Markdown report exporter (`export_lead_sheet.py`)

---

## 6. Extra Growth & Ranking Boosters (After Push)

1. **Social Preview Image (1280×640):** Upload a crisp dark-mode architecture diagram card in **Settings → General → Social preview** (improves CTR on LinkedIn, X, Reddit, and Google Images).
2. **Remember to Update Clone URL:** Replace `<your-username>` in `README.md` with your actual GitHub username right after creating the repo.
3. **Directory Listings:** Submit your repo URL to awesome-lists (`awesome-agent-skills`, `awesome-ai-agents`, `awesome-antigravity`) — high-authority backlinks accelerate Google & AI search indexing dramatically.
