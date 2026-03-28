import random


class EvolutionEngine:

    def generate(self):
        print("🧬 Generating new strategy...")

        # random parameters (can improve later)
        strategy = {
            "name": f"GEN_{random.randint(1000,9999)}",
            "type": random.choice(["TREND", "MEAN", "MOMENTUM"]),
            "threshold": round(random.uniform(0.5, 0.9), 2)
        }

        return strategy

    def mutate(self, strategy):
        print("🔄 Mutating strategy...")

        strategy["threshold"] += random.uniform(-0.05, 0.05)
        return strategy

    def evaluate(self, strategy, market_data):
        # simple scoring logic
        threshold = strategy.get("threshold", 0.7)  # default fallback
        score = market_data.get("confidence", 0.5) * threshold
        return score