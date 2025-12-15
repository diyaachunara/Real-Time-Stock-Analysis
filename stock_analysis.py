import yfinance as yf

stock = yf.Ticker("AAPL")   # Apple stock
data = stock.history(period="1y")

print(data.head())


import matplotlib.pyplot as plt

plt.plot(data.index, data["Close"])
plt.title("Apple Stock Price Trend")
plt.xlabel("Date")
plt.ylabel("Price")
plt.show()

data["MA_20"] = data["Close"].rolling(window=20).mean()
data["MA_50"] = data["Close"].rolling(window=50).mean()

plt.plot(data["Close"], label="Close Price")
plt.plot(data["MA_20"], label="20 Day MA")
plt.plot(data["MA_50"], label="50 Day MA")
plt.legend()
plt.show()

data["Daily Return"] = data["Close"].pct_change()
volatility = data["Daily Return"].std()

print("Volatility:", volatility)

stocks = ["AAPL", "GOOGL", "MSFT"]

for s in stocks:
    data = yf.Ticker(s).history(period="1y")
    plt.plot(data["Close"], label=s)

plt.legend()
plt.title("Stock Price Comparison")
plt.show()


