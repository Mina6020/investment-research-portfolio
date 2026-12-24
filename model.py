"""Educational investment scenarios. All amounts are fictional millions."""

SCENARIOS = [
  [
    "DCF",
    "Recurring revenue resilience",
    120,
    0.03,
    0.1,
    0
  ],
  [
    "DCF",
    "Capital spending cycle",
    75,
    0.02,
    0.11,
    0
  ],
  [
    "DCF",
    "Rate sensitive infrastructure",
    90,
    0.025,
    0.12,
    0
  ],
  [
    "DCF",
    "Margin recovery",
    55,
    0.035,
    0.11,
    0
  ],
  [
    "DCF",
    "Mature consumer franchise",
    140,
    0.02,
    0.09,
    0
  ],
  [
    "MULT",
    "Industrial peer discount",
    18,
    7,
    105,
    0
  ],
  [
    "MULT",
    "Software profitability gap",
    12,
    14,
    190,
    0
  ],
  [
    "MULT",
    "Logistics margin pressure",
    25,
    6,
    165,
    0
  ],
  [
    "MULT",
    "Healthcare services scale",
    32,
    9,
    260,
    0
  ],
  [
    "MULT",
    "Retail turnaround",
    10,
    5,
    58,
    0
  ],
  [
    "VC",
    "Seed payments round",
    8,
    2,
    20,
    0
  ],
  [
    "VC",
    "Vertical software round",
    12,
    3,
    35,
    0
  ],
  [
    "VC",
    "Industrial automation seed",
    6,
    1.5,
    18,
    0
  ],
  [
    "VC",
    "Climate analytics round",
    10,
    2.5,
    25,
    0
  ],
  [
    "VC",
    "Health workflow seed",
    9,
    2,
    22,
    0
  ],
  [
    "PORT",
    "Concentrated equity book",
    0.6,
    0.4,
    -0.2,
    0.04
  ],
  [
    "PORT",
    "Defensive allocation",
    0.3,
    0.7,
    -0.15,
    0.03
  ],
  [
    "PORT",
    "Growth tilt stress",
    0.75,
    0.25,
    -0.25,
    0.02
  ],
  [
    "PORT",
    "Balanced portfolio shock",
    0.5,
    0.5,
    -0.12,
    -0.05
  ],
  [
    "PORT",
    "Recovery scenario",
    0.65,
    0.35,
    0.18,
    0.04
  ]
]

def calculate(row):
    kind, name, a, b, c, d = row
    if kind == "DCF":
        if c <= b:
            raise ValueError("Discount rate must exceed growth")
        return a * (1 + b) / (c - b)
    if kind == "MULT":
        return a * b
    if kind == "VC":
        return c / (a + b)  # gross multiple before dilution and fees
    if kind == "PORT":
        if abs(a + b - 1) > 1e-9:
            raise ValueError("Weights must sum to one")
        return a * c + b * d
    raise ValueError(kind)

if __name__ == "__main__":
    for row in SCENARIOS:
        value = calculate(row)
        unit = "x" if row[0] == "VC" else "%" if row[0] == "PORT" else "m"
        if unit == "%":
            value *= 100
        print(f"{row[1]}: {value:.2f}{unit}")
