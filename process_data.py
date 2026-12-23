#!/usr/bin/env python3
"""Reproduce the Swynex synthetic gene-expression practice workflow.

Usage:
    python process_data.py
Requires pandas.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
INPUT = HERE / "practice-data.csv"
OUTPUT = HERE / "working-output.csv"
REQUIRED = ["sample_id", "gene_id", "condition", "raw_count", "library_size"]
ALLOWED_CONDITIONS = {"control", "comparison"}

def validate(df):
    if df.empty:
        raise ValueError("Input is empty: at least one data row is required.")
    if list(df.columns) != REQUIRED:
        raise ValueError(f"Unexpected columns/order. Required: {REQUIRED}")
    if df[REQUIRED].isna().any().any():
        raise ValueError("Missing values are not allowed in required fields.")
    if df["sample_id"].astype(str).str.strip().eq("").any():
        raise ValueError("sample_id cannot be blank.")
    if df["gene_id"].astype(str).str.strip().eq("").any():
        raise ValueError("gene_id cannot be blank.")
    if not set(df["condition"].astype(str)).issubset(ALLOWED_CONDITIONS):
        raise ValueError(f"condition must be one of {sorted(ALLOWED_CONDITIONS)}.")
    for col in ["raw_count", "library_size"]:
        numeric = pd.to_numeric(df[col], errors="coerce")
        if numeric.isna().any() or (numeric % 1 != 0).any():
            raise ValueError(f"{col} must contain whole-number values.")
        if (numeric < 0).any():
            raise ValueError(f"{col} cannot be negative.")
    if (df["library_size"] <= 0).any():
        raise ValueError("library_size must be greater than zero.")
    if df["sample_id"].astype(str).duplicated().any():
        raise ValueError("sample_id values must be unique.")
    return True

def main():
    df = pd.read_csv(INPUT, dtype={"sample_id": "string", "gene_id": "string",
                                   "condition": "string"})
    validate(df)
    # A transparent descriptive scaling step; no statistical inference is performed.
    out = df.copy()
    out["normalized_count_per_million"] = (
        out["raw_count"] / out["library_size"] * 1_000_000
    ).round(6)
    out.to_csv(OUTPUT, index=False)
    print(f"PASS: validated {len(df)} rows; wrote {OUTPUT.name}")

if __name__ == "__main__":
    main()
