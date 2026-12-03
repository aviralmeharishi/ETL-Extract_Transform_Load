# 🏃 ETL Pipeline: Fitness & Obesity Data

**Raw, messy survey data → a clean, checked table in a database, in one command.**

```bash
python pipeline.py
```

```mermaid
flowchart LR
    A[📄 Raw CSV<br/>10,310 rows] --> B[🔧 Transform<br/>fix values · fill gaps<br/>levels · rename]
    B --> C{✅ Checks}
    C -- pass --> D[(🗄️ SQLite / MySQL<br/>2,450 clean rows)]
    C -- fail --> E[⛔ stop with<br/>the reason]
    D --> F[📝 run_report.md]
```

---

## 🔧 What the pipeline fixes

| Problem in the raw data | Fix |
|---|---|
| Same answer, different spelling: `no` / `Nope`, `Male` / `male`, `Bike` / `Motorbike` | One spelling everywhere (**1,499 values** fixed) |
| Missing answers in snacking, transport, vegetables, water | Most common answer for categories, median for numbers |
| Decimal ratings like `2.45` for "how often do you eat vegetables (1-3)" | Whole-number levels people can actually answer |
| 7 detailed weight classes | 5 simple ones: Underweight, Healthy, Overweight, Obese, Severely Obese |
| Codes like `FAVC`, `CH2O`, `TUE` | Readable names: `high_calorie_food`, `water_consumption`, `screen_time` … |
| **7,860 repeated rows** (same person, new id) | Removed, **2,450 unique people** left |

Then it **checks** the result before loading: only allowed values in every column, no missing data, unique ids, sensible ages. If anything fails, nothing is loaded and you see why.

Every run writes a [**run_report.md**](run_report.md) with what was changed and how many people fall in each health group.

---

## 🗄️ Where the data goes

- **Default:** a local SQLite file, `fitness.db`, table `obesity_data`. Nothing to install.
- **MySQL:** set one environment variable and the same script loads into MySQL:
  ```bash
  export DB_URL="mysql+mysqlconnector://user:password@localhost:3306/obesity"
  python pipeline.py
  ```
  The password stays on your machine, not in the code.

## 🔁 Column names: before → after

| Before | After | Meaning |
|---|---|---|
| `FAVC` | `high_calorie_food` | Eats high-calorie food often (yes/no) |
| `FCVC` | `veggie_frequency` | Vegetables with meals (1-3) |
| `NCP` | `no_of_meals` | Main meals a day (1-4) |
| `CAEC` | `snacking_freq` | Snacking between meals |
| `CH2O` | `water_consumption` | Water a day (1-3) |
| `SCC` | `calorie_monitoring` | Tracks calories (yes/no) |
| `FAF` | `physical_activity` | Exercise (0-3) |
| `TUE` | `screen_time` | Low / Moderate / High usage |
| `CALC` | `alcohol` | How often |
| `MTRANS` | `transport_mode` | Usual way of travelling |
| `NObeyesdad` | `health_condition` | 5 groups above |

---

## 📂 Files

| File | What it is |
|---|---|
| `pipeline.py` | The pipeline: extract → transform → check → load → report |
| `ETL Pipeline on FItness Data.ipynb` | The original step-by-step exploration that the pipeline grew out of |
| `ObesityDataSet_raw_and_data_sinthetic.csv` | Raw data ([UCI obesity dataset](https://archive.ics.uci.edu/dataset/544), with extra synthetic rows) |
| `run_report.md` | Output of the last run |

> The notebook connects to a local MySQL server and reads the password from the `MYSQL_PASSWORD` environment variable. The pipeline script is the version to run.

See [Disclaimer](Disclaimer.md).
