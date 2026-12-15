import pandas as pd
import matplotlib.pyplot as plt

from friendly_message import open_file
df = open_file()

def questions():
    #Q1 · What are the min, max, mean and median of your numeric columns?
    print ("-----------------\nQUESTION 1\nWhat are the min, max, mean and median of every numeric column?\n-----------------")
    print("Min, max, mean, SD and percentiles for numeric columns:")
    print(df.describe())
    print("\nMedians of every numeric columns:")
    print(df.median(numeric_only=True))


    #Q2 · Which are the top 3 and bottom 3 rows by a numeric column?
    print ("\n-----------------\nQUESTION 2\nWhich are the top 3 and bottom 3 rows by total sleep time?\n-----------------")
    print("Top 3 mammals who sleep the most:")
    print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total", ascending=False).head(3))
    print("\nTop 3 mammals who sleep the least:")
    print(df[["name", "genus", "sleep_total"]].sort_values("sleep_total").head(3))


    #Q3 · How many rows per category, and the mean of a numeric column per category?
    print ("\n-----------------\nQUESTION 3\nHow many rows per every diet type category are there?\nWhat is the mean total sleep for every diet type?\n-----------------")
    rows = df["vore"].value_counts(dropna=False)
    means = df.groupby("vore")["sleep_total"].mean()
    print("Rows and means per every diet type:")
    print(pd.concat([rows, means], axis = 1))


    #Q4 · How many rows meet a condition you choose? What % of all rows?
    print ("\n-----------------\nQUESTION 4\nHow many mammals sleep 12 hours or more?\nWhat is the percentage?\n-----------------")
    condition = df[df["sleep_total"]>=12].shape[0]   #mammals that sleep 12 hours ore more
    total_rows = df.shape[0]   #total number of rows
    percent = condition/total_rows*100   #calculating percentage
    print(f"Mammals that sleep 12 hours or more: {condition} species ({round(percent, 2)}% of all).")


    #Q5 · Are two numeric columns related?
    print ("\n-----------------\nQUESTION 4\nIs there a relationship between sleep cycle duration and total sleep time?\n-----------------")
    sleep_cycle_na = df["sleep_cycle"].isna().sum()   #how many rows are missing values for sleep cycle duration
    sleep_cycle_values = total_rows - sleep_cycle_na   #how many rows HAVE values for sleep cycle duration
    print(f"Rows that contain values for sleep cycle duration: {sleep_cycle_values} of {total_rows}.")

    corr_coeff = df["sleep_total"].corr(df["sleep_cycle"])   #is there a correlation between sleep cycle duration and total sleep time?
    print(f"Pearson correlation coefficient sleep cycle duration and total sleep time: {round(corr_coeff, 4)}.")

    fig, ax = plt.subplots()
    ax.scatter(df["sleep_total"], df["sleep_cycle"])
    ax.set_xlabel("Total sleep time, hr")
    ax.set_ylabel("Sleep cycle duration, hr")
    ax.set_title("Total sleep time to sleep cycle duration relationship")
    plt.show()
    fig.savefig("results/quest5_sleep_total_cycle.png", dpi=150, bbox_inches="tight")
    print("\n>>>>> Scatter plot for this relationship was saved as results/quest5_sleep_total_cycle.png\n")