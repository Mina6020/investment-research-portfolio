# Shopify | Investment research memorandum

**Research date** December 2026 · **Financial base** FY2025 with Q3 2026 update · **Status** Educational scenario valuation.

## Investment question
Can commerce volume growth translate into durable cash margins as the payments and merchant services mix changes? My working view is that growth supports further research, with cash conversion and dilution central to valuation.

## Evidence
Shopify reported FY2025 revenue growth of 30% and a 17% free cash flow margin. In Q3 2026 it reported revenue growth of 32% and a 22% free cash flow margin. Quarterly margins may be seasonal. Shopify defines free cash flow as operating cash flow less capital expenditures and provides a non-GAAP reconciliation. GMV is merchant activity and differs from company revenue.

## Scenario valuation
Normalize FY2025 revenue to 100. Forecast five years of constant revenue growth and cash margin. Discount each year's cash flow and a terminal value based on perpetual growth. These index values are a sensitivity exercise, not a share price. Company defined cash flow needs adjustment for a formal enterprise valuation.

| Case | Growth | Cash margin | Discount | Terminal growth | Present value index |
|---|---:|---:|---:|---:|---:|
| Bear | 8% | 12% | 14% | 2% | 129.0 |
| Base | 12% | 17% | 12% | 2.5% | 268.4 |
| Bull | 18% | 20% | 10% | 3% | 542.1 |

The model is in [valuation.py](valuation.py). Scenario assumptions are illustrative. The base margin reflects FY2025. A lower discount rate increases terminal value, so the bull case combines operating improvement with a more generous valuation assumption.

## Counterargument and monitoring
Merchant services growth may lift revenue while processing costs constrain margin expansion. Track gross profit, cash conversion, stock compensation and merchant adoption. Revisit the base case if growth slows alongside weaker cash conversion over several quarters. Use annual or trailing data to reduce seasonality effects.

## Sources
[Shopify FY2025 results](https://www.shopify.com/news/shopify-q4-2025-financial-results) and [Q3 2026 results](https://www.shopify.com/news/shopify-q3-2026-financial-results). Company reported figures. All forecast assumptions are illustrative.
