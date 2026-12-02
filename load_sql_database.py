
import pandas as pd
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"

DB_PATH = PROJECT_ROOT / "healthcare_claims.db"

conn = sqlite3.connect(DB_PATH)

datasets = {
    "claims": DATA_DIR / "gold" / "gold_claims.csv",
    "provider_summary": DATA_DIR / "gold" / "provider_summary.csv"
}

for table_name, file_path in datasets.items():
    df = pd.read_csv(file_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded {table_name}: {len(df)} rows")

conn.close()

print("SQL DATABASE CREATED SUCCESSFULLY")
