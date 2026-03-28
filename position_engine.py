class PositionEngine:

    def __init__(self):
        self.capital = 100000      # total capital (₹1L example)
        self.risk_per_trade = 0.02 # 2% risk

    def calculate(self, decision, price=100):
        print("💰 Calculating position size...")

        if decision["action"] == "HOLD":
            return 0

        risk_amount = self.capital * self.risk_per_trade

        qty = int(risk_amount / price)

        return max(qty, 1)