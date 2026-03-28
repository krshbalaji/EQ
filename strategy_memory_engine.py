import json
import os


class StrategyMemoryEngine:

    def __init__(self, path="strategy_memory.json"):
        self.path = path
        self.memory = self.load()

    def load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                return json.load(f)
        return []

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.memory, f, indent=2)

    def add(self, strategy, score):
        self.memory.append({
            "strategy": strategy,
            "score": score
        })
        self.save()

    def get_top(self, n=3):
        return sorted(self.memory, key=lambda x: x["score"], reverse=True)[:n]