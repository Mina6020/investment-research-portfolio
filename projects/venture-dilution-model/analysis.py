"""Illustrative venture ownership and gross proceeds, amounts in millions."""
pre_money = 8.0
investment = 2.0
dilution = 0.25
exit_equity = 20.0
initial = investment / (pre_money + investment)
final = initial * (1 - dilution)
proceeds = final * exit_equity
print(f"Initial: {initial:.1%}; final: {final:.1%}; proceeds: {proceeds:.2f}m; gross multiple: {proceeds / investment:.2f}x")
