
import sqlite3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
DB_PATH = PROJECT_ROOT / "healthcare_claims.db"
SQL_PATH = PROJECT_ROOT / "sql" / "claims_analytics.sql"

conn = sqlite3.connect(DB_PATH)

sql_text = SQL_PATH.read_text(encoding="utf-8")
queries = [q.strip() for q in sql_text.split(";") if q.strip()]

for i, query in enumerate(queries, start=1):
    print(f"\n========== QUERY {i} ==========")
    try:
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))
    except Exception as e:
        print("ERROR:", e)

conn.close()
