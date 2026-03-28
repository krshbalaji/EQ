from skill_engine import SkillEngine

skill_engine = SkillEngine()

class BaseAgent:
    def __init__(self, name):
        self.name = name

    def run(self, data):
        raise NotImplementedError


class MarketResearchAgent(BaseAgent):
    def run(self, data):
        print("🔍 Analyzing market...")

        result = skill_engine.execute("regime_detection", data)

        return result

class StrategyGeneratorAgent(BaseAgent):
    def run(self, data):
        print("🧬 Generating strategy...")

        strategy = {
            "name": "EMA_CROSS",
            "params": {"fast": 9, "slow": 21}
        }

        backtest = skill_engine.execute("backtesting", strategy)

        return {
            "strategy": strategy,
            "backtest": backtest
        }


class RiskManagerAgent(BaseAgent):
    def run(self, data):
        print("🛡 Evaluating risk...")

        result = skill_engine.execute("risk_evaluation", data)

        return result


class ExecutionAgent(BaseAgent):
    def run(self, data):
        print("⚙️ Preparing execution...")
        return {"status": "READY"}


class MonitoringAgent(BaseAgent):
    def run(self, data):
        print("🔁 Monitoring initialized...")
        return {"monitoring": "ACTIVE"}