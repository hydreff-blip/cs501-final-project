import pandas as pd
df = pd.read_csv("data/msleep.csv")

#Q1 · What are the min, max, mean and median of your numeric columns?
#print(df.describe())

#Q2 · Which are the top 3 and bottom 3 rows by a numeric column?
#print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total").head(3))
#print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total", ascending=False).head(3))

#Q3 · How many rows per category, and the mean of a numeric column per category?
#print(df["vore"].value_counts())
#print(df.groupby("vore")["sleep_total"].mean())

#Q4 · How many rows meet a condition you choose? What % of all rows?
condition = df[df["sleep_total"]>=12].shape[0]
total_rows = df.shape[0]
percent = condition/total_rows*100
print(percent)