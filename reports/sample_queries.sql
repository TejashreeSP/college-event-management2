-- Total registrations per event
SELECT e.id, e.title, e.type, COUNT(r.id) AS registrations
FROM events e
LEFT JOIN registrations r ON r.event_id = e.id
GROUP BY e.id
ORDER BY registrations DESC;

-- Attendance percentage per event
SELECT
  e.id,
  e.title,
  CAST(100.0 * SUM(CASE WHEN a.present THEN 1 ELSE 0 END) / NULLIF(COUNT(r.id), 0) AS NUMERIC(10,2)) AS attendance_pct
FROM events e
LEFT JOIN registrations r ON r.event_id = e.id
LEFT JOIN attendance a ON a.event_id = e.id AND a.student_id = r.student_id
GROUP BY e.id
ORDER BY attendance_pct DESC;

-- Average feedback score per event
SELECT e.id, e.title, AVG(f.rating) AS avg_rating
FROM events e
LEFT JOIN feedback f ON f.event_id = e.id
GROUP BY e.id
ORDER BY avg_rating DESC;

-- Student participation report
SELECT s.id AS student_id, s.name, COUNT(a.id) AS attended_events
FROM students s
LEFT JOIN attendance a ON a.student_id = s.id AND a.present = 1
GROUP BY s.id
ORDER BY attended_events DESC;

-- Top 3 most active students
SELECT s.id, s.name, COUNT(a.id) AS attended
FROM students s
JOIN attendance a ON a.student_id = s.id AND a.present = 1
GROUP BY s.id
ORDER BY attended DESC
LIMIT 3;
