import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/Social_Media_Reach_Analysis_Dataset.csv")

plt.figure(figsize=(8,5))

plt.scatter(df["Reach"], df["Likes"])

plt.title("Reach vs Likes")

plt.xlabel("Reach")

plt.ylabel("Likes")

plt.tight_layout()

plt.savefig("images/reach_vs_likes.png")

plt.close()

print("reach_vs_likes.png saved!")