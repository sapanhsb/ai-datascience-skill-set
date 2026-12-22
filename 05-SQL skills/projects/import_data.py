import os
import re
import sqlite3
import pandas as pd

# Paths
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "sql_learning.db")

def make_table_name(filename):
    """Turn 'dataset.Breast Cancer.csv' into 'breast_cancer'."""
    name = os.path.splitext(filename)[0]        # drop .csv
    name = name.replace("dataset.", "")          # drop prefix
    name = name.replace("Dataset_", "")          # drop prefix
    name = re.sub(r"[^a-zA-Z0-9]+", "_", name)   # spaces/symbols -> _
    return name.strip("_").lower()

conn = sqlite3.connect(DB_PATH)

for filename in sorted(os.listdir(DATA_DIR)):
    if not filename.lower().endswith(".csv"):
        continue
    path = os.path.join(DATA_DIR, filename)
    table = make_table_name(filename)
    df = pd.read_csv(path)
    df.to_sql(table, conn, if_exists="replace", index=False)
    print(f"Imported {filename:40s} -> table '{table}' ({len(df)} rows, {len(df.columns)} cols)")

conn.close()
print(f"\nDatabase created at: {os.path.abspath(DB_PATH)}")
