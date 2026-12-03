<div align="center">

# 🔄 ETL: Extract · Transform · Load

**Three real-world data clean-ups: messy files in, trustworthy tables out.**

![Python](https://img.shields.io/badge/Python-pandas-3776AB?style=flat-square&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite%20·%20MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)
![Formats](https://img.shields.io/badge/Formats-CSV%20·%20Excel%20·%20XML%20·%20JSON-217346?style=flat-square)

</div>

---

## 🗂️ The projects

| | Project | From → To | Highlights |
|:-:|---|---|---|
| 🏃 | [**Fitness & obesity pipeline**](ETL%20Pipeline%20on%20Fitness%20data) | Messy survey CSV → checked database table | One-command pipeline, data checks that stop bad loads, run report, SQLite or MySQL. Found **7,860 repeated rows** in 10,310 |
| 🧠 | [**Mental health survey + SQL**](Depression%20Case%20Study) | Excel → SQL table → 15 answered questions | Subqueries, correlated subqueries, window functions; 5 query bugs found and fixed |
| 🚌 | [**State bus corporations (SRTU)**](State%20Road%20Transport%20Case%20Study) | CSV + XML + JSON → one merged table | Matching names across files; removing subtotal rows that **doubled** the total loss |

---

## ⚡ Run them

```bash
pip install pandas openpyxl tabulate

cd "ETL Pipeline on Fitness data" && python pipeline.py        # → fitness.db + run_report.md
cd "Depression Case Study"         && python pipeline.py        # → depression.db + answers.md
cd "State Road Transport Case Study" && python clean_final.py   # → srtu_clean.csv + summary
```

No database server needed: everything loads into SQLite by default. The fitness pipeline can load into MySQL too, with the connection read from an environment variable instead of being written in the code.

---

## 💡 Lessons that show up across all three

- **Count what you have before and after every step.** The fitness data looked like 10,310 people but held 2,450; the SRTU file mixed 55 corporations with 6 subtotal rows.
- **The same thing is often written many ways.** `no` vs `Nope`, `male` vs `Male`, `MEERUT CIY TSL` vs `MEERUT CITY TSL`. Fix it once, early.
- **A query that runs isn't a query that's right.** Comparing a number to text, averaging a text column or a window with the wrong `ORDER BY` all return results; they're just wrong.
- **Check before you load.** A pipeline should stop and say why, not quietly load bad data.

<div align="center">

<br>

Made by **Aviral Meharishi** · [LinkedIn](https://www.linkedin.com/in/aviralmeharishi/) · [GitHub](https://github.com/aviralmeharishi)

</div>
