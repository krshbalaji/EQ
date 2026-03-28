import time


class LoopEngine:

    def __init__(self, orchestrator, interval=10):
        self.orchestrator = orchestrator
        self.interval = interval

    def start(self):
        print("🔁 Autonomous loop started...\n")

        while True:
            try:
                self.orchestrator.execute("Auto-run strategy cycle")
                time.sleep(self.interval)

            except KeyboardInterrupt:
                print("\n🛑 Loop stopped manually")
                break