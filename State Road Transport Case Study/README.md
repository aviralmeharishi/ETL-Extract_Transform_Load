# 🚌 ETL: State Road Transport Undertakings (SRTU)

**Three government files in three formats (CSV, XML, JSON) → one clean table of India's state bus corporations.**

```mermaid
flowchart LR
    A[📄 CSV<br/>profit & loss] --> D
    B[🗂️ XML<br/>revenue & costs] --> D
    C[🧾 JSON<br/>fleet, staff, passengers] --> D
    D[🔧 Match SRTU names<br/>across files] --> E[🔗 Merge<br/>61 rows × 102 columns]
    E --> F[🧹 Remove subtotal rows] --> G[📊 55 SRTUs, 2015-16 & 2016-17]
```

---

## 🔧 What was done

| Step | Details |
|---|---|
| **Extract** | CSV with `read_csv`, XML with `read_xml`, JSON with the `json` module (field names come from the file's `fields` list) |
| **Transform** | SRTU names were spelled differently across files (e.g. `MEERUT CIY TSL` vs `MEERUT CITY TSL`). Mismatches were found with set `symmetric_difference` and fixed before merging |
| **Merge** | Physical (JSON) + financial (XML) + profit/loss (CSV) joined on SRTU name |
| **Load** | Saved as `final_data.xlsx` |
| **Clean-up** | `clean_final.py` removes 6 subtotal rows (e.g. "TOTAL Corporations") that would count the same money twice, and saves `srtu_clean.csv` |

## 💡 What the clean data shows (2016-17)

- **47 of 55** state transport undertakings ran at a **loss**; only 8 made a profit.
- Together they lost about **₹13,950 crore** in one year. (Adding the subtotal rows by mistake would show about ₹27,900 crore, double the real figure.)
- Biggest losses: **Delhi TC ₹3,832 cr**, **Kerala SRTC ₹1,771 cr**, **BEST (Mumbai) ₹990 cr**.
- Median fleet utilisation was **84%**, and the median bus ran **70%** full.

```bash
python clean_final.py
```

---

## 📂 Files

| File | What it is |
|---|---|
| `Case Study.ipynb` | The ETL notebook (run in Google Colab, reading from Google Drive) |
| `final_data.xlsx` | Merged output of the notebook |
| `clean_final.py` | Removes subtotal rows and prints the summary above |
| `srtu_clean.csv` | Clean table, one row per SRTU |
| `Data Description.md` | What's in the data |
| `Day 4 case Study.docx` | The original case brief |

> The three raw files (`SRTU_profit_loss.csv`, `SRTU_financial.xml`, `SRTU_physical.json`) came from [data.gov.in](https://data.gov.in/) and were kept on Google Drive, so the notebook reads them from Drive paths. To re-run it, download them from data.gov.in and change the paths.

See [Disclaimer](DisClaimer.md).
