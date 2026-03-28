from datetime import datetime


class RiskControlEngine:

    def __init__(self):
        self.max_daily_trades = 5
        self.risk_per_trade = 0.02

    def evaluate(self, decision, memory, price=100):
        print("🛡 Running unified risk control...")

        # 🔹 Capital from memory (SAFE)
        capital = memory[-1].get("capital", 100000) if memory else 100000

        today = datetime.now().date()

        trades_today = [
            m for m in memory
            if "timestamp" in m and datetime.fromisoformat(m["timestamp"]).date() == today
        ]

        if len(trades_today) >= self.max_daily_trades:
            return {"allowed": False, "reason": "Max trades reached"}

        if decision["confidence"] < 0.7:
            return {"allowed": False, "reason": "Low confidence"}

        # 💰 Position sizing
        risk_amount = capital * self.risk_per_trade
        qty = int(risk_amount / price)

        # 🛑 Stop loss
        stop_loss_pct = 0.01

        if decision["action"] == "BUY":
            stop_loss = price * (1 - stop_loss_pct)
        elif decision["action"] == "SELL":
            stop_loss = price * (1 + stop_loss_pct)
        else:
            stop_loss = None

        return {
            "allowed": True,
            "qty": max(qty, 1),
            "stop_loss": stop_loss,
            "price": price,
            "capital": capital,
            "reason": "Approved"
        }