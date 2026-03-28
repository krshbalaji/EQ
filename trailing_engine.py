class TrailingEngine:

    def __init__(self):
        self.trail_pct = 0.02  # 2%

    def update(self, decision, price, previous_sl=None):
        print("📈 Updating trailing stop...")

        if decision["action"] == "BUY":
            new_sl = price * (1 - self.trail_pct)

            if previous_sl:
                return max(previous_sl, new_sl)

            return new_sl

        elif decision["action"] == "SELL":
            new_sl = price * (1 + self.trail_pct)

            if previous_sl:
                return min(previous_sl, new_sl)

            return new_sl

        return None