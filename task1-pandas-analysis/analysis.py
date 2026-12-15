import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the CSV
df = pd.read_csv("tips.csv")
print(df.head())
print(df.info())
print(df.describe())
print("Missing values:\n", df.isnull().sum())

# 2. Basic analysis
print("\nAverage total bill:", round(df["total_bill"].mean(), 2))
print("Average tip:", round(df["tip"].mean(), 2))
print("\nAverage tip by day:\n", df.groupby("day", observed=True)["tip"].mean().round(2))
print("\nAverage bill by gender:\n", df.groupby("sex", observed=True)["total_bill"].mean().round(2))

# 3. Bar chart
df.groupby("day", observed=True)["tip"].mean().plot(kind="bar", color="steelblue")
plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip ($)")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# 4. Scatter plot
plt.scatter(df["total_bill"], df["tip"], alpha=0.6, color="darkorange")
plt.title("Total Bill vs Tip")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.show()

# 5. Heatmap
corr = df.select_dtypes("number").corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("heatmap.png")
plt.show()

print("\nCorrelation:\n", corr.round(2))