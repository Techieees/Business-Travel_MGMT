# THIS CODE HAS BEEN WRITTEN BY FLORIAN DEMIR (SUSTAINABILITY DATA ANALYST)
# CLEAN SOURCE DATA FOR BUSINESS TRAVEL MANAGEMENT REPORT
# PYTHON 3.13.3

import pandas as pd
import os

# =============================================================================
# PATHS
# =============================================================================
input_path = r"C:\Users\FlorianDemir\Desktop\Business Travel_MGMT\January-December\source Raw Data.xlsx"
output_path = r"C:\Users\FlorianDemir\Desktop\Business Travel_MGMT\January-December\cleaned_source_Raw_Data.xlsx"

# =============================================================================
# READ DATA
# =============================================================================
df = pd.read_excel(input_path)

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
# RENAME REAL INPUT HEADERS → CANONICAL PIPELINE HEADERS
# =============================================================================
rename_map = {
    "invoice date": "inv date",
    "cost center": "cost center",
    "airline name": "airline name",
    "hotel name": "hotel name",
    "scope": "scope",
    "ghg category": "ghg category",
    "total sale incl. vat": "total amount",
}

df = df.rename(columns=rename_map)

# =============================================================================
# ENSURE REQUIRED PIPELINE COLUMNS EXIST
# =============================================================================
required_cols = [
    "inv date",
    "cost center",
    "airline name",
    "hotel name",
    "scope",
    "ghg category",
    "total amount",
    "kg co2",
    "km total",
]

for col in required_cols:
    if col not in df.columns:
        df[col] = pd.NA

# =============================================================================
# TYPE FIXES
# =============================================================================
df["inv date"] = pd.to_datetime(df["inv date"], errors="coerce")
df["total amount"] = pd.to_numeric(df["total amount"], errors="coerce")
df["kg co2"] = pd.to_numeric(df["kg co2"], errors="coerce")
df["km total"] = pd.to_numeric(df["km total"], errors="coerce")

# =============================================================================
# COST CENTER NORMALIZATION
# =============================================================================
df["cost center"] = df["cost center"].replace(
    {
        "CTS DUBLIN": "CTS-VDC SERVICES",
        "CTS IRELAND": "CTS-VDC SERVICES",
    }
)

# =============================================================================
# FINAL CLEAN OUTPUT (ONLY PIPELINE COLUMNS)
# =============================================================================
df_clean = df[
    [
        "inv date",
        "cost center",
        "airline name",
        "hotel name",
        "scope",
        "ghg category",
        "total amount",
        "kg co2",
        "km total",
    ]
].copy()

# =============================================================================
# SAVE OUTPUT
# =============================================================================
df_clean.to_excel(output_path, index=False)
print(f"Cleaned data saved to: {output_path}")
