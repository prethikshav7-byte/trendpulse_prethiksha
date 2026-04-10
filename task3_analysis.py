import pandas as pd

# Load CSV
df = pd.read_csv("data/trends_cleaned.csv")

# 1. Count per category
category_counts = df["category"].value_counts()

# 2. Top 5 highest scored posts
top_posts = df.sort_values(by="score", ascending=False).head(5)

# 3. Average score per category
avg_score = df.groupby("category")["score"].mean()

print("\n📊 Category Counts:\n", category_counts)
print("\n🔥 Top 5 Posts:\n", top_posts[["title", "score"]])
print("\n📈 Avg Score per Category:\n", avg_score)