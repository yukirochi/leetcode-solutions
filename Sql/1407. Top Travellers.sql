-- Write your PostgreSQL query statement below
SELECT name, coalesce(max_distance, 0) as travelled_distance
FROM(
    SELECT MAX(a.name) as name, SUM(b.distance) as max_distance
    FROM Users a
    LEFT JOIN rides b
    ON a.id = b.user_id
    GROUP BY a.id
)
ORDER BY travelled_distance DESC, name
