import os
from fyers_apiv3.fyersModel import FyersModel


class BrokerEngine:

    def __init__(self):
        self.client_id = os.getenv("FYERS_APP_ID")
        self.token = os.getenv("FYERS_ACCESS_TOKEN")

        self.fyers = FyersModel(
            client_id=self.client_id,
            token=self.token,
            log_path="./logs"
        )

    def is_authenticated(self):
        try:
            profile = self.fyers.get_profile()
            return profile.get("s") == "ok"
        except:
            return False

            
    def place_order(self, decision, symbol="NSE:RELIANCE-EQ", qty=1, stop_loss=None):
              
        if not self.is_authenticated():
            print("❌ Broker not authenticated → Skipping execution")
            return  # ✅ correct
            
        print("📡 Sending order to FYERS...")

        if decision["action"] == "BUY":
            side = 1
        elif decision["action"] == "SELL":
            side = -1
        else:
            print("⏸ HOLD → No order placed")
            return

        data = {
            "symbol": symbol,
            "qty": qty,
            "type": 2,  # market
            "side": side,
            "productType": "INTRADAY",
            "limitPrice": 0,
            "stopPrice": stop_loss if stop_loss else 0,
            "validity": "DAY"
        }

        response = self.fyers.place_order(data)
        print("✅ Order Response:", response)

    def get_tradebook(self):
        try:
            trades = self.fyers.tradebook()
            return trades
        except Exception as e:
            print("❌ Tradebook error:", e)
            return None    