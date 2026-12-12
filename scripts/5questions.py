import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/msleep.csv")


#Q1 · What are the min, max, mean and median of your numeric columns?
print(df.describe())
print(df.median(numeric_only=True))


#Q2 · Which are the top 3 and bottom 3 rows by a numeric column?
print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total", ascending=False).head(3))   #TOP 3 mammals who sleep the longest
print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total").head(3))   #TOP 3 animals that sleep the least


#Q3 · How many rows per category, and the mean of a numeric column per category?
print(df["vore"].value_counts())
print(df.groupby("vore")["sleep_total"].mean())


#Q4 · How many rows meet a condition you choose? What % of all rows?
condition = df[df["sleep_total"]>=12].shape[0]   #mammals that sleep 12 hours ore more
total_rows = df.shape[0]   #total number of rows
percent = condition/total_rows*100   #calculating percentage
print(condition)
print(percent)


#Q5 · Are two numeric columns related?
sleep_cycle_na = df["sleep_cycle"].isna().sum()   #how many rows are missing values for sleep cycle duration
sleep_cycle_values = total_rows - sleep_cycle_na   #how many rows HAVE valuse for sleep cycle duration
print(sleep_cycle_values)

print(round(df["sleep_total"].corr(df["sleep_cycle"]),4))   #is there a correlation between sleep cycle duration and total sleep time?

fig, ax = plt.subplots()
ax.scatter(df["sleep_total"], df["sleep_cycle"])
ax.set_xlabel("Total sleep time, hr")
ax.set_ylabel("Sleep cycle duration, hr")
ax.set_title("Total sleep time to sleep cycle duration relationship")
plt.show()
fig.savefig("results/sleep_total_sleep_cycle_corr.png", dpi=150, bbox_inches="tight")