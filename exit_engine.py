class ExitEngine:

    def check_exit(self, decision, price, stop_loss):
        print("🚨 Checking stop loss trigger...")

        if not stop_loss:
            return False

        if decision["action"] == "BUY" and price <= stop_loss:
            return True

        if decision["action"] == "SELL" and price >= stop_loss:
            return True

        return False