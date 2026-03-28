class DecisionEngine:

    def decide(self, market, strategy, risk, memory=None):
        print("🧠 Making trading decision...")

        if not risk["approved"]:
            return {"action": "NO_TRADE", "reason": "Risk rejected"}

        regime = market.get("regime", "")
        confidence = market.get("confidence", 0.5)

        # 🔁 Learn from past
        if memory:
            past = [m for m in memory if "decision" in m]

            if past:
                avg_conf = sum(p["decision"].get("confidence", 0.5) for p in past) / len(past)
                confidence = (confidence + avg_conf) / 2

        if regime == "TRENDING":
            return {"action": "BUY", "confidence": confidence}

        elif regime == "RANGING":
            return {"action": "SELL", "confidence": confidence}

        return {"action": "HOLD", "confidence": confidence}