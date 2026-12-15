# Task 2: House Price Prediction (Linear Regression)

## Objective
Predict house prices from features such as income, house age, rooms and location using linear regression.

## Dataset
California Housing dataset (scikit-learn), about 20,640 rows, 8 features. Target: median house value in units of 100,000 dollars.

## Tools
Python, Pandas, Scikit-learn, Matplotlib

## Steps
1. Loaded the dataset and explored distributions
2. Checked for missing values
3. Split into 80% train and 20% test
4. Normalised inputs with StandardScaler
5. Trained a Linear Regression model
6. Evaluated with MSE, MAE and R2

## Results
- MSE: (fill in)
- MAE: (fill in)
- R2 score: (fill in)

## Key Insights
- Median income has the strongest positive effect on price (coefficient 0.854).
- Latitude and Longitude have the strongest negative coefficients, so location matters a lot.
- Bedrooms and house age have small positive effects, and population has almost none.
- Prices are capped at 500,000 dollars in the data, so the model underpredicts expensive houses.
- A more flexible model such as a random forest would likely perform better.

## How to run
pip install pandas matplotlib scikit-learn
py house_price.py

## Visualisations
![Actual vs predicted](actual_vs_predicted.png)
![Feature coefficients](feature_coefficients.png)