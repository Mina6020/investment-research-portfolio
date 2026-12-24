"""Illustrative Shopify cash flow proxy, normalized to revenue of 100."""
def present_value(margin, growth, discount, terminal):
    if discount <= terminal:
        raise ValueError("Discount must exceed terminal growth")
    flows = [100 * margin * (1 + growth) ** year for year in range(1, 6)]
    present = sum(flow / (1 + discount) ** year for year, flow in enumerate(flows, 1))
    terminal_value = flows[-1] * (1 + terminal) / (discount - terminal)
    return present + terminal_value / (1 + discount) ** 5

if __name__ == "__main__":
    scenarios = {
        "Bear": (0.12, 0.08, 0.14, 0.02),
        "Base": (0.17, 0.12, 0.12, 0.025),
        "Bull": (0.20, 0.18, 0.10, 0.03),
    }
    for name, assumptions in scenarios.items():
        print(f"{name}: {present_value(*assumptions):.1f}")
