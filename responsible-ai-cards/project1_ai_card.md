# Responsible AI Card — Project 1: AI Reporting Workflow

---

| Section | Detail |
|---------|--------|
| **System Purpose** | Assist business analysts in converting raw sales data into KPI summaries, executive reports, and presentation outlines |
| **Intended Users** | Business analysts, sales managers, operations leads, reporting teams |
| **Data Inputs** | Sales performance CSV: Date, Region, Lead Source, Leads, Demos, Deals, Revenue, Marketing Spend, Sales Hours |
| **Benefits** | Reduces manual reporting from 2–3 hours to 30–45 minutes; surfaces trends faster; standardizes executive summaries |
| **Risks** | AI may calculate KPIs incorrectly; may confuse correlation with causality; may produce plausible-sounding but wrong summaries |
| **Human Review** | All KPI calculations must be verified manually before sharing with leadership; Gemini output reviewed before use in presentations |
| **Data Privacy** | Do not upload real customer names, employee names, pricing data, or confidential business data to Google AI Studio |
| **Limitations** | AI cannot guarantee numerical accuracy; cannot infer causality; cannot account for context outside the dataset |
| **Mitigation** | Python KPI calculator used for verified calculations; AI used only for trend narrative and presentation structure |

---

## Portfolio Note

> This workflow is designed to support business reporting, not replace human judgment. All KPI calculations must be checked manually before being shared with leadership. The AI is allowed to summarize trends and suggest recommendations, but it should not invent numbers, infer causality, or make claims beyond the dataset.
