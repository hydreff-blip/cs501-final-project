from explore import explore
from five_questions import questions
from plots import plots
from my_research import search
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("Hi! Welcome to my mammalian sleep exploration project! I'll give you an overview of the data from msleep dataset.")
while True:
    which_part = input("Which part of the project would you like to see?\n 1 - quick stats\n 2 - answers to 5 questions\n 3 - plots\n 4 - my own research\n (press Enter to exit)\n")
    if which_part == "1":
        explore()
    elif which_part == "2":
        questions()
    elif which_part == "3":
        plots()
    elif which_part == "4":
        search()
    else:
        print("Thanks for your attention! Have a nice day!\n")
        exit()
    more = input("(press Enter to return to the main menu)")