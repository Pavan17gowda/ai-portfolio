# Responsible AI Card — Project 2: AI Customer Workflow

---

| Section | Detail |
|---------|--------|
| **System Purpose** | Assist sales teams in qualifying inbound leads, drafting outreach messages, and updating CRM records |
| **Intended Users** | Sales development reps, B2B sales teams, CRM managers |
| **Data Inputs** | Lead intake data: Company, Industry, Role, Company Size, Pain Point, Budget Signal, Timeline, Lead Source |
| **Benefits** | Cuts lead qualification from 2.5 hours to under 10 minutes; standardizes scoring; reduces missed follow-ups |
| **Risks** | Lead score could be biased toward certain industries; AI email drafts may be impersonal; CRM data could be inaccurate if AI misinterprets input |
| **Human Review** | All email drafts reviewed by a human before sending; lead scores reviewed by a sales rep before CRM update; no emails sent automatically |
| **Data Privacy** | Do not upload real contact emails, phone numbers, or LinkedIn profiles; use dummy data for demos |
| **Limitations** | Scoring is based on 5 business-fit factors only; does not account for relationship history or previous interactions |
| **Mitigation** | Scoring avoids all sensitive attributes (age, gender, religion, health, personal background); human review required at every output stage |

---

## Portfolio Note

> This workflow does not automatically send emails. AI drafts are reviewed by a human before outreach. The lead score uses business-fit criteria only and avoids sensitive attributes such as age, gender, caste, religion, health, or personal background. The CRM note clearly marks AI-generated suggestions as draft outputs.
