# Estadar Underwriting Methodology & Formulas

Published by **[Estadar.com](https://estadar.com/radar-help/methodology/)** (ZOF Teknoloji Limited Sirketi).

Cross-border property listings routinely advertise **Gross Rental Yield** while omitting HOA/service charges, property management fees, vacancy allowance, local rental income taxes, closing costs, and multi-year zero-rent Off-Plan construction timelines. Estadar normalizes every district across 62 countries using transparent institutional equations.

---

## 1. Gross vs. Real Net Rental Yield

```text
Gross Rental Yield (%) = (Annual Gross Rent / Purchase Price) × 100

Annual Operating Costs = Annual HOA + Management Fee + Vacancy Allowance + Insurance + Local Rental Tax

Real Net Rental Yield (%) = ((Annual Gross Rent − Annual Operating Costs) / Purchase Price) × 100
```

## 2. Cap Rate & DSCR (Leveraged Deals)

```text
Cap Rate (%) = (Annual Net Operating Income (NOI) / Current Property Value) × 100

DSCR = Annual NOI / Annual Mortgage Debt Service (Principal + Interest)
```
*Institutional Benchmark:* A DSCR below `1.15x` signals thin debt coverage if interest rates rise or vacancy spikes.

## 3. Bear / Base / Bull Stress-Testing (`-25%` / `0%` / `+20%`)

Every Estadar neighborhood simulator models three cashflow & appreciation regimes:
- **Base Case (`0%`):** Audited district net rental yield and baseline annual appreciation.
- **Bear Stress (`-25%`):** Applies a `-25%` haircut to both net rent and projected appreciation to verify downside cashflow resilience before committing equity.
- **Bull Upside (`+20%`):** Models `+20%` cyclical rental and capital appreciation expansion.

## 4. 6-Month Cost of Waiting

Quantifies the opportunity cost of delaying an acquisition by 6 months:

```text
6-Month Cost of Waiting = (Budget × (Net Yield / 100) × 0.5) + (Budget × (Annual Appreciation / 100) × 0.5)
```

## 5. Off-Plan vs. Ready 5-Year Yield Impact (Quote Auditor)

Used inside the **[Estadar 5-Second Quote Auditor](https://estadar.com/quote-audit/)** and implemented in [`scripts/offplan_yield_calculator.py`](../scripts/offplan_yield_calculator.py).

For an Off-Plan unit with `H` months until handover (`1 ≤ H ≤ 60`) in a district with stabilized ready net yield `Y_ready (%)` and asking price `P`:

```text
Rent-Earning Months in 5-Year Hold (M_earn) = max(0, 60 − H)

Effective 5-Year Annualized Net Yield (Y_eff) = Y_ready × (M_earn / 60)

Annualized Yield Drag = Y_ready − Y_eff

Forfeited Construction Rent = P × (Y_ready / 100) × (H / 12)

Break-Even Off-Plan Discount vs. Ready Stock (%) = Y_ready × (H / 12)
```

### Worked Example
- **Asking Price (`P`):** `$320,000`
- **District Stabilized Net Yield (`Y_ready`):** `6.5%`
- **Months Until Handover (`H`):** `24 months`
- **Rent-Earning Months:** `36 / 60 months`
- **Effective 5-Year Annualized Net Yield:** **`3.9%`** (`-2.6%/yr` yield drag)
- **Forfeited Net Rent During Construction:** **`$41,600`**
- **Break-Even Off-Plan Price Discount Required:** **`≥ 13.0%`** below ready market price/m²

---

## 6. Multi-Currency Daily FX Normalization

All Estadar terminals, sliders, Compare Studio tables, Quote Audits, and A4 PDF Dossiers normalize USD base figures daily across **6 live currencies**: `USD`, `AED`, `SAR`, `EUR`, `GBP`, and `TRY`.
