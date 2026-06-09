"""
Project 2: AI Customer Workflow
Lead Scorer - Reads lead_database.csv and outputs scored results
Usage: python lead_scorer.py
Output: lead_scored_output.csv + console summary
"""

import csv
from collections import defaultdict

# ── Scoring rubric ─────────────────────────────────────────────────────────────
INDUSTRY_FIT = {
    "SaaS", "IT Services", "Finance", "Data & AI",
    "Healthcare", "Logistics", "EdTech", "Marketing"
}

DECISION_MAKER_TITLES = {
    "CEO", "CFO", "CTO", "COO", "MD", "VP", "Director",
    "Head of", "Founder", "Owner"
}

BUDGET_KEYWORDS = ["₹", "budget", "allocated", "approved", "confirmed", "invested"]

TIMELINE_SCORES = {
    "Q2 2026": 20,
    "Q3 2026": 20,
    "Q4 2026": 15,
    "2027":    5,
}

COMPANY_SIZE_SCORES = {
    "1-10":      5,
    "11-50":    10,
    "51-200":   15,
    "201-500":  20,
    "501-1000": 20,
    "1001-5000":20,
}

def score_lead(row):
    score = 0
    breakdown = {}

    # 1. Industry fit
    ind_score = 20 if row["Industry"] in INDUSTRY_FIT else 10
    score += ind_score
    breakdown["Industry Fit"] = ind_score

    # 2. Decision-maker level
    role = row["Role"]
    dm_score = 20 if any(t in role for t in DECISION_MAKER_TITLES) else 10
    score += dm_score
    breakdown["Decision Maker"] = dm_score

    # 3. Pain point clarity
    pain = row["Pain Point"].lower()
    pp_score = 20 if len(pain) > 20 and pain not in ["", "n/a", "-"] else 10
    score += pp_score
    breakdown["Pain Point Clarity"] = pp_score

    # 4. Budget signal
    budget = row["Budget Signal"].lower()
    has_budget = any(kw in budget for kw in BUDGET_KEYWORDS)
    bud_score = 20 if has_budget else 5
    score += bud_score
    breakdown["Budget Signal"] = bud_score

    # 5. Company size
    size_score = COMPANY_SIZE_SCORES.get(row["Company Size"], 10)
    score += size_score
    breakdown["Company Size"] = size_score

    # Category
    if score >= 80:
        category = "Hot Lead"
        action = "Send personalized email + create deal in CRM"
    elif score >= 50:
        category = "Warm Lead"
        action = "Send nurture email + schedule follow-up call"
    else:
        category = "Low Priority"
        action = "Add to nurture list — revisit in 90 days"

    return score, category, action, breakdown

def generate_email_draft(row, category):
    name = row["Contact Name"].split()[0]
    company = row["Company"]
    pain = row["Pain Point"]

    if category == "Hot Lead":
        return (
            f"Subject: Quick question about {pain[:40]}...\n\n"
            f"Hi {name},\n\n"
            f"I came across {company} and noticed you might be dealing with: {pain}.\n\n"
            f"We've helped similar companies in {row['Industry']} solve this in under 30 days. "
            f"Would a 20-minute call this week make sense?\n\n"
            f"Best,\n[Your Name]\n\n"
            f"[HUMAN REVIEW REQUIRED BEFORE SENDING]"
        )
    elif category == "Warm Lead":
        return (
            f"Subject: Helping {company} with {row['Industry']} challenges\n\n"
            f"Hi {name},\n\n"
            f"We work with companies like yours in {row['Industry']}. "
            f"Based on what you've shared, I think we can add value. "
            f"Happy to share a quick case study — interested?\n\n"
            f"Best,\n[Your Name]\n\n"
            f"[HUMAN REVIEW REQUIRED BEFORE SENDING]"
        )
    else:
        return "Low priority — no outreach at this stage."

def generate_crm_note(row, score, category, breakdown):
    return (
        f"AI-GENERATED DRAFT | Score: {score}/100 | Category: {category} | "
        f"Source: {row['Lead Source']} | "
        f"Breakdown: {breakdown} | "
        f"Pain Point: {row['Pain Point']} | "
        f"Budget: {row['Budget Signal']} | "
        f"Timeline: {row['Timeline']} | "
        f"[Human must verify before CRM update]"
    )

def process_leads(filepath="lead_database.csv"):
    results = []
    categories = defaultdict(int)

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            score, category, action, breakdown = score_lead(row)
            email_draft = generate_email_draft(row, category)
            crm_note    = generate_crm_note(row, score, category, breakdown)
            categories[category] += 1

            results.append({
                "Lead ID":          row["Lead ID"],
                "Company":          row["Company"],
                "Contact Name":     row["Contact Name"],
                "Role":             row["Role"],
                "Industry":         row["Industry"],
                "AI Score":         score,
                "AI Category":      category,
                "Recommended Action": action,
                "Email Draft":      email_draft,
                "CRM Note":         crm_note,
                "Responsible AI Flag": "HUMAN REVIEW REQUIRED",
            })

    return results, categories

def save_output(results, filepath="lead_scored_output.csv"):
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

def print_summary(results, categories):
    print("\n" + "="*60)
    print("  AI CUSTOMER WORKFLOW — LEAD SCORING SUMMARY")
    print("="*60)
    print(f"\n  Total leads processed: {len(results)}")
    for cat, count in sorted(categories.items()):
        print(f"  {cat:<20} {count} leads")

    print("\n🔥 HOT LEADS")
    print("-"*60)
    for r in results:
        if r["AI Category"] == "Hot Lead":
            print(f"  [{r['AI Score']}/100] {r['Company']} — {r['Contact Name']} ({r['Role']})")
            print(f"    Action: {r['Recommended Action']}")

    print("\n🌡 WARM LEADS")
    print("-"*60)
    for r in results:
        if r["AI Category"] == "Warm Lead":
            print(f"  [{r['AI Score']}/100] {r['Company']} — {r['Contact Name']} ({r['Role']})")

    print("\n⚠️  RESPONSIBLE AI NOTE")
    print("-"*60)
    print("  All email drafts are AI-generated and require human review.")
    print("  Scoring uses business-fit criteria only.")
    print("  No sensitive personal attributes were used in scoring.")
    print("\n✅ Output saved: lead_scored_output.csv")
    print("="*60 + "\n")

def main():
    results, categories = process_leads("lead_database.csv")
    save_output(results)
    print_summary(results, categories)

if __name__ == "__main__":
    main()
