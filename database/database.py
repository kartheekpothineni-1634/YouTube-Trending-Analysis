
import pandas as pd
import sqlite3
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSV_PATH = os.path.join(
    BASE_DIR, "data", "processed", "cleaned_data.csv"
)

DB_PATH = os.path.join(BASE_DIR, "database", "youtube.db")

# Load cleaned dataset
df = pd.read_csv(CSV_PATH)

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# Store dataset in database
df.to_sql(
    "youtube_videos",
    connection,
    if_exists="replace",
    index=False
)

print("Dataset successfully stored in SQLite!")

# Create indexes for faster queries
connection.execute(
    "CREATE INDEX IF NOT EXISTS idx_category "
    "ON youtube_videos(category_name)"
)

connection.execute(
    "CREATE INDEX IF NOT EXISTS idx_video "
    "ON youtube_videos(video_id)"
)

# SQL QUERY 1: Top 10 categories by average video views
query1 = """
SELECT category_name,
       ROUND(AVG(video_views), 0) AS average_views
FROM (
    SELECT category_name,
           video_id,
           MAX(views) AS video_views
    FROM youtube_videos
    GROUP BY category_name, video_id
)
GROUP BY category_name
ORDER BY average_views DESC
LIMIT 10;
"""

# SQL QUERY 2: Top 10 videos by views
query2 = """
SELECT video_id,
       title,
       channel_title,
       MAX(views) AS total_views
FROM youtube_videos
GROUP BY video_id, title, channel_title
ORDER BY total_views DESC
LIMIT 10;
"""

# SQL QUERY 3: Top 10 channels by combined video views
query3 = """
SELECT channel_title,
       SUM(video_views) AS combined_views
FROM (
    SELECT channel_title,
           video_id,
           MAX(views) AS video_views
    FROM youtube_videos
    GROUP BY channel_title, video_id
)
GROUP BY channel_title
ORDER BY combined_views DESC
LIMIT 10;
"""

# SQL QUERY 4: Average likes and comments by category
query4 = """
SELECT category_name,
       ROUND(AVG(likes), 0) AS average_likes,
       ROUND(AVG(comment_count), 0) AS average_comments
FROM youtube_videos
GROUP BY category_name
ORDER BY average_likes DESC;
"""

# SQL QUERY 5: Number of trending records by date
query5 = """
SELECT DATE(trending_date) AS trending_day,
       COUNT(*) AS trending_records
FROM youtube_videos
GROUP BY DATE(trending_date)
ORDER BY trending_day;
"""

queries = [
    ("QUERY 1: Top Categories by Average Views", query1),
    ("QUERY 2: Top 10 Most Viewed Videos", query2),
    ("QUERY 3: Top 10 Channels by Combined Views", query3),
    ("QUERY 4: Average Likes and Comments by Category", query4),
    ("QUERY 5: Trending Records by Date", query5)
]

# Execute all queries
for title, query in queries:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))

# Close database
connection.close()

print("\n================================")
print("DATABASE AND SQL QUERIES COMPLETED!")
print("================================")
print("Database saved at:", DB_PATH)

