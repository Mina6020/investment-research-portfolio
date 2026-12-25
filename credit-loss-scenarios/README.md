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
