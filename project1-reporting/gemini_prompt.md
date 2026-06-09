# Project 1: AI Reporting Workflow — Gemini Prompt

## How to use this prompt
1. Open [Google AI Studio](https://aistudio.google.com)
2. Paste the prompt below into a new prompt
3. Attach your `sales_data.csv` OR paste the CSV data directly
4. Run and copy the output to your portfolio

---

## Prompt (copy everything between the lines)

---

Act as a senior business analyst.

I am sharing sales performance data with the following columns:
Date, Region, Lead Source, Leads Generated, Demo Calls, Deals Closed, Revenue (₹), Marketing Spend (₹), Sales Hours Spent.

The data covers January 2026 to June 2026 across 4 regions: West, North, South, East.
Lead sources are: LinkedIn, Google Ads, Referral, Cold Email.

Analyze the data and return a structured JSON response using exactly this schema:

```json
{
  "executive_summary": "5-line summary of overall business performance",
  "kpis": [
    {
      "metric": "KPI name",
      "value": "calculated value",
      "business_meaning": "why this matters"
    }
  ],
  "positive_trends": [
    "Trend 1 with specific data point",
    "Trend 2 with specific data point",
    "Trend 3 with specific data point"
  ],
  "risks": [
    "Risk 1 with specific data point",
    "Risk 2 with specific data point",
    "Risk 3 with specific data point"
  ],
  "recommendations": [
    "Recommendation 1 — specific, actionable",
    "Recommendation 2 — specific, actionable",
    "Recommendation 3 — specific, actionable"
  ],
  "slide_outline": [
    {
      "slide_number": 1,
      "slide_title": "Title of slide",
      "key_message": "One-line message for this slide",
      "visual_suggestion": "What chart or visual to use"
    }
  ],
  "limitations": [
    "Limitation 1",
    "Limitation 2"
  ]
}
```

Rules:
- Do not make claims that are not supported by the data
- Separate facts from recommendations
- Do not invent numbers — calculate from the data provided
- Flag any assumptions clearly in the limitations field

---

## Expected output sections

1. **Executive Summary** — 5 lines summarizing performance
2. **Top 5 KPIs** — conversion rate, win rate, ROAS, cost per acquisition, revenue per lead
3. **3 Positive Trends** — with data backing
4. **3 Risks / Red Flags** — with data backing
5. **3 Recommendations** — to improve conversion or reduce cost
6. **5-Slide Presentation Outline** — slide title + key message + visual
7. **Assumptions and Limitations**

---

## Structured output tip
In Google AI Studio, enable **Structured Output** mode and paste the JSON schema above.
This forces Gemini to return clean, parseable JSON every time.
See: https://ai.google.dev/gemini-api/docs/structured-output

---

## Before vs After time estimate
| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Calculate KPIs | 45 min | 5 min (Python script) |
| Write executive summary | 30 min | 2 min (Gemini) |
| Build slide outline | 20 min | 1 min (Gemini) |
| Spot trends and risks | 40 min | 3 min (Gemini) |
| **Total** | **~2.5 hours** | **~11 minutes** |
