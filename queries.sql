.headers on
.mode column

.print '--- 1. First 10 log entries ---'
-- Show the first 10 rows of the logs table.
SELECT * FROM logs LIMIT 10;

.print '--- 2. First 20 ERROR entries ---'
-- Show the first 20 rows whose level is ERROR
SELECT * FROM logs WHERE level = 'ERROR' LIMIT 20;

.print '--- 3. Logs per level ---'
-- Count how many log entries each level (INFO, WARNING, ERROR) has.
SELECT level, COUNT(*) FROM logs GROUP BY level;

.print '--- 4. ERRORs per service (descending) ---'
-- Count ERROR entries per service, from most to fewest.
SELECT service, COUNT(*) AS errors
FROM logs
WHERE level = 'ERROR'
GROUP BY service
ORDER BY errors DESC;

.print '--- 5. Top 3 most frequent ERROR messages ---'
-- Group ERROR entries by message and keep the 3 most frequent ones.
SELECT message, COUNT(*) AS freq
FROM logs
WHERE level = 'ERROR'
GROUP BY message
ORDER BY freq DESC
LIMIT 3;

.print '--- 6. Services with more than 840 ERRORs ---'
-- HAVING filters groups after GROUP BY (WHERE filters rows before it).
SELECT service, COUNT(*) AS errors
FROM logs
WHERE level = 'ERROR'
GROUP BY service
HAVING COUNT(*) > 840
ORDER BY errors DESC;

.print '--- 7. ERRORs per hour of the day ---'
-- Extract the hour from the timestamp and count ERRORs for each hour.
SELECT strftime('%H', timestamp) AS hour, COUNT(*) AS errors
FROM logs
WHERE level = 'ERROR'
GROUP BY hour
ORDER BY hour;

.print '--- 8. Hour with the most ERRORs ---'
-- Same as 7, sorted by count; LIMIT 1 keeps only the top hour.
SELECT strftime('%H', timestamp) AS hour, COUNT(*) AS errors
FROM logs
WHERE level = 'ERROR'
GROUP BY hour
ORDER BY errors DESC
LIMIT 1;

.print '--- 9. ERROR percentage per service ---'
-- SUM(CASE ...) counts the ERROR rows inside each group.
-- 100.0 forces decimal division instead of integer division.
SELECT service,
       COUNT(*) AS total,
       SUM(CASE WHEN level = 'ERROR' THEN 1 ELSE 0 END) AS errors,
       ROUND(100.0 * SUM(CASE WHEN level = 'ERROR' THEN 1 ELSE 0 END) / COUNT(*), 2) AS error_pct
FROM logs
GROUP BY service;

.print '--- 10. ERRORs per team (JOIN) ---'
-- Lookup table: which team owns each service.
DROP TABLE IF EXISTS owners;
CREATE TABLE owners (service TEXT, team TEXT);
INSERT INTO owners (service, team)
VALUES ('auth', 'platform'), ('api', 'platform'), ('payments', 'billing');

-- JOIN attaches the team to every log row, so we can group by team.
SELECT owners.team, COUNT(*) AS errors
FROM logs
JOIN owners ON logs.service = owners.service
WHERE logs.level = 'ERROR'
GROUP BY owners.team
ORDER BY errors DESC;

.print '--- 11. Query plan WITHOUT an index ---'
-- Drop the index first so this plan is the same on every run.
-- Expected: SCAN logs (reads the whole table).
DROP INDEX IF EXISTS idx_logs_level;
EXPLAIN QUERY PLAN SELECT * FROM logs WHERE level = 'ERROR';

.print '--- 12. Query plan WITH an index ---'
-- Create an index on level and check the plan again.
-- Expected: SEARCH logs USING INDEX idx_logs_level.
CREATE INDEX IF NOT EXISTS idx_logs_level ON logs(level);
EXPLAIN QUERY PLAN SELECT * FROM logs WHERE level = 'ERROR';