"""
Project 1: AI Reporting Workflow
KPI Calculator - Run this to generate KPI sheet from sales_data.csv
Usage: python kpi_calculator.py
Output: kpi_summary.csv + console report
"""

import csv
from collections import defaultdict

# ── Load data ──────────────────────────────────────────────────────────────────
def load_data(filepath="sales_data.csv"):
    rows = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({
                "date":            row["Date"],
                "region":          row["Region"],
                "lead_source":     row["Lead Source"],
                "leads":           int(row["Leads Generated"]),
                "demos":           int(row["Demo Calls"]),
                "deals":           int(row["Deals Closed"]),
                "revenue":         int(row["Revenue"]),
                "mktg_spend":      int(row["Marketing Spend"]),
                "sales_hours":     int(row["Sales Hours Spent"]),
            })
    return rows

# ── Overall KPIs ───────────────────────────────────────────────────────────────
def calc_overall_kpis(rows):
    total_leads     = sum(r["leads"]      for r in rows)
    total_demos     = sum(r["demos"]      for r in rows)
    total_deals     = sum(r["deals"]      for r in rows)
    total_revenue   = sum(r["revenue"]    for r in rows)
    total_mktg      = sum(r["mktg_spend"] for r in rows)
    total_hours     = sum(r["sales_hours"]for r in rows)

    conversion_rate = round(total_deals / total_leads * 100, 2)   # leads → deals
    demo_rate       = round(total_demos / total_leads * 100, 2)    # leads → demos
    win_rate        = round(total_deals / total_demos * 100, 2)    # demos → deals
    rev_per_lead    = round(total_revenue / total_leads, 2)
    cost_per_lead   = round(total_mktg / total_leads, 2)
    cost_per_acq    = round(total_mktg / total_deals, 2)
    rev_per_hour    = round(total_revenue / total_hours, 2)
    roas            = round(total_revenue / total_mktg, 2)         # Return on Ad Spend

    return {
        "Total Leads Generated":    total_leads,
        "Total Demo Calls":         total_demos,
        "Total Deals Closed":       total_deals,
        "Total Revenue (₹)":        total_revenue,
        "Total Marketing Spend (₹)":total_mktg,
        "Total Sales Hours":        total_hours,
        "Conversion Rate (%)":      conversion_rate,
        "Demo Rate (%)":            demo_rate,
        "Win Rate (%)":             win_rate,
        "Revenue per Lead (₹)":     rev_per_lead,
        "Cost per Lead (₹)":        cost_per_lead,
        "Cost per Acquisition (₹)": cost_per_acq,
        "Revenue per Sales Hour (₹)":rev_per_hour,
        "ROAS":                     roas,
    }

# ── KPIs by Region ─────────────────────────────────────────────────────────────
def calc_by_dimension(rows, key):
    buckets = defaultdict(lambda: defaultdict(int))
    for r in rows:
        b = buckets[r[key]]
        b["leads"]   += r["leads"]
        b["demos"]   += r["demos"]
        b["deals"]   += r["deals"]
        b["revenue"] += r["revenue"]
        b["mktg"]    += r["mktg_spend"]

    results = []
    for name, b in sorted(buckets.items()):
        results.append({
            key.replace("_", " ").title(): name,
            "Leads":           b["leads"],
            "Deals":           b["deals"],
            "Revenue (₹)":     b["revenue"],
            "Conv Rate (%)":   round(b["deals"] / b["leads"] * 100, 2),
            "Cost/Acq (₹)":    round(b["mktg"] / b["deals"], 0) if b["deals"] else 0,
            "ROAS":            round(b["revenue"] / b["mktg"], 2) if b["mktg"] else 0,
        })
    return results

# ── Month-over-month trend ─────────────────────────────────────────────────────
def calc_monthly_trend(rows):
    monthly = defaultdict(lambda: defaultdict(int))
    for r in rows:
        month = r["date"][3:]  # MM-YYYY  (e.g. 01-2026 → "01-2026")
        monthly[month]["leads"]   += r["leads"]
        monthly[month]["deals"]   += r["deals"]
        monthly[month]["revenue"] += r["revenue"]
        monthly[month]["mktg"]    += r["mktg_spend"]

    results = []
    for month in sorted(monthly.keys()):
        b = monthly[month]
        results.append({
            "Month":           month,
            "Leads":           b["leads"],
            "Deals":           b["deals"],
            "Revenue (₹)":     b["revenue"],
            "Conv Rate (%)":   round(b["deals"] / b["leads"] * 100, 2),
            "ROAS":            round(b["revenue"] / b["mktg"], 2) if b["mktg"] else 0,
        })
    return results

# ── Save to CSV ────────────────────────────────────────────────────────────────
def save_csv(data_list, filepath):
    if not data_list:
        return
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data_list[0].keys())
        writer.writeheader()
        writer.writerows(data_list)

# ── Console Report ─────────────────────────────────────────────────────────────
def print_report(overall, by_region, by_source, monthly):
    print("\n" + "="*60)
    print("  AI REPORTING WORKFLOW — KPI SUMMARY")
    print("="*60)

    print("\n📊 OVERALL KPIs")
    print("-"*40)
    for k, v in overall.items():
        val = f"₹{v:,.0f}" if "₹" in k else (f"{v}%" if "%" in k else str(v))
        print(f"  {k:<35} {val}")

    print("\n🌍 PERFORMANCE BY REGION")
    print("-"*60)
    headers = list(by_region[0].keys())
    print("  " + "  ".join(f"{h:<20}" for h in headers))
    for row in by_region:
        print("  " + "  ".join(f"{str(v):<20}" for v in row.values()))

    print("\n📣 PERFORMANCE BY LEAD SOURCE")
    print("-"*60)
    for row in by_source:
        print("  " + "  ".join(f"{str(v):<20}" for v in row.values()))

    print("\n📅 MONTHLY TREND")
    print("-"*60)
    for row in monthly:
        print(f"  {row['Month']}  Leads:{row['Leads']:>5}  Deals:{row['Deals']:>3}  "
              f"Revenue:₹{row['Revenue (₹)']:>10,}  Conv:{row['Conv Rate (%)']:>5}%  ROAS:{row['ROAS']}")

    print("\n✅ KPI files saved: kpi_overall.csv, kpi_by_region.csv, kpi_by_source.csv, kpi_monthly.csv")
    print("="*60 + "\n")

# ── Main ───────────────────────────────────────────────────────────────────────
def main():
    rows      = load_data("sales_data.csv")
    overall   = calc_overall_kpis(rows)
    by_region = calc_by_dimension(rows, "region")
    by_source = calc_by_dimension(rows, "lead_source")
    monthly   = calc_monthly_trend(rows)

    # Save CSVs
    save_csv([overall], "kpi_overall.csv")
    save_csv(by_region, "kpi_by_region.csv")
    save_csv(by_source, "kpi_by_source.csv")
    save_csv(monthly,   "kpi_monthly.csv")

    print_report(overall, by_region, by_source, monthly)

if __name__ == "__main__":
    main()
