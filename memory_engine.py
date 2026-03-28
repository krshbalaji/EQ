import json
import os
from datetime import datetime

class MemoryEngine:
    def __init__(self, path="memory.json"):
        self.path = path
        self.memory = self.load()

    def load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                return json.load(f)
        return []

    def get_last_capital(self, default=100000):
        if not self.memory:
            return default
        return self.memory[-1].get("capital", default)

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.memory, f, indent=2)

    
    def store(self, record):
        record["timestamp"] = datetime.now().isoformat()
        record["stop_loss"] = record.get("stop_loss")
        self.memory.append(record)
        self.save()

    def get_all(self):
        return self.memory

        