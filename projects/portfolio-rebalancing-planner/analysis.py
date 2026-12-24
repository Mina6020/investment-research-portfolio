"""Illustrative allocation drift. No trades are executed."""
holdings = {"Equity": 60000, "Bonds": 40000}
target = {"Equity": 0.55, "Bonds": 0.45}
if set(holdings) != set(target) or abs(sum(target.values()) - 1) > 1e-8:
    raise ValueError("Assets must match and targets must sum to one")
total = sum(holdings.values())
for asset, value in holdings.items():
    print(f"{asset}: current {value:,.0f}, target {total * target[asset]:,.0f}, change {total * target[asset] - value:+,.0f}")
