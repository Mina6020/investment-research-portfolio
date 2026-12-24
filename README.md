# Investment Research Portfolio

## Featured research

- [Microsoft](Microsoft.md) — cloud growth and capital spending
- [Visa](Visa.md) — network economics and valuation
- [Shopify](Shopify.md) — cash generation and scenario valuation
- [Stripe](Stripe-screen.md) — private company screening memo
- [Five year valuation model](valuation.py) — reproducible Shopify scenarios

The research notes use FY2025 disclosures and a February 2026 Stripe announcement. They are historical learning exercises. Valuation assumptions are illustrative.

The 20 exercises below use fictional inputs for valuation, venture ownership and portfolio stress. These exercises do not represent professional client work or investment performance.

## Case index

| Case | Method | Illustrative result |
|---|---|---|
| 01 Recurring revenue resilience | DCF | 1765.71m EV |
| 02 Capital spending cycle | DCF | 850.00m EV |
| 03 Rate sensitive infrastructure | DCF | 971.05m EV |
| 04 Margin recovery | DCF | 759.00m EV |
| 05 Mature consumer franchise | DCF | 2040.00m EV |
| 06 Industrial peer discount | MULT | 126.00m EV; vs reference 21.00m |
| 07 Software profitability gap | MULT | 168.00m EV; vs reference -22.00m |
| 08 Logistics margin pressure | MULT | 150.00m EV; vs reference -15.00m |
| 09 Healthcare services scale | MULT | 288.00m EV; vs reference 28.00m |
| 10 Retail turnaround | MULT | 50.00m EV; vs reference -8.00m |
| 11 Seed payments round | VC | 20.00% initial stake; 2.00x gross multiple |
| 12 Vertical software round | VC | 20.00% initial stake; 2.33x gross multiple |
| 13 Industrial automation seed | VC | 20.00% initial stake; 2.40x gross multiple |
| 14 Climate analytics round | VC | 20.00% initial stake; 2.00x gross multiple |
| 15 Health workflow seed | VC | 18.18% initial stake; 2.00x gross multiple |
| 16 Concentrated equity book | PORT | -10.40% |
| 17 Defensive allocation | PORT | -2.40% |
| 18 Growth tilt stress | PORT | -18.25% |
| 19 Balanced portfolio shock | PORT | -8.50% |
| 20 Recovery scenario | PORT | 13.10% |

## Worked examples

### Valuation sensitivity
Case 01 assumes 120m normalized unlevered free cash flow, 3% growth and a 10% discount rate. The perpetuity formula gives 1,765.71m enterprise value. At 2% growth and 11% discount, it falls to 1,360m, about 23% lower. Validate reinvestment needs and use a multi-stage forecast if growth is unstable.

### Comparable valuation
Case 06 uses 18m EBITDA and 7x EV/EBITDA, yielding 126m against a 105m reference. At 5.8x, value falls to 104.4m. Check normalized earnings and peer comparability before interpreting the gap. Subtract net debt to estimate equity value.

### Venture dilution
Case 11 invests 2m at 8m pre-money for 20%. A subsequent 25% dilution reduces ownership to 15%. At a 20m exit, gross proceeds would be 3m or 1.5x, excluding preferences, fees and taxes. Validate retention and financing runway.

### Portfolio stress
Case 16 combines 60% at -20% and 40% at +4% for -10.4%. Consider liquidity needs and correlated losses. The single-period calculation excludes fees and rebalancing.

## Reproduce
Run `python3 model.py` from this repository. The model contains the scenario inputs and uses the Python standard library. Values are illustrative, in millions except percentages and multiples.

## Development priorities
Add company research based on dated public filings, document assumptions and revise conclusions after feedback.

## Individual cases

### 01 Recurring revenue resilience

Assumptions (DCF) FCF 120m, growth 3.00%, discount 10.00%.

Result 1765.71m EV. Churn may reduce cash flow. Check renewal cohorts.

### 02 Capital spending cycle

Assumptions (DCF) FCF 75m, growth 2.00%, discount 11.00%.

Result 850.00m EV. Capital spending may be cyclical. Normalize maintenance capex.

### 03 Rate sensitive infrastructure

Assumptions (DCF) FCF 90m, growth 2.50%, discount 12.00%.

Result 971.05m EV. Rate increases reduce present value. Stress discount rates.

### 04 Margin recovery

Assumptions (DCF) FCF 55m, growth 3.50%, discount 11.00%.

Result 759.00m EV. Recovery may stall. Examine margin drivers.

### 05 Mature consumer franchise

Assumptions (DCF) FCF 140m, growth 2.00%, discount 9.00%.

Result 2040.00m EV. Brand investment may reduce distributable cash. Review reinvestment.

### 06 Industrial peer discount

Assumptions (MULT) EBITDA 18m, multiple 7x, reference EV 105m.

Result 126.00m EV; vs reference 21.00m. Peak earnings may distort value. Normalize the cycle.

### 07 Software profitability gap

Assumptions (MULT) EBITDA 12m, multiple 14x, reference EV 190m.

Result 168.00m EV; vs reference -22.00m. Adjusted earnings may exclude recurring costs. Reconcile expenses.

### 08 Logistics margin pressure

Assumptions (MULT) EBITDA 25m, multiple 6x, reference EV 165m.

Result 150.00m EV; vs reference -15.00m. Leases and working capital may weaken comparability.

### 09 Healthcare services scale

Assumptions (MULT) EBITDA 32m, multiple 9x, reference EV 260m.

Result 288.00m EV; vs reference 28.00m. Regulatory costs may reduce margins. Review exposure.

### 10 Retail turnaround

Assumptions (MULT) EBITDA 10m, multiple 5x, reference EV 58m.

Result 50.00m EV; vs reference -8.00m. Turnaround may require funding. Inspect liquidity.

### 11 Seed payments round

Assumptions (VC) Pre-money 8m, investment 2m, exit equity 20m.

Result 20.00% initial stake; 2.00x gross multiple. Future dilution may lower proceeds. Review the cap table.

### 12 Vertical software round

Assumptions (VC) Pre-money 12m, investment 3m, exit equity 35m.

Result 20.00% initial stake; 2.33x gross multiple. Customer concentration may weaken retention. Review cohorts.

### 13 Industrial automation seed

Assumptions (VC) Pre-money 6m, investment 1.5m, exit equity 18m.

Result 20.00% initial stake; 2.40x gross multiple. Long sales cycles may delay milestones. Review runway.

### 14 Climate analytics round

Assumptions (VC) Pre-money 10m, investment 2.5m, exit equity 25m.

Result 20.00% initial stake; 2.00x gross multiple. Policy changes may weaken demand. Check customer economics.

### 15 Health workflow seed

Assumptions (VC) Pre-money 9m, investment 2m, exit equity 22m.

Result 18.18% initial stake; 2.00x gross multiple. Procurement may take longer than expected. Verify adoption.

### 16 Concentrated equity book

Assumptions (PORT) Weights 60.00% / 40.00%, returns -20.00% / 4.00%.

Result -10.40%. Concentration increases losses. Stress the largest exposure.

### 17 Defensive allocation

Assumptions (PORT) Weights 30.00% / 70.00%, returns -15.00% / 3.00%.

Result -2.40%. Bonds may fall alongside equities. Model rate shocks.

### 18 Growth tilt stress

Assumptions (PORT) Weights 75.00% / 25.00%, returns -25.00% / 2.00%.

Result -18.25%. Correlations may rise in stress. Review shared factors.

### 19 Balanced portfolio shock

Assumptions (PORT) Weights 50.00% / 50.00%, returns -12.00% / -5.00%.

Result -8.50%. Both sleeves can lose value. Assess liquidity needs.

### 20 Recovery scenario

Assumptions (PORT) Weights 65.00% / 35.00%, returns 18.00% / 4.00%.

Result 13.10%. A recovery scenario omits downside. Compare adverse paths.
