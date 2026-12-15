import pandas as pd

def open_file():
    try:
        file = pd.read_csv("data/msleep.csv")
        return file
    except FileNotFoundError:
        print("\n>>>>> The dataset seems to be missing from the 'data' folder. Please make sure that the file exists and the path is correct.\n")
        exit()