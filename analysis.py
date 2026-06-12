import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
fear = pd.read_csv("data/fear_greed_index.csv")
trades = pd.read_csv("data/historical_data.csv")

print("Fear & Greed Dataset")
print(fear.head())

print("\nTrading Dataset")
print(trades.head())

# Convert dates
fear["date"] = pd.to_datetime(fear["date"])

if "Timestamp IST" in trades.columns:
    trades["Timestamp IST"] = pd.to_datetime(
        trades["Timestamp IST"],
        errors="coerce"
    )
    trades["date"] = trades["Timestamp IST"].dt.date

# Basic analysis
summary = (
    trades.groupby("Direction")["Closed PnL"]
    .mean()
    .sort_values()
)

print("\nAverage Closed PnL")
print(summary)

# Plot
summary.plot(kind="bar")

plt.title("Average Closed PnL by Direction")
plt.ylabel("Closed PnL")
plt.tight_layout()

plt.show()
