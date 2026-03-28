class PnLEngine:

    def update(self, capital, decision, price, qty):
        print("📊 Calculating simulated PnL...")

        # fallback simulation (when broker not working)
        if decision["action"] == "BUY":
            pnl = qty * 1
        elif decision["action"] == "SELL":
            pnl = qty * -1
        else:
            pnl = 0

        new_capital = capital + pnl

        return {
            "pnl": pnl,
            "capital": new_capital
        }

    def calculate_from_trades(self, tradebook):
        print("📊 Calculating REAL PnL...")

        if not tradebook or "tradeBook" not in tradebook:
            return {"pnl": 0}

        pnl = 0

        for trade in tradebook["tradeBook"]:
            pnl += trade.get("pl", 0)

        return {
            "pnl": pnl
        }