# BUSINESS TRAVEL MANAGEMENT – ANALYSIS SCRIPT
# Author: Florian Demir (Sustainability Data Analyst)
# Python 3.13.3

import pandas as pd
import matplotlib.pyplot as plt
import os

# =============================================================================
# PATHS
# =============================================================================
data_path = r"C:\Users\FlorianDemir\Desktop\Business Travel_MGMT\January-December\cleaned_source_Raw_Data.xlsx"
output_dir = r"C:\Users\FlorianDemir\Desktop\Business Travel_MGMT\January-December"
os.makedirs(output_dir, exist_ok=True)

# =============================================================================
# READ DATA
# =============================================================================
df = pd.read_excel(data_path)

# =============================================================================
# NORMALIZE HEADERS
# =============================================================================
df.columns = (
    df.columns
      .astype(str)
      .str.lower()
      .str.strip()
)

# =============================================================================
# REQUIRED BASE COLUMNS (REAL FILE)
# =============================================================================
required_base = [
    "inv date",
    "cost center"
]

missing = [c for c in required_base if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns in input file: {missing}")

# =============================================================================
# DATE HANDLING – DERIVE YEAR / MONTH
# =============================================================================
df["inv date"] = pd.to_datetime(df["inv date"], errors="coerce")
df["year"] = df["inv date"].dt.year
df["month"] = df["inv date"].dt.month

# =============================================================================
# OPTIONAL NUMERIC COLUMNS (MAY OR MAY NOT EXIST)
# =============================================================================
if "total amount" not in df.columns:
    df["total amount"] = pd.NA
if "kg co2" not in df.columns:
    df["kg co2"] = pd.NA
if "km total" not in df.columns:
    df["km total"] = pd.NA

df["total amount"] = pd.to_numeric(df["total amount"], errors="coerce")
df["kg co2"] = pd.to_numeric(df["kg co2"], errors="coerce")
df["km total"] = pd.to_numeric(df["km total"], errors="coerce")

# =============================================================================
# AGGREGATION – FIXED OUTPUT CONTRACT
# =============================================================================
summary = (
    df.groupby(["cost center", "year", "month"])
      .agg(
          **{
              "Total Travels": ("inv date", "count"),
              "Total Spend": ("total amount", "sum"),
              "Total CO2": ("kg co2", "sum"),
              "Total Km": ("km total", "sum"),
          }
      )
      .reset_index()
)

# =============================================================================
# RENAME TO FINAL HEADER FORMAT
# =============================================================================
summary = summary.rename(columns={
    "cost center": "Cost Center",
    "year": "Year",
    "month": "Month",
})

# =============================================================================
# SAVE MAIN OUTPUT (PIPELINE INPUT)
# =============================================================================
output_file = os.path.join(output_dir, "business_travel_monthly_summary.xlsx")
summary.to_excel(output_file, index=False)

# =============================================================================
# OPTIONAL: BASIC GRAPH (SAFE)
# =============================================================================
plt.figure(figsize=(10, 6))
summary.groupby("Cost Center")["Total Travels"].sum().plot(kind="bar")
plt.title("Total Travels by Cost Center")
plt.ylabel("Total Travels")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "travels_by_cost_center.png"))
plt.close()

print(f"Monthly summary saved to:\n{output_file}")
