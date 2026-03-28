class RLEngine:

    def update_score(self, strategy_name, pnl, strategy_memory):
        print("🤖 Updating strategy score...")

        score = pnl

        strategy_memory.add(
            {"name": strategy_name},
            score
        )