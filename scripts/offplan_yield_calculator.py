#!/usr/bin/env python3
"""
Estadar.com — Ready vs. Off-Plan 5-Year Yield Impact Calculator
Matches the exact underwriting formula used in https://estadar.com/quote-audit/

Usage:
    python3 scripts/offplan_yield_calculator.py --price 320000 --ready-net 6.5 --handover-months 24 --growth 5.0
"""

import argparse
import json


def calculate_offplan_impact(price_usd: float, ready_net_pct: float, handover_months: int, annual_growth_pct: float = 5.0) -> dict:
    h = max(0, min(60, int(handover_months)))
    rent_earning_months = max(0, 60 - h)
    effective_5y_net_pct = round(ready_net_pct * (rent_earning_months / 60.0), 2)
    yield_drag_pct = round(ready_net_pct - effective_5y_net_pct, 2)

    ready_5y_rent_usd = round(price_usd * (ready_net_pct / 100.0) * 5.0)
    offplan_5y_rent_usd = round(price_usd * (ready_net_pct / 100.0) * (rent_earning_months / 12.0))
    forfeited_rent_usd = max(0, ready_5y_rent_usd - offplan_5y_rent_usd)
    breakeven_discount_pct = round(ready_net_pct * (h / 12.0), 2) if h > 0 else 0.0

    cap_gain_5y_usd = round(price_usd * ((1.0 + (annual_growth_pct / 100.0)) ** 5 - 1.0))
    ready_5y_total_gain = cap_gain_5y_usd + ready_5y_rent_usd
    offplan_5y_total_gain = cap_gain_5y_usd + offplan_5y_rent_usd

    return {
        "asking_price_usd": round(price_usd),
        "ready_stabilized_net_pct": ready_net_pct,
        "handover_months": h,
        "rent_earning_months_of_60": rent_earning_months,
        "effective_5y_annualized_net_pct": effective_5y_net_pct,
        "annualized_yield_drag_pct": yield_drag_pct,
        "ready_5y_net_rent_usd": ready_5y_rent_usd,
        "offplan_5y_net_rent_usd": offplan_5y_rent_usd,
        "forfeited_construction_rent_usd": forfeited_rent_usd,
        "breakeven_offplan_discount_pct": breakeven_discount_pct,
        "projected_5y_appreciation_usd": cap_gain_5y_usd,
        "ready_5y_total_gain_usd": ready_5y_total_gain,
        "offplan_5y_total_gain_usd": offplan_5y_total_gain,
        "live_auditor_url": "https://estadar.com/quote-audit/",
    }


def main():
    p = argparse.ArgumentParser(description="Estadar Off-Plan vs. Ready 5-Year Yield Impact Calculator")
    p.add_argument("--price", type=float, default=320000.0, help="Asking price in USD (default: 320000)")
    p.add_argument("--ready-net", type=float, default=6.5, help="Stabilized district real net yield %% (default: 6.5)")
    p.add_argument("--handover-months", type=int, default=24, help="Months until handover 0-60 (default: 24)")
    p.add_argument("--growth", type=float, default=5.0, help="Projected annual appreciation %% (default: 5.0)")
    p.add_argument("--json", action="store_true", help="Output raw JSON")
    args = p.parse_args()

    res = calculate_offplan_impact(args.price, args.ready_net, args.handover_months, args.growth)
    if args.json:
        print(json.dumps(res, indent=2))
        return

    print("=== Estadar Off-Plan vs. Ready 5-Year Audit ===")
    print(f"Asking Price:                ${res['asking_price_usd']:,}")
    print(f"District Stabilized Net:     {res['ready_stabilized_net_pct']}% / yr")
    print(f"Handover Wait:               {res['handover_months']} months ({res['rent_earning_months_of_60']}/60 rent-earning months)")
    print(f"Effective 5-Yr Net Yield:    {res['effective_5y_annualized_net_pct']}% / yr (-{res['annualized_yield_drag_pct']}%/yr drag)")
    print(f"Forfeited Construction Rent: -${res['forfeited_construction_rent_usd']:,}")
    print(f"Break-Even Off-Plan Discount: >= {res['breakeven_offplan_discount_pct']}% below ready market price/m2")
    print(f"5-Yr Total Gain (Off-Plan):  ${res['offplan_5y_total_gain_usd']:,} vs. Ready: ${res['ready_5y_total_gain_usd']:,}")
    print(f"Interactive Quote Auditor:   {res['live_auditor_url']}")


if __name__ == "__main__":
    main()
