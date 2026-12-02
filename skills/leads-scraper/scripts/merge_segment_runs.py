"""Merge Google Maps run exports into one portfolio-segmented lead list.

Usage:
  python merge_segment_runs.py --segments ../references/portfolio-segments.json \
      --run PH-HOSP=/path/businesses_20261202_101500.json \
      --run MY-OG=/path/businesses_20261202_103000.json \
      --out /path/portfolio_leads_20261202.xlsx
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

PRIORITY_RANK = {"P1": 1, "P2": 2, "P3": 3}

COLUMNS = [
    ("priority", "Priority"),
    ("segment_ids", "Segment IDs"),
    ("segment", "Segment"),
    ("service_lines", "Service Lines"),
    ("market", "Market"),
    ("tier", "Tier"),
    ("quality_score", "Quality Score"),
    ("name", "Name"),
    ("category", "Category"),
    ("address", "Address"),
    ("phone", "Phone"),
    ("email", "Email"),
    ("email_possibly_guessed", "Email Possibly Guessed"),
    ("website", "Website"),
    ("facebook", "Facebook"),
    ("linkedin", "LinkedIn"),
    ("rating", "Rating"),
    ("review_count", "Review Count"),
    ("completeness", "Completeness"),
    ("place_id", "Place ID"),
]


def domain_of(url: str) -> str:
    if not url:
        return ""
    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"
    return urlparse(url).netloc.lower().removeprefix("www.")


def tier_of(score: int) -> str:
    if score >= 5:
        return "A"
    if score >= 3:
        return "B"
    return "C"


def parse_run(raw: str) -> tuple[str, Path]:
    if "=" not in raw:
        sys.exit(f"--run must be SEGMENT_ID=path, got: {raw}")
    seg_id, path = raw.split("=", 1)
    return seg_id.strip(), Path(path.strip()).expanduser()


def record_key(rec: dict) -> str:
    if rec.get("place_id"):
        return f"pid:{rec['place_id']}"
    return f"na:{(rec.get('name') or '').strip().lower()}|{(rec.get('address') or '').strip().lower()}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge segment runs into one prioritized lead list")
    parser.add_argument("--segments", required=True, help="portfolio-segments.json")
    parser.add_argument("--run", action="append", required=True, help="SEGMENT_ID=path/to/businesses_*.json")
    parser.add_argument("--out", required=True, help="Output .xlsx path")
    args = parser.parse_args()

    segments = {s["id"]: s for s in json.loads(Path(args.segments).read_text(encoding="utf-8"))["segments"]}

    merged: dict[str, dict] = {}
    for raw in args.run:
        seg_id, path = parse_run(raw)
        if seg_id not in segments:
            sys.exit(f"Unknown segment id: {seg_id}")
        seg = segments[seg_id]
        records = json.loads(path.read_text(encoding="utf-8"))
        for rec in records:
            key = record_key(rec)
            existing = merged.get(key)
            if existing is None:
                merged[key] = {**rec, "_segs": [seg]}
            else:
                if seg not in existing["_segs"]:
                    existing["_segs"].append(seg)
                for field, value in rec.items():
                    if field == "social_media":
                        existing["social_media"] = {**(value or {}), **(existing.get("social_media") or {})}
                    elif value and not existing.get(field):
                        existing[field] = value

    rows: list[dict] = []
    for rec in merged.values():
        segs = sorted(rec["_segs"], key=lambda s: PRIORITY_RANK[s["priority"]])
        best = segs[0]
        social = rec.get("social_media") or {}
        email = rec.get("email") or ""
        site_domain = domain_of(rec.get("website") or "")
        score = int(rec.get("quality_score") or 0)
        rows.append({
            "priority": best["priority"],
            "segment_ids": ", ".join(s["id"] for s in segs),
            "segment": best["segment"],
            "service_lines": best["service_lines"],
            "market": best["market"],
            "tier": tier_of(score),
            "quality_score": score,
            "name": rec.get("name", ""),
            "category": rec.get("category", ""),
            "address": rec.get("address", ""),
            "phone": rec.get("phone", ""),
            "email": email,
            "email_possibly_guessed": (
                rec["email_source"] == "guessed"
                if "email_source" in rec
                else bool(site_domain) and email.lower() == f"info@{site_domain}"
            ),
            "website": rec.get("website", ""),
            "facebook": social.get("facebook", ""),
            "linkedin": social.get("linkedin", ""),
            "rating": rec.get("rating"),
            "review_count": rec.get("review_count"),
            "completeness": rec.get("completeness", ""),
            "place_id": rec.get("place_id", ""),
        })

    rows.sort(key=lambda r: (PRIORITY_RANK[r["priority"]], -r["quality_score"], r["name"].lower()))

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Portfolio Leads"
    fill = PatternFill(start_color="0A3D3A", end_color="0A3D3A", fill_type="solid")
    font = Font(bold=True, color="FFFFFF", size=11)
    for col, (_, header) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = fill
        cell.font = font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    ws.freeze_panes = "A2"
    for r_idx, row in enumerate(rows, 2):
        for c_idx, (key, _) in enumerate(COLUMNS, 1):
            ws.cell(row=r_idx, column=c_idx, value=row[key])
    for col in range(1, len(COLUMNS) + 1):
        width = max(len(str(ws.cell(row=r, column=col).value or "")) for r in range(1, min(len(rows) + 2, 50)))
        ws.column_dimensions[get_column_letter(col)].width = min(width + 3, 60)
    ws.auto_filter.ref = ws.dimensions

    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)

    print(f"Merged {sum(1 for _ in args.run)} runs -> {len(rows)} unique leads -> {out}")
    for p in ("P1", "P2", "P3"):
        group = [r for r in rows if r["priority"] == p]
        if group:
            counts = {t: sum(1 for r in group if r["tier"] == t) for t in "ABC"}
            print(f"  {p}: {len(group)} leads (A {counts['A']} / B {counts['B']} / C {counts['C']})")
    guessed = sum(1 for r in rows if r["email_possibly_guessed"])
    if guessed:
        print(f"  {guessed} emails are possibly guessed info@domain - verify before sending")


if __name__ == "__main__":
    main()
