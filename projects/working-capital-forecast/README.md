# Working capital forecast

Estimate cash tied up in receivables and inventory, net of supplier credit, for a fictional business.

## Run
Run python3 analysis.py. Compare a base collection cycle with a slower one.

## Method
Receivables equal annual sales times collection days divided by 365. Inventory and payables use annual cost of goods sold and their respective days. Net operating working capital equals receivables plus inventory minus payables.

## Limits
The steady state approximation excludes seasonality, taxes and financing. A longer collection period increases cash needs when sales are unchanged.
