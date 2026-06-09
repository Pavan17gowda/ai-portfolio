# Project 3: AI Research Workflow
## From Business Topic to Source-Backed Action Plan

---

## Research Question

**"How are Indian IT companies using AI copilots to improve delivery, operations, and productivity?"**

---

## Step-by-Step Workflow

### Day 15 — Define the Research Brief

**Topic:** AI Copilots in Indian IT Industry  
**Business context:** Indian IT firms (TCS, Infosys, Wipro, HCL, Tech Mahindra) are adopting AI copilot tools to accelerate software delivery, reduce manual work, and compete globally.  
**Who needs this:** Business analysts, AI transformation managers, job seekers in IT/ops roles  
**Time frame:** 2024–2026 developments

---

### Day 16 — Build Your Source Library in NotebookLM

Go to [NotebookLM](https://notebooklm.google.com) and create a new notebook titled:
**"AI Copilots in Indian IT — Research 2026"**

Add these source types:
1. **Web URL** — TCS, Infosys, Wipro annual reports or press releases on AI
2. **Web URL** — Microsoft Copilot case studies with Indian IT partners
3. **Web URL** — NASSCOM AI report or IT industry report
4. **Web URL** — GitHub Copilot enterprise adoption news
5. **PDF Upload** — Any downloaded industry whitepaper
6. **Copied text** — Paste relevant LinkedIn articles or news summaries
7. Use NotebookLM's **Discover Sources** feature to find more automatically

> NotebookLM supports up to 50 sources per notebook on the standard version.

---

### Day 17 — Extract Key Claims in NotebookLM

Ask NotebookLM:

```
Using only the sources in this notebook, list:
1. The top 10 evidence-backed claims about AI copilot adoption in Indian IT
2. The source and date for each claim
3. Whether each claim is a fact, trend, or projection
```

---

### Day 18 — Verify with Gemini Grounding

In Google AI Studio, enable **Grounding with Google Search** and run:

```
Using only publicly available and recent sources (2024–2026), 
verify these claims about AI copilot use in Indian IT companies:
[paste claims from NotebookLM]

For each claim, confirm:
- Is it supported by current evidence?
- What is the most recent relevant source?
- Are there any contradicting data points?
```

---

### Day 19 — Evidence Table (Google Sheets)

Create a Google Sheet with these columns:

| Column | What to write |
|--------|---------------|
| Claim | The exact business claim |
| Source | Where it came from |
| Date | Publication date |
| Evidence Type | Official report / news / blog / research / company announcement |
| Confidence | High / Medium / Low |
| Business Implication | Why it matters |
| Action Recommendation | What a company/person should do |
| Risk | What could be misunderstood |

---

### Day 20 — 1-Page Executive Brief

Use this template (fill in from your evidence table):

```
AI COPILOTS IN INDIAN IT: EXECUTIVE BRIEF
Date: June 2026

CONTEXT
Indian IT companies are integrating AI copilots across software delivery, 
customer operations, and internal productivity. This brief summarizes 
current adoption patterns and business implications.

KEY FINDINGS (evidence-backed, sources attached)
1. [Claim 1 + source]
2. [Claim 2 + source]
3. [Claim 3 + source]
4. [Claim 4 + source]
5. [Claim 5 + source]

BUSINESS IMPACT
For companies: [What it means for IT firms]
For employees: [What it means for careers in IT]

TOP RISKS
1. [Risk with basis]
2. [Risk with basis]

RECOMMENDED ACTIONS
1. [Action for business leaders]
2. [Action for professionals]
3. [Action for teams]

LIMITATIONS
- This brief is based on publicly available sources as of June 2026
- Claims should be verified before use in business decisions
- AI-generated summaries were reviewed manually before inclusion

Prepared using: NotebookLM + Gemini Grounding + Manual Review
```

---

### Day 21 — 5-Slide Presentation Outline

| Slide | Title | Key Message | Visual |
|-------|-------|-------------|--------|
| 1 | The AI Copilot Wave in Indian IT | Indian IT is moving from AI pilots to enterprise deployment | Adoption curve chart |
| 2 | What Companies Are Actually Doing | TCS, Infosys, Wipro use cases with specific outcomes | 3-column comparison table |
| 3 | The Numbers That Matter | Productivity and cost data from verified sources | Bar chart with sources cited |
| 4 | What This Means for Teams | Skills gap, role changes, upskilling urgency | Before/after process map |
| 5 | Your 30-Day Action Plan | How to get AI-ready starting today | Checklist / roadmap visual |

---

## Prompt for NotebookLM or Gemini

```
Act as a business research analyst.

Using only the provided sources, create a research brief on:
"How are Indian IT companies using AI copilots to improve delivery, operations, and productivity?"

Return:
1. Executive summary in 5 bullet points
2. 10 important evidence-backed claims
3. Source for each claim
4. What this means for business teams
5. What this means for careers
6. 5 recommended actions
7. Risks, limitations, and open questions
8. 5-slide presentation outline

Rules:
- Separate facts from interpretation
- Do not include any claim without a source
- Flag low-confidence claims clearly
- Do not summarize beyond what the sources support
```

---

## 30-Day Action Plan Prompt

```
Based on the research brief, create a 30-day action plan for a business 
professional who wants to become AI-ready in the Indian IT context.

For each week, provide:
1. Skill to learn
2. Tool to use
3. Practical project to build
4. Business outcome
5. Proof-of-work artifact
6. Responsible AI consideration

Keep it beginner-friendly and practical.
```

---

## Before vs After time estimate

| Task | Manual | AI-Assisted |
|------|--------|-------------|
| Find 10 credible sources | 2 hours | 20 min (NotebookLM Discover) |
| Read and extract claims | 3 hours | 30 min (NotebookLM Q&A) |
| Cross-verify claims | 1 hour | 15 min (Gemini Grounding) |
| Write executive brief | 1.5 hours | 20 min (Gemini + edit) |
| Build evidence table | 45 min | 10 min (structured prompt) |
| **Total** | **~8.5 hours** | **~1.5 hours** |
