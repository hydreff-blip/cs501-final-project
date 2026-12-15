import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from friendly_message import open_file
df = open_file()

#3.2. Scatter plot: brain weight-to-sleep relationship
brainwt_notnull = df[df["brainwt"].notnull()]
brainweight = brainwt_notnull["brainwt"].to_numpy()
sleep_tot = brainwt_notnull["sleep_total"].to_numpy()
print(brainweight)
log10_brainweight = np.log10(brainweight)
cor2 = np.corrcoef(sleep_tot, brainweight)
print(cor2)

fig, ax = plt.subplots()
ax.scatter(sleep_tot, log10_brainweight, color = "#FF46A2")
ax.set_xlabel("Total sleep time, hr")
ax.set_ylabel("Log-transformed brain weight")
ax.set_title("Relationship between brain weight and total sleep time")
plt.show()
fig.savefig("results/scatter_sleep_time_brainweight.png", dpi=150, bbox_inches="tight")