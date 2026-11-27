-- Query 1: daily active users, one row per day
SELECT date(login_timestamp, 'unixepoch') AS day,
       COUNT(DISTINCT user_id) AS daily_active_users
FROM login_history
GROUP BY day
ORDER BY day;

-- Query 2: average daily active users before vs after the 2018-06-02 release
SELECT CASE WHEN day < '2018-06-02' THEN 'before' ELSE 'after' END AS period,
       ROUND(AVG(dau), 2) AS avg_daily_active_users
FROM (
  SELECT date(login_timestamp, 'unixepoch') AS day,
         COUNT(DISTINCT user_id) AS dau
  FROM login_history
  GROUP BY day
)
GROUP BY period;

-- Query 3: status changes per card per day
SELECT cardID,
       date(timestamp, 'unixepoch') AS day,
       COUNT(*) AS status_changes
FROM card_change_history
WHERE oldStatus IS NOT NULL AND newStatus != oldStatus
GROUP BY cardID, day
ORDER BY day, cardID;

