"""Illustrative perpetuity sensitivity grid."""
fcf = 100
growth_rates = (0.01, 0.02, 0.03)
print("Discount |", " | ".join(f"g={g:.0%}" for g in growth_rates))
for discount in (0.08, 0.10, 0.12):
    values = [fcf * (1 + g) / (discount - g) for g in growth_rates if discount > g]
    print(f"{discount:.0%} |", " | ".join(f"{v:,.1f}" for v in values))
