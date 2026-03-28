class StrategyEngine:

    def generate(self, market_data):

        strategies = []

        # Strategy 1 — EMA Cross
        strategies.append({
            "name": "EMA_CROSS",
            "signal": "BUY" if market_data["regime"] == "TRENDING" else "HOLD"
        })

        # Strategy 2 — Mean Reversion
        strategies.append({
            "name": "MEAN_REVERSION",
            "signal": "SELL" if market_data["regime"] == "RANGING" else "HOLD"
        })

        # Strategy 3 — Momentum
        strategies.append({
            "name": "MOMENTUM",
            "signal": "BUY" if market_data["confidence"] > 0.8 else "HOLD"
        })

        return strategies