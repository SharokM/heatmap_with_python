import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

with open("tips.csv", "r") as csvfile:
    tips = pd.read_csv(csvfile, delimiter=",")
    tips_pivoted = tips.pivot_table(values="tip", index=["size"], columns=["time"])
    fig = sns.heatmap(tips_pivoted, annot=True, fmt="g", cmap="coolwarm")

    fig.set_ylim(0,5)

    plt.ylabel("Size of the party")
    plt.xlabel("Time of the day")
    plt.title("Tips by size of the party and time of the day")
    plt.savefig("tips_heatmap.png")
    plt.show()