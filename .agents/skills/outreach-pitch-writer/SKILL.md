---
name: outreach-pitch-writer
description: >-
  Generates evidence-backed, personalized multi-channel outreach packs for verified leads:
  1-sentence pitch hook, concise Cold Email (subject + body), WhatsApp/Facebook DM opener,
  LinkedIn connection note, and a 2-step follow-up sequence — strictly anchored to each
  prospect's verified observed gap and matched service. Use in deep-lead-loop Step 5 or
  whenever the user asks to write outreach messages for verified leads.
---

# Outreach & Pitch Writer

Write high-reply, zero-fluff outreach messages strictly grounded in each verified prospect's live observed gap — never generic spam templates.

## Rules of Personalized Outreach

1. **Lead with the Verified Observation:** Sentence 1 must reference the exact issue verified in `observed_need` (e.g., missing WhatsApp booking bot on their clinic site, slow mobile checkout, unanswered reviews).
2. **Respect Missing Contact Names:**
   - If `contact_person` is a verified named person -> greet them by name (`Hi Dr. Rahman,`).
   - If `contact_person` is `Not publicly listed` -> greet naturally (`Hi [Business Name] team,`) — **never** invent a fake placeholder name or use `[First Name]` unless explicitly requested as a mail-merge token.
3. **Keep It Short & Low-Friction:**
   - **Pitch Hook:** 1 crisp sentence (max 25 words) for Tab 1 (`Verified Leads`).
   - **Cold Email:** Subject <= 7 words; body <= 90 words; 1 clear low-friction CTA (e.g., "Want a 2-minute Loom audit showing the exact fix?").
   - **WhatsApp / Facebook DM:** 2–3 conversational sentences tailored to local business norms (friendly, respectful, zero walls of text).
   - **LinkedIn Note:** <= 250 characters referencing their role/company and the specific observation.
   - **Follow-Up Cadence:** Day 3 (value bump / quick micro-insight) and Day 7 (polite close-the-loop breakup).
4. **Match Language & Tone to Market:** Adapt formality and currency naturally to the target market (e.g., concise English or optional Bangla/local-flavor framing if requested by the user).

## JSON Fields Added per Lead

Populate on every QA-verified lead in `05_verified_leads.json`:
- `pitch_hook`: 1-sentence personalized hook (exported to Tab 1).
- `outreach`: Object exported to Tab 3 (`Outreach Kit`):
  - `email_subject`: Short curiosity/evidence subject line
  - `email_body`: Concise personalized cold email
  - `whatsapp_dm`: Conversational WhatsApp/Messenger opener
  - `linkedin_note`: Short LinkedIn outreach note (or `Not applicable for this channel` if not relevant)
  - `followup_day3`: Day 3 nudge
  - `followup_day7`: Day 7 polite final check-in

## Anti-Spam Guardrails

- Never invent fake case studies, fake ROI percentages, or fabricated client testimonials.
- Never claim you "ran a paid audit" or "tried to buy" unless actually done — stick strictly to publicly observable facts from `observed_need`.
