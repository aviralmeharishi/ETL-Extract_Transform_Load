# Answers

Produced by `pipeline.py` from `questions.sql`. Long results show the first 5 rows.

### 1. How many people reported depression?

```sql
SELECT COUNT(*) AS people_with_depression
FROM dep
WHERE depression = 'Yes';
```

|   people_with_depression |
|-------------------------:|
|                    14933 |

### 2. Average age of people with depression

```sql
SELECT ROUND(AVG(age), 1) AS avg_age
FROM dep
WHERE depression = 'Yes';
```

|   avg_age |
|----------:|
|      48.9 |

### 3. Cities with more than 5 depressed people (people with no city left out)

```sql
SELECT city, COUNT(*) AS people
FROM dep
WHERE depression = 'Yes' AND city <> 'Not given'
GROUP BY city
HAVING COUNT(*) > 5
ORDER BY people DESC;
```

| city      |   people |
|:----------|---------:|
| Bangalore |      384 |
| London    |      373 |
| New York  |      372 |
| Tokyo     |      355 |

### 4. Top 3 professions by average mental pressure

```sql
SELECT profession, ROUND(AVG(mental_pressure), 2) AS avg_mental_pressure
FROM dep
GROUP BY profession
ORDER BY avg_mental_pressure DESC
LIMIT 3;
```

| profession   |   avg_mental_pressure |
|:-------------|----------------------:|
| Pilot        |                  3.05 |
| Artist       |                  3.03 |
| Teacher      |                  3.02 |

### 5. People with the highest work/academic pressure (5) by gender

```sql
SELECT gender, COUNT(*) AS people
FROM dep
WHERE work_academic_pressure = 5
GROUP BY gender;
```

| gender   |   people |
|:---------|---------:|
| Female   |      972 |
| LGBTQ    |      987 |
| Male     |      981 |

### 6. People whose mental satisfaction is below the overall average

```sql
SELECT name, mental_satisfaction
FROM dep
WHERE mental_satisfaction < (SELECT AVG(mental_satisfaction) FROM dep);
```

| name      |   mental_satisfaction |
|:----------|----------------------:|
| Person_3  |                     1 |
| Person_7  |                     1 |
| Person_11 |                     1 |
| Person_12 |                     2 |
| Person_13 |                     1 |

*6,069 rows in total*

### 7. People older than the average student

```sql
SELECT name, age
FROM dep
WHERE age > (SELECT AVG(age) FROM dep WHERE status = 'Student');
```

| name     |   age |
|:---------|------:|
| Person_3 |    74 |
| Person_4 |    67 |
| Person_5 |    74 |
| Person_6 |    54 |
| Person_7 |    78 |

*7,362 rows in total*

### 8. Cities where someone works more than 8 hours a day

```sql
SELECT city, MAX(working_hours) AS max_hours
FROM dep
WHERE city <> 'Not given'
GROUP BY city
HAVING MAX(working_hours) > 8;
```

| city      |   max_hours |
|:----------|------------:|
| Bangalore |          16 |
| London    |          16 |
| New York  |          16 |
| Tokyo     |          16 |

### 9. People whose performance rating is above their city's average

```sql
SELECT name, city, performance_rating
FROM dep d
WHERE city <> 'Not given'
  AND performance_rating > (SELECT AVG(performance_rating) FROM dep s WHERE s.city = d.city);
```

| name       | city      |   performance_rating |
|:-----------|:----------|---------------------:|
| Person_25  | Tokyo     |                   10 |
| Person_113 | New York  |                   10 |
| Person_125 | London    |                    8 |
| Person_155 | Bangalore |                    6 |
| Person_248 | New York  |                    6 |

*737 rows in total*

### 10. People who sleep less than the average for their gender

```sql
SELECT name, gender, sleep_duration
FROM dep d
WHERE sleep_hours < (SELECT AVG(sleep_hours) FROM dep s WHERE s.gender = d.gender);
```

| name      | gender   | sleep_duration    |
|:----------|:---------|:------------------|
| Person_3  | LGBTQ    | 5-6 hours         |
| Person_5  | Male     | 5-6 hours         |
| Person_12 | LGBTQ    | Less than 5 hours |
| Person_15 | Female   | Less than 5 hours |
| Person_16 | Male     | Less than 5 hours |

*7,602 rows in total*

### 11. Rank of each person by performance rating within their city (best = 1)

```sql
SELECT name, city, performance_rating,
       RANK() OVER (PARTITION BY city ORDER BY performance_rating DESC) AS city_rank
FROM dep;
```

| name        | city      |   performance_rating |   city_rank |
|:------------|:----------|---------------------:|------------:|
| Person_440  | Bangalore |                   10 |           1 |
| Person_1259 | Bangalore |                   10 |           1 |
| Person_1320 | Bangalore |                   10 |           1 |
| Person_1596 | Bangalore |                   10 |           1 |
| Person_1668 | Bangalore |                   10 |           1 |

*15,000 rows in total*

### 12. Top performer in each profession (ties broken by name)

```sql
SELECT profession, name, performance_rating
FROM (
    SELECT profession, name, performance_rating,
           ROW_NUMBER() OVER (PARTITION BY profession ORDER BY performance_rating DESC, name) AS rn
    FROM dep
) t
WHERE rn = 1;
```

| profession     | name         |   performance_rating |
|:---------------|:-------------|---------------------:|
| Artist         | Person_1     |                   10 |
| Content Writer | Person_10135 |                   10 |
| Designer       | Person_10013 |                   10 |
| Doctor         | Person_1009  |                   10 |
| Engineer       | Person_10083 |                   10 |

*7 rows in total*

### 13. Running total of performance satisfaction, in person-number order (Person_1, Person_2 ...)

```sql
SELECT name, performance_satisfaction,
       SUM(performance_satisfaction) OVER (ORDER BY CAST(SUBSTR(name, 8) AS INTEGER)) AS running_total
FROM dep;
```

| name     |   performance_satisfaction |   running_total |
|:---------|---------------------------:|----------------:|
| Person_1 |                          1 |               1 |
| Person_2 |                          2 |               3 |
| Person_3 |                          5 |               8 |
| Person_4 |                          4 |              12 |
| Person_5 |                          3 |              15 |

*15,000 rows in total*

### 14. Each person's mental pressure next to their city's average

```sql
SELECT name, city, mental_pressure,
       ROUND(AVG(mental_pressure) OVER (PARTITION BY city), 2) AS city_avg_pressure
FROM dep;
```

| name       | city      |   mental_pressure |   city_avg_pressure |
|:-----------|:----------|------------------:|--------------------:|
| Person_155 | Bangalore |                 3 |                   3 |
| Person_193 | Bangalore |                 4 |                   3 |
| Person_393 | Bangalore |                 3 |                   3 |
| Person_401 | Bangalore |                 5 |                   3 |
| Person_440 | Bangalore |                 3 |                   3 |

*15,000 rows in total*

### 15. People with severe overthinking, ranked by working hours within their city

```sql
SELECT name, city, working_hours,
       RANK() OVER (PARTITION BY city ORDER BY working_hours DESC) AS hours_rank
FROM dep
WHERE overthinking = 'Severe';
```

| name        | city      |   working_hours |   hours_rank |
|:------------|:----------|----------------:|-------------:|
| Person_579  | Bangalore |              16 |            1 |
| Person_1259 | Bangalore |              16 |            1 |
| Person_3066 | Bangalore |              16 |            1 |
| Person_3344 | Bangalore |              16 |            1 |
| Person_8437 | Bangalore |              16 |            1 |

*3,777 rows in total*
