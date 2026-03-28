class CompetitionEngine:

    def select_best(self, strategies, memory):
        print("🏆 Selecting best strategy...")

        if not memory:
            return strategies[0]

        # score strategies based on past pnl
        scores = {}

        for s in strategies:
            name = s["name"]

            pnl = sum(
                m.get("pnl", 0)
                for m in memory
                if m.get("strategy_name") == name
            )

            scores[name] = pnl

        # pick best
        best = max(scores, key=scores.get)

        for s in strategies:
            if s["name"] == best:
                return s

        return strategies[0]

    def evolve_and_select(self, strategies, memory, evolution_engine, market_data):

        print("🧠 Running evolution cycle...")

        # generate new candidate
        new_strategy = evolution_engine.generate()

        strategies.append(new_strategy)

        # score all strategies
        scores = {}

        for s in strategies:
            name = s["name"]

            past_score = sum(
                m.get("pnl", 0)
                for m in memory
                if m.get("strategy_name") == name
            )

            evo_score = evolution_engine.evaluate(s, market_data)

            scores[name] = past_score + evo_score

        best = max(scores, key=scores.get)

        for s in strategies:
            if s["name"] == best:
                return s    