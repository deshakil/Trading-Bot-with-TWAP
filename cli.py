from bot import BasicBot
from config import API_KEY, API_SECRET
from logger import setup_logger
import time

MIN_NOTIONAL = 100  # Binance Futures minimum order value (USDT)


def main():
    setup_logger()
    bot = BasicBot(API_KEY, API_SECRET)

    print("\n=== Binance Futures Testnet Trading Bot ===")
    print("1. Market Order")
    print("2. Limit Order")
    print("3. Stop-Limit Order")
    print("4. TWAP Order (Bonus)")

    try:
        choice = input("Select option (1-4): ").strip()

        symbol = input("Enter symbol (e.g., BTCUSDT): ").upper().strip()
        side = input("Enter side (BUY / SELL): ").upper().strip()

        if side not in ["BUY", "SELL"]:
            print("❌ Invalid side. Use BUY or SELL.")
            return

        total_quantity = float(input("Enter total quantity: "))

        # Fetch mark price once
        mark_price = float(
            bot.client.futures_mark_price(symbol=symbol)["markPrice"]
        )

        # ---------------- MARKET ----------------
        if choice == "1":
            notional = mark_price * total_quantity
            if notional < MIN_NOTIONAL:
                print(f"❌ Order notional {notional:.2f} USDT < {MIN_NOTIONAL} USDT")
                return

            result = bot.place_market_order(symbol, side, total_quantity)
            time.sleep(1)
            print("\n📊 Position:")
            print(bot.get_position(symbol))

        # ---------------- LIMIT ----------------
        elif choice == "2":
            price = float(input("Enter limit price: "))
            notional = price * total_quantity

            if notional < MIN_NOTIONAL:
                print(f"❌ Order notional {notional:.2f} USDT < {MIN_NOTIONAL} USDT")
                return

            result = bot.place_limit_order(symbol, side, total_quantity, price)

        # ---------------- STOP-LIMIT ----------------
        elif choice == "3":
            stop_price = float(input("Enter stop price: "))
            limit_price = float(input("Enter limit price: "))
            notional = limit_price * total_quantity

            if notional < MIN_NOTIONAL:
                print(f"❌ Order notional {notional:.2f} USDT < {MIN_NOTIONAL} USDT")
                return

            result = bot.place_stop_limit_order(
                symbol, side, total_quantity, stop_price, limit_price
            )

        # ---------------- TWAP ----------------
        elif choice == "4":
            slices = int(input("Enter number of slices: "))
            interval = int(input("Enter interval (seconds): "))

            slice_qty = total_quantity / slices
            slice_notional = mark_price * slice_qty

            if slice_notional < MIN_NOTIONAL:
                print(
                    f"❌ TWAP slice notional {slice_notional:.2f} USDT < {MIN_NOTIONAL} USDT\n"
                    f"👉 Increase total quantity or reduce number of slices."
                )
                return

            print(
                f"\n🚀 Executing TWAP: {slices} slices | "
                f"{slice_qty:.6f} per order | "
                f"{interval}s interval"
            )

            result = bot.place_twap_order(
                symbol, side, total_quantity, slices, interval
            )

        else:
            print("❌ Invalid selection.")
            return

        print("\n✅ Order Result:")
        print(result)

    except ValueError:
        print("❌ Invalid numeric input.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    main()
