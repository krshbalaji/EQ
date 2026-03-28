import pandas as pd
import requests


class DataEngine:

    def load_csv(self, path):
        print(f"📂 Loading data from {path}")
        return pd.read_csv(path)

    def load_live_data(self, symbol="BTCUSDT"):

        # Crypto (Binance)
        if "USDT" in symbol:
            url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
            response = requests.get(url)
            data = response.json()

            return {
                "symbol": symbol,
                "price": float(data["price"])
            }

        # Stocks (fallback dummy)
        else:
            print(f"⚠️ No live API for {symbol}, using mock price")

            return {
                "symbol": symbol,
                "price": 2500  # dummy price
            }

    def get_price(self, live_data):
        try:
            return float(live_data["price"])
        except:
            return 100  # fallback        