-- 1. How many people reported depression?
SELECT COUNT(*) AS people_with_depression
FROM dep
WHERE depression = 'Yes';

-- 2. Average age of people with depression
SELECT ROUND(AVG(age), 1) AS avg_age
FROM dep
WHERE depression = 'Yes';

-- 3. Cities with more than 5 depressed people (people with no city left out)
SELECT city, COUNT(*) AS people
FROM dep
WHERE depression = 'Yes' AND city <> 'Not given'
GROUP BY city
HAVING COUNT(*) > 5
ORDER BY people DESC;

-- 4. Top 3 professions by average mental pressure
SELECT profession, ROUND(AVG(mental_pressure), 2) AS avg_mental_pressure
FROM dep
GROUP BY profession
ORDER BY avg_mental_pressure DESC
LIMIT 3;

-- 5. People with the highest work/academic pressure (5) by gender
SELECT gender, COUNT(*) AS people
FROM dep
WHERE work_academic_pressure = 5
GROUP BY gender;

-- 6. People whose mental satisfaction is below the overall average
SELECT name, mental_satisfaction
FROM dep
WHERE mental_satisfaction < (SELECT AVG(mental_satisfaction) FROM dep);

-- 7. People older than the average student
SELECT name, age
FROM dep
WHERE age > (SELECT AVG(age) FROM dep WHERE status = 'Student');

-- 8. Cities where someone works more than 8 hours a day
SELECT city, MAX(working_hours) AS max_hours
FROM dep
WHERE city <> 'Not given'
GROUP BY city
HAVING MAX(working_hours) > 8;

-- 9. People whose performance rating is above their city's average
SELECT name, city, performance_rating
FROM dep d
WHERE city <> 'Not given'
  AND performance_rating > (SELECT AVG(performance_rating) FROM dep s WHERE s.city = d.city);

-- 10. People who sleep less than the average for their gender
SELECT name, gender, sleep_duration
FROM dep d
WHERE sleep_hours < (SELECT AVG(sleep_hours) FROM dep s WHERE s.gender = d.gender);

-- 11. Rank of each person by performance rating within their city (best = 1)
SELECT name, city, performance_rating,
       RANK() OVER (PARTITION BY city ORDER BY performance_rating DESC) AS city_rank
FROM dep;

-- 12. Top performer in each profession (ties broken by name)
SELECT profession, name, performance_rating
FROM (
    SELECT profession, name, performance_rating,
           ROW_NUMBER() OVER (PARTITION BY profession ORDER BY performance_rating DESC, name) AS rn
    FROM dep
) t
WHERE rn = 1;

-- 13. Running total of performance satisfaction, in person-number order (Person_1, Person_2 ...)
SELECT name, performance_satisfaction,
       SUM(performance_satisfaction) OVER (ORDER BY CAST(SUBSTR(name, 8) AS INTEGER)) AS running_total
FROM dep;

-- 14. Each person's mental pressure next to their city's average
SELECT name, city, mental_pressure,
       ROUND(AVG(mental_pressure) OVER (PARTITION BY city), 2) AS city_avg_pressure
FROM dep;

-- 15. People with severe overthinking, ranked by working hours within their city
SELECT name, city, working_hours,
       RANK() OVER (PARTITION BY city ORDER BY working_hours DESC) AS hours_rank
FROM dep
WHERE overthinking = 'Severe';
