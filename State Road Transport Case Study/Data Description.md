# 🧾 Data Description

Public data on India's **State Road Transport Undertakings (SRTUs)**, the state-run bus corporations, from [data.gov.in](https://data.gov.in/). Every measure is given for two years: **2015-16** and **2016-17**.

## Source files

| File | Format | What it holds |
|---|---|---|
| `SRTU_physical.json` | JSON | Fleet and operations: buses held and operated, fleet utilisation, fleet age, fuel efficiency, kilometres run, staff strength and productivity, passengers carried, occupancy |
| `SRTU_financial.xml` | XML | Money in and out: passenger and other traffic revenue, advertising, fines, subsidies, staff, fuel, tyre, spares, interest, depreciation and tax costs |
| `SRTU_profit_loss.csv` | CSV | Summary: total revenue, total cost, net profit/loss, profit before tax |

## Merged table (`final_data.xlsx`)

- **61 rows × 102 columns**, one row per SRTU, joined on the SRTU name.
- 6 of the rows are subtotals from the source tables (e.g. "TOTAL Corporations"); `clean_final.py` removes them, leaving **55 SRTUs**.
- Money is in **₹ lakh** (1 crore = 100 lakh).

## Key columns

| Column | Meaning |
|---|---|
| `Name of State Road Transport Undertaking (SRTU)` | e.g. Andhra Pradesh SRTC, Delhi TC, BEST Undertaking |
| `Average Fleet Held / Operated (Number)` | Buses owned / actually running |
| `Fleet Utilisation (%)` | Share of buses on the road |
| `Occupancy Ratio (%)` | How full the buses ran |
| `Staff/Bus Ratio` | Employees per bus |
| `Total Revenue (Rs. Lakh)` | All income |
| `Total Cost (Rs. Lakh)` | All costs |
| `Net Profit/Loss (Rs. Lakh)` | Revenue minus cost (negative = loss) |
