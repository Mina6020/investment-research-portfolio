"""Illustrative operating working capital in dollars."""
def working_capital(sales, cogs, dso, dio, dpo):
    receivables = sales * dso / 365
    inventory = cogs * dio / 365
    payables = cogs * dpo / 365
    return receivables + inventory - payables
base = working_capital(12000000, 8000000, 45, 60, 35)
slow = working_capital(12000000, 8000000, 60, 60, 35)
print(f"Base: {base:,.0f}; slower collections: {slow:,.0f}; extra cash: {slow-base:,.0f}")
