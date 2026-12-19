
import pandas as pd
import json
import os

# Project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# File paths
DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "INvideos.csv")
CATEGORY_PATH = os.path.join(BASE_DIR, "data", "raw", "IN_category_id.json")

OUTPUT_DIR = os.path.join(BASE_DIR, "data", "processed")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "cleaned_data.csv")

# Create output folder
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("Loading YouTube dataset...")

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Original dataset shape:", df.shape)

# 1. Remove exact duplicate records
df.drop_duplicates(inplace=True)

print("After removing duplicates:", df.shape)

# 2. Handle missing values
df["description"] = df["description"].fillna("")

# 3. Convert date columns
df["trending_date"] = pd.to_datetime(
    df["trending_date"],
    format="%y.%d.%m",
    errors="coerce"
)

df["publish_time"] = pd.to_datetime(
    df["publish_time"],
    utc=True,
    errors="coerce"
)

# 4. Convert numeric columns
numeric_columns = [
    "views", "likes", "dislikes",
    "comment_count", "category_id"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records with missing essential values
df.dropna(
    subset=["video_id", "trending_date", "views",
            "likes", "dislikes", "comment_count", "category_id"],
    inplace=True
)

# 5. Remove invalid negative engagement counts
count_columns = ["views", "likes", "dislikes", "comment_count"]

df = df[(df[count_columns] >= 0).all(axis=1)]

# 6. Read category names from JSON
with open(CATEGORY_PATH, "r", encoding="utf-8") as file:
    category_data = json.load(file)

category_mapping = {}

for item in category_data["items"]:
    category_mapping[int(item["id"])] = item["snippet"]["title"]

df["category_name"] = df["category_id"].map(category_mapping)

df["category_name"] = df["category_name"].fillna("Unknown")

# 7. Encode category names into numeric labels
df["category_encoded"] = (
    df["category_name"].astype("category").cat.codes
)

# 8. Identify outliers using IQR
outlier_columns = ["views", "likes", "comment_count"]

for column in outlier_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    df[column + "_outlier"] = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

# 9. Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

# 10. Display final results
print("\n========== CLEANING COMPLETED ==========")

print("Final dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nOutlier counts:")
for column in outlier_columns:
    print(column, ":", df[column + "_outlier"].sum())

print("\nCategory names:")
print(df["category_name"].value_counts())

print("\nCleaned dataset saved at:")
print(OUTPUT_PATH)

print("\n========== SUCCESS ==========")
