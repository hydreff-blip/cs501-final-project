import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/msleep.csv")

# 1. Histogram 
#fig, ax = plt.subplots()
#ax.hist(df["sleep_total"], bins=8, color = "#0047AC", edgecolor="black")
#ax.set_xlabel("Total sleep time, hr")
#ax.set_ylabel("Number of genera")
#ax.set_title("Sleep time distribution")
#plt.show()
#fig.savefig("results/sleep_time_hist.png", dpi=150, bbox_inches="tight")

# 2. Bar chart
#mean_total_sleep = df.groupby("vore")["sleep_total"].mean()
#fig, ax = plt.subplots()
#ax.bar(mean_total_sleep.index, mean_total_sleep.values, color = "#0B6623")
#ax.set_xlabel("Group by feeding behaviour")
#ax.set_ylabel("Mean total sleep time, hr")
#ax.set_title("Mean sleep time per diet type")
#plt.show()
#fig.savefig("results/sleep_time_vore_bar.png", dpi=150, bbox_inches="tight")

# 3. Scatter plot
#print(df["bodywt"].corr(df["sleep_total"]))
sleep_weight = df["sleep_total"].to_numpy()
bodyweight = df["bodywt"].to_numpy()
log10_bodyweight = np.log10(bodyweight)
cor1 = np.corrcoef(sleep_weight, bodyweight)
cor2 = np.corrcoef(sleep_weight, log10_bodyweight)
print(cor1)
print(cor2)
#print(df["sleep_total"].corr(log10_bodyweight))
#fig, ax = plt.subplots()
#ax.scatter(df["sleep_total"], log10_bodyweight, color = "#0B6623")
#ax.set_xlabel("Total sleep time, hr")
#ax.set_ylabel("Log-transformed body weight")
#ax.set_title("Relationship between bodyweight and total sleep time")
#plt.show()
#fig.savefig("results/sleep_time_vore_bar.png", dpi=150, bbox_inches="tight")