from dotenv import load_dotenv
import os

load_dotenv()

from memory_engine import MemoryEngine
from data_engine import DataEngine
from decision_engine import DecisionEngine
from telegram_engine import TelegramEngine
from evolution_engine import EvolutionEngine
from agent_engine import (
    MarketResearchAgent,
    StrategyGeneratorAgent,
    RiskManagerAgent,
    ExecutionAgent,
    MonitoringAgent
)
from concurrent.futures import ThreadPoolExecutor
from loop_engine import LoopEngine
from broker_engine import BrokerEngine
broker = BrokerEngine()

from risk_control_engine import RiskControlEngine
risk_control = RiskControlEngine()
from position_engine import PositionEngine
position_engine = PositionEngine()
from pnl_engine import PnLEngine
pnl_engine = PnLEngine()
from trailing_engine import TrailingEngine
trailing_engine = TrailingEngine()
from exit_engine import ExitEngine
exit_engine = ExitEngine()
from strategy_engine import StrategyEngine
from competition_engine import CompetitionEngine

strategy_engine = StrategyEngine()
competition_engine = CompetitionEngine()

from evolution_engine import EvolutionEngine
evolution_engine = EvolutionEngine()

from strategy_memory_engine import StrategyMemoryEngine
strategy_memory = StrategyMemoryEngine()
from rl_engine import RLEngine
rl_engine = RLEngine()


# Initialize engines
memory = MemoryEngine()
data_engine = DataEngine()
decision_engine = DecisionEngine()
telegram = TelegramEngine(
    os.getenv("TELEGRAM_BOT_TOKEN"),
    os.getenv("TELEGRAM_CHAT_ID")
)
evolution = EvolutionEngine()


class Orchestrator:
    def __init__(self):
        self.market = MarketResearchAgent("market")
        self.strategy = StrategyGeneratorAgent("strategy")
        self.risk = RiskManagerAgent("risk")
        self.execution = ExecutionAgent("execution")
        self.monitor = MonitoringAgent("monitor")

    def execute(self, task):
        print(f"\n🧠 TASK: {task}\n")

        with ThreadPoolExecutor(max_workers=3) as executor:

            # 🔹 LIVE DATA
            live_data = data_engine.load_live_data("BTCUSDT")

            market_future = executor.submit(self.market.run, live_data)
            market_data = market_future.result()

            strategies = strategy_engine.generate(market_data)

            best_strategy = competition_engine.evolve_and_select(
                strategies,
                memory.get_all(),
                evolution_engine,
                market_data
            )

            print(f"🧬 Selected Strategy: {best_strategy['name']}")

          
        
        # 🔹 DECISION ENGINE (FIXED POSITION)
        
        # 🔹 ASSETS
        assets = [
            {"symbol": "BTCUSDT", "type": "crypto"},
            {"symbol": "NSE:RELIANCE-EQ", "type": "stock"}
        ]

        for asset in assets:

            symbol = asset["symbol"]

            print(f"\n📊 Processing: {symbol}")

            live_data = data_engine.load_live_data(symbol)

            market_data = self.market.run(live_data)

            # 🧠 STEP 1 — Generate strategies
            strategies = strategy_engine.generate(market_data)

            # 🧬 STEP 2 — Evolution selection
            best_strategy = competition_engine.evolve_and_select(
                strategies,
                memory.get_all(),
                evolution_engine,
                market_data
            )

            print(f"🧬 Selected Strategy: {best_strategy['name']}")

            # 🤖 STEP 3 — Decision
            decision = decision_engine.decide(
                market_data,
                best_strategy,
                {"approved": True},
                memory.get_all()
            )

            price = data_engine.get_price(live_data)

            # 🛡 STEP 4 — Risk + Position sizing
            risk_eval = risk_control.evaluate(
                decision,
                memory.get_all(),
                price=price
            )

            if not risk_eval["allowed"]:
                print("⛔ Trade blocked")
                continue

            qty = risk_eval["qty"]

            # 📈 STEP 5 — Trailing SL
            prev_sl = memory.get_all()[-1].get("stop_loss") if memory.get_all() else None
            sl = trailing_engine.update(decision, price, prev_sl)

            # 🚨 STEP 6 — Exit logic
            if memory.get_all():
                last = memory.get_all()[-1]

                exit_triggered = exit_engine.check_exit(
                    last.get("decision"),
                    price,
                    last.get("stop_loss")
                )

                if exit_triggered:
                    print("🚨 STOP LOSS HIT → EXITING")
                    broker.place_order(
                        {"action": "SELL" if last["decision"]["action"] == "BUY" else "BUY"},
                        symbol=symbol,
                        qty=last.get("qty", 1)
                    )
                    continue

            # 📡 STEP 7 — Execute
            broker.place_order(decision, symbol=symbol, qty=qty, stop_loss=sl)

            print(f"💰 Qty: {qty} | 🛑 SL: {sl}")

            # 📊 STEP 8 — PnL (simulated + real fallback)
            capital = memory.get_last_capital()

            pnl_result = pnl_engine.update(
                capital,
                decision,
                price,
                qty
            )

            tradebook = broker.get_tradebook()
            real_pnl = pnl_engine.calculate_from_trades(tradebook)

            # 🤖 STEP 9 — RL update
            rl_engine.update_score(
                best_strategy["name"],
                real_pnl.get("pnl", 0),
                strategy_memory
            )

            # 💾 STEP 10 — Store
            result = {
                "symbol": symbol,
                "strategy_name": best_strategy.get("name"),
                "decision": decision,
                "qty": qty,
                "price": price,
                "stop_loss": sl,
                "pnl": real_pnl.get("pnl", 0),
                "capital": pnl_result.get("capital", capital)
            }

            memory.store(result)

            print("\n📊 FINAL OUTPUT:")
            print(result)

            telegram.send(f"🚀 {symbol} → {decision}")


# 🔁 LOOP ENGINE
if __name__ == "__main__":
    orchestrator = Orchestrator()
    loop = LoopEngine(orchestrator, interval=15)
    loop.start()