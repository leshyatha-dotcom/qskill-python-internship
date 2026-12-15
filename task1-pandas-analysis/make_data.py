import seaborn as sns
df = sns.load_dataset("tips")
df.to_csv("tips.csv", index=False)
print("Saved tips.csv", df.shape)