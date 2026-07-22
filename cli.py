from Trading_bot.orders import (
    place_order,
    get_order,
    cancel_order,
    get_open_orders,
    get_position_information,
)

from Trading_bot.vaildators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def main():
    while True:
        print("\n" + "=" * 50)
        print("      BINANCE FUTURES TRADING BOT")
        print("=" * 50)
        print("1. Place Order")
        print("2. View Open Orders")
        print("3. View Positions")
        print("4. Get Order Details")
        print("5. Cancel Order")
        print("6. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                symbol = validate_symbol(
                    input("Enter Symbol (e.g. BTCUSDT): ")
                )

                side = validate_side(
                    input("Enter Side (BUY/SELL): ")
                )

                order_type = validate_order_type(
                    input("Enter Order Type (MARKET/LIMIT): ")
                )

                quantity = validate_quantity(
                    input("Enter Quantity: ")
                )

                price = None

                if order_type == "LIMIT":
                    price = validate_price(
                        input("Enter Price: ")
                    )

                print("\n" + "=" * 50)
                print("ORDER REQUEST SUMMARY")
                print("=" * 50)
                print(f"Symbol      : {symbol}")
                print(f"Side        : {side}")
                print(f"Order Type  : {order_type}")
                print(f"Quantity    : {quantity}")

                if order_type == "LIMIT":
                    print(f"Price       : {price}")

                order = place_order(
                    symbol=symbol,
                    side=side,
                    order_type=order_type,
                    quantity=quantity,
                    price=price,
                )

                print("\n" + "=" * 50)
                print("ORDER PLACED SUCCESSFULLY")
                print("=" * 50)
                print(f"Order ID      : {order.get('orderId')}")
                print(f"Status        : {order.get('status')}")
                print(f"Executed Qty  : {order.get('executedQty')}")
                print(f"Average Price : {order.get('avgPrice', 'N/A')}")
                print("=" * 50)

            elif choice == "2":
                symbol = input(
                    "Enter Symbol (Leave blank for all): "
                ).strip()

                orders = get_open_orders(symbol if symbol else None)

                if not orders:
                    print("\nNo Open Orders Found.")
                else:
                    print("\n" + "=" * 50)
                    print("OPEN ORDERS")
                    print("=" * 50)

                    for order in orders:
                        print(f"Order ID : {order['orderId']}")
                        print(f"Symbol   : {order['symbol']}")
                        print(f"Side     : {order['side']}")
                        print(f"Type     : {order['type']}")
                        print(f"Status   : {order['status']}")
                        print("-" * 50)

            elif choice == "3":
                symbol = input(
                    "Enter Symbol (Leave blank for all): "
                ).strip()

                positions = get_position_information(
                    symbol if symbol else None
                )

                active = False

                for position in positions:
                    if float(position["positionAmt"]) != 0:
                        active = True

                        print("\n" + "=" * 50)
                        print("POSITION")
                        print("=" * 50)
                        print(f"Symbol          : {position['symbol']}")
                        print(f"Position Amount : {position['positionAmt']}")
                        print(f"Entry Price     : {position['entryPrice']}")
                        print(f"Unrealized PnL  : {position['unRealizedProfit']}")

                if not active:
                    print("\nNo Active Positions.")

            elif choice == "4":
                symbol = validate_symbol(
                    input("Enter Symbol: ")
                )

                order_id = input("Enter Order ID: ").strip()

                order = get_order(symbol, order_id)

                print("\n" + "=" * 50)
                print("ORDER DETAILS")
                print("=" * 50)
                print(f"Order ID      : {order['orderId']}")
                print(f"Symbol        : {order['symbol']}")
                print(f"Side          : {order['side']}")
                print(f"Type          : {order['type']}")
                print(f"Status        : {order['status']}")
                print(f"Executed Qty  : {order['executedQty']}")
                print(f"Average Price : {order.get('avgPrice', 'N/A')}")

            elif choice == "5":
                symbol = validate_symbol(
                    input("Enter Symbol: ")
                )

                order_id = input("Enter Order ID: ").strip()

                order = cancel_order(symbol, order_id)

                print("\n" + "=" * 50)
                print("ORDER CANCELLED")
                print("=" * 50)
                print(f"Order ID : {order['orderId']}")
                print(f"Status   : {order['status']}")

            elif choice == "6":
                print("\nThank you for using Binance Futures Trading Bot.")
                break

            else:
                print("\nInvalid choice. Please select a valid option.")

        except Exception as e:
            print("\n" + "=" * 50)
            print("OPERATION FAILED")
            print("=" * 50)
            print(f"Reason : {e}")
            print("=" * 50)


if __name__ == "__main__":
    main()