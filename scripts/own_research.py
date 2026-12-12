import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/msleep.csv")

# 1. How many carnivores, herbivores, omnivores and insectivores are in each conservation category?

print(df["conservation"].unique())   # how many conservation categories are there?

#There are 6 conservation categories in the dataset: Domesticated, Least Concern (LC), Conservation Dependent (CD), Near Threatened (NT), Vulnerable (VU), Endangered (EN).

print(df["conservation"].isna().sum())   # how many rows lack conservation data?

subcat = df.groupby("conservation")["vore"].value_counts()   #table with subcategories
print(subcat)
#OR
cont = pd.crosstab(df.conservation, df.vore)   #contingency table
print(cont)

fig, ax = plt.subplots()
ax.grouped_bar(cont, labels = cont.columns, colors = ["#00A5E3", "#8DD7BF", "#FF5768", "#FFBF65"])
ax.legend()
ax.set_ylabel('Number of genera')
ax.set_title('Distribution of diet types in conservation categories')
plt.show()
fig.savefig("results/diet_types_conservation.png", dpi=150, bbox_inches="tight")

# Discoveries: 
# 1) There are no domesticated insectivores mentioned in the dataset. 
# 2) The biggest part of both domesticated and least concern groups are herbivores.
# 3) Omnivores are the safest group of all represented, as they fall only into domesticated and LC categories.