stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "NVDA": 500
}

portfolio = {}
total = 0

print("Stock Portfolio Tracker")

while True:
    stock = input("\nEnter stock (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        qty = int(input("Enter quantity: "))

        if stock in portfolio:
            portfolio[stock] += qty
            print("Updated.")
        else:
            portfolio[stock] = qty
    else:
        print("Not found.")

print("\nSummary:")

for stock, qty in portfolio.items():
    value = stocks[stock] * qty
    print(stock, "->", qty, "=", value)
    total += value

print("\nTotal:", total)

with open("portfolio.txt", "w") as f:
    f.write("Summary:\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock}: {qty}\n")
    f.write(f"\nTotal: {total}")

print("Saved to portfolio.txt")