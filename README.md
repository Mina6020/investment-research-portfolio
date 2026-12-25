# Mina Li | Investment Research Portfolio

[LinkedIn](https://www.linkedin.com/in/mina-li-fin/)

A collection of 20 educational research cases covering public equities, private markets, valuation and portfolio analysis. Each case includes a visual and a link to its calculation code.

## Selected visual research

| Public equity | Portfolio risk |
|---|---|
| [![Shopify cash flow scenarios](https://github.com/Mina6020/shopify-cashflow-research/raw/main/scenario-chart.svg)](https://github.com/Mina6020/shopify-cashflow-research) | [![Portfolio stress scenarios](https://github.com/Mina6020/portfolio-stress-analysis/raw/main/scenario-chart.svg)](https://github.com/Mina6020/portfolio-stress-analysis) |
| [![Venture runway scenarios](https://github.com/Mina6020/venture-runway-scenarios/raw/main/scenario-chart.svg)](https://github.com/Mina6020/venture-runway-scenarios) | [![Credit loss scenarios](https://github.com/Mina6020/investment-research-portfolio/raw/main/credit-loss-scenarios/scenario-chart.svg)](https://github.com/Mina6020/investment-research-portfolio/tree/main/credit-loss-scenarios) |

## Company and market research

- [Shopify cash flow scenarios](https://github.com/Mina6020/shopify-cashflow-research) · [Code](https://github.com/Mina6020/shopify-cashflow-research/blob/main/analysis.py) — Five-year cash flow proxy, revenue indexed to 100. Assumptions and sources are in the memo.
- [Microsoft multiple sensitivity](https://github.com/Mina6020/microsoft-capital-allocation) · [Code](https://github.com/Mina6020/microsoft-capital-allocation/blob/main/analysis.py) — FY2025 operating income times assumed EV/EBIT multiples. Historical inputs are documented in the memo.
- [Visa multiple sensitivity](https://github.com/Mina6020/visa-network-economics) · [Code](https://github.com/Mina6020/visa-network-economics/blob/main/analysis.py) — FY2025 adjusted operating income times assumed EV/adjusted EBIT multiples. The memo also reconciles the GAAP basis.
- [Hypothetical payment economics](https://github.com/Mina6020/stripe-private-market-screen) · [Code](https://github.com/Mina6020/stripe-private-market-screen/blob/main/analysis.py) — Fictional 1tn payment volume and assumed net take rates. This is not a Stripe revenue estimate.
- [Hypothetical processor pricing](https://github.com/Mina6020/payments-economics-comparison) · [Code](https://github.com/Mina6020/payments-economics-comparison/blob/main/analysis.py) — Fictional 1bn volume at three net take rates. This is a unit economics example, not a company comparison.
- [Research scenario sensitivity](https://github.com/Mina6020/equity-research-notes) · [Code](https://github.com/Mina6020/equity-research-notes/blob/main/analysis.py) — Shopify example from the research collection. See Shopify.md for assumptions and sources.

## Valuation, portfolio and private market models

- [Five-year valuation scenarios](https://github.com/Mina6020/five-year-valuation-model) · [Code](https://github.com/Mina6020/five-year-valuation-model/blob/main/valuation.py) — Revenue index 100. Five-year cash flow and terminal value under the assumptions in valuation.py.
- [Portfolio stress scenarios](https://github.com/Mina6020/portfolio-stress-analysis) · [Code](https://github.com/Mina6020/portfolio-stress-analysis/blob/main/portfolio_risk.py) — Fictional 60/30/10 weights and scenario returns. See portfolio_risk.py for contributions and CSV inputs.
- [Payment pricing sensitivity](https://github.com/Mina6020/payment-take-rate-model) · [Code](https://github.com/Mina6020/payment-take-rate-model/blob/main/analysis.py) — Fictional volume and basis point assumptions in analysis.py.
- [Allocation adjustment](https://github.com/Mina6020/portfolio-rebalancing-planner) · [Code](https://github.com/Mina6020/portfolio-rebalancing-planner/blob/main/analysis.py) — Fictional 100,000 portfolio moving from 60/40 to 55/45. Costs and taxes excluded.
- [Working capital scenarios](https://github.com/Mina6020/working-capital-forecast) · [Code](https://github.com/Mina6020/working-capital-forecast/blob/main/analysis.py) — Fictional sales and cost assumptions. A longer collection cycle ties up additional cash.
- [Venture ownership dilution](https://github.com/Mina6020/venture-dilution-model) · [Code](https://github.com/Mina6020/venture-dilution-model/blob/main/analysis.py) — A 2m investment at 8m pre-money gives 20% initial ownership. A subsequent 25% dilution reduces it to 15%.
- [Terminal valuation sensitivity](https://github.com/Mina6020/valuation-sensitivity-grid) · [Code](https://github.com/Mina6020/valuation-sensitivity-grid/blob/main/analysis.py) — Fictional cash flow of 100; a heatmap varies discount and perpetual growth rates.
- [Evidence review status](https://github.com/Mina6020/private-diligence-framework) · [Code](https://github.com/Mina6020/private-diligence-framework/blob/main/analysis.py) — Fictional screening example in analysis.py. Counts summarize evidence gaps and do not establish fair value.
- [Bond duration and convexity](https://github.com/Mina6020/bond-duration-convexity) · [Code](https://github.com/Mina6020/bond-duration-convexity/blob/main/model.py) — How does convexity change a duration-only estimate?
- [Fund fee drag model](https://github.com/Mina6020/fund-fee-drag-model) · [Code](https://github.com/Mina6020/fund-fee-drag-model/blob/main/model.py) — How do annual fees affect compounded wealth?
- [Venture runway scenarios](https://github.com/Mina6020/venture-runway-scenarios) · [Code](https://github.com/Mina6020/venture-runway-scenarios/blob/main/model.py) — When does a startup exhaust its cash under different burn paths?
- [Comparable company valuation](https://github.com/Mina6020/comparable-company-valuation) · [Code](https://github.com/Mina6020/comparable-company-valuation/blob/main/model.py) — How does the revenue multiple affect implied equity value?
- [Portfolio risk budget](https://github.com/Mina6020/portfolio-risk-budget) · [Code](https://github.com/Mina6020/portfolio-risk-budget/blob/main/model.py) — How does asset correlation change portfolio volatility?
- [Credit loss scenarios](https://github.com/Mina6020/investment-research-portfolio/tree/main/credit-loss-scenarios) · [Code](https://github.com/Mina6020/investment-research-portfolio/blob/main/credit-loss-scenarios/model.py) — How does default probability affect expected loss?

## Research standards

Company notes cite dated public disclosures. Scenario assumptions are illustrative and do not represent current prices, client work or managed performance. Review sources, definitions and limitations before using a model. Historical data requires updating for current decisions.

## Earlier exercises

[model.py](model.py) contains introductory fictional calculations.

## Reading the cases

Each case includes a working view, calculation, counterargument and monitoring condition. The equity collection and valuation exercises overlap with the Shopify memo. The payment examples also share a unit-economics theme. Treat them as complementary learning samples rather than independent investment calls.
