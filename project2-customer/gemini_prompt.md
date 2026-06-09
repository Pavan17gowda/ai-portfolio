# Project 2: AI Customer Workflow — Gemini Lead Qualification Prompt

## How to use
1. Open [Google AI Studio](https://aistudio.google.com)
2. Paste the prompt below
3. Fill in the lead details from your `lead_database.csv`
4. Run for each Hot Lead — review output before any CRM update

---

## Prompt (copy everything between the lines)

---

Act as a B2B sales operations analyst.

Analyze this lead using only the information provided. Do not infer sensitive personal information. Keep the tone professional and human.

**Lead details:**
- Company: [FILL IN]
- Industry: [FILL IN]
- Role: [FILL IN]
- Company size: [FILL IN]
- Pain point: [FILL IN]
- Budget signal: [FILL IN]
- Timeline: [FILL IN]
- Lead source: [FILL IN]

Return the following as structured JSON:

```json
{
  "lead_score": 0,
  "lead_category": "Hot Lead | Warm Lead | Low Priority",
  "score_reason": "Why this score was given",
  "likely_pain_point": "Core business problem based only on what was shared",
  "personalized_email": {
    "subject": "Email subject line",
    "body": "Email body under 120 words"
  },
  "linkedin_message": "Connection message under 50 words",
  "follow_up_task": "Specific follow-up action with timing",
  "crm_note": "Note to add to CRM contact record",
  "missing_information": ["What info would improve the score"],
  "responsible_ai_caution": "What assumptions were made and what should be human-verified"
}
```

Rules:
- Do not make unsupported claims
- Do not infer sensitive personal information (age, gender, health, religion, caste, personal background)
- Keep tone professional and human
- Flag missing information clearly
- Mark all outputs as AI-generated drafts requiring human review

---

## Make Automation Flow (no-code)

Build this in [Make (formerly Integromat)](https://make.com):

```
[Google Sheets] Watch Rows (new lead added)
        ↓
[Gemini / HTTP] Score lead + draft message
        ↓
[Router] Branch by lead category
    ├─ Hot Lead  → [HubSpot] Create Contact + Create Deal + Add Note
    ├─ Warm Lead → [HubSpot] Create Contact + Add Nurture Note
    └─ Low Prio  → [Google Sheets] Add to nurture tab
        ↓
[Gmail / Email] Send AI draft to sales rep for review
```

### Step-by-step Make setup
1. **Trigger**: Google Sheets → Watch Rows → select your `lead_database` sheet
2. **AI call**: HTTP → Make a Request → POST to Gemini API with lead data as prompt
3. **Router**: Add a Router module with conditions on score field
4. **HubSpot Hot**: HubSpot CRM → Create/Update Contact → Create Deal → Add Note
5. **HubSpot Warm**: HubSpot CRM → Create Contact → Add Note (no deal yet)
6. **Low Priority**: Google Sheets → Add Row to nurture tab
7. **Email Review**: Gmail → Send email to rep with AI draft attached

### Make free plan limits
- 1,000 operations/month
- 3,000+ app integrations
- Visual drag-and-drop builder
- Sufficient for 20-lead test batch

---

## Lead Scoring Framework

| Factor | Score |
|--------|-------|
| Company matches target industry | 20 |
| Lead is decision-maker / influencer | 20 |
| Clear pain point mentioned | 20 |
| Budget / timeline signal exists | 20 |
| Company size fits target profile | 20 |

| Score | Category | Action |
|-------|----------|--------|
| 80–100 | Hot Lead | Personalized email + create deal |
| 50–79 | Warm Lead | Nurture email + schedule follow-up |
| Below 50 | Low Priority | Add to nurture list |

---

## Before vs After time estimate

| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Score 20 leads | 60 min | 5 min (Python script) |
| Draft outreach emails | 40 min | 2 min (Gemini) |
| Update CRM records | 30 min | Automated (Make) |
| Create follow-up tasks | 20 min | Automated (Make) |
| **Total** | **~2.5 hours** | **~7 minutes** |
