# AI Proof of Work Portfolio
### "I build AI workflows that improve reporting, customer operations, and business research."

---

## About This Portfolio

This portfolio contains 3 end-to-end AI workflow projects built using free, beginner-friendly tools.
Each project solves a real business problem, includes working code, before/after time data, and a responsible AI layer.

**Tools used:** Google AI Studio, Gemini, Make (no-code), HubSpot Free CRM, Looker Studio, NotebookLM, Python  
**Skills demonstrated:** AI prompting, workflow automation, CRM, data reporting, research synthesis, responsible AI

---

## Project 1: AI Reporting Workflow
**Title:** From Raw Sales Data to Executive Business Review

### What it does
Converts a raw sales dataset (100–200 rows) into:
- Calculated KPIs (conversion rate, win rate, ROAS, cost per acquisition)
- AI-generated executive summary
- Trend and risk analysis
- Looker Studio dashboard
- 5-slide presentation outline

### Workflow
```
Raw CSV → Python KPI Calculator → Google Sheets → Looker Studio Dashboard
                                               ↓
                                    Gemini (Google AI Studio)
                                               ↓
                        Executive Summary + Trends + Slide Outline
```

### Files
| File | Purpose |
|------|---------|
| `project1-reporting/sales_data.csv` | 120-row dummy sales dataset |
| `project1-reporting/kpi_calculator.py` | Run to generate all KPI CSVs |
| `project1-reporting/kpi_overall.csv` | Overall KPI output |
| `project1-reporting/kpi_by_region.csv` | KPIs broken down by region |
| `project1-reporting/kpi_by_source.csv` | KPIs broken down by lead source |
| `project1-reporting/kpi_monthly.csv` | Month-by-month trend |
| `project1-reporting/gemini_prompt.md` | Ready-to-use Gemini prompt |
| `responsible-ai-cards/project1_ai_card.md` | Responsible AI card |

### Key Results (from kpi_calculator.py output)
| KPI | Value |
|-----|-------|
| Total Revenue | ₹5.89 Crore |
| Overall Conversion Rate | 8.62% |
| Win Rate (Demos → Deals) | 27.67% |
| ROAS | 11.48x |
| Cost per Acquisition | ₹5,227 |
| Best Lead Source | Referral (11.29% conversion, 18.32x ROAS) |
| Best Region | East (8.99% conversion) |
| Revenue Trend | Consistent monthly growth Jan–Jun 2026 |

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| KPI calculation | 45 min | 5 min |
| Executive summary | 30 min | 2 min |
| Trend analysis | 40 min | 3 min |
| Slide outline | 20 min | 1 min |
| **Total** | **~2.5 hours** | **~11 minutes** |

---

## Project 2: AI Customer Workflow
**Title:** Lead Qualification, Outreach and CRM Update Automation

### What it does
Converts a raw lead list into:
- AI lead scores (out of 100) with category: Hot / Warm / Low Priority
- Personalized email drafts (for human review)
- Follow-up tasks
- CRM notes and deal recommendations

### Workflow
```
Google Sheets (new lead row)
        ↓
Python Lead Scorer / Gemini API
        ↓
Router: Hot / Warm / Low Priority
        ↓
HubSpot CRM: Contact + Deal + Note     (Hot)
HubSpot CRM: Contact + Nurture Note    (Warm)
Google Sheets: Nurture tab             (Low)
        ↓
Email draft sent to sales rep for review
```

### Files
| File | Purpose |
|------|---------|
| `project2-customer/lead_database.csv` | 20 dummy leads with full details |
| `project2-customer/lead_scorer.py` | Scores leads + generates email drafts |
| `project2-customer/lead_scored_output.csv` | Scored output with CRM notes |
| `project2-customer/gemini_prompt.md` | Lead qualification prompt + Make setup guide |
| `responsible-ai-cards/project2_ai_card.md` | Responsible AI card |

### Key Results (from lead_scorer.py output)
| Category | Count |
|----------|-------|
| Hot Leads (80–100) | 15 |
| Warm Leads (50–79) | 4 |
| Low Priority (<50) | 1 |

Top hot leads: TechNova Solutions, FinServ Capital, CloudAxis Tech, Pinnacle Software (all 100/100)

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Score 20 leads | 60 min | 5 min |
| Draft outreach emails | 40 min | 2 min |
| Update CRM records | 30 min | Automated |
| Create follow-up tasks | 20 min | Automated |
| **Total** | **~2.5 hours** | **~7 minutes** |

---

## Project 3: AI Research Workflow
**Title:** From Business Topic to Source-Backed Action Plan

### What it does
Converts a business research question into:
- A curated source library (8–10 sources)
- A claims evidence table with confidence levels
- A 1-page executive brief
- A 5-slide presentation outline
- A 30-day action plan

### Workflow
```
Research Question
        ↓
NotebookLM: Add sources → Extract claims
        ↓
Gemini Grounding: Verify with Google Search
        ↓
Google Sheets: Evidence table (claim → source → confidence)
        ↓
Executive Brief + 5-slide Outline + 30-day Action Plan
```

### Research Topic Used
**"How are Indian IT companies using AI copilots to improve delivery, operations, and productivity?"**

### Files
| File | Purpose |
|------|---------|
| `project3-research/evidence_table_template.csv` | 10-claim evidence table with sources |
| `project3-research/research_workflow.md` | Step-by-step research workflow guide |
| `project3-research/executive_brief.md` | 1-page business brief template |
| `project3-research/action_plan_30day.md` | 30-day AI-ready action plan |
| `responsible-ai-cards/project3_ai_card.md` | Responsible AI card |

### Before vs After
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Find 10 sources | 2 hours | 20 min |
| Extract key claims | 3 hours | 30 min |
| Verify claims | 1 hour | 15 min |
| Write executive brief | 1.5 hours | 20 min |
| **Total** | **~8.5 hours** | **~1.5 hours** |

---

## Responsible AI Summary

All three projects include a full Responsible AI Card. Core principles applied:

- **Human review** at every output stage — no automated sends or CRM updates without approval
- **Source grounding** — all research claims linked to named sources with dates
- **No sensitive attributes** used in lead scoring (no age, gender, religion, health, background)
- **Separation of facts from AI interpretation** — clearly labelled in all outputs
- **Transparent limitations** — every project documents what the AI cannot guarantee

---

## Final Project Scorecard

| Criteria | Project 1 | Project 2 | Project 3 |
|----------|-----------|-----------|-----------|
| Solves a real business problem | ✅ | ✅ | ✅ |
| Uses AI in a practical workflow | ✅ | ✅ | ✅ |
| Has before/after time estimate | ✅ | ✅ | ✅ |
| Has working code / output | ✅ | ✅ | ✅ |
| Has responsible AI note | ✅ | ✅ | ✅ |
| Can be shown on CV/LinkedIn | ✅ | ✅ | ✅ |
| Recruiter can understand in 2 min | ✅ | ✅ | ✅ |

---

## Contact CTA
**Open to AI automation, business operations, and AI transformation roles.**
