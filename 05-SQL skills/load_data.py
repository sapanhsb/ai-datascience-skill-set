import sqlite3
import pandas as pd

datasets = {
    "iris": "dataset.Iris.csv",
    "breast_cancer": "dataset.Breast Cancer.csv",
    "mental_health": "dataset.MentalHealth.csv",
    "lung_capacity": "dataset.lungcapdata.csv",
    "heart_failure": "dataset.Heart_failure.csv",
    "churn_analysis": "Dataset_churn_analysis.csv",
    "new_transactions": "Dataset_new_transactions.csv",
    "financial_transactions": "Dataset_financial_transactions.csv",
    "toyota": "Dataset_Toyota_Desc.csv",
}

conn = sqlite3.connect("practice.db")

for table_name, file_name in datasets.items():
    df = pd.read_csv(file_name)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Table '{table_name}' created with {len(df)} rows.")

conn.close()
