import pandas as pd
from friendly_message import open_file
df = open_file()

def explore():
    print("\n-----------------\nHere are first 5 rows of the table:\n")
    print(df.head())

    print(f"\n-----------------\nThere are {df.shape[0]} rows and {df.shape[1]} columns in the dataset.")

    print("-----------------\nHere is the list of all columns, their data types and numbers of missing values:")
    types = df.dtypes
    missing = df.isna().sum()
    print(pd.concat([types, missing], axis = 1, keys = ["type", "NaNs"]))

    print("\n-----------------\nHere are all unique diet types in the dataset:")
    print(df["vore"].unique())

    print("\n-----------------\nAnd here are all unique conservation types:")
    print(df["conservation"].unique())