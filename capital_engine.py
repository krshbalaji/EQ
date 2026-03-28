class CapitalEngine:

    def allocate(self, strategies, memory, total_capital=100000):

        scores = {}

        for s in strategies:
            name = s["name"]

            pnl = sum(
                m.get("pnl", 0)
                for m in memory
                if m.get("strategy_name") == name
            )

            scores[name] = max(pnl, 1)  # avoid zero

        total_score = sum(scores.values())

        allocation = {}

        for name, score in scores.items():
            weight = score / total_score
            allocation[name] = total_capital * weight

        return allocation