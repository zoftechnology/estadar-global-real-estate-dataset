#!/usr/bin/env python3
"""
Estadar.com — Open Index JSON Client
Fetches live global real estate district benchmarks from https://estadar.com/gpr-open-index.json

Usage:
    python3 scripts/fetch_estadar_open_index.py --country united-arab-emirates --min-net 6.0 --limit 10
"""

import argparse
import json
import urllib.request

OPEN_INDEX_URL = "https://estadar.com/gpr-open-index.json"


def fetch_index(url: str = OPEN_INDEX_URL) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "EstadarOpenDatasetClient/1.0 (+https://estadar.com/)"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    p = argparse.ArgumentParser(description="Query Estadar.com Open Index JSON")
    p.add_argument("--country", type=str, default="", help="Optional country slug filter (e.g. united-arab-emirates, turkey)")
    p.add_argument("--min-net", type=float, default=0.0, help="Minimum real net rental yield %%")
    p.add_argument("--limit", type=int, default=15, help="Maximum rows to print")
    args = p.parse_args()

    payload = fetch_index()
    items = payload.get("districts") or payload.get("items") or payload.get("countries") or []
    if isinstance(items, dict):
        items = list(items.values())

    c_filter = args.country.strip().lower()
    filtered = []
    for row in items:
        if not isinstance(row, dict):
            continue
        c_slug = str(row.get("country_slug") or row.get("slug") or "").lower()
        c_name = str(row.get("country") or row.get("name") or "").lower()
        net_val = float(row.get("net_yield") or row.get("net") or row.get("avg_net") or 0.0)
        if c_filter and c_filter not in c_slug and c_filter not in c_name:
            continue
        if net_val < args.min_net:
            continue
        filtered.append((net_val, row))

    filtered.sort(key=lambda x: x[0], reverse=True)
    print(f"Fetched {len(items)} records from {OPEN_INDEX_URL} | Matched: {len(filtered)}\n")
    for net_val, row in filtered[: args.limit]:
        name = row.get("name") or row.get("district") or row.get("slug")
        cty = row.get("country") or ""
        sqm = row.get("price_sqm") or row.get("avg_sqm") or 0
        url = row.get("url") or "https://estadar.com/global-roi-calculator/"
        print(f"- {name} ({cty}) | Net Yield: {net_val:.1f}% | Price/m2: ${sqm} | {url}")


if __name__ == "__main__":
    main()
