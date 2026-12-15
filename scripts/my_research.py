import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from friendly_message import open_file
df = open_file()

def search():
   # 1. How many carnivores, herbivores, omnivores and insectivores are in each conservation category?

   print ("\n-----------------\nQUESTION 1\nHow many animals of each diet type fall into each conservation category?\n-----------------")
   categs = df["conservation"].unique()
   print(f"List of all conservation categories: \n{categs}")

   #There are 6 conservation categories in the dataset: Domesticated, Least Concern (LC), Conservation Dependent (CD), Near Threatened (NT), Vulnerable (VU), Endangered (EN).

   total_rows = df.shape[0]   #total number of rows
   no_data = df["conservation"].isna().sum()
   print(f"\nRows that lack conservation data: {no_data} of {total_rows}.\n")

   subcat = df.groupby("conservation")["vore"].value_counts()   #table with subcategories
   print("Table with subcategories:")
   print(subcat)
   #OR
   cont = pd.crosstab(df.conservation, df.vore)   #contingency table
   print("\nContingency table:")
   print(cont)
   cont.to_csv("results/diet_types_conservation.csv", index = False)

   fig, ax = plt.subplots()
   ax.grouped_bar(cont, labels = cont.columns, colors = ["#00A5E3", "#8DD7BF", "#FF5768", "#FFBF65"])
   ax.legend()
   ax.set_ylabel('Number of genera')
   ax.set_title('Distribution of diet types in conservation categories')
   plt.show()
   fig.savefig("results/diet_types_conservation.png", dpi=150, bbox_inches="tight")
   print("\n>>>>> Bar plot and contingency table were saved as results/diet_types_conservation.png and results/diet_types_conservation.csv respectively\n")

   print("Discoveries:\n 1) There are no domesticated insectivores mentioned in the dataset.\n 2) The biggest part of both domesticated and least concern groups are herbivores.\n 3) Omnivores are the safest group of all represented, as they fall only into domesticated and LC categories.")


   # 2. Correlation between brain weight and total sleep time
   print ("\n-----------------\nQUESTION 2\nIs there a relationship between brain weight and total sleep time?\n-----------------")
   
   brainwt_notnull = df[df["brainwt"].notnull()]   #there is a lot of NaN values in the brainwt column, so we need to filter them out to perform correlation analysis
   brainweight = brainwt_notnull["brainwt"].to_numpy()
   sleep_tot = brainwt_notnull["sleep_total"].to_numpy()
   log10_brainweight = np.log10(brainweight)
   cor = np.corrcoef(sleep_tot, brainweight)
   print(f"Pearson correlation coefficient = {round(cor[0][1], 4)}")
   brainwt_notnull.to_csv("results/scatter_sleep_time_brainweight.csv", index = False)


   fig, ax = plt.subplots()
   ax.scatter(sleep_tot, log10_brainweight, color = "#FF46A2")
   ax.set_xlabel("Total sleep time, hr")
   ax.set_ylabel("Log-transformed brain weight")
   ax.set_title("Relationship between brain weight and total sleep time")
   plt.show()
   fig.savefig("results/scatter_sleep_time_brainweight.png", dpi=150, bbox_inches="tight")
   print("\n>>>>> Bar plot and filtered table were saved as results/scatter_sleep_time_brainweight.png and results/scatter_sleep_time_brainweight.csv respectively\n")

   print("\nDiscoveries:\n 1) Brain weight, same as body weight, has mild negative correlation with total sleep time.\n 2) Still, this question requires further statistical research. Pearson coefficient is good at capturing linear relationship, so we might have missed a monotonic, but non-linear one.\n 3) The best way to proceed, in my opinion, is to run a regression analysis with body and brain weight as predictors (probably the best would be to use GLM to search for non-linear association).\n")
   