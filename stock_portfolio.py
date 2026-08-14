# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 185
}

total_investment = 0

print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            price = stock_prices[stock]
            investment = price * quantity

            total_investment += investment

            print("Stock Price :", price)
            print("Investment  :", investment)

        except ValueError:
            print("Please enter a valid quantity.")

    else:
        print("Stock not found.")

print("\n===================================")
print("Total Investment =", total_investment)
print("===================================")

# Save result
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("======================\n")
    file.write(f"Total Investment: ${total_investment}\n")

print("Portfolio saved to portfolio.txt")