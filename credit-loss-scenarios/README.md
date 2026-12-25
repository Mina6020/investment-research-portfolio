# Credit loss scenarios

**Investment research · Illustrative model**

## Research question
How does default probability affect expected loss?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Multiply fictional exposure of 10m by default probability and loss given default of 60%. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
One-period expectation only. Excludes default correlation, timing and accounting requirements. This educational example is not investment advice.

## Research interpretation

**Working view.** Expected loss rises with exposure, default probability and loss given default.

**Evidence and calculation.** For fictional exposure of 10m and 40% recovery, moving default probability from 3% to 8% raises expected loss from 180k to 480k.

**Counterargument.** A one-period expectation omits default dependence, timing and uncertainty in recovery.

**Decision and monitoring.** Review borrower concentration and recovery assumptions before extending this model to a portfolio.
