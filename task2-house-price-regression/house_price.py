import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

# 1. Load the dataset and explore it
data = fetch_california_housing(as_frame=True)
df = data.frame
df.to_csv("housing.csv", index=False)
print(df.head())
print(df.describe())

# 2. Handle missing data
print("Missing values:\n", df.isnull().sum())
df = df.dropna()

# 3. Features and target (price is in units of 100,000 dollars)
X = df.drop(columns=["MedHouseVal"])
y = df["MedHouseVal"]

# 4. Split into train/test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Normalise the inputs
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 6. Train linear regression
model = LinearRegression()
model.fit(X_train_scaled, y_train)

# 7. Evaluate
pred = model.predict(X_test_scaled)
print("\nMSE:", round(mean_squared_error(y_test, pred), 4))
print("MAE:", round(mean_absolute_error(y_test, pred), 4))
print("R2 score:", round(r2_score(y_test, pred), 4))

# 8. Which features matter most
coef = pd.Series(model.coef_, index=X.columns).sort_values()
print("\nFeature coefficients:\n", coef.round(3))

# 9. Charts
plt.scatter(y_test, pred, alpha=0.3, color="teal")
plt.plot([0, 5], [0, 5], color="red")
plt.xlabel("Actual price (x $100,000)")
plt.ylabel("Predicted price (x $100,000)")
plt.title("Actual vs Predicted House Prices")
plt.tight_layout()
plt.savefig("actual_vs_predicted.png")
plt.show()

coef.plot(kind="barh", color="steelblue")
plt.title("Feature Coefficients")
plt.tight_layout()
plt.savefig("feature_coefficients.png")
plt.show()