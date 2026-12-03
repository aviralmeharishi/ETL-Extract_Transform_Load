# ETL + SQL questions on the depression survey (15,000 people, 23 columns).
#
#   Extract   : read the Excel file
#   Transform : clean column names, mark missing cities, add sleep hours as a number
#   Load      : write the table into SQLite (depression.db)
#   Ask       : run the 15 SQL questions from questions.sql and save the answers
#
# Run:  python pipeline.py
# Output: depression.db  +  answers.md
#
# SQLite is used so anyone can run this without installing a database server.
# All the SQL in questions.sql also works in MySQL.

import re
import sqlite3

import pandas as pd

RAW_FILE = "Depressed!!!.xlsx"
DB_FILE = "depression.db"
SLEEP_HOURS = {"Less than 5 hours": 4.5, "5-6 hours": 5.5, "7-8 hours": 7.5, "More than 8 hours": 9}


def extract():
    df = pd.read_excel(RAW_FILE)
    print(f"Read {len(df):,} rows, {df.shape[1]} columns")
    return df


def transform(df):
    df = df.copy()
    # "Work/Academic Pressure" -> "work_academic_pressure"
    df.columns = [re.sub(r"[^a-z0-9]+", "_", c.lower()).strip("_") for c in df.columns]
    # 90% of people have no city; keep them, but label it clearly instead of an empty value
    df["city"] = df["city"].fillna("Not given")
    # sleep is stored as text ranges; a number is needed to compare with an average
    df["sleep_hours"] = df["sleep_duration"].map(SLEEP_HOURS)
    assert df["sleep_hours"].notna().all(), "unknown sleep_duration value"
    assert df["name"].is_unique, "names should be unique"
    return df


def load(df):
    with sqlite3.connect(DB_FILE) as con:
        df.to_sql("dep", con, if_exists="replace", index=False)
    print(f"Loaded {len(df):,} rows into table `dep` in {DB_FILE}")


def ask():
    """Run every question in questions.sql and write the answers (first rows) to answers.md."""
    text = open("questions.sql", encoding="utf-8").read()
    blocks = [b.strip() for b in text.split("\n\n") if b.strip().startswith("--")]
    out = ["# Answers", "", "Produced by `pipeline.py` from `questions.sql`. Long results show the first 5 rows.", ""]
    with sqlite3.connect(DB_FILE) as con:
        for block in blocks:
            title = block.splitlines()[0].lstrip("- ").strip()
            sql = "\n".join(l for l in block.splitlines() if not l.startswith("--"))
            res = pd.read_sql(sql, con)
            out += [f"### {title}", "", "```sql", sql.strip(), "```", ""]
            out += [res.head(5).to_markdown(index=False), ""]
            if len(res) > 5:
                out += [f"*{len(res):,} rows in total*", ""]
    with open("answers.md", "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"Answered {len(blocks)} questions → answers.md")


if __name__ == "__main__":
    load(transform(extract()))
    ask()
