# ETL pipeline for the obesity / lifestyle dataset.
#
#   Extract   : read the raw csv
#   Transform : fix messy values, turn decimals into clear categories, rename columns
#   Check     : stop if anything still looks wrong (bad values, missing data, duplicate ids)
#   Load      : write a clean table into a SQLite database (or MySQL, see below)
#
# Run:  python pipeline.py
# Output: fitness.db  (table: obesity_data)  +  run_report.md
#
# To load into MySQL instead, set an environment variable before running:
#   DB_URL="mysql+mysqlconnector://user:password@localhost:3306/obesity"
# The password then lives on your machine only, never in the code.

import os
import sqlite3
from datetime import datetime

import pandas as pd

RAW_FILE = "ObesityDataSet_raw_and_data_sinthetic.csv"
DB_FILE = "fitness.db"
TABLE = "obesity_data"

notes = []          # everything the run did, written to run_report.md at the end


def log(text):
    print(text)
    notes.append(text)


# ---------------- Extract ----------------
def extract():
    df = pd.read_csv(RAW_FILE)
    log(f"Read {len(df):,} rows and {df.shape[1]} columns from `{RAW_FILE}`.")
    return df


# ---------------- Transform ----------------
def to_level(x, top):
    """2.45 -> 2, 0.3 -> 1, etc. Values are rounded up to the next whole level, as in the notebook."""
    if pd.isna(x):
        return None
    for level in range(0, top + 1):
        if x <= level:
            return level
    return top


def transform(df):
    df = df.copy()

    # 1. same answer written in different ways -> one spelling
    before = df.isin(["Nope", "male", "Motorbike"]).sum().sum()
    df = df.replace({"Nope": "no", "male": "Male", "Motorbike": "Bike", "normal_Weight": "Normal_Weight"})
    log(f"Fixed {before:,} inconsistent values ('Nope' → 'no', 'male' → 'Male', 'Motorbike' → 'Bike').")

    # 2. missing values: fill with the most common answer
    for col in ["CAEC", "MTRANS"]:
        n = df[col].isna().sum()
        top = df[col].mode()[0]
        df[col] = df[col].fillna(top)
        log(f"Filled {n} missing `{col}` values with the most common answer, '{top}'.")
    for col in ["FCVC", "CH2O"]:
        n = df[col].isna().sum()
        df[col] = df[col].fillna(df[col].median())
        log(f"Filled {n} missing `{col}` values with the median.")

    # 3. decimal ratings -> whole-number levels people can actually answer
    df["FCVC"] = df["FCVC"].apply(to_level, top=3).clip(lower=1)
    df["NCP"] = df["NCP"].apply(to_level, top=4).clip(lower=1)
    df["CH2O"] = df["CH2O"].apply(to_level, top=3).clip(lower=1)
    df["FAF"] = df["FAF"].apply(to_level, top=3)
    df["TUE"] = pd.cut(df["TUE"], [-1, 0.7, 1.4, 99], labels=["Low Usage", "Moderate Usage", "High Usage"]).astype(str)
    log("Turned decimal ratings (vegetables, meals, water, exercise, screen time) into whole-number levels.")

    # 4. 7 detailed weight classes -> 5 simple ones
    df["NObeyesdad"] = df["NObeyesdad"].replace({
        "Insufficient_Weight": "Underweight", "Normal_Weight": "Healthy",
        "Overweight_Level_I": "Overweight", "Overweight_Level_II": "Overweight",
        "Obesity_Type_I": "Obese", "Obesity_Type_II": "Obese", "Obesity_Type_III": "Severely Obese",
    })

    # 5. readable column names
    df = df.rename(columns={
        "Id": "person_id", "Gender": "gender", "Age": "age", "Height": "height_m", "Weight": "weight_kg",
        "family_history_with_overweight": "family_history_overweight", "FAVC": "high_calorie_food",
        "FCVC": "veggie_frequency", "NCP": "no_of_meals", "CAEC": "snacking_freq", "SMOKE": "smoking",
        "CH2O": "water_consumption", "SCC": "calorie_monitoring", "FAF": "physical_activity",
        "TUE": "screen_time", "CALC": "alcohol", "MTRANS": "transport_mode", "NObeyesdad": "health_condition",
    })

    # 6. the same person entered more than once (everything identical except the id)
    cols = [c for c in df.columns if c != "person_id"]
    dupes = df.duplicated(subset=cols).sum()
    df = df.drop_duplicates(subset=cols)
    log(f"Removed {dupes:,} repeated rows (same answers, different id). {len(df):,} unique people left.")
    return df


# ---------------- Check ----------------
ALLOWED = {
    "gender": {"Male", "Female", "LGBTQAB+"},
    "family_history_overweight": {"yes", "no"},
    "high_calorie_food": {"yes", "no"},
    "smoking": {"yes", "no"},
    "calorie_monitoring": {"yes", "no"},
    "snacking_freq": {"no", "Sometimes", "Frequently", "Always"},
    "alcohol": {"no", "Sometimes", "Frequently", "Always"},
    "transport_mode": {"Public_Transportation", "Walking", "Automobile", "Bike"},
    "screen_time": {"Low Usage", "Moderate Usage", "High Usage"},
    "health_condition": {"Underweight", "Healthy", "Overweight", "Obese", "Severely Obese"},
}


def check(df):
    problems = []
    for col, ok in ALLOWED.items():
        bad = set(df[col].unique()) - ok
        if bad:
            problems.append(f"`{col}` has unexpected values: {bad}")
    if df.isna().sum().sum():
        problems.append(f"{df.isna().sum().sum()} missing values left")
    if df["person_id"].duplicated().any():
        problems.append("person_id is not unique")
    if not df["age"].between(10, 100).all():
        problems.append("age outside 10-100")
    if problems:
        raise ValueError("Data checks failed:\n- " + "\n- ".join(problems))
    log("All checks passed: only allowed values, no missing data, unique ids, sensible ages.")


# ---------------- Load ----------------
def load(df):
    url = os.environ.get("DB_URL")
    if url:  # e.g. MySQL
        from sqlalchemy import create_engine
        df.to_sql(TABLE, create_engine(url), if_exists="replace", index=False)
        log(f"Loaded {len(df):,} rows into `{TABLE}` at the database in DB_URL.")
    else:
        with sqlite3.connect(DB_FILE) as con:
            df.to_sql(TABLE, con, if_exists="replace", index=False)
            n = con.execute(f"SELECT COUNT(*) FROM {TABLE}").fetchone()[0]
        log(f"Loaded {n:,} rows into table `{TABLE}` in `{DB_FILE}`.")


def write_report(df):
    counts = df["health_condition"].value_counts().reindex(["Underweight", "Healthy", "Overweight", "Obese", "Severely Obese"])
    lines = [f"# Run report · {datetime.now():%d %b %Y, %H:%M}", ""]
    lines += [f"- {n}" for n in notes]
    lines += ["", "## Health condition in the clean table", "", "| condition | people |", "|---|---:|"]
    lines += [f"| {k} | {v:,} |" for k, v in counts.items()]
    with open("run_report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    data = extract()
    clean = transform(data)
    check(clean)
    load(clean)
    write_report(clean)
    print("Done. See run_report.md")
