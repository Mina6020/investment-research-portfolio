# Investment Research Portfolio

Independent educational research on companies, valuation and portfolio risk. The notes use public disclosures and clearly separate reported facts from assumptions. Research views are provisional and require updated data before investment decisions.

## Featured research

| Research | Question | Output |
|---|---|---|
| [Shopify](Shopify.md) | Can growth translate into durable cash margins? | Five year scenario valuation |
| [Microsoft](Microsoft.md) | Can cloud growth justify infrastructure spending? | Earnings and multiple sensitivity |
| [Visa](Visa.md) | How durable are network margins? | Operating margin and valuation sensitivity |
| [Stripe](Stripe-screen.md) | What evidence is needed to underwrite a private company? | Screening memo and diligence questions |
| [Payments landscape](Payments-landscape.md) | How do network, processor and platform economics differ? | Comparative analysis and unit economics |

## Analytical tools

- [valuation.py](valuation.py) calculates a five year cash flow proxy and terminal value for three illustrative Shopify scenarios. Run with python3 valuation.py.
- [portfolio_risk.py](portfolio_risk.py) calculates weighted scenario returns and asset contributions. Run with python3 portfolio_risk.py to use fictional inputs. Optional CSV inputs use asset,weight for positions and scenario,asset,return for scenarios. Values are decimal fractions.

## Research method

1. Identify a specific business question and dated primary sources.
2. Separate reported figures from assumptions and show calculations.
3. Compare downside and upside scenarios, identify counterarguments and record what would change the view.
4. Revisit the note after new disclosures. The Microsoft and Visa notes use FY2025 as a historical base and need FY2026 updates.

## Learning exercises

[model.py](model.py) contains 20 short fictional calculation exercises. Their purpose is to practice formulas. They are distinct from the sourced company research above.

## Limitations

These are educational materials, not client work or an investment track record. Valuation multiples and discount rates are assumptions. The simplified models omit items needed for a full equity valuation, including a consistent bridge from enterprise to equity value. No current price target is implied.
