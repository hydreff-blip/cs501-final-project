import pandas as pd
import matplotlib.pyplot as plt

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
      # how many rows lack conservation data?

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

   print("Discoveries:\n 1) There are no domesticated insectivores mentioned in the dataset.\n 2) The biggest part of both domesticated and least concern groups are herbivores.\n 3) Omnivores are the safest group of all represented, as they fall only into domesticated and LC categories.\n")

   # 3.2. Scatter plot: brain weight-to-sleep relationship
   #brainweight = df["brainwt"].to_numpy()
   #print(brainweight)
   #log10_brainweight = np.log10(brainweight)
   #cor2 = np.corrcoef(sleep_tot, brainweight)
   #print(cor2)

   #fig, ax = plt.subplots()
   #ax.scatter(df["sleep_total"], log10_brainweight, color = "#FF46A2")
   #ax.set_xlabel("Total sleep time, hr")
   #ax.set_ylabel("Log-transformed brain weight")
   #ax.set_title("Relationship between brain weight and total sleep time")
   #plt.show()
   #fig.savefig("results/scatter_sleep_time_brainweight.png", dpi=150, bbox_inches="tight")