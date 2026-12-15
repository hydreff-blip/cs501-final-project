import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from friendly_message import open_file
df = open_file()

def plots():
    # 1. Histogram 
    fig, ax = plt.subplots()
    ax.hist(df["sleep_total"], bins=8, color = "#0047AC", edgecolor="black")
    ax.set_xlabel("Total sleep time, hr")
    ax.set_ylabel("Number of genera")
    ax.set_title("Sleep time distribution")
    plt.show()
    fig.savefig("results/hist_sleep_time.png", dpi=150, bbox_inches="tight")

    # 2. Bar chart
    mean_total_sleep = df.groupby("vore")["sleep_total"].mean()
    fig, ax = plt.subplots()
    ax.bar(mean_total_sleep.index, mean_total_sleep.values, color = "#0B6623")
    ax.set_xlabel("Group by feeding behaviour")
    ax.set_ylabel("Mean total sleep time, hr")
    ax.set_title("Mean sleep time per diet type")
    plt.show()
    fig.savefig("results/barplot_sleep_time_vore.png", dpi=150, bbox_inches="tight")

    # 3.1. Scatter plot: body weight-to-sleep relationship
    sleep_tot = df["sleep_total"].to_numpy()
    bodyweight = df["bodywt"].to_numpy()
    log10_bodyweight = np.log10(bodyweight)
    cor = np.corrcoef(sleep_tot, log10_bodyweight)
    print(f"Pearson correlation coefficient = {round(cor[0][1], 4)}")

    fig, ax = plt.subplots()
    ax.scatter(df["sleep_total"], log10_bodyweight, color = "#FF46A2")
    ax.set_xlabel("Total sleep time, hr")
    ax.set_ylabel("Log-transformed body weight")
    ax.set_title("Relationship between bodyweight and total sleep time")
    plt.show()
    fig.savefig("results/scatter_sleep_time_bodyweight.png", dpi=150, bbox_inches="tight")