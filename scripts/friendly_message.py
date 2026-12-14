import pandas as pd

def open_file():
    try:
        file = pd.read_csv("data/msleep.csv")
        return file
    except FileNotFoundError:
        print(">>>>> Sorry, there is no such file in the folder. Please check if the file exists and if the path is correct.")