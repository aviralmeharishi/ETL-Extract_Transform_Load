# 🧠 ETL + SQL: Mental Health Survey

**An Excel survey of 15,000 people → a SQL table → 15 business questions answered with SQL.**

```bash
python pipeline.py
```

```mermaid
flowchart LR
    A[📊 Excel<br/>15,000 × 23] --> B[🔧 Transform<br/>clean names · mark missing city<br/>sleep text → hours]
    B --> C[(🗄️ SQLite<br/>table dep)]
    C --> D[❓ questions.sql<br/>15 queries]
    D --> E[📝 answers.md]
```

---

## 🔧 Transform steps

- Column names cleaned for SQL: `Work/Academic Pressure` → `work_academic_pressure`.
- **City is missing for 90% of people.** Instead of dropping them, the value is set to `Not given`, and city questions leave those rows out.
- **Sleep is stored as text** ("5-6 hours"). A numeric `sleep_hours` column is added so it can be compared with an average.
- Checks that every name is unique and every sleep value is known.

## ❓ The 15 questions

All queries are in [`questions.sql`](questions.sql) and the results in [`answers.md`](answers.md). They cover filters, grouping, `HAVING`, subqueries, correlated subqueries and window functions (`RANK`, `ROW_NUMBER`, running `SUM`, `AVG OVER PARTITION`).

| # | Question | Result |
|:-:|---|---|
| 1 | How many people reported depression? | **14,933** of 15,000 |
| 2 | Their average age | **48.9** |
| 3 | Cities with more than 5 depressed people | Bangalore 384 · London 373 · New York 372 · Tokyo 355 |
| 4 | Top 3 professions by mental pressure | Pilot 3.05 · Artist 3.03 · Teacher 3.02 (out of 5) |
| 5 | Highest work pressure, by gender | LGBTQ 987 · Male 981 · Female 972 |
| 6-15 | Below-average satisfaction, older than average student, top performer per profession, running totals, city averages, ranks … | see [answers.md](answers.md) |

## 🛠️ Query fixes made in this version

The first version (in the notebook) had a few queries that ran but answered a different question:

| Question | Problem | Fix |
|---|---|---|
| Cities with long working hours | Compared a number column to the text `'More than 8 hours'` | `MAX(working_hours) > 8` per city |
| Sleep below gender average | Took the average of a text column | Uses the new `sleep_hours` number |
| Top performer per profession | Sorted lowest first and didn't keep only rank 1 | `ORDER BY rating DESC` and `WHERE rn = 1` |
| City average mental pressure | `ORDER BY` inside the window made it a running average | Plain `AVG() OVER (PARTITION BY city)` |
| Running total | Ordered by name as text (Person_1, Person_10, Person_100 …) | Ordered by the person number |

> ⚠️ The data is synthetic: 99.6% of people are marked depressed, so it is good for practising SQL, not for drawing real conclusions. See [Disclaimer](Disclaimer.md).

## 📂 Files

| File | What it is |
|---|---|
| `pipeline.py` | Extract → transform → load into SQLite → run the questions |
| `questions.sql` | The 15 SQL questions (also valid in MySQL) |
| `answers.md` | Results of the last run |
| `ETL Case Study.ipynb` | Original MySQL notebook (password now read from `MYSQL_PASSWORD`) |
| `Depressed!!!.xlsx` | Raw survey data |
