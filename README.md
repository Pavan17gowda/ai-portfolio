# AI Proof of Work Portfolio

> "I build AI workflows that improve reporting, customer operations, and business research."

A portfolio of 3 end-to-end AI workflow projects built with free, beginner-friendly tools.
Each project solves a real business problem — with working code, before/after time data, and a responsible AI layer.

---

## Projects at a Glance

| Project | Business Workflow | Final Output |
|---------|------------------|--------------|
| [Project 1 — AI Reporting](#project-1--ai-reporting-workflow) | Raw data → insights → summary → presentation | KPI dashboard + executive summary + 5-slide report |
| [Project 2 — AI Customer Workflow](#project-2--ai-customer-workflow) | Lead → email → follow-up → CRM update | Lead scoring + outreach drafts + CRM automation |
| [Project 3 — AI Research Workflow](#project-3--ai-research-workflow) | Topic → sources → brief → action plan | Source-backed research brief + 30-day action plan |

---

## Tool Stack

| Tool | Used For |
|------|----------|
| Google AI Studio / Gemini | AI prompting, analysis, structured output |
| Python | KPI calculation, lead scoring |
| Make (no-code) | Workflow automation |
| HubSpot Free CRM | Contact and deal management |
| Looker Studio | Dashboards connected to Google Sheets |
| NotebookLM + Gemini Grounding | Source-backed research |
| Microsoft Learn | Responsible AI principles |

---

## Project 1 — AI Reporting Workflow

**Title:** From Raw Sales Data to Executive Business Review

### What it does
Converts a raw sales CSV into a full business review:
- Calculated KPIs (conversion rate, win rate, ROAS, cost per acquisition, revenue per lead)
- AI-generated executive summary, trend analysis, and risk flags
- Looker Studio dashboard
- 5-slide presentation outline

### Workflow
```
sales_data.csv
      ↓
kpi_calculator.py  →  kpi_overall.csv / kpi_by_region.csv / kpi_by_source.csv / kpi_monthly.csv
      ↓
Google Sheets → Looker Studio Dashboard
      ↓
Gemini (Google AI Studio) → Executive Summary + Trends + Risks + Slide Outline
```

### How to run
```bash
cd project1-reporting
python kpi_calculator.py
```

### Real output from this project

| KPI | Value |
|-----|-------|
| Total Revenue | ₹5.89 Crore |
| Conversion Rate | 8.62% |
| Win Rate (Demo → Deal) | 27.67% |
| ROAS | 11.48x |
| Cost per Acquisition | ₹5,227 |
| Best Lead Source | Referral — 11.29% conversion, 18.32x ROAS |
| Best Region | East — 8.99% conversion |
| Revenue Trend | Consistent monthly growth, Jan–Jun 2026 |

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| KPI calculation | 45 min | 5 min |
| Executive summary | 30 min | 2 min |
| Trend and risk analysis | 40 min | 3 min |
| Slide outline | 20 min | 1 min |
| **Total** | **~2.5 hours** | **~11 minutes** |

### Files
```
project1-reporting/
├── sales_data.csv           # 120-row dummy sales dataset (Jan–Jun 2026)
├── kpi_calculator.py        # Python script — run to generate all KPI outputs
├── kpi_overall.csv          # Overall business KPIs
├── kpi_by_region.csv        # KPIs by region (East, West, North, South)
├── kpi_by_source.csv        # KPIs by lead source (LinkedIn, Google Ads, Referral, Cold Email)
├── kpi_monthly.csv          # Month-over-month trend
└── gemini_prompt.md         # Ready-to-paste Gemini prompt with JSON schema
```

---

## Project 2 — AI Customer Workflow

**Title:** Lead Qualification, Outreach and CRM Update Automation

### What it does
Converts a raw lead list into a fully qualified, actionable sales pipeline:
- AI lead score (out of 100) — Hot / Warm / Low Priority
- Personalized email draft per lead (for human review)
- Follow-up task recommendation
- CRM note ready to paste into HubSpot

### Workflow
```
lead_database.csv (20 leads)
      ↓
lead_scorer.py  →  lead_scored_output.csv
      ↓
Make Automation:
  Google Sheets (new row) → Gemini API (score + draft)
      ↓
  Router
  ├── Hot Lead  → HubSpot: Create Contact + Deal + Note
  ├── Warm Lead → HubSpot: Create Contact + Nurture Note
  └── Low Prio  → Google Sheets: Nurture tab
      ↓
  Gmail: Draft email sent to sales rep for human review
```

### How to run
```bash
cd project2-customer
python lead_scorer.py
```

### Real output from this project

| Category | Count |
|----------|-------|
| 🔥 Hot Leads (80–100) | 15 |
| 🌡 Warm Leads (50–79) | 4 |
| ⬇️ Low Priority (<50) | 1 |

Top scored leads: TechNova Solutions, FinServ Capital, CloudAxis Tech, Pinnacle Software (100/100 each)

### Lead Scoring Framework
| Factor | Score |
|--------|-------|
| Company matches target industry | 20 |
| Lead is a decision-maker / influencer | 20 |
| Clear pain point mentioned | 20 |
| Budget / timeline signal exists | 20 |
| Company size fits target profile | 20 |

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Score 20 leads | 60 min | 5 min |
| Draft outreach emails | 40 min | 2 min |
| Update CRM records | 30 min | Automated (Make) |
| Create follow-up tasks | 20 min | Automated (Make) |
| **Total** | **~2.5 hours** | **~7 minutes** |

### Files
```
project2-customer/
├── lead_database.csv        # 20 dummy B2B leads with full qualification fields
├── lead_scorer.py           # Python script — scores leads + generates email drafts + CRM notes
├── lead_scored_output.csv   # Scored output with actions, email drafts, CRM notes
└── gemini_prompt.md         # Gemini prompt + step-by-step Make automation setup
```

---

## Project 3 — AI Research Workflow

**Title:** From Business Topic to Source-Backed Action Plan

### What it does
Converts a business research question into a complete, source-backed deliverable:
- Curated source library (8–10 credible sources)
- Evidence table mapping claims to sources with confidence levels
- 1-page executive brief
- 5-slide presentation outline
- 30-day AI-ready action plan

### Research Topic Used
> **"How are Indian IT companies using AI copilots to improve delivery, operations, and productivity?"**

### Workflow
```
Research Question
      ↓
NotebookLM — Add sources → Ask questions → Extract claims
      ↓
Gemini Grounding — Verify claims with Google Search
      ↓
Google Sheets — Evidence table (claim → source → confidence → implication)
      ↓
Executive Brief + 5-Slide Outline + 30-Day Action Plan
```

### Key findings (from evidence table)
- TCS deployed AI coding assistants to 100,000+ engineers by end of 2025
- Wipro AI360 trained 225,000+ employees on AI tools in 2024–25
- GitHub Copilot users complete tasks up to 55% faster (GitHub Research, 2024)
- McKinsey estimates 30% of IT work hours could be automated by Gen AI
- Microsoft Copilot adoption grew 3x in Asia Pacific — India top market

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Find 10 credible sources | 2 hours | 20 min |
| Extract key claims | 3 hours | 30 min |
| Verify claims | 1 hour | 15 min |
| Write executive brief | 1.5 hours | 20 min |
| **Total** | **~8.5 hours** | **~1.5 hours** |

### Files
```
project3-research/
├── evidence_table_template.csv   # 10 sourced claims with confidence levels and implications
├── research_workflow.md          # Day-by-day workflow guide (NotebookLM + Gemini Grounding)
├── executive_brief.md            # 1-page business brief with findings, risks, and recommendations
└── action_plan_30day.md          # 30-day AI-ready action plan with CV bullets
```

---

## Responsible AI

Every project includes a Responsible AI Card (`responsible-ai-cards/`).

| Principle | How it's applied |
|-----------|-----------------|
| Human review | No email is sent, no CRM updated without human approval |
| Source grounding | Every research claim linked to a named source with date |
| No sensitive attributes | Lead scoring uses business-fit criteria only — no age, gender, religion, health, or background |
| Fact vs interpretation | Clearly separated in all outputs |
| Transparent limitations | Every project documents what the AI cannot guarantee |

```
responsible-ai-cards/
├── project1_ai_card.md
├── project2_ai_card.md
└── project3_ai_card.md
```

---

## Final Project Scorecard

| Criteria | P1 | P2 | P3 |
|----------|----|----|----|
| Solves a real business problem | ✅ | ✅ | ✅ |
| Uses AI in a practical workflow | ✅ | ✅ | ✅ |
| Has before/after time estimate | ✅ | ✅ | ✅ |
| Has working code / output | ✅ | ✅ | ✅ |
| Has responsible AI note | ✅ | ✅ | ✅ |
| Can be shown on CV / LinkedIn | ✅ | ✅ | ✅ |
| Recruiter can understand in 2 min | ✅ | ✅ | ✅ |

---

## CV Bullets

```
1. Built an AI reporting workflow that converts raw sales data into KPI insights,
   executive summaries, dashboards, and presentation outlines — reducing manual
   reporting from 2.5 hours to under 30 minutes.

2. Designed an AI customer workflow that scores leads, drafts personalized outreach,
   recommends follow-up actions, and updates CRM records using Google Sheets, Make,
   Gemini, and HubSpot CRM.

3. Created a source-grounded AI research workflow that converts business topics into
   evidence tables, executive briefs, and action plans using NotebookLM and Gemini
   Grounding.

4. Integrated responsible AI safeguards across all projects — including human review
   checkpoints, privacy checks, source verification, hallucination controls, and
   transparent limitation notes.
```

---

## Contact

Open to AI automation, business operations, and AI transformation roles.

**GitHub:** [Pavan17gowda](https://github.com/Pavan17gowda)
