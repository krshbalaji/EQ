import time
from memory_engine import MemoryEngine

memory = MemoryEngine()

while True:
    data = memory.get_all()

    print("\n📊 DASHBOARD")
    print("="*40)

    if not data:
        print("No trades yet...")
    else:
        last = data[-1]

        print(f"Symbol: {last.get('symbol')}")
        print(f"Strategy: {last.get('strategy_name')}")
        print(f"PnL: {last.get('pnl')}")
        print(f"Capital: {last.get('capital')}")

    time.sleep(5)

    if data and data[-1].get("symbol"):
        last = data[-1]

        print(f"Symbol: {last.get('symbol')}")
        print(f"Strategy: {last.get('strategy_name')}")
        print(f"PnL: {last.get('pnl')}")
        print(f"Capital: {last.get('capital')}")
    else:
        print("Waiting for valid trade data...")