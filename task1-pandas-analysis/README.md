# Task 1: Data Analysis with Pandas and Matplotlib

## Objective
Load a CSV file, perform basic data analysis with Pandas, and visualise the data with Matplotlib and Seaborn.

## Dataset
Restaurant tips dataset (244 rows, 7 columns): total_bill, tip, sex, smoker, day, time, size.

## Tools
Python, Pandas, Matplotlib, Seaborn

## How to run
pip install pandas matplotlib seaborn
py make_data.py
py analysis.py

## What the script does
- Loads the CSV and checks shape, data types and missing values
- Calculates the average of selected columns (total bill, tip)
- Groups the data by day and by gender
- Creates a bar chart, a scatter plot and a correlation heatmap

## Key Insights
- Total bill and tip are strongly positively correlated (0.68): bigger bills get bigger tips.
- Total bill and party size correlate at 0.60: larger groups spend more.
- Tip and party size correlate more weakly (0.49) than bill and tip.
- Sunday has the highest average tip (about 3.2 dollars) and Friday the lowest (about 2.7 dollars).
- Most bills fall between 10 and 25 dollars, with a few outliers near 50 dollars.

## Visualisations
![Bar chart](bar_chart.png)
![Scatter plot](scatter_plot.png)
![Heatmap](heatmap.png)