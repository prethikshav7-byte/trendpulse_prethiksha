import json
import csv
import os

# Load JSON file
file_path = "data/trends_20260407.json"  # your file name

with open(file_path, "r") as file:
    data = json.load(file)

cleaned_data = []
seen_ids = set()

for item in data:
    # Skip invalid data
    if not item.get("title") or item.get("score") is None:
        continue

    post_id = item.get("post_id")

    # Remove duplicates
    if post_id in seen_ids:
        continue
    seen_ids.add(post_id)

    cleaned_item = {
        "post_id": post_id,
        "title": item.get("title"),
        "category": item.get("category"),
        "score": item.get("score"),
        "num_comments": item.get("num_comments") or 0,
        "author": item.get("author") or "unknown",
        "collected_at": item.get("collected_at")
    }

    cleaned_data.append(cleaned_item)

# Save CSV
os.makedirs("data", exist_ok=True)

csv_file = "data/trends_cleaned.csv"

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=cleaned_data[0].keys())
    writer.writeheader()
    writer.writerows(cleaned_data)

print(f"✅ Cleaned {len(cleaned_data)} records and saved to {csv_file}")