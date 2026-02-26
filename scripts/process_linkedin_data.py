#!/usr/bin/env python3
"""
Process LinkedIn Analytics Excel export into JSON for dashboard generation.

Usage:
    python3 process_linkedin_data.py <path_to_excel_file.xlsx>

Output:
    JSON to stdout — pipe into a file or capture in Claude.
"""

import json
import sys
import os
from datetime import datetime
from collections import defaultdict

try:
    import openpyxl
except ImportError:
    print("Error: openpyxl not installed. Run: pip3 install openpyxl", file=sys.stderr)
    sys.exit(1)


def parse_date(val):
    """Parse various date formats into YYYY-MM-DD string."""
    if val is None:
        return None
    if isinstance(val, datetime):
        return val.strftime("%Y-%m-%d")
    if isinstance(val, str):
        val = val.strip()
        for fmt in ["%m/%d/%Y", "%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y"]:
            try:
                return datetime.strptime(val, fmt).strftime("%Y-%m-%d")
            except ValueError:
                pass
    return None


def safe_float(val, default=0.0):
    try:
        if val is None:
            return default
        return float(val)
    except (ValueError, TypeError):
        return default


def get_day_of_week(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%A")
    except Exception:
        return ""


def get_month(date_str):
    return date_str[:7] if date_str and len(date_str) >= 7 else ""


def process_excel(filepath):
    wb = openpyxl.load_workbook(filepath, data_only=True)
    sheets = {s.lower(): wb[s] for s in wb.sheetnames}

    summary = {
        "total_impressions": 0,
        "members_reached": 0,
        "total_followers": 0,
        "avg_engagement_rate": 0.0,
        "date_range_start": "",
        "date_range_end": "",
    }

    # ── DISCOVERY / OVERVIEW ─────────────────────────────────────────────────
    for key in sheets:
        if "discovery" in key or "overview" in key or "performance" in key:
            ws = sheets[key]
            rows = list(ws.iter_rows(values_only=True))
            for row in rows:
                for i, cell in enumerate(row):
                    if isinstance(cell, str):
                        lower = cell.lower()
                        if "impression" in lower and i + 1 < len(row):
                            v = safe_float(row[i + 1])
                            if v > 0:
                                summary["total_impressions"] = int(v)
                        if "member" in lower and "reach" in lower and i + 1 < len(row):
                            v = safe_float(row[i + 1])
                            if v > 0:
                                summary["members_reached"] = int(v)
                    # Catch large numbers directly in cells
                    elif isinstance(cell, (int, float)):
                        if 1_000_000 < cell < 100_000_000 and summary["total_impressions"] == 0:
                            summary["total_impressions"] = int(cell)
                        elif 500_000 < cell < 50_000_000 and summary["members_reached"] == 0:
                            summary["members_reached"] = int(cell)
            break

    # ── ENGAGEMENT (daily impressions + engagements) ─────────────────────────
    engagement_data = []
    for key in sheets:
        if "engagement" in key:
            ws = sheets[key]
            rows = list(ws.iter_rows(values_only=True))
            # Skip header rows — find first row with a parseable date
            data_start = 0
            for i, row in enumerate(rows):
                d = parse_date(row[0]) if row else None
                if d:
                    data_start = i
                    break

            for row in rows[data_start:]:
                if not row or not row[0]:
                    continue
                date_val = parse_date(row[0])
                impressions = safe_float(row[1]) if len(row) > 1 else 0
                engagements = safe_float(row[2]) if len(row) > 2 else 0
                if date_val:
                    eng_rate = (engagements / impressions * 100) if impressions > 0 else 0
                    engagement_data.append({
                        "date": date_val,
                        "impressions": int(impressions),
                        "engagements": int(engagements),
                        "engagement_rate": round(eng_rate, 3),
                        "day_of_week": get_day_of_week(date_val),
                        "month": get_month(date_val),
                    })
            break

    # ── FOLLOWERS (daily new followers + cumulative) ──────────────────────────
    followers_data = []
    total_followers_raw = 0
    for key in sheets:
        if "follower" in key:
            ws = sheets[key]
            rows = list(ws.iter_rows(values_only=True))

            # Grab total followers from first few rows
            for row in rows[:4]:
                for i, cell in enumerate(row):
                    if isinstance(cell, (int, float)) and 1000 < cell < 10_000_000:
                        total_followers_raw = int(cell)
                    if isinstance(cell, str) and "total" in cell.lower() and i + 1 < len(row):
                        v = safe_float(row[i + 1])
                        if v > 0:
                            total_followers_raw = int(v)

            # Find daily data rows
            data_start = 0
            for i, row in enumerate(rows):
                d = parse_date(row[0]) if row and row[0] else None
                if d:
                    data_start = i
                    break

            cumulative = 0
            for row in rows[data_start:]:
                if not row or not row[0]:
                    continue
                date_val = parse_date(row[0])
                new_f = int(safe_float(row[1])) if len(row) > 1 else 0
                if date_val:
                    cumulative += new_f
                    followers_data.append({
                        "date": date_val,
                        "new_followers": new_f,
                        "cumulative": cumulative,
                        "month": get_month(date_val),
                    })
            break

    summary["total_followers"] = total_followers_raw or (followers_data[-1]["cumulative"] if followers_data else 0)

    # ── TOP POSTS ─────────────────────────────────────────────────────────────
    top_by_impressions = []
    top_by_engagements = []
    for key in sheets:
        if "top" in key and "post" in key:
            ws = sheets[key]
            rows = list(ws.iter_rows(values_only=True))

            for row in rows:
                if not row or not row[0]:
                    continue
                if isinstance(row[0], str) and ("url" in row[0].lower() or "post" in row[0].lower()):
                    continue

                # Left block: URL | date | engagements
                url_e = str(row[0]).strip() if row[0] else ""
                date_e = parse_date(row[1]) if len(row) > 1 else None
                eng = int(safe_float(row[2])) if len(row) > 2 else 0
                if url_e.startswith("http") and date_e:
                    top_by_engagements.append({
                        "url": url_e,
                        "date": date_e,
                        "engagements": eng,
                        "day_of_week": get_day_of_week(date_e),
                    })

                # Right block: URL | date | impressions (offset by ~4 cols)
                url_i = str(row[4]).strip() if len(row) > 4 and row[4] else ""
                date_i = parse_date(row[5]) if len(row) > 5 else None
                imp = int(safe_float(row[6])) if len(row) > 6 else 0
                if url_i.startswith("http") and date_i:
                    top_by_impressions.append({
                        "url": url_i,
                        "date": date_i,
                        "impressions": imp,
                        "day_of_week": get_day_of_week(date_i),
                    })
            break

    # Sort descending
    top_by_engagements.sort(key=lambda x: x["engagements"], reverse=True)
    top_by_impressions.sort(key=lambda x: x["impressions"], reverse=True)

    # Mark overlap (posts in both top lists)
    impression_urls = {p["url"] for p in top_by_impressions}
    for p in top_by_engagements:
        p["also_top_impressions"] = p["url"] in impression_urls
    engagement_urls = {p["url"] for p in top_by_engagements}
    for p in top_by_impressions:
        p["also_top_engagements"] = p["url"] in engagement_urls

    # ── DEMOGRAPHICS ──────────────────────────────────────────────────────────
    demographics = {"job_titles": [], "locations": [], "industries": []}
    for key in sheets:
        if "demo" in key:
            ws = sheets[key]
            rows = list(ws.iter_rows(values_only=True))
            current_category = None
            for row in rows:
                if not any(row):
                    continue
                cat = str(row[0]).strip() if row[0] else ""
                name = str(row[1]).strip() if len(row) > 1 and row[1] else ""
                pct = safe_float(row[2]) if len(row) > 2 else 0

                cat_lower = cat.lower()
                if any(k in cat_lower for k in ["title", "function", "role", "seniority"]):
                    current_category = "job_titles"
                elif any(k in cat_lower for k in ["location", "region", "city", "country"]):
                    current_category = "locations"
                elif "industr" in cat_lower:
                    current_category = "industries"

                if current_category and name and pct > 0:
                    pct_val = round(pct * 100, 2) if pct < 1 else round(pct, 2)
                    demographics[current_category].append({"name": name, "percentage": pct_val})
            break

    # ── PATTERNS (derived analytics) ─────────────────────────────────────────
    day_stats = defaultdict(lambda: {"impressions": 0, "engagements": 0, "count": 0})
    month_stats = defaultdict(lambda: {"impressions": 0, "engagements": 0, "count": 0, "new_followers": 0})

    for row in engagement_data:
        d = row["day_of_week"]
        m = row["month"]
        day_stats[d]["impressions"] += row["impressions"]
        day_stats[d]["engagements"] += row["engagements"]
        day_stats[d]["count"] += 1
        month_stats[m]["impressions"] += row["impressions"]
        month_stats[m]["engagements"] += row["engagements"]
        month_stats[m]["count"] += 1

    for row in followers_data:
        month_stats[row["month"]]["new_followers"] += row["new_followers"]

    DAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_rates = []
    for day in DAY_ORDER:
        stats = day_stats.get(day, {"impressions": 0, "engagements": 0, "count": 1})
        cnt = stats["count"] or 1
        avg_imp = stats["impressions"] / cnt
        avg_eng = stats["engagements"] / cnt
        avg_rate = (avg_eng / avg_imp * 100) if avg_imp > 0 else 0
        day_rates.append({
            "day": day,
            "avg_impressions": round(avg_imp),
            "avg_engagements": round(avg_eng),
            "avg_engagement_rate": round(avg_rate, 3),
        })

    monthly_summary = []
    for month in sorted(month_stats.keys()):
        stats = month_stats[month]
        avg_rate = (stats["engagements"] / stats["impressions"] * 100) if stats["impressions"] > 0 else 0
        monthly_summary.append({
            "month": month,
            "impressions": stats["impressions"],
            "engagements": stats["engagements"],
            "avg_engagement_rate": round(avg_rate, 3),
            "new_followers": stats["new_followers"],
        })

    total_imp = sum(r["impressions"] for r in engagement_data)
    total_eng = sum(r["engagements"] for r in engagement_data)
    summary["avg_engagement_rate"] = round((total_eng / total_imp * 100) if total_imp > 0 else 0, 3)

    if engagement_data:
        summary["date_range_start"] = engagement_data[0]["date"]
        summary["date_range_end"] = engagement_data[-1]["date"]

    top_follower_spikes = sorted(followers_data, key=lambda x: x["new_followers"], reverse=True)[:5]
    top_impression_days = sorted(engagement_data, key=lambda x: x["impressions"], reverse=True)[:5]

    return {
        "summary": summary,
        "engagement": engagement_data,
        "followers": followers_data,
        "top_posts": {
            "by_impressions": top_by_impressions[:50],
            "by_engagements": top_by_engagements[:50],
        },
        "demographics": demographics,
        "patterns": {
            "by_day_of_week": day_rates,
            "monthly": monthly_summary,
            "top_follower_spikes": top_follower_spikes,
            "top_impression_days": top_impression_days,
        },
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 process_linkedin_data.py <excel_file.xlsx>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}", file=sys.stderr)
        sys.exit(1)

    data = process_excel(filepath)
    print(json.dumps(data, indent=2, default=str))


if __name__ == "__main__":
    main()
