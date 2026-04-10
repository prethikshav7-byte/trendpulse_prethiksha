import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/trends_cleaned.csv")

# Category count plot
df["category"].value_counts().plot(kind="bar")
plt.title("Posts per Category")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()

# Score distribution
df["score"].plot(kind="hist", bins=20)
plt.title("Score Distribution")
plt.show()