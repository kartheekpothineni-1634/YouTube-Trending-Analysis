
-- 1. Top categories by average video views
SELECT category_name, ROUND(AVG(video_views), 0) AS average_views
FROM (
    SELECT category_name, video_id, MAX(views) AS video_views
    FROM youtube_videos
    GROUP BY category_name, video_id
)
GROUP BY category_name
ORDER BY average_views DESC
LIMIT 10;


-- 2. Top 10 most viewed videos
SELECT video_id, title, channel_title, MAX(views) AS total_views
FROM youtube_videos
GROUP BY video_id, title, channel_title
ORDER BY total_views DESC
LIMIT 10;


-- 3. Top channels by combined views
SELECT channel_title, SUM(video_views) AS combined_views
FROM (
    SELECT channel_title, video_id, MAX(views) AS video_views
    FROM youtube_videos
    GROUP BY channel_title, video_id
)
GROUP BY channel_title
ORDER BY combined_views DESC
LIMIT 10;


-- 4. Average likes and comments by category
SELECT category_name,
       ROUND(AVG(likes), 0) AS average_likes,
       ROUND(AVG(comment_count), 0) AS average_comments
FROM youtube_videos
GROUP BY category_name
ORDER BY average_likes DESC;


-- 5. Trending records by date
SELECT DATE(trending_date) AS trending_day,
       COUNT(*) AS trending_records
FROM youtube_videos
GROUP BY DATE(trending_date)
ORDER BY trending_day;
