# The merged file (final_data.xlsx) still has 6 subtotal rows from the source tables,
# like "TOTAL Corporations" and "Total Govt Deptts.". Adding them up together with the
# individual SRTUs counts the same money twice.
#
# This script removes those rows, keeps one name column, and prints a short summary.
# Run:  python clean_final.py      Output: srtu_clean.csv

import pandas as pd

NAME = "Name of State Road Transport Undertaking (SRTU)"
LOSS = "Net Profit/Loss (Rs. Lakh) - 2016-17"

df = pd.read_excel("final_data.xlsx")
df = df.drop(columns=["Unnamed: 0", "S._NO.", "NAME_OF_STATE_ROAD_TRANSPORT_UNDERTAKING_SRTU"], errors="ignore")
df[NAME] = df[NAME].str.strip()

subtotals = df[NAME].str.contains("total", case=False)
print("Subtotal rows removed:", ", ".join(df.loc[subtotals, NAME]))
df = df[~subtotals]
df.to_csv("srtu_clean.csv", index=False)

loss = df[LOSS] / 100  # lakh -> crore
print(f"\n{len(df)} SRTUs in 2016-17")
print(f"Making a loss : {(loss < 0).sum()}")
print(f"Making profit : {(loss > 0).sum()}")
print(f"Combined result: -₹{-loss.sum():,.0f} crore (a loss)" if loss.sum() < 0 else f"Combined result: ₹{loss.sum():,.0f} crore")
print("\nBiggest losses (₹ crore):")
print(loss.groupby(df[NAME]).sum().nsmallest(3).round(0).to_string())
