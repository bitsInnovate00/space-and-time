CREATE TABLE IF NOT EXISTS restaurant1(
name TEXT,
neighbourhood TEXT,
cuisine TEXT,
review REAL,
price TEXT,
health TEXT
);
INSERT INTO restaurant1(name,neighbourhood,cuisine,review,price,health) VALUES
('smith','brooklyn','steak',2.3,'$$$$','A'),
('jhons','midtown','korean',2.7,'$$$','B'),
('blake','queens','pizza',3.3,'$$','A'),
('clarke','downtown','chineese',2.9,'$$$$','A'),
('adams','chinatown','italian',2.0,'$','B');
SELECT * FROM restaurant1;
SELECT DISTINCT neighbourhood
FROM restaurant1;

SELECT DISTINCT cuisine
FROM restaurant1;

SELECT * FROM restaurant1 WHERE cuisine = 'italian'
AND price IN ('$$','$$$');

SELECT * FROM restaurant1 WHERE prize = '$$$';

SELECT * FROM restaurant1 WHERE name LIKE '%candy%';

SELECT * FROM restaurant1 WHERE neighbourhood IN ('midtown','downtown','chinatown')

SELECT * FROM restaurant1 WHERE health = '' OR health IS NULLL;

SELECT * FROM restaurant1 ORDER BY review DESC
LIMIT 4;