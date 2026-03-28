class LifecycleEngine:

    def filter(self, strategies, memory):

        active = []

        for s in strategies:

            pnl = sum(
                m.get("pnl", 0)
                for m in memory
                if m.get("strategy_name") == s["name"]
            )

            if pnl > -50:  # threshold
                active.append(s)

        return active