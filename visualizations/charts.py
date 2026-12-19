
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "cleaned_data.csv"
)

CHART_DIR = os.path.join(BASE_DIR, "visualizations", "charts")

os.makedirs(CHART_DIR, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

df["trending_date"] = pd.to_datetime(df["trending_date"])

sns.set_theme(style="whitegrid")


# CHART 1: Average views by category
video_category = (
    df.groupby(["video_id", "category_name"])["views"]
    .max()
    .reset_index()
)

category_views = (
    video_category.groupby("category_name")["views"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=category_views.values, y=category_views.index)
plt.title("Top 10 Categories by Average Video Views")
plt.xlabel("Average Views")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "category_views.png"))
plt.close()


# CHART 2: Views vs Likes
sample = df.sample(min(3000, len(df)), random_state=42)

plt.figure(figsize=(10, 6))
sns.scatterplot(data=sample, x="views", y="likes", alpha=0.5)
plt.title("Relationship Between Views and Likes")
plt.xlabel("Views")
plt.ylabel("Likes")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "views_vs_likes.png"))
plt.close()


# CHART 3: Number of trending videos by category
category_count = (
    df.groupby("category_name")["video_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=category_count.values, y=category_count.index)
plt.title("Top 10 Categories by Unique Trending Videos")
plt.xlabel("Number of Videos")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "category_distribution.png"))
plt.close()


# CHART 4: Views distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["views"], bins=50, kde=True)
plt.xscale("log")
plt.title("Distribution of YouTube Video Views (Log Scale)")
plt.xlabel("Views (Log Scale)")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "views_distribution.png"))
plt.close()


# CHART 5: Trending videos over time
daily_trending = (
    df.groupby(df["trending_date"].dt.date)["video_id"]
    .nunique()
)

plt.figure(figsize=(12, 6))
plt.plot(daily_trending.index.astype(str), daily_trending.values, marker="o")
plt.title("Unique Videos Trending Over Time")
plt.xlabel("Trending Date")
plt.ylabel("Number of Unique Videos")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "trending_over_time.png"))
plt.close()


# CHART 6: Top 10 channels by video views
# Use maximum observed views per video to avoid counting
# the same video's trending snapshots repeatedly.
channel_video_views = (
    df.groupby(["channel_title", "video_id"])["views"]
    .max()
    .reset_index()
)

top_channels = (
    channel_video_views.groupby("channel_title")["views"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_channels.values, y=top_channels.index)
plt.title("Top 10 Channels by Combined Video Views")
plt.xlabel("Combined Views")
plt.ylabel("Channel")
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, "top_channels.png"))
plt.close()


print("\n================================")
print("ALL VISUALIZATIONS CREATED!")
print("================================")
print("Total charts created: 6")
print("Chart location:", CHART_DIR)

for file in os.listdir(CHART_DIR):
    if file.endswith(".png"):
        print("Created:", file)
