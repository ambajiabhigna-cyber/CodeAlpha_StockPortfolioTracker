
portfolio = []

def get_positive_int(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")

def get_positive_float(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Please enter a price greater than zero.")
        except ValueError:
            print("Please enter a valid price.")

def add_stock():
    print("\n--- ADD STOCK ---")

    name = input("Enter stock name: ").strip()

    if not name:
        print("Stock name cannot be empty.")
        return

    quantity = get_positive_int("Enter number of shares: ")
    purchase_price = get_positive_float("Enter purchase price: ")
    current_price = get_positive_float("Enter current price: ")

    investment = quantity * purchase_price
    current_value = quantity * current_price
    profit_loss = current_value - investment

    stock = {
        "name": name,
        "quantity": quantity,
        "investment": investment,
        "current_value": current_value,
        "profit_loss": profit_loss
    }

    portfolio.append(stock)
    print("Stock added successfully!")

def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    total_investment = 0
    total_current_value = 0

    print("\n========== PORTFOLIO REPORT ==========")

    for stock in portfolio:
        print("\nStock:", stock["name"])
        print("Quantity:", stock["quantity"])
        print("Investment: Rs.", round(stock["investment"], 2))
        print("Current Value: Rs.", round(stock["current_value"], 2))
        print("Profit/Loss: Rs.", round(stock["profit_loss"], 2))

        if stock["profit_loss"] > 0:
            print("Status: PROFIT")
        elif stock["profit_loss"] < 0:
            print("Status: LOSS")
        else:
            print("Status: NO PROFIT, NO LOSS")

        total_investment += stock["investment"]
        total_current_value += stock["current_value"]

    total_profit_loss = total_current_value - total_investment

    print("\n========== FINAL SUMMARY ==========")
    print("Total Investment: Rs.", round(total_investment, 2))
    print("Current Value: Rs.", round(total_current_value, 2))
    print("Total Profit/Loss: Rs.", round(total_profit_loss, 2))

    if total_profit_loss > 0:
        print("Overall Result: PROFIT")
    elif total_profit_loss < 0:
        print("Overall Result: LOSS")
    else:
        print("Overall Result: NO PROFIT, NO LOSS")

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_stock()
    elif choice == "2":
        view_portfolio()
    elif choice == "3":
        print("Thank you for using Stock Portfolio Tracker!")
        break
    else:
        print("Invalid choice. Please try again.")
